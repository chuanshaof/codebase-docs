# Data model
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

An entity is a class the code works with; each object is one row in its table. 92 entities, 82 with their own table, 7 join tables (linking two entities, with no class of its own). Fields, relations, enum values and repository queries per entity: [reference/data-model](reference/data-model.md).

"Written by" names the entry points (endpoints, handlers) whose calls reach a write to the table, found by following calls in the code: one reached through a framework or reflection may be missing.

Left out of the diagrams because most entities point to them: `MerchantStore`.

## Areas
Each box is an area: the package its entities sit in (how many entities). An arrow means entities in one area point to entities in another (how many links).

```mermaid
flowchart LR
  A_catalog_product["Catalog: product (28)"]
  A_catalog_catalog["Catalog: catalog (2)"]
  A_catalog_category["Catalog: category (2)"]
  A_customer["Customer (14)"]
  A_order["Order (12)"]
  A_reference["Reference (8)"]
  A_system["System (7)"]
  A_common["Common (4)"]
  A_shoppingcart["Shoppingcart (3)"]
  A_tax["Tax (3)"]
  A_user["User (3)"]
  A_content["Content (2)"]
  A_shipping["Shipping (2)"]
  A_merchant["Merchant (1)"]
  A_payments["Payments (1)"]
  A_shipping -->|2| A_reference
  A_shoppingcart -->|2| A_catalog_product
  A_tax -->|2| A_reference
  A_catalog_catalog -->|1| A_catalog_category
  A_customer -->|1| A_reference
  A_customer -->|1| A_catalog_product
  A_customer -->|1| A_user
  A_order -->|1| A_reference
  A_catalog_product -->|1| A_catalog_category
  A_catalog_product -->|1| A_tax
  A_catalog_product -->|1| A_customer
  A_system -->|1| A_user
  A_payments -->|1| A_order
  A_user -->|1| A_reference
```

Jump to: [Catalog: product (28)](#catalog-product-28) · [Catalog: catalog (2)](#catalog-catalog-2) · [Catalog: category (2)](#catalog-category-2) · [Customer (14)](#customer-14) · [Order (12)](#order-12) · [Reference (8)](#reference-8) · [System (7)](#system-7) · [Common (4)](#common-4) · [Shoppingcart (3)](#shoppingcart-3) · [Tax (3)](#tax-3) · [User (3)](#user-3) · [Content (2)](#content-2) · [Shipping (2)](#shipping-2) · [Merchant (1)](#merchant-1) · [Payments (1)](#payments-1)

## Catalog: product (28)

```mermaid
erDiagram
  Customer ||--o{ ProductReview : "has"
  DigitalProduct }o--|| Product : "has"
  Manufacturer ||--o{ ManufacturerDescription : "has"
  Product ||--o{ ProductDescription : "has"
  Product ||--o{ ProductAvailability : "has"
  Product ||--o{ ProductAttribute : "has"
  Product ||--o{ ProductImage : "has"
  Product ||--o{ ProductRelationship : "has"
  Product }o--o{ Category : "PRODUCT_CATEGORY"
  Product ||--o{ ProductVariant : "has"
  Product }o--|| Manufacturer : "has"
  Product }o--|| ProductType : "has"
  Product }o--|| TaxClass : "has"
  Product }o--|| Customer : "has"
  ProductAttribute }o--|| ProductOption : "has"
  ProductAttribute }o--|| ProductOptionValue : "has"
  ProductAvailability }o--|| ProductVariant : "has"
  ProductAvailability ||--o{ ProductPrice : "has"
  ProductImage ||--o{ ProductImageDescription : "has"
  ProductOption ||--o{ ProductOptionDescription : "has"
  ProductOptionSet }o--|| ProductOption : "has"
  ProductOptionSet }o--o{ ProductOptionValue : "PRODUCT_OPT_SET_OPT_VALUE"
  ProductOptionSet }o--o{ ProductType : "PRODUCT_OPT_SET_PRD_TYPE"
  ProductOptionValue ||--o{ ProductOptionValueDescription : "has"
  ProductPrice ||--o{ ProductPriceDescription : "has"
  ProductReview }o--|| Product : "has"
  ProductReview ||--o{ ProductReviewDescription : "has"
  ProductType ||--o{ ProductTypeDescription : "has"
  ProductVariant }o--|| ProductVariation : "has"
  ProductVariant }o--|| ProductVariantGroup : "has"
  ProductVariantGroup ||--o{ ProductVariantImage : "has"
  ProductVariantImage ||--o{ ProductVariantImageDescription : "has"
  ProductVariantImageDescription }o--|| Product : "has"
  ProductVariation }o--|| ProductOption : "has"
  ProductVariation }o--|| ProductOptionValue : "has"
  ShoppingCartAttributeItem }o--|| ProductAttribute : "has"
  ShoppingCartItem }o--|| Product : "has"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [DigitalProduct](reference/data-model.md#digitalproduct) | `PRODUCT_DIGITAL` | downloadable file attached to a product. | nothing; read by `OrderApi.checkout` |
| [Manufacturer](reference/data-model.md#manufacturer) | `MANUFACTURER` | product brand or maker, per store. | `ProductManufacturerApi.create`, `ProductManufacturerApi.delete` +1 |
| [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | `MANUFACTURER_DESCRIPTION` | manufacturer name per language. | `ProductManufacturerApi.create`, `ProductManufacturerApi.delete` +1 |
| [Optionable](reference/data-model.md#optionable) | - | interface for entities with options (inferred). | - |
| [Product](reference/data-model.md#product) | `PRODUCT` | sellable product with SKU, dimensions, categories, type and tax class. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +10 |
| [ProductAttribute](reference/data-model.md#productattribute) | `PRODUCT_ATTRIBUTE` | links a product to an option value, with price or display-only flag. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +15 |
| [ProductAvailability](reference/data-model.md#productavailability) | `PRODUCT_AVAILABILITY` | stock quantity, order limits and prices of a product or variant. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +21 |
| [ProductDescription](reference/data-model.md#productdescription) | `PRODUCT_DESCRIPTION` | product name, texts and URL per language. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +10 |
| [ProductDimensions](reference/data-model.md#productdimensions) | inside `PRODUCT_AVAILABILITY` | embedded length, width, height and weight (inferred). | - |
| [ProductImage](reference/data-model.md#productimage) | `PRODUCT_IMAGE` | product image or video URL. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +14 |
| [ProductImageDescription](reference/data-model.md#productimagedescription) | `PRODUCT_IMAGE_DESCRIPTION` | image texts per language. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +14 |
| [ProductOption](reference/data-model.md#productoption) | `PRODUCT_OPTION` | option type such as size or colour. | `ProductAttributeOptionApi.createOption`, `ProductAttributeOptionApi.deleteOption` +1 |
| [ProductOptionDescription](reference/data-model.md#productoptiondescription) | `PRODUCT_OPTION_DESC` | option name per language. | `ProductAttributeOptionApi.createOption`, `ProductAttributeOptionApi.deleteOption` +1 |
| [ProductOptionSet](reference/data-model.md#productoptionset) | `PRODUCT_OPTION_SET` | group of options and values for a product type. | `ProductPropertySetApi.create`, `ProductPropertySetApi.delete` +1 |
| [ProductOptionValue](reference/data-model.md#productoptionvalue) | `PRODUCT_OPTION_VALUE` | value of an option, such as red or large. | `ProductAttributeOptionApi.addOptionValueImage`, `ProductAttributeOptionApi.createAttribute` +7 |
| [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | `PRODUCT_OPTION_VALUE_DESCRIPTION` | option value name per language. | `ProductAttributeOptionApi.addOptionValueImage`, `ProductAttributeOptionApi.createAttribute` +7 |
| [ProductPrice](reference/data-model.md#productprice) | `PRODUCT_PRICE` | price of a product availability, with optional special price. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +24 |
| [ProductPriceDescription](reference/data-model.md#productpricedescription) | `PRODUCT_PRICE_DESCRIPTION` | price label and appender per language. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +24 |
| [ProductRelationship](reference/data-model.md#productrelationship) | `PRODUCT_RELATIONSHIP` | link between products, also used for product groups. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +15 |
| [ProductReview](reference/data-model.md#productreview) | `PRODUCT_REVIEW` | customer review of a product. | `CategoryApi.delete`, `ProductApi.delete` +4 |
| [ProductReviewDescription](reference/data-model.md#productreviewdescription) | `PRODUCT_REVIEW_DESCRIPTION` | product review text per language. | `CategoryApi.delete`, `ProductApi.delete` +4 |
| [ProductType](reference/data-model.md#producttype) | `PRODUCT_TYPE` | kind of product, used to group option sets. | `ProductTypeApi.create`, `ProductTypeApi.delete` +1 |
| [ProductTypeDescription](reference/data-model.md#producttypedescription) | `PRODUCT_TYPE_DESCRIPTION` | product type name per language. | `ProductTypeApi.create`, `ProductTypeApi.delete` +1 |
| [ProductVariant](reference/data-model.md#productvariant) | `PRODUCT_VARIANT` | sellable SKU of a product built from variations. | `CategoryApi.delete`, `ProductApi.addProductToCategory` +18 |
| [ProductVariantGroup](reference/data-model.md#productvariantgroup) | `PRODUCT_VARIANT_GROUP` | group of variants sharing images. | `ProductVariantGroupApi.addImage`, `ProductVariantGroupApi.create` +3 |
| [ProductVariantImage](reference/data-model.md#productvariantimage) | `PRODUCT_VAR_IMAGE` | image of a variant group. | `ProductVariantGroupApi.addImage`, `ProductVariantGroupApi.create` +3 |
| [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | `PRODUCT_VAR_IMAGE_DESCRIPTION` | variant image texts per language. | `ProductVariantGroupApi.addImage`, `ProductVariantGroupApi.create` +3 |
| [ProductVariation](reference/data-model.md#productvariation) | `PRODUCT_VARIATION` | option and value pair used to define variants. | `ProductVariationApi.create`, `ProductVariationApi.delete` +1 |

Join tables: `PRODUCT_CATEGORY` links `Product` and `Category`; `PRODUCT_OPT_SET_OPT_VALUE` links `ProductOptionSet` and `ProductOptionValue`; `PRODUCT_OPT_SET_PRD_TYPE` links `ProductOptionSet` and `ProductType`.

## Catalog: catalog (2)

```mermaid
erDiagram
  Catalog ||--o{ CatalogCategoryEntry : "has"
  CatalogCategoryEntry }o--|| Category : "has"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Catalog](reference/data-model.md#catalog) | `CATALOG` | a named set of categories for a store. | `CatalogApi.createCatalog`, `CatalogApi.deleteCatalog` +1 |
| [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | `CATALOG_ENTRY` | one category placed in a catalog. | `CatalogApi.addCatalogEntry`, `CatalogApi.createCatalog` +3 |

## Catalog: category (2)

```mermaid
erDiagram
  CatalogCategoryEntry }o--|| Category : "has"
  Category ||--o{ CategoryDescription : "has"
  Product }o--o{ Category : "PRODUCT_CATEGORY"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Category](reference/data-model.md#category) | `CATEGORY` | product category in a tree, scoped to a store. | `CategoryApi.create`, `CategoryApi.delete` +3 |
| [CategoryDescription](reference/data-model.md#categorydescription) | `CATEGORY_DESCRIPTION` | category name and texts per language. | `CategoryApi.create`, `CategoryApi.delete` +3 |

Join tables: `PRODUCT_CATEGORY` links `Product` and `Category`.

## Customer (14)

```mermaid
erDiagram
  Customer ||--o{ CustomerAttribute : "has"
  Customer }o--|| Language : "has"
  Customer ||--o{ ProductReview : "has"
  Customer }o--o{ Group : "CUSTOMER_GROUP"
  CustomerAttribute }o--|| CustomerOption : "has"
  CustomerAttribute }o--|| CustomerOptionValue : "has"
  CustomerOption ||--o{ CustomerOptionDescription : "has"
  CustomerOptionSet }o--|| CustomerOption : "has"
  CustomerOptionSet }o--|| CustomerOptionValue : "has"
  CustomerOptionValue ||--o{ CustomerOptionValueDescription : "has"
  CustomerReview }o--|| Customer : "has"
  CustomerReview ||--o{ CustomerReviewDescription : "has"
  Product }o--|| Customer : "has"
  AbstractUserConnectionWithCompositeKey { string table "USERCONNECTION" }
  UserConnection { string table "UserConnection" }
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [AbstractUserConnection](reference/data-model.md#abstractuserconnection) | - | base for social login connections (inferred). | - |
| [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | `USERCONNECTION` | social login connection with composite key, table `USERCONNECTION`. | no entry point reaches it |
| [Customer](reference/data-model.md#customer) | `CUSTOMER` | shopper account with addresses, groups and reviews, per store. | `AuthenticateCustomerApi.changePassword`, `AuthenticateCustomerApi.register` +8 |
| [CustomerAttribute](reference/data-model.md#customerattribute) | `CUSTOMER_ATTRIBUTE` | value of a custom option for a customer. | `AuthenticateCustomerApi.changePassword`, `AuthenticateCustomerApi.register` +8 |
| [CustomerOption](reference/data-model.md#customeroption) | `CUSTOMER_OPTION` | custom field definition for customers. | nothing; read by `AuthenticateCustomerApi.register`, `CustomerApi.create` +2 |
| [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | `CUSTOMER_OPTION_DESC` | customer option name per language. | no entry point reaches it |
| [CustomerOptionSet](reference/data-model.md#customeroptionset) | `CUSTOMER_OPTION_SET` | links a customer option with its allowed values. | no entry point reaches it |
| [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | `CUSTOMER_OPTION_VALUE` | allowed value of a customer option. | no entry point reaches it |
| [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | `CUSTOMER_OPT_VAL_DESCRIPTION` | customer option value name per language. | no entry point reaches it |
| [CustomerReview](reference/data-model.md#customerreview) | `CUSTOMER_REVIEW` | review written about a customer. | `CustomerReviewApi.create`, `CustomerReviewApi.delete` |
| [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | `CUSTOMER_REVIEW_DESCRIPTION` | customer review text per language. | `CustomerReviewApi.create`, `CustomerReviewApi.delete` |
| [RemoteUser](reference/data-model.md#remoteuser) | - | user authenticated from an outside source (inferred). | - |
| [UserConnection](reference/data-model.md#userconnection) | `UserConnection` | social login connection, table `UserConnection`. | no entry point reaches it |
| [UserConnectionPK](reference/data-model.md#userconnectionpk) | inside `USERCONNECTION` | composite key for a user connection. | - |

Join tables: `CUSTOMER_GROUP` links `Customer` and `Group`.

## Order (12)

```mermaid
erDiagram
  Order }o--|| Currency : "has"
  Order ||--o{ OrderProduct : "has"
  Order ||--o{ OrderTotal : "has"
  Order ||--o{ OrderStatusHistory : "has"
  Order ||--o{ OrderAttribute : "has"
  OrderAccount }o--|| Order : "has"
  OrderAccount ||--o{ OrderAccountProduct : "has"
  OrderAccountProduct }o--|| OrderProduct : "has"
  OrderProduct ||--o{ OrderProductAttribute : "has"
  OrderProduct ||--o{ OrderProductPrice : "has"
  OrderProduct ||--o{ OrderProductDownload : "has"
  Transaction }o--|| Order : "has"
  FileHistory { string table "FILE_HISTORY" }
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [CreditCard](reference/data-model.md#creditcard) | inside `ORDERS` | embedded card details on an order (inferred). | - |
| [FileHistory](reference/data-model.md#filehistory) | `FILE_HISTORY` | history of stored files (inferred from table `FILE_HISTORY`). | no entry point reaches it |
| [Order](reference/data-model.md#order) | `ORDERS` | placed order with status, totals, addresses and payment info. | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderAccount](reference/data-model.md#orderaccount) | `ORDER_ACCOUNT` | subscription or recurring account for an order (inferred). | no entry point reaches it |
| [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | `ORDER_ACCOUNT_PRODUCT` | product line within an order account (inferred). | no entry point reaches it |
| [OrderAttribute](reference/data-model.md#orderattribute) | `ORDER_ATTRIBUTE` | extra key-value data on an order. | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderProduct](reference/data-model.md#orderproduct) | `ORDER_PRODUCT` | one product line in an order. | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderProductAttribute](reference/data-model.md#orderproductattribute) | `ORDER_PRODUCT_ATTRIBUTE` | chosen option on an order line. | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderProductDownload](reference/data-model.md#orderproductdownload) | `ORDER_PRODUCT_DOWNLOAD` | download right for a digital product in an order. | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderProductPrice](reference/data-model.md#orderproductprice) | `ORDER_PRODUCT_PRICE` | price applied to an order line. | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderStatusHistory](reference/data-model.md#orderstatushistory) | `ORDER_STATUS_HISTORY` | status change entry with comment on an order. | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderTotal](reference/data-model.md#ordertotal) | `ORDER_TOTAL` | subtotal, tax, shipping or total line of an order. | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |

## Reference (8)

```mermaid
erDiagram
  Country ||--o{ CountryDescription : "has"
  Country ||--o{ Zone : "has"
  Country }o--|| GeoZone : "has"
  Customer }o--|| Language : "has"
  GeoZone ||--o{ GeoZoneDescription : "has"
  Order }o--|| Currency : "has"
  ShippingOrigin }o--|| Country : "has"
  ShippingOrigin }o--|| Zone : "has"
  TaxRate }o--|| Country : "has"
  TaxRate }o--|| Zone : "has"
  User }o--|| Language : "has"
  Zone ||--o{ ZoneDescription : "has"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Country](reference/data-model.md#country) | `COUNTRY` | reference country with ISO code. | nothing; read by `AuthenticateCustomerApi.register`, `CustomerApi.create` +21 |
| [CountryDescription](reference/data-model.md#countrydescription) | `COUNTRY_DESCRIPTION` | country name per language. | no entry point reaches it |
| [Currency](reference/data-model.md#currency) | `CURRENCY` | reference currency. | nothing; read by `OrderApi.checkout`, `ReferencesApi.getCurrency` +2 |
| [GeoZone](reference/data-model.md#geozone) | `GEOZONE` | geographic zone grouping (inferred). | no entry point reaches it |
| [GeoZoneDescription](reference/data-model.md#geozonedescription) | `GEOZONE_DESCRIPTION` | geo zone name per language. | no entry point reaches it |
| [Language](reference/data-model.md#language) | `LANGUAGE` | supported language. | nothing; read by `StoreContactRESTController.contact`, `StoreContactRESTController.store` +62 |
| [Zone](reference/data-model.md#zone) | `ZONE` | state or province within a country. | nothing; read by `AuthenticateCustomerApi.register`, `CustomerApi.create` +21 |
| [ZoneDescription](reference/data-model.md#zonedescription) | `ZONE_DESCRIPTION` | zone name per language. | no entry point reaches it |

Join tables: `MERCHANT_LANGUAGE` links `MerchantStore` and `Language`.

## System (7)

```mermaid
erDiagram
  CustomerOptin }o--|| Optin : "has"
  SystemNotification }o--|| User : "has"
  IntegrationModule { string table "MODULE_CONFIGURATION" }
  MerchantConfiguration { string table "MERCHANT_CONFIGURATION" }
  MerchantLog { string table "MERCHANT_LOG" }
  SystemConfiguration { string table "SYSTEM_CONFIGURATION" }
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [CustomerOptin](reference/data-model.md#customeroptin) | `CUSTOMER_OPTIN` | a customer's sign-up to an opt-in, such as the newsletter. | `CustomerNewsletterApi.create` |
| [IntegrationModule](reference/data-model.md#integrationmodule) | `MODULE_CONFIGURATION` | available payment or shipping module, table `MODULE_CONFIGURATION`. | `SystemRESTController.createOrUpdateModule` |
| [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | `MERCHANT_CONFIGURATION` | store setting by key, including encrypted module configurations. | `PaymentApi.configure`, `ShippingConfigurationApi.configure` +5 |
| [MerchantLog](reference/data-model.md#merchantlog) | `MERCHANT_LOG` | store-level log entries, such as integration errors (inferred). | `OrderShippingApi.shipping` |
| [Optin](reference/data-model.md#optin) | `OPTIN` | opt-in type a store offers, such as newsletter. | `OptinApi.create` |
| [SystemConfiguration](reference/data-model.md#systemconfiguration) | `SYSTEM_CONFIGURATION` | global system setting by key. | no entry point reaches it |
| [SystemNotification](reference/data-model.md#systemnotification) | `SYSTEM_NOTIFICATION` | system-wide notification message (inferred). | no entry point reaches it |

## Common (4)
| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [AuditSection](reference/data-model.md#auditsection) | inside 27 tables | embedded created and modified dates and user, shared by many entities. | - |
| [Billing](reference/data-model.md#billing) | inside `CUSTOMER`, `ORDERS` | embedded billing address and contact of a customer or order. | - |
| [CredentialsReset](reference/data-model.md#credentialsreset) | inside `CUSTOMER`, `USERS` | password reset token and expiry for a customer (inferred). | - |
| [Delivery](reference/data-model.md#delivery) | inside 3 tables | embedded shipping address of a customer or order. | - |

## Shoppingcart (3)

```mermaid
erDiagram
  ShoppingCart ||--o{ ShoppingCartItem : "has"
  ShoppingCartAttributeItem }o--|| ProductAttribute : "has"
  ShoppingCartAttributeItem }o--|| ShoppingCartItem : "has"
  ShoppingCartItem }o--|| Product : "has"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [ShoppingCart](reference/data-model.md#shoppingcart) | `SHOPPING_CART` | cart identified by code, optionally owned by a customer. | `OrderApi.checkout`, `OrderPaymentApi.init` +8 |
| [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | `SHOPPING_CART_ATTR_ITEM` | chosen option on a cart item. | `OrderApi.checkout`, `OrderPaymentApi.init` +8 |
| [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | `SHOPPING_CART_ITEM` | product line in a cart with quantity and price. | `OrderApi.checkout`, `OrderPaymentApi.init` +8 |

## Tax (3)

```mermaid
erDiagram
  Product }o--|| TaxClass : "has"
  TaxClass ||--o{ TaxRate : "has"
  TaxRate ||--o{ TaxRateDescription : "has"
  TaxRate }o--|| Country : "has"
  TaxRate }o--|| Zone : "has"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [TaxClass](reference/data-model.md#taxclass) | `TAX_CLASS` | tax category assigned to products. | `TaxClassApi.create`, `TaxClassApi.delete` +1 |
| [TaxRate](reference/data-model.md#taxrate) | `TAX_RATE` | tax rate for a country or zone and tax class. | `TaxRatesApi.create`, `TaxRatesApi.delete` +1 |
| [TaxRateDescription](reference/data-model.md#taxratedescription) | `TAX_RATE_DESCRIPTION` | tax rate label per language. | `TaxRatesApi.create`, `TaxRatesApi.delete` +1 |

## User (3)

```mermaid
erDiagram
  Customer }o--o{ Group : "CUSTOMER_GROUP"
  Group }o--o{ Permission : "PERMISSION_GROUP"
  SystemNotification }o--|| User : "has"
  User }o--o{ Group : "USER_GROUP"
  User }o--|| Language : "has"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Group](reference/data-model.md#group) | `SM_GROUP` | security group of users or customers, table `SM_GROUP`. | nothing; read by `AuthenticateCustomerApi.register`, `CustomerApi.create` +4 |
| [Permission](reference/data-model.md#permission) | `PERMISSION` | permission granted to groups. | nothing; read by `MarketPlaceApi.signup`, `SecurityApi.permissions` +4 |
| [User](reference/data-model.md#user) | `USERS` | admin user of one or more stores, table `USERS`. | `ResetUserPasswordApi.changePassword`, `ResetUserPasswordApi.passwordResetRequest` +5 |

Join tables: `CUSTOMER_GROUP` links `Customer` and `Group`; `PERMISSION_GROUP` links `Group` and `Permission`; `USER_GROUP` links `User` and `Group`.

## Content (2)

```mermaid
erDiagram
  Content ||--o{ ContentDescription : "has"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Content](reference/data-model.md#content) | `CONTENT` | CMS page or box of a store. | `ContentApi.createBox`, `ContentApi.createPage` +5 |
| [ContentDescription](reference/data-model.md#contentdescription) | `CONTENT_DESCRIPTION` | content texts per language. | `ContentApi.createBox`, `ContentApi.createPage` +5 |

## Shipping (2)

```mermaid
erDiagram
  ShippingOrigin }o--|| Country : "has"
  ShippingOrigin }o--|| Zone : "has"
  Quote { string table "SHIPPING_QUOTE" }
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Quote](reference/data-model.md#quote) | `SHIPPING_QUOTE` | stored shipping quote, table `SHIPPING_QUOTE`. | `OrderShippingApi.shipping` |
| [ShippingOrigin](reference/data-model.md#shippingorigin) | `SHIPING_ORIGIN` | store's ship-from address, table `SHIPING_ORIGIN`. | `ShippingConfigurationApi.saveShippingOrigin` |

## Merchant (1)
| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [MerchantStore](reference/data-model.md#merchantstore) | `MERCHANT_STORE` | one shop, with address, currency, languages and optional parent store. | `MerchantStoreApi.addLogo`, `MerchantStoreApi.create` +3 |

Join tables: `MERCHANT_LANGUAGE` links `MerchantStore` and `Language`.

## Payments (1)

```mermaid
erDiagram
  Transaction }o--|| Order : "has"
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Transaction](reference/data-model.md#transaction) | `SM_TRANSACTION` | payment transaction on an order, table `SM_TRANSACTION`. | `OrderApi.checkout`, `OrderPaymentApi.init` |

