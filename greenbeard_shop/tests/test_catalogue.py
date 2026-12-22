from odoo.tests import TransactionCase, HttpCase, tagged


@tagged('post_install', '-at_install')
class TestCatalogue(TransactionCase):
    def test_products_are_shared_with_website_and_pos(self):
        products = self.env['product.template'].search([('greenbeard_catalogue', '=', True)])
        self.assertEqual(len(products), 10)
        for product in products:
            self.assertTrue(product.image_1920)
            self.assertTrue(product.is_published)
            self.assertTrue(product.available_in_pos)
            self.assertEqual(product.list_price, 250)
            self.assertEqual(product.qty_available, 0)
        self.assertFalse(self.env.ref('greenbeard_shop.menu_root').active)
        self.assertFalse(self.env.ref('greenbeard_shop.product_form').active)

    def test_native_price_edit_does_not_require_custom_approval(self):
        product = self.env.ref('greenbeard_shop.rose_claire_austin')
        product.write({'greenbeard_price_verified': False, 'list_price': 275,
                       'is_published': True, 'available_in_pos': True})
        self.assertEqual(product.list_price, 275)
        from ..hooks import activate_native_catalogue
        before_ids = self.env['product.template'].search([]).ids
        activate_native_catalogue(self.env)
        self.assertEqual(product.list_price, 275)
        self.assertEqual(before_ids, self.env['product.template'].search([]).ids)

    def test_existing_catalogue_is_upgraded_without_duplicates(self):
        from ..hooks import activate_native_catalogue
        self.env['ir.config_parameter'].search([
            ('key', '=', 'greenbeard_shop.native_catalogue_v1')]).unlink()
        product = self.env.ref('greenbeard_shop.rose_claire_austin')
        product.write({'list_price': 0, 'is_published': False, 'available_in_pos': False})
        before_ids = self.env['product.template'].search([]).ids
        activate_native_catalogue(self.env)
        self.assertEqual(before_ids, self.env['product.template'].search([]).ids)
        self.assertEqual(product.list_price, 250)
        self.assertTrue(product.is_published)
        self.assertTrue(product.available_in_pos)

    def test_setup_is_idempotent(self):
        from ..hooks import post_init_hook
        site = self.env.ref('website.default_website')
        site.name = 'Edited Shop Name'
        product = self.env.ref('greenbeard_shop.rose_claire_austin')
        product.list_price = 125
        before = self.env['website.menu'].search_count([('website_id', '=', site.id)])
        post_init_hook(self.env)
        self.assertEqual(site.name, 'Edited Shop Name')
        self.assertEqual(product.list_price, 125)
        self.assertEqual(before, self.env['website.menu'].search_count([('website_id', '=', site.id)]))


@tagged('post_install', '-at_install')
class TestHomepage(HttpCase):
    def test_homepage_renders_with_shared_products(self):
        response = self.url_open('/greenbeard')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Make room', response.text)
        self.assertIn('Developed by Spxcorp Limited.', response.text)
        self.assertIn('Rose — Thomas', response.text)

    def test_contact_page_has_real_details_and_native_form(self):
        response = self.url_open('/contactus')
        self.assertEqual(response.status_code, 200)
        self.assertIn('gb-contact-hero', response.text)
        self.assertIn('sansoucitrading@gmail.com', response.text)
        self.assertIn('/website/form/', response.text)
        self.assertNotIn('555-555', response.text)
        self.assertNotIn('Fake Buena Vista', response.text)

    def test_public_shop_shows_shared_products(self):
        response = self.url_open('/shop')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Rose — Claire Austin', response.text)
        self.assertIn('Rose — Thomas', response.text)
