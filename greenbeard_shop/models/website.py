from odoo import fields, models


class Website(models.Model):
    _inherit = 'website'

    greenbeard_brand = fields.Boolean(copy=False)
