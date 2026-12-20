# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

> **In one line:** An open-source e-commerce backend: a multi-store online shop exposed as a REST API.

## 1. What it does
It stores stores, products, prices, inventory, categories, customers, carts, orders, payments, content pages and tax rules. Shoppers browse, fill carts, get shipping quotes and check out through the API. Store staff manage the catalog, orders, shipping, payment and tax setup through private API calls. It also serves product images and files, and sends emails.

## 2. Who uses it
- **Shoppers (through a storefront app):** browse the catalog, manage a cart, register, check out and view their orders.
- **Store administrators (through an admin app):** manage products, categories, content, customers, orders, shipping, payment and tax.
- **Superadmins and marketplace operators:** manage several stores, child stores and admin users; sign up new stores.
- **Browsers and email clients:** load product images, store logos and downloadable files by URL.

## 3. How it works
```mermaid
flowchart LR
  C["Storefront and admin web apps over REST with JWT (inferred); browsers fetching images."] --> S["One Spring Boot web app with a REST API, built from five Maven modules."]
  S --> U0["Database: MySQL through JPA and Hibernate; H2 is also a dependency."]
  S --> U1["Payments: Stripe, Braintree, PayPal, BeanStream and money order modules."]
  S --> U2["Shipping: UPS, USPS, Canada Post, weight or price rules, store pickup."]
  S --> U3["Mail: SMTP through JavaMail or Amazon SES, with Freemarker templates."]
  S --> U4["Files: local disk, Infinispan, Amazon S3 or Google Cloud Storage."]
  S --> U5["Search: OpenSearch through the shopizer search starter."]
  S --> U6["Cache: Ehcache and Infinispan through Spring Cache."]
  S --> U7["Other: Drools rules, MaxMind GeoIP2, Google Maps services."]
```

## 4. Main features
- Multi-store and marketplace setup
- Product catalog with options, variants and prices
- Inventory per product or variant
- Shopping cart and promo codes
- Checkout with shipping quotes, tax and payment
- Order management and status history
- Customer and admin accounts with JWT login
- Content pages, boxes and image files

## 5. Key terms
- **Merchant store:** one shop (tenant); almost every call and table is scoped to a store code.
- **Facade:** the layer between REST controllers and core services; builds API objects from entities.
- **Readable / Persistable:** API objects for output (Readable) and for input (Persistable).
- **Populator / Mapper:** classes that copy data between entities and Readable or Persistable objects.
- **Product availability:** the inventory record for a product or variant, holding quantity and prices.
- **Option, option value, attribute:** a choosable feature (size), its values (large), and their link to a product.
- **Integration module:** a pluggable payment or shipping provider, configured per store.
- **Optin:** a consent record, such as a newsletter subscription.

## 6. How the code is organised
| Module | Holds |
|---|---|
| `sm-core-model` | JPA entities such as products, orders, customers and stores. |
| `sm-core` | business services, repositories, payment and shipping modules, file storage, search and email. |
| `sm-core-modules` | shared module interfaces and constants used by integrations. |
| `sm-shop-model` | API request and response objects (Readable and Persistable classes). |
| `sm-shop` | the Spring Boot app: REST controllers, facades, mappers, populators, security and config. |

## 7. Key facts
- Analysed: commit 6a4a0a65a340 on HEAD (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
- Activity: no commits in the 12 months before this analysis ran. Tests: 37 test classes.
- Database (from config files): H2 (tests, docker profile); MySQL (cloud profile, dependency profile, gcp profile, local profile, mysql profile)
- 1204 source files (Java), 114489 lines, 1193 types (tests excluded).
- 313 HTTP endpoints in 56 controllers, 2 other entry points (1 event, 1 main): see [api](5-api.md).
- 92 entities (JPA): see [data-model](2-data-model.md).
- 6 build modules and 64 dependencies: see [integrations](6-integrations.md#build).
- Config files: `sm-shop/src/test/resources/application-test.properties`, `sm-shop/src/main/resources/application.properties`, `sm-core/src/test/resources/application.properties` (keys in [integrations](6-integrations.md))
- How to build and run: `README.md`

**Next:** [architecture](1-architecture.md): how the code is built, and the files to open first.
