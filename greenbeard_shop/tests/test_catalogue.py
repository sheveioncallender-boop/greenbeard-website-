from odoo.tests import TransactionCase, HttpCase, tagged
from odoo.exceptions import ValidationError


@tagged('post_install', '-at_install')
class TestCatalogue(TransactionCase):
    def test_imports_have_photos_and_no_invented_prices_or_stock(self):
        products = self.env['product.template'].search([('greenbeard_catalogue', '=', True)])
        self.assertEqual(len(products), 10)
        for product in products:
            self.assertTrue(product.image_1920)
            self.assertTrue(product.greenbeard_source_url)
            self.assertFalse(product.is_published)
            self.assertFalse(product.available_in_pos)
            self.assertFalse(product.greenbeard_price_verified)
            self.assertEqual(product.list_price, 0)
            self.assertEqual(product.qty_available, 0)

    def test_pending_price_cannot_be_published_or_used_in_pos(self):
        product = self.env.ref('greenbeard_shop.rose_claire_austin')
        for values in ({'is_published': True}, {'available_in_pos': True},
                       {'greenbeard_price_verified': True, 'is_published': True}):
            with self.assertRaises(ValidationError), self.cr.savepoint():
                product.write(values)
        product.write({'list_price': 100, 'greenbeard_price_verified': True,
                       'is_published': True, 'available_in_pos': True})
        self.assertTrue(product.is_published)
        with self.assertRaises(ValidationError), self.cr.savepoint():
            product.write({'list_price': 0})
        product.write({'is_published': False, 'available_in_pos': False,
                       'greenbeard_price_verified': False})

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
    def test_homepage_renders_without_publishing_pending_products(self):
        response = self.url_open('/greenbeard')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Make room', response.text)
        self.assertIn('Developed by Spxcorp Limited.', response.text)
        self.assertNotIn('Rose — Claire Austin', response.text)

    def test_contact_page_has_real_details_and_native_form(self):
        response = self.url_open('/contactus')
        self.assertEqual(response.status_code, 200)
        self.assertIn('gb-contact-hero', response.text)
        self.assertIn('sansoucitrading@gmail.com', response.text)
        self.assertIn('/website/form/', response.text)
        self.assertNotIn('555-555', response.text)
        self.assertNotIn('Fake Buena Vista', response.text)

    def test_public_shop_hides_pending_prices_and_products(self):
        response = self.url_open('/shop')
        self.assertEqual(response.status_code, 200)
        self.assertNotIn('Rose — Claire Austin', response.text)
        self.assertNotIn('Rose — Thomas', response.text)
