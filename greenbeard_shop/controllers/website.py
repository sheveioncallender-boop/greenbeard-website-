from odoo import http
from odoo.http import request


class GreenbeardWebsite(http.Controller):
    @http.route('/greenbeard', type='http', auth='public', website=True, sitemap=True)
    def home(self, **kwargs):
        if not request.website.greenbeard_brand:
            return request.not_found()
        # No sudo: preserve the native website/company/product access rules.
        products = request.env['product.template'].search([
            ('greenbeard_catalogue', '=', True),
            ('greenbeard_price_verified', '=', True),
            ('is_published', '=', True), ('sale_ok', '=', True),
            ('website_id', 'in', [False, request.website.id]),
            ('company_id', 'in', [False, request.website.company_id.id]),
        ], limit=8, order='website_sequence, id')
        return request.render('greenbeard_shop.home', {'featured_products': products})

    @http.route('/greenbeard/thanks', type='http', auth='public', website=True, sitemap=False)
    def thanks(self, **kwargs):
        if not request.website.greenbeard_brand:
            return request.not_found()
        return request.render('greenbeard_shop.contact_thanks')
