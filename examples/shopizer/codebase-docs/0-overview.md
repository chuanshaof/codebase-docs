# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

> **In one line:** A multi-store online shop backend: catalog, carts, checkout, payments, shipping, content, exposed as a REST API.

## 1. What it does
It stores stores, products with options, variants, prices and stock, categories, customers, carts, orders, payments, tax rules and content pages. Shoppers browse, fill carts and check out through a public API. Store staff manage catalog, orders, users and settings through private API calls. It also serves product images and downloadable files, and sends emails.

## 2. Who uses it
- **Shopper (storefront app):** browses products, manages a cart, registers, logs in, checks out, reads past orders.
- **Store administrator:** manages products, categories, prices, inventory, content, tax and shipping settings.
- **Order staff:** views orders, changes status, records history, lists payment transactions.
- **Super administrator:** creates and manages stores, child stores, users and permission groups.
- **Merchant signing up:** registers a new store through the marketplace signup endpoints.
- **Storefront or browser:** loads product images and static files from the `/static` URLs.

## 3. How it works
```mermaid
flowchart LR
  C["Storefront web app, admin web app, browsers loading images and files."] --> S["One Spring Boot web application with a REST API, backed by one relational database."]
  S --> U0["Database: MySQL in most profiles, H2 for tests and the docker profile."]
  S --> U1["Payments: Braintree, Stripe, PayPal, Beanstream and money order modules (`PaymentModule` implementations)."]
  S --> U2["Shipping: UPS, USPS, Canada Post, custom weight and distance rules (`ShippingQuoteModule` implementations)."]
  S --> U3["Mail: JavaMail via `DefaultEmailSenderImpl` or Amazon SES via `SESEmailSenderImpl`, FreeMarker templates."]
  S --> U4["Files: local disk, Infinispan, Amazon S3 or Google Cloud Storage for images and content files."]
  S --> U5["Search: OpenSearch through `SearchModule`, called by `SearchServiceImpl`."]
  S --> U6["Rules: Drools rules loaded by `DroolsBeanFactory`."]
  S --> U7["Geolocation: MaxMind GeoIP2 via `GeoLocationImpl`; Google Maps services library."]
```

## 4. Main features
- Multi-store and marketplace management
- Product catalog with options, variants and prices
- Categories, manufacturers and catalogs
- Shopping cart with promo codes
- Checkout, orders and order status history
- Payment and shipping module configuration
- Customer accounts, reviews and newsletter opt-ins
- Content pages, boxes and file storage

## 5. Key terms
- **salesmanager:** root Java package (`com.salesmanager`) and the `SalesManagerEntity` base names; the code shows no sales-manager role (inferred: the product's old name).
- **Readable / Persistable:** `Readable*` classes are API output models; `Persistable*` classes are API input models for create and update. Neither is the JPA entity.
- **populator / mapper:** both convert between entities and API models; `ReadableProductPopulator` is the older style, the `Mapper` interface (`ReadableProductMapper`) the newer one.
- **option / option value / attribute:** `ProductOption` is a choice like size, `ProductOptionValue` its value, `ProductAttribute` attaches a value to one product.
- **property:** an attribute marked `attributeDisplayOnly`, shown read-only, not selectable (`ReadableProductPopulator.populate`).
- **variation / variant:** `ProductVariation` is an option-value combination; `ProductVariant` is a sellable SKU of a product built from variations (inferred).
- **inventory / availability:** the `inventory` endpoints write `PRODUCT_AVAILABILITY`; `ProductAvailability` holds quantity, order limits and prices per SKU.
- **property set:** `ProductPropertySetApi` manages `ProductOptionSet` rows in `PRODUCT_OPTION_SET`; the API name and entity name differ.

## 6. How the code is organised
| Module | Holds |
|---|---|
| `shopizer` | parent Maven build, Spring Boot 2.5 parent, shared versions. |
| `sm-core-model` | JPA entities (`Product`, `Order`, `MerchantStore`) and the `SalesManagerEntity` base class. |
| `sm-core` | business services, repositories, integration modules (payment, shipping, CMS, search, email). |
| `sm-core-modules` | shared module contracts and constants for integrations. |
| `sm-shop-model` | API input and output models (`Readable*`, `Persistable*`). |
| `sm-shop` | the runnable app: REST controllers, facades, mappers, populators, security, configuration. |
| `com.salesmanager.shop.store.api` | versioned REST controllers (`v1`, `v2`) and `RestErrorHandler`. |
| `com.salesmanager.shop.store.facade` and `store.controller.*.facade` | facades between controllers and services. |
| `com.salesmanager.core.business.services` | domain services built on `SalesManagerEntityServiceImpl`. |
| `com.salesmanager.core.business.modules` | pluggable integrations for files, payment, shipping and search. |

## 7. Key facts
- Analysed: commit 6a4a0a65a340 on HEAD (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
- Activity: no commits in the 12 months before this analysis ran. Tests: 37 test classes.
- Database (from config files): H2 (tests, docker profile); MySQL (cloud profile, dependency profile, gcp profile, local profile, mysql profile)
- 1204 source files (Java), 114489 lines, 1193 types (tests excluded).
- 313 HTTP endpoints in 56 controllers, 2 other entry points (1 event, 1 main): see [api](5-api.md).
- 92 entities (JPA): see [data-model](2-data-model.md).
- 6 build modules and 64 dependencies: see [integrations](6-integrations.md#build).
- Config files: `application-test.properties` (sm-shop tests), `application.properties` (sm-shop; sm-core tests). Keys: see [integrations](6-integrations.md).
- How to build and run: `README.md`

**Next:** [architecture](1-architecture.md): how the code is built, and the files to open first.
