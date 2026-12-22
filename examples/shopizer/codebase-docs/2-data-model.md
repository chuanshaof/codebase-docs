# Data model
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

## What to understand first

1. Almost everything belongs to a `MerchantStore`, so a query that forgets the store can mix data from different shops.
2. A `Product` is what a shop sells, but its stock and prices are kept in `ProductAvailability`, so change them there.
3. A `ProductVariant` is one sellable version of a product, with its own SKU and its own `ProductAvailability` rows.
4. A `ShoppingCart` points to products by id and SKU, so catalog changes can still affect an open cart (inferred).
5. Checkout turns a `ShoppingCart` into an `Order`; each keeps the other's code or id as a plain value, not a database link.
6. An `Order` copies product names, SKUs, prices and addresses, and keeps only the `Customer` id, so later edits do not change old orders.

## The main tables
Follow an arrow from the one to the many: one customer, many orders. A dotted one is a guess from a field name. Only the tables to know first; the rest are under "Look up a table".

```mermaid
flowchart LR
  Customer["<b>Customer</b>"]
  Order["<b>Order</b><br/>+ OrderAttribute<br/>+ OrderStatusHistory<br/>+ OrderTotal"]
  Product["<b>Product</b><br/>+ DigitalProduct<br/>+ ProductDescription<br/>+ ProductRelationship"]
  ProductAvailability["<b>ProductAvailability</b>"]
  ProductVariant["<b>ProductVariant</b>"]
  ShoppingCart["<b>ShoppingCart</b>"]
  Product --> ProductAvailability
  Product --> ProductVariant
  Customer -->|owner| Product
  ProductVariant --> ProductAvailability
  Customer -.->|customerId| Order
  Customer -.->|customerId| ShoppingCart
  Order -.->|orderId| ShoppingCart
```

Not drawn, because so many entities point to them: `MerchantStore`.

<details>
<summary>How to read the pictures</summary>

- A box is a table.
- A line starting with + in a box is a smaller table linked only to that one.
- ↺ in a box is a field that points to another row of the same table, such as a parent.
- `A --> B`: one A has many B (one customer, many orders). Each B row stores the id of its A.
- `A <--> B`: many to many. A name on the arrow is the join table, which stores the pairs of ids.
- `A --- B`: the code declares it one to one.
- Dotted arrow: a guess from a field name. B keeps an id named after A, but the code declares no link.
- A name on a plain arrow is the field in B, shown when it says more than the name of A.
- Dashed box: a table of another area, named under it.

</details>

## Look up a table
An entity is a class the code works with; each object is one row in its table. 92 entities, 82 with their own table, 7 join tables (linking two entities, with no class of its own). Fields, relations, enum values and repository queries per entity: [reference/data-model](reference/data-model.md).

"Written by" names the entry points (endpoints, handlers) whose calls reach a write to the table, found by following calls in the code: one reached through a framework or reflection may be missing.

Jump to: [Catalog: product (28)](#catalog-product-28) · [Catalog: catalog (2)](#catalog-catalog-2) · [Catalog: category (2)](#catalog-category-2) · [Customer (14)](#customer-14) · [Order (12)](#order-12) · [Reference (8)](#reference-8) · [System (7)](#system-7) · [Common (4)](#common-4) · [Shoppingcart (3)](#shoppingcart-3) · [Tax (3)](#tax-3) · [User (3)](#user-3) · [Content (2)](#content-2) · [Shipping (2)](#shipping-2) · [Merchant (1)](#merchant-1) · [Payments (1)](#payments-1)

### Catalog: product (28)

<details>
<summary>Picture and tables: Product, ProductOption, ProductOptionValue +25</summary>

```mermaid
flowchart LR
  Category["<b>Category</b><br/>(Catalog: category)"]
  Customer["<b>Customer</b><br/>(Customer)"]
  Manufacturer["<b>Manufacturer</b><br/>+ ManufacturerDescription"]
  OrderProductAttribute["<b>OrderProductAttribute</b><br/>(Order)"]
  Product["<b>Product</b><br/>+ DigitalProduct<br/>+ ProductDescription<br/>+ ProductRelationship"]
  ProductAttribute["<b>ProductAttribute</b>"]
  ProductAvailability["<b>ProductAvailability</b>"]
  ProductImage["<b>ProductImage</b><br/>+ ProductImageDescription"]
  ProductOption["<b>ProductOption</b><br/>+ ProductOptionDescription"]
  ProductOptionSet["<b>ProductOptionSet</b>"]
  ProductOptionValue["<b>ProductOptionValue</b><br/>+ ProductOptionValueDescription"]
  ProductPrice["<b>ProductPrice</b><br/>+ ProductPriceDescription"]
  ProductReview["<b>ProductReview</b><br/>+ ProductReviewDescription"]
  ProductType["<b>ProductType</b><br/>+ ProductTypeDescription"]
  ProductVariant["<b>ProductVariant</b>"]
  ProductVariantGroup["<b>ProductVariantGroup</b>"]
  ProductVariantImage["<b>ProductVariantImage</b>"]
  ProductVariantImageDescription["<b>ProductVariantImageDescription</b>"]
  ProductVariation["<b>ProductVariation</b>"]
  ShoppingCartAttributeItem["<b>ShoppingCartAttributeItem</b><br/>(Shoppingcart)"]
  ShoppingCartItem["<b>ShoppingCartItem</b><br/>(Shoppingcart)"]
  TaxClass["<b>TaxClass</b><br/>(Tax)"]
  Customer --> ProductReview
  Product --> ProductAvailability
  Product --> ProductAttribute
  Product --> ProductImage
  Product <-->|PRODUCT_CATEGORY| Category
  Product --> ProductVariant
  Manufacturer --> Product
  ProductType --> Product
  TaxClass --> Product
  Customer -->|owner| Product
  ProductOption --> ProductAttribute
  ProductOptionValue --> ProductAttribute
  ProductVariant --> ProductAvailability
  ProductAvailability --> ProductPrice
  ProductOption --> ProductOptionSet
  ProductOptionSet <-->|PRODUCT_OPT_SET_OPT_VALUE| ProductOptionValue
  ProductOptionSet <-->|PRODUCT_OPT_SET_PRD_TYPE| ProductType
  ProductReview --- Product
  ProductVariation -->|variationValue| ProductVariant
  ProductVariantGroup --> ProductVariant
  ProductVariantGroup --> ProductVariantImage
  ProductVariantImage --> ProductVariantImageDescription
  Product --> ProductVariantImageDescription
  ProductOption --> ProductVariation
  ProductOptionValue --> ProductVariation
  ProductOption -.->|productOptionId| OrderProductAttribute
  ProductOptionValue -.->|productOptionValueId| OrderProductAttribute
  ProductAttribute -.->|productAttributeId| ShoppingCartAttributeItem
  Product -.->|productId| ShoppingCartItem
  classDef outside stroke-dasharray: 4 4
  class Category,Customer,OrderProductAttribute,ShoppingCartAttributeItem,ShoppingCartItem,TaxClass outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [DigitalProduct](reference/data-model.md#digitalproduct) | `PRODUCT_DIGITAL` | the downloadable file that belongs to a product | nothing; read by `OrderApi.checkout` |
| [Manufacturer](reference/data-model.md#manufacturer) | `MANUFACTURER` | a brand or maker of products | `ProductManufacturerApi.create`, `ProductManufacturerApi.delete` +1 |
| [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | `MANUFACTURER_DESCRIPTION` | translated name and link of a manufacturer | `ProductManufacturerApi.create`, `ProductManufacturerApi.delete` +1 |
| [Optionable](reference/data-model.md#optionable) | - | marks things that carry an option and value (inferred) | - |
| [Product](reference/data-model.md#product) | `PRODUCT` | an item that a store sells | `CategoryApi.delete`, `ProductApi.addProductToCategory` +10 |
| [ProductAttribute](reference/data-model.md#productattribute) | `PRODUCT_ATTRIBUTE` | one option value attached to a product, with extra price | `CategoryApi.delete`, `ProductApi.addProductToCategory` +15 |
| [ProductAvailability](reference/data-model.md#productavailability) | `PRODUCT_AVAILABILITY` | stock of a product or variant, with its prices | `CategoryApi.delete`, `ProductApi.addProductToCategory` +21 |
| [ProductDescription](reference/data-model.md#productdescription) | `PRODUCT_DESCRIPTION` | translated name, text and URL of a product | `CategoryApi.delete`, `ProductApi.addProductToCategory` +10 |
| [ProductDimensions](reference/data-model.md#productdimensions) | inside `PRODUCT_AVAILABILITY` | size and weight embedded in a stock record | - |
| [ProductImage](reference/data-model.md#productimage) | `PRODUCT_IMAGE` | an image or video link of a product | `CategoryApi.delete`, `ProductApi.addProductToCategory` +14 |
| [ProductImageDescription](reference/data-model.md#productimagedescription) | `PRODUCT_IMAGE_DESCRIPTION` | translated alternative text of a product image | `CategoryApi.delete`, `ProductApi.addProductToCategory` +14 |
| [ProductOption](reference/data-model.md#productoption) | `PRODUCT_OPTION` | a reusable choice, such as size or colour | `ProductAttributeOptionApi.createOption`, `ProductAttributeOptionApi.deleteOption` +1 |
| [ProductOptionDescription](reference/data-model.md#productoptiondescription) | `PRODUCT_OPTION_DESC` | translated name of a product option | `ProductAttributeOptionApi.createOption`, `ProductAttributeOptionApi.deleteOption` +1 |
| [ProductOptionSet](reference/data-model.md#productoptionset) | `PRODUCT_OPTION_SET` | an option and its values, offered for product types | `ProductPropertySetApi.create`, `ProductPropertySetApi.delete` +1 |
| [ProductOptionValue](reference/data-model.md#productoptionvalue) | `PRODUCT_OPTION_VALUE` | one value of an option, such as red | `ProductAttributeOptionApi.addOptionValueImage`, `ProductAttributeOptionApi.createAttribute` +7 |
| [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | `PRODUCT_OPTION_VALUE_DESCRIPTION` | translated name of an option value | `ProductAttributeOptionApi.addOptionValueImage`, `ProductAttributeOptionApi.createAttribute` +7 |
| [ProductPrice](reference/data-model.md#productprice) | `PRODUCT_PRICE` | a price of a stock record, with optional special price | `CategoryApi.delete`, `ProductApi.addProductToCategory` +24 |
| [ProductPriceDescription](reference/data-model.md#productpricedescription) | `PRODUCT_PRICE_DESCRIPTION` | translated text shown with a price | `CategoryApi.delete`, `ProductApi.addProductToCategory` +24 |
| [ProductRelationship](reference/data-model.md#productrelationship) | `PRODUCT_RELATIONSHIP` | links related products, or puts products in a named group | `CategoryApi.delete`, `ProductApi.addProductToCategory` +15 |
| [ProductReview](reference/data-model.md#productreview) | `PRODUCT_REVIEW` | a customer's rating of a product | `CategoryApi.delete`, `ProductApi.delete` +4 |
| [ProductReviewDescription](reference/data-model.md#productreviewdescription) | `PRODUCT_REVIEW_DESCRIPTION` | translated text of a product review | `CategoryApi.delete`, `ProductApi.delete` +4 |
| [ProductType](reference/data-model.md#producttype) | `PRODUCT_TYPE` | a kind of product, such as general or service | `ProductTypeApi.create`, `ProductTypeApi.delete` +1 |
| [ProductTypeDescription](reference/data-model.md#producttypedescription) | `PRODUCT_TYPE_DESCRIPTION` | translated name of a product type | `ProductTypeApi.create`, `ProductTypeApi.delete` +1 |
| [ProductVariant](reference/data-model.md#productvariant) | `PRODUCT_VARIANT` | a sellable version of a product, with its own SKU | `CategoryApi.delete`, `ProductApi.addProductToCategory` +18 |
| [ProductVariantGroup](reference/data-model.md#productvariantgroup) | `PRODUCT_VARIANT_GROUP` | variants of a product that share images | `ProductVariantGroupApi.addImage`, `ProductVariantGroupApi.create` +3 |
| [ProductVariantImage](reference/data-model.md#productvariantimage) | `PRODUCT_VAR_IMAGE` | an image shared by a group of variants | `ProductVariantGroupApi.addImage`, `ProductVariantGroupApi.create` +3 |
| [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | `PRODUCT_VAR_IMAGE_DESCRIPTION` | translated alternative text of a variant image | `ProductVariantGroupApi.addImage`, `ProductVariantGroupApi.create` +3 |
| [ProductVariation](reference/data-model.md#productvariation) | `PRODUCT_VARIATION` | a reusable pair of one option and one value | `ProductVariationApi.create`, `ProductVariationApi.delete` +1 |

Join tables: `PRODUCT_CATEGORY` links `Product` and `Category`; `PRODUCT_OPT_SET_OPT_VALUE` links `ProductOptionSet` and `ProductOptionValue`; `PRODUCT_OPT_SET_PRD_TYPE` links `ProductOptionSet` and `ProductType`.

</details>

### Catalog: catalog (2)

<details>
<summary>Picture and tables: CatalogCategoryEntry, Catalog</summary>

```mermaid
flowchart LR
  Catalog["<b>Catalog</b>"]
  CatalogCategoryEntry["<b>CatalogCategoryEntry</b>"]
  Category["<b>Category</b><br/>(Catalog: category)"]
  Catalog --> CatalogCategoryEntry
  Category --> CatalogCategoryEntry
  classDef outside stroke-dasharray: 4 4
  class Category outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Catalog](reference/data-model.md#catalog) | `CATALOG` | a named selection of categories in a store | `CatalogApi.createCatalog`, `CatalogApi.deleteCatalog` +1 |
| [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | `CATALOG_ENTRY` | places one category in one catalog | `CatalogApi.addCatalogEntry`, `CatalogApi.createCatalog` +3 |

</details>

### Catalog: category (2)

<details>
<summary>Picture and tables: Category, CategoryDescription</summary>

```mermaid
flowchart LR
  CatalogCategoryEntry["<b>CatalogCategoryEntry</b><br/>(Catalog: catalog)"]
  Category["<b>Category</b><br/>+ CategoryDescription<br/>↺ parent"]
  Product["<b>Product</b><br/>(Catalog: product)"]
  Category --> CatalogCategoryEntry
  Product <-->|PRODUCT_CATEGORY| Category
  classDef outside stroke-dasharray: 4 4
  class CatalogCategoryEntry,Product outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Category](reference/data-model.md#category) | `CATEGORY` | a node in a store's product category tree | `CategoryApi.create`, `CategoryApi.delete` +3 |
| [CategoryDescription](reference/data-model.md#categorydescription) | `CATEGORY_DESCRIPTION` | translated name, URL and search text of a category | `CategoryApi.create`, `CategoryApi.delete` +3 |

Join tables: `PRODUCT_CATEGORY` links `Product` and `Category`.

</details>

### Customer (14)

<details>
<summary>Picture and tables: Customer, CustomerAttribute, CustomerOption +11</summary>

```mermaid
flowchart LR
  Customer["<b>Customer</b>"]
  CustomerAttribute["<b>CustomerAttribute</b>"]
  CustomerOption["<b>CustomerOption</b><br/>+ CustomerOptionDescription"]
  CustomerOptionSet["<b>CustomerOptionSet</b>"]
  CustomerOptionValue["<b>CustomerOptionValue</b><br/>+ CustomerOptionValueDescription"]
  CustomerReview["<b>CustomerReview</b><br/>+ CustomerReviewDescription"]
  Group["<b>Group</b><br/>(User)"]
  Language["<b>Language</b><br/>(Reference)"]
  Order["<b>Order</b><br/>(Order)"]
  Product["<b>Product</b><br/>(Catalog: product)"]
  ProductReview["<b>ProductReview</b><br/>(Catalog: product)"]
  Quote["<b>Quote</b><br/>(Shipping)"]
  ShoppingCart["<b>ShoppingCart</b><br/>(Shoppingcart)"]
  Customer --> CustomerAttribute
  Language -->|defaultLanguage| Customer
  Customer --> ProductReview
  Customer <-->|CUSTOMER_GROUP| Group
  CustomerOption --> CustomerAttribute
  CustomerOptionValue --> CustomerAttribute
  CustomerOption --> CustomerOptionSet
  CustomerOptionValue --> CustomerOptionSet
  CustomerReview ---|reviewedCustomer| Customer
  Customer -->|owner| Product
  Customer -.->|customerId| Order
  Customer -.->|customerId| Quote
  Customer -.->|customerId| ShoppingCart
  classDef outside stroke-dasharray: 4 4
  class Group,Language,Order,Product,ProductReview,Quote,ShoppingCart outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [AbstractUserConnection](reference/data-model.md#abstractuserconnection) | - | base class for a link to an outside login account (inferred) | - |
| [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | `USERCONNECTION` | outside login link identified by a combined key | no entry point reaches it |
| [Customer](reference/data-model.md#customer) | `CUSTOMER` | a shopper of one store, with login and addresses | `AuthenticateCustomerApi.changePassword`, `AuthenticateCustomerApi.register` +8 |
| [CustomerAttribute](reference/data-model.md#customerattribute) | `CUSTOMER_ATTRIBUTE` | a customer's answer to a custom question | `AuthenticateCustomerApi.changePassword`, `AuthenticateCustomerApi.register` +8 |
| [CustomerOption](reference/data-model.md#customeroption) | `CUSTOMER_OPTION` | a custom question that a store asks its customers | nothing; read by `AuthenticateCustomerApi.register`, `CustomerApi.create` +2 |
| [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | `CUSTOMER_OPTION_DESC` | translated text of a customer question | no entry point reaches it |
| [CustomerOptionSet](reference/data-model.md#customeroptionset) | `CUSTOMER_OPTION_SET` | links a customer question to a possible answer | no entry point reaches it |
| [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | `CUSTOMER_OPTION_VALUE` | a possible answer to a customer question | no entry point reaches it |
| [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | `CUSTOMER_OPT_VAL_DESCRIPTION` | translated text of a possible answer | no entry point reaches it |
| [CustomerReview](reference/data-model.md#customerreview) | `CUSTOMER_REVIEW` | a rating that one customer gives another | `CustomerReviewApi.create`, `CustomerReviewApi.delete` |
| [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | `CUSTOMER_REVIEW_DESCRIPTION` | translated text of a customer review | `CustomerReviewApi.create`, `CustomerReviewApi.delete` |
| [RemoteUser](reference/data-model.md#remoteuser) | - | a user known from an outside login service (inferred) | - |
| [UserConnection](reference/data-model.md#userconnection) | `UserConnection` | a customer's link to an outside login account (inferred) | no entry point reaches it |
| [UserConnectionPK](reference/data-model.md#userconnectionpk) | inside `USERCONNECTION` | the combined key of an outside login link | - |

Join tables: `CUSTOMER_GROUP` links `Customer` and `Group`.

</details>

### Order (12)

<details>
<summary>Picture and tables: Order, OrderProduct, OrderProductAttribute +9</summary>

```mermaid
flowchart LR
  Currency["<b>Currency</b><br/>(Reference)"]
  Customer["<b>Customer</b><br/>(Customer)"]
  Order["<b>Order</b><br/>+ OrderAttribute<br/>+ OrderStatusHistory<br/>+ OrderTotal"]
  OrderAccount["<b>OrderAccount</b>"]
  OrderAccountProduct["<b>OrderAccountProduct</b>"]
  OrderProduct["<b>OrderProduct</b><br/>+ OrderProductDownload<br/>+ OrderProductPrice"]
  OrderProductAttribute["<b>OrderProductAttribute</b>"]
  ProductOption["<b>ProductOption</b><br/>(Catalog: product)"]
  ProductOptionValue["<b>ProductOptionValue</b><br/>(Catalog: product)"]
  Quote["<b>Quote</b><br/>(Shipping)"]
  ShoppingCart["<b>ShoppingCart</b><br/>(Shoppingcart)"]
  Transaction["<b>Transaction</b><br/>(Payments)"]
  Currency --> Order
  Order --> OrderProduct
  Order --> OrderAccount
  OrderAccount --> OrderAccountProduct
  OrderProduct --> OrderAccountProduct
  OrderProduct --> OrderProductAttribute
  Order --> Transaction
  Customer -.->|customerId| Order
  ProductOption -.->|productOptionId| OrderProductAttribute
  ProductOptionValue -.->|productOptionValueId| OrderProductAttribute
  Order -.->|orderId| Quote
  Order -.->|orderId| ShoppingCart
  classDef outside stroke-dasharray: 4 4
  class Currency,Customer,ProductOption,ProductOptionValue,Quote,ShoppingCart,Transaction outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [CreditCard](reference/data-model.md#creditcard) | inside `ORDERS` | card details embedded in an order | - |
| [FileHistory](reference/data-model.md#filehistory) | `FILE_HISTORY` | size, dates and download count of a store's file | no entry point reaches it |
| [Order](reference/data-model.md#order) | `ORDERS` | a completed purchase, with copied addresses and totals | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderAccount](reference/data-model.md#orderaccount) | `ORDER_ACCOUNT` | recurring billing account linked to an order (inferred) | no entry point reaches it |
| [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | `ORDER_ACCOUNT_PRODUCT` | one product billed through an order account | no entry point reaches it |
| [OrderAttribute](reference/data-model.md#orderattribute) | `ORDER_ATTRIBUTE` | an extra key and value stored with an order | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderProduct](reference/data-model.md#orderproduct) | `ORDER_PRODUCT` | one order line, with copied product name and SKU | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderProductAttribute](reference/data-model.md#orderproductattribute) | `ORDER_PRODUCT_ATTRIBUTE` | an option chosen for an order line, copied at purchase | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderProductDownload](reference/data-model.md#orderproductdownload) | `ORDER_PRODUCT_DOWNLOAD` | a file the buyer can download, with limits | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderProductPrice](reference/data-model.md#orderproductprice) | `ORDER_PRODUCT_PRICE` | the price copied to an order line | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderStatusHistory](reference/data-model.md#orderstatushistory) | `ORDER_STATUS_HISTORY` | one status change of an order, with a comment | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |
| [OrderTotal](reference/data-model.md#ordertotal) | `ORDER_TOTAL` | one line of an order's total, such as tax | `OrderApi.checkout`, `OrderApi.updateOrderCustomer` +2 |

</details>

### Reference (8)

<details>
<summary>Picture and tables: Country, Zone, GeoZone +5</summary>

```mermaid
flowchart LR
  Country["<b>Country</b><br/>+ CountryDescription"]
  Currency["<b>Currency</b>"]
  Customer["<b>Customer</b><br/>(Customer)"]
  GeoZone["<b>GeoZone</b><br/>+ GeoZoneDescription"]
  Language["<b>Language</b>"]
  Order["<b>Order</b><br/>(Order)"]
  ShippingOrigin["<b>ShippingOrigin</b><br/>(Shipping)"]
  TaxRate["<b>TaxRate</b><br/>(Tax)"]
  User["<b>User</b><br/>(User)"]
  Zone["<b>Zone</b><br/>+ ZoneDescription"]
  Country --> Zone
  GeoZone --> Country
  Language -->|defaultLanguage| Customer
  Currency --> Order
  Country --> ShippingOrigin
  Zone --> ShippingOrigin
  Country --> TaxRate
  TaxRate --- Zone
  Language -->|defaultLanguage| User
  classDef outside stroke-dasharray: 4 4
  class Customer,Order,ShippingOrigin,TaxRate,User outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Country](reference/data-model.md#country) | `COUNTRY` | a country, with its zones | nothing; read by `AuthenticateCustomerApi.register`, `CustomerApi.create` +21 |
| [CountryDescription](reference/data-model.md#countrydescription) | `COUNTRY_DESCRIPTION` | translated name of a country | no entry point reaches it |
| [Currency](reference/data-model.md#currency) | `CURRENCY` | a currency that stores can use | nothing; read by `OrderApi.checkout`, `ReferencesApi.getCurrency` +2 |
| [GeoZone](reference/data-model.md#geozone) | `GEOZONE` | a group of countries | no entry point reaches it |
| [GeoZoneDescription](reference/data-model.md#geozonedescription) | `GEOZONE_DESCRIPTION` | translated name of a group of countries | no entry point reaches it |
| [Language](reference/data-model.md#language) | `LANGUAGE` | a language that stores can use | nothing; read by `StoreContactRESTController.contact`, `StoreContactRESTController.store` +62 |
| [Zone](reference/data-model.md#zone) | `ZONE` | a state or province of a country | nothing; read by `AuthenticateCustomerApi.register`, `CustomerApi.create` +21 |
| [ZoneDescription](reference/data-model.md#zonedescription) | `ZONE_DESCRIPTION` | translated name of a zone | no entry point reaches it |

Join tables: `MERCHANT_LANGUAGE` links `MerchantStore` and `Language`.

</details>

### System (7)

<details>
<summary>Picture and tables: CustomerOptin, Optin, SystemNotification +4</summary>

```mermaid
flowchart LR
  CustomerOptin["<b>CustomerOptin</b>"]
  Optin["<b>Optin</b>"]
  SystemNotification["<b>SystemNotification</b>"]
  User["<b>User</b><br/>(User)"]
  Optin --> CustomerOptin
  User --> SystemNotification
  classDef outside stroke-dasharray: 4 4
  class User outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [CustomerOptin](reference/data-model.md#customeroptin) | `CUSTOMER_OPTIN` | one person's sign-up, for example to a newsletter | `CustomerNewsletterApi.create` |
| [IntegrationModule](reference/data-model.md#integrationmodule) | `MODULE_CONFIGURATION` | an available payment or shipping module and its settings template | `SystemRESTController.createOrUpdateModule` |
| [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | `MERCHANT_CONFIGURATION` | one setting of a store, stored as key and value | `PaymentApi.configure`, `ShippingConfigurationApi.configure` +5 |
| [MerchantLog](reference/data-model.md#merchantlog) | `MERCHANT_LOG` | a log message about a store and module | `OrderShippingApi.shipping` |
| [Optin](reference/data-model.md#optin) | `OPTIN` | a type of sign-up that a store offers | `OptinApi.create` |
| [SystemConfiguration](reference/data-model.md#systemconfiguration) | `SYSTEM_CONFIGURATION` | one setting of the whole system | no entry point reaches it |
| [SystemNotification](reference/data-model.md#systemnotification) | `SYSTEM_NOTIFICATION` | a dated message for a store or user | no entry point reaches it |

</details>

### Common (4)

<details>
<summary>Tables: AuditSection, Billing, CredentialsReset +1</summary>

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [AuditSection](reference/data-model.md#auditsection) | inside 27 tables | creation and change details embedded in many records | - |
| [Billing](reference/data-model.md#billing) | inside `CUSTOMER`, `ORDERS` | billing name and address stored inside a customer or order | - |
| [CredentialsReset](reference/data-model.md#credentialsreset) | inside `CUSTOMER`, `USERS` | password reset request data stored with a customer or user | - |
| [Delivery](reference/data-model.md#delivery) | inside 3 tables | delivery name and address stored inside other records | - |

</details>

### Shoppingcart (3)

<details>
<summary>Picture and tables: ShoppingCart, ShoppingCartItem, ShoppingCartAttributeItem</summary>

```mermaid
flowchart LR
  Customer["<b>Customer</b><br/>(Customer)"]
  Order["<b>Order</b><br/>(Order)"]
  Product["<b>Product</b><br/>(Catalog: product)"]
  ProductAttribute["<b>ProductAttribute</b><br/>(Catalog: product)"]
  ShoppingCart["<b>ShoppingCart</b>"]
  ShoppingCartAttributeItem["<b>ShoppingCartAttributeItem</b>"]
  ShoppingCartItem["<b>ShoppingCartItem</b>"]
  ShoppingCart --> ShoppingCartItem
  ShoppingCartItem --> ShoppingCartAttributeItem
  Customer -.->|customerId| ShoppingCart
  Order -.->|orderId| ShoppingCart
  ProductAttribute -.->|productAttributeId| ShoppingCartAttributeItem
  Product -.->|productId| ShoppingCartItem
  classDef outside stroke-dasharray: 4 4
  class Customer,Order,Product,ProductAttribute outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [ShoppingCart](reference/data-model.md#shoppingcart) | `SHOPPING_CART` | a shopper's open cart, found by its code | `OrderApi.checkout`, `OrderPaymentApi.init` +8 |
| [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | `SHOPPING_CART_ATTR_ITEM` | an option chosen for a cart item | `OrderApi.checkout`, `OrderPaymentApi.init` +8 |
| [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | `SHOPPING_CART_ITEM` | one product and its quantity in a cart | `OrderApi.checkout`, `OrderPaymentApi.init` +8 |

</details>

### Tax (3)

<details>
<summary>Picture and tables: TaxRate, TaxClass, TaxRateDescription</summary>

```mermaid
flowchart LR
  Country["<b>Country</b><br/>(Reference)"]
  Product["<b>Product</b><br/>(Catalog: product)"]
  TaxClass["<b>TaxClass</b>"]
  TaxRate["<b>TaxRate</b><br/>+ TaxRateDescription<br/>↺ parent"]
  Zone["<b>Zone</b><br/>(Reference)"]
  TaxClass --> Product
  TaxClass --> TaxRate
  Country --> TaxRate
  TaxRate --- Zone
  classDef outside stroke-dasharray: 4 4
  class Country,Product,Zone outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [TaxClass](reference/data-model.md#taxclass) | `TAX_CLASS` | a tax category given to products | `TaxClassApi.create`, `TaxClassApi.delete` +1 |
| [TaxRate](reference/data-model.md#taxrate) | `TAX_RATE` | a tax percentage for a class and place | `TaxRatesApi.create`, `TaxRatesApi.delete` +1 |
| [TaxRateDescription](reference/data-model.md#taxratedescription) | `TAX_RATE_DESCRIPTION` | translated name of a tax rate | `TaxRatesApi.create`, `TaxRatesApi.delete` +1 |

</details>

### User (3)

<details>
<summary>Picture and tables: Group, User, Permission</summary>

```mermaid
flowchart LR
  Customer["<b>Customer</b><br/>(Customer)"]
  Group["<b>Group</b>"]
  Language["<b>Language</b><br/>(Reference)"]
  Permission["<b>Permission</b>"]
  SystemNotification["<b>SystemNotification</b><br/>(System)"]
  User["<b>User</b>"]
  Customer <-->|CUSTOMER_GROUP| Group
  Group <-->|PERMISSION_GROUP| Permission
  User --> SystemNotification
  User <-->|USER_GROUP| Group
  Language -->|defaultLanguage| User
  classDef outside stroke-dasharray: 4 4
  class Customer,Language,SystemNotification outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Group](reference/data-model.md#group) | `SM_GROUP` | a group of users with the same permissions | nothing; read by `AuthenticateCustomerApi.register`, `CustomerApi.create` +4 |
| [Permission](reference/data-model.md#permission) | `PERMISSION` | a single right that groups can have | nothing; read by `MarketPlaceApi.signup`, `SecurityApi.permissions` +4 |
| [User](reference/data-model.md#user) | `USERS` | a staff member who manages a store | `ResetUserPasswordApi.changePassword`, `ResetUserPasswordApi.passwordResetRequest` +5 |

Join tables: `CUSTOMER_GROUP` links `Customer` and `Group`; `PERMISSION_GROUP` links `Group` and `Permission`; `USER_GROUP` links `User` and `Group`.

</details>

### Content (2)

<details>
<summary>Picture and tables: Content, ContentDescription</summary>

```mermaid
flowchart LR
  Content["<b>Content</b>"]
  ContentDescription["<b>ContentDescription</b>"]
  Content --> ContentDescription
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Content](reference/data-model.md#content) | `CONTENT` | a page or content box of a store | `ContentApi.createBox`, `ContentApi.createPage` +5 |
| [ContentDescription](reference/data-model.md#contentdescription) | `CONTENT_DESCRIPTION` | translated text and URL of a page or box | `ContentApi.createBox`, `ContentApi.createPage` +5 |

</details>

### Shipping (2)

<details>
<summary>Picture and tables: Quote, ShippingOrigin</summary>

```mermaid
flowchart LR
  Country["<b>Country</b><br/>(Reference)"]
  Customer["<b>Customer</b><br/>(Customer)"]
  Order["<b>Order</b><br/>(Order)"]
  Quote["<b>Quote</b>"]
  ShippingOrigin["<b>ShippingOrigin</b>"]
  Zone["<b>Zone</b><br/>(Reference)"]
  Country --> ShippingOrigin
  Zone --> ShippingOrigin
  Order -.->|orderId| Quote
  Customer -.->|customerId| Quote
  classDef outside stroke-dasharray: 4 4
  class Country,Customer,Order,Zone outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Quote](reference/data-model.md#quote) | `SHIPPING_QUOTE` | a shipping price offered for a cart or order | `OrderShippingApi.shipping` |
| [ShippingOrigin](reference/data-model.md#shippingorigin) | `SHIPING_ORIGIN` | the address a store ships from | `ShippingConfigurationApi.saveShippingOrigin` |

</details>

### Merchant (1)

<details>
<summary>Tables: MerchantStore</summary>

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [MerchantStore](reference/data-model.md#merchantstore) | `MERCHANT_STORE` | a shop; almost all other data belongs to one | `MerchantStoreApi.addLogo`, `MerchantStoreApi.create` +3 |

Join tables: `MERCHANT_LANGUAGE` links `MerchantStore` and `Language`.

</details>

### Payments (1)

<details>
<summary>Picture and tables: Transaction</summary>

```mermaid
flowchart LR
  Order["<b>Order</b><br/>(Order)"]
  Transaction["<b>Transaction</b>"]
  Order --> Transaction
  classDef outside stroke-dasharray: 4 4
  class Order outside
```

| entity | table | meaning | written by (entry points) |
|---|---|---|---|
| [Transaction](reference/data-model.md#transaction) | `SM_TRANSACTION` | one payment step, such as authorize, capture or refund | `OrderApi.checkout`, `OrderPaymentApi.init` |

</details>

