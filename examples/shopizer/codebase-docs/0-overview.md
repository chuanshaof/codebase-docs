# shopizer
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**Summary.** A Java 11, Spring Boot 2.5.12 e-commerce backend with a REST API. One deployment serves several merchant stores. Storefronts and admin consoles call it over JSON.

## What it is for
- Merchants manage catalog, content, tax, shipping, payment modules and users through `/api/v1/private/**` (not found in code) and `/api/v2/private/**` (not found in code).
- Shoppers browse, search, fill carts, register and check out through public and `/api/v1/auth/**` (not found in code) endpoints.
- (inferred) Front ends live elsewhere. This repo serves JSON, images and files. A leftover redirect to `/admin/home.html` (not found in code) exists in `UserAuthenticationSuccessHandler`.

## Main capabilities
- Catalog: categories, products, variants, options, inventory, prices, manufacturers, reviews, product groups.
- Cart, checkout, orders and order status history.
- Payments through `PaymentModule` (7 implementations, including Stripe, Braintree, PayPal) and shipping through `ShippingQuoteModule` (6 implementations, including UPS, USPS, store pickup).
- Content pages, boxes and files, stored on local disk, Infinispan, S3 or Google Cloud Storage.
- Customers, admin users, groups, permissions, JWT login, password reset, newsletter opt-in.
- Product search through `SearchServiceImpl`; e-mail through SMTP or SES.

## Tech stack
- Java 11, Spring Boot 2.5.12: web MVC, data JPA, security, AOP, actuator.
- MySQL driver and H2; Ehcache and Infinispan; Drools/KIE rules; Freemarker mail templates; MapStruct; springfox Swagger; jjwt.

## Build and run
- Maven multi-module. Parent `shopizer` 3.2.5 has `sm-core-model`, `sm-core`, `sm-core-modules`, `sm-shop-model` and `sm-shop`.
- `ShopApplication.main` in `sm-shop` starts Spring Boot.
- Main config: `sm-shop/src/main/resources/application.properties` (port, Hibernate schema, upload limits, actuator exposure). The digest omits values.
- Tests use `application-test.properties` in `sm-shop` and `application.properties` in `sm-core`.
- Spring profiles, database URL and schema creation are not visible in the digest. Check them first.

## Start here
1. `sm-shop/.../application/ShopApplication.java`: the entry point.
2. `sm-shop/.../store/api/exception/RestErrorHandler.java`: how errors reach clients.
3. `sm-shop/.../utils/AuthorizationUtils.java`: how admin calls are authorised.
4. `sm-shop/.../store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java`: a typical facade.
5. `sm-shop/.../store/controller/order/facade/OrderFacadeImpl.java`: checkout logic.
6. `sm-core/.../services/common/generic/SalesManagerEntityServiceImpl.java`: the base of most services.
7. `sm-core/.../services/payments/PaymentServiceImpl.java`: how integration modules plug in.
8. `sm-core-model/.../catalog/product/Product.java`: the central entity.

## Facts from the code
- Analysed: commit 6a4a0a65a340 on HEAD (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
- 1204 source files (Java and Kotlin), 114489 lines, 1193 types (tests excluded).
- 313 HTTP endpoints in 56 controllers, 2 other entry points (listeners, jobs, main): see [api](5-api.md).
- 92 entities (JPA and DynamoDB): see [data-model](2-data-model.md).
- Modules: `shopizer` 3.2.5 (pom.xml); `sm-core`  (sm-core/pom.xml); `sm-core-model`  (sm-core-model/pom.xml); `sm-core-modules`  (sm-core-modules/pom.xml); `sm-shop`  (sm-shop/pom.xml); `sm-shop-model`  (sm-shop-model/pom.xml)
- Main dependencies: antisamy, aws-java-sdk-s3, aws-java-sdk-ses, braintree-java, commons-collections, commons-collections4, commons-fileupload, commons-io, commons-lang3, commons-rng-simple, commons-validator, drools-compiler, drools-core, drools-decisiontables, ehcache, freemarker, geoip2, google-cloud-storage, google-maps-services, guava, h2, hibernate-ehcache, httpclient, infinispan-core, infinispan-tree, jackson-annotations, jackson-core, jackson-databind, javax.annotation-api, javax.inject, javax.mail-api, jjwt, json, json-simple, junit-vintage-engine, kie-ci, kie-spring, mail, mapstruct, merchantsdk, mysql-connector-java, passay, shipping-canadapost-spring-boot-starter, shopizer-commons, shopizer-search-opensearch-spring-boot-starter, sm-core, sm-core-model, sm-core-modules, sm-shop-model, spring-boot-starter-actuator, spring-boot-starter-aop, spring-boot-starter-data-jpa, spring-boot-starter-security, spring-boot-starter-test, spring-boot-starter-tomcat, spring-context-support, spring-core, spring-security-test, spring-webmvc, springfox-swagger-ui, springfox-swagger2, stripe-java, tomcat-embed-jasper, validation-api
- Config files: `sm-shop/src/test/resources/application-test.properties`, `sm-shop/src/main/resources/application.properties`, `sm-core/src/test/resources/application.properties` (keys in [integrations](6-integrations.md))
