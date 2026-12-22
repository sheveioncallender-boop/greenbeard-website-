from odoo import api, models


class PosConfig(models.Model):
    _inherit = 'pos.config'

    @api.model_create_multi
    def create(self, vals_list):
        configs = super().create(vals_list)
        for config in configs:
            if self.env['website'].sudo().search_count([
                ('company_id', '=', config.company_id.id), ('greenbeard_brand', '=', True)
            ]):
                config.write({
                    'receipt_header': 'Green Beard Garden & Gift Shop\n134 Mission Road, Freeport\n(868) 615-5323',
                    'receipt_footer': 'Thank you for growing with Green Beard.\nDeveloped by Spxcorp Limited.',
                })
        return configs
