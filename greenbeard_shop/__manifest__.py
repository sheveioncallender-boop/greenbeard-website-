{
    'name': 'Greenbeard — Garden Shop & Website',
    'version': '19.0.1.1.0',
    'category': 'Website/eCommerce',
    'summary': 'Green Beard website, plant catalogue and retail setup',
    'author': 'Spxcorp Limited',
    'license': 'LGPL-3',
    'depends': ['website_sale_stock', 'sale_management', 'purchase_stock', 'point_of_sale', 'contacts'],
    'data': ['data/catalog.xml', 'views/product.xml', 'views/website.xml'],
    'assets': {
        'web._assets_primary_variables': [('prepend', 'greenbeard_shop/static/src/css/brand_variables.scss')],
        'web.assets_backend': ['greenbeard_shop/static/src/css/backend.scss'],
        'web.assets_frontend': ['greenbeard_shop/static/src/css/website.scss'],
    },
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'application': True,
    'installable': True,
}
