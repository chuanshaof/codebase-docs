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
| `CATALOG` | [Catalog](reference/data-model.md#catalog) | named grouping of categories for a store. |
| `CATALOG_ENTRY` | [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | one category placed in a catalog. |
| `CATEGORY` | [Category](reference/data-model.md#category) | product category in a tree, per store. |
| `CATEGORY_DESCRIPTION` | [CategoryDescription](reference/data-model.md#categorydescription) | category name and texts per language. |
| `CONTENT` | [Content](reference/data-model.md#content) | content page, box or other CMS item. |
| `CONTENT_DESCRIPTION` | [ContentDescription](reference/data-model.md#contentdescription) | content texts per language. |
| `COUNTRY` | [Country](reference/data-model.md#country) | country reference data. |
| `COUNTRY_DESCRIPTION` | [CountryDescription](reference/data-model.md#countrydescription) | country name per language. |
| `CURRENCY` | [Currency](reference/data-model.md#currency) | currency reference data. |
| `CUSTOMER` | [Customer](reference/data-model.md#customer) | shopper account in one store, with addresses and groups. |
| `CUSTOMER_ATTRIBUTE` | [CustomerAttribute](reference/data-model.md#customerattribute) | value of a custom customer option for one customer. |
| `CUSTOMER_OPTIN` | [CustomerOptin](reference/data-model.md#customeroptin) | one email subscribed to an opt-in. |
| `CUSTOMER_OPTION` | [CustomerOption](reference/data-model.md#customeroption) | custom field definition for customers. |
| `CUSTOMER_OPTION_DESC` | [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | customer option name per language. |
| `CUSTOMER_OPTION_SET` | [CustomerOptionSet](reference/data-model.md#customeroptionset) | links customer options to option values. |
| `CUSTOMER_OPTION_VALUE` | [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | allowed value of a customer option. |
| `CUSTOMER_OPT_VAL_DESCRIPTION` | [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | customer option value name per language. |
| `CUSTOMER_REVIEW` | [CustomerReview](reference/data-model.md#customerreview) | review written about a customer. |
| `CUSTOMER_REVIEW_DESCRIPTION` | [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | review text per language. |
| `FILE_HISTORY` | [FileHistory](reference/data-model.md#filehistory) | record of file downloads or storage (inferred). |
| `GEOZONE` | [GeoZone](reference/data-model.md#geozone) | geographic zone grouping (inferred). |
| `GEOZONE_DESCRIPTION` | [GeoZoneDescription](reference/data-model.md#geozonedescription) | geo zone name per language. |
| `LANGUAGE` | [Language](reference/data-model.md#language) | supported language. |
| `MANUFACTURER` | [Manufacturer](reference/data-model.md#manufacturer) | product brand or manufacturer. |
| `MANUFACTURER_DESCRIPTION` | [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | manufacturer name per language. |
| `MERCHANT_CONFIGURATION` | [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | per-store key-value setting, including encrypted module settings. |
| `MERCHANT_LOG` | [MerchantLog](reference/data-model.md#merchantlog) | per-store log message, such as integration errors. |
| `MERCHANT_STORE` | [MerchantStore](reference/data-model.md#merchantstore) | a store, with optional parent store, languages and currency. |
| `MODULE_CONFIGURATION` | [IntegrationModule](reference/data-model.md#integrationmodule) | available payment or shipping module definition. |
| `OPTIN` | [Optin](reference/data-model.md#optin) | opt-in definition such as a newsletter. |
| `ORDERS` | [Order](reference/data-model.md#order) | a placed order with totals, addresses and status. |
| `ORDER_ACCOUNT` | [OrderAccount](reference/data-model.md#orderaccount) | recurring billing account for an order (inferred). |
| `ORDER_ACCOUNT_PRODUCT` | [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | product line inside an order account (inferred). |
| `ORDER_ATTRIBUTE` | [OrderAttribute](reference/data-model.md#orderattribute) | extra key-value data on an order. |
| `ORDER_PRODUCT` | [OrderProduct](reference/data-model.md#orderproduct) | one product line in an order. |
| `ORDER_PRODUCT_ATTRIBUTE` | [OrderProductAttribute](reference/data-model.md#orderproductattribute) | chosen option on an order line. |
| `ORDER_PRODUCT_DOWNLOAD` | [OrderProductDownload](reference/data-model.md#orderproductdownload) | download right for a digital product in an order. |
| `ORDER_PRODUCT_PRICE` | [OrderProductPrice](reference/data-model.md#orderproductprice) | price applied to an order line. |
| `ORDER_STATUS_HISTORY` | [OrderStatusHistory](reference/data-model.md#orderstatushistory) | status change entry on an order. |
| `ORDER_TOTAL` | [OrderTotal](reference/data-model.md#ordertotal) | one total line of an order, such as tax or shipping. |
| `PERMISSION` | [Permission](reference/data-model.md#permission) | named permission granted to groups. |
| `PRODUCT` | [Product](reference/data-model.md#product) | catalog product with dimensions, flags, categories and SKU. |
| `PRODUCT_ATTRIBUTE` | [ProductAttribute](reference/data-model.md#productattribute) | option value attached to a product, with price. |
| `PRODUCT_AVAILABILITY` | [ProductAvailability](reference/data-model.md#productavailability) | inventory record: quantity, order limits and prices per SKU. |
| `PRODUCT_DESCRIPTION` | [ProductDescription](reference/data-model.md#productdescription) | product name and texts per language. |
| `PRODUCT_DIGITAL` | [DigitalProduct](reference/data-model.md#digitalproduct) | downloadable file attached to a product. |
| `PRODUCT_IMAGE` | [ProductImage](reference/data-model.md#productimage) | product image or video link. |
| `PRODUCT_IMAGE_DESCRIPTION` | [ProductImageDescription](reference/data-model.md#productimagedescription) | image text per language. |
| `PRODUCT_OPTION` | [ProductOption](reference/data-model.md#productoption) | option definition such as size or color. |
| `PRODUCT_OPTION_DESC` | [ProductOptionDescription](reference/data-model.md#productoptiondescription) | option name per language. |
| `PRODUCT_OPTION_SET` | [ProductOptionSet](reference/data-model.md#productoptionset) | property set grouping options and values for product types. |
| `PRODUCT_OPTION_VALUE` | [ProductOptionValue](reference/data-model.md#productoptionvalue) | value of a product option. |
| `PRODUCT_OPTION_VALUE_DESCRIPTION` | [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | option value name per language. |
| `PRODUCT_PRICE` | [ProductPrice](reference/data-model.md#productprice) | price of a product availability record. |
| `PRODUCT_PRICE_DESCRIPTION` | [ProductPriceDescription](reference/data-model.md#productpricedescription) | price label and appender per language. |
| `PRODUCT_RELATIONSHIP` | [ProductRelationship](reference/data-model.md#productrelationship) | link between products, also used for product groups. |
| `PRODUCT_REVIEW` | [ProductReview](reference/data-model.md#productreview) | review of a product by a customer. |
| `PRODUCT_REVIEW_DESCRIPTION` | [ProductReviewDescription](reference/data-model.md#productreviewdescription) | product review text per language. |
| `PRODUCT_TYPE` | [ProductType](reference/data-model.md#producttype) | product type classification. |
| `PRODUCT_TYPE_DESCRIPTION` | [ProductTypeDescription](reference/data-model.md#producttypedescription) | product type name per language. |
| `PRODUCT_VARIANT` | [ProductVariant](reference/data-model.md#productvariant) | sellable SKU variant of a product. |
| `PRODUCT_VARIANT_GROUP` | [ProductVariantGroup](reference/data-model.md#productvariantgroup) | group of variants sharing images. |
| `PRODUCT_VARIATION` | [ProductVariation](reference/data-model.md#productvariation) | option and value combination used to build variants. |
| `PRODUCT_VAR_IMAGE` | [ProductVariantImage](reference/data-model.md#productvariantimage) | image of a variant group. |
| `PRODUCT_VAR_IMAGE_DESCRIPTION` | [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | variant image text per language. |
| `SHIPING_ORIGIN` | [ShippingOrigin](reference/data-model.md#shippingorigin) | store address shipments leave from. |
| `SHIPPING_QUOTE` | [Quote](reference/data-model.md#quote) | stored shipping quote for an order, table `SHIPPING_QUOTE`. |
| `SHOPPING_CART` | [ShoppingCart](reference/data-model.md#shoppingcart) | a cart, identified by code, optionally linked to a customer. |
| `SHOPPING_CART_ATTR_ITEM` | [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | chosen option on a cart item. |
| `SHOPPING_CART_ITEM` | [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | one product line in a cart. |
| `SM_GROUP` | [Group](reference/data-model.md#group) | permission group of users or customers. |
| `SM_TRANSACTION` | [Transaction](reference/data-model.md#transaction) | payment transaction on an order: type, amount, details. |
| `SYSTEM_CONFIGURATION` | [SystemConfiguration](reference/data-model.md#systemconfiguration) | global key-value system setting. |
| `SYSTEM_NOTIFICATION` | [SystemNotification](reference/data-model.md#systemnotification) | global system notification message. |
| `TAX_CLASS` | [TaxClass](reference/data-model.md#taxclass) | tax category assigned to products. |
| `TAX_RATE` | [TaxRate](reference/data-model.md#taxrate) | tax rate for a country or zone and tax class. |
| `TAX_RATE_DESCRIPTION` | [TaxRateDescription](reference/data-model.md#taxratedescription) | tax rate name per language. |
| `USERCONNECTION` | [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | social login connection keyed by a composite key, table `USERCONNECTION`. |
| `USERS` | [User](reference/data-model.md#user) | admin user of one store, with groups. |
| `UserConnection` | [UserConnection](reference/data-model.md#userconnection) | social login connection, table `UserConnection`. |
| `ZONE` | [Zone](reference/data-model.md#zone) | state or province within a country. |
| `ZONE_DESCRIPTION` | [ZoneDescription](reference/data-model.md#zonedescription) | zone name per language. |
