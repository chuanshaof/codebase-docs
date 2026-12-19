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
| `CATALOG` | [Catalog](reference/data-model.md#catalog) | named product catalog of a store (table CATALOG). |
| `CATALOG_ENTRY` | [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | link between a catalog and a category (CATALOG_ENTRY). |
| `CATEGORY` | [Category](reference/data-model.md#category) | node in the category tree, with parent and lineage. |
| `CATEGORY_DESCRIPTION` | [CategoryDescription](reference/data-model.md#categorydescription) | per-language category name and URL. |
| `CONTENT` | [Content](reference/data-model.md#content) | page or box of store content. |
| `CONTENT_DESCRIPTION` | [ContentDescription](reference/data-model.md#contentdescription) | per-language content text and title. |
| `COUNTRY` | [Country](reference/data-model.md#country) | country reference record. |
| `COUNTRY_DESCRIPTION` | [CountryDescription](reference/data-model.md#countrydescription) | per-language country name. |
| `CURRENCY` | [Currency](reference/data-model.md#currency) | currency reference record. |
| `CUSTOMER` | [Customer](reference/data-model.md#customer) | shopper account with addresses, groups and reviews. |
| `CUSTOMER_ATTRIBUTE` | [CustomerAttribute](reference/data-model.md#customerattribute) | value of a custom customer option. |
| `CUSTOMER_OPTIN` | [CustomerOptin](reference/data-model.md#customeroptin) | customer's newsletter or opt-in subscription. |
| `CUSTOMER_OPTION` | [CustomerOption](reference/data-model.md#customeroption) | definition of a custom customer field. |
| `CUSTOMER_OPTION_DESC` | [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | per-language name of a customer option. |
| `CUSTOMER_OPTION_SET` | [CustomerOptionSet](reference/data-model.md#customeroptionset) | links customer options to option values. |
| `CUSTOMER_OPTION_VALUE` | [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | allowed value of a customer option. |
| `CUSTOMER_OPT_VAL_DESCRIPTION` | [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | per-language name of a customer option value. |
| `CUSTOMER_REVIEW` | [CustomerReview](reference/data-model.md#customerreview) | review given by one customer about another. |
| `CUSTOMER_REVIEW_DESCRIPTION` | [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | per-language review text. |
| `FILE_HISTORY` | [FileHistory](reference/data-model.md#filehistory) | (inferred) record of uploaded file events. |
| `GEOZONE` | [GeoZone](reference/data-model.md#geozone) | geographic zone group. |
| `GEOZONE_DESCRIPTION` | [GeoZoneDescription](reference/data-model.md#geozonedescription) | per-language geo zone name. |
| `LANGUAGE` | [Language](reference/data-model.md#language) | supported language of the platform. |
| `MANUFACTURER` | [Manufacturer](reference/data-model.md#manufacturer) | product brand or maker. |
| `MANUFACTURER_DESCRIPTION` | [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | per-language manufacturer name and text. |
| `MERCHANT_CONFIGURATION` | [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | per-store setting or module configuration, stored as key and value. |
| `MERCHANT_LOG` | [MerchantLog](reference/data-model.md#merchantlog) | per-store log entries, written during shipping quotes. |
| `MERCHANT_STORE` | [MerchantStore](reference/data-model.md#merchantstore) | a store, possibly with parent and child stores. |
| `MODULE_CONFIGURATION` | [IntegrationModule](reference/data-model.md#integrationmodule) | available payment or shipping module definition (MODULE_CONFIGURATION). |
| `OPTIN` | [Optin](reference/data-model.md#optin) | opt-in campaign definition of a store. |
| `ORDERS` | [Order](reference/data-model.md#order) | purchase with totals, addresses, status and payment info. |
| `ORDER_ACCOUNT` | [OrderAccount](reference/data-model.md#orderaccount) | (inferred) account record linked to an order. |
| `ORDER_ACCOUNT_PRODUCT` | [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | (inferred) product line linked to an order account. |
| `ORDER_ATTRIBUTE` | [OrderAttribute](reference/data-model.md#orderattribute) | extra key and value on an order. |
| `ORDER_PRODUCT` | [OrderProduct](reference/data-model.md#orderproduct) | product line copied into an order. |
| `ORDER_PRODUCT_ATTRIBUTE` | [OrderProductAttribute](reference/data-model.md#orderproductattribute) | option chosen for an order line. |
| `ORDER_PRODUCT_DOWNLOAD` | [OrderProductDownload](reference/data-model.md#orderproductdownload) | download link for a digital order line. |
| `ORDER_PRODUCT_PRICE` | [OrderProductPrice](reference/data-model.md#orderproductprice) | price breakdown of an order line. |
| `ORDER_STATUS_HISTORY` | [OrderStatusHistory](reference/data-model.md#orderstatushistory) | dated status change on an order. |
| `ORDER_TOTAL` | [OrderTotal](reference/data-model.md#ordertotal) | subtotal, tax, shipping or other total line. |
| `PERMISSION` | [Permission](reference/data-model.md#permission) | named right granted to groups. |
| `PRODUCT` | [Product](reference/data-model.md#product) | sellable item with prices, images, categories, variants and attributes. |
| `PRODUCT_ATTRIBUTE` | [ProductAttribute](reference/data-model.md#productattribute) | option value assigned to a product. |
| `PRODUCT_AVAILABILITY` | [ProductAvailability](reference/data-model.md#productavailability) | stock, dates and prices per product, variant or store. |
| `PRODUCT_DESCRIPTION` | [ProductDescription](reference/data-model.md#productdescription) | per-language product name and text. |
| `PRODUCT_DIGITAL` | [DigitalProduct](reference/data-model.md#digitalproduct) | downloadable file attached to a product. |
| `PRODUCT_IMAGE` | [ProductImage](reference/data-model.md#productimage) | image or video attached to a product. |
| `PRODUCT_IMAGE_DESCRIPTION` | [ProductImageDescription](reference/data-model.md#productimagedescription) | per-language image text. |
| `PRODUCT_OPTION` | [ProductOption](reference/data-model.md#productoption) | selectable option or property name, such as size. |
| `PRODUCT_OPTION_DESC` | [ProductOptionDescription](reference/data-model.md#productoptiondescription) | per-language option name. |
| `PRODUCT_OPTION_SET` | [ProductOptionSet](reference/data-model.md#productoptionset) | set of options and values for a product type. |
| `PRODUCT_OPTION_VALUE` | [ProductOptionValue](reference/data-model.md#productoptionvalue) | possible value of an option, such as large. |
| `PRODUCT_OPTION_VALUE_DESCRIPTION` | [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | per-language option value name. |
| `PRODUCT_PRICE` | [ProductPrice](reference/data-model.md#productprice) | price of a product in an availability record. |
| `PRODUCT_PRICE_DESCRIPTION` | [ProductPriceDescription](reference/data-model.md#productpricedescription) | per-language price label. |
| `PRODUCT_RELATIONSHIP` | [ProductRelationship](reference/data-model.md#productrelationship) | link between products, such as a group or related item. |
| `PRODUCT_REVIEW` | [ProductReview](reference/data-model.md#productreview) | customer review of a product. |
| `PRODUCT_REVIEW_DESCRIPTION` | [ProductReviewDescription](reference/data-model.md#productreviewdescription) | per-language review text. |
| `PRODUCT_TYPE` | [ProductType](reference/data-model.md#producttype) | category of product with its own option sets. |
| `PRODUCT_TYPE_DESCRIPTION` | [ProductTypeDescription](reference/data-model.md#producttypedescription) | per-language product type name. |
| `PRODUCT_VARIANT` | [ProductVariant](reference/data-model.md#productvariant) | sellable combination of variations with its own SKU. |
| `PRODUCT_VARIANT_GROUP` | [ProductVariantGroup](reference/data-model.md#productvariantgroup) | group of variants sharing images. |
| `PRODUCT_VARIATION` | [ProductVariation](reference/data-model.md#productvariation) | option and value pair used to build variants. |
| `PRODUCT_VAR_IMAGE` | [ProductVariantImage](reference/data-model.md#productvariantimage) | image tied to a variant group. |
| `PRODUCT_VAR_IMAGE_DESCRIPTION` | [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | per-language variant image text. |
| `SHIPING_ORIGIN` | [ShippingOrigin](reference/data-model.md#shippingorigin) | store address that parcels ship from. |
| `SHIPPING_QUOTE` | [Quote](reference/data-model.md#quote) | saved shipping quote for an order (SHIPPING_QUOTE). |
| `SHOPPING_CART` | [ShoppingCart](reference/data-model.md#shoppingcart) | open cart identified by a code. |
| `SHOPPING_CART_ATTR_ITEM` | [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | option chosen for a cart item. |
| `SHOPPING_CART_ITEM` | [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | product line inside a cart. |
| `SM_GROUP` | [Group](reference/data-model.md#group) | security group; assigned to users and customers. |
| `SM_TRANSACTION` | [Transaction](reference/data-model.md#transaction) | payment transaction tied to an order (SM_TRANSACTION). |
| `SYSTEM_CONFIGURATION` | [SystemConfiguration](reference/data-model.md#systemconfiguration) | platform-wide setting. |
| `SYSTEM_NOTIFICATION` | [SystemNotification](reference/data-model.md#systemnotification) | platform notice record. |
| `TAX_CLASS` | [TaxClass](reference/data-model.md#taxclass) | tax category assigned to products. |
| `TAX_RATE` | [TaxRate](reference/data-model.md#taxrate) | tax percentage by zone, country and class. |
| `TAX_RATE_DESCRIPTION` | [TaxRateDescription](reference/data-model.md#taxratedescription) | per-language tax rate name. |
| `USERCONNECTION` | [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | (inferred) social connection base with composite key, table USERCONNECTION. |
| `USERS` | [User](reference/data-model.md#user) | admin user of a store with groups. |
| `UserConnection` | [UserConnection](reference/data-model.md#userconnection) | (inferred) social login link between a user and a provider. |
| `ZONE` | [Zone](reference/data-model.md#zone) | state or province within a country. |
| `ZONE_DESCRIPTION` | [ZoneDescription](reference/data-model.md#zonedescription) | per-language zone name. |
