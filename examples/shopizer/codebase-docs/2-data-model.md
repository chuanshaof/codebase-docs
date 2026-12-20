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
| `CATALOG` | [Catalog](reference/data-model.md#catalog) | a named selection of categories for a store. |
| `CATALOG_ENTRY` | [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | a category entry inside a catalog. |
| `CATEGORY` | [Category](reference/data-model.md#category) | a product category in a tree, per store. |
| `CATEGORY_DESCRIPTION` | [CategoryDescription](reference/data-model.md#categorydescription) | category name and text per language. |
| `CONTENT` | [Content](reference/data-model.md#content) | a content page, box or file record. |
| `CONTENT_DESCRIPTION` | [ContentDescription](reference/data-model.md#contentdescription) | content text per language. |
| `COUNTRY` | [Country](reference/data-model.md#country) | a reference country. |
| `COUNTRY_DESCRIPTION` | [CountryDescription](reference/data-model.md#countrydescription) | country name per language. |
| `CURRENCY` | [Currency](reference/data-model.md#currency) | a reference currency. |
| `CUSTOMER` | [Customer](reference/data-model.md#customer) | a shopper account in a store. |
| `CUSTOMER_ATTRIBUTE` | [CustomerAttribute](reference/data-model.md#customerattribute) | a value of a custom customer option. |
| `CUSTOMER_OPTIN` | [CustomerOptin](reference/data-model.md#customeroptin) | a customer's consent to an optin. |
| `CUSTOMER_OPTION` | [CustomerOption](reference/data-model.md#customeroption) | a custom field definition for customers. |
| `CUSTOMER_OPTION_DESC` | [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | customer option name per language. |
| `CUSTOMER_OPTION_SET` | [CustomerOptionSet](reference/data-model.md#customeroptionset) | links customer options to option values. |
| `CUSTOMER_OPTION_VALUE` | [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | a possible value of a customer option. |
| `CUSTOMER_OPT_VAL_DESCRIPTION` | [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | customer option value name per language. |
| `CUSTOMER_REVIEW` | [CustomerReview](reference/data-model.md#customerreview) | a review written about a customer. |
| `CUSTOMER_REVIEW_DESCRIPTION` | [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | customer review text per language. |
| `FILE_HISTORY` | [FileHistory](reference/data-model.md#filehistory) | history of file downloads or uploads (inferred from name). |
| `GEOZONE` | [GeoZone](reference/data-model.md#geozone) | a geographic zone grouping. |
| `GEOZONE_DESCRIPTION` | [GeoZoneDescription](reference/data-model.md#geozonedescription) | geo zone name per language. |
| `LANGUAGE` | [Language](reference/data-model.md#language) | a supported language. |
| `MANUFACTURER` | [Manufacturer](reference/data-model.md#manufacturer) | a product brand. |
| `MANUFACTURER_DESCRIPTION` | [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | brand name and text per language. |
| `MERCHANT_CONFIGURATION` | [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | per-store settings, including encrypted module keys. |
| `MERCHANT_LOG` | [MerchantLog](reference/data-model.md#merchantlog) | per-store log entries, such as module errors. |
| `MERCHANT_STORE` | [MerchantStore](reference/data-model.md#merchantstore) | a store (tenant), possibly a child of another store. |
| `MODULE_CONFIGURATION` | [IntegrationModule](reference/data-model.md#integrationmodule) | a payment or shipping module definition. |
| `OPTIN` | [Optin](reference/data-model.md#optin) | a consent type, such as a newsletter. |
| `ORDERS` | [Order](reference/data-model.md#order) | a placed order with status, totals and addresses. |
| `ORDER_ACCOUNT` | [OrderAccount](reference/data-model.md#orderaccount) | a recurring or account-based order record (inferred from name). |
| `ORDER_ACCOUNT_PRODUCT` | [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | a product line inside an order account. |
| `ORDER_ATTRIBUTE` | [OrderAttribute](reference/data-model.md#orderattribute) | extra key-value data on an order. |
| `ORDER_PRODUCT` | [OrderProduct](reference/data-model.md#orderproduct) | one product line in an order. |
| `ORDER_PRODUCT_ATTRIBUTE` | [OrderProductAttribute](reference/data-model.md#orderproductattribute) | chosen option on an order line. |
| `ORDER_PRODUCT_DOWNLOAD` | [OrderProductDownload](reference/data-model.md#orderproductdownload) | download right for a digital order line. |
| `ORDER_PRODUCT_PRICE` | [OrderProductPrice](reference/data-model.md#orderproductprice) | price detail of an order line. |
| `ORDER_STATUS_HISTORY` | [OrderStatusHistory](reference/data-model.md#orderstatushistory) | one status change of an order. |
| `ORDER_TOTAL` | [OrderTotal](reference/data-model.md#ordertotal) | one total line, such as subtotal, tax or shipping. |
| `PERMISSION` | [Permission](reference/data-model.md#permission) | a permission granted to groups. |
| `PRODUCT` | [Product](reference/data-model.md#product) | a catalog product with SKU, size, weight and links. |
| `PRODUCT_ATTRIBUTE` | [ProductAttribute](reference/data-model.md#productattribute) | links a product to an option value, with price. |
| `PRODUCT_AVAILABILITY` | [ProductAvailability](reference/data-model.md#productavailability) | inventory record with quantity and prices. |
| `PRODUCT_DESCRIPTION` | [ProductDescription](reference/data-model.md#productdescription) | product name and text per language. |
| `PRODUCT_DIGITAL` | [DigitalProduct](reference/data-model.md#digitalproduct) | a downloadable file attached to a product. |
| `PRODUCT_IMAGE` | [ProductImage](reference/data-model.md#productimage) | a product image or video link. |
| `PRODUCT_IMAGE_DESCRIPTION` | [ProductImageDescription](reference/data-model.md#productimagedescription) | image text per language. |
| `PRODUCT_OPTION` | [ProductOption](reference/data-model.md#productoption) | an option such as size or colour. |
| `PRODUCT_OPTION_DESC` | [ProductOptionDescription](reference/data-model.md#productoptiondescription) | option name per language. |
| `PRODUCT_OPTION_SET` | [ProductOptionSet](reference/data-model.md#productoptionset) | a set of options for a product type. |
| `PRODUCT_OPTION_VALUE` | [ProductOptionValue](reference/data-model.md#productoptionvalue) | a value of an option, such as large. |
| `PRODUCT_OPTION_VALUE_DESCRIPTION` | [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | option value name per language. |
| `PRODUCT_PRICE` | [ProductPrice](reference/data-model.md#productprice) | a price of an inventory record. |
| `PRODUCT_PRICE_DESCRIPTION` | [ProductPriceDescription](reference/data-model.md#productpricedescription) | price label per language. |
| `PRODUCT_RELATIONSHIP` | [ProductRelationship](reference/data-model.md#productrelationship) | links products, such as related items or groups. |
| `PRODUCT_REVIEW` | [ProductReview](reference/data-model.md#productreview) | a customer's review of a product. |
| `PRODUCT_REVIEW_DESCRIPTION` | [ProductReviewDescription](reference/data-model.md#productreviewdescription) | product review text per language. |
| `PRODUCT_TYPE` | [ProductType](reference/data-model.md#producttype) | a product type that drives option sets. |
| `PRODUCT_TYPE_DESCRIPTION` | [ProductTypeDescription](reference/data-model.md#producttypedescription) | product type name per language. |
| `PRODUCT_VARIANT` | [ProductVariant](reference/data-model.md#productvariant) | a sellable variant (SKU) of a product. |
| `PRODUCT_VARIANT_GROUP` | [ProductVariantGroup](reference/data-model.md#productvariantgroup) | a group of variants sharing images. |
| `PRODUCT_VARIATION` | [ProductVariation](reference/data-model.md#productvariation) | an option and value pair defining a variant. |
| `PRODUCT_VAR_IMAGE` | [ProductVariantImage](reference/data-model.md#productvariantimage) | an image of a variant group. |
| `PRODUCT_VAR_IMAGE_DESCRIPTION` | [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | variant image text per language. |
| `SHIPING_ORIGIN` | [ShippingOrigin](reference/data-model.md#shippingorigin) | the store's ship-from address. |
| `SHIPPING_QUOTE` | [Quote](reference/data-model.md#quote) | a stored shipping quote. |
| `SHOPPING_CART` | [ShoppingCart](reference/data-model.md#shoppingcart) | a cart, by code or customer. |
| `SHOPPING_CART_ATTR_ITEM` | [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | chosen option on a cart item. |
| `SHOPPING_CART_ITEM` | [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | one product line in a cart. |
| `SM_GROUP` | [Group](reference/data-model.md#group) | a security group of admins or customers. |
| `SM_TRANSACTION` | [Transaction](reference/data-model.md#transaction) | a payment transaction on an order. |
| `SYSTEM_CONFIGURATION` | [SystemConfiguration](reference/data-model.md#systemconfiguration) | global system settings. |
| `SYSTEM_NOTIFICATION` | [SystemNotification](reference/data-model.md#systemnotification) | global system notifications. |
| `TAX_CLASS` | [TaxClass](reference/data-model.md#taxclass) | a tax category for products. |
| `TAX_RATE` | [TaxRate](reference/data-model.md#taxrate) | a tax rate for a country or zone. |
| `TAX_RATE_DESCRIPTION` | [TaxRateDescription](reference/data-model.md#taxratedescription) | tax rate name per language. |
| `USERCONNECTION` | [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | social login connection keyed by a composite key. |
| `USERS` | [User](reference/data-model.md#user) | an admin user. |
| `UserConnection` | [UserConnection](reference/data-model.md#userconnection) | a social login connection. |
| `ZONE` | [Zone](reference/data-model.md#zone) | a state or province. |
| `ZONE_DESCRIPTION` | [ZoneDescription](reference/data-model.md#zonedescription) | zone name per language. |
