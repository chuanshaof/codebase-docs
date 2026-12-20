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
| `CATALOG_ENTRY` | [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | one category entry inside a catalog. |
| `CATEGORY` | [Category](reference/data-model.md#category) | hierarchical product category of a store. |
| `CATEGORY_DESCRIPTION` | [CategoryDescription](reference/data-model.md#categorydescription) | localised name and SEO text of a category. |
| `CONTENT` | [Content](reference/data-model.md#content) | CMS page or content box of a store. |
| `CONTENT_DESCRIPTION` | [ContentDescription](reference/data-model.md#contentdescription) | localised text of a content page or box. |
| `COUNTRY` | [Country](reference/data-model.md#country) | country reference data with ISO code. |
| `COUNTRY_DESCRIPTION` | [CountryDescription](reference/data-model.md#countrydescription) | localised country name. |
| `CURRENCY` | [Currency](reference/data-model.md#currency) | currency reference data. |
| `CUSTOMER` | [Customer](reference/data-model.md#customer) | shopper account, possibly anonymous, tied to one store. |
| `CUSTOMER_ATTRIBUTE` | [CustomerAttribute](reference/data-model.md#customerattribute) | value a customer chose for a customer option. |
| `CUSTOMER_OPTIN` | [CustomerOptin](reference/data-model.md#customeroptin) | a customer's opt-in to a newsletter or similar. |
| `CUSTOMER_OPTION` | [CustomerOption](reference/data-model.md#customeroption) | custom customer field definition. |
| `CUSTOMER_OPTION_DESC` | [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | localised name of a customer option. |
| `CUSTOMER_OPTION_SET` | [CustomerOptionSet](reference/data-model.md#customeroptionset) | links customer options to option values. |
| `CUSTOMER_OPTION_VALUE` | [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | allowed value of a customer option. |
| `CUSTOMER_OPT_VAL_DESCRIPTION` | [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | localised name of a customer option value. |
| `CUSTOMER_REVIEW` | [CustomerReview](reference/data-model.md#customerreview) | review written about a customer. |
| `CUSTOMER_REVIEW_DESCRIPTION` | [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | localised text of a customer review. |
| `FILE_HISTORY` | [FileHistory](reference/data-model.md#filehistory) | record of file downloads or storage (inferred). |
| `GEOZONE` | [GeoZone](reference/data-model.md#geozone) | geographic zone grouping (inferred). |
| `GEOZONE_DESCRIPTION` | [GeoZoneDescription](reference/data-model.md#geozonedescription) | localised geo zone name. |
| `LANGUAGE` | [Language](reference/data-model.md#language) | supported language. |
| `MANUFACTURER` | [Manufacturer](reference/data-model.md#manufacturer) | product brand or maker. |
| `MANUFACTURER_DESCRIPTION` | [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | localised manufacturer name. |
| `MERCHANT_CONFIGURATION` | [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | per-store key/value settings, including encrypted module configs. |
| `MERCHANT_LOG` | [MerchantLog](reference/data-model.md#merchantlog) | per-store log entries, e.g. from shipping modules. |
| `MERCHANT_STORE` | [MerchantStore](reference/data-model.md#merchantstore) | a shop, with parent/child stores, address, currency, languages. |
| `MODULE_CONFIGURATION` | [IntegrationModule](reference/data-model.md#integrationmodule) | available payment or shipping module definition. |
| `OPTIN` | [Optin](reference/data-model.md#optin) | opt-in definition such as a newsletter. |
| `ORDERS` | [Order](reference/data-model.md#order) | a placed order with status, totals, addresses and payment type. |
| `ORDER_ACCOUNT` | [OrderAccount](reference/data-model.md#orderaccount) | recurring or account billing for an order (inferred). |
| `ORDER_ACCOUNT_PRODUCT` | [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | product line within an order account (inferred). |
| `ORDER_ATTRIBUTE` | [OrderAttribute](reference/data-model.md#orderattribute) | extra key/value data on an order. |
| `ORDER_PRODUCT` | [OrderProduct](reference/data-model.md#orderproduct) | one product line of an order. |
| `ORDER_PRODUCT_ATTRIBUTE` | [OrderProductAttribute](reference/data-model.md#orderproductattribute) | chosen option on an order line. |
| `ORDER_PRODUCT_DOWNLOAD` | [OrderProductDownload](reference/data-model.md#orderproductdownload) | download right for a digital product in an order. |
| `ORDER_PRODUCT_PRICE` | [OrderProductPrice](reference/data-model.md#orderproductprice) | price breakdown of an order line. |
| `ORDER_STATUS_HISTORY` | [OrderStatusHistory](reference/data-model.md#orderstatushistory) | status change entry on an order. |
| `ORDER_TOTAL` | [OrderTotal](reference/data-model.md#ordertotal) | one total line (subtotal, tax, shipping) of an order. |
| `PERMISSION` | [Permission](reference/data-model.md#permission) | named permission granted to groups. |
| `PRODUCT` | [Product](reference/data-model.md#product) | catalog item with SKU, dimensions, categories, prices and images. |
| `PRODUCT_ATTRIBUTE` | [ProductAttribute](reference/data-model.md#productattribute) | an option value applied to a product, with price. |
| `PRODUCT_AVAILABILITY` | [ProductAvailability](reference/data-model.md#productavailability) | inventory record: quantity, limits, region, prices. |
| `PRODUCT_DESCRIPTION` | [ProductDescription](reference/data-model.md#productdescription) | localised product name and SEO text. |
| `PRODUCT_DIGITAL` | [DigitalProduct](reference/data-model.md#digitalproduct) | downloadable file attached to a product. |
| `PRODUCT_IMAGE` | [ProductImage](reference/data-model.md#productimage) | image or video of a product. |
| `PRODUCT_IMAGE_DESCRIPTION` | [ProductImageDescription](reference/data-model.md#productimagedescription) | localised image alt text. |
| `PRODUCT_OPTION` | [ProductOption](reference/data-model.md#productoption) | option type such as size or colour. |
| `PRODUCT_OPTION_DESC` | [ProductOptionDescription](reference/data-model.md#productoptiondescription) | localised option name. |
| `PRODUCT_OPTION_SET` | [ProductOptionSet](reference/data-model.md#productoptionset) | set of options and values for a product type. |
| `PRODUCT_OPTION_VALUE` | [ProductOptionValue](reference/data-model.md#productoptionvalue) | value of an option, e.g. "Large". |
| `PRODUCT_OPTION_VALUE_DESCRIPTION` | [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | localised option value name. |
| `PRODUCT_PRICE` | [ProductPrice](reference/data-model.md#productprice) | a price of an inventory record, possibly discounted. |
| `PRODUCT_PRICE_DESCRIPTION` | [ProductPriceDescription](reference/data-model.md#productpricedescription) | localised price label and appender. |
| `PRODUCT_RELATIONSHIP` | [ProductRelationship](reference/data-model.md#productrelationship) | link between products or to a product group. |
| `PRODUCT_REVIEW` | [ProductReview](reference/data-model.md#productreview) | customer review of a product. |
| `PRODUCT_REVIEW_DESCRIPTION` | [ProductReviewDescription](reference/data-model.md#productreviewdescription) | localised review text. |
| `PRODUCT_TYPE` | [ProductType](reference/data-model.md#producttype) | product type classification. |
| `PRODUCT_TYPE_DESCRIPTION` | [ProductTypeDescription](reference/data-model.md#producttypedescription) | localised product type name. |
| `PRODUCT_VARIANT` | [ProductVariant](reference/data-model.md#productvariant) | SKU-level variant of a product (v2). |
| `PRODUCT_VARIANT_GROUP` | [ProductVariantGroup](reference/data-model.md#productvariantgroup) | group of variants sharing images. |
| `PRODUCT_VARIATION` | [ProductVariation](reference/data-model.md#productvariation) | option/value pair defining a variant. |
| `PRODUCT_VAR_IMAGE` | [ProductVariantImage](reference/data-model.md#productvariantimage) | image of a variant group. |
| `PRODUCT_VAR_IMAGE_DESCRIPTION` | [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | localised variant image text. |
| `SHIPING_ORIGIN` | [ShippingOrigin](reference/data-model.md#shippingorigin) | store's ship-from address. |
| `SHIPPING_QUOTE` | [Quote](reference/data-model.md#quote) | stored shipping quote for an order or cart. |
| `SHOPPING_CART` | [ShoppingCart](reference/data-model.md#shoppingcart) | a cart identified by code, optionally tied to a customer. |
| `SHOPPING_CART_ATTR_ITEM` | [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | chosen option on a cart line. |
| `SHOPPING_CART_ITEM` | [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | one product line in a cart. |
| `SM_GROUP` | [Group](reference/data-model.md#group) | security group of users or customers. |
| `SM_TRANSACTION` | [Transaction](reference/data-model.md#transaction) | payment transaction (init, authorize, capture, refund) on an order. |
| `SYSTEM_CONFIGURATION` | [SystemConfiguration](reference/data-model.md#systemconfiguration) | global key/value system settings. |
| `SYSTEM_NOTIFICATION` | [SystemNotification](reference/data-model.md#systemnotification) | global system notification message. |
| `TAX_CLASS` | [TaxClass](reference/data-model.md#taxclass) | tax category assigned to products. |
| `TAX_RATE` | [TaxRate](reference/data-model.md#taxrate) | tax rate by country, zone and tax class. |
| `TAX_RATE_DESCRIPTION` | [TaxRateDescription](reference/data-model.md#taxratedescription) | localised tax rate name. |
| `USERCONNECTION` | [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | social-login connection base with composite key, table USERCONNECTION. |
| `USERS` | [User](reference/data-model.md#user) | admin user of one or more stores. |
| `UserConnection` | [UserConnection](reference/data-model.md#userconnection) | social-login connection record. |
| `ZONE` | [Zone](reference/data-model.md#zone) | state or province reference data. |
| `ZONE_DESCRIPTION` | [ZoneDescription](reference/data-model.md#zonedescription) | localised zone name. |
