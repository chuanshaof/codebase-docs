# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

> **In one line:** An open-source e-commerce backend: catalog, carts, checkout, orders, and store administration over REST.

## 1. What it does
It stores products, prices, stock, categories, customers, carts, orders, payments, content pages and store settings. Shoppers browse, fill carts and check out through a public REST API. Store staff manage the catalog, orders, users and store configuration through private admin endpoints. It sends emails, stores files and images, and calls payment and shipping providers.

## 2. Who uses it
- **Shopper (storefront app):** browses products, manages a cart, registers, logs in, checks out, views orders.
- **Store administrator (admin app):** manages products, categories, prices, stock, content, taxes and shipping.
- **Order manager:** lists orders, changes status, records history, views payment transactions.
- **Super admin / marketplace owner:** creates stores, child stores and admin users.
- **Search and integrations:** product indexing into a search engine, payment and shipping provider callbacks (inferred).

## 3. How it works
```mermaid
flowchart LR
  C["Storefront web or mobile app, admin console, other systems over REST."] --> S["One Spring Boot web app with a REST API, backed by one relational database."]
  S --> U0["Database: MySQL in production, H2 for tests and local runs, through Spring Data JPA and Hibernate."]
  S --> U1["Payments: Braintree, Stripe, PayPal, BeanStream, money order modules."]
  S --> U2["Shipping: UPS, USPS, Canada Post starter, custom weight and distance rules, store pickup."]
  S --> U3["Mail: JavaMail SMTP or AWS SES, Freemarker email templates."]
  S --> U4["Files: Amazon S3, Google Cloud Storage, local disk or Infinispan for images and files."]
  S --> U5["Search: OpenSearch through the shopizer search starter."]
  S --> U6["Cache and rules: Ehcache and Infinispan caches; Drools rules engine."]
  S --> U7["Geo: MaxMind GeoIP2 and Google Maps services."]
```

## 4. Main features
- Product catalog with options, variants and prices
- Categories, manufacturers and product groups
- Shopping cart with promo codes
- Checkout, payment and shipping quotes
- Order management and status history
- Customer accounts, reviews and newsletter opt-in
- Content pages, boxes and file uploads
- Multi-store setup with admin users and permissions

## 5. How the code is organised
| Module | Holds |
|---|---|
| `sm-core-model` | JPA entities such as products, orders, customers and stores. |
| `sm-core` | services, repositories, payment and shipping modules, file storage, caching, email senders. |
| `sm-core-modules` | shared module code and constants for integrations. |
| `sm-shop-model` | API request and response objects (readable and persistable models). |
| `sm-shop` | Spring Boot application, REST controllers, facades, mappers, populators and security. |
| `shopizer (parent)` | Maven parent on Spring Boot 2.5.12 and Java 11. |

## 6. Where to start reading
- `sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java`: application entry point.
- `sm-shop/src/main/resources/application.properties`: ports, logging, actuator and upload settings.
- `sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java`: checkout and order logic hub.
- `sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java`: base service every entity service extends.

## 7. Key facts
- Analysed: commit 6a4a0a65a340 on HEAD (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
- 1204 source files (Java), 114489 lines, 1193 types (tests excluded).
- 313 HTTP endpoints in 56 controllers, 2 other entry points (1 event, 1 main): see [api](5-api.md).
- 92 entities (JPA): see [data-model](2-data-model.md).
- 6 build modules and 64 dependencies: see [integrations](6-integrations.md#build).
- Config files: `sm-shop/src/test/resources/application-test.properties`, `sm-shop/src/main/resources/application.properties`, `sm-core/src/test/resources/application.properties` (keys in [integrations](6-integrations.md))
- How to build and run: `README.md`
