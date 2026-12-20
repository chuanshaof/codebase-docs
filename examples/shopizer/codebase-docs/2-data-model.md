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
| `CATALOG` | [Catalog](reference/data-model.md#catalog) | Named catalog grouping categories for a store. |
| `CATALOG_ENTRY` | [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | Link of a category into a catalog. |
| `CATEGORY` | [Category](reference/data-model.md#category) | Product category in a tree per store. |
| `CATEGORY_DESCRIPTION` | [CategoryDescription](reference/data-model.md#categorydescription) | Category name and text per language. |
| `CONTENT` | [Content](reference/data-model.md#content) | Content page, box or file record. |
| `CONTENT_DESCRIPTION` | [ContentDescription](reference/data-model.md#contentdescription) | Content text and SEO fields per language. |
| `COUNTRY` | [Country](reference/data-model.md#country) | Country reference data. |
| `COUNTRY_DESCRIPTION` | [CountryDescription](reference/data-model.md#countrydescription) | Country name per language. |
| `CURRENCY` | [Currency](reference/data-model.md#currency) | Currency reference data. |
| `CUSTOMER` | [Customer](reference/data-model.md#customer) | Shopper account with addresses, groups and reviews. |
| `CUSTOMER_ATTRIBUTE` | [CustomerAttribute](reference/data-model.md#customerattribute) | Value of a custom customer option. |
| `CUSTOMER_OPTIN` | [CustomerOptin](reference/data-model.md#customeroptin) | Customer subscription to an opt-in. |
| `CUSTOMER_OPTION` | [CustomerOption](reference/data-model.md#customeroption) | Custom field definition for customers. |
| `CUSTOMER_OPTION_DESC` | [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | Customer option name per language. |
| `CUSTOMER_OPTION_SET` | [CustomerOptionSet](reference/data-model.md#customeroptionset) | Links customer options to values. |
| `CUSTOMER_OPTION_VALUE` | [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | Allowed value for a customer option. |
| `CUSTOMER_OPT_VAL_DESCRIPTION` | [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | Customer option value name per language. |
| `CUSTOMER_REVIEW` | [CustomerReview](reference/data-model.md#customerreview) | Review about a customer. |
| `CUSTOMER_REVIEW_DESCRIPTION` | [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | Customer review text per language. |
| `FILE_HISTORY` | [FileHistory](reference/data-model.md#filehistory) | History of stored files. |
| `GEOZONE` | [GeoZone](reference/data-model.md#geozone) | Geographic zone grouping. |
| `GEOZONE_DESCRIPTION` | [GeoZoneDescription](reference/data-model.md#geozonedescription) | Geo zone name per language. |
| `LANGUAGE` | [Language](reference/data-model.md#language) | Supported language. |
| `MANUFACTURER` | [Manufacturer](reference/data-model.md#manufacturer) | Product brand or maker. |
| `MANUFACTURER_DESCRIPTION` | [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | Manufacturer name per language. |
| `MERCHANT_CONFIGURATION` | [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | Store setting value, including encrypted module configuration. |
| `MERCHANT_LOG` | [MerchantLog](reference/data-model.md#merchantlog) | Store-level log entry, for example module errors. |
| `MERCHANT_STORE` | [MerchantStore](reference/data-model.md#merchantstore) | A store with address, languages, currency and parent store. |
| `MODULE_CONFIGURATION` | [IntegrationModule](reference/data-model.md#integrationmodule) | Available payment or shipping module definition. |
| `OPTIN` | [Optin](reference/data-model.md#optin) | Opt-in campaign such as a newsletter. |
| `ORDERS` | [Order](reference/data-model.md#order) | Placed order with totals, addresses, status and products. |
| `ORDER_ACCOUNT` | [OrderAccount](reference/data-model.md#orderaccount) | Recurring billing account for an order. |
| `ORDER_ACCOUNT_PRODUCT` | [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | Product line in an order account. |
| `ORDER_ATTRIBUTE` | [OrderAttribute](reference/data-model.md#orderattribute) | Extra key-value data on an order. |
| `ORDER_PRODUCT` | [OrderProduct](reference/data-model.md#orderproduct) | Product line in an order. |
| `ORDER_PRODUCT_ATTRIBUTE` | [OrderProductAttribute](reference/data-model.md#orderproductattribute) | Chosen option on an order line. |
| `ORDER_PRODUCT_DOWNLOAD` | [OrderProductDownload](reference/data-model.md#orderproductdownload) | Download right for a digital order line. |
| `ORDER_PRODUCT_PRICE` | [OrderProductPrice](reference/data-model.md#orderproductprice) | Price detail of an order line. |
| `ORDER_STATUS_HISTORY` | [OrderStatusHistory](reference/data-model.md#orderstatushistory) | Status change entry for an order. |
| `ORDER_TOTAL` | [OrderTotal](reference/data-model.md#ordertotal) | Subtotal, tax, shipping or total line of an order. |
| `PERMISSION` | [Permission](reference/data-model.md#permission) | Named permission granted to groups. |
| `PRODUCT` | [Product](reference/data-model.md#product) | Sellable item with descriptions, images, stock, options and variants. |
| `PRODUCT_ATTRIBUTE` | [ProductAttribute](reference/data-model.md#productattribute) | Option value attached to a product, with price adjustment. |
| `PRODUCT_AVAILABILITY` | [ProductAvailability](reference/data-model.md#productavailability) | Stock and quantity limits for a product or variant. |
| `PRODUCT_DESCRIPTION` | [ProductDescription](reference/data-model.md#productdescription) | Product name and text per language. |
| `PRODUCT_DIGITAL` | [DigitalProduct](reference/data-model.md#digitalproduct) | Downloadable file attached to a product. |
| `PRODUCT_IMAGE` | [ProductImage](reference/data-model.md#productimage) | Product image or video link. |
| `PRODUCT_IMAGE_DESCRIPTION` | [ProductImageDescription](reference/data-model.md#productimagedescription) | Image alt text per language. |
| `PRODUCT_OPTION` | [ProductOption](reference/data-model.md#productoption) | Option such as size or color. |
| `PRODUCT_OPTION_DESC` | [ProductOptionDescription](reference/data-model.md#productoptiondescription) | Option name per language. |
| `PRODUCT_OPTION_SET` | [ProductOptionSet](reference/data-model.md#productoptionset) | Set of options and values for a product type. |
| `PRODUCT_OPTION_VALUE` | [ProductOptionValue](reference/data-model.md#productoptionvalue) | Value of an option such as red or large. |
| `PRODUCT_OPTION_VALUE_DESCRIPTION` | [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | Option value name per language. |
| `PRODUCT_PRICE` | [ProductPrice](reference/data-model.md#productprice) | Price of an availability record, with specials. |
| `PRODUCT_PRICE_DESCRIPTION` | [ProductPriceDescription](reference/data-model.md#productpricedescription) | Price label per language. |
| `PRODUCT_RELATIONSHIP` | [ProductRelationship](reference/data-model.md#productrelationship) | Link between products or a product group. |
| `PRODUCT_REVIEW` | [ProductReview](reference/data-model.md#productreview) | Customer review of a product. |
| `PRODUCT_REVIEW_DESCRIPTION` | [ProductReviewDescription](reference/data-model.md#productreviewdescription) | Product review text per language. |
| `PRODUCT_TYPE` | [ProductType](reference/data-model.md#producttype) | Product classification. |
| `PRODUCT_TYPE_DESCRIPTION` | [ProductTypeDescription](reference/data-model.md#producttypedescription) | Product type name per language. |
| `PRODUCT_VARIANT` | [ProductVariant](reference/data-model.md#productvariant) | Sellable variant of a product with its own SKU. |
| `PRODUCT_VARIANT_GROUP` | [ProductVariantGroup](reference/data-model.md#productvariantgroup) | Group of variants sharing images. |
| `PRODUCT_VARIATION` | [ProductVariation](reference/data-model.md#productvariation) | Option and value pair defining a variant. |
| `PRODUCT_VAR_IMAGE` | [ProductVariantImage](reference/data-model.md#productvariantimage) | Image of a variant group. |
| `PRODUCT_VAR_IMAGE_DESCRIPTION` | [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | Variant image text per language. |
| `SHIPING_ORIGIN` | [ShippingOrigin](reference/data-model.md#shippingorigin) | Store's ship-from address. |
| `SHIPPING_QUOTE` | [Quote](reference/data-model.md#quote) | Stored shipping quote for a cart or order. |
| `SHOPPING_CART` | [ShoppingCart](reference/data-model.md#shoppingcart) | Shopper cart identified by a code. |
| `SHOPPING_CART_ATTR_ITEM` | [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | Chosen option on a cart item. |
| `SHOPPING_CART_ITEM` | [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | Product line in a cart. |
| `SM_GROUP` | [Group](reference/data-model.md#group) | Security group with permissions. |
| `SM_TRANSACTION` | [Transaction](reference/data-model.md#transaction) | Payment transaction on an order. |
| `SYSTEM_CONFIGURATION` | [SystemConfiguration](reference/data-model.md#systemconfiguration) | Global system setting. |
| `SYSTEM_NOTIFICATION` | [SystemNotification](reference/data-model.md#systemnotification) | Global system notification. |
| `TAX_CLASS` | [TaxClass](reference/data-model.md#taxclass) | Tax category assigned to products. |
| `TAX_RATE` | [TaxRate](reference/data-model.md#taxrate) | Tax percentage per country, zone and class. |
| `TAX_RATE_DESCRIPTION` | [TaxRateDescription](reference/data-model.md#taxratedescription) | Tax rate name per language. |
| `USERCONNECTION` | [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | Social connection base with composite key. |
| `USERS` | [User](reference/data-model.md#user) | Admin user with groups and store. |
| `UserConnection` | [UserConnection](reference/data-model.md#userconnection) | Social login connection row. |
| `ZONE` | [Zone](reference/data-model.md#zone) | State or province reference data. |
| `ZONE_DESCRIPTION` | [ZoneDescription](reference/data-model.md#zonedescription) | Zone name per language. |
