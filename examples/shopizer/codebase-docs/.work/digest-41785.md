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
