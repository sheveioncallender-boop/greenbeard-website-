from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    greenbeard_catalogue = fields.Boolean('Greenbeard Catalogue', copy=False)
    greenbeard_price_verified = fields.Boolean('Price Verified', copy=False,
        help='Legacy source-review metadata; does not restrict normal Odoo product use.')
    greenbeard_source_url = fields.Char('Source Post', groups='base.group_user', copy=False)
    greenbeard_source_date = fields.Date('Source Date', groups='base.group_user', copy=False)
    greenbeard_review_notes = fields.Text('Catalogue Review Notes', groups='base.group_user')
    greenbeard_botanical_name = fields.Char('Botanical Name')
    greenbeard_light = fields.Char('Light Requirements')
    greenbeard_water = fields.Char('Watering Advice')
    greenbeard_care = fields.Text('Plant Care')
    greenbeard_pot_size = fields.Char('Pot Size')

