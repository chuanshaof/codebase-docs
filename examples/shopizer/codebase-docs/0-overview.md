# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

> **In one line:** An open-source e-commerce backend: stores, catalog, carts, orders and payments behind a REST API.

## 1. What it does
It stores merchant stores, a product catalog with prices, stock and variants, customers, carts, orders and payment transactions. Shoppers browse, fill carts and check out through public endpoints. Store staff manage catalog, content, orders, tax, shipping and payment settings through private endpoints. It also serves product images and files, sends emails and indexes products for search.

## 2. Who uses it
- **Shopper (anonymous or logged-in customer):** browses products, manages a cart, checks out, views own orders.
- **Store administrator:** manages products, categories, prices, stock, content pages and store settings.
- **Order and payment staff:** lists orders, changes order status, captures or refunds payments.
- **Superadmin:** manages several stores, users, groups and permissions across stores.
- **Storefront or admin front end (inferred):** calls the REST API and loads static images and files.

## 3. How it works
```mermaid
flowchart LR
  C["Storefront and admin front ends (inferred), browsers loading images and files, Spring startup events."] --> S["One Spring Boot web application exposing a REST API, built from five Maven modules."]
  S --> U0["Database: MySQL in most profiles, H2 for tests and the docker profile, through JPA."]
  S --> U1["Payments: Stripe, Braintree, PayPal, Beanstream and money order modules (`PaymentModule` implementations)."]
  S --> U2["Shipping quotes: UPS, USPS, Canada Post, custom weight and distance rules (`ShippingQuoteModule` implementations)."]
  S --> U3["Mail: JavaMail or AWS SES, with FreeMarker templates (`DefaultEmailSenderImpl`, `SESEmailSenderImpl`)."]
  S --> U4["Files: AWS S3, Google Cloud Storage, Infinispan or local disk for images and files."]
  S --> U5["Search: OpenSearch through `SearchModule`, called from `SearchServiceImpl`."]
  S --> U6["Rules: Drools via `DroolsBeanFactory` (inferred: used for shipping or pricing rules)."]
  S --> U7["Geolocation: MaxMind GeoIP2 in `GeoLocationImpl`; Google Maps services in the dependencies."]
```

## 4. Main features
- Multi-store catalog with categories, manufacturers and product types
- Product options, attributes, variants and variant groups
- Prices and stock per product or variant
- Shopping cart with promo codes
- Checkout with shipping quotes, tax and order totals
- Payment init, authorize, capture and refund
- Customer accounts, reviews, newsletter opt-in and password reset
- CMS content pages, boxes and file uploads

## 5. Key terms
- **Readable / Persistable:** prefixes for API objects; Readable is returned to callers, Persistable is accepted as input.
- **Populator / Mapper:** two generations of converters between entities and API objects; both are still in use.
- **Merchant / store:** the same thing, a `MerchantStore`; stores can have parent and child stores.
- **Availability / inventory:** `ProductAvailability` holds stock and prices; the API calls it inventory.
- **Variant / variation:** a `ProductVariant` is a sellable SKU; a `ProductVariation` is an option-value combination defining it.
- **Nick:** the customer's login name (`CustomerRepository.findByNick`).
- **Optin:** a newsletter or marketing consent (`Optin`, `CustomerOptin`).
- **Salesmanager:** the root package name `com.salesmanager`; unclear from the code why, ask the team.

## 6. How the code is organised
| Module | Holds |
|---|---|
| `sm-core-model` | JPA entities, shared across the core and the shop layers. |
| `sm-core` | services, repositories, payment and shipping modules, file storage managers, email and search integration. |
| `sm-core-modules` | extension module interfaces and constants for integrations (inferred from name). |
| `sm-shop-model` | API request and response objects (Readable and Persistable classes). |
| `sm-shop` | the Spring Boot application, REST controllers, facades, mappers, populators and security. |

## 7. Key facts
- Analysed: commit 6a4a0a65a340 on HEAD (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
- Activity: no commits in the 12 months before this analysis ran. Tests: 37 test classes.
- Database (from config files): H2 (tests, docker profile); MySQL (cloud profile, dependency profile, gcp profile, local profile, mysql profile)
- 1204 source files (Java), 114489 lines, 1193 types (tests excluded).
- 313 HTTP endpoints in 56 controllers, 2 other entry points (1 event, 1 main): see [api](5-api.md).
- 92 entities (JPA): see [data-model](2-data-model.md).
- 6 build modules and 64 dependencies: see [integrations](6-integrations.md#build).
- Config files: `application-test.properties` (sm-shop tests), `application.properties` (sm-shop; sm-core tests). Keys: see [integrations](6-integrations.md).
- How to build and run: [`README.md`](https://github.com/shopizer-ecommerce/shopizer/blob/6a4a0a65a3408ee8f62597b51d1b3aac24b77dee/README.md)

**Next:** [architecture](1-architecture.md): how the code is built, and the files to open first.
