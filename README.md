# Green Beard Garden & Gift Shop — Odoo 19 Community

Spxcorp Limited's `greenbeard_shop` addon connects a branded website and plant catalogue to native Odoo eCommerce, Sales, Inventory, Purchase, Invoicing, Contacts and Point of Sale.

## Deployment

Connect this repository's **main** branch to **greenbeard.spxcorp.site** in CloudPepper Addons. Pull/update the repository and restart the instance. Update the Odoo Apps List and install **Greenbeard — Garden Shop & Website**. Keep the repository root as the addons path; `greenbeard_shop` is the installable folder. Configure the company currency as TTD before transactions. The target instance was configured in TTD on 22 December 2026.

Installation sets the default website homepage to `/greenbeard`, installs the client-supplied logo, fills the verified public company contact details and adds the Greenbeard catalogue menu. Native Odoo handles the shop, checkout, portal, quotations, stock and payments. Payment providers and delivery charges require business configuration before launch. The homepage states that delivery charges depend on location; it does not promise free delivery.

## Initial catalogue

Ten named rose varieties and their matching photos were sourced from Green Beard's public Facebook posts dated 17 November 2026. See `docs/product-sources.json`. **All ten start unpublished and unavailable in POS** because their current selling prices were not visible. Zero is an internal placeholder, not an advertised free price. No stock, costs, tax rates or sales were invented.

Go to **Greenbeard → Awaiting Review**, open each product and:

1. Confirm the current selling price, applicable tax treatment, pot size and current availability.
2. Enter the price and actual applicable taxes in Odoo. The imported records contain no tax assumptions.
3. Enter actual opening quantities through Inventory, if appropriate.
4. On the Greenbeard tab, select **Price Verified** after review.
5. Enable **Available in POS** and/or publish the item to the website.

Publication/POS activation is rejected if a catalogue product has no verified positive price. Updates preserve edited product data (`noupdate`). New products can be created using the native Odoo form. Source links and review notes are internal-user fields. Optional botanical name, pot size, light, watering and care fields appear on product pages when filled.

## Branding

The supplied 22 December logo is kept as `logo.webp` and a lossless PNG format copy for PDF compatibility. The banner and product photos are downloaded originals from the business's Facebook page. CSS controls responsive display without altering the image files. No generated plant photos are used. Footer credit: **Developed by Spxcorp Limited.** POS receipts use native Odoo receipt printing with branded company/header/footer details; test the actual printer separately.

## Validation and limitations

The GitHub Actions workflow installs the module on official Odoo 19 and PostgreSQL 16, runs publication/POS guard tests and checks the public homepage. See workflow results for runtime validation. Syntax checks alone do not establish a successful installation.

No external customer messages are sent. No payment gateway credentials are stored here. Uninstall restores the prior homepage when still owned by the module. Back up the database before uninstalling: Odoo can remove module-owned catalogue records, and custom product fields are removed. Native sales and accounting retention rules still apply.
