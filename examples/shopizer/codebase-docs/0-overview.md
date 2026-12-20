# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

> **In one line:** A multi-store e-commerce backend: catalog, carts, checkout, orders and store admin over REST.

## 1. What it does
It stores shops, products, prices, stock, customers, carts, orders and payment transactions in a relational database. It exposes a JSON REST API for storefront apps and for store administrators. It also serves product images and downloadable files by URL.

## 2. Who uses it
- **Shoppers (through a storefront app):** browse and search the catalog, fill a cart, register, log in, check out, see past orders.
- **Store administrators:** manage products, categories, content pages, customers, orders, taxes, shipping and payment setup.
- **Super-admins and marketplace owners:** create stores and admin users, manage child stores, groups and permissions.
- **Browsers and email clients:** load product images, store logos and static files.

## 3. How it works
```
  Storefront app        Admin app        Browser (images, files)
         \                  |                  /
          v                 v                 v
   +-------------------------------------------------+
   |   Shop REST API (Spring Boot, JWT login)        |
   +-------------------------------------------------+
      |              |               |             |
  Database      Payments:        Shipping:      Files: S3 / GCP / local
  (MySQL, H2)   Stripe, Braintree, UPS, USPS,   Email: AWS SES / SMTP
                PayPal, BeanStream Canada Post  Search: OpenSearch
```

## 4. Main features
- Product catalog: categories, options, variants, prices, inventory
- Several stores, with parent and child stores (marketplace)
- Shopping cart with promo codes and shipping quotes
- Checkout, order totals, taxes and payment transactions
- Customer accounts, reviews, newsletter opt-in, password reset
- Admin users, groups and permissions
- Content pages, content boxes and image/file storage
- Product search and autocomplete

## 5. How the code is organised
| Module | Holds |
|---|---|
| sm-core-model | Database entities shared by all other modules |
| sm-core | Business services, repositories, payment, shipping, storage and email modules |
| sm-core-modules | Shared contracts and constants for integration modules (inferred) |
| sm-shop-model | API request and response objects |
| sm-shop | The runnable app: REST controllers, facades, mappers, security, error handling |

## 6. Where to start reading
- **1-architecture.md:** the layers, security, and where each feature lives.
- **3-flows.md:** checkout, cart, payment and product writes, step by step.
- **The risks page:** what can break and what to ask the previous team.
- **`sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java`:** the app starts here.
- **`sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java`:** checkout logic, the flow that writes the most.

## 7. Key facts
- Analysed: commit 6a4a0a65a340 on HEAD (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
- 1204 source files (Java), 114489 lines, 1193 types (tests excluded).
- 313 HTTP endpoints in 56 controllers, 2 other entry points (1 event, 1 main): see [api](5-api.md).
- 92 entities (JPA): see [data-model](2-data-model.md).
- 6 build modules and 64 dependencies: see [integrations](6-integrations.md#build).
- Config files: `sm-shop/src/test/resources/application-test.properties`, `sm-shop/src/main/resources/application.properties`, `sm-core/src/test/resources/application.properties` (keys in [integrations](6-integrations.md))
- How to build and run: `README.md`
