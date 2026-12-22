# Green Beard Garden & Gift Shop — Odoo 19 Community

Spxcorp Limited's `greenbeard_shop` addon connects a branded website and plant catalogue to native Odoo eCommerce, Sales, Inventory, Purchase, Invoicing, Contacts and Point of Sale.

## Deployment

Connect this repository's **main** branch to **greenbeard.spxcorp.site** in CloudPepper Addons. Pull/update the repository and restart the instance. Update the Odoo Apps List and install **Greenbeard — Garden Shop & Website**. Keep the repository root as the addons path; `greenbeard_shop` is the installable folder. Configure the company currency as TTD before transactions. The target instance was configured in TTD on 22 December 2026.

Installation sets the default website homepage to `/greenbeard`, installs the client-supplied logo, fills the verified public company contact details and adds the Greenbeard catalogue menu. Native Odoo handles the shop, checkout, portal, quotations, stock and payments. Payment providers and delivery charges require business configuration before launch. The homepage states that delivery charges depend on location; it does not promise free delivery.

## Shared native products

The ten rose records are native `product.template` records shared by Inventory, Sales, Website and POS. The separate Greenbeard product menu and approval tab are inactive. There is no price-verification constraint. Use **Inventory → Products → Products** to manage the photos, price, stock, website publication and Point of Sale checkbox on the same record.

On 22 December 2026 the owner requested starter prices and availability on both Website and POS. The version 19.0.1.2.0 migration publishes the existing ten records and enables them in POS, assigning **TT$250.00 each** on the TTD target instance where the prior price was zero. Any already-positive price is preserved. These are owner-requested starter prices, not verified public-post prices. The note and original image source are recorded in each product’s internal notes. Normal edits and future upgrades preserve those prices. No stock quantities or tax rates were invented. Online stock restrictions remain native Odoo behaviour until actual stock is entered.

The upgrade updates the existing IDs; it does not duplicate products. The code addon supplies website/back-office branding and assets; it is no longer shown as a separate product-management app. Do not uninstall it to remove a product menu, because the website and logo depend on these assets.

## Branding

The supplied 22 December logo is kept as `logo.webp` and a lossless PNG format copy for PDF compatibility. The banner and product photos are downloaded originals from the business's Facebook page. CSS controls responsive display without altering the image files. No generated plant photos are used. Footer credit: **Developed by Spxcorp Limited.** POS receipts use native Odoo receipt printing with branded company/header/footer details; test the actual printer separately.

## Validation and limitations

The GitHub Actions workflow installs the module on official Odoo 19 and PostgreSQL 16, checks native product editing and shared Website/POS availability and checks the public homepage. See workflow results for runtime validation. Syntax checks alone do not establish a successful installation.

No external customer messages are sent. No payment gateway credentials are stored here. Uninstall restores the prior homepage when still owned by the module. Back up the database before uninstalling: Odoo can remove module-owned catalogue records, and custom product fields are removed. Native sales and accounting retention rules still apply.
