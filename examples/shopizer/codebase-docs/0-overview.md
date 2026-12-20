# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

> **In one line:** An open-source e-commerce backend: catalog, carts, checkout, payments and store administration over a REST API.

## 1. What it does
It stores products, prices, stock, customers, carts, orders, payments and web content for one or more shops. A storefront uses its API to browse, fill a cart and check out. An admin tool uses it to manage the catalog, orders, tax, shipping and payment settings. It also serves product images, sends emails and feeds a product search index.

## 2. Who uses it
- **Shoppers, through a storefront app:** browse products, manage a cart, register, log in, check out, view their orders.
- **Store administrators:** manage products, categories, content, customers, orders, tax, shipping and payment modules under `/api/v1/private/`.
- **Superadmins:** work across all stores; `AuthorizationUtils.authorizeUser` skips the store check for `Constants.GROUP_SUPERADMIN`.
- **New merchants:** sign up a store through `POST /api/v1/store/signup` and verify it by token.
- **Browsers and email clients:** load product images and static files from `/static/` URLs.
- **Operations:** read the version from `GET /` and health from the actuator endpoints configured in `application.properties`.

## 3. How it works
```mermaid
flowchart LR
  C["Storefront and admin web clients over REST; browsers fetching images and files."] --> S["One Spring Boot web application (`sm-shop`) with a REST API and a relational database."]
  S --> U0["Database: MySQL in most profiles; H2 for tests and the docker profile."]
  S --> U1["Payments: Braintree, Stripe, PayPal, Beanstream and money order modules behind `PaymentModule`."]
  S --> U2["Shipping quotes: UPS, USPS, store pickup, weight and distance rules behind `ShippingQuoteModule`; Canada Post starter dependency."]
  S --> U3["Mail: Spring `JavaMailSender` or Amazon SES, with Freemarker templates (`DefaultEmailSenderImpl`, `SESEmailSenderImpl`)."]
  S --> U4["Files: Amazon S3, Google Cloud Storage, Infinispan or local disk for images and content files."]
  S --> U5["Search: OpenSearch through `SearchModule`, called from `SearchServiceImpl`."]
  S --> U6["Rules: Drools, loaded by `DroolsBeanFactory`."]
  S --> U7["Geolocation: MaxMind GeoIP2 in `GeoLocationImpl`."]
```

## 4. Main features
- Product catalog with options, variants, prices and stock
- Categories, manufacturers, catalogs and product groups
- Shopping cart with promo codes
- Checkout with shipping quotes, tax and order totals
- Payment start, plus capture and refund endpoints
- Customer accounts, reviews and newsletter opt-in
- Web content: pages, boxes, images and files
- Several stores with admin users, groups and permissions

## 5. Key terms
- **salesmanager:** the old product name; it is the root Java package `com.salesmanager`, not a business role.
- **Readable / Persistable:** API model pairs; Readable is what the API returns, Persistable is what a client sends to save (inferred from `ReadableCatalogMapper`, `PersistableCatalogMapper`).
- **Populator / Mapper:** two generations of entity-to-API converters, both still used, such as `ReadableProductPopulator` and `ReadableProductMapper`.
- **Availability / inventory:** the API says inventory; the entity `ProductAvailability` holds quantity, order limits and prices per SKU.
- **Variation / variant:** `ProductVariation` is an option-value pair; `ProductVariant` is a sellable SKU of a product (inferred).
- **Property set:** the API path `/product/property/set` stores `ProductOptionSet` records grouping options for a product type.
- **Optin:** a consent type (`Optin`) and a customer's sign-up to it (`CustomerOptin`), used for the newsletter.
- **Expedition:** used in `ShippingExpeditionApi`; unclear from the code, ask the team.

## 6. How the code is organised
| Module | Holds |
|---|---|
| `sm-core-model` | JPA entities and shared core model classes. |
| `sm-core` | business services, repositories, file storage backends, payment and shipping integrations. |
| `sm-core-modules` | shared module contracts and constants for integrations (inferred). |
| `sm-shop-model` | REST request and response models (Readable and Persistable classes). |
| `sm-shop` | the Spring Boot app: controllers, facades, mappers, populators, security and email utilities. |
| `com.salesmanager.shop.store.api.v1` and `v2` | REST controllers by API version. |
| `com.salesmanager.core.business.modules.integration` | payment and shipping provider implementations. |
| `com.salesmanager.core.business.modules.cms` | content and image storage on S3, GCP, Infinispan or local disk. |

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
