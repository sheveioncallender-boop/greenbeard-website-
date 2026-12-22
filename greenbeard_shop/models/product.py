from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    greenbeard_catalogue = fields.Boolean('Greenbeard Catalogue', copy=False)
    greenbeard_price_verified = fields.Boolean('Price Verified', copy=False,
        help='Confirm the current selling price and tax treatment before enabling this item in the shop or POS.')
    greenbeard_source_url = fields.Char('Source Post', groups='base.group_user', copy=False)
    greenbeard_source_date = fields.Date('Source Date', groups='base.group_user', copy=False)
    greenbeard_review_notes = fields.Text('Catalogue Review Notes', groups='base.group_user')
    greenbeard_botanical_name = fields.Char('Botanical Name')
    greenbeard_light = fields.Char('Light Requirements')
    greenbeard_water = fields.Char('Watering Advice')
    greenbeard_care = fields.Text('Plant Care')
    greenbeard_pot_size = fields.Char('Pot Size')

    @api.constrains('greenbeard_catalogue', 'greenbeard_price_verified', 'list_price',
                    'is_published', 'available_in_pos')
    def _check_greenbeard_publication(self):
        for product in self:
            if product.greenbeard_catalogue and (product.is_published or product.available_in_pos):
                if not product.greenbeard_price_verified or product.list_price <= 0:
                    raise ValidationError(_(
                        'Set a positive selling price and confirm Price Verified on the Greenbeard tab '
                        'before publishing this product or making it available in POS.'))
