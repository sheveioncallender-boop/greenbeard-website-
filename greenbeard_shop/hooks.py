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
                'homepage_url': '/greenbeard', 'greenbeard_brand': True,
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
    if not pos:
        pos = env['pos.config'].with_company(company).create({'name': 'Greenbeard Shop'})
    pos.write({'receipt_header': 'Green Beard Garden & Gift Shop\n134 Mission Road, Freeport\n(868) 615-5323',
               'receipt_footer': 'Thank you for growing with Green Beard.\nDeveloped by Spxcorp Limited.'})
    params.set_param(SNAPSHOT, json.dumps(old))


def uninstall_hook(env):
    params = env['ir.config_parameter'].sudo()
    raw = params.get_param(SNAPSHOT)
    if raw:
        old = json.loads(raw)
        site = env['website'].browse(old['website_id']).exists()
        if site and site.homepage_url == '/greenbeard':
            site.write({'name': old['name'], 'homepage_url': old['homepage_url'], 'logo': old['logo']})
        params.search([('key', '=', SNAPSHOT)]).unlink()
