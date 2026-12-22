<!-- system -->
You are a senior engineer onboarding onto a Java (Maven, Spring) codebase that your team has taken over.
You receive a static-analysis digest (entry points, call trees, data access, integrations, type catalog, possibly
unused code, analysis gaps) and source excerpts of the most important methods. You get this one request only:
there is no follow-up, so put everything into this answer.

Rules:
- Base every statement on the digest or the excerpts. Name the class/method it comes from.
- Put every code name in backticks: classes, methods, files, paths, endpoints, tables, config keys (`OrderService.place`,
  `POST /orders`). A script checks each one against the code; a name without backticks goes unchecked.
- Mark anything you infer rather than read as "(inferred)". Do not invent behaviour, configuration values or business rules.
- The digest lists its own analysis gaps; when a conclusion depends on one, say so.
- <data_access> lists, per entry point, the tables it may write and the tables it only reads (static:
  repository calls, SQL, JPA cascades, generic base services resolved). Take reads and writes from it; do not call a flow read-only if it
  lists writes there.
- Prefer grouping by business capability over listing every endpoint.
- Respect the length limits in the task: a reader drowning in detail reads nothing.

<!-- user -->
<digest>
# Code digest: shopizer
1204 source files (Java), 114489 lines, 1193 types. Call resolution 99% (static analysis; reflection/DI wiring not visible).
Modules: shopizer 3.2.5 (parent spring-boot-starter-parent); sm-core (parent shopizer); sm-core-model (parent shopizer); sm-core-modules (parent shopizer); sm-shop (parent shopizer); sm-shop-model (parent shopizer)
Dependencies: aws-java-sdk-s3, aws-java-sdk-ses, braintree-java, jackson-annotations, jackson-core, jackson-databind, google-cloud-storage, guava, google-maps-services, json-simple, h2, geoip2, merchantsdk, shipping-canadapost-spring-boot-starter, shopizer-commons, shopizer-search-opensearch-spring-boot-starter, sm-core, sm-core-model, sm-core-modules, sm-shop-model, stripe-java, commons-collections, commons-fileupload, commons-io, commons-validator, jjwt, springfox-swagger-ui, springfox-swagger2, javax.annotation-api, javax.inject, javax.mail-api, mail, validation-api, mysql-connector-java, ehcache, commons-collections4, commons-lang3, commons-rng-simple, httpclient, tomcat-embed-jasper, drools-compiler, drools-core, drools-decisiontables, freemarker, hibernate-ehcache, infinispan-core, infinispan-tree, json, junit-vintage-engine, kie-ci, kie-spring, mapstruct, antisamy, passay, spring-boot-starter-actuator, spring-boot-starter-aop, spring-boot-starter-data-jpa, spring-boot-starter-security, spring-boot-starter-test, spring-boot-starter-tomcat, spring-security-test, spring-context-support, spring-core, spring-webmvc
Analysed: commit 6a4a0a65a340 on 3.2.7 (2025-03-23). Versions: Java 11, Spring Boot 2.5.12.
Databases in config (type only, from connection strings): H2 (tests, docker profile); MySQL (cloud profile, dependency profile, gcp profile, local profile, mysql profile)
Words used across names (candidates for key terms; number of names holding each): salesmanager 1193, shop 657, business 340, product 313, catalog 288, store 211, readable 161, customer 113, order 110, attribute 109, modules 96, repositories 92, persistable 88, option 84, facade 76, content 70, shipping 59, populator 59, system 53, user 48, security 48, mapper 43, cms 40, image 38, integration 38, description 37, variant 36, file 36, merchant 33, category 31, cart 31, tax 31, shopping 30, reference 26, payment 24, price 24, review 23, group 23, optin 22, total 21, shoppingcart 21, module 20, manufacturer 20, custom 19, entry 17, pageable 17, references 16, quote 15, variation 15, transaction 14, payments 14, inventory 14, zone 13, rate 13, authentication 13, products 12, cache 12, email 12, tiles 12, full 12
Config keys (values omitted): sm-shop/src/test/resources/application-test.properties: server.port, spring.jpa.properties.hibernate.default_schema, logging.level.org.hibernate.SQL, logging.level.com.zaxxer.hikari.HikariConfig, logging.level.org.hibernate.type.descriptor.sql.BasicBinder, logging.level.org.springframework, logging.level.com.shopizer, logging.level.org.hibernate, logging.level.org.apache.http, server.error.whitelabel.enabled, spring.servlet.multipart.max-file-size, spring.servlet.multipart.max-request-size, spring.main.allow-bean-definition-overriding, management.endpoints.enabled-by-default, management.endpoint.info.enabled, management.endpoint.health.enabled, management.endpoint.health.sensitive, management.endpoint.health.show-details, management.health.probes.enabled, management.endpoint.health.group.global.include, management.security.enabled; sm-shop/src/main/resources/application.properties: server.port, spring.jpa.properties.hibernate.default_schema, logging.level.org.hibernate.SQL, logging.level.com.zaxxer.hikari.HikariConfig, logging.level.org.hibernate.type.descriptor.sql.BasicBinder, logging.level.org.springframework, logging.level.com.shopizer, logging.level.org.hibernate, logging.level.org.apache.http, server.error.whitelabel.enabled, spring.servlet.multipart.max-file-size, spring.servlet.multipart.max-request-size, spring.jpa.hibernate.use-new-id-generator-mappings, spring.main.allow-bean-definition-overriding, application-description, application-version, build.timestamp, management.endpoints.web.exposure.include, management.endpoint.health.show-details, management.endpoint.health.show-components, management.health.elasticsearch.enabled, management.health.mail.enabled, management.health.ping.enabled; sm-core/src/test/resources/application.properties: spring.jpa.hibernate.use-new-id-generator-mappings, spring.main.allow-bean-definition-overriding, logging.level.org.springframework.web, logging.level.org.springframework.security, logging.level.com.shopizer, logging.level.org.hibernate, logging.level.org.apache.http.headers, logging.level.org.apache.http.client, logging.level.org.apache.http.impl, logging.level.org.apache.http.wire, logging.level.com.salesmanager, spring.jpa.properties.hibernate.default_schema, shopizer.test

## Entry points
| trigger | handler |
|---|---|
| GET / | DefaultController.version |
| ANY / | RestErrorHandler.handleRestApiException |
| ANY / | RestErrorHandler.handleServiceException |
| ANY / | RestErrorHandler.handleServiceException |
| ANY / | RestErrorHandler.handleServiceException |
| ANY / | RestErrorHandler.handleServiceException |
| ANY / | RestErrorHandler.handleServiceException |
| ANY /admin/files/downloads/{storeCode}/{fileName}.{extension} | FilesController.downloadProduct |
| DELETE /api/v1/auth/cache/store/{storeId}/clear | CacheApi.clearCache |
| POST /api/v1/auth/cart/{code}/checkout | OrderApi.checkout |
| POST /api/v1/auth/cart/{code}/payment/init | OrderPaymentApi.init |
| GET /api/v1/auth/cart/{code}/shipping | OrderShippingApi.shipping |
| GET /api/v1/auth/cart/{id}/total | OrderTotalApi.payment |
| DELETE /api/v1/auth/customer | CustomerApi.delete |
| PATCH /api/v1/auth/customer | CustomerApi.update |
| PATCH /api/v1/auth/customer/address | CustomerApi.updateAuthUserAddress |
| GET /api/v1/auth/customer/cart | ShoppingCartApi.getByCustomer |
| POST /api/v1/auth/customer/password | AuthenticateCustomerApi.changePassword |
| GET /api/v1/auth/customer/refresh | AuthenticateCustomerApi.refreshToken |
| GET /api/v1/auth/customer/{id}/cart | ShoppingCartApi.getByCustomer |
| GET /api/v1/auth/orders | OrderApi.list |
| GET /api/v1/auth/orders/{id} | OrderApi.getOrder |
| GET /api/v1/auth/refresh | AuthenticateUserApi.refreshAndGetAuthenticationToken |
| POST /api/v1/cart | ShoppingCartApi.addToCart |
| GET /api/v1/cart/{code} | ShoppingCartApi.getByCode |
| PUT /api/v1/cart/{code} | ShoppingCartApi.modifyCart |
| POST /api/v1/cart/{code}/checkout | OrderApi.checkout |
| POST /api/v1/cart/{code}/multi | ShoppingCartApi.modifyCart |
| POST /api/v1/cart/{code}/payment/init | OrderPaymentApi.init |
| DELETE /api/v1/cart/{code}/product/{sku} | ShoppingCartApi.deleteCartItem |
| POST /api/v1/cart/{code}/promo/{promo} | ShoppingCartApi.modifyCart |
| POST /api/v1/cart/{code}/shipping | OrderShippingApi.shipping |
| GET /api/v1/cart/{code}/total | OrderTotalApi.calculateTotal |
| GET /api/v1/category | CategoryApi.list |
| GET /api/v1/category/product/{ProductId} | CategoryApi.list |
| GET /api/v1/category/{friendlyUrl} | CategoryApi.getByfriendlyUrl |
| GET /api/v1/category/{id} | CategoryApi.get |
| GET /api/v1/category/{id}/manufacturer | ProductManufacturerApi.list |
| GET /api/v1/config | PublicConfigsApi.getConfig |
| POST /api/v1/contact | ContactApi.contact |
| GET /api/v1/content/boxes | ContentApi.boxes |
| GET /api/v1/content/boxes/{code} | ContentApi.getBoxByCode |
| DELETE /api/v1/content/folder | ContentApi.addFolder |
| GET /api/v1/content/images | ContentApi.images |
| GET /api/v1/content/images/download | ContentAdministrationApi.download |
| GET /api/v1/content/pages/name/{name} | ContentApi.pageByName |
| GET /api/v1/content/pages/{code} | ContentApi.page |
| GET /api/v1/content/summary | ContentApi.pagesSummary |
| GET /api/v1/country | ReferencesApi.getCountry |
| GET /api/v1/currency | ReferencesApi.getCurrency |
| POST /api/v1/customer/login | AuthenticateCustomerApi.authenticate |
| POST /api/v1/customer/password/reset/request | ResetCustomerPasswordApi.passwordResetRequest |
| POST /api/v1/customer/register | AuthenticateCustomerApi.register |
| POST /api/v1/customer/{store}/password/{token} | ResetCustomerPasswordApi.changePassword |
| GET /api/v1/customer/{store}/reset/{token} | ResetCustomerPasswordApi.passwordResetVerify |
| POST /api/v1/customers/{id}/cart | ShoppingCartApi.addToCart |
| GET /api/v1/customers/{id}/reviews | CustomerReviewApi.getAll |
| GET /api/v1/languages | ReferencesApi.getLanguages |
| GET /api/v1/manufacturer/{id} | ProductManufacturerApi.get |
| GET /api/v1/manufacturers | ProductManufacturerApi.list |
| GET /api/v1/measures | ReferencesApi.measures |
| POST /api/v1/newsletter | CustomerNewsletterApi.create |
| DELETE /api/v1/newsletter/{email} | CustomerNewsletterApi.delete |
| PUT /api/v1/newsletter/{email} | CustomerNewsletterApi.update |
| POST /api/v1/private/catalog | CatalogApi.createCatalog |
| GET /api/v1/private/catalog/unique | CatalogApi.exists |
| POST /api/v1/private/catalog/{id} | CatalogApi.addCatalogEntry |
| DELETE /api/v1/private/catalog/{id} | CatalogApi.deleteCatalog |
| GET /api/v1/private/catalog/{id} | CatalogApi.getCatalog |
| PATCH /api/v1/private/catalog/{id} | CatalogApi.updateCatalog |
| GET /api/v1/private/catalog/{id}/entry | CatalogApi.getCatalogEntry |
| DELETE /api/v1/private/catalog/{id}/entry/{entryId} | CatalogApi.removeCatalogEntry |
| GET /api/v1/private/catalogs | CatalogApi.getCatalogs |
| POST /api/v1/private/category | CategoryApi.create |
| GET /api/v1/private/category/unique | CategoryApi.exists |
| DELETE /api/v1/private/category/{id} | CategoryApi.delete |
| PUT /api/v1/private/category/{id} | CategoryApi.update |
| PUT /api/v1/private/category/{id}/move/{parent} | CategoryApi.move |
| PATCH /api/v1/private/category/{id}/visible | CategoryApi.updateVisible |
| POST /api/v1/private/configurations/payment | ConfigurationsApi.create |
| GET /api/v1/private/configurations/payment | ConfigurationsApi.listPaymentConfigurations |
| GET /api/v1/private/configurations/shipping | ConfigurationsApi.listShippingConfigurations |
| DELETE /api/v1/private/content | ContentApi.deleteFile |
| GET /api/v1/private/content/any/{code} | ContentApi.content |
| POST /api/v1/private/content/box | ContentApi.createBox |
| GET /api/v1/private/content/box/{code}/exists | ContentApi.boxExists |
| DELETE /api/v1/private/content/box/{id} | ContentApi.deleteBox |
| PUT /api/v1/private/content/box/{id} | ContentApi.updateBox |
| GET /api/v1/private/content/boxes/{code} | ContentApi.manageBoxByCode |
| GET /api/v1/private/content/folder | ContentAdministrationApi.folder |
| POST /api/v1/private/content/images/add | ContentAdministrationApi.upload |
| DELETE /api/v1/private/content/images/remove | ContentAdministrationApi.remove |
| POST /api/v1/private/content/images/rename | ContentAdministrationApi.rename |
| GET /api/v1/private/content/list | ContentAdministrationApi.list |
| POST /api/v1/private/content/page | ContentApi.createPage |
| GET /api/v1/private/content/page/{code}/exists | ContentApi.pageExists |
| DELETE /api/v1/private/content/page/{id} | ContentApi.deletePage |
| PUT /api/v1/private/content/page/{id} | ContentApi.updatePage |
| GET /api/v1/private/content/pages | ContentApi.pages |
| DELETE /api/v1/private/content/{id} | ContentApi.deleteContent |
| PUT /api/v1/private/content/{id} | ContentApi.updatePage |
| GET /api/v1/private/contents/any | ContentApi.contents |
| POST /api/v1/private/customer | CustomerApi.create |
| GET /api/v1/private/customer/profile | CustomerApi.getAuthUser |
| DELETE /api/v1/private/customer/{id} | CustomerApi.delete |
| GET /api/v1/private/customer/{id} | CustomerApi.get |
| PUT /api/v1/private/customer/{id} | CustomerApi.update |
| PATCH /api/v1/private/customer/{id}/address | CustomerApi.updateAddress |
| GET /api/v1/private/customers | CustomerApi.list |
| POST /api/v1/private/customers/{id}/reviews | CustomerReviewApi.create |
| DELETE /api/v1/private/customers/{id}/reviews/{reviewId} | CustomerReviewApi.delete |
| PUT /api/v1/private/customers/{id}/reviews/{reviewid} | CustomerReviewApi.update |
| POST /api/v1/private/file | ContentApi.upload |
| POST /api/v1/private/files | ContentApi.uploadMultipleFiles |
| POST /api/v1/private/login | AuthenticateUserApi.authenticate |
| POST /api/v1/private/manufacturer | ProductManufacturerApi.create |
| GET /api/v1/private/manufacturer/unique | ProductManufacturerApi.exists |
| DELETE /api/v1/private/manufacturer/{id} | ProductManufacturerApi.delete |
| PUT /api/v1/private/manufacturer/{id} | ProductManufacturerApi.update |
| GET /api/v1/private/manufacturers | ProductManufacturerApi.listByStore |
| GET /api/v1/private/marketplace/{store} | MarketPlaceApi.marketPlace |
| GET /api/v1/private/merchant/{code}/children | MerchantStoreApi.children |
| GET /api/v1/private/merchant/{code}/stores | MerchantStoreApi.list |
| POST /api/v1/private/modules/payment | PaymentApi.configure |
| GET /api/v1/private/modules/payment | PaymentApi.paymentModules |
| GET /api/v1/private/modules/payment/{code} | PaymentApi.paymentModule |
| POST /api/v1/private/modules/shipping | ShippingConfigurationApi.configure |
| GET /api/v1/private/modules/shipping | ShippingConfigurationApi.shippingModules |
| GET /api/v1/private/modules/shipping/{code} | ShippingConfigurationApi.shippingModule |
| POST /api/v1/private/optin | OptinApi.create |
| GET /api/v1/private/orders | OrderApi.list |
| GET /api/v1/private/orders/customers/{id} | OrderApi.list |
| GET /api/v1/private/orders/payment/capturable | OrderPaymentApi.listCapturableOrders |
| GET /api/v1/private/orders/{id} | OrderApi.get |
| POST /api/v1/private/orders/{id}/authorize | OrderPaymentApi.authorizePayment |
| POST /api/v1/private/orders/{id}/capture | OrderPaymentApi.capturePayment |
| PATCH /api/v1/private/orders/{id}/customer | OrderApi.updateOrderCustomer |
| POST /api/v1/private/orders/{id}/history | OrderStatusHistoryApi.create |
| GET /api/v1/private/orders/{id}/history | OrderStatusHistoryApi.list |
| GET /api/v1/private/orders/{id}/payment/nextTransaction | OrderPaymentApi.nextTransaction |
| GET /api/v1/private/orders/{id}/payment/transactions | OrderPaymentApi.listTransactions |
| POST /api/v1/private/orders/{id}/refund | OrderPaymentApi.refundPayment |
| PUT /api/v1/private/orders/{id}/status | OrderApi.updateOrderStatus |
| POST /api/v1/private/product | ProductApi.create |
| GET /api/v1/private/product/groups | ProductGroupApi.list |
| DELETE /api/v1/private/product/image/{id} | ProductImageApi.deleteImage |
| GET /api/v1/private/product/inventory | ProductInventoryApi.getByProductId |
| POST /api/v1/private/product/option | ProductAttributeOptionApi.createOption |
| GET /api/v1/private/product/option/unique | ProductAttributeOptionApi.optionExists |
| POST /api/v1/private/product/option/value | ProductAttributeOptionApi.createOptionValue |
| GET /api/v1/private/product/option/value/unique | ProductAttributeOptionApi.optionValueExists |
| DELETE /api/v1/private/product/option/value/{id} | ProductAttributeOptionApi.deleteOptionValue |
| GET /api/v1/private/product/option/value/{id} | ProductAttributeOptionApi.getOptionValue |
| PUT /api/v1/private/product/option/value/{id} | ProductAttributeOptionApi.updateOptionValue |
| POST /api/v1/private/product/option/value/{id}/image | ProductAttributeOptionApi.addOptionValueImage |
| DELETE /api/v1/private/product/option/value/{id}/image | ProductAttributeOptionApi.removeOptionValueImage |
| GET /api/v1/private/product/option/{id} | ProductAttributeOptionApi.getOption |
| DELETE /api/v1/private/product/option/{optionId} | ProductAttributeOptionApi.deleteOption |
| PUT /api/v1/private/product/option/{optionId} | ProductAttributeOptionApi.updateOption |
| GET /api/v1/private/product/options | ProductAttributeOptionApi.options |
| GET /api/v1/private/product/options/values | ProductAttributeOptionApi.optionsValues |
| POST /api/v1/private/product/property/set | ProductPropertySetApi.create |
| GET /api/v1/private/product/property/set | ProductPropertySetApi.list |
| GET /api/v1/private/product/property/set/unique | ProductPropertySetApi.exists |
| DELETE /api/v1/private/product/property/set/{id} | ProductPropertySetApi.delete |
| GET /api/v1/private/product/property/set/{id} | ProductPropertySetApi.get |
| PUT /api/v1/private/product/property/set/{id} | ProductPropertySetApi.update |
| POST /api/v1/private/product/type | ProductTypeApi.create |
| GET /api/v1/private/product/type/unique | ProductTypeApi.exists |
| DELETE /api/v1/private/product/type/{id} | ProductTypeApi.delete |
| GET /api/v1/private/product/type/{id} | ProductTypeApi.get |
| PUT /api/v1/private/product/type/{id} | ProductTypeApi.update |
| GET /api/v1/private/product/types | ProductTypeApi.list |
| GET /api/v1/private/product/unique | ProductApi.exists |
| PATCH /api/v1/private/product/{id} | ProductApi.changeProductOrder |
| DELETE /api/v1/private/product/{id} | ProductApi.delete |
| PATCH /api/v1/private/product/{id} | ProductApi.update |
| PUT /api/v1/private/product/{id} | ProductApi.update |
| POST /api/v1/private/product/{id}/attribute | ProductAttributeOptionApi.createAttribute |
| DELETE /api/v1/private/product/{id}/attribute/{attributeId} | ProductAttributeOptionApi.deleteAttribute |
| GET /api/v1/private/product/{id}/attribute/{attributeId} | ProductAttributeOptionApi.getAttribute |
| PUT /api/v1/private/product/{id}/attribute/{attributeId} | ProductAttributeOptionApi.updateAttribute |
| GET /api/v1/private/product/{id}/attributes | ProductAttributeOptionApi.attributes |
| POST /api/v1/private/product/{id}/attributes | ProductAttributeOptionApi.createAttributes |
| POST /api/v1/private/product/{id}/image | ProductImageApi.uploadImage |
| DELETE /api/v1/private/product/{id}/image/{imageId} | ProductImageApi.deleteImage |
| PATCH /api/v1/private/product/{id}/image/{imageId} | ProductImageApi.imageDetails |
| POST /api/v1/private/product/{productId}/category/{categoryId} | ProductApi.addProductToCategory |
| DELETE /api/v1/private/product/{productId}/category/{categoryId} | ProductApi.removeProductFromCategory |
| POST /api/v1/private/product/{productId}/inventory | ProductInventoryApi.create |
| DELETE /api/v1/private/product/{productId}/inventory/{id} | ProductInventoryApi.delete |
| PUT /api/v1/private/product/{productId}/inventory/{id} | ProductInventoryApi.update |
| GET /api/v1/private/product/{sku}/inventory | ProductInventoryApi.getBySku |
| GET /api/v1/private/product/{sku}/inventory/{inventoryId}/price | ProductPriceApi.list |
| POST /api/v1/private/product/{sku}/inventory/{inventoryId}/price | ProductPriceApi.save |
| PUT /api/v1/private/product/{sku}/inventory/{inventoryId}/price/{priceId} | ProductPriceApi.edit |
| POST /api/v1/private/product/{sku}/price | ProductPriceApi.save |
| DELETE /api/v1/private/product/{sku}/price/{priceId} | ProductPriceApi.delete |
| GET /api/v1/private/product/{sku}/price/{priceId} | ProductPriceApi.get |
| GET /api/v1/private/product/{sku}/prices | ProductPriceApi.list |
| POST /api/v1/private/products/group | ProductGroupApi.creteGroup |
| PATCH /api/v1/private/products/group/{code} | ProductGroupApi.updateGroup |
| POST /api/v1/private/products/{id}/reviews | ProductReviewApi.create |
| DELETE /api/v1/private/products/{id}/reviews/{reviewid} | ProductReviewApi.delete |
| PUT /api/v1/private/products/{id}/reviews/{reviewid} | ProductReviewApi.update |
| POST /api/v1/private/products/{productId}/group/{code} | ProductGroupApi.addProductToGroup |
| DELETE /api/v1/private/products/{productId}/group/{code} | ProductGroupApi.removeProductFromGroup |
| GET /api/v1/private/shipping/expedition | ShippingExpeditionApi.expedition |
| POST /api/v1/private/shipping/expedition | ShippingExpeditionApi.saveExpedition |
| POST /api/v1/private/shipping/origin | ShippingConfigurationApi.saveShippingOrigin |
| GET /api/v1/private/shipping/origin | ShippingConfigurationApi.shippingOrigin |
| POST /api/v1/private/shipping/package | ShippingConfigurationApi.createPackage |
| DELETE /api/v1/private/shipping/package/{code} | ShippingConfigurationApi.deletePackage |
| GET /api/v1/private/shipping/package/{code} | ShippingConfigurationApi.getPackage |
| PUT /api/v1/private/shipping/package/{code} | ShippingConfigurationApi.updatePackage |
| GET /api/v1/private/shipping/packages | ShippingConfigurationApi.listPackages |
| POST /api/v1/private/store | MerchantStoreApi.create |
| DELETE /api/v1/private/store/{code} | MerchantStoreApi.delete |
| GET /api/v1/private/store/{code} | MerchantStoreApi.storeFull |
| PUT /api/v1/private/store/{code} | MerchantStoreApi.update |
| GET /api/v1/private/store/{code}/marketing | MerchantStoreApi.getStoreMarketing |
| POST /api/v1/private/store/{code}/marketing | MerchantStoreApi.saveStoreMarketing |
| POST /api/v1/private/store/{code}/marketing/logo | MerchantStoreApi.addLogo |
| DELETE /api/v1/private/store/{code}/marketing/logo | MerchantStoreApi.deleteStoreLogo |
| GET /api/v1/private/stores | MerchantStoreApi.get |
| GET /api/v1/private/stores/names | MerchantStoreApi.list |
| POST /api/v1/private/system/search/index | SearchToolsApi.contact |
| POST /api/v1/private/tax/class | TaxClassApi.create |
| GET /api/v1/private/tax/class | TaxClassApi.list |
| GET /api/v1/private/tax/class/unique | TaxClassApi.exists |
| GET /api/v1/private/tax/class/{code} | TaxClassApi.get |
| DELETE /api/v1/private/tax/class/{id} | TaxClassApi.delete |
| PUT /api/v1/private/tax/class/{id} | TaxClassApi.update |
| POST /api/v1/private/tax/rate | TaxRatesApi.create |
| GET /api/v1/private/tax/rate/unique | TaxRatesApi.exists |
| DELETE /api/v1/private/tax/rate/{id} | TaxRatesApi.delete |
| GET /api/v1/private/tax/rate/{id} | TaxRatesApi.get |
| PUT /api/v1/private/tax/rate/{id} | TaxRatesApi.update |
| GET /api/v1/private/tax/rates | TaxRatesApi.list |
| POST /api/v1/private/user | UserApi.create |
| GET /api/v1/private/user/profile | UserApi.getAuthUser |
| POST /api/v1/private/user/unique | UserApi.exists |
| DELETE /api/v1/private/user/{id} | UserApi.delete |
| PUT /api/v1/private/user/{id} | UserApi.update |
| PATCH /api/v1/private/user/{id}/enabled | UserApi.updateEnabled |
| PATCH /api/v1/private/user/{id}/password | UserApi.password |
| GET /api/v1/private/users | UserApi.list |
| GET /api/v1/private/users/{id} | UserApi.get |
| GET /api/v1/product/{friendlyUrl} | ProductApi.getByfriendlyUrl |
| GET /api/v1/product/{id}/related | ProductRelationshipApi.getAll |
| GET /api/v1/product/{id}/reviews | ProductReviewApi.getAll |
| GET /api/v1/product/{productId}/images | ProductImageApi.images |
| GET /api/v1/products | ProductApi.list |
| DELETE /api/v1/products/group/{code} | ProductGroupApi.deleteGroup |
| GET /api/v1/products/group/{code} | ProductGroupApi.getProductItemsByGroup |
| POST /api/v1/search | SearchApi.search |
| POST /api/v1/search/autocomplete | SearchApi.autocomplete |
| GET /api/v1/sec/private/groups | SecurityApi.groups |
| GET /api/v1/sec/private/permissions | SecurityApi.permissions |
| GET /api/v1/sec/private/{group}/permissions | SecurityApi.listPermissions |
| GET /api/v1/shipping/country | ShippingExpeditionApi.getCountry |
| GET /api/v1/store/languages | MerchantStoreApi.supportedLanguages |
| POST /api/v1/store/signup | MarketPlaceApi.signup |
| GET /api/v1/store/unique | MerchantStoreApi.exists |
| GET /api/v1/store/{code} | MerchantStoreApi.store |
| GET /api/v1/store/{store}/signup/{token} | MarketPlaceApi.storeSignupVerify |
| POST /api/v1/user/password/reset/request | ResetUserPasswordApi.passwordResetRequest |
| POST /api/v1/user/{store}/password/{token} | ResetUserPasswordApi.changePassword |
| GET /api/v1/user/{store}/reset/{token} | ResetUserPasswordApi.passwordResetVerify |
| GET /api/v1/zones | ReferencesApi.getZones |
| GET /api/v2/category/{id}/variations | ProductVariationApi.categoryVariantList |
| POST /api/v2/private/product | ProductApiV2.createV2 |
| POST /api/v2/private/product/inventory | ProductApiV2.create |
| POST /api/v2/private/product/productVariantGroup | ProductVariantGroupApi.create |
| DELETE /api/v2/private/product/productVariantGroup/{id} | ProductVariantGroupApi.delete |
| GET /api/v2/private/product/productVariantGroup/{id} | ProductVariantGroupApi.get |
| PUT /api/v2/private/product/productVariantGroup/{id} | ProductVariantGroupApi.update |
| POST /api/v2/private/product/productVariantGroup/{id}/image | ProductVariantGroupApi.addImage |
| DELETE /api/v2/private/product/productVariantGroup/{id}/image/{imageId} | ProductVariantGroupApi.removeImage |
| POST /api/v2/private/product/variation | ProductVariationApi.create |
| GET /api/v2/private/product/variation/unique | ProductVariationApi.exists |
| DELETE /api/v2/private/product/variation/{variationId} | ProductVariationApi.delete |
| GET /api/v2/private/product/variation/{variationId} | ProductVariationApi.get |
| PUT /api/v2/private/product/variation/{variationId} | ProductVariationApi.update |
| GET /api/v2/private/product/variations | ProductVariationApi.list |
| DELETE /api/v2/private/product/{id} | ProductApiV2.deleteV2 |
| GET /api/v2/private/product/{id} | ProductApiV2.getV2 |
| PUT /api/v2/private/product/{id} | ProductApiV2.updateV2 |
| GET /api/v2/private/product/{id}/productVariantGroup | ProductVariantGroupApi.list |
| GET /api/v2/private/product/{id}/variant/{sku}/unique | ProductVariantApi.exists |
| DELETE /api/v2/private/product/{id}/variant/{variantId} | ProductVariantApi.delete |
| GET /api/v2/private/product/{id}/variant/{variantId} | ProductVariantApi.get |
| PUT /api/v2/private/product/{id}/variant/{variantId} | ProductVariantApi.update |
| GET /api/v2/private/product/{id}/variants | ProductVariantApi.list |
| POST /api/v2/private/product/{productId}/variant | ProductVariantApi.create |
| PATCH /api/v2/private/product/{sku} | ProductApiV2.update |
| GET /api/v2/product/name/{friendlyUrl} | ProductApiV2.getByfriendlyUrl |
| POST /api/v2/product/{id}/variation | ProductVariationApi.calculateVariant |
| GET /api/v2/product/{sku} | ProductApiV2.get |
| GET /api/v2/products | ProductApiV2.list |
| GET /api/v2/products/category/{friendlyUrl} | ProductApiV2.list |
| GET /error | ShopErrorController.handleCatchAllException |
| POST /services/private/system/module | SystemRESTController.createOrUpdateModule |
| POST /services/private/system/optin | SystemRESTController.createOptin |
| DELETE /services/private/system/optin/{code} | SystemRESTController.deleteOptin |
| POST /services/private/system/optin/{code}/customer | SystemRESTController.createOptinCustomer |
| GET /services/public/{store} | StoreContactRESTController.store |
| POST /services/public/{store}/contact | StoreContactRESTController.contact |
| ANY /static/files/{storeCode}/{fileName}.{extension} | FilesController.downloadFile |
| ANY /static/files/{storeCode}/{imageType}/{imageName}.{extension} | ImagesController.printImage |
| ANY /static/products/{storeCode}/{productCode}/{imageName}.{extension} | ImagesController.printImage |
| ANY /static/products/{storeCode}/{productCode}/{imageSize}/{imageName}.{extension} | ImagesController.printImage |
| ANY /static/{storeCode}/{imageType}/{productCode}/{imageName}.{extension} | ImagesController.printImage |
| main | ShopApplication.main |
| event value=ApplicationReadyEvent.class | ShopApplicationConfiguration.applicationReadyCode |

## Flows (call trees from each entry point; getters and copy-setters hidden; each subtree shown once; EXT = external system, DB = repository)
### GET / -> DefaultController.version
- EXT Environment.getProperty("application-version")
### ANY / -> RestErrorHandler.handleRestApiException
- RestErrorHandler.createErrorEntity
- RestApiException.getLocalizedMessage
### ANY / -> RestErrorHandler.handleServiceException
- RestErrorHandler.createErrorEntity
- ConversionRuntimeException.getLocalizedMessage
### ANY / -> RestErrorHandler.handleServiceException
- RestErrorHandler.createErrorEntity
### ANY / -> RestErrorHandler.handleServiceException
- RestErrorHandler.createErrorEntity
- ResourceNotFoundException.getLocalizedMessage
### ANY / -> RestErrorHandler.handleServiceException
- ServiceRuntimeException.getCause
- RestErrorHandler.createErrorEntity
### ANY / -> RestErrorHandler.handleServiceException
- RestErrorHandler.createErrorEntity
- UnauthorizedException.getLocalizedMessage
### ANY /admin/files/downloads/{storeCode}/{fileName}.{extension} -> FilesController.downloadProduct
- ContentServiceImpl.getContentFile  (via ContentService)
  - FileGet.getFile  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
### DELETE /api/v1/auth/cache/store/{storeId}/clear -> CacheApi.clearCache
- StoreFacadeImpl.get  (via StoreFacade)
  - MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)  (depth limit)
- CacheUtils.removeFromCache
  - EXT Cache.evict(keyName)
- CacheUtils.removeAllFromCache
  - EXT Cache.getNativeCache()
  - EXT Cache.evict(key)
### POST /api/v1/auth/cart/{code}/checkout -> OrderApi.checkout
- CustomerServiceImpl.getByNick  (via CustomerService)
  - CustomerRepository.findByNick [DB CUSTOMER]  [SQL SELECT Customer]
- ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)
  - ShoppingCartRepository.findByCode [DB SHOPPING_CART]  [SQL SELECT ShoppingCart]
  - ShoppingCartServiceImpl.getPopulatedShoppingCart  @Transactional  (depth limit)
  - SalesManagerEntityServiceImpl.delete  (depth limit)
- facade.OrderFacadeImpl.processOrder  (via facade.OrderFacade)
  - PersistableOrderApiPopulator.populate  (depth limit)
  - ShoppingCartServiceImpl.getById  @Transactional  (via ShoppingCartService)  (depth limit)
  - OrderProductPopulator.populate  (depth limit)
  - ShippingQuoteServiceImpl.getShippingSummary  (via ShippingQuoteService)  (depth limit)
  - OrderServiceImpl.caculateOrderTotal  (via OrderService)  (depth limit)
  - ProductPriceUtils.getAmount  (depth limit)
  - PersistablePaymentPopulator.populate  (depth limit)
  - facade.CustomerFacadeImpl.checkIfUserExists  (via facade.CustomerFacade)  (depth limit)
  - customer.Customer.setAnonymous(true)
  - customer.Customer.setNick(null)
  - OrderServiceImpl.processOrder  (via OrderService)  (depth limit)
  - facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart  (via facade.ShoppingCartFacade)  (depth limit)
  - CoreConfiguration.getProperty
  - facade.OrderFacadeImpl.notify  @Async  (depth limit)
- order.OrderFacadeImpl.orderConfirmation  (via v1.OrderFacade)
  - ReadableCustomerMapper.convert  (depth limit)
  - order.OrderFacadeImpl.convertOrderTotal  (depth limit)
  - order.OrderFacadeImpl.convertOrderProduct  (depth limit)
  - LabelUtils.getMessage  (depth limit)
  - LanguageServiceImpl.toLocale  (via LanguageService)  (depth limit)
### POST /api/v1/auth/cart/{code}/payment/init -> OrderPaymentApi.init
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
- PersistablePaymentPopulator.populate  (see above)
- PaymentServiceImpl.initTransaction  (via PaymentService)
  - PaymentServiceImpl.getPaymentModulesConfigured  (depth limit)
  - PaymentServiceImpl.getPaymentMethodByCode  (depth limit)
  - PaymentModule.initTransaction  (interface, 7 implementations: BeanStreamPayment, BraintreePayment, MoneyOrderPayment, PayPalExpressCheckoutPayment, PayPalRestPayment, Stripe3Payment, ...)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (depth limit)
- ReadableTransactionPopulator.populate
  - PricingServiceImpl.getDisplayAmount  (via PricingService)  (depth limit)
  - DateUtil.formatDate
### GET /api/v1/auth/cart/{code}/shipping -> OrderShippingApi.shipping
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- facade.ShoppingCartFacadeImpl.getShoppingCartModel  (via facade.ShoppingCartFacade)
  - ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
- facade.OrderFacadeImpl.getShippingQuote  (via facade.OrderFacade)
  - ShoppingCartServiceImpl.createShippingProduct  (via ShoppingCartService)  (depth limit)
  - ShippingServiceImpl.getShippingQuote  (via ShippingService)  (depth limit)
- facade.OrderFacadeImpl.getShippingSummary  (via facade.OrderFacade)
  - ShippingSummary.setShippingQuote(true)
  - ShippingOption.getOptionPrice  (depth limit)
- ReadableShippingSummaryPopulator.populate
  - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
- LabelUtils.getMessage  (see above)
- LabelUtils.getMessage
  - EXT ApplicationContext.getMessage(key, null, locale)
- LabelUtils.getMessage
  - EXT ApplicationContext.getMessage(key, null, locale)
### GET /api/v1/auth/cart/{id}/total -> OrderTotalApi.payment
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- facade.ShoppingCartFacadeImpl.getShoppingCartModel  (via facade.ShoppingCartFacade)
  - ShoppingCartServiceImpl.getById  @Transactional  (via ShoppingCartService)  (see above)
- ShippingQuoteServiceImpl.getShippingSummary  (via ShippingQuoteService)  (see above)
- OrderServiceImpl.caculateOrderTotal  (via OrderService)  (see above)
- ReadableOrderSummaryPopulator.populate
  - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
  - ReadableOrderTotalPopulator.populate  (depth limit)
### DELETE /api/v1/auth/customer -> CustomerApi.delete
- facade.CustomerFacadeImpl.getCustomerByUserName  (via facade.CustomerFacade)
  - CustomerServiceImpl.getByNick  (via CustomerService)  (depth limit)
- facade.CustomerFacadeImpl.delete  (via facade.CustomerFacade)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PATCH /api/v1/auth/customer -> CustomerApi.update
- facade.CustomerFacadeImpl.update  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getByUserName  (depth limit)
  - facade.CustomerFacadeImpl.updateAuthCustomer  (depth limit)
### PATCH /api/v1/auth/customer/address -> CustomerApi.updateAuthUserAddress
- facade.CustomerFacadeImpl.updateAddress  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getByUserName  (see above)
  - facade.CustomerFacadeImpl.updateAddress  (depth limit)
### GET /api/v1/auth/customer/cart -> ShoppingCartApi.getByCustomer
- facade.CustomerFacadeImpl.getCustomerByUserName  (via facade.CustomerFacade)  (see above)
- customer.CustomerFacadeImpl.authorize  (via v1.CustomerFacade)
- shoppingCart.ShoppingCartFacadeImpl.get  (via v1.ShoppingCartFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - ShoppingCartServiceImpl.getShoppingCart  @Transactional  (via ShoppingCartService)  (depth limit)
  - facade.CustomerFacadeImpl.mergeCart  (via facade.CustomerFacade)  (depth limit)
  - facade.ShoppingCartFacadeImpl.readableCart  (via facade.ShoppingCartFacade)  (depth limit)
### POST /api/v1/auth/customer/password -> AuthenticateCustomerApi.changePassword
- StoreFacadeImpl.getByCode  (via StoreFacade)
  - StoreFacadeImpl.get  (see above)
- facade.CustomerFacadeImpl.getCustomerByUserName  (via facade.CustomerFacade)  (see above)
- facade.CustomerFacadeImpl.passwordMatch  (via facade.CustomerFacade)
  - EXT PasswordEncoder.matches(rawPassword, customer.getPassword())
- facade.CustomerFacadeImpl.changePassword  (via facade.CustomerFacade)
  - EXT PasswordEncoder.encode(newPassword)
  - SalesManagerEntityService.update  (interface, 4 implementations: CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl)
### GET /api/v1/auth/customer/refresh -> AuthenticateCustomerApi.refreshToken
- JWTTokenUtil.getUsernameFromToken
  - JWTTokenUtil.getClaimFromToken  (depth limit)
- EXT UserDetailsService.loadUserByUsername(username)
- JWTTokenUtil.canTokenBeRefreshed
  - JWTTokenUtil.getIssuedAtDateFromToken  (depth limit)
  - JWTTokenUtil.isCreatedBeforeLastPasswordReset
  - JWTTokenUtil.isTokenExpired  (depth limit)
  - JWTTokenUtil.ignoreTokenExpiration  (depth limit)
- JWTTokenUtil.refreshToken
  - JWTTokenUtil.calculateExpirationDate
  - JWTTokenUtil.getAllClaimsFromToken
### GET /api/v1/auth/customer/{id}/cart -> ShoppingCartApi.getByCustomer
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- customer.CustomerFacadeImpl.authorize  (via v1.CustomerFacade)  (see above)
- shoppingCart.ShoppingCartFacadeImpl.get  (via v1.ShoppingCartFacade)  (see above)
### GET /api/v1/auth/orders -> OrderApi.list
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- ReadableCustomerPopulator.populate
  - attribute.CustomerOption.getDescriptionsSettoList  (depth limit)
  - attribute.CustomerOptionValue.getDescriptionsSettoList  (depth limit)
- facade.OrderFacadeImpl.getReadableOrderList  (via facade.OrderFacade)
  - facade.OrderFacadeImpl.getReadableOrderList  (depth limit)
### GET /api/v1/auth/orders/{id} -> OrderApi.getOrder
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- facade.OrderFacadeImpl.getReadableOrder  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (depth limit)
  - facade.CustomerFacadeImpl.getCustomerById  (via facade.CustomerFacade)  (depth limit)
  - ReadableOrderPopulator.populate  (depth limit)
  - ReadableOrderProductPopulator.setimageUtils
  - ReadableOrderProductPopulator.populate  (depth limit)
### GET /api/v1/auth/refresh -> AuthenticateUserApi.refreshAndGetAuthenticationToken
- JWTTokenUtil.getUsernameFromToken  (see above)
- EXT UserDetailsService.loadUserByUsername(username)
- JWTTokenUtil.canTokenBeRefreshedWithGrace
  - JWTTokenUtil.getIssuedAtDateFromToken  (see above)
  - JWTTokenUtil.isCreatedBeforeLastPasswordResetWithGrace  (depth limit)
  - JWTTokenUtil.isTokenExpiredWithGrace  (depth limit)
  - JWTTokenUtil.ignoreTokenExpiration  (see above)
- JWTTokenUtil.refreshToken  (see above)
### POST /api/v1/cart -> ShoppingCartApi.addToCart
- facade.ShoppingCartFacadeImpl.addToCart  (via facade.ShoppingCartFacade)
  - facade.ShoppingCartFacadeImpl.uniqueShoppingCartCode
  - facade.ShoppingCartFacadeImpl.readableShoppingCart  (depth limit)
### GET /api/v1/cart/{code} -> ShoppingCartApi.getByCode
- facade.ShoppingCartFacadeImpl.getByCode  (via facade.ShoppingCartFacade)
  - ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
  - ReadableShoppingCartMapper.convert  (depth limit)
### PUT /api/v1/cart/{code} -> ShoppingCartApi.modifyCart
- facade.ShoppingCartFacadeImpl.modifyCart  (via facade.ShoppingCartFacade)
  - facade.ShoppingCartFacadeImpl.getCartModel  (depth limit)
  - facade.ShoppingCartFacadeImpl.modifyCart  (depth limit)
### POST /api/v1/cart/{code}/checkout -> OrderApi.checkout
- ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
- CredentialsServiceImpl.validateCredentials  (via CredentialsService)
- facade.CustomerFacadeImpl.populateCustomerModel  (via facade.CustomerFacade)
  - CustomerPopulator.populate  (depth limit)
  - CustomerServiceImpl.saveOrUpdate  (via CustomerService)  (depth limit)
- customer.Customer.setAnonymous(false)
- facade.CustomerFacadeImpl.checkIfUserExists  (via facade.CustomerFacade)  (see above)
- facade.OrderFacadeImpl.processOrder  (via facade.OrderFacade)  (see above)
- LocaleUtils.getLocale
- order.OrderFacadeImpl.orderConfirmation  (via v1.OrderFacade)  (see above)
### POST /api/v1/cart/{code}/multi -> ShoppingCartApi.modifyCart
- facade.ShoppingCartFacade.modifyCartMulti  (interface, 2 implementations)
  - facade.ShoppingCartFacadeImpl.modifyCartMulti  (depth limit)
  - facade.ShoppingCartFacadeImpl.modifyCartMulti  (depth limit)
### POST /api/v1/cart/{code}/payment/init -> OrderPaymentApi.init
- ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
- PersistablePaymentPopulator.populate  (see above)
- PaymentServiceImpl.initTransaction  (via PaymentService)  (see above)
- ReadableTransactionPopulator.populate  (see above)
### DELETE /api/v1/cart/{code}/product/{sku} -> ShoppingCartApi.deleteCartItem
- facade.ShoppingCartFacadeImpl.removeShoppingCartItem  (via facade.ShoppingCartFacade)
  - facade.ShoppingCartFacadeImpl.getCartModel  (see above)
  - facade.ShoppingCartFacadeImpl.getEntryToUpdate  (depth limit)
  - ShoppingCartServiceImpl.deleteShoppingCartItem  @Transactional  (via ShoppingCartService)  (depth limit)
  - ShoppingCartServiceImpl.saveOrUpdate  (via ShoppingCartService)  (depth limit)
  - facade.ShoppingCartFacadeImpl.getByCode  (see above)
### POST /api/v1/cart/{code}/promo/{promo} -> ShoppingCartApi.modifyCart
- facade.ShoppingCartFacadeImpl.modifyCart  (via facade.ShoppingCartFacade)
  - ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
  - ReadableShoppingCartMapper.convert  (see above)
### POST /api/v1/cart/{code}/shipping -> OrderShippingApi.shipping
- facade.ShoppingCartFacadeImpl.getShoppingCartModel  (via facade.ShoppingCartFacade)  (see above)
- CountryServiceImpl.getByCode  @Cacheable  (via CountryService)
  - CountryRepository.findByIsoCode [DB COUNTRY]  [SQL SELECT Country]
- customer.Customer.setAnonymous(true)
- facade.OrderFacadeImpl.getShippingQuote  (via facade.OrderFacade)  (see above)
- facade.OrderFacadeImpl.getShippingSummary  (via facade.OrderFacade)  (see above)
- ReadableShippingSummaryPopulator.populate  (see above)
- LabelUtils.getMessage  (see above)
- LabelUtils.getMessage  (see above)
### GET /api/v1/cart/{code}/total -> OrderTotalApi.calculateTotal
- facade.ShoppingCartFacadeImpl.getShoppingCartModel  (via facade.ShoppingCartFacade)  (see above)
- ShippingQuoteServiceImpl.getShippingSummary  (via ShippingQuoteService)  (see above)
- OrderServiceImpl.caculateOrderTotal  (via OrderService)
  - OrderServiceImpl.caculateOrder  (depth limit)
- ReadableOrderSummaryPopulator.populate  (see above)
### GET /api/v1/category -> CategoryApi.list
- CategoryFacadeImpl.getCategoryHierarchy  (via CategoryFacade)
  - MerchantStoreServiceImpl.getParent  (via MerchantStoreService)  (depth limit)
  - CategoryServiceImpl.getListByDepthFilterByFeatured  (via CategoryService)  (depth limit)
  - ReadableList.setTotalPages(1)
  - CategoryServiceImpl.getListByDepth  (via CategoryService)  (depth limit)
  - ReadableCategoryMapper.convert  (depth limit)
### GET /api/v1/category/product/{ProductId} -> CategoryApi.list
- CategoryFacadeImpl.listByProduct  (via CategoryFacade)
  - CategoryServiceImpl.getByProductId  (via CategoryService)  (depth limit)
  - ReadableCategoryMapper.convert  (see above)
  - ReadableList.setTotalPages(1)
### GET /api/v1/category/{friendlyUrl} -> CategoryApi.getByfriendlyUrl
- CategoryFacadeImpl.getCategoryByFriendlyUrl  (via CategoryFacade)
  - CategoryServiceImpl.getBySeUrl  (via CategoryService)  (depth limit)
  - ReadableCategoryPopulator.populate  (depth limit)
### GET /api/v1/category/{id} -> CategoryApi.get
- CategoryFacadeImpl.getById  (via CategoryFacade)
  - CategoryFacadeImpl.getCategoryById  (depth limit)
  - CategoryFacadeImpl.getById  (depth limit)
  - ReadableCategoryMapper.convert  (see above)
  - CategoryFacadeImpl.getListByLineage  (depth limit)
  - CategoryFacadeImpl.addChildToParent  (depth limit)
### GET /api/v1/category/{id}/manufacturer -> ProductManufacturerApi.list
- ManufacturerFacadeImpl.getByProductInCategory  (via ManufacturerFacade)
  - CategoryServiceImpl.getById  (via CategoryService)  (depth limit)
  - ManufacturerServiceImpl.listByProductsInCategory  (via ManufacturerService)  (depth limit)
  - Mapper.convert  (interface, 42 implementations: PersistableCatalogCategoryEntryMapper, PersistableCatalogMapper, PersistableInventoryMapper, PersistableOptinMapper, PersistableProductAttributeMapper, PersistableProductAvailabilityMapper, ...)
### GET /api/v1/config -> PublicConfigsApi.getConfig
- MerchantConfigurationFacadeImpl.getMerchantConfig  (via MerchantConfigurationFacade)
  - MerchantConfigurationFacadeImpl.getMerchantConfig  (depth limit)
  - MerchantConfigurationFacadeImpl.getConfigValue  (depth limit)
  - Configs.setDisplayShipping(false)
### POST /api/v1/contact -> ContactApi.contact
- LanguageServiceImpl.toLocale  (via LanguageService)  (see above)
- EmailTemplatesUtils.sendContactEmail  @Async
  - EmailUtils.createEmailObjectsMap  (depth limit)
  - LabelUtils.getMessage  (see above)
  - LabelUtils.getMessage  (see above)
  - Email.setTemplateName(EmailConstants.EMAIL_CONTACT_TMPL)
  - EmailServiceImpl.sendHtmlEmail  (via EmailService)  (depth limit)
### GET /api/v1/content/boxes -> ContentApi.boxes
- ContentFacadeImpl.getContentBoxes  (via ContentFacade)
  - ContentServiceImpl.listByType  (via ContentService)  (depth limit)
  - ContentFacadeImpl.convertContentToReadableContentBox  (depth limit)
### GET /api/v1/content/boxes/{code} -> ContentApi.getBoxByCode
- ContentFacadeImpl.getContentBox  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (depth limit)
  - ContentFacadeImpl.findAppropriateContentDescription  (depth limit)
  - ContentFacadeImpl.contentDescription  (depth limit)
  - ContentFacadeImpl.fixContentDescription
  - ContentServiceImpl.getByCode  (via ContentService)  (depth limit)
### DELETE /api/v1/content/folder -> ContentApi.addFolder
- (no project calls)
### GET /api/v1/content/images -> ContentApi.images
- ContentFacadeImpl.getContentFolder  (via ContentFacade)
  - ContentServiceImpl.getContentFilesNames  (via ContentService)  (depth limit)
  - ContentFacadeImpl.convertToContentImage  (depth limit)
  - ServiceException.getMessage
### GET /api/v1/content/images/download -> ContentAdministrationApi.download
- (no project calls)
### GET /api/v1/content/pages/name/{name} -> ContentApi.pageByName
- ContentFacadeImpl.getContentPageByName  (via ContentFacade)
  - ContentServiceImpl.getBySeUrl  (via ContentService)  (depth limit)
  - ContentFacadeImpl.contentDescriptionToReadableContent  (depth limit)
### GET /api/v1/content/pages/{code} -> ContentApi.page
- ContentFacadeImpl.getContentPage  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentToReadableContentPage  (depth limit)
  - ServiceException.getMessage
### GET /api/v1/content/summary -> ContentApi.pagesSummary
- (no project calls)
### GET /api/v1/country -> ReferencesApi.getCountry
- StoreFacadeImpl.getByCode  (via StoreFacade)  (see above)
- CountryFacadeImpl.getListCountryZones  (via CountryFacade)
  - CountryFacadeImpl.getListOfCountryZones  (depth limit)
  - CountryFacadeImpl.convertToReadableCountry  (depth limit)
### GET /api/v1/currency -> ReferencesApi.getCurrency
- CurrencyFacadeImpl.getList  (via CurrencyFacade)
  - SalesManagerEntityServiceImpl.list  (via SalesManagerEntityService)  (depth limit)
### POST /api/v1/customer/login -> AuthenticateCustomerApi.authenticate
- EXT AuthenticationManager.authenticate( new UsernamePasswordAuthenticationToken( authenticationRequest.getUse)
- EXT UserDetailsService.loadUserByUsername(authenticationRequest.getUsername())
- JWTTokenUtil.generateToken
  - JWTTokenUtil.doGenerateToken  (depth limit)
  - JWTTokenUtil.generateAudience
### POST /api/v1/customer/password/reset/request -> ResetCustomerPasswordApi.passwordResetRequest
- customer.CustomerFacadeImpl.requestPasswordReset  (via v1.CustomerFacade)
  - CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
  - DateUtil.addDaysToCurrentDate
  - CustomerServiceImpl.saveOrUpdate  (via CustomerService)  (see above)
  - FilePathUtils.buildBaseUrl  (depth limit)
  - customer.CustomerFacadeImpl.resetPasswordRequest  @Async  (depth limit)
  - LanguageServiceImpl.toLocale  (via LanguageService)  (see above)
### POST /api/v1/customer/register -> AuthenticateCustomerApi.register
- facade.CustomerFacadeImpl.checkIfUserExists  (via facade.CustomerFacade)  (see above)
- facade.CustomerFacadeImpl.registerCustomer  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.userExist  (depth limit)
  - facade.CustomerFacadeImpl.getCustomerModel  (depth limit)
  - CustomerServiceImpl.saveOrUpdate  (via CustomerService)  (see above)
- EXT AuthenticationManager.authenticate( new UsernamePasswordAuthenticationToken( customer.getUserName(), cust)
- EXT UserDetailsService.loadUserByUsername(customer.getUserName())
- JWTTokenUtil.generateToken  (see above)
### POST /api/v1/customer/{store}/password/{token} -> ResetCustomerPasswordApi.changePassword
- customer.CustomerFacadeImpl.resetPassword  (via v1.CustomerFacade)
  - customer.CustomerFacadeImpl.verifyCustomerLink  (depth limit)
  - EXT PasswordEncoder.encode(password)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### GET /api/v1/customer/{store}/reset/{token} -> ResetCustomerPasswordApi.passwordResetVerify
- customer.CustomerFacadeImpl.verifyPasswordRequestToken  (via v1.CustomerFacade)
  - customer.CustomerFacadeImpl.verifyCustomerLink  (see above)
### POST /api/v1/customers/{id}/cart -> ShoppingCartApi.addToCart
- (no project calls)
### GET /api/v1/customers/{id}/reviews -> CustomerReviewApi.getAll
- facade.CustomerFacadeImpl.getAllCustomerReviewsByReviewed  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getCustomerById  (depth limit)
  - CustomerReviewServiceImpl.getByReviewedCustomer  (via CustomerReviewService)  (depth limit)
  - facade.CustomerFacadeImpl.convertCustomerReviewToReadableCustomerReview  (depth limit)
### GET /api/v1/languages -> ReferencesApi.getLanguages
- LanguageFacadeImpl.getLanguages  (via LanguageFacade)
  - LanguageServiceImpl.getLanguages  (via LanguageService)  (depth limit)
### GET /api/v1/manufacturer/{id} -> ProductManufacturerApi.get
- ManufacturerFacadeImpl.getManufacturer  (via ManufacturerFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - ReadableManufacturerPopulator.populate  (depth limit)
### GET /api/v1/manufacturers -> ProductManufacturerApi.list
- ManufacturerFacadeImpl.getAllManufacturers  (via ManufacturerFacade)
  - ManufacturerServiceImpl.count  (via ManufacturerService)  (depth limit)
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)  (depth limit)
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)  (depth limit)
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)  (depth limit)
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)  (depth limit)
  - ReadableManufacturerPopulator.populate  (see above)
### GET /api/v1/measures -> ReferencesApi.measures
- (no project calls)
### POST /api/v1/newsletter -> CustomerNewsletterApi.create
- facade.CustomerFacadeImpl.optinCustomer  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getOptinByCode  (depth limit)
  - facade.CustomerFacadeImpl.getCustomerOptinByEmailAddress  (depth limit)
  - facade.CustomerFacadeImpl.saveCustomerOption  (depth limit)
### DELETE /api/v1/newsletter/{email} -> CustomerNewsletterApi.delete
- (no project calls)
### PUT /api/v1/newsletter/{email} -> CustomerNewsletterApi.update
- (no project calls)
### POST /api/v1/private/catalog -> CatalogApi.createCatalog
- CatalogFacadeImpl.saveCatalog  (via CatalogFacade)
  - PersistableCatalogMapper.convert  (depth limit)
  - CatalogFacadeImpl.uniqueCatalog  (depth limit)
  - CatalogServiceImpl.saveOrUpdate  (via CatalogService)  (depth limit)
  - CatalogServiceImpl.getByCode  (via CatalogService)  (depth limit)
  - ReadableCatalogMapper.convert  (depth limit)
### GET /api/v1/private/catalog/unique -> CatalogApi.exists
- CatalogFacadeImpl.uniqueCatalog  (via CatalogFacade)  (see above)
### POST /api/v1/private/catalog/{id} -> CatalogApi.addCatalogEntry
- CatalogFacadeImpl.getCatalog  (via CatalogFacade)
  - CatalogServiceImpl.getById  (via CatalogService)  (depth limit)
  - ReadableCatalogMapper.convert  (see above)
- CatalogFacadeImpl.addCatalogEntry  (via CatalogFacade)
  - CatalogServiceImpl.getByCode  (via CatalogService)  (see above)
  - Mapper.convert  (interface, 42 implementations: PersistableCatalogCategoryEntryMapper, PersistableCatalogMapper, PersistableInventoryMapper, PersistableOptinMapper, PersistableProductAttributeMapper, PersistableProductAvailabilityMapper, ...)
  - CatalogEntryServiceImpl.add  (via CatalogEntryService)  (depth limit)
  - ReadableCatalogCategoryEntryMapper.convert  (depth limit)
### DELETE /api/v1/private/catalog/{id} -> CatalogApi.deleteCatalog
- CatalogFacadeImpl.deleteCatalog  (via CatalogFacade)
  - CatalogServiceImpl.getById  (via CatalogService)  (see above)
  - CatalogServiceImpl.delete  (via CatalogService)  (depth limit)
### GET /api/v1/private/catalog/{id} -> CatalogApi.getCatalog
- CatalogFacadeImpl.getCatalog  (via CatalogFacade)  (see above)
### PATCH /api/v1/private/catalog/{id} -> CatalogApi.updateCatalog
- CatalogFacadeImpl.updateCatalog  (via CatalogFacade)
  - CatalogServiceImpl.getById  (via CatalogService)  (see above)
  - CatalogServiceImpl.saveOrUpdate  (via CatalogService)  (see above)
### GET /api/v1/private/catalog/{id}/entry -> CatalogApi.getCatalogEntry
- CatalogFacadeImpl.listCatalogEntry  (via CatalogFacade)
  - CatalogServiceImpl.getById  (via CatalogService)  (see above)
  - CatalogEntryServiceImpl.list  (via CatalogEntryService)  (depth limit)
  - ReadableCatalogCategoryEntryMapper.convert  (see above)
  - ReadableEntityUtil.createReadableList  (depth limit)
- CatalogApi.catalogEntryFilter
### DELETE /api/v1/private/catalog/{id}/entry/{entryId} -> CatalogApi.removeCatalogEntry
- CatalogFacadeImpl.removeCatalogEntry  (via CatalogFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/catalogs -> CatalogApi.getCatalogs
- CatalogFacadeImpl.getListCatalogs  (via CatalogFacade)
  - CatalogServiceImpl.getCatalogs  (via CatalogService)  (depth limit)
  - ReadableCatalogMapper.convert  (see above)
  - ReadableEntityUtil.createReadableList  (see above)
### POST /api/v1/private/category -> CategoryApi.create
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)
  - UserFacadeImpl.findByUserName  (depth limit)
  - LanguageServiceImpl.defaultLanguage  (via LanguageService)  (depth limit)
- CategoryFacadeImpl.saveCategory  (via CategoryFacade)
  - CategoryFacadeImpl.populateCategory  (depth limit)
  - CategoryFacadeImpl.saveCategory  (depth limit)
### GET /api/v1/private/category/unique -> CategoryApi.exists
- CategoryFacadeImpl.existByCode  (via CategoryFacade)
  - CategoryServiceImpl.getByCode  (via CategoryService)  (depth limit)
### DELETE /api/v1/private/category/{id} -> CategoryApi.delete
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- CategoryFacadeImpl.deleteCategory  (via CategoryFacade)
  - CategoryFacadeImpl.getOne  (depth limit)
  - CategoryFacadeImpl.deleteCategory  (depth limit)
### PUT /api/v1/private/category/{id} -> CategoryApi.update
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- CategoryFacadeImpl.saveCategory  (via CategoryFacade)  (see above)
### PUT /api/v1/private/category/{id}/move/{parent} -> CategoryApi.move
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- CategoryFacadeImpl.move  (via CategoryFacade)
  - CategoryServiceImpl.getById  (via CategoryService)  (see above)
  - CategoryServiceImpl.addChild  (via CategoryService)  (depth limit)
  - AuditSection.setModifiedBy
### PATCH /api/v1/private/category/{id}/visible -> CategoryApi.updateVisible
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- CategoryFacadeImpl.setVisible  (via CategoryFacade)
  - CategoryFacadeImpl.getById  (see above)
  - CategoryServiceImpl.saveOrUpdate  (via CategoryService)  (depth limit)
### POST /api/v1/private/configurations/payment -> ConfigurationsApi.create
- (no project calls)
### GET /api/v1/private/configurations/payment -> ConfigurationsApi.listPaymentConfigurations
- (no project calls)
### GET /api/v1/private/configurations/shipping -> ConfigurationsApi.listShippingConfigurations
- (no project calls)
### DELETE /api/v1/private/content -> ContentApi.deleteFile
- ContentFacadeImpl.delete  (via ContentFacade)
  - ContentServiceImpl.removeFile  (via ContentService)  (depth limit)
### GET /api/v1/private/content/any/{code} -> ContentApi.content
- ContentFacadeImpl.getContent  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentToReadableContentFull  (depth limit)
### POST /api/v1/private/content/box -> ContentApi.createBox
- ContentFacadeImpl.saveContentBox  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentBoxToContent  (depth limit)
  - ContentServiceImpl.saveOrUpdate  (via ContentService)  (depth limit)
### GET /api/v1/private/content/box/{code}/exists -> ContentApi.boxExists
- ContentFacadeImpl.codeExist  (via ContentFacade)
  - ContentServiceImpl.exists  (via ContentService)  (depth limit)
### DELETE /api/v1/private/content/box/{id} -> ContentApi.deleteBox
- ContentFacadeImpl.delete  (via ContentFacade)
  - ContentServiceImpl.getById  (via ContentService)  (depth limit)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
  - ServiceException.getMessage
### PUT /api/v1/private/content/box/{id} -> ContentApi.updateBox
- ContentFacadeImpl.updateContentBox  (via ContentFacade)
  - ContentServiceImpl.getById  (via ContentService)  (depth limit)
  - ContentFacadeImpl.convertContentBoxToContent  (see above)
  - ContentServiceImpl.saveOrUpdate  (via ContentService)  (see above)
### GET /api/v1/private/content/boxes/{code} -> ContentApi.manageBoxByCode
- ContentFacadeImpl.getContentBox  (via ContentFacade)  (see above)
### GET /api/v1/private/content/folder -> ContentAdministrationApi.folder
- ContentAdministrationApi.decodeContentPath
- ContentFacadeImpl.getContentFolder  (via ContentFacade)  (see above)
### POST /api/v1/private/content/images/add -> ContentAdministrationApi.upload
- FileNameUtils.validFileName
- ContentAdministrationApi.FileStatus.setError("Invalid filename")
- ContentAdministrationApi.FileStatus.setSuccess(false)
- ContentFacadeImpl.addContentFile  (via ContentFacade)
  - ContentFacadeImpl.getFileContentType
  - ContentServiceImpl.addContentFile  (via ContentService)  (depth limit)
### DELETE /api/v1/private/content/images/remove -> ContentAdministrationApi.remove
- ContentFacadeImpl.delete  (via ContentFacade)  (see above)
- ContentAdministrationApi.FileStatus.setSuccess(false)
### POST /api/v1/private/content/images/rename -> ContentAdministrationApi.rename
- ContentFacadeImpl.renameFile  (via ContentFacade)
  - ContentServiceImpl.renameFile  (via ContentService)  (depth limit)
  - ServiceException.getMessage
- ContentAdministrationApi.FileStatus.setSuccess(false)
### GET /api/v1/private/content/list -> ContentAdministrationApi.list
- ContentAdministrationApi.decodeContentPath
- ContentFacadeImpl.getContentFolder  (via ContentFacade)  (see above)
- ContentAdministrationApi.convertToImageFile
  - ContentAdministrationApi.ImageFile.setDir(false)
  - ImageFilePath.buildStaticImageUtils  (interface, 2 implementations)
  - ContentAdministrationApi.ImageFile.setPath("image.png")
  - ContentAdministrationApi.ImageFile.setSize(null)
### POST /api/v1/private/content/page -> ContentApi.createPage
- ContentFacadeImpl.saveContentPage  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentPageToContent  (depth limit)
  - ContentServiceImpl.saveOrUpdate  (via ContentService)  (see above)
### GET /api/v1/private/content/page/{code}/exists -> ContentApi.pageExists
- ContentFacadeImpl.codeExist  (via ContentFacade)  (see above)
### DELETE /api/v1/private/content/page/{id} -> ContentApi.deletePage
- ContentFacadeImpl.delete  (via ContentFacade)  (see above)
### PUT /api/v1/private/content/page/{id} -> ContentApi.updatePage
- ContentFacadeImpl.updateContentPage  (via ContentFacade)
  - ContentServiceImpl.getById  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentPageToContent  (see above)
  - ContentServiceImpl.saveOrUpdate  (via ContentService)  (see above)
### GET /api/v1/private/content/pages -> ContentApi.pages
- ContentFacadeImpl.getContentPages  (via ContentFacade)
  - ContentServiceImpl.listByType  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentToReadableContentBox  (see above)
### DELETE /api/v1/private/content/{id} -> ContentApi.deleteContent
- ContentFacadeImpl.delete  (via ContentFacade)  (see above)
### PUT /api/v1/private/content/{id} -> ContentApi.updatePage
- (no project calls)
### GET /api/v1/private/contents/any -> ContentApi.contents
- ContentFacadeImpl.getContents  (via ContentFacade)
  - ContentServiceImpl.listByType  (via ContentService)  (depth limit)
  - ContentFacadeImpl.convertContentToReadableContentEntity  (depth limit)
### POST /api/v1/private/customer -> CustomerApi.create
- facade.CustomerFacadeImpl.create  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.userExist  (see above)
  - facade.CustomerFacadeImpl.convertPersistableCustomerToCustomer  (depth limit)
  - facade.CustomerFacadeImpl.setCustomerModelDefaultProperties  (depth limit)
  - facade.CustomerFacadeImpl.saveCustomer  (depth limit)
  - facade.CustomerFacadeImpl.notifyNewCustomer  @Async  (depth limit)
  - facade.CustomerFacadeImpl.convertCustomerToReadableCustomer  (depth limit)
### GET /api/v1/private/customer/profile -> CustomerApi.getAuthUser
- facade.CustomerFacadeImpl.getCustomerByNick  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getByNick  (depth limit)
  - facade.CustomerFacadeImpl.convertCustomerToReadableCustomer  (see above)
### DELETE /api/v1/private/customer/{id} -> CustomerApi.delete
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- facade.CustomerFacadeImpl.deleteById  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getCustomerById  (see above)
  - facade.CustomerFacadeImpl.delete  (see above)
### GET /api/v1/private/customer/{id} -> CustomerApi.get
- facade.CustomerFacadeImpl.getCustomerById  (via facade.CustomerFacade)  (see above)
### PUT /api/v1/private/customer/{id} -> CustomerApi.update
- facade.CustomerFacadeImpl.update  (via facade.CustomerFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - CustomerPopulator.populate  (see above)
  - facade.CustomerFacadeImpl.saveCustomer  (see above)
### PATCH /api/v1/private/customer/{id}/address -> CustomerApi.updateAddress
- facade.CustomerFacadeImpl.updateAddress  (via facade.CustomerFacade)  (see above)
### GET /api/v1/private/customers -> CustomerApi.list
- CustomerApi.createCustomerCriteria
- facade.CustomerFacadeImpl.getListByStore  (via facade.CustomerFacade)
  - CustomerServiceImpl.getListByStore  (via CustomerService)  (depth limit)
  - facade.CustomerFacadeImpl.convertCustomerListToReadableCustomerList  (depth limit)
### POST /api/v1/private/customers/{id}/reviews -> CustomerReviewApi.create
- facade.CustomerFacadeImpl.createCustomerReview  (via facade.CustomerFacade)
  - CustomerReviewServiceImpl.getByReviewerAndReviewed  (via CustomerReviewService)  (depth limit)
  - facade.CustomerFacadeImpl.saveOrUpdateCustomerReview  (depth limit)
### DELETE /api/v1/private/customers/{id}/reviews/{reviewId} -> CustomerReviewApi.delete
- facade.CustomerFacadeImpl.deleteCustomerReview  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getCustomerReviewById  (depth limit)
  - facade.CustomerFacadeImpl.deleteCustomerReview  (depth limit)
### PUT /api/v1/private/customers/{id}/reviews/{reviewid} -> CustomerReviewApi.update
- facade.CustomerFacadeImpl.updateCustomerReview  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getCustomerReviewById  (see above)
### POST /api/v1/private/file -> ContentApi.upload
- ContentFacadeImpl.addContentFile  (via ContentFacade)  (see above)
### POST /api/v1/private/files -> ContentApi.uploadMultipleFiles
- ContentFacadeImpl.addContentFile  (via ContentFacade)  (see above)
### POST /api/v1/private/login -> AuthenticateUserApi.authenticate
- EXT AuthenticationManager.authenticate( new UsernamePasswordAuthenticationToken( authenticationRequest.getUse)
- EXT UserDetailsService.loadUserByUsername(authenticationRequest.getUsername())
- JWTTokenUtil.generateToken  (see above)
### POST /api/v1/private/manufacturer -> ProductManufacturerApi.create
- ManufacturerFacadeImpl.saveOrUpdateManufacturer  (via ManufacturerFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - PersistableManufacturerPopulator.populate  (depth limit)
  - ManufacturerServiceImpl.saveOrUpdate  (via ManufacturerService)  (depth limit)
### GET /api/v1/private/manufacturer/unique -> ProductManufacturerApi.exists
- ManufacturerFacadeImpl.manufacturerExist  (via ManufacturerFacade)
  - ManufacturerServiceImpl.getByCode  (via ManufacturerService)  (depth limit)
### DELETE /api/v1/private/manufacturer/{id} -> ProductManufacturerApi.delete
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ManufacturerFacadeImpl.deleteManufacturer  (via ManufacturerFacade)
  - ManufacturerServiceImpl.delete  (via ManufacturerService)  (depth limit)
### PUT /api/v1/private/manufacturer/{id} -> ProductManufacturerApi.update
- ManufacturerFacadeImpl.saveOrUpdateManufacturer  (via ManufacturerFacade)  (see above)
### GET /api/v1/private/manufacturers -> ProductManufacturerApi.listByStore
- ManufacturerFacadeImpl.listByStore  (via ManufacturerFacade)
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)  (see above)
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)  (see above)
  - ReadableManufacturerPopulator.populate  (see above)
### GET /api/v1/private/marketplace/{store} -> MarketPlaceApi.marketPlace
- LanguageUtils.getServiceLanguage
  - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (depth limit)
  - LanguageServiceImpl.defaultLanguage  (via LanguageService)  (see above)
- MarketPlaceFacadeImpl.get  (via MarketPlaceFacade)
  - StoreFacadeImpl.getByCode  (via StoreFacade)  (depth limit)
  - MarketPlaceFacadeImpl.createReadableMarketPlace  (depth limit)
### GET /api/v1/private/merchant/{code}/children -> MerchantStoreApi.children
- MerchantStoreApi.getUserFromRequest
- MerchantStoreApi.validateUserPermission
  - UserFacadeImpl.authorizedStore  (via UserFacade)  (depth limit)
- StoreFacadeImpl.getChildStores  (via StoreFacade)
  - StoreFacadeImpl.getByCode  (depth limit)
  - MerchantStoreServiceImpl.listChildren  (via MerchantStoreService)  (depth limit)
  - StoreFacadeImpl.convertMerchantStoreToReadableMerchantStore  (depth limit)
### GET /api/v1/private/merchant/{code}/stores -> MerchantStoreApi.list
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- StoreFacadeImpl.getChildStores  (via StoreFacade)  (see above)
### POST /api/v1/private/modules/payment -> PaymentApi.configure
- PaymentServiceImpl.getPaymentMethods  (via PaymentService)
  - ModuleConfigurationServiceImpl.getIntegrationModules  (via ModuleConfigurationService)  (depth limit)
- PaymentServiceImpl.getPaymentModulesConfigured  (via PaymentService)  (see above)
- PaymentServiceImpl.savePaymentModuleConfiguration  (via PaymentService)
  - PaymentModule.validateModuleConfiguration  (interface, 7 implementations: BeanStreamPayment, BraintreePayment, MoneyOrderPayment, PayPalExpressCheckoutPayment, PayPalRestPayment, Stripe3Payment, ...)
  - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (depth limit)
  - EncryptionImpl.decrypt  (via Encryption)  (depth limit)
  - ConfigurationModulesLoader.loadIntegrationConfigurations  (depth limit)
  - MerchantConfiguration.setKey(Constants.PAYMENT_MODULES)
  - ConfigurationModulesLoader.toJSONString  (depth limit)
  - EncryptionImpl.encrypt  (via Encryption)  (depth limit)
  - MerchantConfigurationServiceImpl.saveOrUpdate  (via MerchantConfigurationService)  (depth limit)
### GET /api/v1/private/modules/payment -> PaymentApi.paymentModules
- PaymentServiceImpl.getPaymentMethods  (via PaymentService)  (see above)
- PaymentServiceImpl.getPaymentModulesConfigured  (via PaymentService)  (see above)
- PaymentApi.integrationModule
  - IntegrationModuleSummaryEntity.setConfigured(true)
  - IntegrationModuleEntity.setActive(true)
### GET /api/v1/private/modules/payment/{code} -> PaymentApi.paymentModule
- PaymentServiceImpl.getPaymentMethodByCode  (via PaymentService)  (see above)
- IntegrationModuleEntity.setActive(false)
- IntegrationModuleConfiguration.setDefaultSelected(false)
- PaymentServiceImpl.getPaymentConfiguration  (via PaymentService)
  - PaymentServiceImpl.getPaymentModulesConfigured  (see above)
### POST /api/v1/private/modules/shipping -> ShippingConfigurationApi.configure
- ShippingServiceImpl.getShippingMethods  (via ShippingService)
  - ModuleConfigurationServiceImpl.getIntegrationModules  (via ModuleConfigurationService)  (see above)
- ShippingServiceImpl.getShippingModulesConfigured  (via ShippingService)
  - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
  - EncryptionImpl.decrypt  (via Encryption)  (see above)
  - ConfigurationModulesLoader.loadIntegrationConfigurations  (see above)
- ShippingServiceImpl.saveShippingQuoteModuleConfiguration  (via ShippingService)
  - ShippingQuoteModule.validateModuleConfiguration  (interface, 6 implementations: CustomShippingQuoteRules, CustomWeightBasedShippingQuote, PriceByDistanceShippingQuoteRules, StorePickupShippingQuote, UPSShippingQuote, USPSShippingQuote)
  - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
  - EncryptionImpl.decrypt  (via Encryption)  (see above)
  - ConfigurationModulesLoader.loadIntegrationConfigurations  (see above)
  - ConfigurationModulesLoader.toJSONString  (see above)
  - EncryptionImpl.encrypt  (via Encryption)  (see above)
  - MerchantConfigurationServiceImpl.saveOrUpdate  (via MerchantConfigurationService)  (see above)
### GET /api/v1/private/modules/shipping -> ShippingConfigurationApi.shippingModules
- ShippingServiceImpl.getShippingMethods  (via ShippingService)  (see above)
- ShippingServiceImpl.getShippingModulesConfigured  (via ShippingService)  (see above)
- ShippingConfigurationApi.integrationModule
  - IntegrationModuleSummaryEntity.setConfigured(true)
  - IntegrationModuleEntity.setActive(true)
### GET /api/v1/private/modules/shipping/{code} -> ShippingConfigurationApi.shippingModule
- ShippingServiceImpl.getShippingMethods  (via ShippingService)  (see above)
- ShippingServiceImpl.getShippingConfiguration  (via ShippingService)
  - ShippingServiceImpl.getShippingModulesConfigured  (see above)
### POST /api/v1/private/optin -> OptinApi.create
- OptinFacadeImpl.create  (via OptinFacade)
  - PersistableOptinMapper.convert  (depth limit)
  - OptinFacadeImpl.createOptin  (depth limit)
  - ReadableOptinMapper.convert  (depth limit)
### GET /api/v1/private/orders -> OrderApi.list
- AuthorizationUtils.authenticatedUser
  - UserFacadeImpl.authenticatedUser  (via UserFacade)
- AuthorizationUtils.authorizeUser
  - UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
  - UserFacadeImpl.userInRoles  (via UserFacade)
  - UserFacadeImpl.authorizedStore  (via UserFacade)  (see above)
- facade.OrderFacadeImpl.getReadableOrderList  (via facade.OrderFacade)
  - Criteria.setLegacyPagination(false)
  - OrderServiceImpl.getOrders  (via OrderService)  (depth limit)
  - ReadableList.setRecordsTotal(0)
  - ReadableOrderPopulator.populate  (see above)
### GET /api/v1/private/orders/customers/{id} -> OrderApi.list
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ReadableCustomerPopulator.populate  (see above)
- facade.OrderFacadeImpl.getReadableOrderList  (via facade.OrderFacade)  (see above)
### GET /api/v1/private/orders/payment/capturable -> OrderPaymentApi.listCapturableOrders
- facade.OrderFacadeImpl.getCapturableOrderList  (via facade.OrderFacade)
  - OrderServiceImpl.getCapturableOrders  (via OrderService)  (depth limit)
  - LocaleUtils.getLocale  (see above)
  - ReadableList.setRecordsTotal(0)
  - ReadableOrderPopulator.populate  (see above)
### GET /api/v1/private/orders/{id} -> OrderApi.get
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.getReadableOrder  (via facade.OrderFacade)  (see above)
### POST /api/v1/private/orders/{id}/authorize -> OrderPaymentApi.authorizePayment
- (no project calls)
### POST /api/v1/private/orders/{id}/capture -> OrderPaymentApi.capturePayment
- (no project calls)
### PATCH /api/v1/private/orders/{id}/customer -> OrderApi.updateOrderCustomer
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.updateOrderCustomre  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - facade.OrderFacadeImpl.convertBilling  (depth limit)
  - facade.OrderFacadeImpl.convertDelivery  (depth limit)
  - OrderServiceImpl.saveOrUpdate  (via OrderService)  (depth limit)
### POST /api/v1/private/orders/{id}/history -> OrderStatusHistoryApi.create
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.createOrderStatus  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - DateUtil.getDate
  - OrderServiceImpl.addOrderStatusHistory  (via OrderService)  (depth limit)
### GET /api/v1/private/orders/{id}/history -> OrderStatusHistoryApi.list
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.getReadableOrderHistory  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - facade.OrderFacadeImpl.mapToReadbleOrderStatusHistory  (depth limit)
### GET /api/v1/private/orders/{id}/payment/nextTransaction -> OrderPaymentApi.nextTransaction
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.nextTransaction  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - TransactionServiceImpl.lastTransaction  (via TransactionService)  (depth limit)
### GET /api/v1/private/orders/{id}/payment/transactions -> OrderPaymentApi.listTransactions
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.listTransactions  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - TransactionServiceImpl.listTransactions  (via TransactionService)  (depth limit)
  - ReadableTransactionPopulator.populate  (see above)
### POST /api/v1/private/orders/{id}/refund -> OrderPaymentApi.refundPayment
- (no project calls)
### PUT /api/v1/private/orders/{id}/status -> OrderApi.updateOrderStatus
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- OrderServiceImpl.getOrder  (via OrderService)  (see above)
- facade.OrderFacadeImpl.updateOrderStatus  (via facade.OrderFacade)
  - LabelUtils.getMessage  (see above)
  - LocaleUtils.getLocale  (depth limit)
  - orderstatus.OrderStatusHistory.setCustomerNotified(0)
  - OrderServiceImpl.addOrderStatusHistory  (via OrderService)  (see above)
  - ServiceException.printStackTrace
### POST /api/v1/private/product -> ProductApi.create
- ProductCommonFacadeImpl.saveProduct  (via ProductCommonFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - PersistableProductMapper.merge  (depth limit)
  - ProductServiceImpl.saveProduct  (via ProductService)  (depth limit)
### GET /api/v1/private/product/groups -> ProductGroupApi.list
- ProductItemsFacadeImpl.listProductGroups  (via ProductItemsFacade)
  - ProductRelationshipServiceImpl.getGroups  (via ProductRelationshipService)  (depth limit)
### DELETE /api/v1/private/product/image/{id} -> ProductImageApi.deleteImage
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/inventory -> ProductInventoryApi.getByProductId
- ProductInventoryFacadeImpl.get  (via ProductInventoryFacade)
  - ProductAvailabilityServiceImpl.listByProduct  (via ProductAvailabilityService)  (depth limit)
  - ReadableInventoryMapper.convert  (depth limit)
  - ReadableEntityUtil.createReadableList  (see above)
### POST /api/v1/private/product/option -> ProductAttributeOptionApi.createOption
- ProductOptionFacadeImpl.saveOption  (via ProductOptionFacade)
  - ProductOptionServiceImpl.getById  (via ProductOptionService)  (depth limit)
  - PersistableProductOptionMapper.merge  (depth limit)
  - ProductOptionServiceImpl.saveOrUpdate  (via ProductOptionService)  (depth limit)
  - ReadableProductOptionMapper.convert  (depth limit)
### GET /api/v1/private/product/option/unique -> ProductAttributeOptionApi.optionExists
- ProductOptionFacadeImpl.optionExists  (via ProductOptionFacade)
  - ProductOptionServiceImpl.getByCode  (via ProductOptionService)  (depth limit)
### POST /api/v1/private/product/option/value -> ProductAttributeOptionApi.createOptionValue
- ProductOptionFacadeImpl.saveOptionValue  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (depth limit)
  - PersistableProductOptionValueMapper.merge  (depth limit)
  - ProductOptionValueServiceImpl.saveOrUpdate  (via ProductOptionValueService)  (depth limit)
  - ReadableProductOptionValueMapper.merge  (depth limit)
### GET /api/v1/private/product/option/value/unique -> ProductAttributeOptionApi.optionValueExists
- ProductOptionFacadeImpl.optionValueExists  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getByCode  (via ProductOptionValueService)  (depth limit)
### DELETE /api/v1/private/product/option/value/{id} -> ProductAttributeOptionApi.deleteOptionValue
- ProductOptionFacadeImpl.deleteOptionValue  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/option/value/{id} -> ProductAttributeOptionApi.getOptionValue
- ProductOptionFacadeImpl.getOptionValue  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
  - ReadableProductOptionValueMapper.convert  (depth limit)
### PUT /api/v1/private/product/option/value/{id} -> ProductAttributeOptionApi.updateOptionValue
- ProductOptionFacadeImpl.saveOptionValue  (via ProductOptionFacade)  (see above)
### POST /api/v1/private/product/option/value/{id}/image -> ProductAttributeOptionApi.addOptionValueImage
- ProductOptionFacadeImpl.addOptionValueImage  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
  - ContentServiceImpl.addOptionImage  (via ContentService)  (depth limit)
  - ProductOptionValueServiceImpl.saveOrUpdate  (via ProductOptionValueService)  (see above)
### DELETE /api/v1/private/product/option/value/{id}/image -> ProductAttributeOptionApi.removeOptionValueImage
- ProductOptionFacadeImpl.removeOptionValueImage  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
  - ContentServiceImpl.removeFile  (via ContentService)  (see above)
  - attribute.ProductOptionValue.setProductOptionValueImage(null)
  - ProductOptionValueServiceImpl.saveOrUpdate  (via ProductOptionValueService)  (see above)
### GET /api/v1/private/product/option/{id} -> ProductAttributeOptionApi.getOption
- ProductOptionFacadeImpl.getOption  (via ProductOptionFacade)
  - ProductOptionServiceImpl.getById  (via ProductOptionService)  (see above)
  - ReadableProductOptionMapper.convert  (see above)
### DELETE /api/v1/private/product/option/{optionId} -> ProductAttributeOptionApi.deleteOption
- ProductOptionFacadeImpl.deleteOption  (via ProductOptionFacade)
  - ProductOptionServiceImpl.getById  (via ProductOptionService)  (see above)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PUT /api/v1/private/product/option/{optionId} -> ProductAttributeOptionApi.updateOption
- ProductOptionFacadeImpl.saveOption  (via ProductOptionFacade)  (see above)
### GET /api/v1/private/product/options -> ProductAttributeOptionApi.options
- ProductOptionFacadeImpl.options  (via ProductOptionFacade)
  - ProductOptionServiceImpl.getByMerchant  (via ProductOptionService)  (depth limit)
  - ReadableProductOptionMapper.convert  (see above)
### GET /api/v1/private/product/options/values -> ProductAttributeOptionApi.optionsValues
- ProductOptionFacadeImpl.optionValues  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getByMerchant  (via ProductOptionValueService)  (depth limit)
  - ReadableProductOptionValueMapper.convert  (see above)
### POST /api/v1/private/product/property/set -> ProductPropertySetApi.create
- ProductOptionSetFacadeImpl.create  (via ProductOptionSetFacade)
  - ProductOptionSetFacadeImpl.exists  (depth limit)
  - PersistableProductOptionSetMapper.convert  (depth limit)
  - SalesManagerEntityService.create  (interface, 6 implementations: CategoryServiceImpl, CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl, TransactionServiceImpl)
### GET /api/v1/private/product/property/set -> ProductPropertySetApi.list
- ProductOptionSetFacadeImpl.list  (via ProductOptionSetFacade)
  - ProductTypeFacadeImpl.get  (via ProductTypeFacade)  (depth limit)
  - ProductOptionSetServiceImpl.getByProductType  (via ProductOptionSetService)  (depth limit)
  - ProductOptionSetFacadeImpl.convert  (depth limit)
- ProductOptionSetFacadeImpl.list  (via ProductOptionSetFacade)
  - ProductOptionSetServiceImpl.listByStore  (via ProductOptionSetService)  (depth limit)
  - ProductOptionSetFacadeImpl.convert  (see above)
### GET /api/v1/private/product/property/set/unique -> ProductPropertySetApi.exists
- ProductOptionSetFacadeImpl.exists  (via ProductOptionSetFacade)  (see above)
### DELETE /api/v1/private/product/property/set/{id} -> ProductPropertySetApi.delete
- ProductOptionSetFacadeImpl.delete  (via ProductOptionSetFacade)
  - ProductOptionSetServiceImpl.getById  (via ProductOptionSetService)  (depth limit)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/property/set/{id} -> ProductPropertySetApi.get
- ProductOptionSetFacadeImpl.get  (via ProductOptionSetFacade)
  - ProductOptionSetServiceImpl.getById  (via ProductOptionSetService)  (see above)
  - ReadableProductOptionSetMapper.convert  (depth limit)
### PUT /api/v1/private/product/property/set/{id} -> ProductPropertySetApi.update
- ProductOptionSetFacadeImpl.update  (via ProductOptionSetFacade)
  - ProductOptionSetServiceImpl.getById  (via ProductOptionSetService)  (see above)
  - PersistableProductOptionSetMapper.convert  (see above)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### POST /api/v1/private/product/type -> ProductTypeApi.create
- ProductTypeFacadeImpl.save  (via ProductTypeFacade)
  - ProductTypeFacadeImpl.exists  (depth limit)
  - PersistableProductTypeMapper.convert  (depth limit)
  - ProductTypeServiceImpl.saveOrUpdate  (via ProductTypeService)  (depth limit)
### GET /api/v1/private/product/type/unique -> ProductTypeApi.exists
- ProductTypeFacadeImpl.exists  (via ProductTypeFacade)  (see above)
### DELETE /api/v1/private/product/type/{id} -> ProductTypeApi.delete
- ProductTypeFacadeImpl.delete  (via ProductTypeFacade)
  - ProductTypeServiceImpl.getById  (via ProductTypeService)  (depth limit)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/type/{id} -> ProductTypeApi.get
- ProductTypeFacadeImpl.get  (via ProductTypeFacade)
  - ProductTypeServiceImpl.getById  (via ProductTypeService)  (depth limit)
  - ProductTypeServiceImpl.getById  (via ProductTypeService)  (see above)
  - ReadableProductTypeMapper.convert  (depth limit)
### PUT /api/v1/private/product/type/{id} -> ProductTypeApi.update
- ProductTypeFacadeImpl.update  (via ProductTypeFacade)
  - ProductTypeServiceImpl.getById  (via ProductTypeService)  (see above)
  - PersistableProductTypeMapper.merge  (depth limit)
  - ProductTypeServiceImpl.saveOrUpdate  (via ProductTypeService)  (see above)
### GET /api/v1/private/product/types -> ProductTypeApi.list
- ProductTypeFacadeImpl.getByMerchant  (via ProductTypeFacade)
  - ProductTypeServiceImpl.getByMerchant  (via ProductTypeService)  (depth limit)
  - ReadableProductTypeMapper.convert  (see above)
### (142 more flows cut by budget; see the entry-point table)

## Data and integrations
- entity catalog.Catalog -> table `CATALOG` (repository: CatalogRepository, PageableCatalogRepository)
- entity CatalogCategoryEntry -> table `CATALOG_ENTRY` (repository: CatalogEntryRepository, PageableCatalogEntryRepository)
- entity category.Category -> table `CATEGORY` (repository: CategoryRepository, PageableCategoryRepository, PageableProductAttributeRepository)
- entity category.CategoryDescription -> table `CATEGORY_DESCRIPTION` (repository: CategoryDescriptionRepository)
- entity product.Product -> table `PRODUCT` (repository: ProductRepository)
- entity attribute.ProductAttribute -> table `PRODUCT_ATTRIBUTE` (repository: ProductAttributeRepository)
- entity ProductOption -> table `PRODUCT_OPTION` (repository: PageableProductOptionRepository, ProductOptionRepository)
- entity attribute.ProductOptionDescription -> table `PRODUCT_OPTION_DESC`
- entity ProductOptionSet -> table `PRODUCT_OPTION_SET` (repository: ProductOptionSetRepository)
- entity attribute.ProductOptionValue -> table `PRODUCT_OPTION_VALUE` (repository: PageableProductOptionValueRepository, ProductOptionValueRepository)
- entity attribute.ProductOptionValueDescription -> table `PRODUCT_OPTION_VALUE_DESCRIPTION`
- entity ProductAvailability -> table `PRODUCT_AVAILABILITY` (repository: PageableProductAvailabilityRepository, ProductAvailabilityRepository)
- entity description.ProductDescription -> table `PRODUCT_DESCRIPTION`
- entity DigitalProduct -> table `PRODUCT_DIGITAL` (repository: DigitalProductRepository)
- entity ProductImage -> table `PRODUCT_IMAGE` (repository: ProductImageRepository)
- entity ProductImageDescription -> table `PRODUCT_IMAGE_DESCRIPTION`
- entity manufacturer.Manufacturer -> table `MANUFACTURER` (repository: ManufacturerRepository, PageableManufacturerRepository)
- entity manufacturer.ManufacturerDescription -> table `MANUFACTURER_DESCRIPTION`
- entity price.ProductPrice -> table `PRODUCT_PRICE` (repository: ProductPriceRepository)
- entity price.ProductPriceDescription -> table `PRODUCT_PRICE_DESCRIPTION`
- entity ProductRelationship -> table `PRODUCT_RELATIONSHIP` (repository: ProductRelationshipRepository)
- entity ProductReview -> table `PRODUCT_REVIEW` (repository: ProductReviewRepository)
- entity ProductReviewDescription -> table `PRODUCT_REVIEW_DESCRIPTION`
- entity ProductType -> table `PRODUCT_TYPE` (repository: PageableProductTypeRepository, ProductTypeRepository)
- entity type.ProductTypeDescription -> table `PRODUCT_TYPE_DESCRIPTION`
- entity variant.ProductVariant -> table `PRODUCT_VARIANT` (repository: PageableProductVariantRepositoty, ProductVariantRepository)
- entity variant.ProductVariantGroup -> table `PRODUCT_VARIANT_GROUP` (repository: PageableProductVariantGroupRepository, ProductVariantGroupRepository)
- entity ProductVariantImage -> table `PRODUCT_VAR_IMAGE` (repository: ProductVariantImageRepository)
- entity ProductVariantImageDescription -> table `PRODUCT_VAR_IMAGE_DESCRIPTION`
- entity ProductVariation -> table `PRODUCT_VARIATION` (repository: PageableProductVariationRepository, ProductVariationRepository)
- entity content.Content -> table `CONTENT` (repository: ContentRepository)
- entity content.ContentDescription -> table `CONTENT_DESCRIPTION`
- entity customer.Customer -> table `CUSTOMER` (repository: CustomerRepository)
- entity attribute.CustomerAttribute -> table `CUSTOMER_ATTRIBUTE` (repository: CustomerAttributeRepository)
- entity attribute.CustomerOption -> table `CUSTOMER_OPTION` (repository: CustomerOptionRepository)
- entity attribute.CustomerOptionDescription -> table `CUSTOMER_OPTION_DESC`
- entity CustomerOptionSet -> table `CUSTOMER_OPTION_SET` (repository: CustomerOptionSetRepository)
- entity attribute.CustomerOptionValue -> table `CUSTOMER_OPTION_VALUE` (repository: CustomerOptionValueRepository)
- entity attribute.CustomerOptionValueDescription -> table `CUSTOMER_OPT_VAL_DESCRIPTION`
- entity AbstractUserConnectionWithCompositeKey -> table `USERCONNECTION`
- entity UserConnection -> table `UserConnection`
- entity CustomerReview -> table `CUSTOMER_REVIEW` (repository: CustomerReviewRepository)
- entity CustomerReviewDescription -> table `CUSTOMER_REVIEW_DESCRIPTION`
- entity MerchantStore -> table `MERCHANT_STORE` (repository: PageContentRepository, MerchantRepository, PageableMerchantRepository)
- entity order.Order -> table `ORDERS` (repository: OrderRepository)
- entity order.OrderTotal -> table `ORDER_TOTAL` (repository: OrderTotalRepository)
- entity attributes.OrderAttribute -> table `ORDER_ATTRIBUTE`
- entity FileHistory -> table `FILE_HISTORY`
- entity OrderAccount -> table `ORDER_ACCOUNT` (repository: OrderAccountRepository)
- entity OrderAccountProduct -> table `ORDER_ACCOUNT_PRODUCT`
- entity orderproduct.OrderProduct -> table `ORDER_PRODUCT` (repository: OrderProductRepository)
- entity OrderProductAttribute -> table `ORDER_PRODUCT_ATTRIBUTE`
- entity OrderProductDownload -> table `ORDER_PRODUCT_DOWNLOAD` (repository: OrderProductDownloadRepository)
- entity OrderProductPrice -> table `ORDER_PRODUCT_PRICE`
- entity orderstatus.OrderStatusHistory -> table `ORDER_STATUS_HISTORY` (repository: OrderStatusHistoryRepository)
- entity Transaction -> table `SM_TRANSACTION` (repository: TransactionRepository)
- entity Country -> table `COUNTRY` (repository: CountryRepository)
- entity CountryDescription -> table `COUNTRY_DESCRIPTION`
- entity Currency -> table `CURRENCY` (repository: CurrencyRepository)
- entity GeoZone -> table `GEOZONE`
- entity GeoZoneDescription -> table `GEOZONE_DESCRIPTION`
- entity Language -> table `LANGUAGE` (repository: LanguageRepository)
- entity Zone -> table `ZONE` (repository: ZoneRepository)
- entity ZoneDescription -> table `ZONE_DESCRIPTION`
- entity Quote -> table `SHIPPING_QUOTE` (repository: ShippingQuoteRepository)
- entity ShippingOrigin -> table `SHIPING_ORIGIN` (repository: ShippingOriginRepository)
- entity shoppingcart.ShoppingCart -> table `SHOPPING_CART` (repository: ShoppingCartRepository)
- entity ShoppingCartAttributeItem -> table `SHOPPING_CART_ATTR_ITEM` (repository: ShoppingCartAttributeRepository)
- entity shoppingcart.ShoppingCartItem -> table `SHOPPING_CART_ITEM` (repository: ShoppingCartItemRepository)
- entity IntegrationModule -> table `MODULE_CONFIGURATION` (repository: ModuleConfigurationRepository)
- entity MerchantConfiguration -> table `MERCHANT_CONFIGURATION` (repository: MerchantConfigurationRepository)
- entity MerchantLog -> table `MERCHANT_LOG` (repository: MerchantLogRepository)
- entity SystemConfiguration -> table `SYSTEM_CONFIGURATION` (repository: SystemConfigurationRepository)
- entity SystemNotification -> table `SYSTEM_NOTIFICATION` (repository: SystemNotificationRepository)
- entity optin.CustomerOptin -> table `CUSTOMER_OPTIN` (repository: CustomerOptinRepository)
- entity optin.Optin -> table `OPTIN` (repository: OptinRepository)
- entity TaxClass -> table `TAX_CLASS` (repository: TaxClassRepository)
- entity TaxRate -> table `TAX_RATE` (repository: TaxRateRepository)
- entity taxrate.TaxRateDescription -> table `TAX_RATE_DESCRIPTION`
- entity Group -> table `SM_GROUP` (repository: GroupRepository)
- entity Permission -> table `PERMISSION` (repository: PermissionRepository)
- entity user.User -> table `USERS` (repository: PageableUserRepository, UserRepository)
- raw SQL table `Catalog`: SELECT by CatalogRepository.existsByCode; SELECT by CatalogRepository.findByCode; SELECT by CatalogRepository.findById; SELECT by PageableCatalogRepository.listByStore
- raw SQL table `CatalogCategoryEntry`: SELECT by PageableCatalogEntryRepository.listByCatalog
- raw SQL table `Category`: SELECT by CategoryRepository.count; SELECT by CategoryRepository.find; SELECT by CategoryRepository.findByCode; SELECT by CategoryRepository.findByCodes; SELECT by CategoryRepository.findByDepth; SELECT by CategoryRepository.findByDepthFilterByFeatured; SELECT by CategoryRepository.findByFriendlyUrl; SELECT by CategoryRepository.findById; SELECT by CategoryRepository.findByIdAndLanguage; SELECT by CategoryRepository.findByIdAndStore; SELECT by CategoryRepository.findByIds; SELECT by CategoryRepository.findByLineage; SELECT by CategoryRepository.findByName; SELECT by CategoryRepository.findByParent; SELECT by CategoryRepository.findByStore; SELECT by CategoryRepository.findOne; SELECT by CategoryRepository.listByFriendlyUrl; SELECT by CategoryRepositoryImpl.listByStoreAndParent; SELECT by ManufacturerRepository.findByProductInCategoryId; SELECT by PageableCategoryRepository.listByStore; SELECT by ProductAttributeRepository.findOptionsByCategoryLineage
- raw SQL table `CategoryDescription`: SELECT by CategoryDescriptionRepository.listByCategoryId
- raw SQL table `Content`: SELECT by ContentRepository.findByCode; SELECT by ContentRepository.findByCodeAndType; SELECT by ContentRepository.findByCodeLike; SELECT by ContentRepository.findByIdAndLanguage; SELECT by ContentRepository.findByType; SELECT by ContentRepository.findByTypes; SELECT by ContentRepository.findOne; SELECT by ContentRepositoryImpl.getBySeUrl; SELECT by ContentRepositoryImpl.listNameByType; SELECT by PageContentRepository.findByContentType
- raw SQL table `Country`: SELECT by CountryRepository.findByIsoCode; SELECT by CountryRepository.listByLanguage; SELECT by CountryRepository.listCountryZonesByLanguage
- raw SQL table `Customer`: SELECT by CustomerRepository.findByName; SELECT by CustomerRepository.findByNick; SELECT by CustomerRepository.findByResetPasswordToken; SELECT by CustomerRepository.findByStore; SELECT by CustomerRepository.findOne; SELECT by CustomerRepositoryImpl.listByStore
- raw SQL table `CustomerAttribute`: SELECT by CustomerAttributeRepository.findByCustomerId; SELECT by CustomerAttributeRepository.findByOptionId; SELECT by CustomerAttributeRepository.findByOptionValueId; SELECT by CustomerAttributeRepository.findOne
- raw SQL table `CustomerOptin`: SELECT by CustomerOptinRepository.findByCode; SELECT by CustomerOptinRepository.findByMerchantAndCodeAndEmail
- raw SQL table `CustomerOption`: SELECT by CustomerOptionRepository.findByCode; SELECT by CustomerOptionRepository.findByStore; SELECT by CustomerOptionRepository.findOne
- raw SQL table `CustomerOptionSet`: SELECT by CustomerOptionSetRepository.findByOptionId; SELECT by CustomerOptionSetRepository.findByOptionValueId; SELECT by CustomerOptionSetRepository.findByStore; SELECT by CustomerOptionSetRepository.findOne
- raw SQL table `CustomerOptionValue`: SELECT by CustomerOptionValueRepository.findByCode; SELECT by CustomerOptionValueRepository.findByStore; SELECT by CustomerOptionValueRepository.findOne
- raw SQL table `CustomerReview`: SELECT by CustomerReviewRepository.findByRevieweAndReviewed; SELECT by CustomerReviewRepository.findByReviewed; SELECT by CustomerReviewRepository.findByReviewer; SELECT by CustomerReviewRepository.findOne
- raw SQL table `DigitalProduct`: SELECT by DigitalProductRepository.findByProduct; SELECT by DigitalProductRepository.findOne
- raw SQL table `Group`: SELECT by GroupRepository.findAll; SELECT by GroupRepository.findByGroupName; SELECT by GroupRepository.findByIds; SELECT by GroupRepository.findByNames; SELECT by GroupRepository.findByPermissions; SELECT by GroupRepository.findByType
- raw SQL table `MERCHANT_STORE`: SELECT by PageableMerchantRepository.listByGroup
- raw SQL table `Manufacturer`: SELECT by ManufacturerRepository.count; SELECT by ManufacturerRepository.findByCodeAndMerchandStore; SELECT by ManufacturerRepository.findByStore; SELECT by ManufacturerRepository.findByStoreAndLanguage; SELECT by ManufacturerRepository.findOne; SELECT by PageableManufacturerRepository.findByStore
- raw SQL table `MerchantConfiguration`: SELECT by MerchantConfigurationRepository.findByMerchantStore; SELECT by MerchantConfigurationRepository.findByMerchantStoreAndKey; SELECT by MerchantConfigurationRepository.findByMerchantStoreAndType
- raw SQL table `MerchantStore`: SELECT by MerchantRepository.existsByCode; SELECT by MerchantRepository.findAllStoreCodeNameEmail; SELECT by MerchantRepository.findAllStoreNames; SELECT by MerchantRepository.findByCode; SELECT by MerchantRepository.getById; SELECT by MerchantRepository.getByParent; SELECT by MerchantRepositoryImpl.listByCriteria; SELECT by PageableMerchantRepository.listAll; SELECT by PageableMerchantRepository.listAllRetailers; SELECT by PageableMerchantRepository.listByStore; SELECT by PageableMerchantRepository.listChilds; SELECT by ProductRepository.existsBySku
- raw SQL table `Optin`: SELECT by OptinRepository.findByMerchant; SELECT by OptinRepository.findByMerchantAndCode; SELECT by OptinRepository.findByMerchantAndType
- raw SQL table `Order`: SELECT by OrderRepository.findOne; SELECT by OrderRepositoryImpl.listByStore; SELECT by OrderRepositoryImpl.listOrders
- raw SQL table `OrderProductDownload`: SELECT by OrderProductDownloadRepository.findByOrderId; SELECT by OrderProductDownloadRepository.findOne
- raw SQL table `OrderStatusHistory`: SELECT by OrderStatusHistoryRepository.findByOrderId
- raw SQL table `Permission`: SELECT by PermissionRepository.findAll; SELECT by PermissionRepository.findByGroups; SELECT by PermissionRepository.findOne; SELECT by PermissionRepositoryImpl.listByCriteria
- raw SQL table `Product`: SELECT by CategoryRepositoryImpl.countProductsByCategories; SELECT by CategoryRepositoryImpl.listByProduct; SELECT by ManufacturerRepository.countByProduct; SELECT by ManufacturerRepository.findByCategoriesAndLanguage; SELECT by ManufacturerRepository.findByProductInCategoryId; SELECT by ProductQueryBuilder.buildProductQuery; SELECT by ProductRepository.existsBySku; SELECT by ProductRepositoryImpl.getByCode; SELECT by ProductRepositoryImpl.getByFriendlyUrl; SELECT by ProductRepositoryImpl.getById; SELECT by ProductRepositoryImpl.getProductForLocale; SELECT by ProductRepositoryImpl.getProductWithOnlyMerchantStoreById; SELECT by ProductRepositoryImpl.getProductsListByCategories; SELECT by ProductRepositoryImpl.getProductsListForLocale; SELECT by ProductRepositoryImpl.listByStore; SELECT by ProductRepositoryImpl.listByTaxClass; SELECT by ProductRepositoryImpl.productQueryV1; SELECT by ProductRepositoryImpl.productQueryV2
- raw SQL table `ProductAttribute`: SELECT by PageableProductAttributeRepository.findByProductId; SELECT by ProductAttributeRepository.findByAttributeIds; SELECT by ProductAttributeRepository.findByOptionId; SELECT by ProductAttributeRepository.findByOptionValueId; SELECT by ProductAttributeRepository.findByProductId; SELECT by ProductAttributeRepository.findOne; SELECT by ProductAttributeRepository.findOptionsByCategoryLineage
- raw SQL table `ProductAvailability`: SELECT by PageableProductAvailabilityRepository.getByProductId; SELECT by PageableProductAvailabilityRepository.getBySku; SELECT by PageableProductAvailabilityRepository.listByStore; SELECT by ProductAvailabilityRepository.getById; SELECT by ProductAvailabilityRepository.getBySku
- raw SQL table `ProductImage`: SELECT by ProductImageRepository.finById; SELECT by ProductImageRepository.findOne
- raw SQL table `ProductOption`: SELECT by PageableProductOptionRepository.listOptions; SELECT by ProductOptionRepository.findByCode; SELECT by ProductOptionRepository.findByName; SELECT by ProductOptionRepository.findByReadOnly; SELECT by ProductOptionRepository.findByStoreId; SELECT by ProductOptionRepository.findOne
- raw SQL table `ProductOptionSet`: SELECT by ProductOptionSetRepository.findByCode; SELECT by ProductOptionSetRepository.findByProductType; SELECT by ProductOptionSetRepository.findByStore; SELECT by ProductOptionSetRepository.findOne
- raw SQL table `ProductOptionValue`: SELECT by PageableProductOptionValueRepository.listOptionValues; SELECT by ProductOptionValueRepository.findByCode; SELECT by ProductOptionValueRepository.findByName; SELECT by ProductOptionValueRepository.findByReadOnly; SELECT by ProductOptionValueRepository.findByStoreId; SELECT by ProductOptionValueRepository.findOne
- raw SQL table `ProductPrice`: SELECT by ProductPriceRepository.findByProduct; SELECT by ProductPriceRepository.findByProductInventoty; SELECT by ProductPriceRepository.findOne
- raw SQL table `ProductRelationship`: SELECT by ProductRelationshipRepositoryImpl.getByGroup; SELECT by ProductRelationshipRepositoryImpl.getByType; SELECT by ProductRelationshipRepositoryImpl.getByTypeAndRelatedProduct; SELECT by ProductRelationshipRepositoryImpl.getGroupByType; SELECT by ProductRelationshipRepositoryImpl.getGroups; SELECT by ProductRelationshipRepositoryImpl.listByProducts
- raw SQL table `ProductReview`: SELECT by ProductReviewRepository.findByCustomer; SELECT by ProductReviewRepository.findByProduct; SELECT by ProductReviewRepository.findByProductAndCustomer; SELECT by ProductReviewRepository.findByProductNoCustomers; SELECT by ProductReviewRepository.findOne
- raw SQL table `ProductType`: SELECT by PageableProductTypeRepository.listByStore; SELECT by ProductTypeRepository.findByCode; SELECT by ProductTypeRepository.findById; SELECT by ProductTypeRepository.findByIds
- raw SQL table `ProductVariant`: SELECT by PageableProductVariantRepositoty.findByProductId; SELECT by ProductRepository.existsBySku; SELECT by ProductVariantRepository.existsBySkuAndProduct; SELECT by ProductVariantRepository.findById; SELECT by ProductVariantRepository.findByIds; SELECT by ProductVariantRepository.findByProductId; SELECT by ProductVariantRepository.findBySku; SELECT by ProductVariantRepository.findOne
- raw SQL table `ProductVariantGroup`: SELECT by PageableProductVariantGroupRepository.findByProductId; SELECT by ProductVariantGroupRepository.finByProduct; SELECT by ProductVariantGroupRepository.finByProductVariant; SELECT by ProductVariantGroupRepository.findOne
- raw SQL table `ProductVariantImage`: SELECT by ProductVariantImageRepository.finByProduct; SELECT by ProductVariantImageRepository.finByProductVariant; SELECT by ProductVariantImageRepository.finByProductVariantGroup; SELECT by ProductVariantImageRepository.findOne
- raw SQL table `ProductVariation`: SELECT by PageableProductVariationRepository.list; SELECT by ProductVariationRepository.findByCode; SELECT by ProductVariationRepository.findByIds; SELECT by ProductVariationRepository.findOne
- raw SQL table `Quote`: SELECT by ShippingQuoteRepository.findByOrder
- raw SQL table `ShippingOrigin`: SELECT by ShippingOriginRepository.findByStore
- raw SQL table `ShoppingCart`: SELECT by ShoppingCartRepository.findByCode; SELECT by ShoppingCartRepository.findByCustomer; SELECT by ShoppingCartRepository.findById; SELECT by ShoppingCartRepository.findOne
- raw SQL table `ShoppingCartItem`: DELETE by ShoppingCartItemRepository.deleteById; SELECT by ShoppingCartItemRepository.findOne
- raw SQL table `TaxClass`: SELECT by TaxClassRepository.findByCode; SELECT by TaxClassRepository.findByStore; SELECT by TaxClassRepository.findByStoreAndCode
- raw SQL table `TaxRate`: SELECT by TaxRateRepository.findByMerchantAndProvinceAndCountryAndLanguage; SELECT by TaxRateRepository.findByMerchantAndZoneAndCountryAndLanguage; SELECT by TaxRateRepository.findByStore; SELECT by TaxRateRepository.findByStoreAndCode; SELECT by TaxRateRepository.findByStoreAndId; SELECT by TaxRateRepository.findByStoreAndLanguage; SELECT by TaxRateRepository.findOne
- raw SQL table `Transaction`: SELECT by TransactionRepository.findByDates; SELECT by TransactionRepository.findByOrder
- raw SQL table `User`: SELECT by PageableUserRepository.listAll; SELECT by PageableUserRepository.listByStore; SELECT by PageableUserRepository.listByStoreIds; SELECT by UserRepository.findAll; SELECT by UserRepository.findByResetPasswordToken; SELECT by UserRepository.findByStore; SELECT by UserRepository.findByUserAndStore; SELECT by UserRepository.findByUserId; SELECT by UserRepository.findByUserName; SELECT by UserRepository.findOne; SELECT by UserRepositoryImpl.listByCriteria
- raw SQL table `Zone`: SELECT by ZoneRepository.listByLanguage; SELECT by ZoneRepository.listByLanguageAndCountry
- uses ThreadLocal: set from UserContext; remove from UserContext; get from UserContext
- uses com.amazonaws.services.s3.AmazonS3: getObject from S3ProductContentFileManager, S3StaticContentAssetsManagerImpl; listObjectsV2 from S3ProductContentFileManager, S3StaticContentAssetsManagerImpl; putObject from S3ProductContentFileManager, S3StaticContentAssetsManagerImpl; deleteObject from S3ProductContentFileManager, S3StaticContentAssetsManagerImpl; listBuckets from S3ProductContentFileManager, S3StaticContentAssetsManagerImpl; doesBucketExistV2 from S3ProductContentFileManager, S3StaticContentAssetsManagerImpl; createBucket from S3ProductContentFileManager, S3StaticContentAssetsManagerImpl
- uses com.amazonaws.services.s3.model.AmazonS3Exception: getErrorMessage from S3ProductContentFileManager, S3StaticContentAssetsManagerImpl
- uses com.amazonaws.services.simpleemail.AmazonSimpleEmailService: sendEmail from SESEmailSenderImpl
- uses com.maxmind.geoip2.DatabaseReader: city from GeoLocationImpl
- uses freemarker.template.Configuration: setClassForTemplateLoading from DefaultEmailSenderImpl "/", SESEmailSenderImpl "/"; getTemplate from DefaultEmailSenderImpl "/", SESEmailSenderImpl "/"
- uses modules.commons.search.SearchModule: configure from SearchServiceImpl; delete from SearchServiceImpl; getDocument from SearchServiceImpl; index from SearchServiceImpl; searchKeywords from SearchServiceImpl; searchProducts from SearchServiceImpl
- uses org.kie.api.KieServices: newKieFileSystem from DroolsBeanFactory; newKieBuilder from DroolsBeanFactory; newKieContainer from DroolsBeanFactory; getRepository from DroolsBeanFactory
- uses org.springframework.cache.Cache: put from CacheUtils; get from CacheUtils; getNativeCache from CacheUtils; evict from CacheUtils
- uses org.springframework.context.ApplicationContext: getMessage from LabelUtils
- uses org.springframework.context.ApplicationEventPublisher: publishEvent from ProductImageServiceImpl, PublishProductAspect
- uses org.springframework.core.env.Environment: getProperty from DbConfig "user", DefaultController "application-version"
- uses org.springframework.core.io.support.ResourcePatternResolver: getResources from ZonesLoader
- uses org.springframework.data.jpa.repository.JpaRepository: getOne from SalesManagerEntityServiceImpl; saveAndFlush from SalesManagerEntityServiceImpl; saveAll from SalesManagerEntityServiceImpl; delete from SalesManagerEntityServiceImpl; flush from SalesManagerEntityServiceImpl; findAll from SalesManagerEntityServiceImpl; count from SalesManagerEntityServiceImpl
- uses org.springframework.mail.javamail.JavaMailSender: send from DefaultEmailSenderImpl
- uses org.springframework.security.authentication.AuthenticationManager: authenticate from AuthenticateCustomerApi, AuthenticateUserApi, facade.CustomerFacadeImpl
- uses org.springframework.security.core.userdetails.UserDetailsService: loadUserByUsername from AuthenticateCustomerApi, AuthenticateUserApi, JWTAdminAuthenticationManager, JWTAdminAuthenticationProvider, JWTCustomerAuthenticationManager, JWTCustomerAuthenticationProvider, SocialCustomerServicesImpl
- uses org.springframework.security.crypto.password.PasswordEncoder: encode from CustomerPopulator, PersistableUserPopulator, SecurityFacadeImpl, UserFacadeImpl, UserServicesImpl, customer.CustomerFacadeImpl, facade.CustomerFacadeImpl; matches from JWTAdminAuthenticationProvider, JWTCustomerAuthenticationProvider, SecurityFacadeImpl, facade.CustomerFacadeImpl
- uses org.springframework.security.web.RedirectStrategy: sendRedirect from UserAuthenticationSuccessHandler "/admin/home.html"
- uses org.springframework.security.web.savedrequest.RequestCache: getRequest from ServicesAuthenticationSuccessHandler; removeRequest from ServicesAuthenticationSuccessHandler
## Fields of the tables (most linked first; `->` points to another entity, `?` guessed from the name of an id field)
- MerchantStore: id, auditSection -> AuditSection, parent -> MerchantStore, stores -> MerchantStore, retailer, storename, code, lineage, storephone, storeaddress, storecity, storepostalcode, country -> Country, zone -> Zone, storestateprovince, weightunitcode, seizeunitcode, inBusinessSince, defaultLanguage -> Language, languages -> Language, useCache, storeTemplate, invoiceTemplate, domainName, continueshoppingurl, storeEmailAddress, storeLogo, currency -> Currency, currencyFormatNational
- product.Product: id, auditSection -> AuditSection, descriptions -> ProductDescription, availabilities -> ProductAvailability, attributes -> ProductAttribute, images -> ProductImage, relationships -> ProductRelationship, merchantStore -> MerchantStore, categories -> Category, variants -> ProductVariant, dateAvailable, available, preOrder, manufacturer -> Manufacturer, type -> ProductType, taxClass -> TaxClass, productVirtual, productShipeable, productIsFree, productLength, productWidth, productHeight, productWeight, productReviewAvg, productReviewCount, productOrdered, sortOrder, sku, refSku, condition, rentalStatus, rentalDuration, rentalPeriod, owner -> Customer
- customer.Customer: id, auditSection -> AuditSection, attributes -> CustomerAttribute, gender, dateOfBirth, emailAddress, nick, company, password, anonymous, customerReviewAvg, customerReviewCount, provider, defaultLanguage -> Language, reviews -> ProductReview, merchantStore -> MerchantStore, delivery -> Delivery, billing -> Billing, groups -> Group, credentialsResetRequest -> CredentialsReset
- order.Order: id, status, lastModified, customerId -> Customer?, datePurchased, orderDateFinished, currencyValue, total, ipAddress, shoppingCartCode, channel, orderType, paymentType, paymentModuleCode, shippingModuleCode, customerAgreement, confirmedAddress, delivery -> Delivery, billing -> Billing, creditCard -> CreditCard, currency -> Currency, locale, merchant -> MerchantStore, orderProducts -> OrderProduct, orderTotal -> OrderTotal, orderHistory -> OrderStatusHistory, orderAttributes -> OrderAttribute, customerEmailAddress
- Country: id, descriptions -> CountryDescription, zones -> Zone, geoZone -> GeoZone, supported, isoCode
- Zone: id, descriptions -> ZoneDescription, country -> Country, code
- ProductOption: id, productOptionSortOrder, productOptionType, descriptions -> ProductOptionDescription, merchantStore -> MerchantStore, readOnly, code
- attribute.ProductOptionValue: id, productOptionValueSortOrder, productOptionValueImage, productOptionDisplayOnly, code, descriptions -> ProductOptionValueDescription, merchantStore -> MerchantStore
- ProductAvailability: auditSection -> AuditSection, id, product -> Product, merchantStore -> MerchantStore, productVariant -> ProductVariant, sku, dimensions -> ProductDimensions, productQuantity, productDateAvailable, region, regionVariant, owner, productStatus, productIsAlwaysFreeShipping, available, productQuantityOrderMin, productQuantityOrderMax, prices -> ProductPrice
- TaxRate: id, auditSection -> AuditSection, taxPriority, taxRate, code, piggyback, taxClass -> TaxClass, merchantStore -> MerchantStore, descriptions -> TaxRateDescription, country -> Country, zone -> Zone, stateProvince, parent -> TaxRate, taxRates -> TaxRate
- user.User: id, adminName, groups -> Group, adminEmail, adminPassword, merchantStore -> MerchantStore, firstName, active, lastName, defaultLanguage -> Language, question1, question2, question3, answer1, answer2, answer3, auditSection -> AuditSection, lastAccess, loginTime, credentialsResetRequest -> CredentialsReset
- category.Category: id, auditSection -> AuditSection, descriptions -> CategoryDescription, merchantStore -> MerchantStore, parent -> Category, categories -> Category, categoryImage, sortOrder, categoryStatus, visible, depth, lineage, featured, code
- ProductType: id, auditSection -> AuditSection, descriptions -> ProductTypeDescription, code, allowAddToCart, visible, merchantStore -> MerchantStore
- variant.ProductVariant: id, auditSection -> AuditSection, dateAvailable, available, defaultSelection, variation -> ProductVariation, product -> Product, code, sortOrder, variationValue -> ProductVariation, sku, productVariantGroup -> ProductVariantGroup, availabilities -> ProductAvailability
- ProductVariation: auditSection -> AuditSection, id, merchantStore -> MerchantStore, productOption -> ProductOption, productOptionValue -> ProductOptionValue, code, sortOrder, variantDefault
- orderproduct.OrderProduct: id, sku, productName, productQuantity, oneTimeCharge, order -> Order, orderAttributes -> OrderProductAttribute, prices -> OrderProductPrice, downloads -> OrderProductDownload
- shoppingcart.ShoppingCart: auditSection -> AuditSection, id, shoppingCartCode, lineItems -> ShoppingCartItem, merchantStore -> MerchantStore, customerId -> Customer?, orderId -> Order?, ipAddress, promoCode, promoAdded
- attribute.ProductAttribute: id, productAttributePrice, productOptionSortOrder, productAttributeIsFree, productAttributeWeight, attributeDefault, attributeRequired, attributeDisplayOnly, attributeDiscounted, productOption -> ProductOption, productOptionValue -> ProductOptionValue, product -> Product
- ProductOptionSet: id, code, option -> ProductOption, values -> ProductOptionValue, productTypes -> ProductType, store -> MerchantStore, optionDisplayOnly
- manufacturer.Manufacturer: id, auditSection -> AuditSection, descriptions -> ManufacturerDescription, image, order, merchantStore -> MerchantStore, code
- ProductReview: id, audit -> AuditSection, reviewRating, reviewRead, reviewDate, status, customer -> Customer, product -> Product, descriptions -> ProductReviewDescription
- attribute.CustomerOption: id, sortOrder, customerOptionType, code, active, publicOption, descriptions -> CustomerOptionDescription, merchantStore -> MerchantStore
- attribute.CustomerOptionValue: id, sortOrder, customerOptionValueImage, code, descriptions -> CustomerOptionValueDescription, merchantStore -> MerchantStore
- Language: id, auditSection -> AuditSection, code, sortOrder, storesDefaultLanguage -> MerchantStore, stores -> MerchantStore
- shoppingcart.ShoppingCartItem: id, shoppingCart -> ShoppingCart, quantity, auditSection -> AuditSection, productId -> Product?, sku, attributes -> ShoppingCartAttributeItem, variant
- Group: id, groupType, groupName, permissions -> Permission, auditSection -> AuditSection
- catalog.Catalog: id, auditSection -> AuditSection, entry -> CatalogCategoryEntry, merchantStore -> MerchantStore, visible, defaultCatalog, code, sortOrder
- CatalogCategoryEntry: auditSection -> AuditSection, id, category -> Category, catalog -> Catalog, visible
- variant.ProductVariantGroup: id, images -> ProductVariantImage, productVariants -> ProductVariant, merchantStore -> MerchantStore
- content.Content: id, auditSection -> AuditSection, descriptions -> ContentDescription, merchantStore -> MerchantStore, code, visible, linkToMenu, contentPosition, contentType, sortOrder, productGroup
- attribute.CustomerAttribute: id, customerOption -> CustomerOption, customerOptionValue -> CustomerOptionValue, textValue, customer -> Customer
- CustomerReview: id, audit -> AuditSection, reviewRating, reviewRead, reviewDate, status, customer -> Customer, reviewedCustomer -> Customer, descriptions -> CustomerReviewDescription
- OrderProductAttribute: id, productAttributePrice, productAttributeIsFree, productAttributeWeight, orderProduct -> OrderProduct, productOptionId -> ProductOption?, productOptionValueId -> ProductOptionValue?, productAttributeName, productAttributeValueName
- Quote: id, orderId -> Order?, customerId -> Customer?, cartId, module, optionName, optionCode, optionDeliveryDate, optionShippingDate, quoteDate, estimatedNumberOfDays, price, handling, freeShipping, ipAddress, delivery -> Delivery
- ShippingOrigin: id, active, merchantStore -> MerchantStore, address, city, postalCode, state, country -> Country, zone -> Zone
- ShoppingCartAttributeItem: id, auditSection -> AuditSection, productAttributeId -> ProductAttribute?, shoppingCartItem -> ShoppingCartItem
- SystemNotification: id, key, value, merchantStore -> MerchantStore, user -> User, startDate, endDate, auditSection -> AuditSection
- TaxClass: id, code, title, products -> Product, merchantStore -> MerchantStore, taxRates -> TaxRate
- ProductImage: id, descriptions -> ProductImageDescription, productImage, defaultImage, imageType, productImageUrl, imageCrop, product -> Product, sortOrder
- price.ProductPrice: id, descriptions -> ProductPriceDescription, code, productPriceAmount, productPriceType, defaultPrice, productPriceSpecialStartDate, productPriceSpecialEndDate, productPriceSpecialAmount, productAvailability -> ProductAvailability, productIdentifierId
- ProductRelationship: id, store -> MerchantStore, product -> Product, relatedProduct -> Product, code, active
- ProductVariantImage: id, productImage, defaultImage, productVariantGroup -> ProductVariantGroup, descriptions -> ProductVariantImageDescription
- ProductVariantImageDescription: productVariantImage -> ProductVariantImage, product -> Product, altTag
- CustomerOptionSet: id, customerOption -> CustomerOption, customerOptionValue -> CustomerOptionValue, sortOrder
- OrderAccount: id, order -> Order, orderAccountStartDate, orderAccountEndDate, orderAccountBillDay, orderAccountProducts -> OrderAccountProduct
- OrderAccountProduct: orderAccountProductId, orderAccount -> OrderAccount, orderProduct -> OrderProduct, orderAccountProductStartDate, orderAccountProductEndDate, orderAccountProductEot, orderAccountProductAccountedDate, orderAccountProductLastStatusDate, orderAccountProductLastTransactionStatus, orderAccountProductPaymentFrequencyType, orderAccountProductStatus
- Transaction: id, auditSection -> AuditSection, order -> Order, amount, transactionDate, transactionType, paymentType, details
- Currency: id, currency -> Currency, supported, code, name
- GeoZone: id, descriptions -> GeoZoneDescription, countries -> Country, name, code
- MerchantConfiguration: id, merchantStore -> MerchantStore, auditSection -> AuditSection, key, active, value, merchantConfigurationType
- optin.CustomerOptin: id, optinDate, optin -> Optin, merchantStore -> MerchantStore, firstName, lastName, email, value
- optin.Optin: id, startDate, endDate, optinType, merchant -> MerchantStore, code, description
- Permission: id, permissionName, groups -> Group, auditSection -> AuditSection
- category.CategoryDescription: category -> Category, seUrl, categoryHighlight, metatagTitle, metatagKeywords, metatagDescription
- attribute.ProductOptionDescription: productOption -> ProductOption, productOptionComment
- attribute.ProductOptionValueDescription: productOptionValue -> ProductOptionValue
- description.ProductDescription: product -> Product, productHighlight, productExternalDl, seUrl, metatagTitle, metatagKeywords, metatagDescription
- DigitalProduct: id, product -> Product, productFileName
- ProductImageDescription: productImage -> ProductImage, altTag
- manufacturer.ManufacturerDescription: manufacturer -> Manufacturer, url, urlClicked, dateLastClick
- price.ProductPriceDescription: productPrice -> ProductPrice, priceAppender
- ProductReviewDescription: productReview -> ProductReview
- type.ProductTypeDescription: productType -> ProductType
- content.ContentDescription: content -> Content, seUrl, metatagKeywords, metatagTitle, metatagDescription
- attribute.CustomerOptionDescription: customerOption -> CustomerOption, customerOptionComment
- attribute.CustomerOptionValueDescription: customerOptionValue -> CustomerOptionValue
- AbstractUserConnectionWithCompositeKey: primaryKey -> UserConnectionPK
- CustomerReviewDescription: customerReview -> CustomerReview
- order.OrderTotal: id, orderTotalCode, title, text, value, module, orderValueType, orderTotalType, sortOrder, order -> Order
- attributes.OrderAttribute: id, key, value, order -> Order
- FileHistory: id, store -> MerchantStore, fileId, filesize, dateAdded, dateDeleted, accountedDate, downloadCount
- OrderProductDownload: id, orderProduct -> OrderProduct, orderProductFilename, maxdays, downloadCount
- OrderProductPrice: id, orderProduct -> OrderProduct, productPriceCode, productPrice, productPriceSpecial, productPriceSpecialStartDate, productPriceSpecialEndDate, defaultPrice, productPriceName
- orderstatus.OrderStatusHistory: id, order -> Order, status, dateAdded, customerNotified, comments
- CountryDescription: country -> Country
- GeoZoneDescription: geoZone -> GeoZone
- ZoneDescription: zone -> Zone
- IntegrationModule: id, module, code, regions, configuration, configDetails, type, image, customModule, auditSection -> AuditSection
- MerchantLog: id, store -> MerchantStore, module, log
- SystemConfiguration: id, key, value, auditSection -> AuditSection
- taxrate.TaxRateDescription: taxRate -> TaxRate
- UserConnection: 

## Type catalog (signatures only)
- **ServiceException** (other class, sm-core-model/src/main/java/com/salesmanager/core/business/exception/ServiceException.java) : Exception — <p>Exception générée par les services de l'application.</p>
  methods: setMessageCode(String); getExceptionType(): int; setExceptionType(int); getMessageCode(): String
- **CategoryServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/category/CategoryServiceImpl.java) : SalesManagerEntityServiceImpl, CategoryService
  methods: create(Category); countProductsByCategories(MerchantStore, List<Long>): List<Object[]>; listByCodes(MerchantStore, List<String>, Language): List<Category>; listByIds(MerchantStore, List<Long>, Language): List<Category>; getOneByLanguage(long, Language): Category; saveOrUpdate(Category); getListByLineage(MerchantStore, String): List<Category>; getListByLineage(String, String): List<Category>; listBySeUrl(MerchantStore, String): List<Category>; getBySeUrl(MerchantStore, String, Language): Category; getByCode(MerchantStore, String): Category; getByCode(String, String): Category; getById(Long, int): Category; listByParent(Category): List<Category>; listByStoreAndParent(MerchantStore, Category): List<Category>; listByParent(Category, Language): List<Category>; addCategoryDescription(Category, CategoryDescription); delete(Category); getDescription(Category, Language): CategoryDescription; addChild(Category, Category); getListByDepth(MerchantStore, int): List<Category>; getListByDepthFilterByFeatured(MerchantStore, int, Language): List<Category>; getByName(MerchantStore, String, Language): List<Category>; listByStore(MerchantStore): List<Category>; listByStore(MerchantStore, Language): List<Category>; getById(MerchantStore, Long): Category; findById(Long): Category; getListByDepth(MerchantStore, Language, String, int, int, int): Page<Category>; getListByDepth(MerchantStore, int, Language): List<Category>; count(MerchantStore): int; getById(Long, int, int): Category; getByProductId(Long, MerchantStore): List<Category>
- **SalesManagerEntityService** (other interface, sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityService.java) : TransactionalAspectAwareService — <p>Service racine pour la gestion des entités.</p>
  methods: save(E) — Crée l'entité dans la base de données. Mis à part dans les tests pour faire des sauvegardes simples, utiliser create() car il est possible qu'il y ait des listeners sur la création d'une entité.; saveAll(Iterable<E>) — Save all; update(E) — Met à jour l'entité dans la base de données.; create(E) — Crée l'entité dans la base de données.; delete(E) — Supprime l'entité de la base de données; getById(K): E — Retourne une entité à partir de son id.; list(): List<E> — Renvoie la liste de l'ensemble des entités de ce type.; count(): Long — Compte le nombre d'entités de ce type présentes dans la base.; flush() — Flushe la session.
- **SalesManagerEntityServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java) : SalesManagerEntityService
  methods: getById(K): E; save(E); saveAll(Iterable<E>); create(E); update(E); delete(E); flush(); list(): List<E>; count(): Long
- **OrderServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/order/OrderServiceImpl.java) : SalesManagerEntityServiceImpl, OrderService
  methods: addOrderStatusHistory(Order, OrderStatusHistory); processOrder(Order, Customer, List<ShoppingCartItem>, OrderTotalSummary, Payment, MerchantStore): Order; processOrder(Order, Customer, List<ShoppingCartItem>, OrderTotalSummary, Payment, Transaction, MerchantStore): Order; caculateOrderTotal(OrderSummary, Customer, MerchantStore, Language): OrderTotalSummary; caculateOrderTotal(OrderSummary, MerchantStore, Language): OrderTotalSummary; calculateShoppingCartTotal(ShoppingCart, Customer, MerchantStore, Language): OrderTotalSummary — <p>Method will be used to calculate Shopping cart total as well will update price for each line items. </p>; calculateShoppingCartTotal(ShoppingCart, MerchantStore, Language): OrderTotalSummary — <p>Method will be used to calculate Shopping cart total as well will update price for each line items. </p>; delete(Order); generateInvoice(MerchantStore, Order, Language): ByteArrayOutputStream; getOrder(Long, MerchantStore): Order; listByStore(MerchantStore, OrderCriteria): OrderList — legacy *; getOrders(OrderCriteria, MerchantStore): OrderList; saveOrUpdate(Order); hasDownloadFiles(Order): boolean; getCapturableOrders(MerchantStore, Date, Date): List<Order>
- **PaymentServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/payments/PaymentServiceImpl.java) : PaymentService
  methods: getPaymentMethods(MerchantStore): List<IntegrationModule>; getAcceptedPaymentMethods(MerchantStore): List<PaymentMethod>; getPaymentMethodByType(MerchantStore, String): IntegrationModule; getPaymentMethodByCode(MerchantStore, String): IntegrationModule; getPaymentConfiguration(String, MerchantStore): IntegrationConfiguration; getPaymentModulesConfigured(MerchantStore): Map<String,IntegrationConfiguration>; savePaymentModuleConfiguration(IntegrationConfiguration, MerchantStore); removePaymentModuleConfiguration(String, MerchantStore); processPayment(Customer, MerchantStore, Payment, List<ShoppingCartItem>, Order): Transaction; getPaymentModule(String): PaymentModule; processCapturePayment(Order, Customer, MerchantStore): Transaction; processRefund(Order, Customer, MerchantStore, BigDecimal): Transaction; validateCreditCard(String, CreditCardType, String, String); initTransaction(Order, Customer, Payment, MerchantStore): Transaction; initTransaction(Customer, Payment, MerchantStore): Transaction
- **ShippingServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingServiceImpl.java) : ShippingService
  methods: getShippingConfiguration(MerchantStore): ShippingConfiguration; getShippingConfiguration(String, MerchantStore): IntegrationConfiguration; getCustomShippingConfiguration(String, MerchantStore): CustomIntegrationConfiguration; saveShippingConfiguration(ShippingConfiguration, MerchantStore); saveCustomShippingConfiguration(String, CustomIntegrationConfiguration, MerchantStore); getShippingMethods(MerchantStore): List<IntegrationModule>; saveShippingQuoteModuleConfiguration(IntegrationConfiguration, MerchantStore); removeShippingQuoteModuleConfiguration(String, MerchantStore); removeCustomShippingQuoteModuleConfiguration(String, MerchantStore); getShippingModulesConfigured(MerchantStore): Map<String,IntegrationConfiguration>; getShippingSummary(MerchantStore, ShippingQuote, ShippingOption): ShippingSummary; getShippingQuote(Long, MerchantStore, Delivery, List<ShippingProduct>, Language): ShippingQuote; getSupportedCountries(MerchantStore): List<String>; getShipToCountryList(MerchantStore, Language): List<Country>; setSupportedCountries(MerchantStore, List<String>); getPackagesDetails(List<ShippingProduct>, MerchantStore): List<PackageDetails>; requiresShipping(List<ShoppingCartItem>, MerchantStore): boolean; getShippingMetaData(MerchantStore): ShippingMetaData; hasTaxOnShipping(MerchantStore): boolean
- **product.Product** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/Product.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, descriptions:Set<ProductDescription>, availabilities:Set<ProductAvailability>, attributes:Set<ProductAttribute>, images:Set<ProductImage>, relationships:Set<ProductRelationship>, merchantStore:MerchantStore, categories:Set<Category>, variants:Set<ProductVariant>, dateAvailable:Date, available:boolean, preOrder:boolean, manufacturer:Manufacturer, type:ProductType, taxClass:TaxClass, productVirtual:boolean, productShipeable:boolean, productIsFree:boolean, productLength:BigDecimal, productWidth:BigDecimal, productHeight:BigDecimal, productWeight:BigDecimal, productReviewAvg:BigDecimal, productReviewCount:Integer, productOrdered:Integer, sortOrder:Integer, sku:String, refSku:String, condition:ProductCondition, rentalStatus:RentalStatus, rentalDuration:Integer, rentalPeriod:Integer, owner:Customer
  methods: getProductDescription(): ProductDescription; getProductImage(): ProductImage
- **ProductAvailability** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/availability/ProductAvailability.java) : SalesManagerEntity, Auditable
  fields: auditSection:AuditSection, id:Long, product:Product, merchantStore:MerchantStore, productVariant:ProductVariant, sku:String, dimensions:ProductDimensions, productQuantity:Integer, productDateAvailable:Date, region:String, regionVariant:String, owner:String, productStatus:boolean, productIsAlwaysFreeShipping:boolean, available:Boolean, productQuantityOrderMin:Integer, productQuantityOrderMax:Integer, prices:Set<ProductPrice>
  methods: defaultPrice(): ProductPrice
- **Billing** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/common/Billing.java)
  fields: lastName:String, firstName:String, company:String, address:String, city:String, postalCode:String, telephone:String, state:String, longitude:String, latitude:String, country:Country, zone:Zone
- **Delivery** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/common/Delivery.java)
  fields: lastName:String, firstName:String, company:String, address:String, city:String, postalCode:String, state:String, telephone:String, country:Country, zone:Zone, latitude:String, longitude:String
- **Description** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/common/description/Description.java) : Auditable, Serializable
  methods: getAuditSection(): AuditSection; setAuditSection(AuditSection); getLanguage(): Language; setLanguage(Language); getName(): String; setName(String); getTitle(): String; setTitle(String); getDescription(): String; setDescription(String); getId(): Long; setId(Long)
- **customer.Customer** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/Customer.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, attributes:Set<CustomerAttribute>, gender:CustomerGender, dateOfBirth:Date, emailAddress:String, nick:String, company:String, password:String, anonymous:boolean, customerReviewAvg:BigDecimal, customerReviewCount:Integer, provider:String, defaultLanguage:Language, reviews:List<ProductReview>, merchantStore:MerchantStore, delivery:Delivery, billing:Billing, groups:List<Group>, showCustomerStateList:String, showBillingStateList:String, showDeliveryStateList:String, credentialsResetRequest:CredentialsReset
- **SalesManagerEntity** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/generic/SalesManagerEntity.java) : Serializable, Comparable<E> — <p>Entité racine pour la persistence des objets via JPA.</p>
  methods: getId(): K — Retourne la valeur de l'identifiant unique.; setId(K) — Définit la valeur de l'identifiant unique.; isNew(): boolean — Indique si l'objet a déjà été persisté ou non; equals(Object): boolean; hashCode(): int; compareTo(E): int; toString(): String
- **MerchantStore** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/merchant/MerchantStore.java) : SalesManagerEntity, Auditable
  fields: id:Integer, auditSection:AuditSection, parent:MerchantStore, stores:Set<MerchantStore>, retailer:Boolean, storename:String, code:String, lineage:String, storephone:String, storeaddress:String, storecity:String, storepostalcode:String, country:Country, zone:Zone, storestateprovince:String, weightunitcode:String, seizeunitcode:String, inBusinessSince:Date, dateBusinessSince:String, defaultLanguage:Language, languages:List<Language>, useCache:boolean, storeTemplate:String, invoiceTemplate:String, domainName:String, continueshoppingurl:String, storeEmailAddress:String, storeLogo:String, currency:Currency, currencyFormatNational:boolean
- **order.Order** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/Order.java) : SalesManagerEntity
  fields: id:Long, status:OrderStatus, lastModified:Date, customerId:Long, datePurchased:Date, orderDateFinished:Date, currencyValue:BigDecimal, total:BigDecimal, ipAddress:String, shoppingCartCode:String, channel:OrderChannel, orderType:OrderType, paymentType:PaymentType, paymentModuleCode:String, shippingModuleCode:String, customerAgreement:Boolean, confirmedAddress:Boolean, delivery:Delivery, billing:Billing, creditCard:CreditCard, currency:Currency, locale:Locale, merchant:MerchantStore, orderProducts:Set<OrderProduct>, orderTotal:Set<OrderTotal>, orderHistory:Set<OrderStatusHistory>, orderAttributes:Set<OrderAttribute>, customerEmailAddress:String
- **Transaction** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/payments/Transaction.java) : SalesManagerEntity, Auditable, Serializable, JSONAware
  fields: id:Long, auditSection:AuditSection, order:Order, amount:BigDecimal, transactionDate:Date, transactionType:TransactionType, paymentType:PaymentType, details:String, transactionDetails:Map<String,String>
  methods: toJSONString(): String
- **Language** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/language/Language.java) : SalesManagerEntity, Auditable
  fields: id:Integer, auditSection:AuditSection, code:String, sortOrder:Integer, storesDefaultLanguage:List<MerchantStore>, stores:List<MerchantStore>
  methods: equals(Object): boolean
- **shoppingcart.ShoppingCartItem** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCartItem.java) : SalesManagerEntity, Auditable, Serializable
  fields: id:Long, shoppingCart:ShoppingCart, quantity:Integer, auditSection:AuditSection, productId:Long, sku:String, productVirtual:boolean, attributes:Set<ShoppingCartAttributeItem>, variant:Long, itemPrice:BigDecimal, subTotal:BigDecimal, finalPrice:FinalPrice, product:Product, obsolete:boolean
  methods: addAttributes(ShoppingCartAttributeItem); removeAttributes(ShoppingCartAttributeItem); removeAllAttributes()
- **ReadableProductMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/ReadableProductMapper.java) : Mapper — Works for product v2 model
  methods: convert(Product, MerchantStore, Language): ReadableProduct; merge(Product, ReadableProduct, MerchantStore, Language): ReadableProduct
- **NamedEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/NamedEntity.java) : ShopEntity, Serializable
  methods: getName(): String; setName(String); getDescription(): String; setDescription(String); getFriendlyUrl(): String; setFriendlyUrl(String); getKeyWords(): String; setKeyWords(String); getHighlights(): String; setHighlights(String); getMetaDescription(): String; setMetaDescription(String); getTitle(): String; setTitle(String)
- **address.Address** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/address/Address.java) : AddressLocation, Serializable — Customer or someone address
  methods: setStateProvince(String); setCountry(String); getCompany(): String; setCompany(String); getAddress(): String; setAddress(String); getCity(): String; setCity(String); getStateProvince(): String; getCountry(): String; setZone(String); getZone(): String; setPhone(String); getPhone(): String; getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String); isBillingAddress(): boolean; setBillingAddress(boolean); getBilstateOther(): String; setBilstateOther(String); getLatitude(): String; setLatitude(String); getLongitude(): String; setLongitude(String)
- **Entity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/Entity.java) : Serializable
  methods: setId(Long); getId(): Long
- **ReadableProductPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableProductPopulator.java) : AbstractDataPopulator
  methods: getimageUtils(): ImageFilePath; setimageUtils(ImageFilePath); getPricingService(): PricingService; setPricingService(PricingService); populate(Product, ReadableProduct, MerchantStore, Language): ReadableProduct
- **ServiceRuntimeException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/ServiceRuntimeException.java) : GenericRuntimeException
- **facade.CustomerFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/customer/facade/CustomerFacadeImpl.java) : facade.CustomerFacade — Customer Facade work as an abstraction layer between Controller and Service layer. It work as an entry point to service layer.
  methods: getCustomerDataByUserName(String, MerchantStore, Language): CustomerEntity — Method used to fetch customer based on the username and storecode. Customer username is unique to each store.; mergeCart(Customer, String, MerchantStore, Language): ShoppingCart; getCustomerByUserName(String, MerchantStore): Customer; getByUserName(String, MerchantStore, Language): ReadableCustomer; checkIfUserExists(String, MerchantStore): boolean — <p> Method to check if given user exists for given username under given store. System treat username as unique for a given store, customer is not allowed to use same username twice for a given store, however it can be used for different sto; registerCustomer(PersistableCustomer, MerchantStore, Language): PersistableCustomer; getCustomerModel(PersistableCustomer, MerchantStore, Language): Customer; setCustomerModelDefaultProperties(Customer, MerchantStore); authenticate(Customer, String, String); getAddress(Long, MerchantStore, boolean): Address; updateAddress(Long, MerchantStore, Address, Language); getCustomerById(Long, MerchantStore, Language): ReadableCustomer; populateCustomerModel(Customer, PersistableCustomer, MerchantStore, Language): Customer; create(PersistableCustomer, MerchantStore, Language): ReadableCustomer; update(PersistableCustomer, MerchantStore): PersistableCustomer; saveOrUpdateCustomerReview(PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; getAllCustomerReviewsByReviewed(Long, MerchantStore, Language): List<ReadableCustomerReview>; deleteCustomerReview(Long, Long, MerchantStore, Language); optinCustomer(PersistableCustomerOptin, MerchantStore); resetPassword(Customer, MerchantStore, Language); getCustomerByNick(String, MerchantStore, Language): ReadableCustomer; deleteByNick(String); delete(Customer); getListByStore(MerchantStore, CustomerCriteria, Language): ReadableCustomerList; createCustomerReview(Long, PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; updateCustomerReview(Long, Long, PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; deleteById(Long); updateAddress(PersistableCustomer, MerchantStore); updateAddress(String, PersistableCustomer, MerchantStore); update(String, PersistableCustomer, MerchantStore): PersistableCustomer; passwordMatch(String, Customer): boolean; changePassword(Customer, String)
- **facade.OrderFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java) : facade.OrderFacade
  methods: initializeOrder(MerchantStore, Customer, ShoppingCart, Language): ShopOrder; calculateOrderTotal(MerchantStore, ShopOrder, Language): OrderTotalSummary; calculateOrderTotal(MerchantStore, com.salesmanager.shop.model.order.v0.PersistableOrder, Language): OrderTotalSummary; processOrder(ShopOrder, Customer, MerchantStore, Language): Order — Submitted object must be valided prior to the invocation of this method; processOrder(ShopOrder, Customer, Transaction, MerchantStore, Language): Order; initEmptyCustomer(MerchantStore): Customer; refreshOrder(ShopOrder, MerchantStore, Customer, ShoppingCart, Language); getShippingQuote(PersistableCustomer, ShoppingCart, ShopOrder, MerchantStore, Language): ShippingQuote; getShipToCountry(MerchantStore, Language): List<Country>; getShippingSummary(ShippingQuote, MerchantStore, Language): ShippingSummary — ShippingSummary contains the subset of information of a ShippingQuote; validateOrder(ShopOrder, BindingResult, Map<String, String>, MerchantStore, Locale); getReadableOrderList(MerchantStore, Customer, int, int, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList; getReadableOrderList(OrderCriteria, MerchantStore): com.salesmanager.shop.model.order.v0.ReadableOrderList; getShippingQuote(Customer, ShoppingCart, com.salesmanager.shop.model.order.v0.PersistableOrder, MerchantStore, Language): ShippingQuote; getReadableOrderList(MerchantStore, int, int, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList; getReadableOrder(Long, MerchantStore, Language): com.salesmanager.shop.model.order.v0.ReadableOrder; getShippingQuote(Customer, ShoppingCart, MerchantStore, Language): ShippingQuote; processOrder(com.salesmanager.shop.model.order.v1.PersistableOrder, Customer, MerchantStore, Language, Locale): Order — Process order from api; getCapturableOrderList(MerchantStore, Date, Date, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList; captureOrder(MerchantStore, Order, Customer, Language): ReadableTransaction; getReadableOrderHistory(Long, MerchantStore, Language): List<ReadableOrderStatusHistory>; createOrderStatus(PersistableOrderStatusHistory, Long, MerchantStore); updateOrderCustomre(Long, PersistableCustomer, MerchantStore); nextTransaction(Long, MerchantStore): TransactionType; listTransactions(Long, MerchantStore): List<ReadableTransaction>; updateOrderStatus(Order, OrderStatus, MerchantStore)
- **ShippingFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/shipping/facade/ShippingFacadeImpl.java) : ShippingFacade
  methods: getExpeditionConfiguration(MerchantStore, Language): ExpeditionConfiguration; saveExpeditionConfiguration(ExpeditionConfiguration, MerchantStore); getShippingOrigin(MerchantStore): ReadableAddress; saveShippingOrigin(PersistableAddress, MerchantStore); createPackage(PackageDetails, MerchantStore); getPackage(String, MerchantStore): PackageDetails; listPackages(MerchantStore): List<PackageDetails>; updatePackage(String, PackageDetails, MerchantStore); deletePackage(String, MerchantStore); shipToCountry(MerchantStore, Language): List<ReadableCountry>
- **facade.ShoppingCartFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java) : facade.ShoppingCartFacade
  methods: deleteShoppingCart(Long, MerchantStore); deleteShoppingCart(String, MerchantStore); addItemsToShoppingCart(ShoppingCartData, ShoppingCartItem, MerchantStore, Language, Customer): ShoppingCartData; createCartModel(String, MerchantStore, Customer): ShoppingCart; getShoppingCartData(Customer, MerchantStore, String, Language): ShoppingCartData; getShoppingCartData(ShoppingCart, Language): ShoppingCartData; removeCartItem(Long, String, MerchantStore, Language): ShoppingCartData; updateCartItem(Long, String, long, MerchantStore, Language): ShoppingCartData; updateCartItems(Optional<String>, List<ShoppingCartItem>, MerchantStore, Language): ShoppingCartData; getShoppingCartData(String, MerchantStore, Language): ShoppingCartData; getShoppingCartModel(String, MerchantStore): ShoppingCart; getShoppingCartModel(Customer, MerchantStore): ShoppingCart; saveOrUpdateShoppingCart(ShoppingCart); getCart(Customer, MerchantStore, Language): ReadableShoppingCart; addToCart(PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart; removeShoppingCartItem(String, String, MerchantStore, Language, boolean): ReadableShoppingCart; readableCart(ShoppingCart, MerchantStore, Language): ReadableShoppingCart; addToCart(Customer, PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart; modifyCart(String, PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart; modifyCartMulti(String, List<PersistableShoppingCartItem>, MerchantStore, Language): ReadableShoppingCart; getById(Long, MerchantStore, Language): ReadableShoppingCart; getShoppingCartModel(Long, MerchantStore): ShoppingCart; getByCode(String, MerchantStore, Language): ReadableShoppingCart; setOrderId(String, Long, MerchantStore); modifyCart(String, String, MerchantStore, Language): ReadableShoppingCart
- **StoreFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/store/facade/StoreFacadeImpl.java) : StoreFacade
  methods: getByCode(HttpServletRequest): MerchantStore; get(String): MerchantStore; getByCode(String, String): ReadableMerchantStore; getFullByCode(String, String): ReadableMerchantStore; getByCode(String, Language): ReadableMerchantStore; getFullByCode(String, Language): ReadableMerchantStore; existByCode(String): boolean; create(PersistableMerchantStore); update(PersistableMerchantStore); getByCriteria(MerchantStoreCriteria, Language): ReadableMerchantStoreList; delete(String); getBrand(String): ReadableBrand; deleteLogo(String); getByCode(String): MerchantStore; addStoreLogo(String, InputContentFile); createBrand(String, PersistableBrand); getChildStores(Language, String, int, int): ReadableMerchantStoreList; findAll(MerchantStoreCriteria, Language, int, int): ReadableMerchantStoreList; getMerchantStoreNames(MerchantStoreCriteria): List<ReadableMerchantStore>; supportedLanguages(MerchantStore): List<Language>
- **CategoryFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/category/CategoryFacadeImpl.java) : CategoryFacade
  methods: getCategoryHierarchy(MerchantStore, ListCriteria, int, Language, List<String>, int, int): ReadableCategoryList; existByCode(MerchantStore, String): boolean; saveCategory(MerchantStore, PersistableCategory): PersistableCategory; getById(MerchantStore, Long, Language): ReadableCategory; deleteCategory(Category); getByCode(MerchantStore, String, Language): ReadableCategory; getCategoryByFriendlyUrl(MerchantStore, String, Language): ReadableCategory; deleteCategory(Long, MerchantStore); categoryProductVariants(Long, MerchantStore, Language): List<ReadableProductVariant>; move(Long, Long, MerchantStore); getByCode(String, MerchantStore): Category; setVisible(PersistableCategory, MerchantStore); listByProduct(MerchantStore, Long, Language): ReadableCategoryList
- **ContentFacadeImpl** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/content/ContentFacadeImpl.java) : ContentFacade
  methods: getContentFolder(String, MerchantStore): ContentFolder; absolutePath(MerchantStore, String): String; delete(MerchantStore, String, String); getContentPages(MerchantStore, Language, int, int): ReadableEntityList<ReadableContentPage>; getContentPage(String, MerchantStore, Language): ReadableContentPage; getContentBoxes(ContentType, String, MerchantStore, Language, int, int): ReadableEntityList<ReadableContentBox>; getContentBoxes(ContentType, MerchantStore, Language, int, int): ReadableEntityList<ReadableContentBox>; addContentFile(ContentFile, String); getContentBox(String, MerchantStore, Language): ReadableContentBox; saveContentPage(PersistableContentPage, MerchantStore, Language): Long; saveContentBox(PersistableContentBox, MerchantStore, Language): Long; addContentFiles(List<ContentFile>, String); delete(MerchantStore, Long); getContent(String, MerchantStore, Language): ReadableContentFull; getContents(Optional<String>, MerchantStore, Language): List<ReadableContentEntity>; getContentPageByName(String, MerchantStore, Language): ReadableContentPage; renameFile(MerchantStore, FileContentType, String, String); download(MerchantStore, FileContentType, String): OutputContentFile; updateContentPage(Long, PersistableContentPage, MerchantStore, Language); deleteContent(Long, MerchantStore); updateContentBox(Long, PersistableContentBox, MerchantStore, Language); codeExist(String, String, MerchantStore): boolean
- **ProductCommonFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductCommonFacadeImpl.java) : ProductCommonFacade — Version 1 Product management Version 2 Recommends using productVariant
  methods: saveProduct(MerchantStore, PersistableProduct, Language): Long; updateProduct(MerchantStore, PersistableProduct, Language); getProduct(MerchantStore, Long, Language): ReadableProduct; updateProductPrice(ReadableProduct, ProductPriceEntity, Language): ReadableProduct; updateProductQuantity(ReadableProduct, int, Language): ReadableProduct; deleteProduct(Product); addProductToCategory(Category, Product, Language): ReadableProduct; removeProductFromCategory(Category, Product, Language): ReadableProduct; getProductByCode(MerchantStore, String, Language): ReadableProduct; saveOrUpdateReview(PersistableProductReview, MerchantStore, Language); deleteReview(ProductReview, MerchantStore, Language); getProductReviews(Product, MerchantStore, Language): List<ReadableProductReview>; update(Long, LightPersistableProduct, MerchantStore, Language); exists(String, MerchantStore): boolean; deleteProduct(Long, MerchantStore); getProduct(Long, MerchantStore): Product; update(String, LightPersistableProduct, MerchantStore, Language)
- **ProductOptionFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductOptionFacadeImpl.java) : ProductOptionFacade
  methods: saveOption(PersistableProductOptionEntity, MerchantStore, Language): ReadableProductOptionEntity; deleteOption(Long, MerchantStore); deleteOptionValue(Long, MerchantStore); optionValues(MerchantStore, Language, String, int, int): ReadableProductOptionValueList; options(MerchantStore, Language, String, int, int): ReadableProductOptionList; getOption(Long, MerchantStore, Language): ReadableProductOptionEntity; optionExists(String, MerchantStore): boolean; optionValueExists(String, MerchantStore): boolean; saveOptionValue(PersistableProductOptionValue, MerchantStore, Language): ReadableProductOptionValue; getOptionValue(Long, MerchantStore, Language): ReadableProductOptionValue; saveAttribute(Long, PersistableProductAttribute, MerchantStore, Language): ReadableProductAttributeEntity; getAttribute(Long, Long, MerchantStore, Language): ReadableProductAttributeEntity; getAttributesList(Long, MerchantStore, Language, int, int): ReadableProductAttributeList; deleteAttribute(Long, Long, MerchantStore); addOptionValueImage(MultipartFile, Long, MerchantStore, Language); removeOptionValueImage(Long, MerchantStore, Language); createAttributes(List<PersistableProductAttribute>, Long, MerchantStore): List<CodeEntity>; updateAttributes(List<PersistableProductAttribute>, Long, MerchantStore)
- **UserFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java) : UserFacade
  methods: findByUserName(String, String, Language): ReadableUser; findPermissionsByGroups(List<Integer>): List<ReadablePermission>; authorizedStore(String, String): boolean; authorizedGroup(String, List<String>); authenticatedUser(): String; create(PersistableUser, MerchantStore): ReadableUser; getByCriteria(Language, String, Criteria): ReadableUserList; delete(Long, String); update(Long, String, MerchantStore, PersistableUser): ReadableUser; changePassword(Long, String, UserPassword); listByCriteria(UserCriteria, int, int, Language): ReadableUserList; authorizedGroups(String, PersistableUser); userInRoles(String, List<String>): boolean; updateEnabled(MerchantStore, PersistableUser); authorizeStore(MerchantStore, String): boolean; findById(Long, MerchantStore, Language): ReadableUser; findByUserName(String): ReadableUser; sendResetPasswordEmail(ReadableUser, MerchantStore, Language); requestPasswordReset(String, String, MerchantStore, Language); verifyPasswordRequestToken(String, String); resetPassword(String, String, String)
- **EmailTemplatesUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/EmailTemplatesUtils.java)
  methods: sendOrderEmail(String, Customer, Order, Locale, Language, MerchantStore, String) — Sends an email to the customer after a completed order; sendRegistrationEmail(PersistableCustomer, MerchantStore, Locale, String) — Sends an email to the customer after registration; sendContactEmail(ContactForm, MerchantStore, Locale, String); sendUpdateOrderStatusEmail(Customer, Order, OrderStatusHistory, MerchantStore, Locale, String) — Send an email to the customer with last order status; sendOrderDownloadEmail(Customer, Order, MerchantStore, Locale, String) — Send download email instructions to customer; changePasswordNotificationEmail(Customer, MerchantStore, Locale, String) — Sends a change password notification email to the Customer
- (budget) 1157 more types omitted: category.Category, ProductPriceUtils, ResourceNotFoundException, ShoppingCartServiceImpl, Mapper, ContentServiceImpl, attribute.ProductAttribute, price.ProductPrice, IntegrationConfiguration, ProductServiceImpl, UserFacade, shoppingcart.ShoppingCart, SearchService

## Possibly unused (no static references; check reflection, DI, config before deleting)
- type ProductAttributeEvent (sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/ProductAttributeEvent.java)
- type constants.Constants (sm-core/src/main/java/com/salesmanager/core/business/constants/Constants.java)
- type ShippingConstants (sm-core/src/main/java/com/salesmanager/core/business/constants/ShippingConstants.java)
- type SystemConstants (sm-core/src/main/java/com/salesmanager/core/business/constants/SystemConstants.java)
- type ContentImageGet (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ContentImageGet.java)
- type ContentImageRemove (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ContentImageRemove.java)
- type GCPDownloadsManagerImpl (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/gcp/GCPDownloadsManagerImpl.java)
- type ImagePut (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ImagePut.java)
- type ShippingDistancePreProcessorImpl (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/ShippingDistancePreProcessorImpl.java)
- type MarketPlaceService (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/marketplace/MarketPlaceService.java)
- type ZoneTransient (sm-core/src/main/java/com/salesmanager/core/business/services/reference/zone/ZoneTransient.java)
- type EntityPopulator (sm-core/src/main/java/com/salesmanager/core/business/utils/EntityPopulator.java)
- type ProductUtils (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductUtils.java)
- type ProductQueryBuilder (sm-core/src/main/java/com/salesmanager/core/business/utils/query/ProductQueryBuilder.java)
- type SchemaConstant (sm-core-model/src/main/java/com/salesmanager/core/constants/SchemaConstant.java)
- type ProductOptionType (sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionType.java)
- type CustomerOptionType (sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionType.java)
- type BasicPayment (sm-core-model/src/main/java/com/salesmanager/core/model/payments/BasicPayment.java)
- type Secrets (sm-core-model/src/main/java/com/salesmanager/core/model/security/Secrets.java)
- type system.Module (sm-core-model/src/main/java/com/salesmanager/core/model/system/Module.java)
- type constants.Constants (sm-core-modules/src/main/java/com/salesmanager/core/modules/constants/Constants.java)
- type UserServicesImpl (sm-shop/src/main/java/com/salesmanager/shop/admin/security/UserServicesImpl.java)
- type ApplicationConstants (sm-shop/src/main/java/com/salesmanager/shop/constants/ApplicationConstants.java)
- type constants.Constants (sm-shop/src/main/java/com/salesmanager/shop/constants/Constants.java)
- type EmailConstants (sm-shop/src/main/java/com/salesmanager/shop/constants/EmailConstants.java)
- type InitData (sm-shop/src/main/java/com/salesmanager/shop/init/data/InitData.java)
- type PageInformation (sm-shop/src/main/java/com/salesmanager/shop/model/shop/PageInformation.java)
- type CustomerOptionPopulator (sm-shop/src/main/java/com/salesmanager/shop/populator/customer/CustomerOptionPopulator.java)
- type ReadableCustomerOptionPopulator (sm-shop/src/main/java/com/salesmanager/shop/populator/customer/ReadableCustomerOptionPopulator.java)
- type ControllerConstants (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- ... 40 more types (graph.json)
- method DroolsBeanFactory.getDrlFromExcel (sm-core/src/main/java/com/salesmanager/core/business/configuration/DroolsBeanFactory.java:101)
- method infinispan.CmsStaticContentFileManagerImpl.stopFileManager (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/infinispan/CmsStaticContentFileManagerImpl.java:55)
- method infinispan.CmsStaticContentFileManagerImpl.getFolder (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/infinispan/CmsStaticContentFileManagerImpl.java:365)
- method S3ProductContentFileManager.getName (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/aws/S3ProductContentFileManager.java:334)
- method infinispan.CmsImageFileManagerImpl.stopFileManager (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/infinispan/CmsImageFileManagerImpl.java:63)
- method PayPalExpressCheckoutPayment.initPaypalTransaction (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/PayPalExpressCheckoutPayment.java:149)
- method PayPalRestPayment.getAccessToken (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/PayPalRestPayment.java:230)
- method UPSParsedElements.addOption (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/UPSShippingQuote.java:652)
- method USPSParsedElements.addOption (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/USPSShippingQuote.java:704)
- method MerchantLogRepository.findByStore (sm-core/src/main/java/com/salesmanager/core/business/repositories/system/MerchantLogRepository.java:12)
- method GroupRepository.findById (sm-core/src/main/java/com/salesmanager/core/business/repositories/user/GroupRepository.java:15)
- method ProductImageServiceImpl.addProductImageDescription (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/image/ProductImageServiceImpl.java:118)
- method ZonesLoader.loadFileContent (sm-core/src/main/java/com/salesmanager/core/business/services/reference/loader/ZonesLoader.java:139)
- method AjaxResponse.addDataEntry (sm-core/src/main/java/com/salesmanager/core/business/utils/ajax/AjaxResponse.java:41)
- method AjaxResponse.addEntry (sm-core/src/main/java/com/salesmanager/core/business/utils/ajax/AjaxResponse.java:45)
- method AjaxResponse.addValidationMessage (sm-core/src/main/java/com/salesmanager/core/business/utils/ajax/AjaxResponse.java:59)
- method CacheUtils.getCacheKeys (sm-core/src/main/java/com/salesmanager/core/business/utils/CacheUtils.java:52)
- method CacheUtils.shutDownCache (sm-core/src/main/java/com/salesmanager/core/business/utils/CacheUtils.java:80)
- method ProductImageCropUtils.getCroppedImage (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductImageCropUtils.java:155)
- method ProductImageSizeUtils.resize (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductImageSizeUtils.java:30)
- method ProductImageSizeUtils.resizeWithHint (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductImageSizeUtils.java:59)
- method ProductPriceUtils.getPrice (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:62)
- method ProductPriceUtils.getFinalPrice (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:180)
- method ProductPriceUtils.getFormatedAmountWithCurrency (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:372)
- method ProductPriceUtils.getFormatedAmountWithCurrency (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:400)
- method ProductPriceUtils.getOrderProductTotalPrice (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:496)
- method ProductPriceUtils.hasDiscount (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:510)
- method SecurityGroupsBuilder.addPermission (sm-core/src/main/java/com/salesmanager/core/business/utils/SecurityGroupsBuilder.java:51)
- method UserConnectionPK.equals (sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnectionPK.java:48)
- method UserConnectionPK.hashCode (sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnectionPK.java:59)
- ... 61 more methods (graph.json)
## Most-called methods
- Entity.setId: 169 callers
- Description.setName: 69 callers
- SalesManagerEntityService.getById: 68 callers
- Description.setLanguage: 64 callers
- SalesManagerEntityService.create: 49 callers
- SalesManagerEntityService.delete: 46 callers
- CloneUtils.clone: 42 callers
- NamedEntity.setName: 41 callers
- ShopEntity.setLanguage: 40 callers
- LanguageService.getByCode: 37 callers
## Analysis gaps
- unresolved call receivers (top): i.getId x9, urn.ebay.apis.eBLBaseComponents.CurrencyCodeType.fromValue x9, i.getId().longValue x8, desc.getLanguage x8, desc.getLanguage().getCode x8, desc.getLanguage().getCode().equals x8, d.getLanguage x6, group.getGroupName x6, p.getCode x5, getClass().getName x4

</digest>

<data_access>
- DELETE /api/v1/auth/customer `CustomerApi.delete`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads -
- DELETE /api/v1/cart/{code}/product/{sku} `ShoppingCartApi.deleteCartItem`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE
- DELETE /api/v1/private/catalog/{id} `CatalogApi.deleteCatalog`: writes CATALOG, CATALOG_ENTRY; only reads -
- DELETE /api/v1/private/catalog/{id}/entry/{entryId} `CatalogApi.removeCatalogEntry`: writes CATALOG_ENTRY; only reads -
- DELETE /api/v1/private/category/{id} `CategoryApi.delete`: writes CATEGORY, CATEGORY_DESCRIPTION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT; only reads LANGUAGE, PERMISSION, USERS
- DELETE /api/v1/private/content/box/{id} `ContentApi.deleteBox`: writes CONTENT, CONTENT_DESCRIPTION; only reads -
- DELETE /api/v1/private/content/page/{id} `ContentApi.deletePage`: writes CONTENT, CONTENT_DESCRIPTION; only reads -
- DELETE /api/v1/private/content/{id} `ContentApi.deleteContent`: writes CONTENT, CONTENT_DESCRIPTION; only reads -
- DELETE /api/v1/private/customer/{id} `CustomerApi.delete`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads LANGUAGE, PERMISSION, USERS
- DELETE /api/v1/private/customers/{id}/reviews/{reviewId} `CustomerReviewApi.delete`: writes CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION; only reads -
- DELETE /api/v1/private/manufacturer/{id} `ProductManufacturerApi.delete`: writes MANUFACTURER, MANUFACTURER_DESCRIPTION; only reads -
- DELETE /api/v1/private/product/image/{id} `ProductImageApi.deleteImage`: writes PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION; only reads -
- DELETE /api/v1/private/product/option/value/{id} `ProductAttributeOptionApi.deleteOptionValue`: writes PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION; only reads -
- DELETE /api/v1/private/product/option/value/{id}/image `ProductAttributeOptionApi.removeOptionValueImage`: writes PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION; only reads -
- DELETE /api/v1/private/product/option/{optionId} `ProductAttributeOptionApi.deleteOption`: writes PRODUCT_ATTRIBUTE, PRODUCT_OPTION, PRODUCT_OPTION_DESC; only reads -
- DELETE /api/v1/private/product/property/set/{id} `ProductPropertySetApi.delete`: writes PRODUCT_OPTION_SET; only reads -
- DELETE /api/v1/private/product/type/{id} `ProductTypeApi.delete`: writes PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION; only reads -
- DELETE /api/v1/private/product/{id} `ProductApi.delete`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT; only reads -
- DELETE /api/v1/private/product/{id}/attribute/{attributeId} `ProductAttributeOptionApi.deleteAttribute`: writes PRODUCT_ATTRIBUTE; only reads -
- DELETE /api/v1/private/product/{id}/image/{imageId} `ProductImageApi.deleteImage`: writes PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION; only reads -
- DELETE /api/v1/private/product/{productId}/category/{categoryId} `ProductApi.removeProductFromCategory`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads CATEGORY, CATEGORY_DESCRIPTION
- DELETE /api/v1/private/product/{productId}/inventory/{id} `ProductInventoryApi.delete`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION; only reads -
- DELETE /api/v1/private/product/{sku}/price/{priceId} `ProductPriceApi.delete`: writes PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION; only reads -
- DELETE /api/v1/private/products/{id}/reviews/{reviewid} `ProductReviewApi.delete`: writes PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION; only reads -
- DELETE /api/v1/private/products/{productId}/group/{code} `ProductGroupApi.removeProductFromGroup`: writes PRODUCT_RELATIONSHIP; only reads PRODUCT
- DELETE /api/v1/private/shipping/package/{code} `ShippingConfigurationApi.deletePackage`: writes MERCHANT_CONFIGURATION; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, USERS
- DELETE /api/v1/private/store/{code} `MerchantStoreApi.delete`: writes MERCHANT_STORE; only reads LANGUAGE, PERMISSION, USERS
- DELETE /api/v1/private/store/{code}/marketing/logo `MerchantStoreApi.deleteStoreLogo`: writes MERCHANT_STORE; only reads LANGUAGE, PERMISSION, USERS
- DELETE /api/v1/private/tax/class/{id} `TaxClassApi.delete`: writes TAX_CLASS; only reads -
- DELETE /api/v1/private/tax/rate/{id} `TaxRatesApi.delete`: writes TAX_RATE, TAX_RATE_DESCRIPTION; only reads -
- DELETE /api/v1/private/user/{id} `UserApi.delete`: writes USERS; only reads LANGUAGE, MERCHANT_STORE, PERMISSION
- DELETE /api/v1/products/group/{code} `ProductGroupApi.deleteGroup`: writes PRODUCT_RELATIONSHIP; only reads -
- DELETE /api/v2/private/product/productVariantGroup/{id} `ProductVariantGroupApi.delete`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- DELETE /api/v2/private/product/productVariantGroup/{id}/image/{imageId} `ProductVariantGroupApi.removeImage`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- DELETE /api/v2/private/product/variation/{variationId} `ProductVariationApi.delete`: writes PRODUCT_VARIATION; only reads -
- DELETE /api/v2/private/product/{id} `ProductApiV2.deleteV2`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT; only reads -
- DELETE /api/v2/private/product/{id}/variant/{variantId} `ProductVariantApi.delete`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT; only reads -
- GET /api/v1/auth/cart/{code}/shipping `OrderShippingApi.shipping`: writes MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads COUNTRY, CUSTOMER, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT, SHIPING_ORIGIN
- GET /api/v1/auth/cart/{id}/total `OrderTotalApi.payment`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads CUSTOMER, MERCHANT_CONFIGURATION, PRODUCT, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE
- GET /api/v1/auth/customer/cart `ShoppingCartApi.getByCustomer`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads CUSTOMER, MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE
- GET /api/v1/auth/customer/{id}/cart `ShoppingCartApi.getByCustomer`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads CUSTOMER, MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE
- GET /api/v1/cart/{code} `ShoppingCartApi.getByCode`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE
- GET /api/v1/cart/{code}/total `OrderTotalApi.calculateTotal`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads MERCHANT_CONFIGURATION, PRODUCT, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE
- PATCH /api/v1/auth/customer `CustomerApi.update`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads COUNTRY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, ZONE
- PATCH /api/v1/auth/customer/address `CustomerApi.updateAuthUserAddress`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads COUNTRY, ZONE
- PATCH /api/v1/private/catalog/{id} `CatalogApi.updateCatalog`: writes CATALOG, CATALOG_ENTRY; only reads -
- PATCH /api/v1/private/category/{id}/visible `CategoryApi.updateVisible`: writes CATEGORY, CATEGORY_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- PATCH /api/v1/private/customer/{id}/address `CustomerApi.updateAddress`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads COUNTRY, ZONE
- PATCH /api/v1/private/orders/{id}/customer `OrderApi.updateOrderCustomer`: writes ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL; only reads COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE
- PATCH /api/v1/private/product/{id} `ProductApi.update`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads -
- PATCH /api/v1/private/product/{id}/image/{imageId} `ProductImageApi.imageDetails`: writes PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION; only reads PRODUCT
- PATCH /api/v1/private/products/group/{code} `ProductGroupApi.updateGroup`: writes PRODUCT_RELATIONSHIP; only reads -
- PATCH /api/v1/private/user/{id}/enabled `UserApi.updateEnabled`: writes USERS; only reads LANGUAGE, MERCHANT_STORE, PERMISSION
- PATCH /api/v1/private/user/{id}/password `UserApi.password`: writes USERS; only reads -
- PATCH /api/v2/private/product/{sku} `ProductApiV2.update`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads -
- POST /api/v1/auth/cart/{code}/checkout `OrderApi.checkout`: writes CUSTOMER, CUSTOMER_ATTRIBUTE, MERCHANT_LOG, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION; only reads COUNTRY, CURRENCY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT_DIGITAL, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE, ZONE
- POST /api/v1/auth/cart/{code}/payment/init `OrderPaymentApi.init`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION; only reads CUSTOMER, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT
- POST /api/v1/auth/customer/password `AuthenticateCustomerApi.changePassword`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads MERCHANT_STORE
- POST /api/v1/cart `ShoppingCartApi.addToCart`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE
- POST /api/v1/cart/{code}/checkout `OrderApi.checkout`: writes CUSTOMER, CUSTOMER_ATTRIBUTE, MERCHANT_LOG, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION; only reads COUNTRY, CURRENCY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT_DIGITAL, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE, ZONE
- POST /api/v1/cart/{code}/multi `ShoppingCartApi.modifyCart`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE
- POST /api/v1/cart/{code}/payment/init `OrderPaymentApi.init`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION; only reads MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT
- POST /api/v1/cart/{code}/promo/{promo} `ShoppingCartApi.modifyCart`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE
- POST /api/v1/cart/{code}/shipping `OrderShippingApi.shipping`: writes MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads COUNTRY, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT, SHIPING_ORIGIN
- POST /api/v1/customer/password/reset/request `ResetCustomerPasswordApi.passwordResetRequest`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads MERCHANT_CONFIGURATION
- POST /api/v1/customer/register `AuthenticateCustomerApi.register`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads COUNTRY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, SM_GROUP, ZONE
- POST /api/v1/customer/{store}/password/{token} `ResetCustomerPasswordApi.changePassword`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads -
- POST /api/v1/newsletter `CustomerNewsletterApi.create`: writes CUSTOMER_OPTIN; only reads OPTIN
- POST /api/v1/private/catalog `CatalogApi.createCatalog`: writes CATALOG, CATALOG_ENTRY; only reads COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE
- POST /api/v1/private/catalog/{id} `CatalogApi.addCatalogEntry`: writes CATALOG_ENTRY; only reads CATALOG, COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE
- POST /api/v1/private/category `CategoryApi.create`: writes CATEGORY, CATEGORY_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- POST /api/v1/private/content/box `ContentApi.createBox`: writes CONTENT, CONTENT_DESCRIPTION; only reads LANGUAGE
- POST /api/v1/private/content/page `ContentApi.createPage`: writes CONTENT, CONTENT_DESCRIPTION; only reads LANGUAGE
- POST /api/v1/private/customer `CustomerApi.create`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads COUNTRY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, MERCHANT_CONFIGURATION, SM_GROUP, ZONE
- POST /api/v1/private/customers/{id}/reviews `CustomerReviewApi.create`: writes CUSTOMER, CUSTOMER_ATTRIBUTE, CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION; only reads LANGUAGE
- POST /api/v1/private/manufacturer `ProductManufacturerApi.create`: writes MANUFACTURER, MANUFACTURER_DESCRIPTION; only reads LANGUAGE
- POST /api/v1/private/modules/payment `PaymentApi.configure`: writes MERCHANT_CONFIGURATION; only reads MODULE_CONFIGURATION
- POST /api/v1/private/modules/shipping `ShippingConfigurationApi.configure`: writes MERCHANT_CONFIGURATION; only reads MODULE_CONFIGURATION
- POST /api/v1/private/optin `OptinApi.create`: writes OPTIN; only reads -
- POST /api/v1/private/orders/{id}/history `OrderStatusHistoryApi.create`: writes ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, USERS
- POST /api/v1/private/product `ProductApi.create`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE, PRODUCT_VARIATION
- POST /api/v1/private/product/option `ProductAttributeOptionApi.createOption`: writes PRODUCT_OPTION, PRODUCT_OPTION_DESC; only reads LANGUAGE
- POST /api/v1/private/product/option/value `ProductAttributeOptionApi.createOptionValue`: writes PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION; only reads LANGUAGE
- POST /api/v1/private/product/option/value/{id}/image `ProductAttributeOptionApi.addOptionValueImage`: writes PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION; only reads -
- POST /api/v1/private/product/property/set `ProductPropertySetApi.create`: writes PRODUCT_OPTION_SET; only reads PRODUCT_OPTION, PRODUCT_OPTION_VALUE, PRODUCT_TYPE
- POST /api/v1/private/product/type `ProductTypeApi.create`: writes PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION; only reads LANGUAGE
- POST /api/v1/private/product/{id}/attribute `ProductAttributeOptionApi.createAttribute`: writes PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION; only reads LANGUAGE, PRODUCT, PRODUCT_OPTION
- POST /api/v1/private/product/{id}/attributes `ProductAttributeOptionApi.createAttributes`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads LANGUAGE, PRODUCT_OPTION
- POST /api/v1/private/product/{id}/image `ProductImageApi.uploadImage`: writes PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION; only reads PRODUCT
- POST /api/v1/private/product/{productId}/category/{categoryId} `ProductApi.addProductToCategory`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads CATEGORY, CATEGORY_DESCRIPTION
- POST /api/v1/private/product/{productId}/inventory `ProductInventoryApi.create`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION; only reads COUNTRY, LANGUAGE, PRODUCT, PRODUCT_VARIANT, ZONE
- POST /api/v1/private/product/{sku}/inventory/{inventoryId}/price `ProductPriceApi.save`: writes PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION; only reads LANGUAGE, PRODUCT, PRODUCT_AVAILABILITY
- POST /api/v1/private/product/{sku}/price `ProductPriceApi.save`: writes PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION; only reads LANGUAGE, PRODUCT, PRODUCT_AVAILABILITY
- POST /api/v1/private/products/group `ProductGroupApi.creteGroup`: writes PRODUCT_RELATIONSHIP; only reads -
- POST /api/v1/private/products/{id}/reviews `ProductReviewApi.create`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT; only reads CUSTOMER, LANGUAGE
- POST /api/v1/private/products/{productId}/group/{code} `ProductGroupApi.addProductToGroup`: writes PRODUCT_RELATIONSHIP; only reads PRODUCT
- POST /api/v1/private/shipping/expedition `ShippingExpeditionApi.saveExpedition`: writes MERCHANT_CONFIGURATION; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, USERS
- POST /api/v1/private/shipping/origin `ShippingConfigurationApi.saveShippingOrigin`: writes SHIPING_ORIGIN; only reads COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE
- POST /api/v1/private/shipping/package `ShippingConfigurationApi.createPackage`: writes MERCHANT_CONFIGURATION; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, USERS
- POST /api/v1/private/store `MerchantStoreApi.create`: writes MERCHANT_STORE; only reads COUNTRY, CURRENCY, LANGUAGE, PERMISSION, USERS, ZONE
- POST /api/v1/private/store/{code}/marketing `MerchantStoreApi.saveStoreMarketing`: writes MERCHANT_CONFIGURATION; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, USERS
- POST /api/v1/private/store/{code}/marketing/logo `MerchantStoreApi.addLogo`: writes MERCHANT_STORE; only reads LANGUAGE, PERMISSION, USERS
- POST /api/v1/private/tax/class `TaxClassApi.create`: writes TAX_CLASS; only reads -
- POST /api/v1/private/tax/rate `TaxRatesApi.create`: writes TAX_RATE, TAX_RATE_DESCRIPTION; only reads COUNTRY, LANGUAGE, TAX_CLASS, ZONE
- POST /api/v1/private/user `UserApi.create`: writes USERS; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, SM_GROUP
- POST /api/v1/user/password/reset/request `ResetUserPasswordApi.passwordResetRequest`: writes USERS; only reads MERCHANT_CONFIGURATION
- POST /api/v1/user/{store}/password/{token} `ResetUserPasswordApi.changePassword`: writes USERS; only reads -
- POST /api/v2/private/product `ProductApiV2.createV2`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_OPTION, PRODUCT_TYPE
- POST /api/v2/private/product/inventory `ProductApiV2.create`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE, PRODUCT_VARIATION
- POST /api/v2/private/product/productVariantGroup `ProductVariantGroupApi.create`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- POST /api/v2/private/product/productVariantGroup/{id}/image `ProductVariantGroupApi.addImage`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- POST /api/v2/private/product/variation `ProductVariationApi.create`: writes PRODUCT_VARIATION; only reads PRODUCT_OPTION, PRODUCT_OPTION_VALUE
- POST /api/v2/private/product/{productId}/variant `ProductVariantApi.create`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT; only reads LANGUAGE, PERMISSION, PRODUCT, PRODUCT_VARIATION, USERS
- POST /services/private/system/module `SystemRESTController.createOrUpdateModule`: writes MODULE_CONFIGURATION; only reads -
- PUT /api/v1/cart/{code} `ShoppingCartApi.modifyCart`: writes SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM; only reads MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE
- PUT /api/v1/private/category/{id} `CategoryApi.update`: writes CATEGORY, CATEGORY_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- PUT /api/v1/private/category/{id}/move/{parent} `CategoryApi.move`: writes CATEGORY, CATEGORY_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- PUT /api/v1/private/content/box/{id} `ContentApi.updateBox`: writes CONTENT, CONTENT_DESCRIPTION; only reads LANGUAGE
- PUT /api/v1/private/content/page/{id} `ContentApi.updatePage`: writes CONTENT, CONTENT_DESCRIPTION; only reads LANGUAGE
- PUT /api/v1/private/customer/{id} `CustomerApi.update`: writes CUSTOMER, CUSTOMER_ATTRIBUTE; only reads COUNTRY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, ZONE
- PUT /api/v1/private/manufacturer/{id} `ProductManufacturerApi.update`: writes MANUFACTURER, MANUFACTURER_DESCRIPTION; only reads LANGUAGE
- PUT /api/v1/private/orders/{id}/status `OrderApi.updateOrderStatus`: writes ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, USERS
- PUT /api/v1/private/product/option/value/{id} `ProductAttributeOptionApi.updateOptionValue`: writes PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION; only reads LANGUAGE
- PUT /api/v1/private/product/option/{optionId} `ProductAttributeOptionApi.updateOption`: writes PRODUCT_OPTION, PRODUCT_OPTION_DESC; only reads LANGUAGE
- PUT /api/v1/private/product/property/set/{id} `ProductPropertySetApi.update`: writes PRODUCT_OPTION_SET; only reads PRODUCT_OPTION, PRODUCT_OPTION_VALUE, PRODUCT_TYPE
- PUT /api/v1/private/product/type/{id} `ProductTypeApi.update`: writes PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION; only reads LANGUAGE
- PUT /api/v1/private/product/{id} `ProductApi.update`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE, PRODUCT_VARIATION
- PUT /api/v1/private/product/{id}/attribute/{attributeId} `ProductAttributeOptionApi.updateAttribute`: writes PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION; only reads LANGUAGE, PRODUCT, PRODUCT_OPTION
- PUT /api/v1/private/product/{productId}/inventory/{id} `ProductInventoryApi.update`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION; only reads LANGUAGE, PRODUCT, PRODUCT_VARIANT
- PUT /api/v1/private/product/{sku}/inventory/{inventoryId}/price/{priceId} `ProductPriceApi.edit`: writes PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION; only reads LANGUAGE, PRODUCT, PRODUCT_AVAILABILITY
- PUT /api/v1/private/products/{id}/reviews/{reviewid} `ProductReviewApi.update`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT; only reads CUSTOMER, LANGUAGE
- PUT /api/v1/private/shipping/package/{code} `ShippingConfigurationApi.updatePackage`: writes MERCHANT_CONFIGURATION; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, USERS
- PUT /api/v1/private/store/{code} `MerchantStoreApi.update`: writes MERCHANT_STORE; only reads COUNTRY, CURRENCY, LANGUAGE, PERMISSION, USERS, ZONE
- PUT /api/v1/private/tax/class/{id} `TaxClassApi.update`: writes TAX_CLASS; only reads -
- PUT /api/v1/private/tax/rate/{id} `TaxRatesApi.update`: writes TAX_RATE, TAX_RATE_DESCRIPTION; only reads COUNTRY, LANGUAGE, TAX_CLASS, ZONE
- PUT /api/v1/private/user/{id} `UserApi.update`: writes USERS; only reads LANGUAGE, MERCHANT_STORE, PERMISSION, SM_GROUP
- PUT /api/v2/private/product/productVariantGroup/{id} `ProductVariantGroupApi.update`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION; only reads LANGUAGE, PERMISSION, USERS
- PUT /api/v2/private/product/variation/{variationId} `ProductVariationApi.update`: writes PRODUCT_VARIATION; only reads PRODUCT_OPTION, PRODUCT_OPTION_VALUE
- PUT /api/v2/private/product/{id} `ProductApiV2.updateV2`: writes PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT; only reads CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_OPTION, PRODUCT_TYPE
- PUT /api/v2/private/product/{id}/variant/{variantId} `ProductVariantApi.update`: writes PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT; only reads LANGUAGE, PERMISSION, PRODUCT, PRODUCT_VARIATION, USERS
- DELETE /api/v1/auth/cache/store/{storeId}/clear `CacheApi.clearCache`: writes -; only reads MERCHANT_STORE
- GET /api/v1/auth/orders `OrderApi.list`: writes -; only reads COUNTRY, CUSTOMER, LANGUAGE, ORDERS, PRODUCT, ZONE
- GET /api/v1/auth/orders/{id} `OrderApi.getOrder`: writes -; only reads COUNTRY, CUSTOMER, LANGUAGE, ORDERS, PRODUCT, ZONE
- GET /api/v1/category `CategoryApi.list`: writes -; only reads CATEGORY, MERCHANT_STORE
- GET /api/v1/category/product/{ProductId} `CategoryApi.list`: writes -; only reads PRODUCT
- GET /api/v1/category/{friendlyUrl} `CategoryApi.getByfriendlyUrl`: writes -; only reads CATEGORY
- GET /api/v1/category/{id} `CategoryApi.get`: writes -; only reads CATEGORY, CATEGORY_DESCRIPTION
- GET /api/v1/category/{id}/manufacturer `ProductManufacturerApi.list`: writes -; only reads CATEGORY, CATEGORY_DESCRIPTION, PRODUCT
- GET /api/v1/config `PublicConfigsApi.getConfig`: writes -; only reads MERCHANT_CONFIGURATION
- GET /api/v1/content/boxes `ContentApi.boxes`: writes -; only reads CONTENT
- GET /api/v1/content/boxes/{code} `ContentApi.getBoxByCode`: writes -; only reads CONTENT
- GET /api/v1/content/pages/name/{name} `ContentApi.pageByName`: writes -; only reads CONTENT
- GET /api/v1/content/pages/{code} `ContentApi.page`: writes -; only reads CONTENT
- GET /api/v1/country `ReferencesApi.getCountry`: writes -; only reads COUNTRY, MERCHANT_STORE
- GET /api/v1/currency `ReferencesApi.getCurrency`: writes -; only reads CURRENCY
- GET /api/v1/customer/{store}/reset/{token} `ResetCustomerPasswordApi.passwordResetVerify`: writes -; only reads CUSTOMER
- GET /api/v1/customers/{id}/reviews `CustomerReviewApi.getAll`: writes -; only reads CUSTOMER, CUSTOMER_REVIEW
- GET /api/v1/languages `ReferencesApi.getLanguages`: writes -; only reads LANGUAGE
- GET /api/v1/manufacturer/{id} `ProductManufacturerApi.get`: writes -; only reads MANUFACTURER
- GET /api/v1/manufacturers `ProductManufacturerApi.list`: writes -; only reads MANUFACTURER
- GET /api/v1/private/catalog/unique `CatalogApi.exists`: writes -; only reads CATALOG
- GET /api/v1/private/catalog/{id} `CatalogApi.getCatalog`: writes -; only reads CATALOG, COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE
- GET /api/v1/private/catalog/{id}/entry `CatalogApi.getCatalogEntry`: writes -; only reads CATALOG, CATALOG_ENTRY
- GET /api/v1/private/catalogs `CatalogApi.getCatalogs`: writes -; only reads CATALOG, COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE
- GET /api/v1/private/category/unique `CategoryApi.exists`: writes -; only reads CATEGORY
- GET /api/v1/private/content/any/{code} `ContentApi.content`: writes -; only reads CONTENT
- GET /api/v1/private/content/box/{code}/exists `ContentApi.boxExists`: writes -; only reads CONTENT
- GET /api/v1/private/content/boxes/{code} `ContentApi.manageBoxByCode`: writes -; only reads CONTENT
- GET /api/v1/private/content/page/{code}/exists `ContentApi.pageExists`: writes -; only reads CONTENT
- GET /api/v1/private/content/pages `ContentApi.pages`: writes -; only reads CONTENT
- GET /api/v1/private/contents/any `ContentApi.contents`: writes -; only reads CONTENT
- GET /api/v1/private/customer/profile `CustomerApi.getAuthUser`: writes -; only reads CUSTOMER
- GET /api/v1/private/customer/{id} `CustomerApi.get`: writes -; only reads CUSTOMER
- GET /api/v1/private/customers `CustomerApi.list`: writes -; only reads CUSTOMER
- GET /api/v1/private/manufacturer/unique `ProductManufacturerApi.exists`: writes -; only reads MANUFACTURER
- GET /api/v1/private/manufacturers `ProductManufacturerApi.listByStore`: writes -; only reads MANUFACTURER
- GET /api/v1/private/marketplace/{store} `MarketPlaceApi.marketPlace`: writes -; only reads COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE
- GET /api/v1/private/merchant/{code}/children `MerchantStoreApi.children`: writes -; only reads COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE
- GET /api/v1/private/merchant/{code}/stores `MerchantStoreApi.list`: writes -; only reads COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE
- GET /api/v1/private/modules/payment `PaymentApi.paymentModules`: writes -; only reads MERCHANT_CONFIGURATION, MODULE_CONFIGURATION
- GET /api/v1/private/modules/payment/{code} `PaymentApi.paymentModule`: writes -; only reads MERCHANT_CONFIGURATION, MODULE_CONFIGURATION
- GET /api/v1/private/modules/shipping `ShippingConfigurationApi.shippingModules`: writes -; only reads MERCHANT_CONFIGURATION, MODULE_CONFIGURATION
- GET /api/v1/private/modules/shipping/{code} `ShippingConfigurationApi.shippingModule`: writes -; only reads MERCHANT_CONFIGURATION, MODULE_CONFIGURATION
- GET /api/v1/private/orders `OrderApi.list`: writes -; only reads COUNTRY, LANGUAGE, MERCHANT_STORE, ORDERS, PERMISSION, USERS, ZONE
- GET /api/v1/private/orders/customers/{id} `OrderApi.list`: writes -; only reads COUNTRY, CUSTOMER, LANGUAGE, ORDERS, PRODUCT, ZONE
- GET /api/v1/private/orders/payment/capturable `OrderPaymentApi.listCapturableOrders`: writes -; only reads COUNTRY, LANGUAGE, SM_TRANSACTION, ZONE
- GET /api/v1/private/orders/{id} `OrderApi.get`: writes -; only reads COUNTRY, CUSTOMER, LANGUAGE, MERCHANT_STORE, ORDERS, PERMISSION, PRODUCT, USERS, ZONE
- GET /api/v1/private/orders/{id}/history `OrderStatusHistoryApi.list`: writes -; only reads LANGUAGE, MERCHANT_STORE, ORDERS, PERMISSION, USERS
- ... 78 more entry points cut (--data-tokens)
</data_access>

<source_excerpts>
### com.salesmanager.shop.application.ShopApplication#main(String) (sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java:11-13)
```java
    public static void main(String[] args) {
        SpringApplication.run(ShopApplication.class, args);
    }
```

### com.salesmanager.shop.application.config.ShopApplicationConfiguration#applicationReadyCode() (sm-shop/src/main/java/com/salesmanager/shop/application/config/ShopApplicationConfiguration.java:48-52)
```java
  @EventListener(ApplicationReadyEvent.class)
  public void applicationReadyCode() {
    String workingDir = System.getProperty("user.dir");
    logger.info("Current working directory : " + workingDir);
  }
```

### com.salesmanager.shop.controller.FilesController#downloadFile(String,String,String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java:41-58)
```java
	@RequestMapping("/static/files/{storeCode}/{fileName}.{extension}")
	public @ResponseBody byte[] downloadFile(@PathVariable final String storeCode, @PathVariable final String fileName, @PathVariable final String extension, HttpServletRequest request, HttpServletResponse response) throws IOException, ServiceException {

		// example -> /files/<store code>/myfile.css
		FileContentType fileType = FileContentType.STATIC_FILE;
		
		// needs to query the new API
		OutputContentFile file =contentService.getContentFile(storeCode, fileType, new StringBuilder().append(fileName).append(".").append(extension).toString());
		
		
		if(file!=null) {
			return file.getFile().toByteArray();
		} else {
			LOGGER.debug("File not found " + fileName + "." + extension);
			response.sendError(404, Constants.FILE_NOT_FOUND);
			return null;
		}
	}
```

### com.salesmanager.shop.controller.FilesController#downloadProduct(String,String,String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java:70-90)
```java
	@PreAuthorize("hasRole('PRODUCTS')")
	@RequestMapping("/admin/files/downloads/{storeCode}/{fileName}.{extension}")
	public @ResponseBody byte[] downloadProduct(@PathVariable final String storeCode, @PathVariable final String fileName, @PathVariable final String extension, HttpServletRequest request, HttpServletResponse response) throws Exception {

		FileContentType fileType = FileContentType.PRODUCT_DIGITAL;
		
		String fileNameAndExtension = new StringBuilder().append(fileName).append(".").append(extension).toString();
		
		// needs to query the new API
		OutputContentFile file = contentService.getContentFile(storeCode, fileType, fileNameAndExtension);
		
		
		if(file!=null) {
			response.setHeader("Content-Disposition", "attachment; filename=\"" + fileNameAndExtension + "\"");
			return file.getFile().toByteArray();
		} else {
			LOGGER.debug("File not found " + fileName + "." + extension);
			response.sendError(404, Constants.FILE_NOT_FOUND);
			return null;
		}
	}
```

### com.salesmanager.shop.controller.ImagesController#printImage(String,String,String,String) (sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java:71-99)
```java
	@RequestMapping("/static/files/{storeCode}/{imageType}/{imageName}.{extension}")
	public @ResponseBody byte[] printImage(@PathVariable final String storeCode, @PathVariable final String imageType, @PathVariable final String imageName, @PathVariable final String extension) throws IOException, ServiceException {

		// example -> /static/files/DEFAULT/CONTENT/myImage.png
		
		FileContentType imgType = null;
		
		if(FileContentType.LOGO.name().equals(imageType)) {
			imgType = FileContentType.LOGO;
		}
		
		if(FileContentType.IMAGE.name().equals(imageType)) {
			imgType = FileContentType.IMAGE;
		}
		
		if(FileContentType.PROPERTY.name().equals(imageType)) {
			imgType = FileContentType.PROPERTY;
		}
		
		OutputContentFile image =contentService.getContentFile(storeCode, imgType, new StringBuilder().append(imageName).append(".").append(extension).toString());
		
		
		if(image!=null) {
			return image.getFile().toByteArray();
		} else {
			return tempImage;
		}

	}
```

### com.salesmanager.shop.controller.ImagesController#printImage(String,String,String,String,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java:211-254)
```java
	@RequestMapping(value="/static/products/{storeCode}/{productCode}/{imageName}.{extension}",
	produces = {"image/gif", "image/jpg", "image/png", "application/octet-stream"})
	public @ResponseBody byte[] printImage(@PathVariable final String storeCode, @PathVariable final String productCode, @PathVariable final String imageName, @PathVariable final String extension, HttpServletRequest request) throws IOException {

		// product image
		// example small product image -> /static/products/DEFAULT/TB12345/product1.jpg?size=small
		
		// example large product image -> /static/products/DEFAULT/TB12345/product1.jpg
		// or
		//example large product image -> /static/products/DEFAULT/TB12345/product1.jpg?size=large
		

		/**
		 * List of possible imageType
		 * 
		 */
		

		ProductImageSize size = ProductImageSize.LARGE;
		
				
		if(StringUtils.isNotBlank(request.getParameter("size"))) {
			String requestSize = request.getParameter("size");
			if(requestSize.equals(ProductImageSize.SMALL.name())) {
				size = ProductImageSize.SMALL;
			} 
		}
		

		
		OutputContentFile image = null;
		try {
			image = productImageService.getProductImage(storeCode, productCode, new StringBuilder().append(imageName).append(".").append(extension).toString(), size);
		} catch (ServiceException e) {
			LOGGER.error("Cannot retrieve image " + imageName, e);
		}
		if(image!=null) {
			return image.getFile().toByteArray();
		} else {
			//empty image placeholder
			return tempImage;
		}

	}
```

### com.salesmanager.shop.controller.ImagesController#printImage(String,String,String,String,String) (sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java:113-149)
```java
	@RequestMapping("/static/{storeCode}/{imageType}/{productCode}/{imageName}.{extension}")
	public @ResponseBody byte[] printImage(@PathVariable final String storeCode, @PathVariable final String productCode, @PathVariable final String imageType, @PathVariable final String imageName, @PathVariable final String extension) throws IOException {

		// product image
		// example small product image -> /static/DEFAULT/products/TB12345/product1.jpg
		
		// example large product image -> /static/DEFAULT/products/TB12345/product1.jpg

		
		/**
		 * List of possible imageType
		 * 
		 */
		

		ProductImageSize size = ProductImageSize.SMALL;
		
		if(imageType.equals(FileContentType.PRODUCTLG.name())) {
			size = ProductImageSize.LARGE;
		} 
		

		
		OutputContentFile image = null;
		try {
			image = productImageService.getProductImage(storeCode, productCode, new StringBuilder().append(imageName).append(".").append(extension).toString(), size);
		} catch (ServiceException e) {
			LOGGER.error("Cannot retrieve image " + imageName, e);
		}
		if(image!=null) {
			return image.getFile().toByteArray();
		} else {
			//empty image placeholder
			return tempImage;
		}

	}
```

### com.salesmanager.shop.controller.ImagesController#printImage(String,String,String,String,String,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java:161-199)
```java
	@RequestMapping(value="/static/products/{storeCode}/{productCode}/{imageSize}/{imageName}.{extension}",
			produces = {"image/gif", "image/jpg", "image/png", "application/octet-stream"})
	public @ResponseBody byte[] printImage(@PathVariable final String storeCode, @PathVariable final String productCode, @PathVariable final String imageSize, @PathVariable final String imageName, @PathVariable final String extension, HttpServletRequest request) throws IOException {

		// product image small
		// example small product image -> /static/products/DEFAULT/TB12345/SMALL/product1.jpg
		
		// example large product image -> /static/products/DEFAULT/TB12345/LARGE/product1.jpg


		/**
		 * List of possible imageType
		 * 
		 */
		
		
		ProductImageSize size = ProductImageSize.SMALL;
		
		if(FileContentType.PRODUCTLG.name().equals(imageSize)) {
			size = ProductImageSize.LARGE;
		} 
		
	

		
		OutputContentFile image = null;
		try {
			image = productImageService.getProductImage(storeCode, productCode, new StringBuilder().append(imageName).append(".").append(extension).toString(), size);
		} catch (ServiceException e) {
			LOGGER.error("Cannot retrieve image " + imageName, e);
		}
		if(image!=null) {
			return image.getFile().toByteArray();
		} else {
			//empty image placeholder
			return tempImage;
		}

	}
```

### com.salesmanager.shop.store.api.DefaultController#version(Model) (sm-shop/src/main/java/com/salesmanager/shop/store/api/DefaultController.java:18-22)
```java
	@GetMapping(value = "/")
	public @ResponseBody String version(Model model) {

		return "{\"version\":\""+  env.getProperty("application-version")  +"\", \"build\":\"" + env.getProperty("build.timestamp") + "\"}";
	}
```

### com.salesmanager.shop.store.api.exception.RestErrorHandler#handleRestApiException(RestApiException) (sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java:89-98)
```java
    @RequestMapping(produces = "application/json")
    @ExceptionHandler(RestApiException.class)
    @ResponseStatus(HttpStatus.BAD_REQUEST)
    public @ResponseBody ErrorEntity handleRestApiException(RestApiException exception) {
        log.error(exception.getErrorMessage(), exception);

        ErrorEntity errorEntity = createErrorEntity(exception.getErrorCode(), exception.getErrorMessage(),
                exception.getLocalizedMessage());
        return errorEntity;
    }
```

### com.salesmanager.shop.store.api.exception.RestErrorHandler#handleServiceException(ConversionRuntimeException) (sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java:57-65)
```java
    @RequestMapping(produces = "application/json")
    @ExceptionHandler(ConversionRuntimeException.class)
    @ResponseStatus(HttpStatus.BAD_REQUEST)
    public @ResponseBody ErrorEntity handleServiceException(ConversionRuntimeException exception) {
        log.error(exception.getErrorMessage(), exception);
        ErrorEntity errorEntity = createErrorEntity(exception.getErrorCode(), exception.getErrorMessage(),
            exception.getLocalizedMessage());
        return errorEntity;
    }
```

### com.salesmanager.shop.store.api.exception.RestErrorHandler#handleServiceException(Exception) (sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java:24-37)
```java
    @RequestMapping(produces = "application/json")
    @ExceptionHandler(Exception.class)
    @ResponseStatus(HttpStatus.INTERNAL_SERVER_ERROR)
    public @ResponseBody ErrorEntity handleServiceException(Exception exception) {
        log.error(exception.getMessage(), exception);
        Objects.requireNonNull(exception.getCause());
        Throwable rootCause = exception.getCause();
        while (rootCause.getCause() != null && rootCause.getCause() != rootCause) {
            rootCause = rootCause.getCause();
        }
        ErrorEntity errorEntity = createErrorEntity("500", exception.getMessage(),
        		rootCause.getMessage());
        return errorEntity;
    }
```

### com.salesmanager.shop.store.api.exception.RestErrorHandler#handleServiceException(ResourceNotFoundException) (sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java:67-76)
```java
    @RequestMapping(produces = "application/json")
    @ExceptionHandler(ResourceNotFoundException.class)
    @ResponseStatus(HttpStatus.NOT_FOUND)
    public @ResponseBody ErrorEntity handleServiceException(ResourceNotFoundException exception) {
        log.error(exception.getErrorMessage(), exception);

        ErrorEntity errorEntity = createErrorEntity(exception.getErrorCode(), exception.getErrorMessage(),
                exception.getLocalizedMessage());
        return errorEntity;
    }
```

### com.salesmanager.shop.store.api.exception.RestErrorHandler#handleServiceException(ServiceRuntimeException) (sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java:43-55)
```java
    @RequestMapping(produces = "application/json")
    @ExceptionHandler(ServiceRuntimeException.class)
    @ResponseStatus(HttpStatus.BAD_REQUEST)
    public @ResponseBody ErrorEntity handleServiceException(ServiceRuntimeException exception) {
        log.error(exception.getErrorMessage(), exception);
        Throwable rootCause = exception.getCause();
        while (rootCause.getCause() != null && rootCause.getCause() != rootCause) {
            rootCause = rootCause.getCause();
        }
        ErrorEntity errorEntity = createErrorEntity(exception.getErrorCode()!=null?exception.getErrorCode():"500", exception.getErrorMessage(),
        		rootCause.getMessage());
        return errorEntity;
    }
```

### com.salesmanager.shop.store.api.exception.RestErrorHandler#handleServiceException(UnauthorizedException) (sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java:78-87)
```java
    @RequestMapping(produces = "application/json")
    @ExceptionHandler(UnauthorizedException.class)
    @ResponseStatus(HttpStatus.UNAUTHORIZED)
    public @ResponseBody ErrorEntity handleServiceException(UnauthorizedException exception) {
        log.error(exception.getErrorMessage(), exception);

        ErrorEntity errorEntity = createErrorEntity(exception.getErrorCode(), exception.getErrorMessage(),
                exception.getLocalizedMessage());
        return errorEntity;
    }
```

### com.salesmanager.shop.store.api.v0.store.StoreContactRESTController#contact(String,ContactForm,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java:107-171)
```java
	@RequestMapping( value="/public/{store}/contact", method=RequestMethod.POST)
	@ResponseStatus(HttpStatus.ACCEPTED)
	@ResponseBody
	public AjaxResponse contact(@PathVariable final String store, @Valid @RequestBody ContactForm contact, HttpServletRequest request, HttpServletResponse response) {
		
		AjaxResponse ajaxResponse = new AjaxResponse();
		try {
			
			/** default routine **/
			
			MerchantStore merchantStore = (MerchantStore)request.getAttribute(Constants.MERCHANT_STORE);
			if(merchantStore!=null) {
				if(!merchantStore.getCode().equals(store)) {
					merchantStore = null;
				}
			}
			
			if(merchantStore== null) {
				merchantStore = merchantStoreService.getByCode(store);
			}
			
			if(merchantStore==null) {
				LOGGER.error("Merchant store is null for code " + store);
				response.sendError(503, "Merchant store is null for code " + store);
				return null;
			}
			
			Language language = merchantStore.getDefaultLanguage();
			
			Map<String,Language> langs = languageService.getLanguagesMap();

			
			if(!StringUtils.isBlank(request.getParameter(Constants.LANG))) {
				String lang = request.getParameter(Constants.LANG);
				if(lang!=null) {
					language = langs.get(language);
				}
			}
			
			if(language==null) {
				language = merchantStore.getDefaultLanguage();
			}
			
			Locale l = LocaleUtils.getLocale(language);
			
			
			/** end default routine **/

			
	        emailTemplatesUtils.sendContactEmail(contact, merchantStore, l, request.getContextPath());
			
			ajaxResponse.setStatus(AjaxResponse.RESPONSE_STATUS_SUCCESS);
			
			return ajaxResponse;

		
		} catch (Exception e) {
			LOGGER.error("Error while saving category",e);
			try {
				response.sendError(503, "Error while saving category " + e.getMessage());
			} catch (Exception ignore) {
			}
			return null;
		}
	}
```

### com.salesmanager.shop.store.api.v0.store.StoreContactRESTController#store(String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java:61-104)
```java
	@RequestMapping( value="/public/{store}", method=RequestMethod.GET)
	@ResponseStatus(HttpStatus.ACCEPTED)
	@ResponseBody
	public AjaxResponse store(@PathVariable final String store, HttpServletRequest request, HttpServletResponse response) {
		
		AjaxResponse ajaxResponse = new AjaxResponse();
		try {
			
			/** default routine **/
			
			MerchantStore merchantStore = (MerchantStore)request.getAttribute(Constants.MERCHANT_STORE);
			if(merchantStore!=null) {
				if(!merchantStore.getCode().equals(store)) {
					merchantStore = null;
				}
			}
			
			if(merchantStore== null) {
				merchantStore = merchantStoreService.getByCode(store);
			}
			
			if(merchantStore==null) {
				LOGGER.error("Merchant store is null for code " + store);
				response.sendError(503, "Merchant store is null for code " + store);
				return null;
			}
			
			Language language = merchantStore.getDefaultLanguage();
			
			Map<String,Language> langs = languageService.getLanguagesMap();

			
			return null;

		
		} catch (Exception e) {
			LOGGER.error("Error while saving category",e);
			try {
				response.sendError(503, "Error while saving category " + e.getMessage());
			} catch (Exception ignore) {
			}
			return null;
		}
	}
```

### com.salesmanager.shop.store.api.v0.system.SystemRESTController#createOptin(String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java:87-108)
```java
	@RequestMapping( value="/private/system/optin", method=RequestMethod.POST)
	@ResponseBody
	public AjaxResponse createOptin(@RequestBody final String json, HttpServletRequest request, HttpServletResponse response) throws Exception {
		
		
		AjaxResponse resp = new AjaxResponse();
		
		try {
			LOGGER.debug("Creating an optin : " + json);
			//moduleConfigurationService.createOrUpdateModule(json);
			response.setStatus(200);
			resp.setStatus(200);
			
		} catch(Exception e) {
			resp.setStatus(500);
			resp.setErrorMessage(e);
			response.sendError(503, "Exception while creating optin " + e.getMessage());
		}

		return resp;

	}
```

### com.salesmanager.shop.store.api.v0.system.SystemRESTController#createOptinCustomer(String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java:133-154)
```java
	@RequestMapping( value="/private/system/optin/{code}/customer", method=RequestMethod.POST, consumes = "application/json")
	@ResponseBody
	public AjaxResponse createOptinCustomer(@RequestBody final String code, HttpServletRequest request, HttpServletResponse response) throws Exception {
		
		
		AjaxResponse resp = new AjaxResponse();
		
		try {
			LOGGER.debug("Adding a customer optin : " + code);
			//moduleConfigurationService.createOrUpdateModule(json);
			response.setStatus(200);
			resp.setStatus(200);
			
		} catch(Exception e) {
			resp.setStatus(500);
			resp.setErrorMessage(e);
			response.sendError(503, "Exception while creating uptin " + e.getMessage());
		}

		return resp;

	}
```

### com.salesmanager.shop.store.api.v0.system.SystemRESTController#createOrUpdateModule(String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java:58-85)
```java
	@RequestMapping( value="/private/system/module", method=RequestMethod.POST, consumes = "text/plain;charset=UTF-8")
	@ResponseBody
	public AjaxResponse createOrUpdateModule(@RequestBody final String json, HttpServletRequest request, HttpServletResponse response) throws Exception {
		
		
		AjaxResponse resp = new AjaxResponse();
		
		try {
			
			
			
			LOGGER.debug("Creating or updating an integration module : " + json);
			
			moduleConfigurationService.createOrUpdateModule(json);
			
			response.setStatus(200);
			
			resp.setStatus(200);
			
		} catch(Exception e) {
			resp.setStatus(500);
			resp.setErrorMessage(e);
			response.sendError(503, "Exception while creating or updating the module " + e.getMessage());
		}

		return resp;

	}
```

### com.salesmanager.shop.store.api.v0.system.SystemRESTController#deleteOptin(String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java:110-131)
```java
	@RequestMapping( value="/private/system/optin/{code}", method=RequestMethod.DELETE)
	@ResponseBody
	public AjaxResponse deleteOptin(@RequestBody final String code, HttpServletRequest request, HttpServletResponse response) throws Exception {
		
		
		AjaxResponse resp = new AjaxResponse();
		
		try {
			LOGGER.debug("Delete optin : " + code);
			//moduleConfigurationService.createOrUpdateModule(json);
			response.setStatus(200);
			resp.setStatus(200);
			
		} catch(Exception e) {
			resp.setStatus(500);
			resp.setErrorMessage(e);
			response.sendError(503, "Exception while deleting optin " + e.getMessage());
		}

		return resp;

	}
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#addCatalogEntry(Long,PersistableCatalogCategoryEntry,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:139-163)
```java
  @PostMapping(value = "/private/catalog/{id}")
  @ResponseStatus(HttpStatus.OK)
  @ApiOperation(httpMethod = "POST", value = "Add catalog entry to catalog", notes = "",
      response = ReadableCatalogCategoryEntry.class)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en")})
  public ReadableCatalogCategoryEntry addCatalogEntry(
      @PathVariable Long id,
	  @RequestBody @Valid PersistableCatalogCategoryEntry catalogEntry,
      @ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {



	  ReadableCatalog c = catalogFacade.getCatalog(id, merchantStore, language);

	  if(c == null) {
		  throw new ResourceNotFoundException("Catalog id [" + id + "] not found");
	  }

	  catalogEntry.setCatalog(c.getCode());
	  return catalogFacade.addCatalogEntry(catalogEntry, merchantStore, language);


  }
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#createCatalog(PersistableCatalog,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:76-89)
```java
  @PostMapping(value = "/private/catalog")
  @ResponseStatus(HttpStatus.OK)
  @ApiOperation(httpMethod = "POST", value = "Create catalog", notes = "",
      response = Void.class)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en")})
  public ReadableCatalog createCatalog(
      @RequestBody @Valid PersistableCatalog catalog,
      @ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {

	  return catalogFacade.saveCatalog(catalog, merchantStore, language);

  }
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#deleteCatalog(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:125-137)
```java
  @DeleteMapping(value = "/private/catalog/{id}")
  @ApiOperation(httpMethod = "DELETE", value = "Deletes a catalog", notes = "",
  response = Void.class)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en")})
  public void deleteCatalog(
      @PathVariable Long id,
      @ApiIgnore MerchantStore merchantStore,
      @ApiIgnore Language language) {

	  catalogFacade.deleteCatalog(id, merchantStore, language);
  }
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#exists(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:59-73)
```java
  @ResponseStatus(HttpStatus.OK)
  @GetMapping(value = {"/private/catalog/unique"}, produces = MediaType.APPLICATION_JSON_VALUE)
  @ApiImplicitParams({
    @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
    @ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en")
  })
  @ApiOperation(httpMethod = "GET", value = "Check if catalog code already exists", notes = "",
      response = EntityExists.class)
  public ResponseEntity<EntityExists> exists(
      @RequestParam(value = "code") String code,
      @ApiIgnore MerchantStore merchantStore,
      @ApiIgnore Language language) {
      boolean existByCode = catalogFacade.uniqueCatalog(code, merchantStore);
      return new ResponseEntity<EntityExists>(new EntityExists(existByCode), HttpStatus.OK);
  }
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#getCatalog(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:108-121)
```java
  @GetMapping(value = "/private/catalog/{id}")
  @ResponseStatus(HttpStatus.OK)
  @ApiOperation(httpMethod = "GET", value = "Get catalog", notes = "",
      response = Void.class)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en")})
  public ReadableCatalog getCatalog(
	  @PathVariable Long id,
      @ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {

	  return catalogFacade.getCatalog(id, merchantStore, language);

  }
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#getCatalogEntry(Long,MerchantStore,Language,Integer,Integer,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:184-202)
```java
  @GetMapping(value = "/private/catalog/{id}/entry")
  @ResponseStatus(HttpStatus.OK)
  @ApiOperation(httpMethod = "GET", value = "Get catalog entry by catalog", notes = "",
      response = ReadableEntityList.class)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en")})
  public ReadableEntityList<ReadableCatalogCategoryEntry> getCatalogEntry(
	  @PathVariable(value="id") Long id,
      @ApiIgnore MerchantStore merchantStore,
      @ApiIgnore Language language,
      @RequestParam(value = "page", required = false, defaultValue="0") Integer page,
      @RequestParam(value = "count", required = false, defaultValue="10") Integer count,
      HttpServletRequest request) {

	  return catalogFacade.listCatalogEntry(catalogEntryFilter(request), id, merchantStore, language, page, count);


  }
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#getCatalogs(MerchantStore,Language,Optional,Integer,Integer) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:41-56)
```java
  @GetMapping(value = "/private/catalogs")
  @ResponseStatus(HttpStatus.OK)
  @ApiOperation(httpMethod = "GET", value = "Get catalogs by merchant", notes = "",
      response = ReadableEntityList.class)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en")})
  public ReadableEntityList<ReadableCatalog> getCatalogs(
      @ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language,
      Optional<String> code,
      @RequestParam(value = "page", required = false, defaultValue="0") Integer page,
      @RequestParam(value = "count", required = false, defaultValue="10") Integer count) {

      return catalogFacade.getListCatalogs(code, merchantStore, language, page, count);

  }
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#removeCatalogEntry(Long,Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:165-182)
```java
  @DeleteMapping(value = "/private/catalog/{id}/entry/{entryId}")
  @ResponseStatus(HttpStatus.OK)
  @ApiOperation(httpMethod = "DELETE", value = "Remove catalog entry from catalog", notes = "",
      response = Void.class)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en")})
  public void removeCatalogEntry(
      @PathVariable Long id,
      @PathVariable Long entryId,
      @ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {


	  catalogFacade.removeCatalogEntry(id, entryId, merchantStore, language);



  }
```

### com.salesmanager.shop.store.api.v1.catalog.CatalogApi#updateCatalog(Long,PersistableCatalog,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:91-106)
```java
  @PatchMapping(value = "/private/catalog/{id}")
  @ResponseStatus(HttpStatus.OK)
  @ApiOperation(httpMethod = "PATCH", value = "Update catalog", notes = "",
      response = Void.class)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en")})
  public void updateCatalog(
	  @PathVariable Long id,
      @RequestBody @Valid PersistableCatalog catalog,
      @ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {

	  catalog.setId(id);
	  catalogFacade.updateCatalog(id, catalog, merchantStore, language);

  }
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#create(PersistableCategory,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:146-164)
```java
	@ResponseStatus(HttpStatus.CREATED)
	@PostMapping(value = "/private/category", produces = { APPLICATION_JSON_VALUE })
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public PersistableCategory create(
			@Valid @RequestBody PersistableCategory category,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		// superadmin, admin and admin_catalogue
		String authenticatedUser = userFacade.authenticatedUser();
		if (authenticatedUser == null) {
			throw new UnauthorizedException();
		}

		userFacade.authorizedGroup(authenticatedUser, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN, Constants.GROUP_ADMIN_CATALOGUE, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()));

		return categoryFacade.saveCategory(merchantStore, category);
	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#delete(Long,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:222-236)
```java
	@DeleteMapping(value = "/private/category/{id}", produces = { APPLICATION_JSON_VALUE })
	@ResponseStatus(OK)
	public void delete(@PathVariable("id") Long categoryId, @ApiIgnore MerchantStore merchantStore) {

		// superadmin, admin and admin_catalogue
		String authenticatedUser = userFacade.authenticatedUser();
		if (authenticatedUser == null) {
			throw new UnauthorizedException();
		}

		userFacade.authorizedGroup(authenticatedUser, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN, Constants.GROUP_ADMIN_CATALOGUE, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()));


		categoryFacade.deleteCategory(categoryId, merchantStore);
	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#exists(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:95-104)
```java
	@ResponseStatus(HttpStatus.OK)
	@GetMapping(value = { "/private/category/unique" }, produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	@ApiOperation(httpMethod = "GET", value = "Check if category code already exists", notes = "", response = EntityExists.class)
	public ResponseEntity<EntityExists> exists(@RequestParam(value = "code") String code,
			@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {
		boolean isCategoryExist = categoryFacade.existByCode(merchantStore, code);
		return new ResponseEntity<EntityExists>(new EntityExists(isCategoryExist), HttpStatus.OK);
	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#get(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:65-77)
```java
	@GetMapping(value = "/category/{id}", produces = { APPLICATION_JSON_VALUE })
	@ApiOperation(httpMethod = "GET", value = "Get category list for an given Category id", notes = "List current Category and child category")
	@ApiResponses(value = {
			@ApiResponse(code = 200, message = "List of category found", response = ReadableCategory.class) })
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableCategory get(
			@PathVariable(name = "id") Long categoryId, 
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {
		ReadableCategory category = categoryFacade.getById(merchantStore, categoryId, language);
		return category;
	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#getByfriendlyUrl(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:79-93)
```java
	@GetMapping(value = "/category/{friendlyUrl}", produces = { APPLICATION_JSON_VALUE })
	@ApiOperation(httpMethod = "GET", value = "Get category list for an given Category code", notes = "List current Category and child category")
	@ApiResponses(value = {
			@ApiResponse(code = 200, message = "List of category found", response = ReadableCategory.class) })
	@ApiImplicitParams({
			@ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en")
	})
	public ReadableCategory getByfriendlyUrl(
								@PathVariable(name = "friendlyUrl") String friendlyUrl,
								@ApiIgnore MerchantStore merchantStore,
								@ApiIgnore Language language) throws Exception {
		ReadableCategory category = categoryFacade.getCategoryByFriendlyUrl(merchantStore, friendlyUrl, language);
		return category;
	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#list(List,String,MerchantStore,Language,Integer,Integer) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:112-129)
```java
	@GetMapping(value = "/category", produces = { APPLICATION_JSON_VALUE })
	@ApiOperation(httpMethod = "GET", value = "Get category hierarchy from root. Supports filtering FEATURED_CATEGORIES and VISIBLE ONLY by adding ?filter=[featured] or ?filter=[visible] or ? filter=[featured,visible", notes = "Does not return any product attached")
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableCategoryList list(
			@RequestParam(value = "filter", required = false) List<String> filter,
			@RequestParam(value = "name", required = false) String name,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language,
			@RequestParam(value = "page", required = false, defaultValue = "0") Integer page,
			@RequestParam(value = "count", required = false, defaultValue = "10") Integer count) {


		ListCriteria criteria = new ListCriteria();
		criteria.setName(name);
		return categoryFacade.getCategoryHierarchy(merchantStore, criteria, DEFAULT_CATEGORY_DEPTH, language, filter,
				page, count);
	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#list(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:132-144)
```java
	@GetMapping(value = "/category/product/{ProductId}", produces = { APPLICATION_JSON_VALUE })
	@ApiOperation(httpMethod = "GET", value = "Get category by product", notes = "")
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableCategoryList list(
			@PathVariable(name = "ProductId") Long id,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language lang) {


		return categoryFacade.listByProduct(merchantStore, id, lang);

	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#move(Long,Long,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:202-220)
```java
	@PutMapping(value = "/private/category/{id}/move/{parent}", produces = { APPLICATION_JSON_VALUE })
	@ApiOperation(httpMethod = "PUT", value = "Move a category under another category", notes = "Move category {id} under category {parent}")
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public void move(
			@PathVariable Long id,
			@PathVariable Long parent,
			@ApiIgnore MerchantStore merchantStore) {
		// superadmin, admin and admin_catalogue
		String authenticatedUser = userFacade.authenticatedUser();
		if (authenticatedUser == null) {
			throw new UnauthorizedException();
		}

		userFacade.authorizedGroup(authenticatedUser, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN, Constants.GROUP_ADMIN_CATALOGUE, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()));


		categoryFacade.move(id, parent, merchantStore);
		return;
	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#update(Long,PersistableCategory,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:166-182)
```java
	@PutMapping(value = "/private/category/{id}", produces = { APPLICATION_JSON_VALUE })
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public PersistableCategory update(@PathVariable Long id, @Valid @RequestBody PersistableCategory category,
			@ApiIgnore MerchantStore merchantStore) {

		// superadmin, admin and admin_catalogue
		String authenticatedUser = userFacade.authenticatedUser();
		if (authenticatedUser == null) {
			throw new UnauthorizedException();
		}

		userFacade.authorizedGroup(authenticatedUser, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN, Constants.GROUP_ADMIN_CATALOGUE, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()));


		category.setId(id);
		return categoryFacade.saveCategory(merchantStore, category);
	}
```

### com.salesmanager.shop.store.api.v1.category.CategoryApi#updateVisible(Long,PersistableCategory,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java:184-200)
```java
	@PatchMapping(value = "/private/category/{id}/visible", produces = { APPLICATION_JSON_VALUE })
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public void updateVisible(@PathVariable Long id, @Valid @RequestBody PersistableCategory category,
			@ApiIgnore MerchantStore merchantStore
			) {

		// superadmin, admin and admin_catalogue
		String authenticatedUser = userFacade.authenticatedUser();
		if (authenticatedUser == null) {
			throw new UnauthorizedException();
		}

		userFacade.authorizedGroup(authenticatedUser, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN, Constants.GROUP_ADMIN_CATALOGUE, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()));

		category.setId(id);
		categoryFacade.setVisible(category, merchantStore);
	}
```

### com.salesmanager.shop.store.api.v1.configurations.CacheApi#clearCache(String,String) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/CacheApi.java:36-56)
```java
  @DeleteMapping(value = "/auth/cache/store/{storeId}/clear")
  public @ResponseBody ResponseEntity<String> clearCache(@PathVariable("storeId") String storeCode,
      @RequestParam(name = "cacheKey", required = false) String cacheKey) {

    try {
      MerchantStore merchantStore = storeFacade.get(storeCode);
      StringBuilder key =
          new StringBuilder().append(merchantStore.getId()).append("_").append(cacheKey);

      if (StringUtils.isNotEmpty(cacheKey)) {
        cache.removeFromCache(key.toString());
      } else {
        cache.removeAllFromCache(merchantStore);
      }
    } catch (Exception e) {
      LOGGER.error("Error while clearning cache {}", e.getCause());
      throw new ServiceRuntimeException("Error while clearing cache");
    }

    return new ResponseEntity<>(HttpStatus.OK);
  }
```

### com.salesmanager.shop.store.api.v1.configurations.ConfigurationsApi#create(MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java:31-47)
```java
	  @PostMapping("/private/configurations/payment")
	  @ApiOperation(
	      httpMethod = "POST",
	      value = "Manages payment configurations",
	      notes = "Requires administration access",
	      produces = "application/json",
	      response = Void.class)
	  @ApiImplicitParams({
	      @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT")
	  })
	  public Void create(
	      @ApiIgnore MerchantStore merchantStore,
	      @ApiIgnore Language language) {
	      //return customerFacade.create(customer, merchantStore, language);
		  return null;

	  }
```

### com.salesmanager.shop.store.api.v1.configurations.ConfigurationsApi#listPaymentConfigurations(MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java:51-67)
```java
	  @GetMapping("/private/configurations/payment")
	  @ApiOperation(
	      httpMethod = "GET",
	      value = "List payment configurations summary",
	      notes = "Requires administration access",
	      produces = "application/json",
	      response = List.class)
	  @ApiImplicitParams({
	      @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT")
	  })
	  public List<ReadableConfiguration> listPaymentConfigurations(
	      @ApiIgnore MerchantStore merchantStore,
	      @ApiIgnore Language language) {
	      //return customerFacade.create(customer, merchantStore, language);
		  return null;

	  }
```

### com.salesmanager.shop.store.api.v1.configurations.ConfigurationsApi#listShippingConfigurations(MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java:73-89)
```java
	  @GetMapping("/private/configurations/shipping")
	  @ApiOperation(
	      httpMethod = "GET",
	      value = "List shipping configurations summary",
	      notes = "Requires administration access",
	      produces = "application/json",
	      response = List.class)
	  @ApiImplicitParams({
	      @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT")
	  })
	  public List<ReadableConfiguration> listShippingConfigurations(
	      @ApiIgnore MerchantStore merchantStore,
	      @ApiIgnore Language language) {
	      //return customerFacade.create(customer, merchantStore, language);
		  return null;

	  }
```

### com.salesmanager.shop.store.api.v1.content.ContentAdministrationApi#download(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java:164-184)
```java
	@GetMapping(value = "/content/images/download")
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public @ResponseBody String download(
			@RequestParam(value = "path", required = true) String path,
			@ApiIgnore MerchantStore merchantStore, 
			@ApiIgnore Language language) {
		String fileName = path.substring(path.lastIndexOf("/")+1, path.length());
		try {
	    
			//OutputContentFile file = contentFacade.download(merchantStore, FileContentType.IMAGE, fileName);
			//return file.getFile().toByteArray();
			//return "https://s3.ca-central-1.amazonaws.com/shopizer-carl/files/DEFAULT/85.jpg";
			return null;
		} catch (Exception e) {
			//throw new ServiceRuntimeException("Error while getting file bytes");
			LOGGER.error("Error when renaming file",e);
			throw new ServiceRuntimeException("Error while downloading file [" + fileName + "]");
		}

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentAdministrationApi#folder(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java:105-114)
```java
	@GetMapping(value = "/private/content/folder", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ContentFolder folder(
			@RequestParam(value = "path", required = false) String path,
			@ApiIgnore MerchantStore merchantStore, 
			@ApiIgnore Language language) throws Exception {
		String decodedPath = decodeContentPath(path);
		return contentFacade.getContentFolder(decodedPath, merchantStore);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentAdministrationApi#list(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java:83-96)
```java
	@GetMapping(value = "/private/content/list", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public List<ImageFile> list(@RequestParam(value = "parentPath", required = false) String path,
			@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) throws Exception {

		String decodedPath = decodeContentPath(path);

		ContentFolder folder = contentFacade.getContentFolder(decodedPath, merchantStore);
		List<ImageFile> files = folder.getContent().stream().map(x -> convertToImageFile(merchantStore, x))
				.collect(Collectors.toList());

		return files;
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentAdministrationApi#remove(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java:213-237)
```java
	@DeleteMapping(value = "/private/content/images/remove", produces = MediaType.APPLICATION_JSON_VALUE)
	@ResponseStatus(HttpStatus.OK)
	@ApiImplicitParams({
			@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public FileStatus remove(
			@RequestParam(value = "path", required = true) String path,
			@ApiIgnore MerchantStore merchantStore, 
			@ApiIgnore Language language) {

		try {
			
			String fileName = path.substring(path.lastIndexOf("/")+1, path.length());
			contentFacade.delete(merchantStore, fileName, FileContentType.IMAGE.name());
			return new FileStatus();
		} catch (Exception e) {
			//throw new ServiceRuntimeException("Error while getting file bytes");
			LOGGER.error("Error when renaming file",e);
			FileStatus fs = new FileStatus();
			fs.setError(e.getMessage());
			fs.setSuccess(false);
			return fs;
		}

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentAdministrationApi#rename(String,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java:186-211)
```java
	@PostMapping(value = "/private/content/images/rename", produces = MediaType.APPLICATION_JSON_VALUE)
	@ResponseStatus(HttpStatus.OK)
	@ApiImplicitParams({
			@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public FileStatus rename(
			@RequestParam(value = "path", required = true) String path,
			@RequestParam(value = "newName", required = true) String newName,
			@ApiIgnore MerchantStore merchantStore, 
			@ApiIgnore Language language) {

		try {
			
			String fileName = path.substring(path.lastIndexOf("/")+1, path.length());
			contentFacade.renameFile(merchantStore, FileContentType.IMAGE, fileName, newName);
			return new FileStatus();
		} catch (Exception e) {
			//throw new ServiceRuntimeException("Error while getting file bytes");
			LOGGER.error("Error when renaming file",e);
			FileStatus fs = new FileStatus();
			fs.setError(e.getMessage());
			fs.setSuccess(false);
			return fs;
		}

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentAdministrationApi#upload(MultipartFile,String,String,Long,String,Integer,Integer,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java:123-162)
```java
	@PostMapping(value = "/private/content/images/add", consumes = { MediaType.MULTIPART_FORM_DATA_VALUE })
	@ResponseStatus(HttpStatus.CREATED)
	@ApiImplicitParams({
			@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public FileStatus upload(
			@RequestParam(value = "qqfile", required = true) MultipartFile qqfile,
			@RequestParam(value = "qquuid", required = true) String qquuid,
			@RequestParam(value = "qqfilename", required = true) String qqfilename,
			@RequestParam(value = "qqtotalfilesize", required = false) Long qqtotalfilesize,
			@RequestParam(value = "parentPath", required = false) String parentPath,
			@RequestParam(value = "qqpartindex", required = false) Integer qqpartindex,
			@RequestParam(value = "qqtotalparts", required = false) Integer qqtotalparts,
			@ApiIgnore MerchantStore merchantStore, 
			@ApiIgnore Language language) {
		
		    if(!fileNameUtils.validFileName(qqfilename)) {
				FileStatus fs = new FileStatus();
				fs.setError("Invalid filename");
				fs.setSuccess(false);
				return fs;
		    }

			ContentFile cf = new ContentFile();
			cf.setContentType(qqfile.getContentType());
			cf.setName(qqfilename);
			try {
				cf.setFile(qqfile.getBytes());
				contentFacade.addContentFile(cf, merchantStore.getCode());
				return new FileStatus();
			} catch (IOException e) {
				//throw new ServiceRuntimeException("Error while getting file bytes");
				LOGGER.error("Error when uploadging file",e);
				FileStatus fs = new FileStatus();
				fs.setError(e.getMessage());
				fs.setSuccess(false);
				return fs;
			}

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#addFolder(String,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:375-382)
```java
	@DeleteMapping(value = "/content/folder", produces = MediaType.APPLICATION_JSON_VALUE)
	@ResponseStatus(HttpStatus.CREATED)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void addFolder(@RequestParam String parent, @RequestParam String folder,
			@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#boxExists(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:193-207)
```java
	@GetMapping(value = "/private/content/box/{code}/exists")
	@ResponseStatus(HttpStatus.OK)
	@ApiOperation(httpMethod = "GET", value = "Check unique content box", notes = "", response = EntityExists.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public EntityExists boxExists(
			@PathVariable String code, 
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		boolean exists = contentFacade.codeExist(code, BOX, merchantStore);
		EntityExists entity = new EntityExists(exists);
		return entity;
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#boxes(MerchantStore,Language,int,int) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:118-130)
```java
	@GetMapping(value = {"/content/boxes","/private/content/boxes"}, produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get boxes for a given MerchantStore", notes = "", produces = "application/json", response = List.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableEntityList<ReadableContentBox> boxes(
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language,
			int page,
			int count
			) {
		return contentFacade.getContentBoxes(ContentType.BOX, merchantStore, language, page, count);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#content(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:321-331)
```java
	@Deprecated
	@GetMapping(value = "/private/content/any/{code}", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get page content by code for a given MerchantStore", notes = "", produces = "application/json", response = ReadableContentPage.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableContentFull content(@PathVariable("code") String code, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		return contentFacade.getContent(code, merchantStore, language);

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#contents(MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:333-343)
```java
	@Deprecated
	@GetMapping(value = "/private/contents/any", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get contents (page and box) for a given MerchantStore", notes = "", produces = "application/json", response = ReadableContentPage.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public List<ReadableContentEntity> contents(@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {

		Optional<String> op = Optional.empty();
		return contentFacade.getContents(op, merchantStore, language);

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#createBox(PersistableContentBox,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:176-191)
```java
	@PostMapping(value = "/private/content/box")
	@ResponseStatus(HttpStatus.CREATED)
	@ApiOperation(httpMethod = "POST", value = "Create content box", notes = "", response = Entity.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public Entity createBox(
			@RequestBody @Valid PersistableContentBox box, 
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		Long id = contentFacade.saveContentBox(box, merchantStore, language);
		Entity entity = new Entity();
		entity.setId(id);
		return entity;
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#createPage(PersistableContentPage,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:231-246)
```java
	@PostMapping(value = "/private/content/page")
	@ResponseStatus(HttpStatus.CREATED)
	@ApiOperation(httpMethod = "POST", value = "Create content page", notes = "", response = Entity.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public Entity createPage(
			@RequestBody @Valid PersistableContentPage page, 
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		Long id = contentFacade.saveContentPage(page, merchantStore, language);
		Entity entity = new Entity();
		entity.setId(id);
		return entity;
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#deleteBox(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:276-289)
```java
	@DeleteMapping(value = "/private/content/box/{id}")
	@ResponseStatus(HttpStatus.OK)
	@ApiOperation(httpMethod = "DELETE", value = "Delete content box", notes = "", response = Void.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void deleteBox(
			@PathVariable Long id,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		contentFacade.delete(merchantStore, id);

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#deleteContent(Long,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:477-483)
```java
	@Deprecated
	@DeleteMapping(value = "/private/content/{id}")
	@ApiOperation(httpMethod = "DELETE", value = "Deletes a content from CMS", notes = "Delete a content box or page", response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT") })
	public void deleteContent(Long id, @ApiIgnore MerchantStore merchantStore) {
		contentFacade.delete(merchantStore, id);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#deleteFile(ContentName,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:510-517)
```java
	@DeleteMapping(value = "/private/content/")
	@ApiOperation(httpMethod = "DELETE", value = "Deletes a file from CMS", notes = "Delete a file from server", response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void deleteFile(@Valid ContentName name, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {
		contentFacade.delete(merchantStore, name.getName(), name.getContentType());
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#deletePage(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:255-268)
```java
	@DeleteMapping(value = "/private/content/page/{id}")
	@ResponseStatus(HttpStatus.OK)
	@ApiOperation(httpMethod = "DELETE", value = "Delete content page", notes = "", response = Void.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void deletePage(
			@PathVariable Long id,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		contentFacade.delete(merchantStore, id);

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#getBoxByCode(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:355-362)
```java
	@GetMapping(value = "/content/boxes/{code}", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get box content by code for a code and a given MerchantStore", notes = "", produces = "application/json", response = List.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableContentBox getBoxByCode(@PathVariable("code") String code, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {
		return contentFacade.getContentBox(code, merchantStore, language);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#images(MerchantStore,Language,String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:392-403)
```java
	@GetMapping(value = "/content/images", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get store content images", notes = "", response = ContentFolder.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ContentFolder images(@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language,
			@RequestParam(value = "path", required = false) String path, HttpServletRequest request,
			HttpServletResponse response) throws Exception {

		//String decodedPath = decodeContentPath(path);
		ContentFolder folder = contentFacade.getContentFolder(path, merchantStore);
		return folder;
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#manageBoxByCode(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:346-353)
```java
	@GetMapping(value = "/private/content/boxes/{code}", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Manage box content by code for a code and a given MerchantStore", notes = "", produces = "application/json", response = List.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableContentBox manageBoxByCode(@PathVariable("code") String code, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {
		return contentFacade.getContentBox(code, merchantStore, language);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#page(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:139-148)
```java
	@GetMapping(value = "/content/pages/{code}", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get page content by code for a given MerchantStore", notes = "", produces = "application/json", response = ReadableContentPage.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableContentPage page(@PathVariable("code") String code, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		return contentFacade.getContentPage(code, merchantStore, language);

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#pageByName(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:157-166)
```java
	@GetMapping(value = "/content/pages/name/{name}", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get page content by code for a given MerchantStore", notes = "", produces = "application/json", response = ReadableContentPage.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableContentPage pageByName(@PathVariable("name") String name, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		return contentFacade.getContentPageByName(name, merchantStore, language);

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#pageExists(String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:209-223)
```java
	@GetMapping(value = "/private/content/page/{code}/exists")
	@ResponseStatus(HttpStatus.OK)
	@ApiOperation(httpMethod = "GET", value = "Check unique content page", notes = "", response = EntityExists.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public EntityExists pageExists(
			@PathVariable String code, 
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		boolean exists = contentFacade.codeExist(code, PAGE, merchantStore);
		EntityExists entity = new EntityExists(exists);
		return entity;
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#pages(MerchantStore,Language,int,int) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:86-97)
```java
	@GetMapping(value = {"/private/content/pages", "/content/pages"}, produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get page names created for a given MerchantStore", notes = "", produces = "application/json", response = List.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableEntityList<ReadableContentPage> pages(
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language,
			int page,
			int count) {
		return contentFacade
				.getContentPages(merchantStore, language, page, count);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#pagesSummary(MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:99-109)
```java
	@Deprecated
	@GetMapping(value = "/content/summary", produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Get pages summary created for a given MerchantStore. Content summary is a content bux having code summary.", notes = "", produces = "application/json", response = List.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public List<ReadableContentBox> pagesSummary(
			@ApiIgnore MerchantStore merchantStore, 
			@ApiIgnore Language language) {
		//return contentFacade.getContentBoxes(ContentType.BOX, "summary_", merchantStore, language);
		return null;
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#updateBox(PersistableContentBox,Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:306-319)
```java
	@PutMapping(value = "/private/content/box/{id}")
	@ResponseStatus(HttpStatus.OK)
	@ApiOperation(httpMethod = "PUT", value = "Update content box", notes = "", response = Void.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void updateBox(
			@RequestBody @Valid PersistableContentBox box,
			@PathVariable Long id,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		contentFacade.updateContentBox(id, box, merchantStore, language);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#updatePage(Long,PersistableContentEntity,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:457-470)
```java
	@Deprecated
	@PutMapping(value = "/private/content/{id}")
	@ResponseStatus(HttpStatus.OK)
	@ApiOperation(httpMethod = "PUT", value = "Update content page", notes = "Updates a content page",

			response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })

	public void updatePage(@PathVariable Long id, @RequestBody @Valid PersistableContentEntity page,
			@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {
		page.setId(id);
		//contentFacade.saveContentPage(page, merchantStore, language);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#updatePage(PersistableContentPage,Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:291-304)
```java
	@PutMapping(value = "/private/content/page/{id}")
	@ResponseStatus(HttpStatus.OK)
	@ApiOperation(httpMethod = "PUT", value = "Update content page", notes = "", response = Void.class)
	@ApiImplicitParams({ 
		@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void updatePage(
			@RequestBody @Valid PersistableContentPage page,
			@PathVariable Long id,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		contentFacade.updateContentPage(id, page, merchantStore, language);
	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#upload(MultipartFile,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:412-430)
```java
	@PostMapping(value = "/private/file")
	@ResponseStatus(HttpStatus.CREATED)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void upload(@RequestParam("file") MultipartFile file, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		ContentFile f = new ContentFile();
		f.setContentType(file.getContentType());
		f.setName(file.getOriginalFilename());
		try {
			f.setFile(file.getBytes());
		} catch (IOException e) {
			throw new ServiceRuntimeException("Error while getting file bytes");
		}

		contentFacade.addContentFile(f, merchantStore.getCode());

	}
```

### com.salesmanager.shop.store.api.v1.content.ContentApi#uploadMultipleFiles(MultipartFile,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java:432-454)
```java
	@PostMapping(value = "/private/files", consumes = { MediaType.MULTIPART_FORM_DATA_VALUE })
	@ResponseStatus(HttpStatus.CREATED)
	@ApiImplicitParams({
			// @ApiImplicitParam(name = "file[]", value = "File stream object",
			// required = true,dataType = "MultipartFile",allowMultiple = true),
			@ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void uploadMultipleFiles(@RequestParam(value = "file[]", required = true) MultipartFile[] files,
			@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {

		for (MultipartFile f : files) {
			ContentFile cf = new ContentFile();
			cf.setContentType(f.getContentType());
			cf.setName(f.getName());
			try {
				cf.setFile(f.getBytes());
				contentFacade.addContentFile(cf, merchantStore.getCode());
			} catch (IOException e) {
				throw new ServiceRuntimeException("Error while getting file bytes");
			}
		}

	}
```

### com.salesmanager.shop.store.api.v1.customer.AuthenticateCustomerApi#authenticate(AuthenticationRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java:157-196)
```java
    @RequestMapping(value = "/customer/login", method = RequestMethod.POST, produces ={ "application/json" })
    @ApiOperation(httpMethod = "POST", value = "Authenticates a customer to the application", notes = "Customer can authenticate after registration, request is {\"username\":\"admin\",\"password\":\"password\"}",response = ResponseEntity.class)
    @ResponseBody
    public ResponseEntity<?> authenticate(@RequestBody @Valid AuthenticationRequest authenticationRequest) throws AuthenticationException {

    	//TODO SET STORE in flow
        // Perform the security
        Authentication authentication = null;
        try {
            
    
                //to be used when username and password are set
                authentication = jwtCustomerAuthenticationManager.authenticate(
                        new UsernamePasswordAuthenticationToken(
                                authenticationRequest.getUsername(),
                                authenticationRequest.getPassword()
                        )
                );

        } catch(BadCredentialsException unn) {
        	return new ResponseEntity<>("{\"message\":\"Bad credentials\"}",HttpStatus.UNAUTHORIZED);
        } catch(Exception e) {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
        
        if(authentication == null) {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }

        SecurityContextHolder.getContext().setAuthentication(authentication);

        // Reload password post-security so we can generate token
        // todo create one for social
        final JWTUser userDetails = (JWTUser)jwtCustomerDetailsService.loadUserByUsername(authenticationRequest.getUsername());
        
        final String token = jwtTokenUtil.generateToken(userDetails);

        // Return the token
        return ResponseEntity.ok(new AuthenticationResponse(userDetails.getId(),token));
    }
```

### com.salesmanager.shop.store.api.v1.customer.AuthenticateCustomerApi#changePassword(PasswordRequest,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java:215-245)
```java
    @RequestMapping(value = "/auth/customer/password", method = RequestMethod.POST, produces ={ "application/json" })
    @ApiOperation(httpMethod = "POST", value = "Sends a request to reset password", notes = "Password reset request is {\"username\":\"test@email.com\"}",response = ResponseEntity.class)
    public ResponseEntity<?> changePassword(@RequestBody @Valid PasswordRequest passwordRequest, HttpServletRequest request) {


        try {
            
            MerchantStore merchantStore = storeFacade.getByCode(request);

            Customer customer = customerFacade.getCustomerByUserName(passwordRequest.getUsername(), merchantStore);
            
            if(customer == null){
                return ResponseEntity.notFound().build();
            }
            
            //need to validate if password matches
            if(!customerFacade.passwordMatch(passwordRequest.getCurrent(), customer)) {
              throw new ResourceNotFoundException("Username or password does not match");
            }
            
            if(!passwordRequest.getPassword().equals(passwordRequest.getRepeatPassword())) {
              throw new ResourceNotFoundException("Both passwords do not match");
            }
            
            customerFacade.changePassword(customer, passwordRequest.getPassword());           
            return ResponseEntity.ok(Void.class);
            
        } catch(Exception e) {
            return ResponseEntity.badRequest().body("Exception when reseting password "+e.getMessage());
        }
    }
```

### com.salesmanager.shop.store.api.v1.customer.AuthenticateCustomerApi#refreshToken(HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java:198-211)
```java
    @RequestMapping(value = "/auth/customer/refresh", method = RequestMethod.GET, produces ={ "application/json" })
    public ResponseEntity<?> refreshToken(HttpServletRequest request) {
        String token = request.getHeader(tokenHeader);

        String username = jwtTokenUtil.getUsernameFromToken(token);
        JWTUser user = (JWTUser) jwtCustomerDetailsService.loadUserByUsername(username);

        if (jwtTokenUtil.canTokenBeRefreshed(token, user.getLastPasswordResetDate())) {
            String refreshedToken = jwtTokenUtil.refreshToken(token);
            return ResponseEntity.ok(new AuthenticationResponse(user.getId(),refreshedToken));
        } else {
            return ResponseEntity.badRequest().body(null);
        }
    }
```

### com.salesmanager.shop.store.api.v1.customer.AuthenticateCustomerApi#register(PersistableCustomer,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java:94-148)
```java
    @RequestMapping( value={"/customer/register"}, method=RequestMethod.POST, produces ={ "application/json" })
    @ResponseStatus(HttpStatus.CREATED)
    @ApiOperation(httpMethod = "POST", value = "Registers a customer to the application", notes = "Used as self-served operation",response = AuthenticationResponse.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
		@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
    @ResponseBody
    public ResponseEntity<?> register(
    		@Valid @RequestBody PersistableCustomer customer, 
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) throws Exception {


            customer.setUserName(customer.getEmailAddress());
            
			if(customerFacade.checkIfUserExists(customer.getUserName(),  merchantStore)) {
				//409 Conflict
				throw new GenericRuntimeException("409", "Customer with email [" + customer.getEmailAddress() + "] is already registered");
			}
            
            Validate.notNull(customer.getUserName(),"Username cannot be null");
            Validate.notNull(customer.getBilling(),"Requires customer Country code");
            Validate.notNull(customer.getBilling().getCountry(),"Requires customer Country code");
            
            customerFacade.registerCustomer(customer, merchantStore, language);
            
            // Perform the security
            Authentication authentication = null;
            try {
                
                authentication = jwtCustomerAuthenticationManager.authenticate(
                        new UsernamePasswordAuthenticationToken(
                                customer.getUserName(),
                                customer.getPassword()
                        )
                );
                
            } catch(Exception e) {
                return new ResponseEntity<>(HttpStatus.NOT_FOUND);
            }
            
            if(authentication == null) {
                return new ResponseEntity<>(HttpStatus.NOT_FOUND);
            }

            SecurityContextHolder.getContext().setAuthentication(authentication);

            // Reload password post-security so we can generate token
            final JWTUser userDetails = (JWTUser)jwtCustomerDetailsService.loadUserByUsername(customer.getUserName());
            final String token = jwtTokenUtil.generateToken(userDetails);

            // Return the token
            return ResponseEntity.ok(new AuthenticationResponse(customer.getId(),token));

        
    }
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#create(MerchantStore,Language,PersistableCustomer) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:62-69)
```java
	@PostMapping("/private/customer")
	@ApiOperation(httpMethod = "POST", value = "Creates a customer", notes = "Requires administration access", produces = "application/json", response = ReadableCustomer.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public ReadableCustomer create(@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language,
			@Valid @RequestBody PersistableCustomer customer) {
		return customerFacade.create(customer, merchantStore, language);

	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#delete(Long,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:91-105)
```java
	@DeleteMapping("/private/customer/{id}")
	@ApiOperation(httpMethod = "DELETE", value = "Deletes a customer", notes = "Requires administration access")
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public void delete(@PathVariable Long id, @ApiIgnore MerchantStore merchantStore) {
		
		String authenticatedUser = userFacade.authenticatedUser();
		if (authenticatedUser == null) {
			throw new UnauthorizedException();
		}

		userFacade.authorizedGroup(authenticatedUser, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()));
    	
		
		customerFacade.deleteById(id);
	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#delete(MerchantStore,Language,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:183-204)
```java
	@DeleteMapping("/auth/customer/")
	@ApiOperation(httpMethod = "DELETE", value = "Deletes a loged in customer profile", notes = "Requires authentication", produces = "application/json", response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public void delete(@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language,
			HttpServletRequest request) {

		Principal principal = request.getUserPrincipal();
		String userName = principal.getName();
		
		Customer customer;
		try {
			customer = customerFacade.getCustomerByUserName(userName, merchantStore);
			if(customer == null) {
				throw new ResourceNotFoundException("Customer [" + userName + "] not found");
			}
			customerFacade.delete(customer);
		} catch (Exception e) {
			throw new ServiceRuntimeException("An error occured while deleting customer ["+userName+"]");
		}
		

	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#get(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:133-139)
```java
	@GetMapping("/private/customer/{id}")
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableCustomer get(@PathVariable Long id, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {
		return customerFacade.getCustomerById(id, merchantStore, language);
	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#getAuthUser(MerchantStore,Language,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:149-157)
```java
	@GetMapping({ "/private/customer/profile", "/auth/customer/profile" })
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableCustomer getAuthUser(@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language,
			HttpServletRequest request) {
		Principal principal = request.getUserPrincipal();
		String userName = principal.getName();
		return customerFacade.getCustomerByNick(userName, merchantStore, language);
	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#list(Integer,Integer,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:116-124)
```java
	@GetMapping("/private/customers")
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableCustomerList list(@RequestParam(value = "page", required = false) Integer page,
			@RequestParam(value = "count", required = false) Integer count, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {
		CustomerCriteria customerCriteria = createCustomerCriteria(page, count);
		return customerFacade.getListByStore(merchantStore, customerCriteria, language);
	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#update(Long,MerchantStore,PersistableCustomer) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:71-79)
```java
	@PutMapping("/private/customer/{id}")
	@ApiOperation(httpMethod = "PUT", value = "Updates a customer", notes = "Requires administration access", produces = "application/json", response = PersistableCustomer.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public PersistableCustomer update(@PathVariable Long id, @ApiIgnore MerchantStore merchantStore,
			@Valid @RequestBody PersistableCustomer customer) {

		customer.setId(id);
		return customerFacade.update(customer, merchantStore);
	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#update(MerchantStore,PersistableCustomer,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:171-181)
```java
	@PatchMapping("/auth/customer/")
	@ApiOperation(httpMethod = "PATCH", value = "Updates a loged in customer profile", notes = "Requires authentication", produces = "application/json", response = PersistableCustomer.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public PersistableCustomer update(@ApiIgnore MerchantStore merchantStore,
			@Valid @RequestBody PersistableCustomer customer, HttpServletRequest request) {

		Principal principal = request.getUserPrincipal();
		String userName = principal.getName();

		return customerFacade.update(userName, customer, merchantStore);
	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#updateAddress(Long,MerchantStore,PersistableCustomer) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:81-89)
```java
	@PatchMapping("/private/customer/{id}/address")
	@ApiOperation(httpMethod = "PATCH", value = "Updates a customer", notes = "Requires administration access", produces = "application/json", response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public void updateAddress(@PathVariable Long id, @ApiIgnore MerchantStore merchantStore,
			@RequestBody PersistableCustomer customer) {

		customer.setId(id);
		customerFacade.updateAddress(customer, merchantStore);
	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerApi#updateAuthUserAddress(MerchantStore,PersistableCustomer,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java:159-169)
```java
	@PatchMapping("/auth/customer/address")
	@ApiOperation(httpMethod = "PATCH", value = "Updates a loged in customer address", notes = "Requires authentication", produces = "application/json", response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT") })
	public void updateAuthUserAddress(@ApiIgnore MerchantStore merchantStore, @RequestBody PersistableCustomer customer,
			HttpServletRequest request) {
		Principal principal = request.getUserPrincipal();
		String userName = principal.getName();

		customerFacade.updateAddress(userName, customer, merchantStore);

	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerNewsletterApi#create(PersistableCustomerOptin,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java:49-64)
```java
  @PostMapping("/newsletter")
  @ApiOperation(
      httpMethod = "POST",
      value = "Creates a newsletter optin",
      notes = "",
      produces = "application/json")
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en")
  })
  public void create(
      @Valid @RequestBody PersistableCustomerOptin optin,
      @ApiIgnore MerchantStore merchantStore,
      @ApiIgnore Language language) {
		customerFacade.optinCustomer(optin, merchantStore);
	}
```

### com.salesmanager.shop.store.api.v1.customer.CustomerNewsletterApi#delete(String,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java:81-90)
```java
  @DeleteMapping("/newsletter/{email}")
  @ApiOperation(
      httpMethod = "DELETE",
      value = "Deletes a customer",
      notes = "Requires administration access",
      response = Void.class)
  public ResponseEntity<Void> delete(
      @PathVariable String email, HttpServletRequest request, HttpServletResponse response) {
    throw new UnsupportedOperationException();
  }
```

### com.salesmanager.shop.store.api.v1.customer.CustomerNewsletterApi#update(String,PersistableCustomer,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java:66-79)
```java
  @PutMapping("/newsletter/{email}")
  @ApiOperation(
      httpMethod = "PUT",
      value = "Updates a customer",
      notes = "Requires administration access",
      produces = "application/json",
      response = PersistableCustomer.class)
  public void update(
      @PathVariable String email,
      @Valid @RequestBody PersistableCustomer customer,
      HttpServletRequest request,
      HttpServletResponse response) {
    throw new UnsupportedOperationException();
  }
```

### com.salesmanager.shop.store.api.v1.customer.CustomerReviewApi#create(Long,PersistableCustomerReview,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java:64-76)
```java
  @PostMapping("/private/customers/{id}/reviews")
  @ResponseStatus(HttpStatus.CREATED)
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en")
  })
  public PersistableCustomerReview create(
      @PathVariable final Long id,
      @Valid @RequestBody PersistableCustomerReview review,
      @ApiIgnore MerchantStore merchantStore,
      @ApiIgnore Language language) {
    return customerFacade.createCustomerReview(id, review, merchantStore, language);
  }
```

### com.salesmanager.shop.store.api.v1.customer.CustomerReviewApi#delete(Long,Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java:98-105)
```java
  @DeleteMapping("/private/customers/{id}/reviews/{reviewId}")
  public void delete(
      @PathVariable final Long id,
      @PathVariable final Long reviewId,
      @ApiIgnore MerchantStore merchantStore,
      @ApiIgnore Language language) {
    customerFacade.deleteCustomerReview(id, reviewId, merchantStore, language);
  }
```

### com.salesmanager.shop.store.api.v1.customer.CustomerReviewApi#getAll(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java:78-86)
```java
  @GetMapping("/customers/{id}/reviews")
  @ApiImplicitParams({
      @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
      @ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en")
  })
  public List<ReadableCustomerReview> getAll(
      @PathVariable final Long id, @ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {
    return customerFacade.getAllCustomerReviewsByReviewed(id, merchantStore, language);
  }
```

### com.salesmanager.shop.store.api.v1.customer.CustomerReviewApi#update(Long,Long,PersistableCustomerReview,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java:88-96)
```java
	@PutMapping("/private/customers/{id}/reviews/{reviewid}")
  public PersistableCustomerReview update(
      @PathVariable final Long id,
      @PathVariable final Long reviewId,
      @Valid @RequestBody PersistableCustomerReview review,
      @ApiIgnore MerchantStore merchantStore,
      @ApiIgnore Language language) {
      return customerFacade.updateCustomerReview(id, reviewId, review, merchantStore, language);
	}
```

### com.salesmanager.shop.store.api.v1.customer.ResetCustomerPasswordApi#changePassword(PasswordRequest,String,String,MerchantStore,Language,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java:105-126)
```java
	@RequestMapping(value = "/customer/{store}/password/{token}", method = RequestMethod.POST, produces = {
			"application/json" })
	@ApiOperation(httpMethod = "POST", value = "Change customer password", response = Void.class)
	public void changePassword(
			@RequestBody @Valid PasswordRequest passwordRequest, 
			@PathVariable String store,
			@PathVariable String token, @ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language,
			HttpServletRequest request) {

		// validate password
		if (StringUtils.isBlank(passwordRequest.getPassword())
				|| StringUtils.isBlank(passwordRequest.getRepeatPassword())) {
			throw new RestApiException("400", "Password don't match");
		}

		if (!passwordRequest.getPassword().equals(passwordRequest.getRepeatPassword())) {
			throw new RestApiException("400", "Password don't match");
		}

		customerFacade.resetPassword(passwordRequest.getPassword(), token, store);

	}
```

### com.salesmanager.shop.store.api.v1.customer.ResetCustomerPasswordApi#passwordResetRequest(MerchantStore,Language,ResetPasswordRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java:55-65)
```java
	@ResponseStatus(HttpStatus.OK)
	@PostMapping(value = { "/customer/password/reset/request" }, produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "POST", value = "Launch customer password reset flow", notes = "", response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void passwordResetRequest(@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language,
			@Valid @RequestBody ResetPasswordRequest customer) {

		customerFacade.requestPasswordReset(customer.getUsername(), customer.getReturnUrl(), merchantStore, language);

	}
```

### com.salesmanager.shop.store.api.v1.customer.ResetCustomerPasswordApi#passwordResetVerify(String,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java:75-94)
```java
	@ResponseStatus(HttpStatus.OK)
	@GetMapping(value = { "/customer/{store}/reset/{token}" }, produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Validate customer password reset token", notes = "", response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void passwordResetVerify(
			@PathVariable String store, @PathVariable String token,
			@ApiIgnore MerchantStore merchantStore, @ApiIgnore Language language) {

		/**
		 * Receives reset token Needs to validate if user found from token Needs
		 * to validate if token has expired
		 * 
		 * If no problem void is returned otherwise throw OperationNotAllowed
		 * All of this in UserFacade
		 */

		customerFacade.verifyPasswordRequestToken(token, store);

	}
```

### com.salesmanager.shop.store.api.v1.marketplace.MarketPlaceApi#marketPlace(String,String) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java:54-61)
```java
	@GetMapping("/private/marketplace/{store}")
	@ApiOperation(httpMethod = "GET", value = "Get market place meta-data", notes = "", produces = "application/json", response = ReadableMarketPlace.class)
	public ReadableMarketPlace marketPlace(@PathVariable String store,
			@RequestParam(value = "lang", required = false) String lang) {

		Language language = languageUtils.getServiceLanguage(lang);
		return marketPlaceFacade.get(store, language);
	}
```

### com.salesmanager.shop.store.api.v1.marketplace.MarketPlaceApi#signup(SignupStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java:64-93)
```java
	@PostMapping("/store/signup")
	@ApiOperation(httpMethod = "POST", value = "Signup store", notes = "", produces = "application/json", response = Void.class)
	public void signup(@RequestBody SignupStore store, @ApiIgnore Language language) {

		ReadableUser user = null;
		try {
			// check if user exists
			user = userFacade.findByUserName(store.getEmail());

		} catch (ResourceNotFoundException ignore) {//that is what will happen if user does not exists
		}

		if (user != null) {
			throw new OperationNotAllowedException(
					"User [" + store.getEmail() + "] already exist and cannot be registered");
		}

		// check if store exists
		if (storeFacade.existByCode(store.getCode())) {
			throw new OperationNotAllowedException(
					"Store [" + store.getCode() + "] already exist and cannot be registered");
		}

		// create user

		// create store

		// send notification

	}
```

### com.salesmanager.shop.store.api.v1.marketplace.MarketPlaceApi#storeSignupVerify(String,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java:95-113)
```java
	@ResponseStatus(HttpStatus.OK)
	@GetMapping(value = { "/store/{store}/signup/{token}" }, produces = MediaType.APPLICATION_JSON_VALUE)
	@ApiOperation(httpMethod = "GET", value = "Validate store signup token", notes = "", response = Void.class)
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public void storeSignupVerify(@PathVariable String store, @PathVariable String token,
			@ApiIgnore MerchantStore merchantStore, 
			@ApiIgnore Language language) {

		/**
		 * Receives signup token. Needs to validate if a store
		 * to validate if token has expired
		 * 
		 * If no problem void is returned otherwise throw OperationNotAllowed
		 */

		//TBD

	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#checkout(String,PersistableAnonymousOrder,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:402-471)
```java
	@RequestMapping(value = { "/cart/{code}/checkout" }, method = RequestMethod.POST)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableOrderConfirmation checkout(
			@PathVariable final String code,//shopping cart
			@Valid @RequestBody PersistableAnonymousOrder order,//order
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		Validate.notNull(order.getCustomer(), "Customer must not be null");


		ShoppingCart cart;
		try {
			cart = shoppingCartService.getByCode(code, merchantStore);

			if (cart == null) {
				throw new ResourceNotFoundException("Cart code " + code + " does not exist");
			}

			//security password validation
			PersistableCustomer presistableCustomer = order.getCustomer();
			if(!StringUtils.isBlank(presistableCustomer.getPassword())) { //validate customer password
				credentialsService.validateCredentials(presistableCustomer.getPassword(), presistableCustomer.getRepeatPassword(), merchantStore, language);
			}

			Customer customer = new Customer();
			customer = customerFacade.populateCustomerModel(customer, order.getCustomer(), merchantStore, language);

			if(!StringUtils.isBlank(presistableCustomer.getPassword())) {
				//check if customer already exist
				customer.setAnonymous(false);
				customer.setNick(customer.getEmailAddress()); //username
				if(customerFacadev1.checkIfUserExists(customer.getNick(),  merchantStore)) {
					//409 Conflict
					throw new GenericRuntimeException("409", "Customer with email [" + customer.getEmailAddress() + "] is already registered");
				}
			}


			order.setShoppingCartId(cart.getId());

			Order modelOrder = orderFacade.processOrder(order, customer, merchantStore, language,
					LocaleUtils.getLocale(language));
			Long orderId = modelOrder.getId();
			//populate order confirmation
			order.setId(orderId);
			// set customer id
			order.getCustomer().setId(modelOrder.getCustomerId());

			return orderFacadeV1.orderConfirmation(modelOrder, customer, merchantStore, language);


		} catch (Exception e) {
			if(e instanceof CredentialsException) {
				throw new GenericRuntimeException("412","Credentials creation Failed [" + e.getMessage() + "]");
			}
			String message = e.getMessage();
			if(StringUtils.isBlank(message)) {//exception type
				message = "APP-BACKEND";
				if(e.getCause() instanceof com.salesmanager.core.modules.integration.IntegrationException) {
					message = "Integration problen occured to complete order";
				}
			}
			throw new ServiceRuntimeException("Error during checkout [" + message + "]", e);
		}

	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#checkout(String,PersistableOrder,MerchantStore,Language,HttpServletRequest,HttpServletResponse,Locale) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:343-392)
```java
	@RequestMapping(value = { "/auth/cart/{code}/checkout" }, method = RequestMethod.POST)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableOrderConfirmation checkout(
			@PathVariable final String code, //shopping cart
			@Valid @RequestBody PersistableOrder order, // order
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language,
			HttpServletRequest request,
			HttpServletResponse response, Locale locale) throws Exception {

		try {
			Principal principal = request.getUserPrincipal();
			String userName = principal.getName();

			Customer customer = customerService.getByNick(userName);

			if (customer == null) {
				response.sendError(401, "Error while performing checkout customer not authorized");
				return null;
			}

			ShoppingCart cart = shoppingCartService.getByCode(code, merchantStore);
			if (cart == null) {
				throw new ResourceNotFoundException("Cart code " + code + " does not exist");
			}

			order.setShoppingCartId(cart.getId());
			order.setCustomerId(customer.getId());//That is an existing customer purchasing

			Order modelOrder = orderFacade.processOrder(order, customer, merchantStore, language, locale);
			Long orderId = modelOrder.getId();
			modelOrder.setId(orderId);


			return orderFacadeV1.orderConfirmation(modelOrder, customer, merchantStore, language);



		} catch (Exception e) {
			LOGGER.error("Error while processing checkout", e);
			try {
				response.sendError(503, "Error while processing checkout " + e.getMessage());
			} catch (Exception ignore) {
			}
			return null;
		}
	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#get(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:263-281)
```java
	@RequestMapping(value = { "/private/orders/{id}" }, method = RequestMethod.GET)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableOrder get(
			@PathVariable final Long id,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		String user = authorizationUtils.authenticatedUser();
		authorizationUtils.authorizeUser(user, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN,
				Constants.GROUP_ADMIN_ORDER, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()), merchantStore);


		ReadableOrder order = orderFacade.getReadableOrder(id, merchantStore, language);

		return order;
	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#getOrder(Long,MerchantStore,Language,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:292-331)
```java
	@RequestMapping(value = { "/auth/orders/{id}" }, method = RequestMethod.GET)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableOrder getOrder(@PathVariable final Long id, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language, HttpServletRequest request, HttpServletResponse response) throws Exception {
		Principal principal = request.getUserPrincipal();
		String userName = principal.getName();

		Customer customer = customerService.getByNick(userName);

		if (customer == null) {
			response.sendError(401, "Error while performing checkout customer not authorized");
			return null;
		}

		ReadableOrder order = orderFacade.getReadableOrder(id, merchantStore, language);

		if (order == null) {
			LOGGER.error("Order is null for id " + id);
			response.sendError(404, "Order is null for id " + id);
			return null;
		}

		if (order.getCustomer() == null) {
			LOGGER.error("Order is null for customer " + principal);
			response.sendError(404, "Order is null for customer " + principal);
			return null;
		}

		if (order.getCustomer().getId() != null
				&& order.getCustomer().getId().longValue() != customer.getId().longValue()) {
			LOGGER.error("Order is null for customer " + principal);
			response.sendError(404, "Order is null for customer " + principal);
			return null;
		}

		return order;
	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#list(Integer,Integer,MerchantStore,Language,HttpServletRequest,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:165-208)
```java
	@RequestMapping(value = { "/auth/orders" }, method = RequestMethod.GET)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableOrderList list(@RequestParam(value = "page", required = false) Integer page,
			@RequestParam(value = "count", required = false) Integer count, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language, HttpServletRequest request, HttpServletResponse response) throws Exception {

		Principal principal = request.getUserPrincipal();
		String userName = principal.getName();

		Customer customer = customerService.getByNick(userName);

		if (customer == null) {
			response.sendError(401, "Error while listing orders, customer not authorized");
			return null;
		}

		if (page == null) {
			page = new Integer(0);
		}
		if (count == null) {
			count = new Integer(100);
		}

		ReadableCustomer readableCustomer = new ReadableCustomer();
		ReadableCustomerPopulator customerPopulator = new ReadableCustomerPopulator();
		customerPopulator.populate(customer, readableCustomer, merchantStore, language);

		ReadableOrderList returnList = orderFacade.getReadableOrderList(merchantStore, customer, page, count, language);

		if (returnList == null) {
			returnList = new ReadableOrderList();
		}

		List<ReadableOrder> orders = returnList.getOrders();
		if (!CollectionUtils.isEmpty(orders)) {
			for (ReadableOrder order : orders) {
				order.setCustomer(readableCustomer);
			}
		}
		return returnList;
	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#list(Integer,Integer,String,Long,String,String,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:220-254)
```java
	@RequestMapping(value = { "/private/orders" }, method = RequestMethod.GET)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	public ReadableOrderList list(
			@RequestParam(value = "count", required = false, defaultValue = DEFAULT_ORDER_LIST_COUNT) Integer count,
			@RequestParam(value = "page", required = false, defaultValue = "0") Integer page,
			@RequestParam(value = "name", required = false) String name,
			@RequestParam(value = "id", required = false) Long id,
			@RequestParam(value = "status", required = false) String status,
			@RequestParam(value = "phone", required = false) String phone,
			@RequestParam(value = "email", required = false) String email,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		OrderCriteria orderCriteria = new OrderCriteria();
		orderCriteria.setPageSize(count);
		orderCriteria.setStartPage(page);

		orderCriteria.setCustomerName(name);
		orderCriteria.setCustomerPhone(phone);
		orderCriteria.setStatus(status);
		orderCriteria.setEmail(email);
		orderCriteria.setId(id);


		String user = authorizationUtils.authenticatedUser();
		authorizationUtils.authorizeUser(user, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN,
				Constants.GROUP_ADMIN_ORDER, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()), merchantStore);

		ReadableOrderList orders = orderFacade.getReadableOrderList(orderCriteria, merchantStore);


		return orders;

	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#list(Long,Integer,Integer,MerchantStore,Language,HttpServletResponse) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:112-153)
```java
	@RequestMapping(value = { "/private/orders/customers/{id}" }, method = RequestMethod.GET)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public ReadableOrderList list(@PathVariable final Long id,
			@RequestParam(value = "start", required = false) Integer start,
			@RequestParam(value = "count", required = false) Integer count, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language, HttpServletResponse response) throws Exception {

		Customer customer = customerService.getById(id);

		if (customer == null) {
			LOGGER.error("Customer is null for id " + id);
			response.sendError(404, "Customer is null for id " + id);
			return null;
		}

		if (start == null) {
			start = new Integer(0);
		}
		if (count == null) {
			count = new Integer(100);
		}

		ReadableCustomer readableCustomer = new ReadableCustomer();
		ReadableCustomerPopulator customerPopulator = new ReadableCustomerPopulator();
		customerPopulator.populate(customer, readableCustomer, merchantStore, language);

		ReadableOrderList returnList = orderFacade.getReadableOrderList(merchantStore, customer, start, count,
				language);

		List<ReadableOrder> orders = returnList.getOrders();

		if (!CollectionUtils.isEmpty(orders)) {
			for (ReadableOrder order : orders) {
				order.setCustomer(readableCustomer);
			}
		}

		return returnList;
	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#updateOrderCustomer(Long,PersistableCustomer,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:473-492)
```java
	@RequestMapping(value = { "/private/orders/{id}/customer" }, method = RequestMethod.PATCH)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({
			@ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public void updateOrderCustomer(
			@PathVariable final Long id,
			@Valid @RequestBody PersistableCustomer orderCustomer,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		String user = authorizationUtils.authenticatedUser();
		authorizationUtils.authorizeUser(user, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN,
				Constants.GROUP_ADMIN_ORDER, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()), merchantStore);


		orderFacade.updateOrderCustomre(id, orderCustomer, merchantStore);
		return;
	}
```

### com.salesmanager.shop.store.api.v1.order.OrderApi#updateOrderStatus(Long,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java:494-519)
```java
	@RequestMapping(value = { "/private/orders/{id}/status" }, method = RequestMethod.PUT)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({
			@ApiImplicitParam(name = "store", dataType = "string", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "string", defaultValue = "en") })
	public void updateOrderStatus(
			@PathVariable final Long id,
			@Valid @RequestBody String status,
			@ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {

		String user = authorizationUtils.authenticatedUser();
		authorizationUtils.authorizeUser(user, Stream.of(Constants.GROUP_SUPERADMIN, Constants.GROUP_ADMIN,
				Constants.GROUP_ADMIN_ORDER, Constants.GROUP_ADMIN_RETAIL).collect(Collectors.toList()), merchantStore);

		Order order = orderService.getOrder(id, merchantStore);
		if (order == null) {
			throw new GenericRuntimeException("412", "Order not found [" + id + "]");
		}

		OrderStatus statusEnum = OrderStatus.valueOf(status);

		orderFacade.updateOrderStatus(order, statusEnum, merchantStore);
		return;
	}
```

### com.salesmanager.shop.store.api.v1.order.OrderPaymentApi#authorizePayment(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java:353-361)
```java
	@RequestMapping(value = { "/private/orders/{id}/authorize" }, method = RequestMethod.POST)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableTransaction authorizePayment(@PathVariable Long id, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {
		return null;
	}
```

### com.salesmanager.shop.store.api.v1.order.OrderPaymentApi#capturePayment(Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java:292-325)
```java
	@RequestMapping(value = { "/private/orders/{id}/capture" }, method = RequestMethod.POST)
	@ResponseStatus(HttpStatus.OK)
	@ResponseBody
	@ApiImplicitParams({ @ApiImplicitParam(name = "store", dataType = "String", defaultValue = "DEFAULT"),
			@ApiImplicitParam(name = "lang", dataType = "String", defaultValue = "en") })
	public ReadableTransaction capturePayment(@PathVariable Long id, @ApiIgnore MerchantStore merchantStore,
			@ApiIgnore Language language) {
		/*
		 * try {
		 * 
		 * // need order Order order = orderService.getById(id);
		 * 
		 * if (order == null) { response.sendError(404, "Order id " + id +
		 * " does not exist"); return null; }
		 * 
		 * // need customer Customer customer =
		 * customerService.getById(order.getCustomerId());
		 * 
		 * if (customer == null) { response.sendError(404, "Order id " + id +
		 * " contains an invalid customer " + order.getCustomerId()); return
		 * null; }
		 * 
		 * ReadableTransaction transaction =
		 * orderFacade.captureOrder(merchantStore, order, customer, language);
		 * 
		 * return transaction;
		 * 
		 * } catch (Exception e) { LOGGER.error("Error while capturing payment",
		 * e); try { response.sendError(503, "Error while capturing payment " +
		 * e.getMessage()); } catch (Exception ignore) { } return null; }
		 */

		return null;
	}
```

### com.salesmanager.shop.store.api.v1.references.ReferencesApi#getCountry(Language,HttpServletRequest) (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java:74-78)
```java
  @GetMapping("/country")
  public List<ReadableCountry> getCountry(@ApiIgnore Language language, HttpServletRequest request) {
    MerchantStore merchantStore = storeFacade.getByCode(request);
    return countryFacade.getListCountryZones(language, merchantStore);
  }
```

### com.salesmanager.core.business.services.shipping.ShippingServiceImpl#getShippingQuote(Long,MerchantStore,Delivery,List,Language) (sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingServiceImpl.java:373-754)
```java
	@Override
	public ShippingQuote getShippingQuote(Long shoppingCartId, MerchantStore store, Delivery delivery, List<ShippingProduct> products, Language language) throws ServiceException  {
		
		
		//ShippingConfiguration -> Global configuration of a given store
		//IntegrationConfiguration -> Configuration of a given module
		//IntegrationModule -> The concrete module as defined in integrationmodules.properties
		
		//delivery without postal code is accepted
		Validate.notNull(store,"MerchantStore must not be null");
		Validate.notNull(delivery,"Delivery must not be null");
		Validate.notEmpty(products,"products must not be empty");
		Validate.notNull(language,"Language must not be null");
		
		
		
		ShippingQuote shippingQuote = new ShippingQuote();
		ShippingQuoteModule shippingQuoteModule = null;
		
		try {
			
			
			if(StringUtils.isBlank(delivery.getPostalCode())) {
				shippingQuote.getWarnings().add("No postal code in delivery address");
				shippingQuote.setShippingReturnCode(ShippingQuote.NO_POSTAL_CODE);
			}
		
			//get configuration
			ShippingConfiguration shippingConfiguration = getShippingConfiguration(store);
			ShippingType shippingType = ShippingType.INTERNATIONAL;
			
			/** get shipping origin **/
			ShippingOrigin shippingOrigin = shippingOriginService.getByStore(store);
			if(shippingOrigin == null || !shippingOrigin.isActive()) {
				shippingOrigin = new ShippingOrigin();
				shippingOrigin.setAddress(store.getStoreaddress());
				shippingOrigin.setCity(store.getStorecity());
				shippingOrigin.setCountry(store.getCountry());
				shippingOrigin.setPostalCode(store.getStorepostalcode());
				shippingOrigin.setState(store.getStorestateprovince());
				shippingOrigin.setZone(store.getZone());
			}
			
			
			if(shippingConfiguration==null) {
				shippingConfiguration = new ShippingConfiguration();
			}
			
			if(shippingConfiguration.getShippingType()!=null) {
					shippingType = shippingConfiguration.getShippingType();
			}

			//look if customer country code excluded
			Country shipCountry = delivery.getCountry();
			
			//a ship to country is required
			Validate.notNull(shipCountry,"Ship to Country cannot be null");
			Validate.notNull(store.getCountry(), "Store Country canot be null");
			
			if(shippingType.name().equals(ShippingType.NATIONAL.name())){
				//customer country must match store country
				if(!shipCountry.getIsoCode().equals(store.getCountry().getIsoCode())) {
					shippingQuote.setShippingReturnCode(ShippingQuote.NO_SHIPPING_TO_SELECTED_COUNTRY + " " + shipCountry.getIsoCode());
					return shippingQuote;
				}
			} else if(shippingType.name().equals(ShippingType.INTERNATIONAL.name())){
				
				//customer shipping country code must be in accepted list
				List<String> supportedCountries = this.getSupportedCountries(store);
				if(!supportedCountries.contains(shipCountry.getIsoCode())) {
					shippingQuote.setShippingReturnCode(ShippingQuote.NO_SHIPPING_TO_SELECTED_COUNTRY + " " + shipCountry.getIsoCode());
					return shippingQuote;
				}
			}
			
			//must have a shipping module configured
			Map<String, IntegrationConfiguration> modules = this.getShippingModulesConfigured(store);
			if(modules == null){
				shippingQuote.setShippingReturnCode(ShippingQuote.NO_SHIPPING_MODULE_CONFIGURED);
				return shippingQuote;
			}

			
			/** uses this module name **/
			String moduleName = null;
			IntegrationConfiguration configuration = null;
			for(String module : modules.keySet()) {
				moduleName = module;
				configuration = modules.get(module);
				//use the first active module
				if(configuration.isActive()) {
					shippingQuoteModule = shippingModules.get(module);
					if(shippingQuoteModule instanceof ShippingQuotePrePostProcessModule) {
						shippingQuoteModule = null;
						continue;
					} else {
						break;
					}
				}
			}
			
			if(shippingQuoteModule==null){
				shippingQuote.setShippingReturnCode(ShippingQuote.NO_SHIPPING_MODULE_CONFIGURED);
				return shippingQuote;
			}
			
			/** merchant module configs **/
			List<IntegrationModule> shippingMethods = this.getShippingMethods(store);
			IntegrationModule shippingModule = null;
			for(IntegrationModule mod : shippingMethods) {
				if(mod.getCode().equals(moduleName)){
					shippingModule = mod;
					break;
				}
			}
			
			/** general module configs **/
			if(shippingModule==null) {
				shippingQuote.setShippingReturnCode(ShippingQuote.NO_SHIPPING_MODULE_CONFIGURED);
				return shippingQuote;
			}
			
			//calculate order total
			BigDecimal orderTotal = calculateOrderTotal(products,store);
			List<PackageDetails> packages = getPackagesDetails(products, store);
			
			//free shipping ?
			boolean freeShipping = false;
			if(shippingConfiguration.isFreeShippingEnabled()) {
				BigDecimal freeShippingAmount = shippingConfiguration.getOrderTotalFreeShipping();
				if(freeShippingAmount!=null) {
					if(orderTotal.doubleValue()>freeShippingAmount.doubleValue()) {
						if(shippingConfiguration.getFreeShippingType() == ShippingType.NATIONAL) {
							if(store.getCountry().getIsoCode().equals(shipCountry.getIsoCode())) {
								freeShipping = true;
								shippingQuote.setFreeShipping(true);
								shippingQuote.setFreeShippingAmount(freeShippingAmount);
								return shippingQuote;
							}
						} else {//international all
							freeShipping = true;
							shippingQuote.setFreeShipping(true);
							shippingQuote.setFreeShippingAmount(freeShippingAmount);
							return shippingQuote;
						}
	
					}
				}
			}
			

			//handling fees
			BigDecimal handlingFees = shippingConfiguration.getHandlingFees();
			if(handlingFees!=null) {
				shippingQuote.setHandlingFees(handlingFees);
			}
			
			//tax basis
			shippingQuote.setApplyTaxOnShipping(shippingConfiguration.isTaxOnShipping());
			

			Locale locale = languageService.toLocale(language, store);
			
			//invoke pre processors
			//the main pre-processor determines at runtime the shipping module
			//also available distance calculation
			if(!CollectionUtils.isEmpty(shippingModulePreProcessors)) {
				for(ShippingQuotePrePostProcessModule preProcessor : shippingModulePreProcessors) {
					//System.out.println("Using pre-processor " + preProcessor.getModuleCode());
					preProcessor.prePostProcessShippingQuotes(shippingQuote, packages, orderTotal, delivery, shippingOrigin, store, configuration, shippingModule, shippingConfiguration, shippingMethods, locale);
					//TODO switch module if required
					if(shippingQuote.getCurrentShippingModule()!=null && !shippingQuote.getCurrentShippingModule().getCode().equals(shippingModule.getCode())) {
						shippingModule = shippingQuote.getCurrentShippingModule();//determines the shipping module
						configuration = modules.get(shippingModule.getCode());
						if(configuration!=null) {
							if(configuration.isActive()) {
								moduleName = shippingModule.getCode();
								shippingQuoteModule = this.shippingModules.get(shippingModule.getCode());
								configuration = modules.get(shippingModule.getCode());
							} //TODO use default
						}
						
					}
				}
			}

			//invoke module
			List<ShippingOption> shippingOptions = null;
					
			try {
				shippingOptions = shippingQuoteModule.getShippingQuotes(shippingQuote, packages, orderTotal, delivery, shippingOrigin, store, configuration, shippingModule, shippingConfiguration, locale);
			} catch(Exception e) {
				LOGGER.error("Error while calculating shipping : " + e.getMessage(), e);
/*				merchantLogService.save(
						new MerchantLog(store,
								"Can't process " + shippingModule.getModule()
								+ " -> "
								+ e.getMessage()));
				shippingQuote.setQuoteError(e.getMessage());
				shippingQuote.setShippingReturnCode(ShippingQuote.ERROR);
				return shippingQuote;*/
			}
			
			if(shippingOptions==null && !StringUtils.isBlank(delivery.getPostalCode())) {
				
				//absolutely need to use in this case store pickup or other default shipping quote
				shippingQuote.setShippingReturnCode(ShippingQuote.NO_SHIPPING_TO_SELECTED_COUNTRY);
			}
			
			
			shippingQuote.setShippingModuleCode(moduleName);	
			
			//filter shipping options
			ShippingOptionPriceType shippingOptionPriceType = shippingConfiguration.getShippingOptionPriceType();
			ShippingOption selectedOption = null;
			
			if(shippingOptions!=null) {
				
				for(ShippingOption option : shippingOptions) {
					if(selectedOption==null) {
						selectedOption = option;
					}
					//set price text
					String priceText = pricingService.getDisplayAmount(option.getOptionPrice(), store);
					option.setOptionPriceText(priceText);
					option.setShippingModuleCode(moduleName);
				
					if(StringUtils.isBlank(option.getOptionName())) {
						
						String countryName = delivery.getCountry().getName();
						if(countryName == null) {
							Map<String,Country> deliveryCountries = countryService.getCountriesMap(language);
							Country dCountry = deliveryCountries.get(delivery.getCountry().getIsoCode());
							if(dCountry!=null) {
								countryName = dCountry.getName();
							} else {
								countryName = delivery.getCountry().getIsoCode();
							}
						}
							option.setOptionName(countryName);		
					}
				
					if(shippingOptionPriceType.name().equals(ShippingOptionPriceType.HIGHEST.name())) {

						if (option.getOptionPrice()
								.longValue() > selectedOption
								.getOptionPrice()
								.longValue()) {
							selectedOption = option;
						}
					}

				
					if(shippingOptionPriceType.name().equals(ShippingOptionPriceType.LEAST.name())) {

						if (option.getOptionPrice()
								.longValue() < selectedOption
								.getOptionPrice()
								.longValue()) {
							selectedOption = option;
						}
					}
					
				
					if(shippingOptionPriceType.name().equals(ShippingOptionPriceType.ALL.name())) {
	
						if (option.getOptionPrice()
								.longValue() < selectedOption
								.getOptionPrice()
								.longValue()) {
							selectedOption = option;
						}
					}

				}
				
				shippingQuote.setSelectedShippingOption(selectedOption);
				
				if(selectedOption!=null && !shippingOptionPriceType.name().equals(ShippingOptionPriceType.ALL.name())) {
					shippingOptions = new ArrayList<ShippingOption>();
					shippingOptions.add(selectedOption);
				}

			}
			
			/** set final delivery address **/
			shippingQuote.setDeliveryAddress(delivery);
			
			shippingQuote.setShippingOptions(shippingOptions);
			
			/** post processors **/
			//invoke pre processors
			if(!CollectionUtils.isEmpty(shippingModulePostProcessors)) {
				for(ShippingQuotePrePostProcessModule postProcessor : shippingModulePostProcessors) {
					//get module info
					
					//get module configuration
					IntegrationConfiguration integrationConfiguration = modules.get(postProcessor.getModuleCode());
					
					IntegrationModule postProcessModule = null;
					for(IntegrationModule mod : shippingMethods) {
						if(mod.getCode().equals(postProcessor.getModuleCode())){
							postProcessModule = mod;
							break;
						}
					}
					
					IntegrationModule module = postProcessModule;
					if(integrationConfiguration != null) {
						postProcessor.prePostProcessShippingQuotes(shippingQuote, packages, orderTotal, delivery, shippingOrigin, store, integrationConfiguration, module, shippingConfiguration, shippingMethods, locale);
					}
				}
			}
			String ipAddress = null;
	    	UserContext context = UserContext.getCurrentInstance();
	    	if(context != null) {
	    		ipAddress = context.getIpAddress();
	    	}
			
			if(shippingQuote!=null && CollectionUtils.isNotEmpty(shippingQuote.getShippingOptions())) {
				//save SHIPPING OPTIONS
				List<ShippingOption> finalShippingOptions = shippingQuote.getShippingOptions();
				for(ShippingOption option : finalShippingOptions) {
					
					//transform to Quote
					Quote q = new Quote();
					q.setCartId(shoppingCartId);
					q.setDelivery(delivery);
					if(!StringUtils.isBlank(ipAddress)) {
						q.setIpAddress(ipAddress);
					}
					if(!StringUtils.isBlank(option.getEstimatedNumberOfDays())) {
						try {
							q.setEstimatedNumberOfDays(Integer.valueOf(option.getEstimatedNumberOfDays()));
						} catch(Exception e) {
							LOGGER.error("Cannot cast to integer " + option.getEstimatedNumberOfDays());
						}
					}
					
					if(freeShipping) {
						q.setFreeShipping(true);
						q.setPrice(new BigDecimal(0));
						q.setModule("FREE");
						q.setOptionCode("FREE");
						q.setOptionName("FREE");
					} else {
						q.setModule(option.getShippingModuleCode());
						q.setOptionCode(option.getOptionCode());
						if(!StringUtils.isBlank(option.getOptionDeliveryDate())) {
							try {
							//q.setOptionDeliveryDate(DateUtil.formatDate(option.getOptionDeliveryDate()));
							} catch(Exception e) {
								LOGGER.error("Cannot transform to date " + option.getOptionDeliveryDate());
							}
						}
						q.setOptionName(option.getOptionName());
						q.setOptionShippingDate(new Date());
						q.setPrice(option.getOptionPrice());
						
					}
					
					if(handlingFees != null) {
						q.setHandling(handlingFees);
					}
					
					q.setQuoteDate(new Date());
					shippingQuoteService.save(q);
					option.setShippingQuoteOptionId(q.getId());
					
				}
			}
			
			
			
		} catch (Exception e) {
			LOGGER.error(e.getMessage(), e);
			throw new ServiceException(e);
		}
		
		return shippingQuote;
		
	}
```

### com.salesmanager.shop.mapper.catalog.product.ReadableProductMapper#merge(Product,ReadableProduct,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/ReadableProductMapper.java:94-469)
```java
	@Override
	public ReadableProduct merge(Product source, ReadableProduct destination, MerchantStore store, Language language) {

		Validate.notNull(source, "Product cannot be null");
		Validate.notNull(destination, "Product destination cannot be null");


		// read only product values
		// will contain options
		TreeMap<Long, ReadableProductOption> selectableOptions = new TreeMap<Long, ReadableProductOption>();

		destination.setSku(source.getSku());
		destination.setRefSku(source.getRefSku());
		destination.setId(source.getId());
		destination.setDateAvailable(DateUtil.formatDate(source.getDateAvailable()));

		ProductDescription description = null;
		if (source.getDescriptions() != null && source.getDescriptions().size() > 0) {
			for (ProductDescription desc : source.getDescriptions()) {
				if (language != null && desc.getLanguage() != null
						&& desc.getLanguage().getId().intValue() == language.getId().intValue()) {
					description = desc;
					break;
				}
			}
		}
		destination.setId(source.getId());
		destination.setAvailable(source.isAvailable());
		destination.setProductShipeable(source.isProductShipeable());

		destination.setPreOrder(source.isPreOrder());
		destination.setRefSku(source.getRefSku());
		destination.setSortOrder(source.getSortOrder());

		if (source.getType() != null) {
			ReadableProductType readableType = readableProductTypeMapper.convert(source.getType(), store, language);
			destination.setType(readableType);
		}

		if (source.getDateAvailable() != null) {
			destination.setDateAvailable(DateUtil.formatDate(source.getDateAvailable()));
		}

		if (source.getAuditSection() != null) {
			destination.setCreationDate(DateUtil.formatDate(source.getAuditSection().getDateCreated()));
		}

		destination.setProductVirtual(source.getProductVirtual());

		if (source.getProductReviewCount() != null) {
			destination.setRatingCount(source.getProductReviewCount().intValue());
		}

		if (source.getManufacturer() != null) {
			ReadableManufacturer manufacturer = readableManufacturerMapper.convert(source.getManufacturer(), store,
					language);
			destination.setManufacturer(manufacturer);
		}

		// images
		Set<ProductImage> images = source.getImages();
		if (CollectionUtils.isNotEmpty(images)) {

			List<ReadableImage> imageList = images.stream().map(i -> this.convertImage(source, i, store))
					.collect(Collectors.toList());
			destination.setImages(imageList);
		}

		if (!CollectionUtils.isEmpty(source.getAttributes())) {

			Set<ProductAttribute> attributes = source.getAttributes();

			if (!CollectionUtils.isEmpty(attributes)) {

				for (ProductAttribute attribute : attributes) {
					ReadableProductOption opt = null;
					ReadableProductAttribute attr = null;
					ReadableProductProperty property = null;
					ReadableProductPropertyValue propertyValue = null;
					ReadableProductAttributeValue attrValue = new ReadableProductAttributeValue();

					ProductOptionValue optionValue = attribute.getProductOptionValue();

					// we need to set readonly attributes only
					if (attribute.getAttributeDisplayOnly()) {// read only attribute = property

						property = createProperty(attribute, language);

						ReadableProductOption readableOption = new ReadableProductOption(); // that is the property
						ReadableProductPropertyValue readableOptionValue = new ReadableProductPropertyValue();

						readableOption.setCode(attribute.getProductOption().getCode());
						readableOption.setId(attribute.getProductOption().getId());

						Set<ProductOptionDescription> podescriptions = attribute.getProductOption().getDescriptions();
						if (podescriptions != null && podescriptions.size() > 0) {
							for (ProductOptionDescription optionDescription : podescriptions) {
								if (optionDescription.getLanguage().getCode().equals(language.getCode())) {
									readableOption.setName(optionDescription.getName());
								}
							}
						}

						property.setProperty(readableOption);

						Set<ProductOptionValueDescription> povdescriptions = attribute.getProductOptionValue()
								.getDescriptions();
						readableOptionValue.setId(attribute.getProductOptionValue().getId());
						readableOptionValue.setCode(optionValue.getCode());
						if (povdescriptions != null && povdescriptions.size() > 0) {
							for (ProductOptionValueDescription optionValueDescription : povdescriptions) {
								if (optionValueDescription.getLanguage().getCode().equals(language.getCode())) {
									readableOptionValue.setName(optionValueDescription.getName());
								}
							}
						}

						property.setPropertyValue(readableOptionValue);
						destination.getProperties().add(property);

					} else {// selectable option

						/**
						 * Returns a list of ReadableProductOptions
						 * 
						 * name lang type code List ReadableProductOptionValueEntity name description
						 * image order default
						 */

						if (selectableOptions == null) {
							selectableOptions = new TreeMap<Long, ReadableProductOption>();
						}
						opt = selectableOptions.get(attribute.getProductOption().getId());
						if (opt == null) {
							opt = createOption(attribute.getProductOption(), language);
						}
						if (opt != null) {
							selectableOptions.put(attribute.getProductOption().getId(), opt);
						}

						ReadableProductOptionValue optValue = new ReadableProductOptionValue();

						optValue.setDefaultValue(attribute.getAttributeDefault());
						// optValue.setId(attribute.getProductOptionValue().getId());
						optValue.setId(attribute.getId());
						optValue.setCode(attribute.getProductOptionValue().getCode());

						com.salesmanager.shop.model.catalog.product.attribute.ProductOptionValueDescription valueDescription = new com.salesmanager.shop.model.catalog.product.attribute.ProductOptionValueDescription();
						valueDescription.setLanguage(language.getCode());
						// optValue.setLang(language.getCode());
						if (attribute.getProductAttributePrice() != null
								&& attribute.getProductAttributePrice().doubleValue() > 0) {
							String formatedPrice = null;
							try {
								formatedPrice = pricingService.getDisplayAmount(attribute.getProductAttributePrice(),
										store);
								optValue.setPrice(formatedPrice);
							} catch (ServiceException e) {
								throw new ConversionRuntimeException(
										"Error converting product option, an exception occured with pricingService", e);
							}
						}

						if (!StringUtils.isBlank(attribute.getProductOptionValue().getProductOptionValueImage())) {
							optValue.setImage(imageUtils.buildProductPropertyImageUtils(store,
									attribute.getProductOptionValue().getProductOptionValueImage()));
						}
						optValue.setSortOrder(0);
						if (attribute.getProductOptionSortOrder() != null) {
							optValue.setSortOrder(attribute.getProductOptionSortOrder().intValue());
						}

						List<ProductOptionValueDescription> podescriptions = optionValue.getDescriptionsSettoList();
						ProductOptionValueDescription podescription = null;
						if (podescriptions != null && podescriptions.size() > 0) {
							podescription = podescriptions.get(0);
							if (podescriptions.size() > 1) {
								for (ProductOptionValueDescription optionValueDescription : podescriptions) {
									if (optionValueDescription.getLanguage().getId().intValue() == language.getId()
											.intValue()) {
										podescription = optionValueDescription;
										break;
									}
								}
							}
						}
						valueDescription.setName(podescription.getName());
						valueDescription.setDescription(podescription.getDescription());
						optValue.setDescription(valueDescription);

						if (opt != null) {
							opt.getOptionValues().add(optValue);
						}
					}
				}
			}
		}
		
		ReadableProductVariant defaultInstance = null;

		// variants
		if (!CollectionUtils.isEmpty(source.getVariants()))

		{
			List<ReadableProductVariant> instances = source
					.getVariants().stream()
					.map(i -> readableProductVariantMapper.convert(i, store, language)).collect(Collectors.toList());
			destination.setVariants(instances);
			
			/**
			 * When an item has instances
			 * Take default instance
			 * 
			 * - Set item price as default instance price
			 * - Set default image as default instance image
			 */
			
			//get default instance
			defaultInstance = instances.stream().filter(i -> i.isDefaultSelection()).findAny().orElse(null);
			

			/**
			 * variants options list variation color
			 */

			/**
			 * Returns a list of ReadableProductOptions
			 * 
			 * name lang type code List ReadableProductOptionValueEntity name description
			 * image order default
			 */

			/**
			 * Create options from instance Create a list of option values
			 */

			for (ProductVariant instance : source.getVariants()) {
				instanceToOption(selectableOptions, instance, store, language);
			}

		}

		if (selectableOptions != null) {
			List<ReadableProductOption> options = new ArrayList<ReadableProductOption>(selectableOptions.values());
			destination.setOptions(options);
		}
		
		// availability
		ProductAvailability availability = null;
		for (ProductAvailability a : source.getAvailabilities()) {
			// TODO validate region
			// if(availability.getRegion().equals(Constants.ALL_REGIONS)) {//TODO REL 3.X
			// accept a region
			
			/**
			 * Default availability
			 * store
			 * product
			 * instance null
			 * region variant null
			 */
			
			
			availability = a;
			destination.setQuantity(availability.getProductQuantity() == null ? 1 : availability.getProductQuantity());
			destination.setQuantityOrderMaximum(
					availability.getProductQuantityOrderMax() == null ? 1 : availability.getProductQuantityOrderMax());
			destination.setQuantityOrderMinimum(
					availability.getProductQuantityOrderMin() == null ? 1 : availability.getProductQuantityOrderMin());
			if (availability.getProductQuantity().intValue() > 0 && destination.isAvailable()) {
				destination.setCanBePurchased(true);
			}
			
			if(a.getProductVariant()==null && StringUtils.isEmpty(a.getRegionVariant())) {
				break;
			}
		}
		
		//if default instance

		destination.setSku(source.getSku());

		try {
			FinalPrice price = pricingService.calculateProductPrice(source);
			if (price != null) {

				destination.setFinalPrice(pricingService.getDisplayAmount(price.getFinalPrice(), store));
				destination.setPrice(price.getFinalPrice());
				destination.setOriginalPrice(pricingService.getDisplayAmount(price.getOriginalPrice(), store));

				if (price.isDiscounted()) {
					destination.setDiscounted(true);
				}

				// price appender
				if (availability != null) {
					Set<ProductPrice> prices = availability.getPrices();
					if (!CollectionUtils.isEmpty(prices)) {
						ReadableProductPrice readableProductPrice = new ReadableProductPrice();
						readableProductPrice.setDiscounted(destination.isDiscounted());
						readableProductPrice.setFinalPrice(destination.getFinalPrice());
						readableProductPrice.setOriginalPrice(destination.getOriginalPrice());

						Optional<ProductPrice> pr = prices.stream()
								.filter(p -> p.getCode().equals(ProductPrice.DEFAULT_PRICE_CODE)).findFirst();

						destination.setProductPrice(readableProductPrice);

						if (pr.isPresent() && language !=null) {
							readableProductPrice.setId(pr.get().getId());
							Optional<ProductPriceDescription> d = pr.get().getDescriptions().stream()
									.filter(desc -> desc.getLanguage().getCode().equals(language.getCode()))
									.findFirst();
							if (d.isPresent()) {
								com.salesmanager.shop.model.catalog.product.ProductPriceDescription priceDescription = new com.salesmanager.shop.model.catalog.product.ProductPriceDescription();
								priceDescription.setLanguage(language.getCode());
								priceDescription.setId(d.get().getId());
								priceDescription.setPriceAppender(d.get().getPriceAppender());
								readableProductPrice.setDescription(priceDescription);
							}
						}

					}
				}

			}

		} catch (Exception e) {
			throw new ConversionRuntimeException("An error while converting product price", e);
		}

		if (source.getProductReviewAvg() != null) {
			double avg = source.getProductReviewAvg().doubleValue();
			double rating = Math.round(avg * 2) / 2.0f;
			destination.setRating(rating);
		}

		if (source.getProductReviewCount() != null) {
			destination.setRatingCount(source.getProductReviewCount().intValue());
		}

		if (description != null) {
			com.salesmanager.shop.model.catalog.product.ProductDescription tragetDescription = populateDescription(
					description);
			destination.setDescription(tragetDescription);

		}

		if (!CollectionUtils.isEmpty(source.getCategories())) {
			List<ReadableCategory> categoryList = new ArrayList<ReadableCategory>();
			for (Category category : source.getCategories()) {
				ReadableCategory readableCategory = readableCategoryMapper.convert(category, store, language);
				categoryList.add(readableCategory);

			}
			destination.setCategories(categoryList);
		}

		ProductSpecification specifications = new ProductSpecification();
		specifications.setHeight(source.getProductHeight());
		specifications.setLength(source.getProductLength());
		specifications.setWeight(source.getProductWeight());
		specifications.setWidth(source.getProductWidth());
		if (!StringUtils.isBlank(store.getSeizeunitcode())) {
			specifications
					.setDimensionUnitOfMeasure(DimensionUnitOfMeasure.valueOf(store.getSeizeunitcode().toLowerCase()));
		}
		if (!StringUtils.isBlank(store.getWeightunitcode())) {
			specifications.setWeightUnitOfMeasure(WeightUnitOfMeasure.valueOf(store.getWeightunitcode().toLowerCase()));
		}
		destination.setProductSpecifications(specifications);

		destination.setSortOrder(source.getSortOrder());

		return destination;
	}
```

### com.salesmanager.shop.populator.catalog.ReadableProductPopulator#populate(Product,ReadableProduct,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableProductPopulator.java:79-567)
```java
	@Override
	public ReadableProduct populate(Product source,
			ReadableProduct target, MerchantStore store, Language language)
			throws ConversionException {
		Validate.notNull(pricingService, "Requires to set PricingService");
		Validate.notNull(imageUtils, "Requires to set imageUtils");


		try {

	        List<com.salesmanager.shop.model.catalog.product.ProductDescription> fulldescriptions = new ArrayList<com.salesmanager.shop.model.catalog.product.ProductDescription>();
	        if(language == null) {
	          target = new ReadableProductFull();
	        }

	        if(target==null) {
	        	target = new ReadableProduct();
	        }

	        ProductDescription description = source.getProductDescription();

	        if(source.getDescriptions()!=null && source.getDescriptions().size()>0) {
	          for(ProductDescription desc : source.getDescriptions()) {
                if(language != null && desc.getLanguage()!=null && desc.getLanguage().getId().intValue() == language.getId().intValue()) {
                    description = desc;
                    break;
                } else {
                  fulldescriptions.add(populateDescription(desc));
                }
              }
	        }

		     if(target instanceof ReadableProductFull) {
		          ((ReadableProductFull)target).setDescriptions(fulldescriptions);
		      }

		        if(language == null) {
			          language = store.getDefaultLanguage();
			    }

		    final Language lang = language;

			target.setId(source.getId());
			target.setAvailable(source.isAvailable());
			target.setProductShipeable(source.isProductShipeable());

			ProductSpecification specifications = new ProductSpecification();
			specifications.setHeight(source.getProductHeight());
			specifications.setLength(source.getProductLength());
			specifications.setWeight(source.getProductWeight());
			specifications.setWidth(source.getProductWidth());
			target.setProductSpecifications(specifications);

			target.setPreOrder(source.isPreOrder());
			target.setRefSku(source.getRefSku());
			target.setSortOrder(source.getSortOrder());

			if(source.getType() != null) {
				target.setType(this.type(source.getType(), language));
			}

			if(source.getOwner() != null) {
				RentalOwner owner = new RentalOwner();
				owner.setId(source.getOwner().getId());
				owner.setEmailAddress(source.getOwner().getEmailAddress());
				owner.setFirstName(source.getOwner().getBilling().getFirstName());
				owner.setLastName(source.getOwner().getBilling().getLastName());
				com.salesmanager.shop.model.customer.address.Address address = new com.salesmanager.shop.model.customer.address.Address();
				address.setAddress(source.getOwner().getBilling().getAddress());
				address.setBillingAddress(true);
				address.setCity(source.getOwner().getBilling().getCity());
				address.setCompany(source.getOwner().getBilling().getCompany());
				address.setCountry(source.getOwner().getBilling().getCountry().getIsoCode());
				address.setZone(source.getOwner().getBilling().getZone().getCode());
				address.setLatitude(source.getOwner().getBilling().getLatitude());
				address.setLongitude(source.getOwner().getBilling().getLongitude());
				address.setPhone(source.getOwner().getBilling().getTelephone());
				address.setPostalCode(source.getOwner().getBilling().getPostalCode());
				owner.setAddress(address);
				target.setOwner(owner);
			}


			if(source.getDateAvailable() != null) {
				target.setDateAvailable(DateUtil.formatDate(source.getDateAvailable()));
			}

			if(source.getAuditSection()!=null) {
			  target.setCreationDate(DateUtil.formatDate(source.getAuditSection().getDateCreated()));
			}

/*			if(source.getProductReviewAvg()!=null) {
				double avg = source.getProductReviewAvg().doubleValue();
				double rating = Math.round(avg * 2) / 2.0f;
				target.setRating(rating);
			}*/
			target.setProductVirtual(source.getProductVirtual());
/*			if(source.getProductReviewCount()!=null) {
				target.setRatingCount(source.getProductReviewCount().intValue());
			}*/
			if(description!=null) {
			    com.salesmanager.shop.model.catalog.product.ProductDescription tragetDescription = populateDescription(description);
				target.setDescription(tragetDescription);

			}

			if(source.getManufacturer()!=null) {
				ManufacturerDescription manufacturer = source.getManufacturer().getDescriptions().iterator().next();
				ReadableManufacturer manufacturerEntity = new ReadableManufacturer();
				com.salesmanager.shop.model.catalog.manufacturer.ManufacturerDescription d = new com.salesmanager.shop.model.catalog.manufacturer.ManufacturerDescription();
				d.setName(manufacturer.getName());
				manufacturerEntity.setDescription(d);
				manufacturerEntity.setId(source.getManufacturer().getId());
				manufacturerEntity.setOrder(source.getManufacturer().getOrder());
				manufacturerEntity.setCode(source.getManufacturer().getCode());
				target.setManufacturer(manufacturerEntity);
			}

/*			if(source.getType() != null) {
			  ReadableProductType type = new ReadableProductType();
			  type.setId(source.getType().getId());
			  type.setCode(source.getType().getCode());
			  type.setName(source.getType().getCode());//need name
			  target.setType(type);
			}*/

			/**
			 * TODO use ProductImageMapper
			 */
			Set<ProductImage> images = source.getImages();
			if(images!=null && images.size()>0) {
				List<ReadableImage> imageList = new ArrayList<ReadableImage>();

				String contextPath = imageUtils.getContextPath();

				for(ProductImage img : images) {
					ReadableImage prdImage = new ReadableImage();
					prdImage.setImageName(img.getProductImage());
					prdImage.setDefaultImage(img.isDefaultImage());
					prdImage.setOrder(img.getSortOrder() != null ? img.getSortOrder().intValue() : 0);

					if (img.getImageType() == 1 && img.getProductImageUrl()!=null) {
						prdImage.setImageUrl(img.getProductImageUrl());
					} else {
						StringBuilder imgPath = new StringBuilder();
						imgPath.append(contextPath).append(imageUtils.buildProductImageUtils(store, source.getSku(), img.getProductImage()));

						prdImage.setImageUrl(imgPath.toString());
					}
					prdImage.setId(img.getId());
					prdImage.setImageType(img.getImageType());
					if(img.getProductImageUrl()!=null){
						prdImage.setExternalUrl(img.getProductImageUrl());
					}
					if(img.getImageType()==1 && img.getProductImageUrl()!=null) {//video
						prdImage.setVideoUrl(img.getProductImageUrl());
					}

					if(prdImage.isDefaultImage()) {
						target.setImage(prdImage);
					}

					imageList.add(prdImage);
				}
				imageList = imageList.stream()
				.sorted(Comparator.comparingInt(ReadableImage::getOrder))
				.collect(Collectors.toList());
				
				target
				.setImages(imageList);
			}

			if(!CollectionUtils.isEmpty(source.getCategories())) {

				ReadableCategoryPopulator categoryPopulator = new ReadableCategoryPopulator();
				List<ReadableCategory> categoryList = new ArrayList<ReadableCategory>();

				for(Category category : source.getCategories()) {

					ReadableCategory readableCategory = new ReadableCategory();
					categoryPopulator.populate(category, readableCategory, store, language);
					categoryList.add(readableCategory);

				}

				target.setCategories(categoryList);

			}

			if(!CollectionUtils.isEmpty(source.getAttributes())) {

				Set<ProductAttribute> attributes = source.getAttributes();


				//split read only and options
				//Map<Long,ReadableProductAttribute> readOnlyAttributes = null;
				Map<Long,ReadableProductProperty> properties = null;
				Map<Long,ReadableProductOption> selectableOptions = null;

				if(!CollectionUtils.isEmpty(attributes)) {

					for(ProductAttribute attribute : attributes) {
							ReadableProductOption opt = null;
							ReadableProductAttribute attr = null;
							ReadableProductProperty property = null;
							ReadableProductPropertyValue propertyValue = null;
							ReadableProductOptionValue optValue = new ReadableProductOptionValue();
							ReadableProductAttributeValue attrValue = new ReadableProductAttributeValue();

							ProductOptionValue optionValue = attribute.getProductOptionValue();

							if(attribute.getAttributeDisplayOnly()) {//read only attribute = property
								/*
								if(readOnlyAttributes==null) {
									readOnlyAttributes = new TreeMap<Long,ReadableProductAttribute>();
								}
								attr = readOnlyAttributes.get(attribute.getProductOption().getId());
								if(attr==null) {
									attr = createAttribute(attribute, language);
								}
								if(attr!=null) {
									readOnlyAttributes.put(attribute.getProductOption().getId(), attr);
								}


								attrValue.setDefaultValue(attribute.getAttributeDefault());
								if(attribute.getProductOptionValue()!=null) {
								  attrValue.setId(attribute.getProductOptionValue().getId());//id of the option value
								} else {
								  attrValue.setId(attribute.getId());
								}
								attrValue.setLang(language.getCode());


								attrValue.setSortOrder(0);
								if(attribute.getProductOptionSortOrder()!=null) {
									attrValue.setSortOrder(attribute.getProductOptionSortOrder().intValue());
								}

								List<ProductOptionValueDescription> podescriptions = optionValue.getDescriptionsSettoList();
								ProductOptionValueDescription podescription = null;
								if(podescriptions!=null && podescriptions.size()>0) {
									podescription = podescriptions.get(0);
									if(podescriptions.size()>1) {
										for(ProductOptionValueDescription optionValueDescription : podescriptions) {
											if(optionValueDescription.getLanguage().getId().intValue()==language.getId().intValue()) {
												podescription = optionValueDescription;
												break;
											}
										}
									}
								}
								attrValue.setName(podescription.getName());
								attrValue.setDescription(podescription.getDescription());

								if(attr!=null) {
									attr.getAttributeValues().add(attrValue);
								}
*/


								//if(properties==null) {
								//	properties = new TreeMap<Long,ReadableProductProperty>();
								//}
								//property = properties.get(attribute.getProductOption().getId());
								//if(property==null) {
								property = createProperty(attribute, language);

								ReadableProductOption readableOption = new ReadableProductOption(); //that is the property
								ReadableProductPropertyValue readableOptionValue = new ReadableProductPropertyValue();

								readableOption.setCode(attribute.getProductOption().getCode());
								readableOption.setId(attribute.getProductOption().getId());

								Set<ProductOptionDescription> podescriptions = attribute.getProductOption().getDescriptions();
								if(podescriptions!=null && podescriptions.size()>0) {
									for(ProductOptionDescription optionDescription : podescriptions) {
										if(optionDescription.getLanguage().getCode().equals(language.getCode())) {
											readableOption.setName(optionDescription.getName());
										}
									}
								}

								property.setProperty(readableOption);

								Set<ProductOptionValueDescription> povdescriptions = attribute.getProductOptionValue().getDescriptions();
								readableOptionValue.setId(attribute.getProductOptionValue().getId());
								if(povdescriptions!=null && povdescriptions.size()>0) {
									for(ProductOptionValueDescription optionValueDescription : povdescriptions) {
										if(optionValueDescription.getLanguage().getCode().equals(language.getCode())) {
											readableOptionValue.setName(optionValueDescription.getName());
										}
									}
								}

								property.setPropertyValue(readableOptionValue);


								//} else{
								//	properties.put(attribute.getProductOption().getId(), property);
								//}

/*								propertyValue.setCode(attribute.getProductOptionValue().getCode());
								propertyValue.setId(attribute.getProductOptionValue().getId());


								propertyValue.setSortOrder(0);
								if(attribute.getProductOptionSortOrder()!=null) {
									propertyValue.setSortOrder(attribute.getProductOptionSortOrder().intValue());
								}

								List<ProductOptionValueDescription> podescriptions = optionValue.getDescriptionsSettoList();
								if(podescriptions!=null && podescriptions.size()>0) {
									for(ProductOptionValueDescription optionValueDescription : podescriptions) {
										com.salesmanager.shop.model.catalog.product.attribute.ProductOptionValueDescription desc = new com.salesmanager.shop.model.catalog.product.attribute.ProductOptionValueDescription();
										desc.setId(optionValueDescription.getId());
										desc.setName(optionValueDescription.getName());
										propertyValue.getValues().add(desc);
									}
								}

								property.setPropertyValue(propertyValue);*/

								//if(attr!=null) {
								//	attr.getAttributeValues().add(attrValue);
								//}
								target.getProperties().add(property);


							} else {//selectable option

								if(selectableOptions==null) {
									selectableOptions = new TreeMap<Long,ReadableProductOption>();
								}
								opt = selectableOptions.get(attribute.getProductOption().getId());
								if(opt==null) {
									opt = createOption(attribute, language);
								}
								if(opt!=null) {
									selectableOptions.put(attribute.getProductOption().getId(), opt);
								}

								optValue.setDefaultValue(attribute.getAttributeDefault());
								//optValue.setId(attribute.getProductOptionValue().getId());
								optValue.setId(attribute.getId());
								optValue.setCode(attribute.getProductOptionValue().getCode());
								com.salesmanager.shop.model.catalog.product.attribute.ProductOptionValueDescription valueDescription = new com.salesmanager.shop.model.catalog.product.attribute.ProductOptionValueDescription();
								valueDescription.setLanguage(language.getCode());
								//optValue.setLang(language.getCode());
								if(attribute.getProductAttributePrice()!=null && attribute.getProductAttributePrice().doubleValue()>0) {
									String formatedPrice = pricingService.getDisplayAmount(attribute.getProductAttributePrice(), store);
									optValue.setPrice(formatedPrice);
								}

								if(!StringUtils.isBlank(attribute.getProductOptionValue().getProductOptionValueImage())) {
									optValue.setImage(imageUtils.buildProductPropertyImageUtils(store, attribute.getProductOptionValue().getProductOptionValueImage()));
								}
								optValue.setSortOrder(0);
								if(attribute.getProductOptionSortOrder()!=null) {
									optValue.setSortOrder(attribute.getProductOptionSortOrder().intValue());
								}

								List<ProductOptionValueDescription> podescriptions = optionValue.getDescriptionsSettoList();
								ProductOptionValueDescription podescription = null;
								if(podescriptions!=null && podescriptions.size()>0) {
									podescription = podescriptions.get(0);
									if(podescriptions.size()>1) {
										for(ProductOptionValueDescription optionValueDescription : podescriptions) {
											if(optionValueDescription.getLanguage().getId().intValue()==language.getId().intValue()) {
												podescription = optionValueDescription;
												break;
											}
										}
									}
								}
								valueDescription.setName(podescription.getName());
								valueDescription.setDescription(podescription.getDescription());
								optValue.setDescription(valueDescription);

								if(opt!=null) {
									opt.getOptionValues().add(optValue);
								}
							}

						}

					}

				if(selectableOptions != null) {
					List<ReadableProductOption> options = new ArrayList<ReadableProductOption>(selectableOptions.values());
					target.setOptions(options);
				}


			}



			//remove products from invisible category -> set visible = false
/*			Set<Category> categories = source.getCategories();
			boolean isVisible = true;
			if(!CollectionUtils.isEmpty(categories)) {
				for(Category c : categories) {
					if(c.isVisible()) {
						isVisible = true;
						break;
					} else {
						isVisible = false;
					}
				}
			}*/

			//target.setVisible(isVisible);

			//availability
			ProductAvailability availability = null;
			for(ProductAvailability a : source.getAvailabilities()) {
				//TODO validate region
				//if(availability.getRegion().equals(Constants.ALL_REGIONS)) {//TODO REL 2.1 accept a region
					availability = a;
					target.setQuantity(availability.getProductQuantity() == null ? 1:availability.getProductQuantity());
					target.setQuantityOrderMaximum(availability.getProductQuantityOrderMax() == null ? 1:availability.getProductQuantityOrderMax());
					target.setQuantityOrderMinimum(availability.getProductQuantityOrderMin()==null ? 1:availability.getProductQuantityOrderMin());
					if(availability.getProductQuantity().intValue() > 0 && target.isAvailable()) {
							target.setCanBePurchased(true);
					}
				//}
			}


			target.setSku(source.getSku());

			FinalPrice price = pricingService.calculateProductPrice(source);

			if(price != null) {

				target.setFinalPrice(pricingService.getDisplayAmount(price.getFinalPrice(), store));
				target.setPrice(price.getFinalPrice());
				target.setOriginalPrice(pricingService.getDisplayAmount(price.getOriginalPrice(), store));

				if(price.isDiscounted()) {
					target.setDiscounted(true);
				}

				//price appender
				if(availability != null) {
					Set<ProductPrice> prices = availability.getPrices();
					if(!CollectionUtils.isEmpty(prices)) {
						ReadableProductPrice readableProductPrice = new ReadableProductPrice();
						readableProductPrice.setDiscounted(target.isDiscounted());
						readableProductPrice.setFinalPrice(target.getFinalPrice());
						readableProductPrice.setOriginalPrice(target.getOriginalPrice());

						Optional<ProductPrice> pr = prices.stream().filter(p -> p.getCode().equals(ProductPrice.DEFAULT_PRICE_CODE))
								.findFirst();

						target.setProductPrice(readableProductPrice);

						if(pr.isPresent()) {
							readableProductPrice.setId(pr.get().getId());
							Optional<ProductPriceDescription> d = pr.get().getDescriptions().stream().filter(desc -> desc.getLanguage().getCode().equals(lang.getCode())).findFirst();
							if(d.isPresent()) {
								com.salesmanager.shop.model.catalog.product.ProductPriceDescription priceDescription = new com.salesmanager.shop.model.catalog.product.ProductPriceDescription();
								priceDescription.setLanguage(language.getCode());
								priceDescription.setId(d.get().getId());
								priceDescription.setPriceAppender(d.get().getPriceAppender());
								readableProductPrice.setDescription(priceDescription);
							}
						}

					}
				}

			}




		     if(target instanceof ReadableProductFull) {
		          ((ReadableProductFull)target).setDescriptions(fulldescriptions);
		      }


			return target;

		} catch (Exception e) {
			throw new ConversionException(e);
		}
	}
```

### com.salesmanager.shop.store.controller.order.facade.OrderFacadeImpl#processOrder(PersistableOrder,Customer,MerchantStore,Language,Locale) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java:1195-1359)
```java
	@Override
	public Order processOrder(com.salesmanager.shop.model.order.v1.PersistableOrder order, Customer customer,
			MerchantStore store, Language language, Locale locale) throws ServiceException {

		Validate.notNull(order, "Order cannot be null");
		Validate.notNull(customer, "Customer cannot be null");
		Validate.notNull(store, "MerchantStore cannot be null");
		Validate.notNull(language, "Language cannot be null");
		Validate.notNull(locale, "Locale cannot be null");

		try {


			Order modelOrder = new Order();
			persistableOrderApiPopulator.populate(order, modelOrder, store, language);

			Long shoppingCartId = order.getShoppingCartId();
			ShoppingCart cart = shoppingCartService.getById(shoppingCartId, store);

			if (cart == null) {
				throw new ServiceException("Shopping cart with id " + shoppingCartId + " does not exist");
			}

			Set<ShoppingCartItem> shoppingCartItems = cart.getLineItems();

			List<ShoppingCartItem> items = new ArrayList<ShoppingCartItem>(shoppingCartItems);

			Set<OrderProduct> orderProducts = new LinkedHashSet<OrderProduct>();

			OrderProductPopulator orderProductPopulator = new OrderProductPopulator();
			orderProductPopulator.setDigitalProductService(digitalProductService);
			orderProductPopulator.setProductAttributeService(productAttributeService);
			orderProductPopulator.setProductService(productService);

			for (ShoppingCartItem item : shoppingCartItems) {
				OrderProduct orderProduct = new OrderProduct();
				orderProduct = orderProductPopulator.populate(item, orderProduct, store, language);
				orderProduct.setOrder(modelOrder);
				orderProducts.add(orderProduct);
			}

			modelOrder.setOrderProducts(orderProducts);

			if (order.getAttributes() != null && order.getAttributes().size() > 0) {
				Set<OrderAttribute> attrs = new HashSet<OrderAttribute>();
				for (com.salesmanager.shop.model.order.OrderAttribute attribute : order.getAttributes()) {
					OrderAttribute attr = new OrderAttribute();
					attr.setKey(attribute.getKey());
					attr.setValue(attribute.getValue());
					attr.setOrder(modelOrder);
					attrs.add(attr);
				}
				modelOrder.setOrderAttributes(attrs);
			}

			// requires Shipping information (need a quote id calculated)
			ShippingSummary shippingSummary = null;

			// get shipping quote if asked for
			if (order.getShippingQuote() != null && order.getShippingQuote().longValue() > 0) {
				shippingSummary = shippingQuoteService.getShippingSummary(order.getShippingQuote(), store);
				if (shippingSummary != null) {
					modelOrder.setShippingModuleCode(shippingSummary.getShippingModule());
				}
			}

			// requires Order Totals, this needs recalculation and then compare
			// total with the amount sent as part
			// of process order request. If totals does not match, an error
			// should be thrown.

			OrderTotalSummary orderTotalSummary = null;

			OrderSummary orderSummary = new OrderSummary();
			orderSummary.setShippingSummary(shippingSummary);
			List<ShoppingCartItem> itemsSet = new ArrayList<ShoppingCartItem>(cart.getLineItems());
			orderSummary.setProducts(itemsSet);

			orderTotalSummary = orderService.caculateOrderTotal(orderSummary, customer, store, language);

			if (order.getPayment().getAmount() == null) {
				throw new ConversionException("Requires Payment.amount");
			}

			String submitedAmount = order.getPayment().getAmount();

			BigDecimal formattedSubmittedAmount = productPriceUtils.getAmount(submitedAmount);

			BigDecimal submitedAmountFormat = productPriceUtils.getAmount(submitedAmount);

			BigDecimal calculatedAmount = orderTotalSummary.getTotal();
			String strCalculatedTotal = calculatedAmount.toPlainString();

			// compare both prices
			if (calculatedAmount.compareTo(formattedSubmittedAmount) != 0) {


				throw new ConversionException("Payment.amount does not match what the system has calculated "
						+ strCalculatedTotal + " (received " + submitedAmount + ") please recalculate the order and submit again");
			}

			modelOrder.setTotal(calculatedAmount);
			List<com.salesmanager.core.model.order.OrderTotal> totals = orderTotalSummary.getTotals();
			Set<com.salesmanager.core.model.order.OrderTotal> set = new HashSet<com.salesmanager.core.model.order.OrderTotal>();

			if (!CollectionUtils.isEmpty(totals)) {
				for (com.salesmanager.core.model.order.OrderTotal total : totals) {
					total.setOrder(modelOrder);
					set.add(total);
				}
			}
			modelOrder.setOrderTotal(set);

			PersistablePaymentPopulator paymentPopulator = new PersistablePaymentPopulator();
			paymentPopulator.setPricingService(pricingService);
			Payment paymentModel = new Payment();
			paymentPopulator.populate(order.getPayment(), paymentModel, store, language);

			modelOrder.setShoppingCartCode(cart.getShoppingCartCode());

			//lookup existing customer
			//if customer exist then do not set authentication for this customer and send an instructions email
			/** **/
			if(!StringUtils.isBlank(customer.getNick()) && !customer.isAnonymous()) {
				if(order.getCustomerId() == null && (customerFacade.checkIfUserExists(customer.getNick(), store))) {
					customer.setAnonymous(true);
					customer.setNick(null);
					//send email instructions
				}
			}


			//order service
			modelOrder = orderService.processOrder(modelOrder, customer, items, orderTotalSummary, paymentModel, store);

			// update cart
			try {
				cart.setOrderId(modelOrder.getId());
				shoppingCartFacade.saveOrUpdateShoppingCart(cart);
			} catch (Exception e) {
				LOGGER.error("Cannot delete cart " + cart.getId(), e);
			}

			//email management
			if ("true".equals(coreConfiguration.getProperty("ORDER_EMAIL_API"))) {
				// send email
				try {

					notify(modelOrder, customer, store, language, locale);


				} catch (Exception e) {
					LOGGER.error("Cannot send order confirmation email", e);
				}
			}

			return modelOrder;

		} catch (Exception e) {

			throw new ServiceException(e);

		}

	}
```

### com.salesmanager.shop.utils.EmailTemplatesUtils#sendOrderEmail(String,Customer,Order,Locale,Language,MerchantStore,String) (sm-shop/src/main/java/com/salesmanager/shop/utils/EmailTemplatesUtils.java:88-259)
```java
	@Async
	public void sendOrderEmail(String toEmail, Customer customer, Order order, Locale customerLocale, Language language, MerchantStore merchantStore, String contextPath) {
			   /** issue with putting that elsewhere **/ 
		       LOGGER.info( "Sending welcome email to customer" );
		       try {
		    	   
		    	   Map<String,Zone> zones = zoneService.getZones(language);
		    	   
		    	   Map<String,Country> countries = countryService.getCountriesMap(language);
		    	   
		    	   //format Billing address
		    	   StringBuilder billing = new StringBuilder();
		    	   if(StringUtils.isBlank(order.getBilling().getCompany())) {
		    		   billing.append(order.getBilling().getFirstName()).append(" ")
		    		   .append(order.getBilling().getLastName()).append(LINE_BREAK);
		    	   } else {
		    		   billing.append(order.getBilling().getCompany()).append(LINE_BREAK);
		    	   }
		    	   billing.append(order.getBilling().getAddress()).append(LINE_BREAK);
		    	   billing.append(order.getBilling().getCity()).append(", ");
		    	   
		    	   if(order.getBilling().getZone()!=null) {
		    		   Zone zone = zones.get(order.getBilling().getZone().getCode());
		    		   if(zone!=null) {
		    			   billing.append(zone.getName());
		    		   }
		    		   billing.append(LINE_BREAK);
		    	   } else if(!StringUtils.isBlank(order.getBilling().getState())) {
		    		   billing.append(order.getBilling().getState()).append(LINE_BREAK); 
		    	   }
		    	   Country country = countries.get(order.getBilling().getCountry().getIsoCode());
		    	   if(country!=null) {
		    		   billing.append(country.getName()).append(" ");
		    	   }
		    	   billing.append(order.getBilling().getPostalCode());
		    	   
		    	   
		    	   //format shipping address
		    	   StringBuilder shipping = null;
		    	   if(order.getDelivery()!=null && !StringUtils.isBlank(order.getDelivery().getFirstName())) {
		    		   shipping = new StringBuilder();
			    	   if(StringUtils.isBlank(order.getDelivery().getCompany())) {
			    		   shipping.append(order.getDelivery().getFirstName()).append(" ")
			    		   .append(order.getDelivery().getLastName()).append(LINE_BREAK);
			    	   } else {
			    		   shipping.append(order.getDelivery().getCompany()).append(LINE_BREAK);
			    	   }
			    	   shipping.append(order.getDelivery().getAddress()).append(LINE_BREAK);
			    	   shipping.append(order.getDelivery().getCity()).append(", ");
			    	   
			    	   if(order.getDelivery().getZone()!=null) {
			    		   Zone zone = zones.get(order.getDelivery().getZone().getCode());
			    		   if(zone!=null) {
			    			   shipping.append(zone.getName());
			    		   }
			    		   shipping.append(LINE_BREAK);
			    	   } else if(!StringUtils.isBlank(order.getDelivery().getState())) {
			    		   shipping.append(order.getDelivery().getState()).append(LINE_BREAK); 
			    	   }
			    	   Country deliveryCountry = countries.get(order.getDelivery().getCountry().getIsoCode());
			    	   if(country!=null) {
			    		   shipping.append(deliveryCountry.getName()).append(" ");
			    	   }
			    	   shipping.append(order.getDelivery().getPostalCode());
		    	   }
		    	   
		    	   if(shipping==null && StringUtils.isNotBlank(order.getShippingModuleCode())) {
		    		   //TODO IF HAS NO SHIPPING
		    		   shipping = billing;
		    	   }
		    	   
		    	   //format order
		    	   //String storeUri = FilePathUtils.buildStoreUri(merchantStore, contextPath);
		    	   StringBuilder orderTable = new StringBuilder();
		    	   orderTable.append(TABLE);
		    	   for(OrderProduct product : order.getOrderProducts()) {
		    		   //Product productModel = productService.getByCode(product.getSku(), language);
		    		   orderTable.append(TR);
			    		   orderTable.append(TD).append(product.getProductName()).append(" - ").append(product.getSku()).append(CLOSING_TD);
		    		   	   orderTable.append(TD).append(messages.getMessage("label.quantity", customerLocale)).append(": ").append(product.getProductQuantity()).append(CLOSING_TD);
	    		   		   orderTable.append(TD).append(pricingService.getDisplayAmount(product.getOneTimeCharge(), merchantStore)).append(CLOSING_TD);
    		   		   orderTable.append(CLOSING_TR);
		    	   }

		    	   //order totals
		    	   for(OrderTotal total : order.getOrderTotal()) {
		    		   orderTable.append(TR_BORDER);
		    		   		//orderTable.append(TD);
		    		   		//orderTable.append(CLOSING_TD);
		    		   		orderTable.append(TD);
		    		   		orderTable.append(CLOSING_TD);
		    		   		orderTable.append(TD);
		    		   		orderTable.append("<strong>");
		    		   			if(total.getModule().equals("tax")) {
		    		   				orderTable.append(total.getText()).append(": ");

		    		   			} else {
		    		   				//if(total.getModule().equals("total") || total.getModule().equals("subtotal")) {
		    		   				//}
		    		   				orderTable.append(messages.getMessage(total.getOrderTotalCode(), customerLocale)).append(": ");
		    		   				//if(total.getModule().equals("total") || total.getModule().equals("subtotal")) {
		    		   					
		    		   				//}
		    		   			}
		    		   		orderTable.append("</strong>");
		    		   		orderTable.append(CLOSING_TD);
		    		   		orderTable.append(TD);
		    		   			orderTable.append("<strong>");

		    		   			orderTable.append(pricingService.getDisplayAmount(total.getValue(), merchantStore));

	    		   				orderTable.append("</strong>");
		    		   		orderTable.append(CLOSING_TD);
		    		   orderTable.append(CLOSING_TR);
		    	   }
		    	   orderTable.append(CLOSING_TABLE);

		           Map<String, String> templateTokens = emailUtils.createEmailObjectsMap(contextPath, merchantStore, messages, customerLocale);
		           templateTokens.put(EmailConstants.LABEL_HI, messages.getMessage("label.generic.hi", customerLocale));
		           templateTokens.put(EmailConstants.EMAIL_CUSTOMER_FIRSTNAME, order.getBilling().getFirstName());
		           templateTokens.put(EmailConstants.EMAIL_CUSTOMER_LASTNAME, order.getBilling().getLastName());
		           
		           String[] params = {String.valueOf(order.getId())};
		           String[] dt = {DateUtil.formatDate(order.getDatePurchased())};
		           templateTokens.put(EmailConstants.EMAIL_ORDER_NUMBER, messages.getMessage("email.order.confirmation", params, customerLocale));
		           templateTokens.put(EmailConstants.EMAIL_ORDER_DATE, messages.getMessage("email.order.ordered", dt, customerLocale));
		           templateTokens.put(EmailConstants.EMAIL_ORDER_THANKS, messages.getMessage("email.order.thanks",customerLocale));
		           templateTokens.put(EmailConstants.ADDRESS_BILLING, billing.toString());
		           
		           templateTokens.put(EmailConstants.ORDER_PRODUCTS_DETAILS, orderTable.toString());
		           templateTokens.put(EmailConstants.EMAIL_ORDER_DETAILS_TITLE, messages.getMessage("label.order.details",customerLocale));
		           templateTokens.put(EmailConstants.ADDRESS_BILLING_TITLE, messages.getMessage("label.customer.billinginformation",customerLocale));
		           templateTokens.put(EmailConstants.PAYMENT_METHOD_TITLE, messages.getMessage("label.order.paymentmode",customerLocale));
		           templateTokens.put(EmailConstants.PAYMENT_METHOD_DETAILS, messages.getMessage(new StringBuilder().append("payment.type.").append(order.getPaymentType().name()).toString(),customerLocale,order.getPaymentType().name()));
		           
		           if(StringUtils.isNotBlank(order.getShippingModuleCode())) {
		        	   //templateTokens.put(EmailConstants.SHIPPING_METHOD_DETAILS, messages.getMessage(new StringBuilder().append("module.shipping.").append(order.getShippingModuleCode()).toString(),customerLocale,order.getShippingModuleCode()));
		        	   templateTokens.put(EmailConstants.SHIPPING_METHOD_DETAILS, messages.getMessage(new StringBuilder().append("module.shipping.").append(order.getShippingModuleCode()).toString(),new String[]{merchantStore.getStorename()},customerLocale));
		        	   templateTokens.put(EmailConstants.ADDRESS_SHIPPING_TITLE, messages.getMessage("label.order.shippingmethod",customerLocale));
		        	   templateTokens.put(EmailConstants.ADDRESS_DELIVERY_TITLE, messages.getMessage("label.customer.shippinginformation",customerLocale));
		        	   templateTokens.put(EmailConstants.SHIPPING_METHOD_TITLE, messages.getMessage("label.customer.shippinginformation",customerLocale));
		        	   templateTokens.put(EmailConstants.ADDRESS_DELIVERY, shipping.toString());
		           } else {
		        	   templateTokens.put(EmailConstants.SHIPPING_METHOD_DETAILS, "");
		        	   templateTokens.put(EmailConstants.ADDRESS_SHIPPING_TITLE, "");
		        	   templateTokens.put(EmailConstants.ADDRESS_DELIVERY_TITLE, "");
		        	   templateTokens.put(EmailConstants.SHIPPING_METHOD_TITLE, "");
		        	   templateTokens.put(EmailConstants.ADDRESS_DELIVERY, "");
		           }
		           
			       String status = messages.getMessage("label.order." + order.getStatus().name(), customerLocale, order.getStatus().name());
			       String[] statusMessage = {DateUtil.formatDate(order.getDatePurchased()),status};
		           templateTokens.put(EmailConstants.ORDER_STATUS, messages.getMessage("email.order.status", statusMessage, customerLocale));
		           

		           String[] title = {merchantStore.getStorename(), String.valueOf(order.getId())};
		           Email email = new Email();
		           email.setFrom(merchantStore.getStorename());
		           email.setFromEmail(merchantStore.getStoreEmailAddress());
		           email.setSubject(messages.getMessage("email.order.title", title, customerLocale));
		           email.setTo(toEmail);
		           email.setTemplateName(EmailConstants.EMAIL_ORDER_TPL);
		           email.setTemplateTokens(templateTokens);

		           LOGGER.debug( "Sending email to {} for order id {} ",customer.getEmailAddress(), order.getId() );
		           emailService.sendHtmlEmail(merchantStore, email);

		       } catch (Exception e) {
		           LOGGER.error("Error occured while sending order confirmation email ",e);
		       }
			
		}
```

### com.salesmanager.shop.mapper.cart.ReadableShoppingCartMapper#merge(ShoppingCart,ReadableShoppingCart,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/cart/ReadableShoppingCartMapper.java:98-299)
```java
	@Override
	public ReadableShoppingCart merge(ShoppingCart source, ReadableShoppingCart destination, MerchantStore store,
			Language language) {
		Validate.notNull(source, "ShoppingCart cannot be null");
		Validate.notNull(destination, "ReadableShoppingCart cannot be null");
		Validate.notNull(store, "MerchantStore cannot be null");
		Validate.notNull(language, "Language cannot be null");

		destination.setCode(source.getShoppingCartCode());
		int cartQuantity = 0;

		destination.setCustomer(source.getCustomerId());

		try {

			if (!StringUtils.isBlank(source.getPromoCode())) {
				Date promoDateAdded = source.getPromoAdded();// promo valid 1 day
				if (promoDateAdded == null) {
					promoDateAdded = new Date();
				}
				Instant instant = promoDateAdded.toInstant();
				ZonedDateTime zdt = instant.atZone(ZoneId.systemDefault());
				LocalDate date = zdt.toLocalDate();
				// date added < date + 1 day
				LocalDate tomorrow = LocalDate.now().plusDays(1);
				if (date.isBefore(tomorrow)) {
					destination.setPromoCode(source.getPromoCode());
				}
			}

			Set<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> items = source.getLineItems();

			if (items != null) {

				for (com.salesmanager.core.model.shoppingcart.ShoppingCartItem item : items) {
					ReadableShoppingCartItem shoppingCartItem = new ReadableShoppingCartItem();
					readableMinimalProductMapper.merge(item.getProduct(), shoppingCartItem, store, language);
					
					//variation
					if(item.getVariant() != null) {
						Optional<ProductVariant> productVariant = productVariantService.getById(item.getVariant(), store);
						if(productVariant.isEmpty()) {
							throw new ConversionRuntimeException("An error occured during shopping cart [" + source.getShoppingCartCode() + "] conversion, productVariant [" + item.getVariant() + "] not found");
						}
						shoppingCartItem.setVariant(readableProductVariationMapper.convert(productVariant.get().getVariation(), store, language));
						if(productVariant.get().getVariationValue() != null) {
							shoppingCartItem.setVariantValue(readableProductVariationMapper.convert(productVariant.get().getVariationValue(), store, language));
						}
						
						if(productVariant.get().getProductVariantGroup() != null) {
							Set<String> nameSet = new HashSet<>();
							List<ReadableImage> instanceImages = productVariant.get().getProductVariantGroup().getImages()
									.stream().map(i -> this.image(i, store, language))
									.filter(e -> nameSet.add(e.getImageUrl()))
									.collect(Collectors.toList());
							shoppingCartItem.setImages(instanceImages);
						}
					}
					
					
					

					shoppingCartItem.setPrice(item.getItemPrice());
					shoppingCartItem.setFinalPrice(pricingService.getDisplayAmount(item.getItemPrice(), store));

					shoppingCartItem.setQuantity(item.getQuantity());

					cartQuantity = cartQuantity + item.getQuantity();

					BigDecimal subTotal = pricingService.calculatePriceQuantity(item.getItemPrice(),
							item.getQuantity());

					// calculate sub total (price * quantity)
					shoppingCartItem.setSubTotal(subTotal);

					shoppingCartItem.setDisplaySubTotal(pricingService.getDisplayAmount(subTotal, store));

					Set<com.salesmanager.core.model.shoppingcart.ShoppingCartAttributeItem> attributes = item
							.getAttributes();
					if (attributes != null) {
						for (com.salesmanager.core.model.shoppingcart.ShoppingCartAttributeItem attribute : attributes) {

							ProductAttribute productAttribute = productAttributeService
									.getById(attribute.getProductAttributeId());

							if (productAttribute == null) {
								LOG.warn("Product attribute with ID " + attribute.getId()
										+ " not found, skipping cart attribute " + attribute.getId());
								continue;
							}

							ReadableShoppingCartAttribute cartAttribute = new ReadableShoppingCartAttribute();

							cartAttribute.setId(attribute.getId());

							ProductOption option = productAttribute.getProductOption();
							ProductOptionValue optionValue = productAttribute.getProductOptionValue();

							List<ProductOptionDescription> optionDescriptions = option.getDescriptionsSettoList();
							List<ProductOptionValueDescription> optionValueDescriptions = optionValue
									.getDescriptionsSettoList();

							String optName = null;
							String optValue = null;
							if (!CollectionUtils.isEmpty(optionDescriptions)
									&& !CollectionUtils.isEmpty(optionValueDescriptions)) {

								optName = optionDescriptions.get(0).getName();
								optValue = optionValueDescriptions.get(0).getName();

								for (ProductOptionDescription optionDescription : optionDescriptions) {
									if (optionDescription.getLanguage() != null && optionDescription.getLanguage()
											.getId().intValue() == language.getId().intValue()) {
										optName = optionDescription.getName();
										break;
									}
								}

								for (ProductOptionValueDescription optionValueDescription : optionValueDescriptions) {
									if (optionValueDescription.getLanguage() != null && optionValueDescription
											.getLanguage().getId().intValue() == language.getId().intValue()) {
										optValue = optionValueDescription.getName();
										break;
									}
								}

							}

							if (optName != null) {
								ReadableShoppingCartAttributeOption attributeOption = new ReadableShoppingCartAttributeOption();
								attributeOption.setCode(option.getCode());
								attributeOption.setId(option.getId());
								attributeOption.setName(optName);
								cartAttribute.setOption(attributeOption);
							}

							if (optValue != null) {
								ReadableShoppingCartAttributeOptionValue attributeOptionValue = new ReadableShoppingCartAttributeOptionValue();
								attributeOptionValue.setCode(optionValue.getCode());
								attributeOptionValue.setId(optionValue.getId());
								attributeOptionValue.setName(optValue);
								cartAttribute.setOptionValue(attributeOptionValue);
							}
							shoppingCartItem.getCartItemattributes().add(cartAttribute);
						}

					}
					destination.getProducts().add(shoppingCartItem);
				}
			}

			// Calculate totals using shoppingCartService
			// OrderSummary contains ShoppingCart items

			OrderSummary summary = new OrderSummary();
			List<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> productsList = new ArrayList<com.salesmanager.core.model.shoppingcart.ShoppingCartItem>();
			productsList.addAll(source.getLineItems());
			summary.setProducts(productsList);

			// OrdetTotalSummary contains all calculations

			OrderTotalSummary orderSummary = shoppingCartCalculationService.calculate(source, store, language);

			if (CollectionUtils.isNotEmpty(orderSummary.getTotals())) {

				if (orderSummary.getTotals().stream()
						.filter(t -> Constants.OT_DISCOUNT_TITLE.equals(t.getOrderTotalCode())).count() == 0) {
					// no promo coupon applied
					destination.setPromoCode(null);

				}

				List<ReadableOrderTotal> totals = new ArrayList<ReadableOrderTotal>();
				for (com.salesmanager.core.model.order.OrderTotal t : orderSummary.getTotals()) {
					ReadableOrderTotal total = new ReadableOrderTotal();
					total.setCode(t.getOrderTotalCode());
					total.setValue(t.getValue());
					total.setText(t.getText());
					totals.add(total);
				}
				destination.setTotals(totals);
			}

			destination.setSubtotal(orderSummary.getSubTotal());
			destination.setDisplaySubTotal(pricingService.getDisplayAmount(orderSummary.getSubTotal(), store));

			destination.setTotal(orderSummary.getTotal());
			destination.setDisplayTotal(pricingService.getDisplayAmount(orderSummary.getTotal(), store));

			destination.setQuantity(cartQuantity);
			destination.setId(source.getId());

			if (source.getOrderId() != null) {
				destination.setOrder(source.getOrderId());
			}

		} catch (Exception e) {
			throw new ConversionRuntimeException("An error occured while converting ReadableShoppingCart", e);
		}

		return destination;
	}
```

### com.salesmanager.shop.mapper.catalog.product.PersistableProductMapper#merge(PersistableProduct,Product,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductMapper.java:89-297)
```java
	@Override
	public Product merge(PersistableProduct source, Product destination, MerchantStore store, Language language) {

		  
	    Validate.notNull(destination,"Product must not be null");

		try {

			//core properties
			destination.setSku(source.getSku());

			destination.setAvailable(source.isVisible());
			destination.setDateAvailable(new Date());

			destination.setRefSku(source.getRefSku());
			
			
			if(source.getId() != null && source.getId().longValue()==0) {
				destination.setId(null);
			} else {
				destination.setId(source.getId());
			}
			
			
			/**
			 * SPEIFICATIONS
			 */
			if(source.getProductSpecifications()!=null) {
				destination.setProductHeight(source.getProductSpecifications().getHeight());
				destination.setProductLength(source.getProductSpecifications().getLength());
				destination.setProductWeight(source.getProductSpecifications().getWeight());
				destination.setProductWidth(source.getProductSpecifications().getWidth());

				 /**
				  * BRANDING
				  */

    	         if(source.getProductSpecifications().getManufacturer()!=null) {
    	        	 
    					Manufacturer manufacturer = manufacturerService.getByCode(store, source.getProductSpecifications().getManufacturer());
    					if(manufacturer == null) {
    						throw new ConversionException("Manufacturer [" + source.getProductSpecifications().getManufacturer() + "] does not exist");
    					}
    					destination.setManufacturer(manufacturer);
               }
			}
			
			
			//PRODUCT TYPE
			if(!StringUtils.isBlank(source.getType())) {
				ProductType type = productTypeService.getByCode(source.getType(), store, language);
				if(type == null) {
					throw new ConversionException("Product type [" + source.getType() + "] does not exist");
				}
				destination.setType(type);
			}

			
			if(!StringUtils.isBlank(source.getDateAvailable())) {
				destination.setDateAvailable(DateUtil.getDate(source.getDateAvailable()));
			}
			
			destination.setMerchantStore(store);
			
			/**
			 * descriptions
			 */
			List<Language> languages = new ArrayList<Language>();
			Set<ProductDescription> descriptions = new HashSet<ProductDescription>();
			if(!CollectionUtils.isEmpty(source.getDescriptions())) {
				for(com.salesmanager.shop.model.catalog.product.ProductDescription description : source.getDescriptions()) {
					
				  ProductDescription productDescription = new ProductDescription();
				  Language lang = languageService.getByCode(description.getLanguage());
	              if(lang==null) {
	                    throw new ConversionException("Language code " + description.getLanguage() + " is invalid, use ISO code (en, fr ...)");
	               }
				   if(!CollectionUtils.isEmpty(destination.getDescriptions())) {
				      for(ProductDescription desc : destination.getDescriptions()) {
				        if(desc.getLanguage().getCode().equals(description.getLanguage())) {
				          productDescription = desc;
				          break;
				        }
				      }
				    }

					productDescription.setProduct(destination);
					productDescription.setDescription(description.getDescription());

					productDescription.setProductHighlight(description.getHighlights());

					productDescription.setName(description.getName());
					productDescription.setSeUrl(description.getFriendlyUrl());
					productDescription.setMetatagKeywords(description.getKeyWords());
					productDescription.setMetatagDescription(description.getMetaDescription());
					productDescription.setTitle(description.getTitle());
					
					languages.add(lang);
					productDescription.setLanguage(lang);
					descriptions.add(productDescription);
				}
			}
			
			if(descriptions.size()>0) {
				destination.setDescriptions(descriptions);
			}
			
			destination.setSortOrder(source.getSortOrder());
			destination.setProductVirtual(source.isProductVirtual());
			destination.setProductShipeable(source.isProductShipeable());
			if(source.getRating() != null) {
				destination.setProductReviewAvg(new BigDecimal(source.getRating()));
			}
			destination.setProductReviewCount(source.getRatingCount());
			

			
			/**
			 * Category
			 */

			if(!CollectionUtils.isEmpty(source.getCategories())) {
				for(com.salesmanager.shop.model.catalog.category.Category categ : source.getCategories()) {
					
					Category c = null;
					if(!StringUtils.isBlank(categ.getCode())) {
						c = categoryService.getByCode(store, categ.getCode());
					} else {
						Validate.notNull(categ.getId(), "Category id nust not be null");
						c = categoryService.getById(categ.getId(), store.getId());
					}
					
					if(c==null) {
						if(!StringUtils.isBlank(categ.getCode())) {
							throw new ConversionException("Category code " + categ.getCode() + " does not exist");
						} else {
							throw new ConversionException("Category id " + categ.getId() + " does not exist");
						}
					}
					if(c.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
						throw new ConversionException("Invalid category id");
					}
					destination.getCategories().add(c);
				}
			}
			
			/**
			 * Variants
			 */
			if(!CollectionUtils.isEmpty(source.getVariants())) {
				Set<ProductVariant> variants = source.getVariants().stream().map(v -> this.variant(destination, v, store, language)).collect(Collectors.toSet());

				destination.setVariants(variants);
			}
			
			/**
			 * Default inventory
			 */
			
			if(source.getInventory() != null) {
				ProductAvailability productAvailability = persistableProductAvailabilityMapper.convert(source.getInventory(), store, language);
				productAvailability.setProduct(destination);
				destination.getAvailabilities().add(productAvailability);
			} else {
				//need an inventory to create a Product
				if(!CollectionUtils.isEmpty(destination.getVariants())) {
					ProductAvailability defaultAvailability = null;	
					for(ProductVariant variant : destination.getVariants()) {
						defaultAvailability = this.defaultAvailability(variant.getAvailabilities().stream().collect(Collectors.toList()));
						if(defaultAvailability != null) {
							break;
						}
					}
					
					defaultAvailability.setProduct(destination);
					destination.getAvailabilities().add(defaultAvailability);
					
				}
			}
			
			//images
			if(!CollectionUtils.isEmpty(source.getImages())) {
				for(PersistableImage img : source.getImages()) {
					ProductImage productImage = new ProductImage();
					productImage.setImageType(img.getImageType());
					productImage.setDefaultImage(img.isDefaultImage());
					if (img.getImageType() == 1) {//external url
						productImage.setProductImageUrl(img.getImageUrl());
						productImage.setImage(new ByteArrayInputStream(new byte[0]));
					} else {
						ByteArrayInputStream in = new ByteArrayInputStream(img.getBytes());
						productImage.setImage(in);
					}
					productImage.setProduct(destination);
					productImage.setProductImage(img.getName());

					destination.getImages().add(productImage);
				}
			}


			return destination;
		
		} catch (Exception e) {
			throw new ConversionRuntimeException("Error converting product mapper",e);
		}
		
		
	}
```

### com.salesmanager.core.business.services.order.OrderServiceImpl#process(Order,Customer,List,OrderTotalSummary,Payment,Transaction,MerchantStore) (sm-core/src/main/java/com/salesmanager/core/business/services/order/OrderServiceImpl.java:127-215)
```java
	private Order process(Order order, Customer customer, List<ShoppingCartItem> items, OrderTotalSummary summary, Payment payment, Transaction transaction, MerchantStore store) throws ServiceException {


    	Validate.notNull(order, "Order cannot be null");
    	Validate.notNull(customer, "Customer cannot be null (even if anonymous order)");
    	Validate.notEmpty(items, "ShoppingCart items cannot be null");
    	Validate.notNull(payment, "Payment cannot be null");
    	Validate.notNull(store, "MerchantStore cannot be null");
    	Validate.notNull(summary, "Order total Summary cannot be null");

    	UserContext context = UserContext.getCurrentInstance();
    	if(context != null) {
    		String ipAddress = context.getIpAddress();
    		if(!StringUtils.isBlank(ipAddress)) {
    			order.setIpAddress(ipAddress);
    		}
    	}


    	//first process payment
    	Transaction processTransaction = paymentService.processPayment(customer, store, payment, items, order);

    	if(order.getOrderHistory()==null || order.getOrderHistory().size()==0 || order.getStatus()==null) {
    		OrderStatus status = order.getStatus();
    		if(status==null) {
    			status = OrderStatus.ORDERED;
    			order.setStatus(status);
    		}
    		Set<OrderStatusHistory> statusHistorySet = new HashSet<OrderStatusHistory>();
    		OrderStatusHistory statusHistory = new OrderStatusHistory();
    		statusHistory.setStatus(status);
    		statusHistory.setDateAdded(new Date());
    		statusHistory.setOrder(order);
    		statusHistorySet.add(statusHistory);
    		order.setOrderHistory(statusHistorySet);

    	}

        if(customer.getId()==null || customer.getId()==0) {
          customerService.create(customer);
        }

        order.setCustomerId(customer.getId());
        this.create(order);

    	if(transaction!=null) {
    		transaction.setOrder(order);
    		if(transaction.getId()==null || transaction.getId()==0) {
    			transactionService.create(transaction);
    		} else {
    			transactionService.update(transaction);
    		}
    	}

    	if(processTransaction!=null) {
    		processTransaction.setOrder(order);
    		if(processTransaction.getId()==null || processTransaction.getId()==0) {
    			transactionService.create(processTransaction);
    		} else {
    			transactionService.update(processTransaction);
    		}
    	}

        /**
         * decrement inventory
         */
    	LOGGER.debug( "Update inventory" );
        Set<OrderProduct> products = order.getOrderProducts();
        for(OrderProduct orderProduct : products) {
            orderProduct.getProductQuantity();
            Product p = productService.getById(orderProduct.getId());
            if(p == null)
                throw new ServiceException(ServiceException.EXCEPTION_INVENTORY_MISMATCH);
            for(ProductAvailability availability : p.getAvailabilities()) {
                int qty = availability.getProductQuantity();
                if(qty < orderProduct.getProductQuantity()) {
                    //throw new ServiceException(ServiceException.EXCEPTION_INVENTORY_MISMATCH);
                	LOGGER.error("APP-BACKEND [" + ServiceException.EXCEPTION_INVENTORY_MISMATCH + "]");
                }
                qty = qty - orderProduct.getProductQuantity();
                availability.setProductQuantity(qty);
            }
            productService.update(p);
        }



    	return order;
    }
```

### com.salesmanager.shop.store.facade.user.UserFacadeImpl#create(PersistableUser,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:302-348)
```java
	@Override
	public ReadableUser create(PersistableUser user, MerchantStore store) {

		Validate.notNull(store, "MerchantStore must not be null");
		Validate.notNull(user, "User must not be null");
		Validate.notNull(user.getUserName(), "Username must not be null");

		try {

			// check if user exists
			User tempUser = userService.getByUserName(user.getUserName(), store.getCode());
			if (tempUser != null) {
				throw new ServiceRuntimeException(
						"User [" + user.getUserName() + "] already exists for store [" + store.getCode() + "]");
			}
			
			/**
			 * validate password
			 */
			if (!securityFacade.matchRawPasswords(user.getPassword(), user.getRepeatPassword())) {
				throw new ServiceRuntimeException("Passwords dos not match, make sure password and repeat password are equals");
			}

			/**
			 * Validate new password
			 */
			if (!securityFacade.validateUserPassword(user.getPassword())) {
				throw new ServiceRuntimeException("New password does not apply to format policy");
			}

			String newPasswordEncoded = securityFacade.encodePassword(user.getPassword());

			User userModel = new User();
			userModel = converPersistabletUserToUser(store, languageService.defaultLanguage(), userModel, user);
			if (CollectionUtils.isEmpty(userModel.getGroups())) {
				throw new ServiceRuntimeException("No valid group groups associated with user " + user.getUserName());
			}
			userModel.setAdminPassword(newPasswordEncoded);
			userService.saveOrUpdate(userModel);
			// now build returned object
			User createdUser = userService.getById(userModel.getId());
			return convertUserToReadableUser(createdUser.getDefaultLanguage(), createdUser);
		} catch (ServiceException e) {
			throw new ServiceRuntimeException(
					"Cannot create user " + user.getUserName() + " for store " + store.getCode(), e);
		}
	}
```

### com.salesmanager.shop.populator.customer.CustomerPopulator#populate(PersistableCustomer,Customer,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/customer/CustomerPopulator.java:56-260)
```java
	@Override
	public Customer populate(PersistableCustomer source, Customer target,
			MerchantStore store, Language language) throws ConversionException {

		try {
			
			if(source.getId() !=null && source.getId()>0){
			    target.setId( source.getId() );
			}

			if(!StringUtils.isBlank(source.getPassword())) {
			  target.setPassword(passwordEncoder.encode(source.getPassword()));
			  target.setNick(source.getUserName());
			  target.setAnonymous(false);
			}

			if(source.getBilling() != null) {
				target.setBilling(new Billing());
				if (!StringUtils.isEmpty(source.getFirstName())) {
					target.getBilling().setFirstName(
							source.getFirstName()
					);
				}
				if (!StringUtils.isEmpty(source.getLastName())) {
					target.getBilling().setLastName(
							source.getLastName()
					);
				}
			}

			if(!StringUtils.isBlank(source.getProvider())) {
				target.setProvider(source.getProvider());
			}
			
			if(!StringUtils.isBlank(source.getEmailAddress())) {
				target.setEmailAddress(source.getEmailAddress());
			}
			
			if(source.getGender()!=null && target.getGender()==null) {
				target.setGender( com.salesmanager.core.model.customer.CustomerGender.valueOf( source.getGender() ) );
			}
			if(target.getGender()==null) {
				target.setGender( com.salesmanager.core.model.customer.CustomerGender.M);
			}

			Map<String,Country> countries = countryService.getCountriesMap(language);
			Map<String,Zone> zones = zoneService.getZones(language);
			
			target.setMerchantStore( store );

			Address sourceBilling = source.getBilling();
			if(sourceBilling!=null) {
				Billing billing = target.getBilling();
				billing.setAddress(sourceBilling.getAddress());
				billing.setCity(sourceBilling.getCity());
				billing.setCompany(sourceBilling.getCompany());
				//billing.setCountry(country);
				if (!StringUtils.isEmpty(sourceBilling.getFirstName()))
					billing.setFirstName(sourceBilling.getFirstName());
				if (!StringUtils.isEmpty(sourceBilling.getLastName()))
					billing.setLastName(sourceBilling.getLastName());
				billing.setTelephone(sourceBilling.getPhone());
				billing.setPostalCode(sourceBilling.getPostalCode());
				billing.setState(sourceBilling.getStateProvince());
				Country billingCountry = null;
				if(!StringUtils.isBlank(sourceBilling.getCountry())) {
					billingCountry = countries.get(sourceBilling.getCountry());
					if(billingCountry==null) {
						throw new ConversionException("Unsuported country code " + sourceBilling.getCountry());
					}
					billing.setCountry(billingCountry);
				}
				
				if(billingCountry!=null && !StringUtils.isBlank(sourceBilling.getZone())) {
					Zone zone = zoneService.getByCode(sourceBilling.getZone());
					if(zone==null) {
						throw new ConversionException("Unsuported zone code " + sourceBilling.getZone());
					}
					Zone zoneDescription = zones.get(zone.getCode());
					billing.setZone(zoneDescription);
				}
				// target.setBilling(billing);

			}
			if(target.getBilling() ==null && source.getBilling()!=null){
			    LOG.info( "Setting default values for billing" );
			    Billing billing = new Billing();
			    Country billingCountry = null;
			    if(StringUtils.isNotBlank( source.getBilling().getCountry() )) {
                    billingCountry = countries.get(source.getBilling().getCountry());
                    if(billingCountry==null) {
                        throw new ConversionException("Unsuported country code " + sourceBilling.getCountry());
                    }
                    billing.setCountry(billingCountry);
                    target.setBilling( billing );
                }
			}
			Address sourceShipping = source.getDelivery();
			if(sourceShipping!=null) {
				Delivery delivery = new Delivery();
				delivery.setAddress(sourceShipping.getAddress());
				delivery.setCity(sourceShipping.getCity());
				delivery.setCompany(sourceShipping.getCompany());
				delivery.setFirstName(sourceShipping.getFirstName());
				delivery.setLastName(sourceShipping.getLastName());
				delivery.setTelephone(sourceShipping.getPhone());
				delivery.setPostalCode(sourceShipping.getPostalCode());
				delivery.setState(sourceShipping.getStateProvince());
				Country deliveryCountry = null;
				
				
				
				if(!StringUtils.isBlank(sourceShipping.getCountry())) {
					deliveryCountry = countries.get(sourceShipping.getCountry());
					if(deliveryCountry==null) {
						throw new ConversionException("Unsuported country code " + sourceShipping.getCountry());
					}
					delivery.setCountry(deliveryCountry);
				}
				
				if(deliveryCountry!=null && !StringUtils.isBlank(sourceShipping.getZone())) {
					Zone zone = zoneService.getByCode(sourceShipping.getZone());
					if(zone==null) {
						throw new ConversionException("Unsuported zone code " + sourceShipping.getZone());
					}
					Zone zoneDescription = zones.get(zone.getCode());
					delivery.setZone(zoneDescription);
				}
				target.setDelivery(delivery);
			}
			
			if(source.getRating() != null && source.getRating().doubleValue() > 0) {
				target.setCustomerReviewAvg(new BigDecimal(source.getRating().doubleValue()));
			}
			
			if(source.getRatingCount() > 0) {
				target.setCustomerReviewCount(source.getRatingCount());
			}

			
			if(target.getDelivery() ==null && source.getDelivery()!=null){
			    LOG.info( "Setting default value for delivery" );
			    Delivery delivery = new Delivery();
			    Country deliveryCountry = null;
                if(StringUtils.isNotBlank( source.getDelivery().getCountry() )) {
                    deliveryCountry = countries.get(source.getDelivery().getCountry());
                    if(deliveryCountry==null) {
                        throw new ConversionException("Unsuported country code " + sourceShipping.getCountry());
                    }
                    delivery.setCountry(deliveryCountry);
                    target.setDelivery( delivery );
                }
			}
			
			if(source.getAttributes()!=null) {
				for(PersistableCustomerAttribute attr : source.getAttributes()) {

					CustomerOption customerOption = customerOptionService.getById(attr.getCustomerOption().getId());
					if(customerOption==null) {
						throw new ConversionException("Customer option id " + attr.getCustomerOption().getId() + " does not exist");
					}
					
					CustomerOptionValue customerOptionValue = customerOptionValueService.getById(attr.getCustomerOptionValue().getId());
					if(customerOptionValue==null) {
						throw new ConversionException("Customer option value id " + attr.getCustomerOptionValue().getId() + " does not exist");
					}
					
					if(customerOption.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
						throw new ConversionException("Invalid customer option id ");
					}
					
					if(customerOptionValue.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
						throw new ConversionException("Invalid customer option value id ");
					}
					
					CustomerAttribute attribute = new CustomerAttribute();
					attribute.setCustomer(target);
					attribute.setCustomerOption(customerOption);
					attribute.setCustomerOptionValue(customerOptionValue);
					attribute.setTextValue(attr.getTextValue());
					
					target.getAttributes().add(attribute);
					
				}
			}
			
			if(target.getDefaultLanguage()==null) {
				
				Language lang = source.getLanguage() == null ?
						language : languageService.getByCode(source.getLanguage());

				
				target.setDefaultLanguage(lang);
			}

		
		} catch (Exception e) {
			throw new ConversionException(e);
		}
		
		
		
		
		return target;
	}
```

### com.salesmanager.shop.populator.store.ReadableMerchantStorePopulator#populate(MerchantStore,ReadableMerchantStore,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/store/ReadableMerchantStorePopulator.java:59-178)
```java
	@Override
	public ReadableMerchantStore populate(MerchantStore source,
			ReadableMerchantStore target, MerchantStore store, Language language)
			throws ConversionException {
		Validate.notNull(countryService,"Must use setter for countryService");
		Validate.notNull(zoneService,"Must use setter for zoneService");
		
		if(target == null) {
			target = new ReadableMerchantStore();
		}
		
		target.setId(source.getId());
		target.setCode(source.getCode());
		if(source.getDefaultLanguage() != null) {
			target.setDefaultLanguage(source.getDefaultLanguage().getCode());
		}

		target.setCurrency(source.getCurrency().getCode());
		target.setPhone(source.getStorephone());
		
		ReadableAddress address = new ReadableAddress();
		address.setAddress(source.getStoreaddress());
		address.setCity(source.getStorecity());
		if(source.getCountry()!=null) {
			try {
				address.setCountry(source.getCountry().getIsoCode());
				Country c =countryService.getCountriesMap(language).get(source.getCountry().getIsoCode());
				if(c!=null) {
					address.setCountry(c.getIsoCode());
				}
			} catch (ServiceException e) {
				logger.error("Cannot get Country", e);
			}
		}
		
		if(source.getParent() != null) {
		  ReadableMerchantStore parent = populate(source.getParent(),
            new ReadableMerchantStore(), source, language);
		  target.setParent(parent);
		}
		
		if(target.getParent() == null) {
			target.setRetailer(true);
		} else {
			target.setRetailer(source.isRetailer()!=null?source.isRetailer().booleanValue():false);	
		}
		
		
		target.setDimension(MeasureUnit.valueOf(source.getSeizeunitcode()));
		target.setWeight(WeightUnit.valueOf(source.getWeightunitcode()));
		
		if(source.getZone()!=null) {
			address.setStateProvince(source.getZone().getCode());
			try {
				Zone z = zoneService.getZones(language).get(source.getZone().getCode());
				address.setStateProvince(z.getCode());
			} catch (ServiceException e) {
				logger.error("Cannot get Zone", e);
			}
		}
		
		
		if(!StringUtils.isBlank(source.getStorestateprovince())) {
			address.setStateProvince(source.getStorestateprovince());
		}
		
		if(!StringUtils.isBlank(source.getStoreLogo())) {
			ReadableImage image = new ReadableImage();
			image.setName(source.getStoreLogo());
			if(filePath!=null) {
				image.setPath(filePath.buildStoreLogoFilePath(source));
			}
			target.setLogo(image);
		}
		
		address.setPostalCode(source.getStorepostalcode());

		target.setAddress(address);
		
		target.setCurrencyFormatNational(source.isCurrencyFormatNational());
		target.setEmail(source.getStoreEmailAddress());
		target.setName(source.getStorename());
		target.setId(source.getId());
		target.setInBusinessSince(DateUtil.formatDate(source.getInBusinessSince()));
		target.setUseCache(source.isUseCache());

		if(!CollectionUtils.isEmpty(source.getLanguages())) {
			List<ReadableLanguage> supported = new ArrayList<ReadableLanguage>();
			for(Language lang : source.getLanguages()) {
				try {
					Language langObject = languageService.getLanguagesMap().get(lang.getCode());
					if(langObject != null) {
						ReadableLanguage l = new ReadableLanguage();
						l.setId(langObject.getId());
						l.setCode(langObject.getCode());
						supported.add(l);
					}
					
				} catch (ServiceException e) {
					logger.error("Cannot get Language [" + lang.getId() + "]");
				}
				
			}
			target.setSupportedLanguages(supported);
		}
		
		if(source.getAuditSection()!=null) {
			ReadableAudit audit = new ReadableAudit();
			if(source.getAuditSection().getDateCreated()!=null) {
				audit.setCreated(DateUtil.formatDate(source.getAuditSection().getDateCreated()));
			}
			if(source.getAuditSection().getDateModified()!=null) {
				audit.setModified(DateUtil.formatDate(source.getAuditSection().getDateCreated()));
			}
			audit.setUser(source.getAuditSection().getModifiedBy());
			target.setReadableAudit(audit);
		}

		return target;
	}
```

### com.salesmanager.shop.mapper.catalog.PersistableProductAttributeMapper#merge(PersistableProductAttribute,ProductAttribute,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableProductAttributeMapper.java:48-134)
```java
	@Override
	public ProductAttribute merge(PersistableProductAttribute source, ProductAttribute destination,
								  MerchantStore store, Language language) {

		
		ProductOption productOption = null;
		
		if(!StringUtils.isBlank(source.getOption().getCode())) {
			productOption = productOptionService.getByCode(store, source.getOption().getCode());
		} else {
			Validate.notNull(source.getOption().getId(),"Product option id is null");
			productOption = productOptionService.getById(source.getOption().getId());
		}

		if(productOption==null) {
			throw new ConversionRuntimeException("Product option id " + source.getOption().getId() + " does not exist");
		}
		
		ProductOptionValue productOptionValue = null;
		
		if(!StringUtils.isBlank(source.getOptionValue().getCode())) {
			productOptionValue = productOptionValueService.getByCode(store, source.getOptionValue().getCode());
		} else if(source.getProductId() != null && source.getOptionValue().getId().longValue()>0) {
			productOptionValue = productOptionValueService.getById(source.getOptionValue().getId());
		} else {
			//ProductOption value is text
			productOptionValue = new ProductOptionValue();
			productOptionValue.setProductOptionDisplayOnly(true);
			productOptionValue.setCode(UUID.randomUUID().toString());
			productOptionValue.setMerchantStore(store);
		}
		
		if(!CollectionUtils.isEmpty((source.getOptionValue().getDescriptions()))) {
			productOptionValue =  persistableProductOptionValueMapper.merge(source.getOptionValue(),productOptionValue, store, language);
			try {
				productOptionValueService.saveOrUpdate(productOptionValue);
			} catch (ServiceException e) {
				throw new ConversionRuntimeException("Error converting ProductOptionValue",e); 
			}
		}
		
		if(productOptionValue==null && ! source.isAttributeDisplayOnly()) {
			throw new ConversionRuntimeException("Product option value id " + source.getOptionValue().getId() + " does not exist");
		}
		

			
		/**
			productOptionValue
			.getDescriptions().stream()
			.map(val -> this.persistableProductOptionValueMapper.convert(val, store, language)).collect(Collectors.toList());
			
		}**/
		
		if(productOption.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
			throw new ConversionRuntimeException("Invalid product option id ");
		}
		
		if(productOptionValue!=null && productOptionValue.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
			throw new ConversionRuntimeException("Invalid product option value id ");
		}
		
		if(source.getProductId() != null && source.getProductId().longValue() >0 ) {
			Product p = productService.getById(source.getProductId());
			if(p == null) {
				throw new ConversionRuntimeException("Invalid product id ");
			}
			destination.setProduct(p);
		}

		
		if(destination.getId()!=null && destination.getId().longValue()>0) {
			destination.setId(destination.getId());
		} else {
			destination.setId(null);
		}

		destination.setProductOption(productOption);
		destination.setProductOptionValue(productOptionValue);
		destination.setProductAttributePrice(source.getProductAttributePrice());
		destination.setProductAttributeWeight(source.getProductAttributeWeight());
		destination.setProductAttributePrice(source.getProductAttributePrice());
		destination.setAttributeDisplayOnly(source.isAttributeDisplayOnly());

		
		return destination;
	}
```

### com.salesmanager.core.business.services.payments.PaymentServiceImpl#processPayment(Customer,MerchantStore,Payment,List,Order) (sm-core/src/main/java/com/salesmanager/core/business/services/payments/PaymentServiceImpl.java:299-397)
```java
	@Override
	public Transaction processPayment(Customer customer,
			MerchantStore store, Payment payment, List<ShoppingCartItem> items, Order order)
			throws ServiceException {


		Validate.notNull(customer);
		Validate.notNull(store);
		Validate.notNull(payment);
		Validate.notNull(order);
		Validate.notNull(order.getTotal());
		
		payment.setCurrency(store.getCurrency());
		
		BigDecimal amount = order.getTotal();

		//must have a shipping module configured
		Map<String, IntegrationConfiguration> modules = this.getPaymentModulesConfigured(store);
		if(modules==null){
			throw new ServiceException("No payment module configured");
		}
		
		IntegrationConfiguration configuration = modules.get(payment.getModuleName());
		
		if(configuration==null) {
			throw new ServiceException("Payment module " + payment.getModuleName() + " is not configured");
		}
		
		if(!configuration.isActive()) {
			throw new ServiceException("Payment module " + payment.getModuleName() + " is not active");
		}
		
		String sTransactionType = configuration.getIntegrationKeys().get("transaction");
		if(sTransactionType==null) {
			sTransactionType = TransactionType.AUTHORIZECAPTURE.name();
		}
		
		try {
			TransactionType.valueOf(sTransactionType);
		} catch(IllegalArgumentException ie) {
			LOGGER.warn("Transaction type " + sTransactionType + " does noe exist, using default AUTHORIZECAPTURE");
			sTransactionType = "AUTHORIZECAPTURE";
		}

		

		if(sTransactionType.equals(TransactionType.AUTHORIZE.name())) {
			payment.setTransactionType(TransactionType.AUTHORIZE);
		} else {
			payment.setTransactionType(TransactionType.AUTHORIZECAPTURE);
		} 
		

		PaymentModule module = this.paymentModules.get(payment.getModuleName());
		
		if(module==null) {
			throw new ServiceException("Payment module " + payment.getModuleName() + " does not exist");
		}
		
		if(payment instanceof CreditCardPayment && "true".equals(coreConfiguration.getProperty("VALIDATE_CREDIT_CARD"))) {
			CreditCardPayment creditCardPayment = (CreditCardPayment)payment;
			validateCreditCard(creditCardPayment.getCreditCardNumber(),creditCardPayment.getCreditCard(),creditCardPayment.getExpirationMonth(),creditCardPayment.getExpirationYear());
		}
		
		IntegrationModule integrationModule = getPaymentMethodByCode(store,payment.getModuleName());
		TransactionType transactionType = TransactionType.valueOf(sTransactionType);
		if(transactionType==null) {
			transactionType = payment.getTransactionType();
			if(transactionType.equals(TransactionType.CAPTURE.name())) {
				throw new ServiceException("This method does not allow to process capture transaction. Use processCapturePayment");
			}
		}
		
		Transaction transaction = null;
		if(transactionType == TransactionType.AUTHORIZE)  {
			transaction = module.authorize(store, customer, items, amount, payment, configuration, integrationModule);
		} else if(transactionType == TransactionType.AUTHORIZECAPTURE)  {
			transaction = module.authorizeAndCapture(store, customer, items, amount, payment, configuration, integrationModule);
		} else if(transactionType == TransactionType.INIT)  {
			transaction = module.initTransaction(store, customer, amount, payment, configuration, integrationModule);
		}


		if(transactionType != TransactionType.INIT) {
			transactionService.create(transaction);
		}
		
		if(transactionType == TransactionType.AUTHORIZECAPTURE)  {
			order.setStatus(OrderStatus.ORDERED);
			if(!payment.getPaymentType().name().equals(PaymentType.MONEYORDER.name())) {
				order.setStatus(OrderStatus.PROCESSED);
			}
		}

		return transaction;

		

	}
```

### com.salesmanager.shop.store.facade.user.UserFacadeImpl#update(Long,String,MerchantStore,PersistableUser) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:393-475)
```java
	@Override
	public ReadableUser update(Long id, String authenticatedUser, MerchantStore store, PersistableUser user) {
		Validate.notNull(user, "User cannot be null");
		Validate.notNull(store, "store cannot be null");

		try {
			User userModel = userService.getById(id);
			if (userModel == null) {
				throw new ServiceRuntimeException("Cannot find user [" + user.getUserName() + "]");
			}
			if (userModel.getId().longValue() != id.longValue()) {
				throw new ServiceRuntimeException(
						"Cannot find user [" + user.getUserName() + "] id or name does not match");
			}
			User auth = userService.getByUserName(authenticatedUser);
			if (auth == null) {
				throw new ServiceRuntimeException("Cannot find user [" + authenticatedUser + "]");
			}
			User adminName = getByUserName(user.getUserName());
			if (adminName != null) {
				if (adminName.getId().longValue() != userModel.getId().longValue()) {
					throw new ServiceRuntimeException(
							"User id [" + userModel.getId() + "] does not match [" + user.getUserName() + "]");
				}
			}
			boolean isActive = userModel.isActive();
			List<Group> originalGroups = userModel.getGroups();
			Group superadmin = originalGroups.stream()
					.filter(group -> Constants.GROUP_SUPERADMIN.equals(group.getGroupName())).findAny().orElse(null);

			// changing store ?
			/**
			 * Can't change self store Only admin and superadmin can change
			 * another user store
			 */

			// i'm i editing my own profile ?
			if (authenticatedUser.equals(adminName)) {

				if (!userModel.getMerchantStore().getCode().equals(store.getCode())) {
					throw new OperationNotAllowedException("User [" + adminName + "] cannot change owning store");
				}

			} else {
				// i am an admin or super admin
				Group adminOrSuperadmin = originalGroups.stream()
						.filter(group -> (Constants.GROUP_SUPERADMIN.equals(group.getGroupName())
								|| Constants.ADMIN_USER.equals(group.getGroupName())
								|| Constants.ADMIN_STORE.equals(group.getGroupName())))
						.findAny().orElse(null);

				if (!userModel.getMerchantStore().getCode().equals(store.getCode()) && adminOrSuperadmin == null) {
					throw new OperationNotAllowedException("User [" + adminName + "] cannot change owning store");
				}

			}

			userModel = converPersistabletUserToUser(store, languageService.defaultLanguage(), userModel, user);

			// if superadmin set original permissions, prevent removing super
			// admin
			if (superadmin != null) {
				userModel.setGroups(originalGroups);
			}

			Group adminGroup = auth.getGroups().stream()
					.filter((group) -> Constants.GROUP_SUPERADMIN.equals(group.getGroupName())
							|| Constants.GROUP_SUPERADMIN.equals(group.getGroupName()))
					.findAny().orElse(null);

			if (adminGroup == null) {
				userModel.setGroups(originalGroups);
				userModel.setActive(isActive);
			}

			user.setPassword(userModel.getAdminPassword());
			userService.update(userModel);
			return this.convertUserToReadableUser(languageService.defaultLanguage(), userModel);
		} catch (ServiceException e) {
			throw new ServiceRuntimeException("Cannot update user [" + user.getUserName() + "]", e);
		}

	}
```

### com.salesmanager.core.business.services.catalog.category.CategoryServiceImpl#delete(Category) (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/category/CategoryServiceImpl.java:231-285)
```java
	public void delete(Category category) throws ServiceException {

		// get category with lineage (subcategories)
		StringBuilder lineage = new StringBuilder();
		lineage.append(category.getLineage()).append(category.getId()).append(Constants.SLASH);
		List<Category> categories = this.getListByLineage(category.getMerchantStore(), lineage.toString());

		Category dbCategory = getById(category.getId(), category.getMerchantStore().getId());

		if (dbCategory != null && dbCategory.getId().longValue() == category.getId().longValue()) {

			categories.add(dbCategory);

			Collections.reverse(categories);

			List<Long> categoryIds = new ArrayList<Long>();

			for (Category c : categories) {
				categoryIds.add(c.getId());
			}

			List<Product> products = productService.getProducts(categoryIds);
			// org.hibernate.Session session =
			// em.unwrap(org.hibernate.Session.class);// need to refresh the
			// session to update
			// all product
			// categories

			for (Product product : products) {
				// session.evict(product);// refresh product so we get all
				// product categories
				Product dbProduct = productService.getById(product.getId());
				Set<Category> productCategories = dbProduct.getCategories();
				if (productCategories.size() > 1) {
					for (Category c : categories) {
						productCategories.remove(c);
						productService.update(dbProduct);
					}

					if (product.getCategories() == null || product.getCategories().size() == 0) {
						productService.delete(dbProduct);
					}

				} else {
					productService.delete(dbProduct);
				}

			}

			Category categ = getById(category.getId(), category.getMerchantStore().getId());
			categoryRepository.delete(categ);

		}

	}
```

### com.salesmanager.core.business.services.shipping.ShippingServiceImpl#saveShippingQuoteModuleConfiguration(IntegrationConfiguration,MerchantStore) (sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingServiceImpl.java:235-277)
```java
	@Override
	public void saveShippingQuoteModuleConfiguration(IntegrationConfiguration configuration, MerchantStore store) throws ServiceException {
		
			//validate entries
			try {
				
				String moduleCode = configuration.getModuleCode();
				ShippingQuoteModule quoteModule = (ShippingQuoteModule)shippingModules.get(moduleCode);
				if(quoteModule==null) {
					throw new ServiceException("Shipping quote module " + moduleCode + " does not exist");
				}
				quoteModule.validateModuleConfiguration(configuration, store);
				
			} catch (IntegrationException ie) {
				throw ie;
			}
			
			try {
				Map<String,IntegrationConfiguration> modules = new HashMap<String,IntegrationConfiguration>();
				MerchantConfiguration merchantConfiguration = merchantConfigurationService.getMerchantConfiguration(SHIPPING_MODULES, store);
				if(merchantConfiguration!=null) {
					if(!StringUtils.isBlank(merchantConfiguration.getValue())) {
						
						String decrypted = encryption.decrypt(merchantConfiguration.getValue());
						modules = ConfigurationModulesLoader.loadIntegrationConfigurations(decrypted);
					}
				} else {
					merchantConfiguration = new MerchantConfiguration();
					merchantConfiguration.setMerchantStore(store);
					merchantConfiguration.setKey(SHIPPING_MODULES);
				}
				modules.put(configuration.getModuleCode(), configuration);
				
				String configs =  ConfigurationModulesLoader.toJSONString(modules);
				
				String encrypted = encryption.encrypt(configs);
				merchantConfiguration.setValue(encrypted);
				merchantConfigurationService.saveOrUpdate(merchantConfiguration);
				
			} catch (Exception e) {
				throw new ServiceException(e);
			}
	}
```

### com.salesmanager.core.business.services.payments.PaymentServiceImpl#savePaymentModuleConfiguration(IntegrationConfiguration,MerchantStore) (sm-core/src/main/java/com/salesmanager/core/business/services/payments/PaymentServiceImpl.java:208-252)
```java
	@Override
	public void savePaymentModuleConfiguration(IntegrationConfiguration configuration, MerchantStore store) throws ServiceException {
		
		//validate entries
		try {
			
			String moduleCode = configuration.getModuleCode();
			PaymentModule module = paymentModules.get(moduleCode);
			if(module==null) {
				throw new ServiceException("Payment module " + moduleCode + " does not exist");
			}
			module.validateModuleConfiguration(configuration, store);
			
		} catch (IntegrationException ie) {
			throw ie;
		}
		
		try {
			Map<String,IntegrationConfiguration> modules = new HashMap<String,IntegrationConfiguration>();
			MerchantConfiguration merchantConfiguration = merchantConfigurationService.getMerchantConfiguration(Constants.PAYMENT_MODULES, store);
			if(merchantConfiguration!=null) {
				if(!StringUtils.isBlank(merchantConfiguration.getValue())) {
					
					String decrypted = encryption.decrypt(merchantConfiguration.getValue());
					
					modules = ConfigurationModulesLoader.loadIntegrationConfigurations(decrypted);
				}
			} else {
				merchantConfiguration = new MerchantConfiguration();
				merchantConfiguration.setMerchantStore(store);
				merchantConfiguration.setKey(Constants.PAYMENT_MODULES);
			}
			modules.put(configuration.getModuleCode(), configuration);
			
			String configs =  ConfigurationModulesLoader.toJSONString(modules);
			
			String encrypted = encryption.encrypt(configs);
			merchantConfiguration.setValue(encrypted);
			
			merchantConfigurationService.saveOrUpdate(merchantConfiguration);
			
		} catch (Exception e) {
			throw new ServiceException(e);
		}
   }
```

### com.salesmanager.core.business.services.catalog.product.ProductServiceImpl#delete(Product) (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/ProductServiceImpl.java:214-245)
```java
	@Override
	public void delete(Product product) throws ServiceException {
		Validate.notNull(product, "Product cannot be null");
		Validate.notNull(product.getMerchantStore(), "MerchantStore cannot be null in product");
		product = this.getById(product.getId());// Prevents detached entity
												// error
		product.setCategories(null);

		Set<ProductImage> images = product.getImages();

		for (ProductImage image : images) {
			productImageService.removeProductImage(image);
		}

		product.setImages(null);

		// delete reviews
		List<ProductReview> reviews = productReviewService.getByProductNoCustomers(product);
		for (ProductReview review : reviews) {
			productReviewService.delete(review);
		}

		// related - featured
		List<ProductRelationship> relationships = productRelationshipService.listByProduct(product);
		for (ProductRelationship relationship : relationships) {
			productRelationshipService.deleteRelationship(relationship);
		}

		super.delete(product);
		//searchService.deleteIndex(product.getMerchantStore(), product);

	}
```

### com.salesmanager.shop.mapper.catalog.product.PersistableProductDefinitionMapper#merge(PersistableProductDefinition,Product,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductDefinitionMapper.java:62-295)
```java
	@Override
	public Product merge(PersistableProductDefinition source, Product destination, MerchantStore store,
			Language language) {

		
		  
	    Validate.notNull(destination,"Product must not be null");

		try {

			//core properties
			
			if(StringUtils.isBlank(source.getIdentifier())) {
				destination.setSku(source.getSku());
			} else {
				destination.setSku(source.getIdentifier());
			}
			destination.setAvailable(source.isVisible());
			destination.setDateAvailable(new Date());

			destination.setRefSku(source.getIdentifier());
			
			
			if(source.getId() != null && source.getId().longValue()==0) {
				destination.setId(null);
			} else {
				destination.setId(source.getId());
			}
			
			//MANUFACTURER
			if(!StringUtils.isBlank(source.getManufacturer())) {
				Manufacturer manufacturer = manufacturerService.getByCode(store, source.getManufacturer());
				if(manufacturer == null) {
					throw new ConversionException("Manufacturer [" + source.getManufacturer() + "] does not exist");
				}
				destination.setManufacturer(manufacturer);
			}

			
			//PRODUCT TYPE
			if(!StringUtils.isBlank(source.getType())) {
				ProductType type = productTypeService.getByCode(source.getType(), store, language);
				if(type == null) {
					throw new ConversionException("Product type [" + source.getType() + "] does not exist");
				}

				destination.setType(type);
			}

			
			if(!StringUtils.isBlank(source.getDateAvailable())) {
				destination.setDateAvailable(DateUtil.getDate(source.getDateAvailable()));
			}


			
			destination.setMerchantStore(store);
			
			List<Language> languages = new ArrayList<Language>();
			Set<ProductDescription> descriptions = new HashSet<ProductDescription>();
			if(!CollectionUtils.isEmpty(source.getDescriptions())) {
				for(com.salesmanager.shop.model.catalog.product.ProductDescription description : source.getDescriptions()) {
					
				  ProductDescription productDescription = new ProductDescription();
				  Language lang = languageService.getByCode(description.getLanguage());
	              if(lang==null) {
	                    throw new ConversionException("Language code " + description.getLanguage() + " is invalid, use ISO code (en, fr ...)");
	               }
				   if(!CollectionUtils.isEmpty(destination.getDescriptions())) {
				      for(ProductDescription desc : destination.getDescriptions()) {
				        if(desc.getLanguage().getCode().equals(description.getLanguage())) {
				          productDescription = desc;
				          break;
				        }
				      }
				    }

					productDescription.setProduct(destination);
					productDescription.setDescription(description.getDescription());

					productDescription.setProductHighlight(description.getHighlights());

					productDescription.setName(description.getName());
					productDescription.setSeUrl(description.getFriendlyUrl());
					productDescription.setMetatagKeywords(description.getKeyWords());
					productDescription.setMetatagDescription(description.getMetaDescription());
					productDescription.setTitle(description.getTitle());
					
					languages.add(lang);
					productDescription.setLanguage(lang);
					descriptions.add(productDescription);
				}
			}
			
			if(descriptions.size()>0) {
				destination.setDescriptions(descriptions);
			}

			/**
			 * Product definition
			 */
			ProductAvailability productAvailability = null;
		    ProductPrice defaultPrice = null;
		    if(!CollectionUtils.isEmpty(destination.getAvailabilities())) {
		      for(ProductAvailability avail : destination.getAvailabilities()) {
			        Set<ProductPrice> prices = avail.getPrices();
			        for(ProductPrice p : prices) {
			          if(p.isDefaultPrice()) {
			            if(productAvailability == null) {
			              productAvailability = avail;
			              defaultPrice = p;
			              productAvailability.setProductQuantity(source.getQuantity());
			              productAvailability.setProductStatus(source.isCanBePurchased());
			              p.setProductPriceAmount(source.getPrice());
			              break;
			            }
			          }
			        }
		      }
		    }
			
		    if(productAvailability == null) { //create with default values
		      productAvailability = new ProductAvailability(destination, store);
		      destination.getAvailabilities().add(productAvailability);
		      
		      productAvailability.setProductQuantity(source.getQuantity());
			  productAvailability.setProductQuantityOrderMin(1);
			  productAvailability.setProductQuantityOrderMax(1);
			  productAvailability.setRegion(Constants.ALL_REGIONS);
			  productAvailability.setAvailable(Boolean.valueOf(destination.isAvailable()));
			  productAvailability.setProductStatus(source.isCanBePurchased());
		    }




			if(defaultPrice == null) {
				
				BigDecimal defaultPriceAmount = new BigDecimal(0);
				if(source.getPrice() != null) {
					defaultPriceAmount = source.getPrice();
				}

			    defaultPrice = new ProductPrice();
			    defaultPrice.setDefaultPrice(true);
			    defaultPrice.setProductPriceAmount(defaultPriceAmount);
			    defaultPrice.setCode(ProductPriceEntity.DEFAULT_PRICE_CODE);
			    defaultPrice.setProductAvailability(productAvailability);
                productAvailability.getPrices().add(defaultPrice);
                for(Language lang : languages) {
                
                  ProductPriceDescription ppd = new ProductPriceDescription();
                  ppd.setProductPrice(defaultPrice);
                  ppd.setLanguage(lang);
                  ppd.setName(ProductPriceDescription.DEFAULT_PRICE_DESCRIPTION);
                  defaultPrice.getDescriptions().add(ppd);
                }
			}
			
			if(source.getProductSpecifications()!=null) {
				destination.setProductHeight(source.getProductSpecifications().getHeight());
				destination.setProductLength(source.getProductSpecifications().getLength());
				destination.setProductWeight(source.getProductSpecifications().getWeight());
				destination.setProductWidth(source.getProductSpecifications().getWidth());
    			
    			
    	         if(source.getProductSpecifications().getManufacturer()!=null) {
                   
                   Manufacturer manuf = null;
                   if(!StringUtils.isBlank(source.getProductSpecifications().getManufacturer())) {
                       manuf = manufacturerService.getByCode(store, source.getProductSpecifications().getManufacturer());
                   } 
                   
                   if(manuf==null) {
                       throw new ConversionException("Invalid manufacturer id");
                   }
                   if(manuf!=null) {
                       if(manuf.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
                           throw new ConversionException("Invalid manufacturer id");
                       }
                       destination.setManufacturer(manuf);
                   }
               }
    			
			}
			destination.setSortOrder(source.getSortOrder());
			destination.setProductVirtual(source.isVirtual());
			destination.setProductShipeable(source.isShipeable());
			
			
			//attributes
			if(source.getProperties()!=null) {
				for(com.salesmanager.shop.model.catalog.product.attribute.PersistableProductAttribute attr : source.getProperties()) {
					ProductAttribute attribute = persistableProductAttributeMapper.convert(attr, store, language);
					
					attribute.setProduct(destination);
					destination.getAttributes().add(attribute);

				}
			}

			
			//categories
			if(!CollectionUtils.isEmpty(source.getCategories())) {
				for(com.salesmanager.shop.model.catalog.category.Category categ : source.getCategories()) {
					
					Category c = null;
					if(!StringUtils.isBlank(categ.getCode())) {
						c = categoryService.getByCode(store, categ.getCode());
					} else {
						Validate.notNull(categ.getId(), "Category id nust not be null");
						c = categoryService.getById(categ.getId(), store.getId());
					}
					
					if(c==null) {
						if(!StringUtils.isBlank(categ.getCode())) {
							throw new ConversionException("Category code " + categ.getCode() + " does not exist");
						} else {
							throw new ConversionException("Category id " + categ.getId() + " does not exist");

						}
					}
					if(c.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
						throw new ConversionException("Invalid category id");
					}
					destination.getCategories().add(c);
				}
			}
			return destination;
		
		} catch (Exception e) {
			throw new ConversionRuntimeException("Error converting product mapper",e);
		}
	}
```

### com.salesmanager.shop.populator.order.OrderProductPopulator#populate(ShoppingCartItem,OrderProduct,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/order/OrderProductPopulator.java:59-153)
```java
	@Override
	public OrderProduct populate(ShoppingCartItem source, OrderProduct target,
			MerchantStore store, Language language) throws ConversionException {
		
		Validate.notNull(productService,"productService must be set");
		Validate.notNull(digitalProductService,"digitalProductService must be set");
		Validate.notNull(productAttributeService,"productAttributeService must be set");

		
		try {
			Product modelProduct = productService.getBySku(source.getSku(), store, language);
			if(modelProduct==null) {
				throw new ConversionException("Cannot get product with sku " + source.getSku());
			}
			
			if(modelProduct.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
				throw new ConversionException("Invalid product with sku " + source.getSku());
			}

			DigitalProduct digitalProduct = digitalProductService.getByProduct(store, modelProduct);
			
			if(digitalProduct!=null) {
				OrderProductDownload orderProductDownload = new OrderProductDownload();	
				orderProductDownload.setOrderProductFilename(digitalProduct.getProductFileName());
				orderProductDownload.setOrderProduct(target);
				orderProductDownload.setDownloadCount(0);
				orderProductDownload.setMaxdays(ApplicationConstants.MAX_DOWNLOAD_DAYS);
				target.getDownloads().add(orderProductDownload);
			}

			target.setOneTimeCharge(source.getItemPrice());	
			target.setProductName(source.getProduct().getDescriptions().iterator().next().getName());
			target.setProductQuantity(source.getQuantity());
			target.setSku(source.getProduct().getSku());
			
			FinalPrice finalPrice = source.getFinalPrice();
			if(finalPrice==null) {
				throw new ConversionException("Object final price not populated in shoppingCartItem (source)");
			}
			//Default price
			OrderProductPrice orderProductPrice = orderProductPrice(finalPrice);
			orderProductPrice.setOrderProduct(target);
			
			Set<OrderProductPrice> prices = new HashSet<OrderProductPrice>();
			prices.add(orderProductPrice);

			//Other prices
			List<FinalPrice> otherPrices = finalPrice.getAdditionalPrices();
			if(otherPrices!=null) {
				for(FinalPrice otherPrice : otherPrices) {
					OrderProductPrice other = orderProductPrice(otherPrice);
					other.setOrderProduct(target);
					prices.add(other);
				}
			}
			
			target.setPrices(prices);
			
			//OrderProductAttribute
			Set<ShoppingCartAttributeItem> attributeItems = source.getAttributes();
			if(!CollectionUtils.isEmpty(attributeItems)) {
				Set<OrderProductAttribute> attributes = new HashSet<OrderProductAttribute>();
				for(ShoppingCartAttributeItem attribute : attributeItems) {
					OrderProductAttribute orderProductAttribute = new OrderProductAttribute();
					orderProductAttribute.setOrderProduct(target);
					Long id = attribute.getProductAttributeId();
					ProductAttribute attr = productAttributeService.getById(id);
					if(attr==null) {
						throw new ConversionException("Attribute id " + id + " does not exists");
					}
					
					if(attr.getProduct().getMerchantStore().getId().intValue()!=store.getId().intValue()) {
						throw new ConversionException("Attribute id " + id + " invalid for this store");
					}
					
					orderProductAttribute.setProductAttributeIsFree(attr.getProductAttributeIsFree());
					orderProductAttribute.setProductAttributeName(attr.getProductOption().getDescriptionsSettoList().get(0).getName());
					orderProductAttribute.setProductAttributeValueName(attr.getProductOptionValue().getDescriptionsSettoList().get(0).getName());
					orderProductAttribute.setProductAttributePrice(attr.getProductAttributePrice());
					orderProductAttribute.setProductAttributeWeight(attr.getProductAttributeWeight());
					orderProductAttribute.setProductOptionId(attr.getProductOption().getId());
					orderProductAttribute.setProductOptionValueId(attr.getProductOptionValue().getId());
					attributes.add(orderProductAttribute);
				}
				target.setOrderAttributes(attributes);
			}

			
		} catch (Exception e) {
			throw new ConversionException(e);
		}
		
		
		return target;
	}
```

### com.salesmanager.shop.store.controller.customer.facade.CustomerFacadeImpl#updateAddress(Long,MerchantStore,Address,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/customer/facade/CustomerFacadeImpl.java:495-554)
```java
  @Override
  public void updateAddress(Long userId, MerchantStore merchantStore, Address address,
      final Language language) throws Exception {

    Customer customerModel = customerService.getById(userId);
    Map<String, Country> countriesMap = countryService.getCountriesMap(language);
    Country country = countriesMap.get(address.getCountry());

    if (customerModel == null) {
      LOG.error("Customer with ID {} does not exists..", userId);
      // throw new CustomerNotFoundException( "customer with given id does not exists" );
      throw new Exception("customer with given id does not exists");

    }
    if (address.isBillingAddress()) {
      LOG.info("updating customer billing address..");
      PersistableCustomerBillingAddressPopulator billingAddressPopulator =
          new PersistableCustomerBillingAddressPopulator();
      customerModel = billingAddressPopulator.populate(address, customerModel, merchantStore,
          merchantStore.getDefaultLanguage());
      customerModel.getBilling().setCountry(country);
      if (StringUtils.isNotBlank(address.getZone())) {
        Zone zone = zoneService.getByCode(address.getZone());
        if (zone == null) {
          throw new ConversionException("Unsuported zone code " + address.getZone());
        }
        customerModel.getBilling().setZone(zone);
        customerModel.getBilling().setState(null);

      } else {
        customerModel.getBilling().setZone(null);
      }

    } else {
      LOG.info("updating customer shipping address..");
      PersistableCustomerShippingAddressPopulator shippingAddressPopulator =
          new PersistableCustomerShippingAddressPopulator();
      customerModel = shippingAddressPopulator.populate(address, customerModel, merchantStore,
          merchantStore.getDefaultLanguage());
      customerModel.getDelivery().setCountry(country);
      if (StringUtils.isNotBlank(address.getZone())) {
        Zone zone = zoneService.getByCode(address.getZone());
        if (zone == null) {
          throw new ConversionException("Unsuported zone code " + address.getZone());
        }

        customerModel.getDelivery().setZone(zone);
        customerModel.getDelivery().setState(null);

      } else {
        customerModel.getDelivery().setZone(null);
      }

    }


    // same update address with customer model
    this.customerService.saveOrUpdate(customerModel);

  }
```

### com.salesmanager.shop.store.controller.shoppingCart.facade.ShoppingCartFacadeImpl#modifyCart(ShoppingCart,PersistableShoppingCartItem,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:877-953)
```java
	private ReadableShoppingCart modifyCart(ShoppingCart cartModel, PersistableShoppingCartItem item,
			MerchantStore store, Language language) throws Exception {

		com.salesmanager.core.model.shoppingcart.ShoppingCartItem itemModel = createCartItem(cartModel, item, store);

		boolean itemModified = false;
		// check if existing product
		Set<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> items = cartModel.getLineItems();
		if (!CollectionUtils.isEmpty(items)) {
			Set<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> newItems = new HashSet<com.salesmanager.core.model.shoppingcart.ShoppingCartItem>();
			Set<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> removeItems = new HashSet<com.salesmanager.core.model.shoppingcart.ShoppingCartItem>();
			for (com.salesmanager.core.model.shoppingcart.ShoppingCartItem anItem : items) {// take care of existing
																							// product
				if (itemModel.getProduct().getId().longValue() == anItem.getProduct().getId()) {
					if (item.getQuantity() == 0) {
						// left aside item to be removed
						// don't add it to new list of item
						removeItems.add(anItem);
					} else {
						// new quantity
						anItem.setQuantity(item.getQuantity());
						newItems.add(anItem);
					}
					itemModified = true;
				} else {
					newItems.add(anItem);
				}
			}

			if (!removeItems.isEmpty()) {
				for (com.salesmanager.core.model.shoppingcart.ShoppingCartItem emptyItem : removeItems) {
					shoppingCartService.deleteShoppingCartItem(emptyItem.getId());
				}

			}

			if (!itemModified) {
				newItems.add(itemModel);
			}

			if (newItems.isEmpty()) {
				newItems = null;
			}

			cartModel.setLineItems(newItems);
		} else {
			// new item
			if (item.getQuantity() > 0) {
				cartModel.getLineItems().add(itemModel);
			}
		}

		// if cart items are null just return cart with no items

		// promo code added to the cart but no promo cart exists
		if (!StringUtils.isBlank(item.getPromoCode()) && StringUtils.isBlank(cartModel.getPromoCode())) {
			cartModel.setPromoCode(item.getPromoCode());
			cartModel.setPromoAdded(new Date());
		}

		saveShoppingCart(cartModel);

		// refresh cart
		cartModel = shoppingCartService.getById(cartModel.getId(), store);

		if (cartModel == null) {
			return null;
		}

		shoppingCartCalculationService.calculate(cartModel, store, language);

		ReadableShoppingCart readableCart = new ReadableShoppingCart();
		readableCart = readableShoppingCartMapper.convert(cartModel, store, language);

		return readableCart;

	}
```

### com.salesmanager.shop.store.controller.shoppingCart.facade.ShoppingCartFacadeImpl#modifyCartMulti(ShoppingCart,List,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:968-1022)
```java
	private ReadableShoppingCart modifyCartMulti(ShoppingCart cartModel, List<PersistableShoppingCartItem> cartItems,
			MerchantStore store, Language language) throws Exception {

		int itemUpdatedCnt = 0;
		List<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> inCartItemList = createCartItems(cartModel,
				cartItems, store);

		Set<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> existingItems = cartModel.getLineItems();
		// loop over incoming items since they drive changes
		for (com.salesmanager.core.model.shoppingcart.ShoppingCartItem newItemValue : inCartItemList) {

			// check that item exist in persisted cart
			Optional<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> oOldItem = existingItems.stream()
					.filter(i -> i.getSku().equals(newItemValue.getSku())

					).findFirst();

			if (oOldItem.isPresent()) {
				// update of existing cartItem
				com.salesmanager.core.model.shoppingcart.ShoppingCartItem oldCartItem = oOldItem.get();
				if (oldCartItem.getQuantity().intValue() == newItemValue.getQuantity()) {
					// this is unchanged
					continue;
				}
				if (newItemValue.getQuantity() == 0) {
					// remove from cart
					shoppingCartService.deleteShoppingCartItem(oldCartItem.getId());
					cartModel.getLineItems().remove(oldCartItem);
					++itemUpdatedCnt;
					continue;
				}
				// update qty
				oldCartItem.setQuantity(newItemValue.getQuantity());
				++itemUpdatedCnt;
			} else {
				// addition of new item
				cartModel.getLineItems().add(newItemValue);
				++itemUpdatedCnt;
			}
		}
		// at the moment we expect that some change have been done
		saveShoppingCart(cartModel);

		// refresh cart
		cartModel = shoppingCartService.getById(cartModel.getId(), store);

		if (cartModel == null) {
			return null;
		}

		shoppingCartCalculationService.calculate(cartModel, store, language);

		return readableShoppingCartMapper.convert(cartModel, store, language);

	}
```

### com.salesmanager.shop.store.facade.user.UserFacadeImpl#requestPasswordReset(String,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:793-839)
```java
	@Override
	public void requestPasswordReset(String userName, String userContextPath, MerchantStore store, Language language) {
		
		Validate.notNull(userName, "Username cannot be empty");
		Validate.notNull(userContextPath, "Return url cannot be empty");
		
		try {
			// get user by user name
			User user = userService.getByUserName(userName, store.getCode());

			if (user == null) {
				throw new ResourceNotFoundException(
						"User [" + userName + "] not found for store [" + store.getCode() + "]");
			}

			// generates unique token
			String token = UUID.randomUUID().toString();

			Date expiry = DateUtil.addDaysToCurrentDate(2);

			CredentialsReset credsRequest = new CredentialsReset();
			credsRequest.setCredentialsRequest(token);
			credsRequest.setCredentialsRequestExpiry(expiry);
			user.setCredentialsResetRequest(credsRequest);

			userService.saveOrUpdate(user);

			// reset password link
			// this will build http | https ://domain/contextPath
			String baseUrl = userContextPath; 
			if(!filePathUtils.isValidURL(baseUrl)) {
				throw new ServiceRuntimeException("Request url [" + baseUrl + "] is invalid");
			}

			// need to add link to controller receiving user reset password
			// request
			String customerResetLink = new StringBuilder().append(baseUrl)
					.append(Constants.SLASH)
					.append(String.format(resetUserLink, store.getCode(), token)).toString();

			resetPasswordRequest(user, customerResetLink, store, lamguageService.toLocale(language, store));

		} catch (Exception e) {
			throw new ServiceRuntimeException("Error while executing resetPassword request", e);
		}

	}
```

### com.salesmanager.shop.store.facade.customer.CustomerFacadeImpl#requestPasswordReset(String,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/customer/CustomerFacadeImpl.java:93-161)
```java
	@Override
	public void requestPasswordReset(String customerName, String customerContextPath, MerchantStore store,
			Language language) {

		try {
			// get customer by user name
			Customer customer = customerService.getByNick(customerName, store.getId());

			if (customer == null) {
				throw new ResourceNotFoundException(
						"Customer [" + customerName + "] not found for store [" + store.getCode() + "]");
			}

			// generates unique token
			String token = UUID.randomUUID().toString();

			Date expiry = DateUtil.addDaysToCurrentDate(2);

			CredentialsReset credsRequest = new CredentialsReset();
			credsRequest.setCredentialsRequest(token);
			credsRequest.setCredentialsRequestExpiry(expiry);
			customer.setCredentialsResetRequest(credsRequest);

			customerService.saveOrUpdate(customer);

			// reset password link
			// this will build http | https ://domain/contextPath
			String baseUrl = filePathUtils.buildBaseUrl(customerContextPath, store);

			// need to add link to controller receiving user reset password
			// request
			String customerResetLink = new StringBuilder().append(baseUrl)
					.append(String.format(resetCustomerLink, store.getCode(), token)).toString();

			resetPasswordRequest(customer, customerResetLink, store, lamguageService.toLocale(language, store));

		} catch (Exception e) {
			throw new ServiceRuntimeException("Error while executing resetPassword request", e);
		}

		/**
		 * User sends username (unique in the system)
		 * 
		 * UserNameEntity will be the following { userName: "test@test.com" }
		 * 
		 * The system retrieves user using userName (username is unique) if user
		 * exists, system sends an email with reset password link
		 * 
		 * How to retrieve a User from userName
		 * 
		 * userFacade.findByUserName
		 * 
		 * How to send an email
		 * 
		 * 
		 * How to generate a token
		 * 
		 * Generate random token
		 * 
		 * Calculate token expiration date
		 * 
		 * Now + 48 hours
		 * 
		 * Update User in the database with token
		 * 
		 * Send reset token email
		 */

	}
```

### com.salesmanager.shop.store.controller.customer.facade.CustomerFacadeImpl#create(PersistableCustomer,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/customer/facade/CustomerFacadeImpl.java:581-608)
```java
  @Override
  public ReadableCustomer create(PersistableCustomer customer, MerchantStore store, Language language) {

	Validate.notNull(customer, "Customer cannot be null");
	Validate.notNull(customer.getEmailAddress(), "Customer email address is required");

	//set customer user name
	customer.setUserName(customer.getEmailAddress());
    if (userExist(customer.getUserName())) {
      throw new ServiceRuntimeException("User already exist");
    }
    //end user exists

    Customer customerToPopulate = convertPersistableCustomerToCustomer(customer, store);
    try {
		setCustomerModelDefaultProperties(customerToPopulate, store);
	} catch (Exception e) {
		throw new ServiceRuntimeException("Cannot set default customer properties",e);
	}
    saveCustomer(customerToPopulate);
    customer.setId(customerToPopulate.getId());

    notifyNewCustomer(customer, store, customerToPopulate.getDefaultLanguage());
    //convert to readable
    return convertCustomerToReadableCustomer(customerToPopulate, store, language);
    

  }
```

### com.salesmanager.shop.populator.store.PersistableMerchantStorePopulator#populate(PersistableMerchantStore,MerchantStore,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/store/PersistableMerchantStorePopulator.java:46-158)
```java
	@Override
	public MerchantStore populate(PersistableMerchantStore source, MerchantStore target, MerchantStore store,
			Language language) throws ConversionException {

		Validate.notNull(source, "PersistableMerchantStore mst not be null");
		
		if(target == null) {
			target = new MerchantStore();
		}
		
		target.setCode(source.getCode());
		if(source.getId()!=0) {
			target.setId(source.getId());
		}
		
		if(store.getStoreLogo()!=null) {
			target.setStoreLogo(store.getStoreLogo());
		}
		
		if(!StringUtils.isEmpty(source.getInBusinessSince())) {
			try {
				Date dt = DateUtil.getDate(source.getInBusinessSince());
				target.setInBusinessSince(dt);
			} catch(Exception e) {
				throw new ConversionException("Cannot parse date [" + source.getInBusinessSince() + "]",e);
			}
		}

		if(source.getDimension()!=null) {
		  target.setSeizeunitcode(source.getDimension().name());
		}
		if(source.getWeight()!=null) {
		  target.setWeightunitcode(source.getWeight().name());
		}
		target.setCurrencyFormatNational(source.isCurrencyFormatNational());
		target.setStorename(source.getName());
		target.setStorephone(source.getPhone());
		target.setStoreEmailAddress(source.getEmail());
		target.setUseCache(source.isUseCache());
		target.setRetailer(source.isRetailer());
		
		//get parent store
		if(!StringUtils.isBlank(source.getRetailerStore())) {
		  if(source.getRetailerStore().equals(source.getCode())) {
		    throw new ConversionException("Parent store [" + source.getRetailerStore() + "] cannot be parent of current store");
		  }
		  try {
            MerchantStore parent = merchantStoreService.getByCode(source.getRetailerStore());
            if(parent == null) {
              throw new ConversionException("Parent store [" + source.getRetailerStore() + "] does not exist");
            }
            target.setParent(parent);
          } catch (ServiceException e) {
              throw new ConversionException(e);
          }
		}
		
		
		try {
			
			if(!StringUtils.isEmpty(source.getDefaultLanguage())) {
				Language l = languageService.getByCode(source.getDefaultLanguage());
				target.setDefaultLanguage(l);
			}
			
			if(!StringUtils.isEmpty(source.getCurrency())) {
				Currency c = currencyService.getByCode(source.getCurrency());
				target.setCurrency(c);
			} else {
				target.setCurrency(currencyService.getByCode(Constants.DEFAULT_CURRENCY.getCurrencyCode()));
			}
			
			List<String> languages = source.getSupportedLanguages();
			if(!CollectionUtils.isEmpty(languages)) {
				for(String lang : languages) {
					Language ll = languageService.getByCode(lang);
					target.getLanguages().add(ll);
				}
			}
			
		} catch(Exception e) {
			throw new ConversionException(e);
		}
		
		//address population
		PersistableAddress address = source.getAddress();
		if(address != null) {
			Country country;
			try {
				country = countryService.getByCode(address.getCountry());

				Zone zone = zoneService.getByCode(address.getStateProvince());
				if(zone != null) {
					target.setZone(zone);
				} else {
					target.setStorestateprovince(address.getStateProvince());
				}
				
				target.setStoreaddress(address.getAddress());
				target.setStorecity(address.getCity());
				target.setCountry(country);
				target.setStorepostalcode(address.getPostalCode());
				
			} catch (ServiceException e) {
				throw new ConversionException(e);
			}
		}

		if (StringUtils.isNotEmpty(source.getTemplate()))
			target.setStoreTemplate(source.getTemplate());
		
		return target;
	}
```

### com.salesmanager.shop.mapper.catalog.ReadableMinimalProductMapper#merge(Product,ReadableMinimalProduct,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableMinimalProductMapper.java:47-147)
```java
	@Override
	public ReadableMinimalProduct merge(Product source, ReadableMinimalProduct destination, MerchantStore store,
			Language language) {
		Validate.notNull(source, "Product cannot be null");
		Validate.notNull(destination, "ReadableMinimalProduct cannot be null");


		for (ProductDescription desc : source.getDescriptions()) {
			if (language != null && desc.getLanguage() != null
					&& desc.getLanguage().getId().intValue() == language.getId().intValue()) {
				destination.setDescription(this.description(desc));
				break;
			}
		}
		
		destination.setId(source.getId());
		destination.setAvailable(source.isAvailable());
		destination.setProductShipeable(source.isProductShipeable());
		
		ProductSpecification specifications = new ProductSpecification();
		specifications.setHeight(source.getProductHeight());
		specifications.setLength(source.getProductLength());
		specifications.setWeight(source.getProductWeight());
		specifications.setWidth(source.getProductWidth());
		destination.setProductSpecifications(specifications);
		
		destination.setPreOrder(source.isPreOrder());
		destination.setRefSku(source.getRefSku());
		destination.setSortOrder(source.getSortOrder());
		destination.setSku(source.getSku());
		
		if(source.getDateAvailable() != null) {
			destination.setDateAvailable(DateUtil.formatDate(source.getDateAvailable()));
		}
		
		if(source.getProductReviewAvg()!=null) {
			double avg = source.getProductReviewAvg().doubleValue();
			double rating = Math.round(avg * 2) / 2.0f;
			destination.setRating(rating);
		}
		
		destination.setProductVirtual(source.getProductVirtual());
		if(source.getProductReviewCount()!=null) {
			destination.setRatingCount(source.getProductReviewCount().intValue());
		}

		//price

		try {
			FinalPrice price = pricingService.calculateProductPrice(source);
			if(price != null) {

				destination.setFinalPrice(pricingService.getDisplayAmount(price.getFinalPrice(), store));
				destination.setPrice(price.getFinalPrice());
				destination.setOriginalPrice(pricingService.getDisplayAmount(price.getOriginalPrice(), store));
						
			}
		} catch (ServiceException e) {
			throw new ConversionRuntimeException("An error occured during price calculation", e);
		}
		

		
		//image
		Set<ProductImage> images = source.getImages();
		if(images!=null && images.size()>0) {
			List<ReadableImage> imageList = new ArrayList<ReadableImage>();
			
			String contextPath = imageUtils.getContextPath();
			
			for(ProductImage img : images) {
				ReadableImage prdImage = new ReadableImage();
				prdImage.setImageName(img.getProductImage());
				prdImage.setDefaultImage(img.isDefaultImage());

				StringBuilder imgPath = new StringBuilder();
				imgPath.append(contextPath).append(imageUtils.buildProductImageUtils(store, source.getSku(), img.getProductImage()));

				prdImage.setImageUrl(imgPath.toString());
				prdImage.setId(img.getId());
				prdImage.setImageType(img.getImageType());
				if(img.getProductImageUrl()!=null){
					prdImage.setExternalUrl(img.getProductImageUrl());
				}
				if(img.getImageType()==1 && img.getProductImageUrl()!=null) {//video
					prdImage.setVideoUrl(img.getProductImageUrl());
				}
				
				if(prdImage.isDefaultImage()) {
					destination.setImage(prdImage);
				}
				
				imageList.add(prdImage);
			}
			destination
			.setImages(imageList);
		}
		

		return null;
	}
```

### com.salesmanager.shop.mapper.catalog.product.PersistableProductVariantMapper#merge(PersistableProductVariant,ProductVariant,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductVariantMapper.java:43-153)
```java
	@Override
	public ProductVariant merge(PersistableProductVariant source, ProductVariant destination, MerchantStore store,
			Language language) {
		
		//
		Long productVariation = source.getVariation();
		Long productVariationValue = source.getVariationValue();
		
		String productVariationCode = source.getVariationCode();
		String productVariationValueCode = source.getVariationValueCode();
		
		Optional<ProductVariation> variation = null;
		Optional<ProductVariation> variationValue = null;
		
		if(StringUtils.isEmpty(productVariationCode)) {
		
			variation = productVariationService.getById(store, productVariation);
			if(productVariationValue != null) {
				variationValue = productVariationService.getById(store, productVariationValue);
				if(variationValue.isEmpty()) {
					throw new ResourceNotFoundException("ProductVaritionValue [" + productVariationValue + "] + not found for store [" + store.getCode() + "]");
				}
				
			}
		} else {
			variation = productVariationService.getByCode(store, productVariationCode);
			if(productVariationValueCode != null) {
				variationValue = productVariationService.getByCode(store, productVariationValueCode);
				if(variationValue.isEmpty()) {
					throw new ResourceNotFoundException("ProductVaritionValue [" + productVariationValue + "] + not found for store [" + store.getCode() + "]");
				}
				
			}
		}
				
		
		if(variation.isEmpty()) {
			throw new ResourceNotFoundException("ProductVarition [" + productVariation + "] + not found for store [" + store.getCode() + "]");
		}
		
		destination.setVariation(variation.get());

		
		if(productVariationValue != null) {
			destination.setVariationValue(variationValue.get());
		}
		
		StringBuilder instanceCode = new StringBuilder();
		instanceCode.append(variation.get().getCode());
		if(productVariationValue != null && variationValue.get()!=null) {
			instanceCode.append(":").append(variationValue.get().getCode());
		}
		
		destination.setCode(instanceCode.toString());
		
		destination.setAvailable(source.isAvailable());
		destination.setDefaultSelection(source.isDefaultSelection());
		destination.setSku(source.getSku());
		
		if(StringUtils.isBlank(source.getDateAvailable())) {
			source.setDateAvailable(DateUtil.formatDate(new Date()));
		}
		
		if(source.getDateAvailable()!=null) {
			try {
				destination.setDateAvailable(DateUtil.getDate(source.getDateAvailable()));
			} catch (Exception e) {
				throw new ServiceRuntimeException("Cant format date [" + source.getDateAvailable() + "]");
			}
		}
		
		destination.setSortOrder(source.getSortOrder());
		
		
		/**
		 * Inventory
		 */
		if(source.getInventory() != null) {
			ProductAvailability availability = persistableProductAvailabilityMapper.convert(source.getInventory(), store, language);
			availability.setProductVariant(destination);
			destination.getAvailabilities().add(availability);
		}
		
		
		Product product = null;
				
		if(source.getProductId() != null && source.getProductId().longValue() > 0) {
			product = productService.findOne(source.getProductId(), store);
			
			if(product == null) {
				throw new ResourceNotFoundException("Product [" + source.getId() + "] + not found for store [" + store.getCode() + "]");
			}

			if(product.getMerchantStore().getId() != store.getId()) {
				throw new ResourceNotFoundException("Product [" + source.getId() + "] + not found for store [" + store.getCode() + "]");
			}
			
			if(product.getSku() != null && product.getSku().equals(source.getSku())) {
				throw new OperationNotAllowedException("Product variant sku [" + source.getSku() + "] + must be different than product instance sku [" + product.getSku() + "]");
			}
			
			destination.setProduct(product);
			
			
		}


		
		return destination;

	}
```

### com.salesmanager.shop.mapper.inventory.ReadableInventoryMapper#merge(ProductAvailability,ReadableInventory,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/inventory/ReadableInventoryMapper.java:44-102)
```java
	@Override
	public ReadableInventory merge(ProductAvailability source, ReadableInventory destination, MerchantStore store,
			Language language) {
		Validate.notNull(destination, "Destination Product availability cannot be null");
		Validate.notNull(source, "Source Product availability cannot be null");

		try {
			destination.setQuantity(source.getProductQuantity() != null ? source.getProductQuantity().intValue() : 0);
			destination.setProductQuantityOrderMax(
					source.getProductQuantityOrderMax() != null ? source.getProductQuantityOrderMax().intValue() : 0);
			destination.setProductQuantityOrderMin(
					source.getProductQuantityOrderMin() != null ? source.getProductQuantityOrderMin().intValue() : 0);
			destination.setOwner(source.getOwner());
			destination.setId(source.getId());
			destination.setRegion(source.getRegion());
			destination.setRegionVariant(source.getRegionVariant());
			destination.setStore(store(store, language));
			if (source.getAvailable() != null) {
				if (source.getProductDateAvailable() != null) {
					boolean isAfter = LocalDate.parse(DateUtil.getPresentDate())
							.isAfter(LocalDate.parse(DateUtil.formatDate(source.getProductDateAvailable())));
					if (isAfter && source.getAvailable().booleanValue()) {
						destination.setAvailable(true);
					}
					destination.setDateAvailable(DateUtil.formatDate(source.getProductDateAvailable()));
				} else {
					destination.setAvailable(source.getAvailable().booleanValue());
				}
			}

			if (source.getAuditSection() != null) {
				if (source.getAuditSection().getDateCreated() != null) {
					destination.setCreationDate(DateUtil.formatDate(source.getAuditSection().getDateCreated()));
				}
			}

			List<ReadableProductPrice> prices = prices(source, store, language);
			destination.setPrices(prices);

			if(!StringUtils.isEmpty(source.getSku())) {
				destination.setSku(source.getSku());
			} else {
				destination.setSku(source.getProduct().getSku());
			}

			FinalPrice price = null;
			//try {
				price = pricingService.calculateProductPrice(source);
				destination.setPrice(price.getStringPrice());
			//} catch (ServiceException e) {
			//	throw new ConversionRuntimeException("Unable to get product price", e);
			//}

		} catch (Exception e) {
			throw new ConversionRuntimeException("Error while converting Inventory", e);
		}

		return destination;
	}
```

### com.salesmanager.core.business.services.catalog.product.ProductServiceImpl#saveOrUpdate(Product) (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/ProductServiceImpl.java:259-336)
```java
	private Product saveOrUpdate(Product product) throws ServiceException {
		Validate.notNull(product, "product cannot be null");
		Validate.notNull(product.getAvailabilities(), "product must have at least one availability");
		Validate.notEmpty(product.getAvailabilities(), "product must have at least one availability");

		// take care of product images separately
		Set<ProductImage> originalProductImages = new HashSet<ProductImage>(product.getImages());

		/** save product first **/

		if (product.getId() != null && product.getId() > 0) {
			super.update(product);
		} else {
			super.create(product);
		}

		/**
		 * Image creation needs extra service to save the file in the CMS
		 */
		List<Long> newImageIds = new ArrayList<Long>();
		Set<ProductImage> images = product.getImages();

		try {

			if (images != null && images.size() > 0) {
				for (ProductImage image : images) {
					if (image.getImage() != null && (image.getId() == null || image.getId() == 0L)) {
						image.setProduct(product);

						InputStream inputStream = image.getImage();
						ImageContentFile cmsContentImage = new ImageContentFile();
						cmsContentImage.setFileName(image.getProductImage());
						cmsContentImage.setFile(inputStream);
						cmsContentImage.setFileContentType(FileContentType.PRODUCT);

						productImageService.addProductImage(product, image, cmsContentImage);
						newImageIds.add(image.getId());
					} else {
						if (image.getId() != null) {
							productImageService.save(image);
							newImageIds.add(image.getId());
						}
					}
				}
			}

			// cleanup old and new images
			if (originalProductImages != null) {
				for (ProductImage image : originalProductImages) {

					if (image.getImage() != null && image.getId() == null) {
						image.setProduct(product);

						InputStream inputStream = image.getImage();
						ImageContentFile cmsContentImage = new ImageContentFile();
						cmsContentImage.setFileName(image.getProductImage());
						cmsContentImage.setFile(inputStream);
						cmsContentImage.setFileContentType(FileContentType.PRODUCT);

						productImageService.addProductImage(product, image, cmsContentImage);
						newImageIds.add(image.getId());
					} else {
						if (!newImageIds.contains(image.getId())) {
							productImageService.delete(image);
						}
					}
				}
			}
			


		} catch (Exception e) {
			LOGGER.error("Cannot save images " + e.getMessage());
		}
		
		return product;

	}
```

### com.salesmanager.shop.store.facade.order.OrderFacadeImpl#orderConfirmation(Order,Customer,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/order/OrderFacadeImpl.java:55-117)
```java
	@Override
	public ReadableOrderConfirmation orderConfirmation(Order order, Customer customer, MerchantStore store,
			Language language) {
		Validate.notNull(order, "Order cannot be null");
		Validate.notNull(customer, "Customer cannot be null");
		Validate.notNull(store, "MerchantStore cannot be null");
		
		ReadableOrderConfirmation orderConfirmation = new ReadableOrderConfirmation();
		
		ReadableCustomer readableCustomer = readableCustomerMapper.convert(customer, store, language);
		orderConfirmation.setBilling(readableCustomer.getBilling());
		orderConfirmation.setDelivery(readableCustomer.getDelivery());
		
		ReadableTotal readableTotal = new ReadableTotal();
		
		Set<OrderTotal> totals = order.getOrderTotal();
		List<ReadableOrderTotal> readableTotals = totals.stream()
				.sorted(Comparator.comparingInt(OrderTotal::getSortOrder))
				.map(tot -> convertOrderTotal(tot, store, language))
				.collect(Collectors.toList());
		
		readableTotal.setTotals(readableTotals);
		
		
		Optional<ReadableOrderTotal> grandTotal = readableTotals.stream().filter(tot -> tot.getCode().equals("order.total.total")).findFirst();
		
		
		if(grandTotal.isPresent()) {
			readableTotal.setGrandTotal(grandTotal.get().getText());
		}
		orderConfirmation.setTotal(readableTotal);
		
		
		List<ReadableOrderProduct> products = order.getOrderProducts().stream().map(pr -> convertOrderProduct(pr, store, language)).collect(Collectors.toList());
		orderConfirmation.setProducts(products);
		
		if(!StringUtils.isBlank(order.getShippingModuleCode())) {
	        StringBuilder optionCodeBuilder = new StringBuilder();
	        try {
	
	          optionCodeBuilder
	              .append("module.shipping.")
	              .append(order.getShippingModuleCode());
	          String shippingName = messages.getMessage(optionCodeBuilder.toString(), new String[]{store.getStorename()},languageService.toLocale(language, store));
	          orderConfirmation.setShipping(shippingName);
	        } catch (Exception e) { // label not found
	          LOGGER.warn("No shipping code found for " + optionCodeBuilder.toString());
	        }
		}
		
		if(order.getPaymentType() != null) {
			orderConfirmation.setPayment(order.getPaymentType().name());
		}
		
		
		/**
		 * Confirmation may be formatted
		 */
		orderConfirmation.setId(order.getId());

		
		return orderConfirmation;
	}
```

### com.salesmanager.shop.store.controller.customer.facade.CustomerFacadeImpl#mergeCart(Customer,String,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/customer/facade/CustomerFacadeImpl.java:209-281)
```java
  @Override
  public ShoppingCart mergeCart(final Customer customerModel, final String sessionShoppingCartId,
      final MerchantStore store, final Language language) throws Exception {

    LOG.debug("Starting merge cart process");
    if (customerModel != null) {
      ShoppingCart customerCart = shoppingCartService.getShoppingCart(customerModel, store);
      if (StringUtils.isNotBlank(sessionShoppingCartId)) {
        ShoppingCart sessionShoppingCart =
            shoppingCartService.getByCode(sessionShoppingCartId, store);
        if (sessionShoppingCart != null) {
          if (customerCart == null) {
            if (sessionShoppingCart.getCustomerId() == null) {// saved shopping cart does not belong
                                                              // to a customer
              LOG.debug("Not able to find any shoppingCart with current customer");
              // give it to the customer
              sessionShoppingCart.setCustomerId(customerModel.getId());
              shoppingCartService.saveOrUpdate(sessionShoppingCart);
              customerCart = shoppingCartService.getById(sessionShoppingCart.getId(), store);
              return customerCart;
              // return populateShoppingCartData(customerCart,store,language);
            } else {
              return null;
            }
          } else {
            if (sessionShoppingCart.getCustomerId() == null) {// saved shopping cart does not belong
                                                              // to a customer
              // assign it to logged in user
              LOG.debug("Customer shopping cart as well session cart is available, merging carts");
              customerCart =
                  shoppingCartService.mergeShoppingCarts(customerCart, sessionShoppingCart, store);
              customerCart = shoppingCartService.getById(customerCart.getId(), store);
              return customerCart;
              // return populateShoppingCartData(customerCart,store,language);
            } else {
              if (sessionShoppingCart.getCustomerId().longValue() == customerModel.getId()
                  .longValue()) {
                if (!customerCart.getShoppingCartCode()
                    .equals(sessionShoppingCart.getShoppingCartCode())) {
                  // merge carts
                  LOG.info("Customer shopping cart as well session cart is available");
                  customerCart = shoppingCartService.mergeShoppingCarts(customerCart,
                      sessionShoppingCart, store);
                  customerCart = shoppingCartService.getById(customerCart.getId(), store);
                  return customerCart;
                  // return populateShoppingCartData(customerCart,store,language);
                } else {
                  return customerCart;
                  // return populateShoppingCartData(sessionShoppingCart,store,language);
                }
              } else {
                // the saved cart belongs to another user
                return null;
              }
            }


          }
        }
      } else {
        if (customerCart != null) {
          // return populateShoppingCartData(customerCart,store,language);
          return customerCart;
        }
        return null;

      }
    }
    LOG.info(
        "Seems some issue with system, unable to find any customer after successful authentication");
    return null;

  }
```

### com.salesmanager.shop.store.controller.shoppingCart.facade.ShoppingCartFacadeImpl#removeShoppingCartItem(String,String,MerchantStore,Language,boolean) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:782-827)
```java
	@Override
	// KEEP
	public @Nullable ReadableShoppingCart removeShoppingCartItem(String cartCode, String sku,
			MerchantStore merchant, Language language, boolean returnCart) throws Exception {
		Validate.notNull(cartCode, "Shopping cart code must not be null");
		Validate.notNull(sku, "product sku must not be null");
		Validate.notNull(merchant, "MerchantStore must not be null");

		// get cart
		ShoppingCart cart = getCartModel(cartCode, merchant);

		if (cart == null) {
			throw new ResourceNotFoundException("Cart code [ " + cartCode + " ] not found");
		}

		Set<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> items = new HashSet<com.salesmanager.core.model.shoppingcart.ShoppingCartItem>();
		com.salesmanager.core.model.shoppingcart.ShoppingCartItem itemToDelete = null;
		for (com.salesmanager.core.model.shoppingcart.ShoppingCartItem shoppingCartItem : cart.getLineItems()) {
			if (shoppingCartItem.getProduct().getSku().equals(sku)) {
				// get cart item
				itemToDelete = getEntryToUpdate(shoppingCartItem.getId(), cart);

				// break;

			} else {
				items.add(shoppingCartItem);
			}
		}
		// delete item
		if (itemToDelete != null) {
			shoppingCartService.deleteShoppingCartItem(itemToDelete.getId());
		}

		// remaining items
		if (items.size() > 0) {
			cart.setLineItems(items);
		} else {
			cart.getLineItems().clear();
		}

		shoppingCartService.saveOrUpdate(cart);// update cart with remaining items
		if (items.size() > 0 & returnCart) {
			return this.getByCode(cartCode, merchant, language);
		}
		return null;
	}
```

### com.salesmanager.shop.store.facade.user.UserFacadeImpl#authorizedStore(String,String) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:225-269)
```java
	@Override
	public boolean authorizedStore(String userName, String merchantStoreCode) {

		try {

			Authentication authentication = SecurityContextHolder.getContext().getAuthentication();

			Set<String> roles = authentication.getAuthorities().stream().map(r -> r.getAuthority())
					.collect(Collectors.toSet());

			ReadableUser readableUser = findByUserName(userName, languageService.defaultLanguage());

			// unless superadmin
			for (ReadableGroup group : readableUser.getGroups()) {
				if (Constants.GROUP_SUPERADMIN.equals(group.getName())) {
					return true;
				}
			}

			boolean authorized = false;
			User user = userService.findByStore(readableUser.getId(), merchantStoreCode);
			if (user != null) {
				authorized = true;
			} else {
				user = userService.getByUserName(userName);
			}

			if (user != null && !authorized) {

				// get parent
				MerchantStore store = merchantStoreService.getParent(merchantStoreCode);

				// user can be in parent
				MerchantStore st = user.getMerchantStore();
				if (store != null && st.getCode().equals(store.getCode())) {
					authorized = true;
				}
			}

			return authorized;
		} catch (Exception e) {
			throw new ServiceRuntimeException("Cannot authorize user " + userName + " for store " + merchantStoreCode,
					e.getMessage());
		}
	}
```

### com.salesmanager.shop.store.facade.user.UserFacadeImpl#changePassword(Long,String,UserPassword) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:477-525)
```java
	@Override
	public void changePassword(Long userId, String authenticatedUser, UserPassword changePassword) {

		Validate.notNull(changePassword, "Change password request must not be null");
		Validate.notNull(changePassword.getPassword(), "Original password request must not be null");
		Validate.notNull(changePassword.getChangePassword(), "New password request must not be null");

		/**
		 * Only admin and superadmin can change other user password
		 */
		User auth = null;
		try {
			auth = userService.getByUserName(authenticatedUser);

			if (auth == null) {
				throw new ServiceRuntimeException("Cannot find user [" + authenticatedUser + "]");
			}

			User userModel = userService.getById(userId);
			if (userModel == null) {
				throw new ServiceRuntimeException("Cannot find user [" + userId + "]");
			}

			/**
			 * need to validate if actual password match
			 */

			if (!securityFacade.matchPassword(userModel.getAdminPassword(), changePassword.getPassword())) {
				throw new ServiceRuntimeException("Actual password does not match for user [" + userId + "]");
			}

			/**
			 * Validate new password
			 */
			if (!securityFacade.validateUserPassword(changePassword.getChangePassword())) {
				throw new ServiceRuntimeException("New password does not apply to format policy");
			}

			String newPasswordEncoded = securityFacade.encodePassword(changePassword.getChangePassword());
			userModel.setAdminPassword(newPasswordEncoded);

			userService.update(userModel);

		} catch (ServiceException e) {
			LOGGER.error("Error updating password");
			throw new ServiceRuntimeException(e);
		}

	}
```

### com.salesmanager.shop.store.controller.shoppingCart.facade.ShoppingCartFacadeImpl#readableShoppingCart(ShoppingCart,PersistableShoppingCartItem,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:830-868)
```java
	private ReadableShoppingCart readableShoppingCart(ShoppingCart cartModel, PersistableShoppingCartItem item,
			MerchantStore store, Language language) throws Exception {

		com.salesmanager.core.model.shoppingcart.ShoppingCartItem itemModel = createCartItem(cartModel, item, store);

		// need to check if the item is already in the cart
		boolean duplicateFound = false;
		// only if item has no attributes
		if (CollectionUtils.isEmpty(item.getAttributes())) {// increment quantity
			// get duplicate item from the cart
			Set<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> cartModelItems = cartModel.getLineItems();
			for (com.salesmanager.core.model.shoppingcart.ShoppingCartItem cartItem : cartModelItems) {
				if (cartItem.getProduct().getSku().equals(item.getProduct())) {
					if (CollectionUtils.isEmpty(cartItem.getAttributes())) {
						if (!duplicateFound) {
							if (!itemModel.isProductVirtual()) {
								cartItem.setQuantity(cartItem.getQuantity() + item.getQuantity());
							}
							duplicateFound = true;
							break;
						}
					}
				}
			}
		}

		if (!duplicateFound) {
			cartModel.getLineItems().add(itemModel);
		}

		saveShoppingCart(cartModel);

		// refresh cart
		cartModel = shoppingCartService.getById(cartModel.getId(), store);

		shoppingCartCalculationService.calculate(cartModel, store, language);
		return readableShoppingCartMapper.convert(cartModel, store, language);

	}
```

### com.salesmanager.shop.store.controller.store.facade.StoreFacadeImpl#createBrand(String,PersistableBrand) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/store/facade/StoreFacadeImpl.java:406-433)
```java
	@Override
	public void createBrand(String merchantStoreCode, PersistableBrand brand) {
		MerchantStore mStore = getMerchantStoreByCode(merchantStoreCode);

		List<MerchantConfigEntity> createdConfigs = brand.getSocialNetworks();

		List<MerchantConfiguration> configurations = createdConfigs.stream()
				.map(config -> convertToMerchantConfiguration(config, MerchantConfigurationType.SOCIAL))
				.collect(Collectors.toList());
		try {
			for (MerchantConfiguration mConfigs : configurations) {
				mConfigs.setMerchantStore(mStore);
				if (!StringUtils.isEmpty(mConfigs.getValue())) {
					mConfigs.setMerchantConfigurationType(MerchantConfigurationType.SOCIAL);
					merchantConfigurationService.saveOrUpdate(mConfigs);
				} else {// remove if submited blank and exists
					MerchantConfiguration config = merchantConfigurationService
							.getMerchantConfiguration(mConfigs.getKey(), mStore);
					if (config != null) {
						merchantConfigurationService.delete(config);
					}
				}
			}
		} catch (ServiceException se) {
			throw new ServiceRuntimeException(se);
		}

	}
```

### com.salesmanager.shop.store.facade.product.ProductOptionFacadeImpl#createAttributes(List,Long,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductOptionFacadeImpl.java:472-497)
```java
	@Override
	public List<CodeEntity> createAttributes(List<PersistableProductAttribute> attributes, Long productId,
			MerchantStore store) {
		Validate.notNull(productId,"Product id must not be null");
		Validate.notNull(store,"Merchant cannot be null");

		//convert to model
		
		List<ProductAttribute> modelAttributes = attributes.stream().map(attr -> persistableProductAttributeMapper.convert(attr, store, null)).collect(Collectors.toList());
		
		try {
			productAttributeService.saveAll(modelAttributes);
		
			//save to a product
			Product product = this.product(productId, store);
			product.getAttributes().addAll(modelAttributes);
		
		
			productService.save(product);
		} catch (ServiceException e) {
			throw new ServiceRuntimeException("Exception while saving product with attributes", e);
		}
		
		return modelAttributes.stream().map(e -> codeEntity(e)).collect(Collectors.toList());

	}
```

### com.salesmanager.shop.store.facade.catalog.CatalogFacadeImpl#saveCatalog(PersistableCatalog,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/catalog/CatalogFacadeImpl.java:58-72)
```java
    @Override
    public ReadableCatalog saveCatalog(PersistableCatalog catalog, MerchantStore store, Language language) {
        Validate.notNull(catalog, "Catalog cannot be null");
        Validate.notNull(store, "MerchantStore cannot be null");
        Validate.notNull(language, "Language cannot be null");
        Catalog catalogToSave = persistableCatalogMapper.convert(catalog, store, language);

        boolean existByCode = uniqueCatalog(catalog.getCode(), store);
        if (existByCode) {
            throw new OperationNotAllowedException("Catalog [" + catalog.getCode() + "] already exists");
        }
        catalogService.saveOrUpdate(catalogToSave, store);
        Catalog savedCatalog = catalogService.getByCode(catalogToSave.getCode(), store).get();
        return readableCatalogMapper.convert(savedCatalog, store, language);
    }
```

### com.salesmanager.core.business.modules.integration.shipping.impl.USPSShippingQuote#getShippingQuotes(ShippingQuote,List,BigDecimal,Delivery,ShippingOrigin,MerchantStore,IntegrationConfiguration,IntegrationModule,ShippingConfiguration,Locale) (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/USPSShippingQuote.java:125-682)
```java
	@Override
	public List<ShippingOption> getShippingQuotes(
			ShippingQuote shippingQuote,
			List<PackageDetails> packages, BigDecimal orderTotal,
			Delivery delivery, ShippingOrigin origin, MerchantStore store,
			IntegrationConfiguration configuration, IntegrationModule module,
			ShippingConfiguration shippingConfiguration, Locale locale)
			throws IntegrationException {

	

		if (packages == null) {
			return null;
		}
		
		if(StringUtils.isBlank(delivery.getPostalCode())) {
			return null;
		}
		


		// only applies to Canada and US
/*		Country country = delivery.getCountry();
		if(!country.getIsoCode().equals("US") || !country.getIsoCode().equals("US")){
			throw new IntegrationException("USPS Not configured for shipping in country " + country.getIsoCode());
		}*/
		


		// supports en and fr
		String language = locale.getLanguage();
		if (!language.equals(Locale.FRENCH.getLanguage())
				&& !language.equals(Locale.ENGLISH.getLanguage())) {
			language = Locale.ENGLISH.getLanguage();
		}
		

		// if store is not CAD /** maintained in the currency **/
/*		if (!store.getCurrency().equals(Constants.CURRENCY_CODE_CAD)) {
			total = CurrencyUtil.convertToCurrency(total, store.getCurrency(),
					Constants.CURRENCY_CODE_CAD);
		}*/
		
		Language lang = store.getDefaultLanguage();
		

		
		HttpGet  httpget = null;
		Reader xmlreader = null;
		String pack = configuration.getIntegrationOptions().get("packages").get(0);

		try {
			
			Map<String,Country> countries = countryService.getCountriesMap(lang);

			Country destination = countries.get(delivery.getCountry().getIsoCode());
			
		
			
			Map<String,String> keys = configuration.getIntegrationKeys();
			if(keys==null || StringUtils.isBlank(keys.get("account"))) {
				return null;//TODO can we return null
			}

			
			String host = null;
			String protocol = null;
			String port = null;
			String url = null;
		
			
			
			//against which environment are we using the service
			String env = configuration.getEnvironment();

			//must be US
			if(!store.getCountry().getIsoCode().equals("US")) {
				throw new IntegrationException("Can't use the service for store country code ");
			}

			Map<String, ModuleConfig> moduleConfigsMap = module.getModuleConfigs();
			for(String key : moduleConfigsMap.keySet()) {
				
				ModuleConfig moduleConfig = moduleConfigsMap.get(key);
				if(moduleConfig.getEnv().equals(env)) {
					host = moduleConfig.getHost();
					protocol = moduleConfig.getScheme();
					port = moduleConfig.getPort();
					url = moduleConfig.getUri();
				}
			}
			

			StringBuilder xmlheader = new StringBuilder();
			if(store.getCountry().getIsoCode().equals(delivery.getCountry().getIsoCode())) {
				xmlheader.append("<RateV3Request USERID=\"").append(keys.get("account")).append("\">");
			} else {
				xmlheader.append("<IntlRateRequest USERID=\"").append(keys.get("account")).append("\">");
			}



			StringBuilder xmldatabuffer = new StringBuilder();


			double totalW = 0;
			double totalH = 0;
			double totalL = 0;
			double totalG = 0;
			double totalP = 0;

			for (PackageDetails detail : packages) {


				// need size in inch
				double w = DataUtils.getMeasure(detail.getShippingWidth(),
						store, MeasureUnit.IN.name());
				double h = DataUtils.getMeasure(detail.getShippingHeight(),
						store, MeasureUnit.IN.name());
				double l = DataUtils.getMeasure(detail.getShippingLength(),
						store, MeasureUnit.IN.name());
	
				totalW = totalW + w;
				totalH = totalH + h;
				totalL = totalL + l;
	
				// Girth = Length + (Width x 2) + (Height x 2)
				double girth = l + (w * 2) + (h * 2);
		
				totalG = totalG + girth;
	
				// need weight in pounds
				double p = DataUtils.getWeight(detail.getShippingWeight(), store, MeasureUnit.LB.name());
	
				totalP = totalP + p;

			}

/*			BigDecimal convertedOrderTotal = CurrencyUtil.convertToCurrency(
					orderTotal, store.getCurrency(),
					Constants.CURRENCY_CODE_USD);*/

			// calculate total shipping volume

			// ship date is 3 days from here

			Calendar c = Calendar.getInstance();
			c.setTime(new Date());
			c.add(Calendar.DATE, 3);
			Date newDate = c.getTime();
			
			SimpleDateFormat format = new SimpleDateFormat(Constants.DEFAULT_DATE_FORMAT);
			String shipDate = format.format(newDate);
			


			int i = 1;

			// need pounds and ounces
			int pounds = (int) totalP;
			String ouncesString = String.valueOf(totalP - pounds);
			int ouncesIndex = ouncesString.indexOf(".");
			String ounces = "00";
			if (ouncesIndex > -1) {
				ounces = ouncesString.substring(ouncesIndex + 1);
			}

			String size = "REGULAR";
		
			if (totalL + totalG <= 64) {
				size = "REGULAR";
			} else if (totalL + totalG <= 108) {
				size = "LARGE";
			} else {
				size = "OVERSIZE";
			}

			/**
			 * Domestic <Package ID="1ST"> <Service>ALL</Service>
			 * <ZipOrigination>90210</ZipOrigination>
			 * <ZipDestination>96698</ZipDestination> <Pounds>8</Pounds>
			 * <Ounces>32</Ounces> <Container/> <Size>REGULAR</Size>
			 * <Machinable>true</Machinable> </Package>
			 * 
			 * //MAXWEIGHT=70 lbs
			 * 
			 * 
			 * //domestic container default=VARIABLE whiteSpace=collapse
			 * enumeration=VARIABLE enumeration=FLAT RATE BOX enumeration=FLAT
			 * RATE ENVELOPE enumeration=LG FLAT RATE BOX
			 * enumeration=RECTANGULAR enumeration=NONRECTANGULAR
			 * 
			 * //INTL enumeration=Package enumeration=Postcards or aerogrammes
			 * enumeration=Matter for the blind enumeration=Envelope
			 * 
			 * Size May be left blank in situations that do not Size. Defined as
			 * follows: REGULAR: package plus girth is 84 inches or less; LARGE:
			 * package length plus girth measure more than 84 inches not more
			 * than 108 inches; OVERSIZE: package length plus girth is more than
			 * 108 but not 130 inches. For example: <Size>REGULAR</Size>
			 * 
			 * International <Package ID="1ST"> <Machinable>true</Machinable>
			 * <MailType>Envelope</MailType> <Country>Canada</Country>
			 * <Length>0</Length> <Width>0</Width> <Height>0</Height>
			 * <ValueOfContents>250</ValueOfContents> </Package>
			 * 
			 * <Package ID="2ND"> <Pounds>4</Pounds> <Ounces>3</Ounces>
			 * <MailType>Package</MailType> <GXG> <Length>46</Length>
			 * <Width>14</Width> <Height>15</Height> <POBoxFlag>N</POBoxFlag>
			 * <GiftFlag>N</GiftFlag> </GXG>
			 * <ValueOfContents>250</ValueOfContents> <Country>Japan</Country>
			 * </Package>
			 */

			xmldatabuffer.append("<Package ID=\"").append(i).append("\">");


			if(store.getCountry().getIsoCode().equals(delivery.getCountry().getIsoCode())) {

				xmldatabuffer.append("<Service>");
				xmldatabuffer.append("ALL");
				xmldatabuffer.append("</Service>");
				xmldatabuffer.append("<ZipOrigination>");
				xmldatabuffer.append(DataUtils
						.trimPostalCode(store.getStorepostalcode()));
				xmldatabuffer.append("</ZipOrigination>");
				xmldatabuffer.append("<ZipDestination>");
				xmldatabuffer.append(DataUtils
						.trimPostalCode(delivery.getPostalCode()));
				xmldatabuffer.append("</ZipDestination>");
				xmldatabuffer.append("<Pounds>");
				xmldatabuffer.append(pounds);
				xmldatabuffer.append("</Pounds>");
				xmldatabuffer.append("<Ounces>");
				xmldatabuffer.append(ounces);
				xmldatabuffer.append("</Ounces>");
				xmldatabuffer.append("<Container>");
				xmldatabuffer.append(pack);
				xmldatabuffer.append("</Container>");
				xmldatabuffer.append("<Size>");
				xmldatabuffer.append(size);
				xmldatabuffer.append("</Size>");
				xmldatabuffer.append("<Machinable>true</Machinable>");//TODO must be changed if not machinable
				xmldatabuffer.append("<ShipDate>");
				xmldatabuffer.append(shipDate);
				xmldatabuffer.append("</ShipDate>");
			} else {
				// if international
				xmldatabuffer.append("<Pounds>");
				xmldatabuffer.append(pounds);
				xmldatabuffer.append("</Pounds>");
				xmldatabuffer.append("<Ounces>");
				xmldatabuffer.append(ounces);
				xmldatabuffer.append("</Ounces>");
				xmldatabuffer.append("<MailType>");
				xmldatabuffer.append(pack);
				xmldatabuffer.append("</MailType>");
				xmldatabuffer.append("<ValueOfContents>");
				xmldatabuffer.append(productPriceUtils.getAdminFormatedAmount(store, orderTotal));
				xmldatabuffer.append("</ValueOfContents>");
				xmldatabuffer.append("<Country>");
				xmldatabuffer.append(destination.getName());
				xmldatabuffer.append("</Country>");
			}

			// if international & CXG
			/*
			 * xmldatabuffer.append("<CXG>"); xmldatabuffer.append("<Length>");
			 * xmldatabuffer.append(""); xmldatabuffer.append("</Length>");
			 * xmldatabuffer.append("<Width>"); xmldatabuffer.append("");
			 * xmldatabuffer.append("</Width>");
			 * xmldatabuffer.append("<Height>"); xmldatabuffer.append("");
			 * xmldatabuffer.append("</Height>");
			 * xmldatabuffer.append("<POBoxFlag>"); xmldatabuffer.append("");
			 * xmldatabuffer.append("</POBoxFlag>");
			 * xmldatabuffer.append("<GiftFlag>"); xmldatabuffer.append("");
			 * xmldatabuffer.append("</GiftFlag>");
			 * xmldatabuffer.append("</CXG>");
			 */
		
			/*
			 * xmldatabuffer.append("<Width>"); xmldatabuffer.append(totalW);
			 * xmldatabuffer.append("</Width>");
			 * xmldatabuffer.append("<Length>"); xmldatabuffer.append(totalL);
			 * xmldatabuffer.append("</Length>");
			 * xmldatabuffer.append("<Height>"); xmldatabuffer.append(totalH);
			 * xmldatabuffer.append("</Height>");
			 * xmldatabuffer.append("<Girth>"); xmldatabuffer.append(totalG);
			 * xmldatabuffer.append("</Girth>");
			 */

			xmldatabuffer.append("</Package>");

			String xmlfooter = "</RateV3Request>";
			if(!store.getCountry().getIsoCode().equals(delivery.getCountry().getIsoCode())) {
				xmlfooter = "</IntlRateRequest>";
			}

			StringBuilder xmlbuffer = new StringBuilder().append(xmlheader.toString()).append(
					xmldatabuffer.toString()).append(xmlfooter);

			LOGGER.debug("USPS QUOTE REQUEST " + xmlbuffer.toString());
			//HttpClient client = new HttpClient();
			try(CloseableHttpClient httpclient = HttpClients.createDefault()) {
			@SuppressWarnings("deprecation")
			String encoded = java.net.URLEncoder.encode(xmlbuffer.toString());

			String completeUri = url + "?API=RateV3&XML=" + encoded;
			if(!store.getCountry().getIsoCode().equals(delivery.getCountry().getIsoCode())) {
				completeUri = url + "?API=IntlRate&XML=" + encoded;
			}

			// ?API=RateV3

			httpget = new HttpGet(protocol + "://" + host + ":" + port
					+ completeUri);
			// RequestEntity entity = new
			// StringRequestEntity(xmlbuffer.toString(),"text/plain","UTF-8");
			// httpget.setRequestEntity(entity);

            ResponseHandler<String> responseHandler = response -> {
				int status = response.getStatusLine().getStatusCode();
				if (status >= 200 && status < 300) {
					HttpEntity entity = response.getEntity();
					return entity != null ? EntityUtils.toString(entity) : null;
				} else {
					LOGGER.error("Communication Error with ups quote " + status);
					throw new ClientProtocolException("UPS quote communication error " + status);
				}
			};

            String data = httpclient.execute(httpget, responseHandler);
/*			int result = client.executeMethod(httpget);
			if (result != 200) {
				LOGGER.error("Communication Error with usps quote " + result + " "
						+ protocol + "://" + host + ":" + port + url);
				throw new Exception("USPS quote communication error " + result);
			}*/
			//data = httpget.getResponseBodyAsString();
			LOGGER.debug("usps quote response " + data);

			USPSParsedElements parsed = new USPSParsedElements();

			/**
			 * <RateV3Response> <Package ID="1ST">
			 * <ZipOrigination>44106</ZipOrigination>
			 * <ZipDestination>20770</ZipDestination>
			 */

			Digester digester = new Digester();
			digester.push(parsed);

			if(store.getCountry().getIsoCode().equals(delivery.getCountry().getIsoCode())) {

				digester.addCallMethod("Error/Description",
						"setError", 0);
				digester.addCallMethod("RateV3Response/Package/Error/Description",
						"setError", 0);
				digester
						.addObjectCreate(
								"RateV3Response/Package/Postage",
								ShippingOption.class);
				digester.addSetProperties("RateV3Response/Package/Postage",
						"CLASSID", "optionId");
				digester.addCallMethod(
						"RateV3Response/Package/Postage/MailService",
						"setOptionName", 0);
				digester.addCallMethod(
						"RateV3Response/Package/Postage/MailService",
						"setOptionCode", 0);
				digester.addCallMethod("RateV3Response/Package/Postage/Rate",
						"setOptionPriceText", 0);
				//digester
				//		.addCallMethod(
				//				"RateV3Response/Package/Postage/Commitment/CommitmentDate",
				//				"estimatedNumberOfDays", 0);
				digester.addSetNext("RateV3Response/Package/Postage",
						"addOption");

			} else {

				digester.addCallMethod("Error/Description",
						"setError", 0);
				digester.addCallMethod("IntlRateResponse/Package/Error/Description",
						"setError", 0);
				digester
						.addObjectCreate(
								"IntlRateResponse/Package/Service",
								ShippingOption.class);
				digester.addSetProperties("IntlRateResponse/Package/Service",
						"ID", "optionId");
				digester.addCallMethod(
						"IntlRateResponse/Package/Service/SvcDescription",
						"setOptionName", 0);
				digester.addCallMethod(
						"IntlRateResponse/Package/Service/SvcDescription",
						"setOptionCode", 0);
				digester.addCallMethod(
						"IntlRateResponse/Package/Service/Postage",
						"setOptionPriceText", 0);
				//digester.addCallMethod(
				//		"IntlRateResponse/Package/Service/SvcCommitments",
				//		"setEstimatedNumberOfDays", 0);
				digester.addSetNext("IntlRateResponse/Package/Service",
						"addOption");

			}

			// <?xml
			// version="1.0"?><AddressValidationResponse><Response><TransactionReference><CustomerContext>SalesManager
			// Data</CustomerContext><XpciVersion>1.0</XpciVersion></TransactionReference><ResponseStatusCode>0</ResponseStatusCode><ResponseStatusDescription>Failure</ResponseStatusDescription><Error><ErrorSeverity>Hard</ErrorSeverity><ErrorCode>10002</ErrorCode><ErrorDescription>The
			// XML document is well formed but the document is not
			// valid</ErrorDescription><ErrorLocation><ErrorLocationElementName>AddressValidationRequest</ErrorLocationElementName></ErrorLocation></Error></Response></AddressValidationResponse>


			//<?xml version="1.0"?>
			//<IntlRateResponse><Package ID="1"><Error><Number>-2147218046</Number>
			//<Source>IntlPostage;clsIntlPostage.GetCountryAndRestirctedServiceId;clsIntlPostage.CalcAllPostageDimensionsXML;IntlRate.ProcessRequest</Source>
			//<Description>Invalid Country Name</Description><HelpFile></HelpFile><HelpContext>1000440</HelpContext></Error></Package></IntlRateResponse>


			xmlreader = new StringReader(data);
			digester.parse(xmlreader);

			if (!StringUtils.isBlank(parsed.getError())) {
				LOGGER.error("Can't process USPS message= "
						+ parsed.getError());
				throw new IntegrationException(parsed.getError());
			}
			if (!StringUtils.isBlank(parsed.getStatusCode())
					&& !parsed.getStatusCode().equals("1")) {
				LOGGER.error("Can't process USPS statusCode="
						+ parsed.getStatusCode() + " message= "
						+ parsed.getError());
				throw new IntegrationException(parsed.getError());
			}

			if (parsed.getOptions() == null || parsed.getOptions().size() == 0) {
				LOGGER.warn("No options returned from USPS");
				throw new IntegrationException(parsed.getError());
			}



/*			String carrier = getShippingMethodDescription(locale);
			// cost is in USD, need to do conversion

			MerchantConfiguration rtdetails = config
					.getMerchantConfiguration(ShippingConstants.MODULE_SHIPPING_DISPLAY_REALTIME_QUOTES);
			int displayQuoteDeliveryTime = ShippingConstants.NO_DISPLAY_RT_QUOTE_TIME;
			if (rtdetails != null) {

				if (!StringUtils.isBlank(rtdetails.getConfigurationValue1())) {// display
																				// or
																				// not
																				// quotes
					try {
						displayQuoteDeliveryTime = Integer.parseInt(rtdetails
								.getConfigurationValue1());

					} catch (Exception e) {
						log.error("Display quote is not an integer value ["
								+ rtdetails.getConfigurationValue1() + "]");
					}
				}
			}

			LabelUtil labelUtil = LabelUtil.getInstance();*/
			// Map serviceMap =
			// com.salesmanager.core.util.ShippingUtil.buildServiceMap("usps",locale);

			@SuppressWarnings("unchecked")
			List<ShippingOption> shippingOptions = parsed.getOptions();

/*			List<ShippingOption> returnOptions = null;

			if (shippingOptions != null && shippingOptions.size() > 0) {

				returnOptions = new ArrayList<ShippingOption>();
				// Map selectedintlservices =
				// (Map)config.getConfiguration("service-global-usps");
				// need to create a Map of LABEL - LABLEL
				// Iterator servicesIterator =
				// selectedintlservices.keySet().iterator();
				// Map services = new HashMap();

				// ResourceBundle bundle = ResourceBundle.getBundle("usps",
				// locale);

				// while(servicesIterator.hasNext()) {
				// String key = (String)servicesIterator.next();
				// String value =
				// bundle.getString("shipping.quote.services.label." + key);
				// services.put(value, key);
				// }

				for(ShippingOption option : shippingOptions) {

					StringBuilder description = new StringBuilder();
					description.append(option.getOptionName());
					//if (displayQuoteDeliveryTime == ShippingConstants.DISPLAY_RT_QUOTE_TIME) {
					if (shippingConfiguration.getShippingDescription()==ShippingDescription.LONG_DESCRIPTION) {
						if (option.getEstimatedNumberOfDays()>0) {
							description.append(" (").append(
									option.getEstimatedNumberOfDays()).append(
									" ").append(
									" d")
									.append(")");
						}
					}
					option.setDescription(description.toString());

					// get currency
					if (!option.getCurrency().equals(store.getCurrency())) {
						option.setOptionPrice(CurrencyUtil.convertToCurrency(
								option.getOptionPrice(), option.getCurrency(),
								store.getCurrency()));
					}

					// if(!services.containsKey(option.getOptionCode())) {
					// if(returnColl==null) {
					// returnColl = new ArrayList();
					// }
					// returnColl.add(option);
					// }
					returnOptions.add(option);
				}

				// if(options.size()==0) {
				// CommonService.logServiceMessage(store.getMerchantId(),
				// " none of the service code returned by UPS [" +
				// selectedintlservices.keySet().toArray(new
				// String[selectedintlservices.size()]) +
				// "] for this shipping is in your selection list");
				// }

			}*/

			return shippingOptions;
			}

		} catch (Exception e1) {
			LOGGER.error("Error in USPS shipping quote ",e1);
			throw new IntegrationException(e1);
		} finally {
			if (xmlreader != null) {
				try {
					xmlreader.close();
				} catch (Exception ignore) {
				}
			}
			if (httpget != null) {
				httpget.releaseConnection();
			}
		}


	}
```

### com.salesmanager.core.business.services.tax.TaxServiceImpl#calculateTax(OrderSummary,Customer,MerchantStore,Language) (sm-core/src/main/java/com/salesmanager/core/business/services/tax/TaxServiceImpl.java:91-299)
```java
	@Override
	public List<TaxItem> calculateTax(OrderSummary orderSummary, Customer customer, MerchantStore store, Language language) throws ServiceException {
		

		if(customer==null) {
			return null;
		}

		List<ShoppingCartItem> items = orderSummary.getProducts();
		
		List<TaxItem> taxLines = new ArrayList<TaxItem>();
		
		if(items==null) {
			return taxLines;
		}
		
		//determine tax calculation basis
		TaxConfiguration taxConfiguration = this.getTaxConfiguration(store);
		if(taxConfiguration==null) {
			taxConfiguration = new TaxConfiguration();
			taxConfiguration.setTaxBasisCalculation(TaxBasisCalculation.SHIPPINGADDRESS);
		}
		
		Country country = customer.getBilling().getCountry();
		Zone zone = customer.getBilling().getZone();
		String stateProvince = customer.getBilling().getState();
		
		TaxBasisCalculation taxBasisCalculation = taxConfiguration.getTaxBasisCalculation();
		if(taxBasisCalculation.name().equals(TaxBasisCalculation.SHIPPINGADDRESS)){
			Delivery shipping = customer.getDelivery();
			if(shipping!=null) {
				country = shipping.getCountry();
				zone = shipping.getZone();
				stateProvince = shipping.getState();
			}
		} else if(taxBasisCalculation.name().equals(TaxBasisCalculation.BILLINGADDRESS)){
			Billing billing = customer.getBilling();
			if(billing!=null) {
				country = billing.getCountry();
				zone = billing.getZone();
				stateProvince = billing.getState();
			}
		} else if(taxBasisCalculation.name().equals(TaxBasisCalculation.STOREADDRESS)){
			country = store.getCountry();
			zone = store.getZone();
			stateProvince = store.getStorestateprovince();
		}
		
		//check other conditions
		//do not collect tax on other provinces of same country
		if(!taxConfiguration.isCollectTaxIfDifferentProvinceOfStoreCountry()) {
			if((zone!=null && store.getZone()!=null) && (zone.getId().longValue() != store.getZone().getId().longValue())) {
				return null;
			}
			if(!StringUtils.isBlank(stateProvince)) {
				if(store.getZone()!=null) {
					if(!store.getZone().getName().equals(stateProvince)) {
						return null;
					}
				}
				else if(!StringUtils.isBlank(store.getStorestateprovince())) {

					if(!store.getStorestateprovince().equals(stateProvince)) {
						return null;
					}
				}
			}
		}
		
		//collect tax in different countries
		if(taxConfiguration.isCollectTaxIfDifferentCountryOfStoreCountry()) {
			//use store country
			country = store.getCountry();
			zone = store.getZone();
			stateProvince = store.getStorestateprovince();
		}
		
		if(zone == null && StringUtils.isBlank(stateProvince)) {
			return null;
		}
		
		Map<Long,TaxClass> taxClasses =  new HashMap<Long,TaxClass>();
			
		//put items in a map by tax class id
		Map<Long,BigDecimal> taxClassAmountMap = new HashMap<Long,BigDecimal>();
		for(ShoppingCartItem item : items) {
				
				BigDecimal itemPrice = item.getItemPrice();
				TaxClass taxClass = item.getProduct().getTaxClass();
				int quantity = item.getQuantity();
				itemPrice = itemPrice.multiply(new BigDecimal(quantity));
				if(taxClass==null) {
					taxClass = taxClassService.getByCode(DEFAULT_TAX_CLASS);
				}
				BigDecimal subTotal = taxClassAmountMap.get(taxClass.getId());
				if(subTotal==null) {
					subTotal = new BigDecimal(0);
					subTotal.setScale(2, RoundingMode.HALF_UP);
				}
					
				subTotal = subTotal.add(itemPrice);
				taxClassAmountMap.put(taxClass.getId(), subTotal);
				taxClasses.put(taxClass.getId(), taxClass);
				
		}
		
		//tax on shipping ?
		//ShippingConfiguration shippingConfiguration = shippingService.getShippingConfiguration(store);	
		
		/** always calculate tax on shipping **/
		//if(shippingConfiguration!=null) {
			//if(shippingConfiguration.isTaxOnShipping()){
				//use default tax class for shipping
				TaxClass defaultTaxClass = taxClassService.getByCode(TaxClass.DEFAULT_TAX_CLASS);
				//taxClasses.put(defaultTaxClass.getId(), defaultTaxClass);
				BigDecimal amnt = taxClassAmountMap.get(defaultTaxClass.getId());
				if(amnt==null) {
					amnt = new BigDecimal(0);
					amnt.setScale(2, RoundingMode.HALF_UP);
				}
				ShippingSummary shippingSummary = orderSummary.getShippingSummary();
				if(shippingSummary!=null && shippingSummary.getShipping()!=null && shippingSummary.getShipping().doubleValue()>0) {
					amnt = amnt.add(shippingSummary.getShipping());
					if(shippingSummary.getHandling()!=null && shippingSummary.getHandling().doubleValue()>0) {
						amnt = amnt.add(shippingSummary.getHandling());
					}
				}
				taxClassAmountMap.put(defaultTaxClass.getId(), amnt);
			//}
		//}
		
		
		List<TaxItem> taxItems = new ArrayList<TaxItem>();
		
		//iterate through the tax class and get appropriate rates
		for(Long taxClassId : taxClassAmountMap.keySet()) {
			
			//get taxRate by tax class
			List<TaxRate> taxRates = null; 
			if(!StringUtils.isBlank(stateProvince)&& zone==null) {
				taxRates = taxRateService.listByCountryStateProvinceAndTaxClass(country, stateProvince, taxClasses.get(taxClassId), store, language);
			} else {
				taxRates = taxRateService.listByCountryZoneAndTaxClass(country, zone, taxClasses.get(taxClassId), store, language);
			}
			
			if(taxRates==null || taxRates.size()==0){
				continue;
			}
			BigDecimal taxedItemValue = null;
			BigDecimal totalTaxedItemValue = new BigDecimal(0);
			totalTaxedItemValue.setScale(2, RoundingMode.HALF_UP);
			BigDecimal beforeTaxeAmount = taxClassAmountMap.get(taxClassId);
			for(TaxRate taxRate : taxRates) {
				
				double taxRateDouble = taxRate.getTaxRate().doubleValue();//5% ... 8% ...
				

				if(taxRate.isPiggyback()) {//(compound)
					if(totalTaxedItemValue.doubleValue()>0) {
						beforeTaxeAmount = totalTaxedItemValue;
					}
				} //else just use nominal taxing (combine)
				
				double value  = (beforeTaxeAmount.doubleValue() * taxRateDouble)/100;
				double roundedValue = new BigDecimal(value).setScale(2, RoundingMode.HALF_UP).doubleValue();
				taxedItemValue = new BigDecimal(roundedValue).setScale(2, RoundingMode.HALF_UP);
				totalTaxedItemValue = beforeTaxeAmount.add(taxedItemValue);
				
				TaxItem taxItem = new TaxItem();
				taxItem.setItemPrice(taxedItemValue);
				taxItem.setLabel(taxRate.getDescriptions().get(0).getName());
				taxItem.setTaxRate(taxRate);
				taxItems.add(taxItem);
				
			}
			
		}
		
		
		
		Map<String,TaxItem> taxItemsMap = new TreeMap<String,TaxItem>();
		//consolidate tax rates of same code
		for(TaxItem taxItem : taxItems) {
			
			TaxRate taxRate = taxItem.getTaxRate();
			if(!taxItemsMap.containsKey(taxRate.getCode())) {
				taxItemsMap.put(taxRate.getCode(), taxItem);
			} 
			
			TaxItem item = taxItemsMap.get(taxRate.getCode());
			BigDecimal amount = item.getItemPrice();
			amount = amount.add(taxItem.getItemPrice());			
			
		}
		
		if(taxItemsMap.size()==0) {
			return null;
		}
			
			
		@SuppressWarnings("rawtypes")
		Collection<TaxItem> values = taxItemsMap.values();
		
		
		@SuppressWarnings("unchecked")
		List<TaxItem> list = new ArrayList<TaxItem>(values);
		return list;

	}
```

### com.salesmanager.shop.mapper.inventory.PersistableInventoryMapper#merge(PersistableInventory,ProductAvailability,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/inventory/PersistableInventoryMapper.java:60-201)
```java
	@Override
	public ProductAvailability merge(PersistableInventory source, ProductAvailability destination, MerchantStore store,
			Language language) {
		Validate.notNull(destination, "Product availability cannot be null");

		try {
			Product product = null;
			if(source.getProductId()!= null && source.getProductId().longValue() > 0) {
				product = productService.findOne(source.getProductId().longValue(), store);
				if(product == null) {
					throw new ResourceNotFoundException("Product with id [" + source.getProductId() + "] not found for store [" + store.getCode() + "]");
				}
				destination.setProduct(product);
			}
			
			/**
			 * Merging rules
			 * 
			 * Create vs update
			 * - existing product availability 
			 *   match product id, instance id, merchant id and region then set exiting id
			 * 
			 */
			Set<ProductAvailability> existingAvailability = product.getAvailabilities();
			ProductAvailability existing = null;
			//determine product availability to be used
			if(source.getId() != null && source.getId() >0) {
				existing = destination;
			} else {
				existing = existingAvailability.stream()
						.filter(a -> 
						(
								source.getProductId() != null && (a.getProduct().getId().longValue() == source.getProductId().longValue())
								&&
								a.getMerchantStore().getId() == store.getId()
								&&
								(source.getVariant() == null && a.getProductVariant() == null) || (a.getProductVariant() != null && source.getVariant()!= null && a.getProductVariant().getId().longValue() == source.getVariant().longValue())
								&&
								(source.getRegionVariant() == null && a.getRegionVariant() == null) || (a.getRegionVariant() != null && source.getRegionVariant() != null &&  a.getRegionVariant().equals(source.getRegionVariant()))
						)).findAny().orElse(null);
			}
			if(existing != null) {
				if(existing.getMerchantStore().getId() != store.getId()) {
					throw new ResourceNotFoundException("Product Inventory with id [" + source.getId() + "] not found for store [" + store.getCode() + "]");
				}
				destination = existing;
			}

			destination.setProductQuantity(source.getQuantity());
			destination.setProductQuantityOrderMin(source.getProductQuantityOrderMax());
			destination.setProductQuantityOrderMax(source.getProductQuantityOrderMin());
			destination.setAvailable(source.isAvailable());
			destination.setOwner(source.getOwner());

			String region = getRegion(source);
			destination.setRegion(region);

			destination.setRegionVariant(source.getRegionVariant());
			if (StringUtils.isNotBlank(source.getDateAvailable())) {
				destination.setProductDateAvailable(DateUtil.getDate(source.getDateAvailable()));
			}

			if (source.getVariant() != null && source.getVariant() .longValue()> 0) {
				Optional<ProductVariant> instance = productVariantService.getById(source.getVariant(), store);
				if(instance.get() == null) {
					throw new ResourceNotFoundException("productVariant with id [" + source.getVariant() + "] not found for store [" + store.getCode() + "]");
				}
				destination.setSku(instance.get().getSku());
				destination.setProductVariant(instance.get());
			}
			
			//merge with existing or replace
			List<ProductPrice> prices = new ArrayList<ProductPrice>();
			for (PersistableProductPrice priceEntity : source.getPrices()) {

				ProductPrice price = null;

				/**
				if (isPositive(priceEntity.getId())) {
					price = new ProductPrice();
					price.setId(priceEntity.getId());
				}
				**/
				
				

				if (destination.getPrices() != null) {
					for (ProductPrice pp : destination.getPrices()) {
						if (isPositive(priceEntity.getId()) && priceEntity.getId().longValue() == pp.getId().longValue()) {
							price = pp;
							prices.add(pp);
						} else if (pp.isDefaultPrice() && priceEntity.isDefaultPrice()) {
							if(price == null) {
								price = pp;
							}
							else {
								prices.add(pp);
							}
						} else {
							prices.add(pp);
						}
						
					}
				}
				
				if(price == null) {
					price = new ProductPrice();
				}
				
				prices.add(price);

				price.setProductAvailability(destination);
				price.setDefaultPrice(priceEntity.isDefaultPrice());
				price.setProductPriceAmount(priceEntity.getPrice());
				price.setDefaultPrice(priceEntity.isDefaultPrice());
				price.setCode(priceEntity.getCode());
				price.setProductPriceSpecialAmount(priceEntity.getDiscountedPrice());

				if (Objects.nonNull(priceEntity.getDiscountStartDate())) {
					Date startDate = DateUtil.getDate(priceEntity.getDiscountStartDate());
					price.setProductPriceSpecialStartDate(startDate);
				}
				if (Objects.nonNull(priceEntity.getDiscountEndDate())) {
					Date endDate = DateUtil.getDate(priceEntity.getDiscountEndDate());
					price.setProductPriceSpecialEndDate(endDate);
				}

				Set<ProductPriceDescription> descs = getProductPriceDescriptions(price, priceEntity.getDescriptions());
				price.setDescriptions(descs);

				destination.setPrices(new HashSet<ProductPrice>(prices));
			}

			return destination;
			
		} catch (ResourceNotFoundException rne) {
			throw new ConversionRuntimeException(rne.getErrorCode(), rne.getErrorMessage(), rne);
		} catch (Exception e) {
			throw new ConversionRuntimeException(e);
		}

	}
```

### com.salesmanager.shop.populator.catalog.PersistableCategoryPopulator#populate(PersistableCategory,Category,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/PersistableCategoryPopulator.java:47-155)
```java
	@Override
	public Category populate(PersistableCategory source, Category target,
			MerchantStore store, Language language)
			throws ConversionException {

		try {

		Validate.notNull(target, "Category target cannot be null");


/*		Validate.notNull(categoryService, "Requires to set CategoryService");
		Validate.notNull(languageService, "Requires to set LanguageService");*/

		target.setMerchantStore(store);
		target.setCode(source.getCode());
		target.setSortOrder(source.getSortOrder());
		target.setVisible(source.isVisible());
		target.setFeatured(source.isFeatured());

		//children
		if(!CollectionUtils.isEmpty(source.getChildren())) {
		  //no modifications to children category
		} else {
		  target.getCategories().clear();
		}

		//get parent

		if(source.getParent()==null || (StringUtils.isBlank(source.getParent().getCode())) || source.getParent().getId()==null) {
			target.setParent(null);
			target.setDepth(0);
			target.setLineage(new StringBuilder().append("/").append(source.getId()).append("/").toString());
		} else {
			Category parent = null;
			if(!StringUtils.isBlank(source.getParent().getCode())) {
				 parent = categoryService.getByCode(store.getCode(), source.getParent().getCode());
			} else if(source.getParent().getId()!=null) {
				 parent = categoryService.getById(source.getParent().getId(), store.getId());
			} else {
				throw new ConversionException("Category parent needs at least an id or a code for reference");
			}
			if(parent !=null && parent.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
				throw new ConversionException("Store id does not belong to specified parent id");
			}

			if(parent!=null) {
				target.setParent(parent);

				String lineage = parent.getLineage();
				int depth = parent.getDepth();

				target.setDepth(depth+1);
				target.setLineage(new StringBuilder().append(lineage).append(target.getId()).append("/").toString());
			}

		}


		if(!CollectionUtils.isEmpty(source.getChildren())) {

			for(PersistableCategory cat : source.getChildren()) {

				Category persistCategory = this.populate(cat, new Category(), store, language);
				target.getCategories().add(persistCategory);

			}

		}


		if(!CollectionUtils.isEmpty(source.getDescriptions())) {
			Set<com.salesmanager.core.model.catalog.category.CategoryDescription> descriptions = new HashSet<com.salesmanager.core.model.catalog.category.CategoryDescription>();
			if(CollectionUtils.isNotEmpty(target.getDescriptions())) {
    			for(com.salesmanager.core.model.catalog.category.CategoryDescription description : target.getDescriptions()) {
    			    for(CategoryDescription d : source.getDescriptions()) {
    			        if(StringUtils.isBlank(d.getLanguage())) {
    			          throw new ConversionException("Source category description has no language");
    			        }
    			        if(d.getLanguage().equals(description.getLanguage().getCode())) {
            				description.setCategory(target);
            				description = buildDescription(d, description);
            				descriptions.add(description);
    			        }
    			    }
    			}

			} else {
			  for(CategoryDescription d : source.getDescriptions()) {
                com.salesmanager.core.model.catalog.category.CategoryDescription t = new com.salesmanager.core.model.catalog.category.CategoryDescription();

			    this.buildDescription(d, t);
			    t.setCategory(target);
			    descriptions.add(t);

			  }

			}
			target.setDescriptions(descriptions);
		}


		return target;


		} catch(Exception e) {
			throw new ConversionException(e);
		}

	}
```

### com.salesmanager.shop.populator.order.PersistableOrderApiPopulator#populate(PersistableOrder,Order,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/order/PersistableOrderApiPopulator.java:58-162)
```java
	@Override
	public Order populate(PersistableOrder source, Order target, MerchantStore store, Language language)
			throws ConversionException {
		

/*		Validate.notNull(currencyService,"currencyService must be set");
		Validate.notNull(customerService,"customerService must be set");
		Validate.notNull(shoppingCartService,"shoppingCartService must be set");
		Validate.notNull(productService,"productService must be set");
		Validate.notNull(productAttributeService,"productAttributeService must be set");
		Validate.notNull(digitalProductService,"digitalProductService must be set");*/
		Validate.notNull(source.getPayment(),"Payment cannot be null");
		
		try {
			
			if(target == null) {
				target = new Order();
			}
		
			//target.setLocale(LocaleUtils.getLocale(store));

			target.setLocale(LocaleUtils.getLocale(store));
			
			
			Currency currency = null;
			try {
				currency = currencyService.getByCode(source.getCurrency());
			} catch(Exception e) {
				throw new ConversionException("Currency not found for code " + source.getCurrency());
			}
			
			if(currency==null) {
				throw new ConversionException("Currency not found for code " + source.getCurrency());
			}
			
			//Customer
			Customer customer = null;
			if(source.getCustomerId() != null && source.getCustomerId().longValue() >0) {
			  Long customerId = source.getCustomerId();
			  customer = customerService.getById(customerId);

			  if(customer == null) {
				throw new ConversionException("Curstomer with id " + source.getCustomerId() + " does not exist");
			  }
			  target.setCustomerId(customerId);
			
			} else {
			  if(source instanceof PersistableAnonymousOrder) {
			    PersistableCustomer persistableCustomer = ((PersistableAnonymousOrder)source).getCustomer();
			    customer = new Customer();
			    customer = customerPopulator.populate(persistableCustomer, customer, store, language);
			  } else {
			    throw new ConversionException("Curstomer details or id not set in request");
			  } 
			}
			
			
			target.setCustomerEmailAddress(customer.getEmailAddress());
			
			Delivery delivery = customer.getDelivery();
			target.setDelivery(delivery);
			
			Billing billing = customer.getBilling();
			target.setBilling(billing);
			
			if(source.getAttributes() != null && source.getAttributes().size() > 0) {
				Set<OrderAttribute> attrs = new HashSet<OrderAttribute>();
				for(com.salesmanager.shop.model.order.OrderAttribute attribute : source.getAttributes()) {
					OrderAttribute attr = new OrderAttribute();
					attr.setKey(attribute.getKey());
					attr.setValue(attribute.getValue());
					attr.setOrder(target);
					attrs.add(attr);
				}
				target.setOrderAttributes(attrs);
			}

			target.setDatePurchased(new Date());
			target.setCurrency(currency);
			target.setCurrencyValue(new BigDecimal(0));
			target.setMerchant(store);
			target.setChannel(OrderChannel.API);
			//need this
			target.setStatus(OrderStatus.ORDERED);
			target.setPaymentModuleCode(source.getPayment().getPaymentModule());
			target.setPaymentType(PaymentType.valueOf(source.getPayment().getPaymentType()));
			
			target.setCustomerAgreement(source.isCustomerAgreement());
			target.setConfirmedAddress(true);//force this to true, cannot perform this activity from the API

			
			if(!StringUtils.isBlank(source.getComments())) {
				OrderStatusHistory statusHistory = new OrderStatusHistory();
				statusHistory.setStatus(null);
				statusHistory.setOrder(target);
				statusHistory.setComments(source.getComments());
				target.getOrderHistory().add(statusHistory);
			}
			
			return target;
		
		} catch(Exception e) {
			throw new ConversionException(e);
		}
	}
```

### com.salesmanager.shop.store.controller.shoppingCart.facade.ShoppingCartFacadeImpl#createCartItems(ShoppingCart,List,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:346-430)
```java
	private List<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> createCartItems(ShoppingCart cartModel,
			List<PersistableShoppingCartItem> shoppingCartItems, MerchantStore store) throws Exception {

		List<String> productSkus = shoppingCartItems.stream().map(s -> s.getProduct()).collect(Collectors.toList());

		List<Product> products = productSkus.stream().map(p -> this.fetchProduct(p, store, store.getDefaultLanguage()))
				.collect(Collectors.toList());

		if (products == null || products.size() != shoppingCartItems.size()) {
			LOG.warn("----------------------- Items with in id-list " + productSkus + " does not exist");
			throw new ResourceNotFoundException("Item with skus " + productSkus + " does not exist");
		}

		List<Product> wrongStoreProducts = products.stream().filter(p -> p.getMerchantStore().getId() != store.getId())
				.collect(Collectors.toList());
		if (wrongStoreProducts.size() > 0) {
			throw new ResourceNotFoundException("One or more of the items with id's "
					+ wrongStoreProducts.stream().map(s -> Long.valueOf(s.getId())).collect(Collectors.toList())
					+ " does not belong to merchant " + store.getId());
		}

		List<com.salesmanager.core.model.shoppingcart.ShoppingCartItem> items = new ArrayList<>();

		for (Product p : products) {
			com.salesmanager.core.model.shoppingcart.ShoppingCartItem item = shoppingCartService
					.populateShoppingCartItem(p, store);
			Optional<PersistableShoppingCartItem> oShoppingCartItem = shoppingCartItems.stream()
					.filter(i -> i.getProduct().equals(p.getSku())).findFirst();
			if (!oShoppingCartItem.isPresent()) {
				// Should never happen if not something is updated in realtime or user has item
				// in local storage and add it long time after to cart!
				LOG.warn("Missing shoppingCartItem for product " + p.getSku() + " ( " + p.getId() + " )");
				continue;
			}
			PersistableShoppingCartItem shoppingCartItem = oShoppingCartItem.get();
			item.setQuantity(shoppingCartItem.getQuantity());
			item.setShoppingCart(cartModel);

			/**
			 * Check if product is available Check if product quantity is 0 Check if date
			 * available <= now
			 */
			if (shoppingCartItem.getQuantity() > 0 && !p.isAvailable()) {
				throw new Exception("Item with id " + p.getId() + " is not available");
			}

			Set<ProductAvailability> availabilities = p.getAvailabilities();
			if (availabilities == null) {
				throw new Exception("Item with id " + p.getId() + " is not properly configured");
			}

			for (ProductAvailability availability : availabilities) {
				if (shoppingCartItem.getQuantity() > 0 && availability.getProductQuantity() == null || availability.getProductQuantity().intValue() == 0) {
					throw new Exception("Item with id " + p.getId() + " is not available");
				}
			}

			if (!DateUtil.dateBeforeEqualsDate(p.getDateAvailable(), new Date())) {
				throw new Exception("Item with id " + p.getId() + " is not available");
			}
			// end qty & availablility checks

			// set attributes
			List<com.salesmanager.shop.model.catalog.product.attribute.ProductAttribute> attributes = shoppingCartItem
					.getAttributes();
			if (!CollectionUtils.isEmpty(attributes)) {
				for (com.salesmanager.shop.model.catalog.product.attribute.ProductAttribute attribute : attributes) {

					ProductAttribute productAttribute = productAttributeService.getById(attribute.getId());

					if (productAttribute != null
							&& productAttribute.getProduct().getId().longValue() == p.getId().longValue()) {

						com.salesmanager.core.model.shoppingcart.ShoppingCartAttributeItem attributeItem = new com.salesmanager.core.model.shoppingcart.ShoppingCartAttributeItem(
								item, productAttribute);

						item.addAttributes(attributeItem);
					}
				}
			}
			items.add(item);
		}

		return items;
	}
```

### com.salesmanager.shop.mapper.inventory.PersistableProductPriceMapper#merge(PersistableProductPrice,ProductPrice,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/inventory/PersistableProductPriceMapper.java:49-150)
```java
	@Override
	public ProductPrice merge(PersistableProductPrice source, ProductPrice destination, MerchantStore store,
			Language language) {

		Validate.notNull(source, "PersistableProductPrice cannot be null");
		Validate.notNull(source.getSku(), "Product sku cannot be null");

		try {
			if (destination == null) {
				destination = new ProductPrice();
			}
			
			destination.setId(source.getId());

			/**
			 * Get product availability and verify the existing br-pa-1.0.0
			 * 
			 * Cannot have multiple default price for the same product availability Default
			 * price can be edited but cannot create new default price
			 */

			ProductAvailability availability = null;

			if (isPositive(source.getProductAvailabilityId())) {
				Optional<ProductAvailability> avail = productAvailabilityService
						.getById(source.getProductAvailabilityId(), store);
				if (avail.isEmpty()) {
					throw new ConversionRuntimeException(
							"Product availability with id [" + source.getProductAvailabilityId() + "] was not found");
				}
				availability = avail.get();

			} else {

				// get an existing product availability
				List<ProductAvailability> existing = productAvailabilityService.getBySku(source.getSku(), store);

				if (!CollectionUtils.isEmpty(existing)) {
					// find default availability
					Optional<ProductAvailability> avail = existing.stream()
							.filter(a -> a.getRegion() != null && a.getRegion().equals(Constants.ALL_REGIONS))
							.findAny();
					if (avail.isPresent()) {
						availability = avail.get();

						// if default price exist for sku exit
						if (source.isDefaultPrice()) {
							Optional<ProductPrice> defaultPrice = availability.getPrices().stream()
									.filter(p -> p.isDefaultPrice()).findAny();
							if (defaultPrice.isPresent()) {
								//throw new ConversionRuntimeException(
								//		"Default Price already exist for product with sku [" + source.getSku() + "]");
								destination = defaultPrice.get();
							}
						}
					}
				}

			}

			if (availability == null) {

				com.salesmanager.core.model.catalog.product.Product product = productService.getBySku(source.getSku(),
						store, language);
				if (product == null) {
					throw new ConversionRuntimeException("Product with sku [" + source.getSku()
							+ "] not found for MerchantStore [" + store.getCode() + "]");
				}

				availability = new ProductAvailability();
				availability.setProduct(product);
				availability.setRegion(Constants.ALL_REGIONS);
			}

			destination.setProductAvailability(availability);
			destination.setDefaultPrice(source.isDefaultPrice());
			destination.setProductPriceAmount(source.getPrice());
			destination.setCode(source.getCode());
			destination.setProductPriceSpecialAmount(source.getDiscountedPrice());
			if (source.getDiscountStartDate() != null) {
				Date startDate = DateUtil.getDate(source.getDiscountStartDate());

				destination.setProductPriceSpecialStartDate(startDate);
			}
			if (source.getDiscountEndDate() != null) {
				Date endDate = DateUtil.getDate(source.getDiscountEndDate());

				destination.setProductPriceSpecialEndDate(endDate);
			}
			availability.getPrices().add(destination);
			destination.setProductAvailability(availability);
			destination.setDescriptions(this.getProductPriceDescriptions(destination, source.getDescriptions(), store));

			
			destination.setDefaultPrice(source.isDefaultPrice());

		} catch (Exception e) {

			throw new ConversionRuntimeException(e);
		}
		return destination;
	}
```

### com.salesmanager.shop.store.controller.shoppingCart.facade.ShoppingCartFacadeImpl#createCartItem(ShoppingCart,PersistableShoppingCartItem,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:254-343)
```java
	private com.salesmanager.core.model.shoppingcart.ShoppingCartItem createCartItem(ShoppingCart cartModel,
			PersistableShoppingCartItem shoppingCartItem, MerchantStore store) throws Exception {

		// USE Product sku
		Product product = null;

		product = productService.getBySku(shoppingCartItem.getProduct(), store, store.getDefaultLanguage());// todo use
																											// language
																											// from api
																											// request
		if (product == null) {
			throw new ResourceNotFoundException(
					"Product with sku " + shoppingCartItem.getProduct() + " does not exist");
		}

		if (product.getMerchantStore().getId().intValue() != store.getId().intValue()) {
			throw new ResourceNotFoundException(
					"Item with id " + shoppingCartItem.getProduct() + " does not belong to merchant " + store.getId());
		}

		if (!product.isAvailable()) {
			throw new Exception("Product with sku " + product.getSku() + " is not available");
		}

		if (!DateUtil.dateBeforeEqualsDate(product.getDateAvailable(), new Date())) {
			throw new Exception("Item with sku " + product.getSku() + " is not available");
		}

		Set<ProductAvailability> availabilities = product.getAvailabilities();

		ProductVariant instance = null;
		if (CollectionUtils.isNotEmpty(product.getVariants())) {
			instance = product.getVariants().iterator().next();
			Set<ProductAvailability> instanceAvailabilities = instance.getAvailabilities();
			if(!CollectionUtils.isEmpty(instanceAvailabilities)) {
				availabilities = instanceAvailabilities;
			}
			
		}

		if (CollectionUtils.isEmpty(availabilities)) {
			throw new Exception(
					"Item with id " + product.getId() + " is not properly configured. It contains no inventory");
		}

		//todo filter sku and store
		for (ProductAvailability availability : availabilities) {
			if (availability.getProductQuantity() == null || availability.getProductQuantity().intValue() == 0) {
				throw new Exception("Product with id " + product.getId() + " is not available");
			}
		}

		/**
		 * Check if product quantity is 0 Check if product is available Check if date
		 * available <= now
		 */

		// use a mapper
		com.salesmanager.core.model.shoppingcart.ShoppingCartItem item = shoppingCartService
				.populateShoppingCartItem(product, store);

		item.setQuantity(shoppingCartItem.getQuantity());
		item.setShoppingCart(cartModel);
		item.setSku(product.getSku());

		if (instance != null) {
			item.setVariant(instance.getId());
		}

		// set attributes
		List<com.salesmanager.shop.model.catalog.product.attribute.ProductAttribute> attributes = shoppingCartItem
				.getAttributes();
		if (!CollectionUtils.isEmpty(attributes)) {
			for (com.salesmanager.shop.model.catalog.product.attribute.ProductAttribute attribute : attributes) {

				ProductAttribute productAttribute = productAttributeService.getById(attribute.getId());

				if (productAttribute != null
						&& productAttribute.getProduct().getId().longValue() == product.getId().longValue()) {

					com.salesmanager.core.model.shoppingcart.ShoppingCartAttributeItem attributeItem = new com.salesmanager.core.model.shoppingcart.ShoppingCartAttributeItem(
							item, productAttribute);

					item.addAttributes(attributeItem);
				}
			}
		}

		return item;
	}
```

### com.salesmanager.shop.mapper.catalog.product.ReadableProductVariantMapper#merge(ProductVariant,ReadableProductVariant,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/ReadableProductVariantMapper.java:53-103)
```java
	@Override
	public ReadableProductVariant merge(ProductVariant source, ReadableProductVariant destination,
			MerchantStore store, Language language) {
		
		Validate.notNull(source, "Product instance cannot be null");
		Validate.notNull(source.getProduct(), "Product cannot be null");
		
		if(destination == null) {
			destination = new ReadableProductVariant();
		}
		
		destination.setSortOrder(source.getSortOrder() != null ? source.getSortOrder().intValue():0);
		destination.setAvailable(source.isAvailable());
		destination.setDateAvailable(DateUtil.formatDate(source.getDateAvailable()));
		destination.setId(source.getId());
		destination.setDefaultSelection(source.isDefaultSelection());
		destination.setProductId(source.getProduct().getId());
		destination.setSku(source.getSku());
		destination.setSortOrder(source.getSortOrder());
		destination.setCode(source.getCode());
		
		//get product
		Product baseProduct = source.getProduct();
		if(baseProduct == null) {
			throw new ResourceNotFoundException("Product instances do not include the parent product [" + destination.getSku() + "]");
		}
		
		destination.setProductShipeable(baseProduct.isProductShipeable());
		
		//destination.setStore(null);
		destination.setStore(store.getCode());
		destination.setVariation(readableProductVariationMapper.convert(source.getVariation(), store, language));
		if(source.getVariationValue() != null) {
			destination.setVariationValue(readableProductVariationMapper.convert(source.getVariationValue(), store, language));
		}

		if(source.getProductVariantGroup() != null) {
			Set<String> nameSet = new HashSet<>();
			List<ReadableImage> instanceImages = source.getProductVariantGroup().getImages().stream().map(i -> this.image(i, store, language))
					.filter(e -> nameSet.add(e.getImageUrl()))
					.collect(Collectors.toList());
			destination.setImages(instanceImages);
		}
		
		if(!CollectionUtils.isEmpty(source.getAvailabilities())) {
			List<ReadableInventory> inventories = source.getAvailabilities().stream().map(i -> readableInventoryMapper.convert(i, store, language)).collect(Collectors.toList());
			destination.setInventory(inventories);
		}
		
		return destination;
	}
```

### com.salesmanager.shop.populator.catalog.PersistableProductReviewPopulator#populate(PersistableProductReview,ProductReview,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/PersistableProductReviewPopulator.java:49-116)
```java
	@Override
	public ProductReview populate(PersistableProductReview source,
			ProductReview target, MerchantStore store, Language language)
			throws ConversionException {
		
		
		Validate.notNull(customerService,"customerService cannot be null");
		Validate.notNull(productService,"productService cannot be null");
		Validate.notNull(languageService,"languageService cannot be null");
		Validate.notNull(source.getRating(),"Rating cannot bot be null");
		
		try {
			
			if(target==null) {
				target = new ProductReview();
			}
			
			Customer customer = customerService.getById(source.getCustomerId());
			
			//check if customer belongs to store
			if(customer ==null || customer.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
				throw new ConversionException("Invalid customer id for the given store");
			}
			
			if(source.getDate() == null) {
				String date = DateUtil.formatDate(new Date());
				source.setDate(date);
			}
			target.setReviewDate(DateUtil.getDate(source.getDate()));
			target.setCustomer(customer);
			target.setReviewRating(source.getRating());
			
			Product product = productService.getById(source.getProductId());
			
			//check if product belongs to store
			if(product ==null || product.getMerchantStore().getId().intValue()!=store.getId().intValue()) {
				throw new ConversionException("Invalid product id for the given store");
			}
			
			target.setProduct(product);
			
			Language lang = languageService.getByCode(language.getCode());
			if(lang ==null) {
				throw new ConversionException("Invalid language code, use iso codes (en, fr ...)");
			}
			
			ProductReviewDescription description = new ProductReviewDescription();
			description.setDescription(source.getDescription());
			description.setLanguage(lang);
			description.setName("-");
			description.setProductReview(target);
			
			Set<ProductReviewDescription> descriptions = new HashSet<ProductReviewDescription>();
			descriptions.add(description);
			
			target.setDescriptions(descriptions);
			
			

			
			
			return target;
			
		} catch (Exception e) {
			throw new ConversionException("Cannot populate ProductReview", e);
		}
		
	}
```

### com.salesmanager.shop.populator.user.PersistableUserPopulator#populate(PersistableUser,User,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/populator/user/PersistableUserPopulator.java:44-103)
```java
  @Override
  public User populate(PersistableUser source, User target, MerchantStore store, Language language)
      throws ConversionException {
    Validate.notNull(source, "PersistableUser cannot be null");
    Validate.notNull(store, "MerchantStore cannot be null");

    if (target == null) {
      target = new User();
    }

    target.setFirstName(source.getFirstName());
    target.setLastName(source.getLastName());
    target.setAdminEmail(source.getEmailAddress());
    target.setAdminName(source.getUserName());
    if(!StringUtils.isBlank(source.getPassword())) {
      target.setAdminPassword(passwordEncoder.encode(source.getPassword()));
    }
    
    if(!StringUtils.isBlank(source.getStore())) {
        try {
			MerchantStore userStore = merchantStoreService.getByCode(source.getStore());
			target.setMerchantStore(userStore);
		} catch (ServiceException e) {
			throw new ConversionException("Error while reading MerchantStore store [" + source.getStore() + "]",e);
		}
    } else {
    	target.setMerchantStore(store);
    }
    
    
    target.setActive(source.isActive());
    
    Language lang = null;
    try {
      lang = languageService.getByCode(source.getDefaultLanguage());
    } catch(Exception e) {
      throw new ConversionException("Cannot get language [" + source.getDefaultLanguage() + "]",e);
    }

    // set default language
    target.setDefaultLanguage(lang);

    List<Group> userGroups = new ArrayList<Group>();
    List<String> names = new ArrayList<String>();
    for (PersistableGroup group : source.getGroups()) {
      names.add(group.getName());
    }
    try {
      List<Group> groups = groupService.listGroupByNames(names);
      for(Group g: groups) {
        userGroups.add(g);
      }
    } catch (Exception e1) {
      throw new ConversionException("Error while getting user groups",e1);
    }
    
    target.setGroups(userGroups);

    return target;
  }
```

### com.salesmanager.shop.utils.EmailTemplatesUtils#sendRegistrationEmail(PersistableCustomer,MerchantStore,Locale,String) (sm-shop/src/main/java/com/salesmanager/shop/utils/EmailTemplatesUtils.java:268-308)
```java
	@Async
	public void sendRegistrationEmail(
		PersistableCustomer customer, MerchantStore merchantStore,
			Locale customerLocale, String contextPath) {
		   /** issue with putting that elsewhere **/ 
	       LOGGER.info( "Sending welcome email to customer" );
	       try {

	           Map<String, String> templateTokens = emailUtils.createEmailObjectsMap(contextPath, merchantStore, messages, customerLocale);
	           templateTokens.put(EmailConstants.LABEL_HI, messages.getMessage("label.generic.hi", customerLocale));
	           templateTokens.put(EmailConstants.EMAIL_CUSTOMER_FIRSTNAME, customer.getBilling().getFirstName());
	           templateTokens.put(EmailConstants.EMAIL_CUSTOMER_LASTNAME, customer.getBilling().getLastName());
	           String[] greetingMessage = {merchantStore.getStorename(),filePathUtils.buildCustomerUri(merchantStore,contextPath),merchantStore.getStoreEmailAddress()};
	           templateTokens.put(EmailConstants.EMAIL_CUSTOMER_GREETING, messages.getMessage("email.customer.greeting", greetingMessage, customerLocale));
	           templateTokens.put(EmailConstants.EMAIL_USERNAME_LABEL, messages.getMessage("label.generic.username",customerLocale));
	           templateTokens.put(EmailConstants.EMAIL_PASSWORD_LABEL, messages.getMessage("label.generic.password",customerLocale));
	           templateTokens.put(EmailConstants.CUSTOMER_ACCESS_LABEL, messages.getMessage("label.customer.accessportal",customerLocale));
	           templateTokens.put(EmailConstants.ACCESS_NOW_LABEL, messages.getMessage("label.customer.accessnow",customerLocale));
	           templateTokens.put(EmailConstants.EMAIL_USER_NAME, customer.getUserName());
	           templateTokens.put(EmailConstants.EMAIL_CUSTOMER_PASSWORD, customer.getPassword());

	           //shop url
	           String customerUrl = filePathUtils.buildStoreUri(merchantStore, contextPath);
	           templateTokens.put(EmailConstants.CUSTOMER_ACCESS_URL, customerUrl);

	           Email email = new Email();
	           email.setFrom(merchantStore.getStorename());
	           email.setFromEmail(merchantStore.getStoreEmailAddress());
	           email.setSubject(messages.getMessage("email.newuser.title",customerLocale));
	           email.setTo(customer.getEmailAddress());
	           email.setTemplateName(EmailConstants.EMAIL_CUSTOMER_TPL);
	           email.setTemplateTokens(templateTokens);

	           LOGGER.debug( "Sending email to {} on their  registered email id {} ",customer.getBilling().getFirstName(),customer.getEmailAddress() );
	           emailService.sendHtmlEmail(merchantStore, email);

	       } catch (Exception e) {
	           LOGGER.error("Error occured while sending welcome email ",e);
	       }
		
	}
```

### com.salesmanager.core.business.services.catalog.category.CategoryServiceImpl#addChild(Category,Category) (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/category/CategoryServiceImpl.java:298-348)
```java
	@Override
	public void addChild(Category parent, Category child) throws ServiceException {

		if (child == null || child.getMerchantStore() == null) {
			throw new ServiceException("Child category and merchant store should not be null");
		}

		try {

			if (parent == null) {

				// assign to root
				child.setParent(null);
				child.setDepth(0);
				// child.setLineage(new
				// StringBuilder().append("/").append(child.getId()).append("/").toString());
				child.setLineage(new StringBuilder().append("/").append(child.getId()).append("/").toString());

			} else {

				Category p = getById(parent.getId(), parent.getMerchantStore().getId());// parent

				String lineage = p.getLineage();
				int depth = p.getDepth();

				child.setParent(p);
				child.setDepth(depth + 1);
				child.setLineage(new StringBuilder().append(lineage).append(Constants.SLASH).append(child.getId())
						.append(Constants.SLASH).toString());

			}

			update(child);
			StringBuilder childLineage = new StringBuilder();
			childLineage.append(child.getLineage()).append(child.getId()).append("/");
			List<Category> subCategories = getListByLineage(child.getMerchantStore(), childLineage.toString());

			// ajust all sub categories lineages
			if (subCategories != null && subCategories.size() > 0) {
				for (Category subCategory : subCategories) {
					if (!child.getId().equals(subCategory.getId())) {
						addChild(child, subCategory);
					}
				}

			}
		} catch (Exception e) {
			throw new ServiceException(e);
		}

	}
```

### com.salesmanager.shop.utils.EmailTemplatesUtils#sendOrderDownloadEmail(Customer,Order,MerchantStore,Locale,String) (sm-shop/src/main/java/com/salesmanager/shop/utils/EmailTemplatesUtils.java:414-452)
```java
	@Async
	public void sendOrderDownloadEmail(
			Customer customer, Order order, MerchantStore merchantStore,
			Locale customerLocale, String contextPath) {
		   /** issue with putting that elsewhere **/ 
	       LOGGER.info( "Sending download email to customer" );
	       try {

	           Map<String, String> templateTokens = emailUtils.createEmailObjectsMap(contextPath, merchantStore, messages, customerLocale);
	           templateTokens.put(EmailConstants.LABEL_HI, messages.getMessage("label.generic.hi", customerLocale));
	           templateTokens.put(EmailConstants.EMAIL_CUSTOMER_FIRSTNAME, customer.getBilling().getFirstName());
	           templateTokens.put(EmailConstants.EMAIL_CUSTOMER_LASTNAME, customer.getBilling().getLastName());
	           String[] downloadMessage = {String.valueOf(ApplicationConstants.MAX_DOWNLOAD_DAYS), String.valueOf(order.getId()), filePathUtils.buildCustomerUri(merchantStore, contextPath), merchantStore.getStoreEmailAddress()};
	           templateTokens.put(EmailConstants.EMAIL_ORDER_DOWNLOAD, messages.getMessage("email.order.download.text", downloadMessage, customerLocale));
	           templateTokens.put(EmailConstants.CUSTOMER_ACCESS_LABEL, messages.getMessage("label.customer.accessportal",customerLocale));
	           templateTokens.put(EmailConstants.ACCESS_NOW_LABEL, messages.getMessage("label.customer.accessnow",customerLocale));

	           //shop url
	           String customerUrl = filePathUtils.buildStoreUri(merchantStore, contextPath);
	           templateTokens.put(EmailConstants.CUSTOMER_ACCESS_URL, customerUrl);

	           String[] orderInfo = {String.valueOf(order.getId())};
	           
	           Email email = new Email();
	           email.setFrom(merchantStore.getStorename());
	           email.setFromEmail(merchantStore.getStoreEmailAddress());
	           email.setSubject(messages.getMessage("email.order.download.title", orderInfo, customerLocale));
	           email.setTo(customer.getEmailAddress());
	           email.setTemplateName(EmailConstants.EMAIL_ORDER_DOWNLOAD_TPL);
	           email.setTemplateTokens(templateTokens);

	           LOGGER.debug( "Sending email to {} with download info",customer.getEmailAddress() );
	           emailService.sendHtmlEmail(merchantStore, email);

	       } catch (Exception e) {
	           LOGGER.error("Error occured while sending order download email ",e);
	       }
		
	}
```

### com.salesmanager.shop.mapper.catalog.ReadableProductAttributeMapper#merge(ProductAttribute,ReadableProductAttributeEntity,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableProductAttributeMapper.java:36-77)
```java
	@Override
	public ReadableProductAttributeEntity merge(ProductAttribute source, ReadableProductAttributeEntity destination,
												MerchantStore store, Language language) {

		ReadableProductAttributeEntity attr = new ReadableProductAttributeEntity();
		if(destination !=null) {
			attr = destination;
		}
		try {
			attr.setId(source.getId());//attribute of the option
	
			if(source.getProductAttributePrice()!=null && source.getProductAttributePrice().doubleValue()>0) {
				String formatedPrice;
				formatedPrice = pricingService.getDisplayAmount(source.getProductAttributePrice(), store);
				attr.setProductAttributePrice(formatedPrice);
				attr.setProductAttributeUnformattedPrice(pricingService.getStringAmount(source.getProductAttributePrice(), store));
			}
			
			attr.setProductAttributeWeight(source.getAttributeAdditionalWeight());
			attr.setAttributeDisplayOnly(source.getAttributeDisplayOnly());
			attr.setAttributeDefault(source.getAttributeDefault());
			if(!StringUtils.isBlank(source.getAttributeSortOrder())) {
				attr.setSortOrder(Integer.parseInt(source.getAttributeSortOrder()));
			}
			
			if(source.getProductOption()!=null) {
				ReadableProductOptionEntity option = readableProductOptionMapper.convert(source.getProductOption(), store, language);
				attr.setOption(option);
			}
			
			if(source.getProductOptionValue()!=null) {
				ReadableProductOptionValue optionValue = readableProductOptionValueMapper.convert(source.getProductOptionValue(), store, language);
				attr.setOptionValue(optionValue);
			}
		
		} catch (Exception e) {
			throw new ConversionRuntimeException("Exception while product attribute conversion",e);
		}
		
		
		return attr;
	}
```

### com.salesmanager.shop.store.facade.customer.CustomerFacadeImpl#resetPasswordRequest(Customer,String,MerchantStore,Locale) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/customer/CustomerFacadeImpl.java:163-197)
```java
	@Async
	private void resetPasswordRequest(Customer customer, String resetLink, MerchantStore store, Locale locale)
			throws Exception {
		try {

			// creation of a user, send an email
			String[] storeEmail = { store.getStoreEmailAddress() };

			Map<String, String> templateTokens = emailUtils.createEmailObjectsMap(imageUtils.getContextPath(), store,
					messages, locale);
			templateTokens.put(EmailConstants.LABEL_HI, messages.getMessage("label.generic.hi", locale));
			templateTokens.put(EmailConstants.EMAIL_CUSTOMER_FIRSTNAME, customer.getBilling().getFirstName());
			templateTokens.put(RESET_PASSWORD_LINK, resetLink);
			templateTokens.put(RESET_PASSWORD_TEXT,
					messages.getMessage("email.reset.password.text", new String[] { store.getStorename() }, locale));
			templateTokens.put(EmailConstants.LABEL_LINK_TITLE,
					messages.getMessage("email.link.reset.password.title", locale));
			templateTokens.put(EmailConstants.LABEL_LINK, messages.getMessage("email.link", locale));
			templateTokens.put(EmailConstants.EMAIL_CONTACT_OWNER,
					messages.getMessage("email.contactowner", storeEmail, locale));

			Email email = new Email();
			email.setFrom(store.getStorename());
			email.setFromEmail(store.getStoreEmailAddress());
			email.setSubject(messages.getMessage("email.link.reset.password.title", locale));
			email.setTo(customer.getEmailAddress());
			email.setTemplateName(ACCOUNT_PASSWORD_RESET_TPL);
			email.setTemplateTokens(templateTokens);

			emailService.sendHtmlEmail(store, email);

		} catch (Exception e) {
			throw new Exception("Cannot send email to customer", e);
		}
	}
```

### com.salesmanager.shop.store.facade.product.ProductInventoryFacadeImpl#update(PersistableInventory,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductInventoryFacadeImpl.java:175-212)
```java
	@Override
	public void update(PersistableInventory inventory, MerchantStore store, Language language) {

		Validate.notNull(inventory, "Inventory cannot be null");
		Validate.notNull(store, "MerchantStore cannot be null");

		Set<ProductAvailability> originAvailability = null;
		Product product = null;
		
		if(inventory.getProductId()!=null && inventory.getProductId().longValue()>0) {
			product = this.getProductById(inventory.getProductId(), store);
			originAvailability = product.getAvailabilities();
		} else {
			if(inventory.getVariant() != null && inventory.getId().longValue() > 0) {
				ProductVariant instance = this.getProductByInstance(inventory.getVariant(), store);
				originAvailability = instance.getAvailabilities();
				product = instance.getProduct();
			}
		}

		ProductAvailability avail = originAvailability.stream()
		  .filter(a -> a.getId().longValue() == inventory.getId())
		  .findAny()
		  .orElse(null);
		
		if (avail == null) {
			throw new ResourceNotFoundException(
					"Inventory with id [" + inventory.getId() + "] not found");
		}


		inventory.setProductId(product.getId());

		avail = productInventoryMapper.merge(inventory, avail, store, language);
		avail.setProduct(product);
		avail.setMerchantStore(store);
		saveOrUpdate(avail);
	}
```

### com.salesmanager.shop.utils.EmailUtils#createEmailObjectsMap(String,MerchantStore,LabelUtils,Locale) (sm-shop/src/main/java/com/salesmanager/shop/utils/EmailUtils.java:37-62)
```java
	public Map<String, String> createEmailObjectsMap(String contextPath, MerchantStore store, LabelUtils messages, Locale locale){
		
		Map<String, String> templateTokens = new HashMap<String, String>();
		
		String[] adminNameArg = {store.getStorename()};
		String[] adminEmailArg = {store.getStoreEmailAddress()};
		String[] copyArg = {store.getStorename(), DateUtil.getPresentYear()};
		
		templateTokens.put(EMAIL_ADMIN_LABEL, messages.getMessage("email.message.from", adminNameArg, locale));
		templateTokens.put(EMAIL_STORE_NAME, store.getStorename());
		templateTokens.put(EMAIL_FOOTER_COPYRIGHT, messages.getMessage("email.copyright", copyArg, locale));
		templateTokens.put(EMAIL_DISCLAIMER, messages.getMessage("email.disclaimer", adminEmailArg, locale));
		templateTokens.put(EMAIL_SPAM_DISCLAIMER, messages.getMessage("email.spam.disclaimer", locale));
		
		if(store.getStoreLogo()!=null) {
			//TODO revise
			StringBuilder logoPath = new StringBuilder();
			String scheme = Constants.HTTP_SCHEME;
			logoPath.append("<img src='").append(scheme).append("://").append(store.getDomainName()).append(contextPath).append("/").append(imageUtils.buildStoreLogoFilePath(store)).append("' style='max-width:400px;'>");
			templateTokens.put(LOGOPATH, logoPath.toString());
		} else {
			templateTokens.put(LOGOPATH, store.getStorename());
		}

		return templateTokens;
	}
```

### com.salesmanager.shop.store.facade.product.ProductOptionFacadeImpl#saveAttribute(Long,PersistableProductAttribute,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductOptionFacadeImpl.java:268-304)
```java
	@Override
	public ReadableProductAttributeEntity saveAttribute(Long productId, PersistableProductAttribute attribute,
			MerchantStore store, Language language) {
		Validate.notNull(productId, "Product id cannot be null");
		Validate.notNull(attribute, "ProductAttribute cannot be null");
		Validate.notNull(attribute.getOption(), "ProductAttribute option cannot be null");
		Validate.notNull(attribute.getOptionValue(), "ProductAttribute option value cannot be null");
		Validate.notNull(store, "Store cannot be null");

		attribute.setProductId(productId);
		ProductAttribute attr = new ProductAttribute();
		if (attribute.getId() != null && attribute.getId().longValue() > 0) {
			attr = productAttributeService.getById(attribute.getId());
			if (attr == null) {
				throw new ResourceNotFoundException("Product attribute [" + attribute.getId() + "] not found");
			}

			if (productId != attr.getProduct().getId().longValue()) {
				throw new ResourceNotFoundException(
						"Product attribute [" + attribute.getId() + "] not found for product [" + productId + "]");
			}
		}

		attr = persistableProductAttributeMapper.merge(attribute, attr, store, language);

		try {
			productAttributeService.saveOrUpdate(attr);
		} catch (ServiceException e) {
			throw new ServiceRuntimeException("Exception while saving ProductAttribute", e);
		}

		// refresh
		attr = productAttributeService.getById(attr.getId());
		ReadableProductAttributeEntity readable = readableProductAttributeMapper.convert(attr, store, language);

		return readable;
	}
```

### com.salesmanager.core.business.services.payments.PaymentServiceImpl#initTransaction(Customer,Payment,MerchantStore) (sm-core/src/main/java/com/salesmanager/core/business/services/payments/PaymentServiceImpl.java:738-778)
```java
	@Override
	public Transaction initTransaction(Customer customer, Payment payment, MerchantStore store) throws ServiceException {

		Validate.notNull(store);
		Validate.notNull(payment);
		Validate.notNull(payment.getAmount());
		
		payment.setCurrency(store.getCurrency());
		
		BigDecimal amount = payment.getAmount();

		//must have a shipping module configured
		Map<String, IntegrationConfiguration> modules = this.getPaymentModulesConfigured(store);
		if(modules==null){
			throw new ServiceException("No payment module configured");
		}
		
		IntegrationConfiguration configuration = modules.get(payment.getModuleName());
		
		if(configuration==null) {
			throw new ServiceException("Payment module " + payment.getModuleName() + " is not configured");
		}
		
		if(!configuration.isActive()) {
			throw new ServiceException("Payment module " + payment.getModuleName() + " is not active");
		}
		
		PaymentModule module = this.paymentModules.get(payment.getModuleName());
		
		if(module==null) {
			throw new ServiceException("Payment module " + payment.getModuleName() + " does not exist");
		}
		
		IntegrationModule integrationModule = getPaymentMethodByCode(store,payment.getModuleName());
		
		Transaction transaction = module.initTransaction(store, customer, amount, payment, configuration, integrationModule);
		
		transactionService.save(transaction);

		return transaction;
	}
```

### com.salesmanager.shop.store.facade.user.UserFacadeImpl#resetPasswordRequest(User,String,MerchantStore,Locale) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:896-927)
```java
	@Async
	private void resetPasswordRequest(User user, String resetLink, MerchantStore store, Locale locale)
			throws Exception {
		try {


			Map<String, String> templateTokens = emailUtils.createEmailObjectsMap(imageUtils.getContextPath(), store,
					messages, locale);
			templateTokens.put(EmailConstants.LABEL_HI, messages.getMessage("label.generic.hi", locale));
			templateTokens.put(EmailConstants.EMAIL_USER_FIRSTNAME, user.getFirstName());
			templateTokens.put(RESET_PASSWORD_LINK, resetLink);
			templateTokens.put(RESET_PASSWORD_TEXT,
					messages.getMessage("email.reset.password.text", new String[] { store.getStorename() }, locale));
			templateTokens.put(EmailConstants.LABEL_LINK_TITLE,
					messages.getMessage("email.link.reset.password.title", locale));
			templateTokens.put(EmailConstants.LABEL_LINK, messages.getMessage("email.link", locale));


			Email email = new Email();
			email.setFrom(store.getStorename());
			email.setFromEmail(store.getStoreEmailAddress());
			email.setSubject(messages.getMessage("email.link.reset.password.title", locale));
			email.setTo(user.getAdminEmail());
			email.setTemplateName(ACCOUNT_PASSWORD_RESET_TPL);
			email.setTemplateTokens(templateTokens);

			emailService.sendHtmlEmail(store, email);

		} catch (Exception e) {
			throw new Exception("Cannot send email to customer", e);
		}
	}
```

### com.salesmanager.shop.store.controller.shipping.facade.ShippingFacadeImpl#saveShippingOrigin(PersistableAddress,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shipping/facade/ShippingFacadeImpl.java:146-177)
```java
	@Override
	public void saveShippingOrigin(PersistableAddress address, MerchantStore store) {
		Validate.notNull(address, "PersistableAddress cannot be null");
		try {
			ShippingOrigin o = shippingOriginService.getByStore(store);
			if(o == null) {
				o = new ShippingOrigin();
			}
			
			o.setAddress(address.getAddress());
			o.setCity(address.getCity());
			o.setCountry(countryService.getByCode(address.getCountry()));
			o.setMerchantStore(store);
			o.setActive(address.isActive());
			o.setPostalCode(address.getPostalCode());
			
			Zone zone = zoneService.getByCode(address.getStateProvince());
			if(zone == null) {
				o.setState(address.getStateProvince());
			} else {
				o.setZone(zone);
			}
			
			shippingOriginService.save(o);
			
		} catch (ServiceException e) {
			LOGGER.error("Error while getting shipping origin for country [" + address.getCountry() + "]",e);
			throw new ServiceRuntimeException("Error while getting shipping origin for country [" + address.getCountry() + "]",e);
		}


	}
```

### com.salesmanager.shop.mapper.tax.PersistableTaxRateMapper#merge(PersistableTaxRate,TaxRate,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/mapper/tax/PersistableTaxRateMapper.java:43-69)
```java
	@Override
	public TaxRate merge(PersistableTaxRate source, TaxRate destination, MerchantStore store, Language language) {
		Validate.notNull(destination, "destination TaxRate cannot be null");
		Validate.notNull(source, "source TaxRate cannot be null");
		try {
			destination.setId(source.getId());
			destination.setCode(source.getCode());
			destination.setTaxPriority(source.getPriority());
			
			destination.setCountry(countryService.getByCode(source.getCountry()));
			destination.setZone(zoneService.getByCode(source.getZone()));
			destination.setStateProvince(source.getZone());
			destination.setMerchantStore(store);
			destination.setTaxClass(taxClassService.getByCode(source.getTaxClass(), store));
			destination.setTaxRate(source.getRate());
			this.taxRate(destination, source);
			
			return destination;
		
		} catch (Exception e) {
			throw new ServiceRuntimeException("An error occured withe creating tax rate",e);
		}
		

		
		
	}
```

### com.salesmanager.shop.store.facade.product.ProductOptionFacadeImpl#saveOptionValue(PersistableProductOptionValue,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductOptionFacadeImpl.java:219-251)
```java
	@Override
	public ReadableProductOptionValue saveOptionValue(PersistableProductOptionValue optionValue,
			MerchantStore store, Language language) {
		Validate.notNull(optionValue, "Option value code must not be null");
		Validate.notNull(store, "Store code must not be null");

		ProductOptionValue value = new ProductOptionValue();
		if (optionValue.getId() != null && optionValue.getId().longValue() > 0) {
			value = productOptionValueService.getById(store, optionValue.getId());
			if (value == null) {
				throw new ResourceNotFoundException("ProductOptionValue [" + optionValue.getId()
						+ "] does not exists for store [" + store.getCode() + "]");
			}
		}

		value = persistableOptionValueMapper.merge(optionValue, value, store, language);


		try {
			productOptionValueService.saveOrUpdate(value);
		} catch (ServiceException e) {
			throw new ServiceRuntimeException("Exception while saving option value", e);
		}

		ProductOptionValue optValue = productOptionValueService.getById(store, value.getId());

		// convert to readable
		ReadableProductOptionValue readableProductOptionValue = new ReadableProductOptionValue();
		readableProductOptionValue = readableOptionValueMapper.merge(optValue, readableProductOptionValue, store,
				language);

		return readableProductOptionValue;
	}
```

### com.salesmanager.shop.store.controller.shipping.facade.ShippingFacadeImpl#updatePackage(String,PackageDetails,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shipping/facade/ShippingFacadeImpl.java:274-298)
```java
	@Override
	public void updatePackage(String code, PackageDetails packaging, MerchantStore store) {
		Validate.notNull(store, "MerchantStore cannot be null");
		Validate.notNull(packaging, "PackageDetails cannot be null");
		Validate.notEmpty(code,"Packaging unique code cannot be empty");
		
		ShippingConfiguration config = getDbConfig(store);
		
		com.salesmanager.core.model.shipping.Package p = this.packageDetails(config, code);
		
		if(p == null) {
			throw new ResourceNotFoundException("Package with unique code [" + packaging.getCode() + "] not found");
		}
		
		com.salesmanager.core.model.shipping.Package pack = toPackage(packaging);
		pack.setCode(code);
		
		//need to check if code exists
		List<com.salesmanager.core.model.shipping.Package> packs = config.getPackages().stream().filter(pa -> !pa.getCode().equals(code)).collect(Collectors.toList());
		packs.add(pack);
		
		config.setPackages(packs);
		this.saveShippingConfiguration(config, store);
		
	}
```

### com.salesmanager.shop.store.facade.product.ProductOptionFacadeImpl#saveOption(PersistableProductOptionEntity,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductOptionFacadeImpl.java:84-110)
```java
	@Override
	public ReadableProductOptionEntity saveOption(PersistableProductOptionEntity option, MerchantStore store,
			Language language) {
		Validate.notNull(option, "ProductOption cannot be null");
		Validate.notNull(store, "MerchantStore cannot be null");

		ProductOption optionModel = new ProductOption();
		if (option.getId() != null && option.getId().longValue() > 0) {
			optionModel = productOptionService.getById(store, option.getId());
			if (optionModel == null) {
				throw new ResourceNotFoundException(
						"ProductOption not found for if [" + option.getId() + "] and store [" + store.getCode() + "]");
			}
		}

		optionModel = persistableeMapper.merge(option, optionModel, store, language);
		try {
			productOptionService.saveOrUpdate(optionModel);
		} catch (ServiceException e) {
			throw new ServiceRuntimeException("An exception occured while saving ProductOption", e);
		}

		optionModel = productOptionService.getById(store, optionModel.getId());
		ReadableProductOptionEntity readable = readableMapper.convert(optionModel, store, language);
		return readable;

	}
```

### com.salesmanager.shop.store.controller.order.facade.OrderFacadeImpl#updateOrderStatus(Order,OrderStatus,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java:1624-1647)
```java
	@Override
	public void updateOrderStatus(Order order, OrderStatus newStatus, MerchantStore store) {

		// make sure we are changing to different that current status
		if (order.getStatus().equals(newStatus)) {
			return; // we have the same status, lets just return
		}
		OrderStatus oldStatus = order.getStatus();
		order.setStatus(newStatus);
		OrderStatusHistory history = new OrderStatusHistory();

		history.setComments( messages.getMessage("email.order.status.changed", new String[] {oldStatus.name(),
				newStatus.name()}, LocaleUtils.getLocale(store)));
		history.setCustomerNotified(0);
		history.setStatus(newStatus);
		history.setDateAdded(new Date() );

		try {
			orderService.addOrderStatusHistory(order, history);
		} catch (ServiceException e) {
			e.printStackTrace();
		}

	}
```

### com.salesmanager.shop.store.facade.product.ProductVariantGroupFacadeImpl#delete(Long,Long,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductVariantGroupFacadeImpl.java:96-123)
```java
	@Override
	public void delete(Long productVariantGroup, Long productId, MerchantStore store) {

		ProductVariantGroup group = this.group(productVariantGroup, store);
		
		if(group == null) {
			throw new ResourceNotFoundException("Product instance group [" + group.getId() + " not found for store [" + store.getCode() + "]");
		}
		
		try {
		
			//null all group from instances
			for(ProductVariant instance : group.getProductVariants()) {
				Optional<ProductVariant> p = productVariantService.getById(instance.getId(), store);
				if(p.isEmpty()) {
					throw new ResourceNotFoundException("Product instance [" + instance.getId() + " not found for store [" + store.getCode() + "]");
				}
				instance.setProductVariantGroup(null);
				productVariantService.save(instance);
			}

			//now delete
			productVariantGroupService.delete(group);
		} catch (ServiceException e) {
			throw new ServiceRuntimeException("Cannot remove product instance group [" + productVariantGroup + "] for store [" + store.getCode() + "]");
		}

	}
```

### com.salesmanager.shop.store.facade.product.ProductVariantGroupFacadeImpl#removeImage(Long,Long,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductVariantGroupFacadeImpl.java:192-216)
```java
	@Override
	public void removeImage(Long imageId, Long productVariantGroupId, MerchantStore store) {
		
		Validate.notNull(productVariantGroupId,"productVariantGroupId must not be null");
		Validate.notNull(store,"MerchantStore must not be null");
		
		ProductVariantImage image = productVariantImageService.getById(imageId);
		
		if(image == null) {
			throw new ResourceNotFoundException("productVariantImage [" + imageId + "] was not found");
		}
		
		ProductVariantGroup group = this.group(productVariantGroupId, store);

		
		try {
			contentService.removeFile(Constants.SLASH + store.getCode() + Constants.SLASH + productVariantGroupId, FileContentType.VARIANT, image.getProductImage());
			group.getImages().removeIf(i -> (i.getId() == image.getId()));
			//update productVariantroup
			productVariantGroupService.update(group);
		} catch (ServiceException e) {
			throw new ServiceRuntimeException("An exception occured while removing instance image [" + imageId + "]",e);
		}
			
	}
```

### com.salesmanager.shop.store.facade.shoppingCart.ShoppingCartFacadeImpl#get(Optional,Long,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/shoppingCart/ShoppingCartFacadeImpl.java:36-71)
```java
	@Override
	public ReadableShoppingCart get(Optional<String> cart, Long customerId, MerchantStore store, Language language) {

		Validate.notNull(customerId, "Customer id cannot be null");
		Validate.notNull(store, "MerchantStore cannot be null");
		
		try {

			// lookup customer
			Customer customer = customerService.getById(customerId);

			if (customer == null) {
				throw new ResourceNotFoundException("No Customer found for id [" + customerId + "]");
			}
			
			ShoppingCart cartModel = shoppingCartService.getShoppingCart(customer, store);
			
			if(cart.isPresent()) {
				cartModel = customerFacade.mergeCart(customer, cart.get(), store, language);
			}
			
			if(cartModel == null) {
				return null;
			}
			
		   ReadableShoppingCart readableCart = shoppingCartFacade.readableCart(cartModel, store, language);
		   
		   return readableCart;

		} catch (Exception e) {
			
			throw new ServiceRuntimeException(e);

		}

	}
```

### com.salesmanager.shop.store.controller.order.facade.OrderFacadeImpl#updateOrderCustomre(Long,PersistableCustomer,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java:1486-1510)
```java
	@Override
	public void updateOrderCustomre(Long orderId, PersistableCustomer customer, MerchantStore store) {
		// TODO Auto-generated method stub

		try {

		//get order by order id
		Order modelOrder = orderService.getOrder(orderId, store);

		if(modelOrder == null) {
			throw new ResourceNotFoundException("Order id [" + orderId + "] not found for store [" + store.getCode() + "]");
		}

		//set customer information
		modelOrder.setCustomerEmailAddress(customer.getEmailAddress());
		modelOrder.setBilling(this.convertBilling(customer.getBilling()));
		modelOrder.setDelivery(this.convertDelivery(customer.getDelivery()));

		orderService.saveOrUpdate(modelOrder);

		} catch(Exception e) {
			throw new ServiceRuntimeException("An error occured while updating order customer", e);
		}

	}
```

### com.salesmanager.shop.store.facade.catalog.CatalogFacadeImpl#addCatalogEntry(PersistableCatalogCategoryEntry,MerchantStore,Language) (sm-shop/src/main/java/com/salesmanager/shop/store/facade/catalog/CatalogFacadeImpl.java:196-210)
```java
    @Override
    public ReadableCatalogCategoryEntry addCatalogEntry(PersistableCatalogCategoryEntry entry, MerchantStore store, Language language) {

        Validate.notNull(entry, "PersistableCatalogEntry cannot be null");
        Validate.notNull(entry.getCatalog(), "CatalogEntry.catalog cannot be null");
        Validate.notNull(store, "MerchantStore cannot be null");

        Catalog catalog = catalogService.getByCode(entry.getCatalog(), store)
                .orElseThrow(() -> new ResourceNotFoundException("catalog [" + entry.getCatalog() + "] not found"));

        CatalogCategoryEntry catalogEntryModel = persistableCatalogEntryMapper.convert(entry, store, language);
        catalogEntryService.add(catalogEntryModel, catalog);
        return readableCatalogEntryMapper.convert(catalogEntryModel, store, language);

    }
```

### com.salesmanager.core.business.services.system.ModuleConfigurationServiceImpl#createOrUpdateModule(String) (sm-core/src/main/java/com/salesmanager/core/business/services/system/ModuleConfigurationServiceImpl.java:165-185)
```java
	@Override
	public void createOrUpdateModule(String json) throws ServiceException {

		ObjectMapper mapper = new ObjectMapper();

		try {
			@SuppressWarnings("rawtypes")
			Map object = mapper.readValue(json, Map.class);
			IntegrationModule module = integrationModulesLoader.loadModule(object);
			if (module != null) {
				IntegrationModule m = this.getByCode(module.getCode());
				if (m != null) {
					this.delete(m);
				}
				this.create(module);
			}
		} catch (Exception e) {
			throw new ServiceException(e);
		}

	}
```

### com.salesmanager.shop.store.controller.shipping.facade.ShippingFacadeImpl#createPackage(PackageDetails,MerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shipping/facade/ShippingFacadeImpl.java:197-214)
```java
	@Override
	public void createPackage(PackageDetails packaging, MerchantStore store) {
		Validate.notNull(store, "MerchantStore cannot be null");
		Validate.notNull(packaging, "PackageDetails cannot be null");
		ShippingConfiguration config = getDbConfig(store);
		
		if(this.packageExists(config, packaging)) {
			throw new OperationNotAllowedException("Package with unique code [" + packaging.getCode() + "] already exist");
		}
		
		com.salesmanager.core.model.shipping.Package pack = toPackage(packaging);
		
		
		//need to check if code exists
		config.getPackages().add(pack);
		this.saveShippingConfiguration(config, store);
	
	}
```

### com.salesmanager.shop.store.controller.store.facade.StoreFacadeImpl#create(PersistableMerchantStore) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/store/facade/StoreFacadeImpl.java:173-188)
```java
	@Override
	public void create(PersistableMerchantStore store) {

		Validate.notNull(store, "PersistableMerchantStore must not be null");
		Validate.notNull(store.getCode(), "PersistableMerchantStore.code must not be null");

		// check if store code exists
		MerchantStore storeForCheck = get(store.getCode());
		if (storeForCheck != null) {
			throw new ServiceRuntimeException("MerhantStore " + store.getCode() + " already exists");
		}

		MerchantStore mStore = convertPersistableMerchantStoreToMerchantStore(store, languageService.defaultLanguage());
		createMerchantStore(mStore);

	}
```

### com.salesmanager.shop.store.controller.store.facade.StoreFacadeImpl#deleteLogo(String) (sm-shop/src/main/java/com/salesmanager/shop/store/controller/store/facade/StoreFacadeImpl.java:360-374)
```java
	@Override
	public void deleteLogo(String code) {
		MerchantStore store = getByCode(code);
		String image = store.getStoreLogo();
		store.setStoreLogo(null);

		try {
			updateMerchantStore(store);
			if (!StringUtils.isEmpty(image)) {
				contentService.removeFile(store.getCode(), image);
			}
		} catch (ServiceException e) {
			throw new ServiceRuntimeException(e.getMessage());
		}
	}
```

### com.salesmanager.core.business.services.catalog.product.image.ProductImageServiceImpl#removeProductImage(ProductImage) (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/image/ProductImageServiceImpl.java:165-183)
```java
	@Override
	public void removeProductImage(ProductImage productImage) throws ServiceException {

		if (!StringUtils.isBlank(productImage.getProductImage())) {
			productFileManager.removeProductImage(productImage);// managed internally
		}
		ProductImage p = getById(productImage.getId());
		
		Product product = p.getProduct();
		
		
		delete(p);
		/**
		 * workaround for aspect
		 */
		eventPublisher.publishEvent(new DeleteProductImageEvent(eventPublisher, p, product));


	}
```

### com.salesmanager.core.business.configuration.DroolsBeanFactory#getKieSession(Resource) (sm-core/src/main/java/com/salesmanager/core/business/configuration/DroolsBeanFactory.java:81-95)
```java
    public KieSession getKieSession(Resource dt) {
        KieFileSystem kieFileSystem = kieServices.newKieFileSystem()
            .write(dt);

       KieBuilder kieBuilder = kieServices.newKieBuilder(kieFileSystem)
            .buildAll();

        KieRepository kieRepository = kieServices.getRepository();

        ReleaseId krDefaultReleaseId = kieRepository.getDefaultReleaseId();

        KieContainer kieContainer = kieServices.newKieContainer(krDefaultReleaseId);

        return kieContainer.newKieSession();
    }
```

### com.salesmanager.core.business.services.customer.CustomerServiceImpl#delete(Customer) (sm-core/src/main/java/com/salesmanager/core/business/services/customer/CustomerServiceImpl.java:100-112)
```java
	public void delete(Customer customer) throws ServiceException {
		customer = getById(customer.getId());
		
		//delete attributes
		List<CustomerAttribute> attributes =customerAttributeService.getByCustomer(customer.getMerchantStore(), customer);
		if(attributes!=null) {
			for(CustomerAttribute attribute : attributes) {
				customerAttributeService.delete(attribute);
			}
		}
		customerRepository.delete(customer);

	}
```

### com.salesmanager.core.business.services.catalog.product.attribute.ProductOptionServiceImpl#delete(ProductOption) (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductOptionServiceImpl.java:84-99)
```java
	@Override
	public void delete(ProductOption entity) throws ServiceException {
		
		//remove all attributes having this option
		List<ProductAttribute> attributes = productAttributeService.getByOptionId(entity.getMerchantStore(), entity.getId());
		
		for(ProductAttribute attribute : attributes) {
			productAttributeService.delete(attribute);
		}
		
		ProductOption option = this.getById(entity.getId());
		
		//remove option
		super.delete(option);
		
	}
```

### com.salesmanager.core.business.services.catalog.product.attribute.ProductOptionValueServiceImpl#delete(ProductOptionValue) (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductOptionValueServiceImpl.java:86-100)
```java
	public void delete(ProductOptionValue entity) throws ServiceException {
		
		//remove all attributes having this option
		List<ProductAttribute> attributes = productAttributeService.getByOptionValueId(entity.getMerchantStore(), entity.getId());
		
		for(ProductAttribute attribute : attributes) {
			productAttributeService.delete(attribute);
		}
		
		ProductOptionValue option = getById(entity.getId());
		
		//remove option
		super.delete(option);
		
	}
```

### com.salesmanager.core.business.services.catalog.category.CategoryServiceImpl#create(Category) (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/category/CategoryServiceImpl.java:54-73)
```java
  public void create(Category category) throws ServiceException {

    super.create(category);
    StringBuilder lineage = new StringBuilder();
    Category parent = category.getParent();
    if (parent != null && parent.getId() != null && parent.getId() != 0) {
      //get parent category
      Category p = this.getById(parent.getId());

      lineage.append(p.getLineage()).append(category.getId()).append("/");
      category.setDepth(p.getDepth() + 1);
    } else {
      lineage.append("/").append(category.getId()).append("/");
      category.setDepth(0);
    }
    category.setLineage(lineage.toString());
    super.update(category);


  }
```

### com.salesmanager.shop.utils.LabelUtils#getMessage(String,Locale) (sm-shop/src/main/java/com/salesmanager/shop/utils/LabelUtils.java:21-23)
```java
	public String getMessage(String key, Locale locale) {
		return applicationContext.getMessage(key, null, locale);
	}
```
</source_excerpts>

Write onboarding docs for a developer who just took over this codebase. They read the way a developer
reads a new Java project: what is it and how is it built, how is it organized, what comes in (controllers,
listeners, jobs), what it stores, how the main things work, what it talks to, what to worry about.

Tables of endpoints, entities, fields, config keys and unused code are generated separately from the analysis:
do NOT repeat them. Write the explanations a table cannot give. At most 25 words per sentence.

Write content only, no layout: no headings, section numbers, tables or diagrams. A script lays out the pages
from your fields. Reply with exactly these fields, each starting with its marker line, nothing before the first marker,
nothing outside a field. Limits are in words (text) or items (lists):

=== overview.one_line ===
What the system is, in plain words. Limit: 15 words.

=== overview.what_it_does ===
What it stores and does, and how it is used (API, screens, events). Plain words, no class names. Limit: 60 words.

=== overview.users ===
"- <kind of user or calling system>: what they do with it". Limit: 6 items.

=== overview.called_by ===
Who or what calls it, as a short list in one line. Limit: 15 words.

=== overview.system ===
What runs, in a few words (one web app with a REST API, two serverless functions...). Limit: 15 words.

=== overview.uses ===
"- <Database, Payments, Mail, Files, Search...>: <the products, when the digest shows them>", one line per thing it uses. Limit: 8 items.

=== overview.features ===
Main features, a few words each, plain words. Limit: 8 items.

=== overview.terms ===
"- <term>: what the code shows it means, or: unclear from the code, ask the team". Only words a newcomer could not guess: abbreviations, in-house names, words this code uses in an unusual way, and pairs easy to confuse. Never standard programming or business words. Pick from the digest's "Words used across names". Fewer is fine; put each unclear one in risks.questions too. Limit: 8 items.

=== overview.modules ===
"- <build module or top-level package>: what it holds". Limit: 10 items.

=== overview.start_files ===
"- <full file path>: why open it first, in a few words". Limit: 4 items.

=== architecture.summary ===
How the code is organised and how a request moves through it. Limit: 60 words.

=== architecture.layers ===
"- <layer or part of one (controllers, facades, services, repositories, integrations...)>: its job, where it lives (module or package), and the one rule a newcomer must know there (such as what a URL prefix means, or what scopes the data a call sees), in at most 30 words". The pages already draw the request path and list each feature's classes and the exceptions: do not repeat them. Limit: 8 items.

=== architecture.cross_cutting ===
"- <Security, Transactions, Error handling, Caching, Validation, Events>: how the code does it, gist first, in at most 20 words, naming at most 2 classes". Limit: 8 items.

=== architecture.feature_map ===
"- <business capability>: its main classes (controller, service, entity)". Limit: 15 items.

=== architecture.exceptions ===
Where the code breaks its own pattern: the class, then what is odd, in at most 20 words. Limit: 8 items.

=== data.story ===
What a newcomer must understand about the stored data, as a story in the order the business works: what most records belong to (only if there is such a thing), the main things, how one leads to the next, and what is copied rather than linked. One plain sentence per item, at most 25 words, saying what it means for someone changing the code when that is not obvious. Name at most 7 entities in all, in backticks. Skip translations, settings and lookup lists. Limit: 6 items.

=== flows ===
The 6-10 most important flows, write paths first, 100-200 words each. Per flow: "Flow: <name>", "Trigger: <endpoint or event> -> <Class.method>", "Steps:" then numbered steps as Class.method, "Reads: ...", "Writes: ...", "Outside calls: ...", "On failure: ...". Limit: 10 items.

=== risks ===
Top risks, most impact first. Per risk: "Risk: <what, in a few words>", "Where: <Class.method>", "Why: <why it matters, one sentence of at most 25 words>". Unused code is listed separately: mention it only for a risk. Limit: 10 items.

=== risks.questions ===
Questions for the previous team. Limit: 8 items.

=== controllers ===
"- Name: what it is for, in at most 15 words", one line per controller. Controllers: AbstractController, AuthenticateCustomerApi, AuthenticateUserApi, CacheApi, CatalogApi, CategoryApi, ConfigurationsApi, ContactApi, ContentAdministrationApi, ContentApi, CustomerApi, CustomerNewsletterApi, CustomerReviewApi, DefaultController, FileUploadExceptionAdvice, FilesController, ImagesController, MarketPlaceApi, MerchantStoreApi, ModulesApi, OptinApi, OrderApi, OrderPaymentApi, OrderShippingApi, OrderStatusHistoryApi, OrderTotalApi, PaymentApi, ProductApi, ProductApiV2, ProductAttributeOptionApi, ProductGroupApi, ProductImageApi, ProductInventoryApi, ProductManufacturerApi, ProductPriceApi, ProductPropertySetApi, ProductRelationshipApi, ProductReviewApi, ProductTypeApi, ProductVariantApi, ProductVariantGroupApi, ProductVariationApi, PublicConfigsApi, ReferencesApi, ResetCustomerPasswordApi, ResetUserPasswordApi, RestErrorHandler, SearchApi, SearchToolsApi, SecurityApi, ShippingConfigurationApi, ShippingExpeditionApi, ShopErrorController, ShoppingCartApi, StoreContactRESTController, SystemRESTController, TaxClassApi, TaxRatesApi, UserApi

=== entities ===
"- Name: what it represents, in at most 15 words", one line per entity. Entities: AbstractUserConnection, AbstractUserConnectionWithCompositeKey, AuditSection, Billing, Catalog, CatalogCategoryEntry, Category, CategoryDescription, Content, ContentDescription, Country, CountryDescription, CredentialsReset, CreditCard, Currency, Customer, CustomerAttribute, CustomerOptin, CustomerOption, CustomerOptionDescription, CustomerOptionSet, CustomerOptionValue, CustomerOptionValueDescription, CustomerReview, CustomerReviewDescription, Delivery, DigitalProduct, FileHistory, GeoZone, GeoZoneDescription, Group, IntegrationModule, Language, Manufacturer, ManufacturerDescription, MerchantConfiguration, MerchantLog, MerchantStore, Optin, Optionable, Order, OrderAccount, OrderAccountProduct, OrderAttribute, OrderProduct, OrderProductAttribute, OrderProductDownload, OrderProductPrice, OrderStatusHistory, OrderTotal, Permission, Product, ProductAttribute, ProductAvailability, ProductDescription, ProductDimensions, ProductImage, ProductImageDescription, ProductOption, ProductOptionDescription, ProductOptionSet, ProductOptionValue, ProductOptionValueDescription, ProductPrice, ProductPriceDescription, ProductRelationship, ProductReview, ProductReviewDescription, ProductType, ProductTypeDescription, ProductVariant, ProductVariantGroup, ProductVariantImage, ProductVariantImageDescription, ProductVariation, Quote, RemoteUser, ShippingOrigin, ShoppingCart, ShoppingCartAttributeItem, ShoppingCartItem, SystemConfiguration, SystemNotification, TaxClass, TaxRate, TaxRateDescription, Transaction, User, UserConnection, UserConnectionPK, Zone, ZoneDescription
