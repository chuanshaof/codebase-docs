# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

> **In one line:** Multi-store e-commerce backend exposing a JSON REST API for storefront and admin clients.

## 1. What it does
It stores shops, catalogs, products with variants, stock and prices, customers, carts, orders, payments, shipping settings, tax rules and web content. Storefront and admin clients use it through a REST API. It also serves product images and files, quotes shipping, takes payments through providers and sends emails.

## 2. Who uses it
- **Shoppers (anonymous):** browse catalog and content, fill a cart, get shipping and totals, check out as guest.
- **Registered customers:** register, log in, manage profile and addresses, check out, read their orders.
- **Store administrators:** manage products, categories, prices, inventory, content, orders, taxes and shipping.
- **Superadmins:** manage several stores, child stores, admin users, groups and integration modules.
- **Storefront and admin front-end applications (inferred):** call the `/api/v1` and `/api/v2` endpoints with JWT tokens.
- **Browsers and email clients:** load images and files from the `/static/...` URLs.

## 3. How it works
```mermaid
flowchart LR
  C["Storefront and admin web clients over REST; browsers fetching `/static` images and files."] --> S["One Spring Boot web app (`sm-shop`, `ShopApplication`) with a REST API and one database."]
  S --> U0["Database: MySQL (cloud, gcp, local, mysql profiles); H2 for tests and the docker profile."]
  S --> U1["Files: AWS S3, Google Cloud Storage, Infinispan or local file managers behind `FileGet` implementations."]
  S --> U2["Mail: AWS SES (`SESEmailSenderImpl`) or JavaMail (`DefaultEmailSenderImpl`), with Freemarker templates."]
  S --> U3["Payments: Braintree, Stripe, PayPal, BeanStream and money order, as `PaymentModule` implementations."]
  S --> U4["Shipping: UPS, USPS, Canada Post starter, plus custom weight, price and store-pickup rules."]
  S --> U5["Search: OpenSearch through the `SearchModule` used by `SearchServiceImpl`."]
  S --> U6["Rules: Drools decision tables loaded by `DroolsBeanFactory`."]
  S --> U7["Geo: MaxMind GeoIP2 in `GeoLocationImpl`; google-maps-services dependency."]
```

## 4. Main features
- Catalog: products, variants, options, categories, manufacturers
- Inventory and pricing per product or variant
- Shopping cart with promo codes
- Checkout, orders and order status history
- Payments and shipping quotes through pluggable modules
- Customers, admin users, JWT login and password reset
- CMS pages, boxes and image files
- Multi-store setup, taxes and store configuration

## 5. Key terms
- **salesmanager:** root package of all code (`com.salesmanager`); likely an older product name (inferred), ask the team.
- **Readable / Persistable:** `Readable*` classes are API output models; `Persistable*` classes are API input models.
- **availability:** an inventory record (`ProductAvailability`) holding quantity, order limits, region and prices for a product or variant.
- **variation vs variant:** `ProductVariation` is an option/value pair; `ProductVariant` is a sellable sku built from variations.
- **lineage:** category path string such as "/1/5/", used to find a category's whole subtree.
- **nick:** the customer's login name; set from the email address at registration and checkout.
- **optin:** a consent campaign (`Optin`); `CustomerOptin` records who subscribed, e.g. newsletter.
- **retailer:** flag on `MerchantStore` next to parent/child stores; exact meaning unclear from the code, ask the team.

## 6. How the code is organised
| Module | Holds |
|---|---|
| `sm-core-model` | JPA entities such as `Product`, `Order`, `Customer`, `MerchantStore`. |
| `sm-core` | business services, Spring Data repositories, payment, shipping and CMS integration modules. |
| `sm-core-modules` | shared integration contracts and constants, e.g. `IntegrationException` (inferred from package names). |
| `sm-shop-model` | REST input and output models (`Persistable*`, `Readable*`). |
| `sm-shop` | the Spring Boot app: controllers, facades, mappers, populators, security, email utilities. |
| `com.salesmanager.shop.store.api` | REST controllers, split into `v0`, `v1` and `v2`. |
| `com.salesmanager.shop.store.facade` and `com.salesmanager.shop.store.controller.*.facade` | two parallel facade packages. |
| `com.salesmanager.shop.mapper` and `com.salesmanager.shop.populator` | converters between API models and entities. |
| `com.salesmanager.core.business.services` | services, most extending `SalesManagerEntityServiceImpl`. |

## 7. Key facts
- Analysed: commit 6a4a0a65a340 on 3.2.7 (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
- Activity: no commits in the 12 months before this analysis ran. Tests: 37 test classes.
- Database (from config files): H2 (tests, docker profile); MySQL (cloud profile, dependency profile, gcp profile, local profile, mysql profile)
- 1204 source files (Java), 114489 lines, 1193 types (tests excluded).
- 313 HTTP endpoints in 56 controllers, 2 other entry points (1 event, 1 main): see [api](5-api.md).
- 92 entities (JPA): see [data-model](2-data-model.md).
- 6 build modules and 64 dependencies: see [integrations](6-integrations.md#build).
- Config files: `application-test.properties` (sm-shop tests), `application.properties` (sm-shop; sm-core tests). Keys: see [integrations](6-integrations.md).
- How to build and run: `README.md`

**Next:** [architecture](1-architecture.md): how the code is built, and the files to open first.
