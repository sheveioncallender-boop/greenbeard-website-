from odoo import api, SUPERUSER_ID
from odoo.addons.greenbeard_shop.hooks import activate_native_catalogue


def migrate(cr, version):
    activate_native_catalogue(api.Environment(cr, SUPERUSER_ID, {}))
