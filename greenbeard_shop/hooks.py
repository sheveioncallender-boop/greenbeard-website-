import base64
import json
from odoo.tools import file_open

MODULE = 'greenbeard_shop'
SNAPSHOT = MODULE + '.website_snapshot'


def _binary(path):
    with file_open(MODULE + '/static/src/img/' + path, 'rb') as source:
        return base64.b64encode(source.read())


def post_init_hook(env):
    params = env['ir.config_parameter'].sudo()
    if params.get_param(SNAPSHOT):
        return
    site = env.ref('website.default_website')
    company = site.company_id
    if company.name not in ('My Company', 'Green Beard Garden & Gift Shop',
                            'Green Beard Garden And Gift Shop', 'Greenbeard'):
        return
    old = {'website_id': site.id, 'name': site.name, 'homepage_url': site.homepage_url or False,
           'logo': site.logo.decode() if isinstance(site.logo, bytes) else site.logo or False}
    logo = _binary('logo.png')
    company.write({'name': 'Green Beard Garden & Gift Shop', 'logo': logo,
                   'street': '134 Mission Road', 'city': 'Freeport',
                   'country_id': env.ref('base.tt').id, 'phone': '+1 868 615-5323',
                   'email': 'sansoucitrading@gmail.com', 'website': 'https://greenbeard.spxcorp.site',
                   'primary_color': '#294B34', 'secondary_color': '#72814C'})
    site.write({'name': 'Green Beard Garden & Gift Shop', 'logo': logo,
                'homepage_url': '/greenbeard', 'greenbeard_brand': True, 'configurator_done': True,
                'social_facebook': 'https://www.facebook.com/greenbeardgardenandgift/',
                'social_instagram': 'https://www.instagram.com/greenbeard2020/'})
    for index, (name, url) in enumerate([
        ('Our Story', '/greenbeard#our-story'),
        ('Visit & Delivery', '/greenbeard#visit'),
    ]):
        menu = env['website.menu'].create({'name': name, 'url': url,
            'website_id': site.id, 'parent_id': site.menu_id.id, 'sequence': 40 + index})
        env['ir.model.data'].create({'module': MODULE, 'name': 'menu_%s' % index,
            'model': 'website.menu', 'res_id': menu.id, 'noupdate': True})
    products = env['product.template'].search([('greenbeard_catalogue', '=', True)])
    products.write({'company_id': company.id, 'website_id': site.id})
    pos = env['pos.config'].search([('company_id', '=', company.id)])
    pos.write({'receipt_header': 'Green Beard Garden & Gift Shop\n134 Mission Road, Freeport\n(868) 615-5323',
               'receipt_footer': 'Thank you for growing with Green Beard.\nDeveloped by Spxcorp Limited.'})
    params.set_param(SNAPSHOT, json.dumps(old))
    activate_native_catalogue(env)


def uninstall_hook(env):
    params = env['ir.config_parameter'].sudo()
    raw = params.get_param(SNAPSHOT)
    if raw:
        old = json.loads(raw)
        site = env['website'].browse(old['website_id']).exists()
        if site and site.homepage_url == '/greenbeard':
            site.write({'name': old['name'], 'homepage_url': old['homepage_url'], 'logo': old['logo']})
        params.search([('key', '=', SNAPSHOT)]).unlink()


def activate_native_catalogue(env):
    """One-time user-authorized publication of existing shared product records."""
    marker = MODULE + '.native_catalogue_v1'
    params = env['ir.config_parameter'].sudo()
    if params.get_param(marker):
        return
    references = env['ir.model.data'].search([
        ('module', '=', MODULE), ('model', '=', 'product.template'),
        ('name', '=like', 'rose_%'),
    ])
    products = env['product.template'].browse(references.mapped('res_id')).exists()
    for product in products:
        values = {'is_published': True, 'available_in_pos': True}
        if product.list_price <= 0:
            values['list_price'] = 250.0
            note = ('Starter selling price: 250.00 in the company currency, selected at the '
                    'owner’s request on 22 December 2026. This is not a price verified from '
                    'the business’s public posts. Adjust the price normally in Inventory.')
            values['description'] = (product.description or '') + '\n' + note
        if product.greenbeard_source_url and product.greenbeard_source_url not in (product.description or ''):
            values['description'] = (values.get('description', product.description) or '') + '\nSource photo: ' + product.greenbeard_source_url
        product.write(values)
    params.set_param(marker, True)
