# Data model
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

92 entities, 82 with their own table. Fields, relations, enum values and repository queries per entity: [reference/data-model](reference/data-model.md).

## Core entities
The most connected entities and how they relate (one-to-many: `||--o{`).

Not drawn, because most entities point to them: `MerchantStore`.

```mermaid
erDiagram
  Country ||--o{ Zone : has
  Customer ||--o{ ProductReview : has
  Order ||--o{ OrderProduct : has
  Product ||--o{ ProductAvailability : has
  Product ||--o{ Category : has
  Product ||--o{ ProductVariant : has
  Product }o--|| Customer : has
  ProductAvailability }o--|| ProductVariant : has
  ProductReview }o--|| Product : has
  ShoppingCartItem }o--|| Product : has
  TaxRate }o--|| Country : has
  TaxRate }o--|| Zone : has
  ProductOption { string table "PRODUCT_OPTION" }
  ProductOptionValue { string table "PRODUCT_OPTION_VALUE" }
```

## All tables
| table | entity | meaning |
|---|---|---|
| `CATALOG` | [Catalog](reference/data-model.md#catalog) | a named, store-specific set of categories. |
| `CATALOG_ENTRY` | [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | one category placed in a catalog. |
| `CATEGORY` | [Category](reference/data-model.md#category) | a product category in a tree, per store. |
| `CATEGORY_DESCRIPTION` | [CategoryDescription](reference/data-model.md#categorydescription) | language-specific name and SEO text for a category. |
| `CONTENT` | [Content](reference/data-model.md#content) | a CMS page or box, per store. |
| `CONTENT_DESCRIPTION` | [ContentDescription](reference/data-model.md#contentdescription) | language-specific text of a content page or box. |
| `COUNTRY` | [Country](reference/data-model.md#country) | a country, identified by ISO code. |
| `COUNTRY_DESCRIPTION` | [CountryDescription](reference/data-model.md#countrydescription) | language-specific country name. |
| `CURRENCY` | [Currency](reference/data-model.md#currency) | a currency available to stores. |
| `CUSTOMER` | [Customer](reference/data-model.md#customer) | a shopper account per store, with addresses, groups and reviews. |
| `CUSTOMER_ATTRIBUTE` | [CustomerAttribute](reference/data-model.md#customerattribute) | a value chosen for a customer option. |
| `CUSTOMER_OPTIN` | [CustomerOptin](reference/data-model.md#customeroptin) | a customer's subscription to an opt-in such as a newsletter. |
| `CUSTOMER_OPTION` | [CustomerOption](reference/data-model.md#customeroption) | a store-defined extra customer field. |
| `CUSTOMER_OPTION_DESC` | [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | language-specific name of a customer option. |
| `CUSTOMER_OPTION_SET` | [CustomerOptionSet](reference/data-model.md#customeroptionset) | links a customer option to its allowed values. |
| `CUSTOMER_OPTION_VALUE` | [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | a possible value of a customer option. |
| `CUSTOMER_OPT_VAL_DESCRIPTION` | [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | language-specific name of a customer option value. |
| `CUSTOMER_REVIEW` | [CustomerReview](reference/data-model.md#customerreview) | a review written about a customer. |
| `CUSTOMER_REVIEW_DESCRIPTION` | [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | language-specific text of a customer review. |
| `FILE_HISTORY` | [FileHistory](reference/data-model.md#filehistory) | record of file downloads or uploads (inferred from the name). |
| `GEOZONE` | [GeoZone](reference/data-model.md#geozone) | a geographic grouping of zones. |
| `GEOZONE_DESCRIPTION` | [GeoZoneDescription](reference/data-model.md#geozonedescription) | language-specific name of a geo zone. |
| `LANGUAGE` | [Language](reference/data-model.md#language) | a language with code and sort order. |
| `MANUFACTURER` | [Manufacturer](reference/data-model.md#manufacturer) | a product brand or maker, per store. |
| `MANUFACTURER_DESCRIPTION` | [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | language-specific manufacturer name and text. |
| `MERCHANT_CONFIGURATION` | [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | per-store key and value settings, including encrypted module configs. |
| `MERCHANT_LOG` | [MerchantLog](reference/data-model.md#merchantlog) | per-store log entries, written by shipping quotes. |
| `MERCHANT_STORE` | [MerchantStore](reference/data-model.md#merchantstore) | a store or retailer, with parent, languages, currency and address. |
| `MODULE_CONFIGURATION` | [IntegrationModule](reference/data-model.md#integrationmodule) | a payment or shipping module definition. |
| `OPTIN` | [Optin](reference/data-model.md#optin) | a store-defined opt-in type such as a newsletter. |
| `ORDERS` | [Order](reference/data-model.md#order) | a placed order with status, totals, addresses, payment and products. |
| `ORDER_ACCOUNT` | [OrderAccount](reference/data-model.md#orderaccount) | a recurring or account-based order record (inferred from the name). |
| `ORDER_ACCOUNT_PRODUCT` | [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | a product line on an order account. |
| `ORDER_ATTRIBUTE` | [OrderAttribute](reference/data-model.md#orderattribute) | an extra key and value on an order. |
| `ORDER_PRODUCT` | [OrderProduct](reference/data-model.md#orderproduct) | one product line on an order. |
| `ORDER_PRODUCT_ATTRIBUTE` | [OrderProductAttribute](reference/data-model.md#orderproductattribute) | an option chosen for an order line. |
| `ORDER_PRODUCT_DOWNLOAD` | [OrderProductDownload](reference/data-model.md#orderproductdownload) | a download entitlement for a digital order line. |
| `ORDER_PRODUCT_PRICE` | [OrderProductPrice](reference/data-model.md#orderproductprice) | a price component of an order line. |
| `ORDER_STATUS_HISTORY` | [OrderStatusHistory](reference/data-model.md#orderstatushistory) | one status change on an order, with notify flag. |
| `ORDER_TOTAL` | [OrderTotal](reference/data-model.md#ordertotal) | one total line on an order, such as subtotal, tax or shipping. |
| `PERMISSION` | [Permission](reference/data-model.md#permission) | a named permission assigned to groups. |
| `PRODUCT` | [Product](reference/data-model.md#product) | a sellable item with SKU, dimensions, categories, images and variants. |
| `PRODUCT_ATTRIBUTE` | [ProductAttribute](reference/data-model.md#productattribute) | an option value attached to a product, selectable or display-only. |
| `PRODUCT_AVAILABILITY` | [ProductAvailability](reference/data-model.md#productavailability) | stock and order limits for a product or variant, with prices. |
| `PRODUCT_DESCRIPTION` | [ProductDescription](reference/data-model.md#productdescription) | language-specific product name, text and SEO fields. |
| `PRODUCT_DIGITAL` | [DigitalProduct](reference/data-model.md#digitalproduct) | a downloadable file attached to a product. |
| `PRODUCT_IMAGE` | [ProductImage](reference/data-model.md#productimage) | a product image or video URL with order and default flag. |
| `PRODUCT_IMAGE_DESCRIPTION` | [ProductImageDescription](reference/data-model.md#productimagedescription) | language-specific text of a product image. |
| `PRODUCT_OPTION` | [ProductOption](reference/data-model.md#productoption) | an option such as size or color, per store. |
| `PRODUCT_OPTION_DESC` | [ProductOptionDescription](reference/data-model.md#productoptiondescription) | language-specific name of a product option. |
| `PRODUCT_OPTION_SET` | [ProductOptionSet](reference/data-model.md#productoptionset) | a set of options and values tied to product types. |
| `PRODUCT_OPTION_VALUE` | [ProductOptionValue](reference/data-model.md#productoptionvalue) | a value of an option, such as red or large. |
| `PRODUCT_OPTION_VALUE_DESCRIPTION` | [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | language-specific name of an option value. |
| `PRODUCT_PRICE` | [ProductPrice](reference/data-model.md#productprice) | a price for an availability record, with code and discount. |
| `PRODUCT_PRICE_DESCRIPTION` | [ProductPriceDescription](reference/data-model.md#productpricedescription) | language-specific price label and appender. |
| `PRODUCT_RELATIONSHIP` | [ProductRelationship](reference/data-model.md#productrelationship) | links products to related products or named groups. |
| `PRODUCT_REVIEW` | [ProductReview](reference/data-model.md#productreview) | a customer's review of a product. |
| `PRODUCT_REVIEW_DESCRIPTION` | [ProductReviewDescription](reference/data-model.md#productreviewdescription) | language-specific text of a product review. |
| `PRODUCT_TYPE` | [ProductType](reference/data-model.md#producttype) | a product classification, per store. |
| `PRODUCT_TYPE_DESCRIPTION` | [ProductTypeDescription](reference/data-model.md#producttypedescription) | language-specific name of a product type. |
| `PRODUCT_VARIANT` | [ProductVariant](reference/data-model.md#productvariant) | a v2 sellable variant of a product with its own SKU. |
| `PRODUCT_VARIANT_GROUP` | [ProductVariantGroup](reference/data-model.md#productvariantgroup) | a group of variants sharing images. |
| `PRODUCT_VARIATION` | [ProductVariation](reference/data-model.md#productvariation) | an option and value pair defining a variant. |
| `PRODUCT_VAR_IMAGE` | [ProductVariantImage](reference/data-model.md#productvariantimage) | an image attached to a variant group. |
| `PRODUCT_VAR_IMAGE_DESCRIPTION` | [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | language-specific text of a variant image. |
| `SHIPING_ORIGIN` | [ShippingOrigin](reference/data-model.md#shippingorigin) | the store's ship-from address. |
| `SHIPPING_QUOTE` | [Quote](reference/data-model.md#quote) | a stored shipping quote for a cart or order. |
| `SHOPPING_CART` | [ShoppingCart](reference/data-model.md#shoppingcart) | a cart identified by code, optionally tied to a customer. |
| `SHOPPING_CART_ATTR_ITEM` | [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | an option chosen on a cart item. |
| `SHOPPING_CART_ITEM` | [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | one product line in a cart, with quantity and price. |
| `SM_GROUP` | [Group](reference/data-model.md#group) | a security group of users or customers with permissions. |
| `SM_TRANSACTION` | [Transaction](reference/data-model.md#transaction) | a payment transaction on an order, with type and amount. |
| `SYSTEM_CONFIGURATION` | [SystemConfiguration](reference/data-model.md#systemconfiguration) | global key and value settings. |
| `SYSTEM_NOTIFICATION` | [SystemNotification](reference/data-model.md#systemnotification) | a system-wide notification message. |
| `TAX_CLASS` | [TaxClass](reference/data-model.md#taxclass) | a tax category applied to products. |
| `TAX_RATE` | [TaxRate](reference/data-model.md#taxrate) | a tax rate for a class, country and zone. |
| `TAX_RATE_DESCRIPTION` | [TaxRateDescription](reference/data-model.md#taxratedescription) | language-specific name of a tax rate. |
| `USERCONNECTION` | [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | social login connection with a composite key; table `USERCONNECTION`. |
| `USERS` | [User](reference/data-model.md#user) | an admin user with groups and store. |
| `UserConnection` | [UserConnection](reference/data-model.md#userconnection) | a social login connection; table `UserConnection`. |
| `ZONE` | [Zone](reference/data-model.md#zone) | a state or province within a country. |
| `ZONE_DESCRIPTION` | [ZoneDescription](reference/data-model.md#zonedescription) | language-specific name of a zone. |
