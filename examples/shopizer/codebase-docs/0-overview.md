# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

> **In one line:** Backend for running one or more online shops, used through a REST API.

## 1. What it does
It stores shops, products, stock, prices, customers, carts, orders and page content. Shoppers browse, fill a cart, get shipping and tax totals, and pay. Staff manage the catalog, orders, taxes, shipping and users. Everything goes through a REST API, plus URLs that serve images and files. No shop screens appear in the analysed code.

## 2. Who uses it
- **Shoppers:** browse products, fill a cart, check out and leave their details
- **Registered customers:** log in, see their orders and cart, change address and password
- **Store staff:** manage products, stock, prices, orders, content, taxes and shipping
- **Platform administrators:** manage stores, users and groups across all shops
- **Storefront and admin applications:** call the REST API on behalf of these people (inferred)
- **System integrators:** register payment and shipping modules through the `/services/private/system` URLs (inferred)

## 3. How it works
```mermaid
flowchart LR
  C["Storefront and admin front ends (inferred), browsers loading images, and system scripts (inferred)"] --> S["One Spring Boot web application with a REST API"]
  S --> U0["Database: MySQL in most profiles, H2 for tests and docker"]
  S --> U1["Payments: Stripe, PayPal, Braintree, Beanstream, plus offline money orders"]
  S --> U2["Shipping rates: UPS, USPS, Canada Post (from the dependency list)"]
  S --> U3["Files and images: Amazon S3, Google Cloud Storage, local disk or Infinispan"]
  S --> U4["Mail: Amazon SES or an SMTP server"]
  S --> U5["Search: OpenSearch, through the Shopizer search starter"]
  S --> U6["Location: MaxMind GeoIP for addresses, Google Maps services (from the dependency list)"]
  S --> U7["Rules: Drools, run inside the application"]
```

## 4. Main features
- Several stores in one installation, with parent and child stores
- Product catalog with categories, brands, options and variants
- Stock and prices per product or variant
- Cart, promo codes, shipping quotes and taxes
- Checkout, payments and order history
- Customer accounts, reviews and newsletter sign-up
- Page content, images and downloadable files
- Staff users, groups and permissions

## 5. Key terms
- **salesmanager:** the root package name, `com.salesmanager`; it means the whole Shopizer product, not a sales role
- **persistable and readable:** `Persistable...` classes are API input, `Readable...` classes are API output; neither is a database entity
- **populator and mapper:** two styles of the same job, copying between entities and API objects; `ReadableProductPopulator` and `ReadableProductMapper` both exist
- **option and attribute:** an option is a reusable choice such as a size; an attribute attaches one option value to one product
- **variation and variant:** a variation is one reusable option and value pair; a variant is a sellable version of one product
- **reference:** shared lookup data such as countries, zones, languages and currencies, not a code reference
- **cms:** the storage code for files and images (S3, Google, local, Infinispan), not page editing
- **tiles:** unclear from the code, ask the team

## 6. How the code is organised
| Module | Holds |
|---|---|
| `sm-core-model` | database entities and shared model classes |
| `sm-core` | services, repositories, and the payment, shipping, mail, file and search integrations |
| `sm-core-modules` | shared contracts for pluggable modules (inferred from its name and constants) |
| `sm-shop-model` | the input and output objects of the REST API |
| `sm-shop` | the web application: controllers, facades, mappers, security and startup |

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
