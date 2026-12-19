# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**Summary.** Shopizer is a multi-store e-commerce backend in Java 11 and Spring Boot 2.5.12. It serves catalog, cart, checkout, orders, customers and content. Shops and admin front ends call its JSON REST API under `/api/v1` and `/api/v2`. Public calls are anonymous. Customer and admin calls use JWT tokens.

## What it needs to run
- Entry point: `ShopApplication.main` in sm-shop. It calls `SpringApplication.run`.
- Config: `sm-shop/src/main/resources/application.properties`. Tests use `sm-shop/src/test/resources/application-test.properties` and `sm-core/src/test/resources/application.properties`.
- Database: a relational database through Spring Data JPA. The dependencies include `mysql-connector-java` and `h2`.
- File storage: one of S3 (`S3StaticContentAssetsManagerImpl`), Google Cloud Storage (`GCPStaticContentAssetsManagerImpl`), Infinispan or local files. The analysis cannot show which one is wired.
- Mail: `DefaultEmailSenderImpl` (`JavaMailSender`) or `SESEmailSenderImpl` (Amazon SES), with Freemarker templates.
- Payment providers: `PaymentModule` has 7 implementations, among them `BraintreePayment`, `Stripe3Payment`, `PayPalRestPayment` and `BeanStreamPayment`.
- Shipping providers: `UPSShippingQuote`, `USPSShippingQuote`, the Canada Post starter and rule-based modules.
- Search: an OpenSearch starter behind `SearchModule`, used by `SearchServiceImpl`.
- GeoIP: a MaxMind `DatabaseReader` in `GeoLocationImpl`.

## Module map
- `sm-core-model`: JPA entities (`Product`, `Order`, `Customer`, `MerchantStore`) and shared model types.
- `sm-core`: services, repositories, CMS storage, payment and shipping modules, email, caching.
- `sm-core-modules`: module contracts and constants shared by integration modules.
- `sm-shop-model`: API request and response objects (`Persistable*`, `Readable*`).
- `sm-shop`: the Spring Boot application, REST controllers, facades, mappers, populators and security.

## Start here
1. `ShopApplication`: the boot class. Shows where the application starts.
2. `RestErrorHandler`: how every exception becomes an HTTP status and error body.
3. `ShoppingCartApi` and `facade.ShoppingCartFacadeImpl`: the cart, the most used public flow.
4. `OrderApi` and `facade.OrderFacadeImpl.processOrder`: checkout, the largest write path.
5. `SalesManagerEntityServiceImpl`: the generic base of all services; save, delete and lookup by id.
6. `PaymentServiceImpl`: how payment modules are configured and called.
7. `UserFacadeImpl` and `AuthorizationUtils`: how admin permission and store access are checked.
8. `ProductCommonFacadeImpl` and `ProductApiV2`: the two generations of product management.

## Capabilities
- Catalog: `ProductApi`, `ProductApiV2`, `CategoryApi`, `CatalogApi`; `ProductServiceImpl`, `CategoryServiceImpl`; `Product`, `Category`.
- Variants and options: `ProductVariantApi`, `ProductVariationApi`, `ProductAttributeOptionApi`; `ProductVariant`, `ProductOption`.
- Inventory and prices: `ProductInventoryApi`, `ProductPriceApi`; `ProductAvailability`, `ProductPrice`.
- Cart: `ShoppingCartApi`; `ShoppingCartServiceImpl`; `ShoppingCart`, `ShoppingCartItem`.
- Checkout and orders: `OrderApi`, `OrderTotalApi`, `OrderShippingApi`; `OrderServiceImpl`; `Order`.
- Payments: `OrderPaymentApi`, `PaymentApi`; `PaymentServiceImpl`; `Transaction`.
- Shipping: `ShippingConfigurationApi`, `ShippingExpeditionApi`; `ShippingServiceImpl`; `ShippingOrigin`.
- Customers: `CustomerApi`, `AuthenticateCustomerApi`, `ResetCustomerPasswordApi`; `facade.CustomerFacadeImpl`; `Customer`.
- Admin users and security: `UserApi`, `AuthenticateUserApi`, `SecurityApi`; `UserFacadeImpl`; `User`, `Group`, `Permission`.
- Stores: `MerchantStoreApi`, `MarketPlaceApi`; `StoreFacadeImpl`; `MerchantStore`.
- Content: `ContentApi`, `ContentAdministrationApi`; `ContentServiceImpl`; `Content`.
- Tax: `TaxClassApi`, `TaxRatesApi`; `TaxClass`, `TaxRate`.
- Search: `SearchApi`, `SearchToolsApi`; `SearchServiceImpl`.

## Tech stack
- Spring Boot 2.5 (web MVC, Data JPA, Security, AOP, Actuator), Hibernate with Ehcache, Infinispan.
- JWT via `jjwt`, MapStruct, Drools (KIE), Freemarker, Springfox Swagger, Jackson, AWS SDK, Google Cloud Storage.

## Facts from the code
- Analysed: commit 6a4a0a65a340 on HEAD (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
- 1204 source files (Java), 114489 lines, 1193 types (tests excluded).
- 313 HTTP endpoints in 56 controllers, 2 other entry points (1 event, 1 main): see [api](5-api.md).
- 92 entities (JPA): see [data-model](2-data-model.md).
- 6 build modules and 64 dependencies: see [integrations](6-integrations.md#build).
- Config files: `sm-shop/src/test/resources/application-test.properties`, `sm-shop/src/main/resources/application.properties`, `sm-core/src/test/resources/application.properties` (keys in [integrations](6-integrations.md))
- How to build and run: `README.md`
