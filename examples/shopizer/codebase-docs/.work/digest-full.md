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
  - MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)
    - MerchantRepository.findByCode [DB MERCHANT_STORE]  [SQL SELECT MerchantStore]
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
  - ShoppingCartServiceImpl.getPopulatedShoppingCart  @Transactional
    - shoppingcart.ShoppingCart.setObsolete(true)
    - ShoppingCartServiceImpl.getPopulatedItem  @Transactional
      - ProductServiceImpl.getBySku  (via ProductService)
        - ProductRepository.findBySku [DB PRODUCT]
        - ProductRepositoryImpl.getById  [SQL SELECT Product]  (via ProductRepositoryCustom)
      - shoppingcart.ShoppingCartItem.setObsolete(true)
      - shoppingcart.ShoppingCartItem.setProductVirtual(true)
      - ShoppingCartAttributeRepository.delete [DB SHOPPING_CART_ATTR_ITEM]
      - shoppingcart.ShoppingCartItem.setAttributes(null)
      - PricingServiceImpl.calculateProductPrice  (via PricingService)
        - ProductPriceUtils.getFinalPrice
          - ProductPriceUtils.calculateFinalPrice
            - ProductPriceUtils.applicableAvailabilities
            - ProductPriceUtils.finalPrice
              - FinalPrice.setDefaultPrice(true)
              - ProductPriceUtils.discountPrice
                - FinalPrice.setDiscounted(true)
    - SalesManagerEntityServiceImpl.update
      - SalesManagerEntityServiceImpl.save
        - EXT JpaRepository.saveAndFlush(entity)
  - SalesManagerEntityServiceImpl.delete
    - EXT JpaRepository.delete(entity)
- facade.OrderFacadeImpl.processOrder  (via facade.OrderFacade)
  - PersistableOrderApiPopulator.populate
    - LocaleUtils.getLocale
    - CurrencyServiceImpl.getByCode  (via CurrencyService)
      - CurrencyRepository.getByCode [DB CURRENCY]
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
    - CustomerPopulator.populate
      - EXT PasswordEncoder.encode(source.getPassword())
      - customer.Customer.setAnonymous(false)
      - CountryServiceImpl.getCountriesMap  @Cacheable  (via CountryService)
        - CountryServiceImpl.getCountries
          - CacheUtils.getFromCache
            - EXT Cache.get(keyName)
          - CountryRepository.listByLanguage [DB COUNTRY]  [SQL SELECT Country]
          - CacheUtils.putInCache
            - EXT Cache.put(keyName, object)
      - ZoneServiceImpl.getZones  (via ZoneService)
        - CacheUtils.getFromCache  (see above)
        - ZoneRepository.listByLanguage [DB ZONE]  [SQL SELECT Zone]
        - CacheUtils.putInCache  (see above)
      - ZoneServiceImpl.getByCode  @Cacheable  (via ZoneService)
        - ZoneRepository.findByCode [DB ZONE]
      - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
      - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
      - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)
        - LanguageRepository.findByCode [DB LANGUAGE]
    - order.Order.setChannel(OrderChannel.API)
    - order.Order.setStatus(OrderStatus.ORDERED)
    - order.Order.setConfirmedAddress(true)
    - orderstatus.OrderStatusHistory.setStatus(null)
  - ShoppingCartServiceImpl.getById  @Transactional  (via ShoppingCartService)
    - ShoppingCartRepository.findById [DB SHOPPING_CART]  [SQL SELECT ShoppingCart]
    - ShoppingCartServiceImpl.getPopulatedShoppingCart  @Transactional  (see above)
    - SalesManagerEntityServiceImpl.delete  (see above)
  - OrderProductPopulator.populate
    - ProductServiceImpl.getBySku  (via ProductService)  (see above)
    - DigitalProductServiceImpl.getByProduct  (via DigitalProductService)
      - DigitalProductRepository.findByProduct [DB PRODUCT_DIGITAL]  [SQL SELECT DigitalProduct]
    - OrderProductDownload.setDownloadCount(0)
    - OrderProductDownload.setMaxdays(ApplicationConstants.MAX_DOWNLOAD_DAYS)
    - OrderProductPopulator.orderProductPrice
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
    - ProductOption.getDescriptionsSettoList
    - attribute.ProductOptionValue.getDescriptionsSettoList
  - ShippingQuoteServiceImpl.getShippingSummary  (via ShippingQuoteService)
    - ShippingQuoteRepository.getOne [DB SHIPPING_QUOTE]
    - ShippingServiceImpl.hasTaxOnShipping  (via ShippingService)
      - ShippingServiceImpl.getShippingConfiguration
        - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)
          - MerchantConfigurationRepository.findByMerchantStoreAndKey [DB MERCHANT_CONFIGURATION]  [SQL SELECT MerchantConfiguration]
    - ShippingSummary.setTaxOnShipping(true)
  - OrderServiceImpl.caculateOrderTotal  (via OrderService)
    - OrderServiceImpl.caculateOrder
      - order.OrderTotal.setModule(Constants.OT_ITEM_PRICE_MODULE_CODE)
      - order.OrderTotal.setTitle(Constants.OT_ITEM_PRICE_MODULE_CODE)
      - order.OrderTotal.setOrderTotalType(OrderTotalType.PRODUCT)
      - order.OrderTotal.setSortOrder(0)
      - OrderTotalServiceImpl.findOrderTotalVariation  (via OrderTotalService)
        - ProductServiceImpl.getBySku  (via ProductService)  (see above)
        - OrderTotalPostProcessorModule.caculateProductPiceVariation  (interface, 2 implementations)
          - ManufacturerShippingCodeOrderTotalModuleImpl.caculateProductPiceVariation
            - order.OrderTotal.setOrderTotalCode(Constants.OT_DISCOUNT_TITLE)
            - order.OrderTotal.setOrderTotalType(OrderTotalType.SUBTOTAL)
            - order.OrderTotal.setTitle(Constants.OT_SUBTOTAL_MODULE_CODE)
            - PricingServiceImpl.calculateProductPrice  (via PricingService)
              - ProductPriceUtils.getFinalPrice
                - ProductPriceUtils.calculateFinalPrice  (see above)
                - ProductPriceUtils.getStringAmount
          - PromoCodeCalculatorModule.caculateProductPiceVariation
            - DroolsBeanFactory.getKieSession
              - EXT KieServices.newKieFileSystem()
              - EXT KieServices.newKieBuilder(kieFileSystem)
              - EXT KieServices.getRepository()
              - EXT KieServices.newKieContainer(krDefaultReleaseId)
            - order.OrderTotal.setOrderTotalCode(Constants.OT_DISCOUNT_TITLE)
            - order.OrderTotal.setOrderTotalType(OrderTotalType.SUBTOTAL)
            - order.OrderTotal.setTitle(Constants.OT_SUBTOTAL_MODULE_CODE)
            - PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
        - product.Product.getProductDescription
      - ShippingServiceImpl.getShippingConfiguration  (via ShippingService)  (see above)
      - TaxServiceImpl.calculateTax  (via TaxService)
        - TaxServiceImpl.getTaxConfiguration
          - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
        - TaxConfiguration.setTaxBasisCalculation(TaxBasisCalculation.SHIPPINGADDRESS)
        - TaxClassServiceImpl.getByCode  (via TaxClassService)
          - TaxClassRepository.findByCode [DB TAX_CLASS]  [SQL SELECT TaxClass]
        - TaxRateServiceImpl.listByCountryStateProvinceAndTaxClass  (via TaxRateService)
          - TaxRateRepository.findByMerchantAndProvinceAndCountryAndLanguage [DB TAX_RATE]  [SQL SELECT TaxRate]
        - TaxRateServiceImpl.listByCountryZoneAndTaxClass  (via TaxRateService)
          - TaxRateRepository.findByMerchantAndZoneAndCountryAndLanguage [DB TAX_RATE]  [SQL SELECT TaxRate]
  - ProductPriceUtils.getAmount
    - ProductPriceUtils.matchPositiveInteger
  - PersistablePaymentPopulator.populate
    - PricingServiceImpl.getAmount  (via PricingService)
      - ProductPriceUtils.getAmount  (see above)
  - facade.CustomerFacadeImpl.checkIfUserExists  (via facade.CustomerFacade)
    - CustomerServiceImpl.getByNick  (via CustomerService)
      - CustomerRepository.findByNick [DB CUSTOMER]  [SQL SELECT Customer]
  - customer.Customer.setAnonymous(true)
  - customer.Customer.setNick(null)
  - OrderServiceImpl.processOrder  (via OrderService)
    - OrderServiceImpl.process
      - UserContext.getCurrentInstance
        - EXT ThreadLocal.get()
      - PaymentServiceImpl.processPayment  (via PaymentService)
        - PaymentServiceImpl.getPaymentModulesConfigured
          - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
          - EncryptionImpl.decrypt  (via Encryption)
            - EncryptionImpl.hexToBytes
          - ConfigurationModulesLoader.loadIntegrationConfigurations
        - Payment.setTransactionType(TransactionType.AUTHORIZE)
        - CoreConfiguration.getProperty
        - PaymentServiceImpl.validateCreditCard
          - PaymentServiceImpl.validateCreditCardDate
          - PaymentServiceImpl.validateCreditCardNumber
            - PaymentServiceImpl.luhnValidate
        - PaymentServiceImpl.getPaymentMethodByCode
          - PaymentServiceImpl.getPaymentMethods
            - ModuleConfigurationServiceImpl.getIntegrationModules  (via ModuleConfigurationService)
              - CacheUtils.getFromCache  (see above)
              - ModuleConfigurationRepository.findByModule [DB MODULE_CONFIGURATION]
              - IntegrationModule.setModule(Constants.PAYMENT_MODULES)
              - CacheUtils.putInCache  (see above)
        - PaymentModule.authorize  (interface, 7 implementations: BeanStreamPayment, BraintreePayment, MoneyOrderPayment, PayPalExpressCheckoutPayment, PayPalRestPayment, Stripe3Payment, ...)
        - PaymentModule.authorizeAndCapture  (interface, 7 implementations: BeanStreamPayment, BraintreePayment, MoneyOrderPayment, PayPalExpressCheckoutPayment, PayPalRestPayment, Stripe3Payment, ...)
        - PaymentModule.initTransaction  (interface, 7 implementations: BeanStreamPayment, BraintreePayment, MoneyOrderPayment, PayPalExpressCheckoutPayment, PayPalRestPayment, Stripe3Payment, ...)
        - SalesManagerEntityService.create  (interface, 6 implementations: CategoryServiceImpl, CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl, TransactionServiceImpl)
        - order.Order.setStatus(OrderStatus.ORDERED)
      - SalesManagerEntityService.create  (interface, 6 implementations: CategoryServiceImpl, CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl, TransactionServiceImpl)
      - SalesManagerEntityServiceImpl.create
        - SalesManagerEntityServiceImpl.save  (see above)
      - SalesManagerEntityService.create  (interface, 6 implementations: CategoryServiceImpl, CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl, TransactionServiceImpl)
      - SalesManagerEntityService.update  (interface, 4 implementations: CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl)
      - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
      - SalesManagerEntityService.update  (interface, 4 implementations: CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl)
  - facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart  (via facade.ShoppingCartFacade)
    - ShoppingCartServiceImpl.saveOrUpdate  (via ShoppingCartService)
      - UserContext.getCurrentInstance  (see above)
      - SalesManagerEntityServiceImpl.create  (see above)
      - SalesManagerEntityServiceImpl.update  (see above)
  - CoreConfiguration.getProperty
  - facade.OrderFacadeImpl.notify  @Async
    - EmailTemplatesUtils.sendOrderEmail  @Async
      - ZoneServiceImpl.getZones  (via ZoneService)  (see above)
      - CountryServiceImpl.getCountriesMap  @Cacheable  (via CountryService)  (see above)
      - LabelUtils.getMessage
        - EXT ApplicationContext.getMessage(key, null, locale)
      - PricingServiceImpl.getDisplayAmount  (via PricingService)
        - ProductPriceUtils.getStoreFormatedAmountWithCurrency
      - EmailUtils.createEmailObjectsMap
        - DateUtil.getPresentYear
        - LabelUtils.getMessage
          - EXT ApplicationContext.getMessage(key, args, locale)
        - LabelUtils.getMessage  (see above)
        - ImageFilePath.buildStoreLogoFilePath  (interface, 2 implementations)
          - AbstractimageFilePath.buildStoreLogoFilePath
            - AbstractimageFilePath.getBasePath  (interface, 3 implementations)
              - CloudFilePathUtils.getBasePath
              - ImageFilePathUtils.getBasePath
              - LocalImageFilePathUtils.getBasePath
                - LocalImageFilePathUtils.getScheme  (depth limit)
          - LocalImageFilePathUtils.buildStoreLogoFilePath
            - LocalImageFilePathUtils.getBasePath  (see above)
      - DateUtil.formatDate
      - LabelUtils.getMessage  (see above)
      - LabelUtils.getMessage
        - EXT ApplicationContext.getMessage(key, null, locale)
      - Email.setTemplateName(EmailConstants.EMAIL_ORDER_TPL)
      - EmailServiceImpl.sendHtmlEmail  (via EmailService)
        - EmailServiceImpl.getEmailConfiguration
          - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
        - EmailComponent.setEmailConfig  (via HtmlEmailSender)
        - EmailComponent.send  (via HtmlEmailSender)
          - EmailModule.send  (interface, 2 implementations)
            - DefaultEmailSenderImpl.send
              - EXT Configuration.setClassForTemplateLoading(DefaultEmailSenderImpl.class, "/")
              - EXT Configuration.getTemplate( new StringBuilder(TEMPLATE_PATH).append("/").append(tmpl).toString())
              - EXT JavaMailSender.send(preparator)
            - SESEmailSenderImpl.send
              - SESEmailSenderImpl.prepareHtml
                - EXT Configuration.setClassForTemplateLoading(DefaultEmailSenderImpl.class, "/")
                - EXT Configuration.getTemplate(new StringBuilder(TEMPLATE_PATH) .append("/").append(email.getTemplate)
              - EXT AmazonSimpleEmailService.sendEmail(request)
    - CoreConfiguration.getProperty
    - OrderServiceImpl.hasDownloadFiles  (via OrderService)
    - EmailTemplatesUtils.sendOrderDownloadEmail  @Async
      - EmailUtils.createEmailObjectsMap  (see above)
      - LabelUtils.getMessage  (see above)
      - FilePathUtils.buildCustomerUri
        - FilePathUtils.buildStoreUri
          - FilePathUtils.normalizePath
      - LabelUtils.getMessage  (see above)
      - FilePathUtils.buildStoreUri  (see above)
      - Email.setTemplateName(EmailConstants.EMAIL_ORDER_DOWNLOAD_TPL)
      - EmailServiceImpl.sendHtmlEmail  (via EmailService)  (see above)
- order.OrderFacadeImpl.orderConfirmation  (via v1.OrderFacade)
  - ReadableCustomerMapper.convert
    - ReadableCustomerMapper.merge
      - attribute.CustomerOption.getDescriptionsSettoList
      - attribute.CustomerOptionValue.getDescriptionsSettoList
  - order.OrderFacadeImpl.convertOrderTotal
    - ReadableOrderTotalMapper.convert
      - ReadableOrderTotalMapper.merge
        - LocaleUtils.getLocale
        - LabelUtils.getMessage  (see above)
        - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
        - ReadableOrderTotal.setDiscounted(true)
  - order.OrderFacadeImpl.convertOrderProduct
    - ReadableOrderProductMapper.convert
      - ReadableOrderProductMapper.merge
        - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
        - ProductServiceImpl.getBySku  (via ProductService)  (see above)
        - ReadableProductMapper.convert
          - ReadableProductMapper.merge
            - DateUtil.formatDate
            - ReadableProductTypeMapper.convert
              - ReadableProductTypeMapper.merge
                - ReadableProductTypeMapper.type  (depth limit)
            - ReadableManufacturerMapper.convert
              - ReadableManufacturerMapper.getDescription
                - ReadableManufacturerMapper.getDescription  (depth limit)
                - ReadableManufacturerMapper.convertDescription  (depth limit)
            - ReadableProductMapper.convertImage
              - AbstractimageFilePath.buildProductImageUtils  (via ImageFilePath)
                - AbstractimageFilePath.getBasePath  (interface, 3 implementations)
            - ReadableProductMapper.createProperty
              - ProductOption.getDescriptionsSettoList  (see above)
            - ReadableProductMapper.createOption
              - ProductOption.getDescriptionsSettoList  (see above)
            - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
            - AbstractimageFilePath.buildProductPropertyImageUtils  (via ImageFilePath)
              - AbstractimageFilePath.getBasePath  (interface, 3 implementations)
                - CloudFilePathUtils.getBasePath
                - ImageFilePathUtils.getBasePath
                - LocalImageFilePathUtils.getBasePath  (see above)
            - attribute.ProductOptionValue.setSortOrder(0)
            - attribute.ProductOptionValue.getDescriptionsSettoList  (see above)
            - ReadableProductVariantMapper.convert
              - ReadableProductVariantMapper.merge
                - DateUtil.formatDate
                - ReadableProductVariationMapper.convert  (depth limit)
                - ReadableProductVariantMapper.image  (depth limit)
                - ReadableInventoryMapper.convert  (depth limit)
            - ReadableProductMapper.instanceToOption
              - ReadableProductMapper.option
                - ReadableProductMapper.createOption  (see above)
              - ReadableProductOption.setVariant(true)
              - ReadableProductMapper.optionValue
                - AbstractimageFilePath.buildProductPropertyImageUtils  (via ImageFilePath)  (see above)
                - attribute.ProductOptionValue.setSortOrder(0)
                - attribute.ProductOptionValue.getDescriptionsSettoList  (see above)
              - ReadableProductMapper.addOptionValue
            - ReadableProduct.setCanBePurchased(true)
            - PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
            - ReadableProduct.setDiscounted(true)
            - ReadableProductMapper.populateDescription
            - ReadableCategoryMapper.convert
              - ReadableCategoryMapper.fillReadableCategory
                - ReadableCategoryMapper.createParentCategory  (depth limit)
              - ReadableCategoryMapper.createReadable
                - ReadableCategoryMapper.fillReadableCategory  (see above)
                - ReadableCategoryMapper.createReadable  (see above)
  - LabelUtils.getMessage  (see above)
  - LanguageServiceImpl.toLocale  (via LanguageService)
### POST /api/v1/auth/cart/{code}/payment/init -> OrderPaymentApi.init
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
- PersistablePaymentPopulator.populate  (see above)
- PaymentServiceImpl.initTransaction  (via PaymentService)
  - PaymentServiceImpl.getPaymentModulesConfigured  (see above)
  - PaymentServiceImpl.getPaymentMethodByCode  (see above)
  - PaymentModule.initTransaction  (interface, 7 implementations: BeanStreamPayment, BraintreePayment, MoneyOrderPayment, PayPalExpressCheckoutPayment, PayPalRestPayment, Stripe3Payment, ...)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
- ReadableTransactionPopulator.populate
  - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
  - DateUtil.formatDate
### GET /api/v1/auth/cart/{code}/shipping -> OrderShippingApi.shipping
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- facade.ShoppingCartFacadeImpl.getShoppingCartModel  (via facade.ShoppingCartFacade)
  - ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
- facade.OrderFacadeImpl.getShippingQuote  (via facade.OrderFacade)
  - ShoppingCartServiceImpl.createShippingProduct  (via ShoppingCartService)
  - ShippingServiceImpl.getShippingQuote  (via ShippingService)
    - ShippingQuote.setShippingReturnCode(ShippingQuote.NO_POSTAL_CODE)
    - ShippingServiceImpl.getShippingConfiguration  (see above)
    - ShippingOriginServiceImpl.getByStore  (via ShippingOriginService)
      - ShippingOriginRepository.findByStore [DB SHIPING_ORIGIN]  [SQL SELECT ShippingOrigin]
    - ShippingServiceImpl.getSupportedCountries
      - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
    - ShippingServiceImpl.getShippingModulesConfigured
      - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
      - EncryptionImpl.decrypt  (via Encryption)  (see above)
      - ConfigurationModulesLoader.loadIntegrationConfigurations  (see above)
    - ShippingServiceImpl.getShippingMethods
      - ModuleConfigurationServiceImpl.getIntegrationModules  (via ModuleConfigurationService)  (see above)
    - ShippingServiceImpl.calculateOrderTotal
    - ShippingServiceImpl.getPackagesDetails
      - ShippingServiceImpl.getShippingConfiguration  (see above)
      - DefaultPackagingImpl.getBoxPackagesDetails  (via Packaging)
        - ShippingServiceImpl.getShippingConfiguration  (via ShippingService)  (see above)
        - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
      - DefaultPackagingImpl.getItemPackagesDetails  (via Packaging)
    - ShippingQuote.setFreeShipping(true)
    - LanguageServiceImpl.toLocale  (via LanguageService)  (see above)
    - ShippingQuotePrePostProcessModule.prePostProcessShippingQuotes  (interface, 3 implementations)
      - ShippingDecisionPreProcessorImpl.prePostProcessShippingQuotes
        - ShippingInputParameters.toString
        - DroolsBeanFactory.getKieSession  (see above)
      - ShippingDistancePreProcessorImpl.prePostProcessShippingQuotes
      - StorePickupShippingQuote.prePostProcessShippingQuotes
        - ProductPriceUtils.getAmount  (see above)
        - ProductPriceUtils.getStoreFormatedAmountWithCurrency  (see above)
    - ShippingQuoteModule.getShippingQuotes  (interface, 6 implementations: CustomShippingQuoteRules, CustomWeightBasedShippingQuote, PriceByDistanceShippingQuoteRules, StorePickupShippingQuote, UPSShippingQuote, USPSShippingQuote)
    - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
    - ShippingOption.getOptionPrice
    - CountryServiceImpl.getCountriesMap  @Cacheable  (via CountryService)  (see above)
    - UserContext.getCurrentInstance  (see above)
    - Quote.setFreeShipping(true)
    - Quote.setModule("FREE")
    - Quote.setOptionCode("FREE")
    - Quote.setOptionName("FREE")
    - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
- facade.OrderFacadeImpl.getShippingSummary  (via facade.OrderFacade)
  - ShippingSummary.setShippingQuote(true)
  - ShippingOption.getOptionPrice  (see above)
- ReadableShippingSummaryPopulator.populate
  - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
- LabelUtils.getMessage  (see above)
- LabelUtils.getMessage  (see above)
- LabelUtils.getMessage  (see above)
### GET /api/v1/auth/cart/{id}/total -> OrderTotalApi.payment
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- facade.ShoppingCartFacadeImpl.getShoppingCartModel  (via facade.ShoppingCartFacade)
  - ShoppingCartServiceImpl.getById  @Transactional  (via ShoppingCartService)  (see above)
- ShippingQuoteServiceImpl.getShippingSummary  (via ShippingQuoteService)  (see above)
- OrderServiceImpl.caculateOrderTotal  (via OrderService)  (see above)
- ReadableOrderSummaryPopulator.populate
  - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
  - ReadableOrderTotalPopulator.populate
    - LocaleUtils.getLocale  (see above)
    - LabelUtils.getMessage  (see above)
    - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
    - ReadableOrderTotal.setDiscounted(true)
### DELETE /api/v1/auth/customer -> CustomerApi.delete
- facade.CustomerFacadeImpl.getCustomerByUserName  (via facade.CustomerFacade)
  - CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- facade.CustomerFacadeImpl.delete  (via facade.CustomerFacade)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PATCH /api/v1/auth/customer -> CustomerApi.update
- facade.CustomerFacadeImpl.update  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getByUserName
    - facade.CustomerFacadeImpl.getCustomerByNickAndStoreId
      - CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
    - facade.CustomerFacadeImpl.convertCustomerToReadableCustomer
      - ReadableCustomerPopulator.populate
        - attribute.CustomerOption.getDescriptionsSettoList  (see above)
        - attribute.CustomerOptionValue.getDescriptionsSettoList  (see above)
  - facade.CustomerFacadeImpl.updateAuthCustomer
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
    - CustomerPopulator.populate  (see above)
    - facade.CustomerFacadeImpl.saveCustomer
      - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### PATCH /api/v1/auth/customer/address -> CustomerApi.updateAuthUserAddress
- facade.CustomerFacadeImpl.updateAddress  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getByUserName  (see above)
  - facade.CustomerFacadeImpl.updateAddress
    - address.Address.setBillingAddress(true)
    - facade.CustomerFacadeImpl.updateAddress
      - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
      - CountryServiceImpl.getCountriesMap  @Cacheable  (via CountryService)  (see above)
      - PersistableCustomerBillingAddressPopulator.populate
      - ZoneServiceImpl.getByCode  @Cacheable  (via ZoneService)  (see above)
      - Billing.setState(null)
      - PersistableCustomerShippingAddressPopulator.populate
      - Delivery.setState(null)
      - CustomerServiceImpl.saveOrUpdate  (via CustomerService)
        - SalesManagerEntityServiceImpl.update  (see above)
        - SalesManagerEntityServiceImpl.create  (see above)
### GET /api/v1/auth/customer/cart -> ShoppingCartApi.getByCustomer
- facade.CustomerFacadeImpl.getCustomerByUserName  (via facade.CustomerFacade)  (see above)
- customer.CustomerFacadeImpl.authorize  (via v1.CustomerFacade)
- shoppingCart.ShoppingCartFacadeImpl.get  (via v1.ShoppingCartFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - ShoppingCartServiceImpl.getShoppingCart  @Transactional  (via ShoppingCartService)
    - ShoppingCartRepository.findByCustomer [DB SHOPPING_CART]  [SQL SELECT ShoppingCart]
    - ShoppingCartServiceImpl.getPopulatedShoppingCart  @Transactional  (see above)
    - SalesManagerEntityServiceImpl.delete  (see above)
  - facade.CustomerFacadeImpl.mergeCart  (via facade.CustomerFacade)
    - ShoppingCartServiceImpl.getShoppingCart  @Transactional  (via ShoppingCartService)  (see above)
    - ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
    - ShoppingCartServiceImpl.saveOrUpdate  (via ShoppingCartService)  (see above)
    - ShoppingCartServiceImpl.getById  @Transactional  (via ShoppingCartService)  (see above)
    - ShoppingCartServiceImpl.mergeShoppingCarts  (via ShoppingCartService)
      - ShoppingCartServiceImpl.getShoppingCartItems
        - ProductServiceImpl.getBySku  (via ProductService)  (see above)
        - ShoppingCartServiceImpl.populateShoppingCartItem
          - PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
        - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
        - shoppingcart.ShoppingCartItem.addAttributes
      - ShoppingCartServiceImpl.saveOrUpdate  (see above)
      - ShoppingCartServiceImpl.removeShoppingCart
        - ShoppingCartRepository.delete [DB SHOPPING_CART]
  - facade.ShoppingCartFacadeImpl.readableCart  (via facade.ShoppingCartFacade)
    - ReadableShoppingCartMapper.convert
      - ReadableShoppingCartMapper.merge
        - ReadableMinimalProductMapper.merge
          - ReadableMinimalProductMapper.description
          - DateUtil.formatDate
          - PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
          - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
          - AbstractimageFilePath.buildProductImageUtils  (via ImageFilePath)  (see above)
        - ProductVariantServiceImpl.getById  (via ProductVariantService)
          - ProductVariantRepository.findOne [DB PRODUCT_VARIANT]  [SQL SELECT ProductVariant]
        - ReadableProductVariationMapper.convert  (see above)
        - ReadableShoppingCartMapper.image
          - AbstractimageFilePath.buildCustomTypeImageUtils  (via ImageFilePath)
            - AbstractimageFilePath.getBasePath  (interface, 3 implementations)
              - CloudFilePathUtils.getBasePath
              - ImageFilePathUtils.getBasePath
              - LocalImageFilePathUtils.getBasePath  (see above)
        - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
        - PricingServiceImpl.calculatePriceQuantity  (via PricingService)
        - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
        - ProductOption.getDescriptionsSettoList  (see above)
        - attribute.ProductOptionValue.getDescriptionsSettoList  (see above)
        - ShoppingCartCalculationServiceImpl.calculate  (via ShoppingCartCalculationService)
          - OrderServiceImpl.calculateShoppingCartTotal  (via OrderService)
            - OrderServiceImpl.caculateShoppingCart
              - OrderSummary.setOrderSummaryType(OrderSummaryType.SHOPPINGCART)
              - shoppingcart.ShoppingCart.setPromoCode(null)
              - ShoppingCartServiceImpl.saveOrUpdate  (via ShoppingCartService)  (see above)
              - OrderServiceImpl.caculateOrder  (see above)
          - ShoppingCartCalculationServiceImpl.updateCartModel
            - ShoppingCartServiceImpl.saveOrUpdate  (via ShoppingCartService)  (see above)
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
  - JWTTokenUtil.getClaimFromToken
    - JWTTokenUtil.getAllClaimsFromToken
- EXT UserDetailsService.loadUserByUsername(username)
- JWTTokenUtil.canTokenBeRefreshed
  - JWTTokenUtil.getIssuedAtDateFromToken
    - JWTTokenUtil.getClaimFromToken  (see above)
  - JWTTokenUtil.isCreatedBeforeLastPasswordReset
  - JWTTokenUtil.isTokenExpired
    - JWTTokenUtil.getExpirationDateFromToken
      - JWTTokenUtil.getClaimFromToken  (see above)
  - JWTTokenUtil.ignoreTokenExpiration
    - JWTTokenUtil.getAudienceFromToken
      - JWTTokenUtil.getClaimFromToken  (see above)
- JWTTokenUtil.refreshToken
  - JWTTokenUtil.calculateExpirationDate
  - JWTTokenUtil.getAllClaimsFromToken
### GET /api/v1/auth/customer/{id}/cart -> ShoppingCartApi.getByCustomer
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- customer.CustomerFacadeImpl.authorize  (via v1.CustomerFacade)  (see above)
- shoppingCart.ShoppingCartFacadeImpl.get  (via v1.ShoppingCartFacade)  (see above)
### GET /api/v1/auth/orders -> OrderApi.list
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- ReadableCustomerPopulator.populate  (see above)
- facade.OrderFacadeImpl.getReadableOrderList  (via facade.OrderFacade)
  - facade.OrderFacadeImpl.getReadableOrderList
    - OrderServiceImpl.listByStore  (via OrderService)
      - OrderRepositoryImpl.listByStore  [SQL SELECT Order]  (via OrderRepositoryCustom)
    - LocaleUtils.getLocale  (see above)
    - ReadableList.setRecordsTotal(0)
    - ReadableOrderPopulator.populate
      - Currency.getCode
      - ReadableMerchantStorePopulator.populate
        - Currency.getCode
        - CountryServiceImpl.getCountriesMap  @Cacheable  (via CountryService)  (see above)
        - ReadableMerchantStorePopulator.populate  (see above)
        - MerchantStoreEntity.setRetailer(true)
        - ZoneServiceImpl.getZones  (via ZoneService)  (see above)
        - ImageFilePath.buildStoreLogoFilePath  (interface, 2 implementations)
          - AbstractimageFilePath.buildStoreLogoFilePath  (see above)
          - LocalImageFilePathUtils.buildStoreLogoFilePath  (see above)
        - DateUtil.formatDate
        - LanguageServiceImpl.getLanguagesMap  (via LanguageService)
          - LanguageServiceImpl.getLanguages
            - CacheUtils.getFromCache  (see above)
            - SalesManagerEntityServiceImpl.list
              - EXT JpaRepository.findAll()
            - CacheUtils.putInCache  (see above)
      - ReadableOrderPopulator.createTotal
    - facade.OrderFacadeImpl.populateOrderList
      - ReadableList.setRecordsTotal(0)
      - LocaleUtils.getLocale  (see above)
      - ReadableOrderPopulator.populate  (see above)
      - facade.OrderFacadeImpl.setOrderProductList
        - ReadableOrderProductPopulator.setimageUtils
        - ReadableOrderProductPopulator.populate
          - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
          - ProductServiceImpl.getBySku  (via ProductService)  (see above)
          - ReadableProductPopulator.setimageUtils
          - ReadableProductPopulator.populate
            - product.Product.getProductDescription  (see above)
            - ReadableProductPopulator.populateDescription
            - ReadableProductPopulator.type
              - ReadableProductPopulator.typeDescription
            - address.Address.setBillingAddress(true)
            - DateUtil.formatDate
            - AbstractimageFilePath.buildProductImageUtils  (via ImageFilePath)  (see above)
            - ReadableCategoryPopulator.populate
              - category.Category.getDescription
            - ReadableProductPopulator.createProperty
              - ProductOption.getDescriptionsSettoList  (see above)
            - ReadableProductPopulator.createOption
              - ProductOption.getDescriptionsSettoList  (see above)
            - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
            - AbstractimageFilePath.buildProductPropertyImageUtils  (via ImageFilePath)  (see above)
            - attribute.ProductOptionValue.setSortOrder(0)
            - attribute.ProductOptionValue.getDescriptionsSettoList  (see above)
            - ReadableProduct.setCanBePurchased(true)
            - PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
            - ReadableProduct.setDiscounted(true)
### GET /api/v1/auth/orders/{id} -> OrderApi.getOrder
- CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
- facade.OrderFacadeImpl.getReadableOrder  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)
    - OrderRepository.findOne [DB ORDERS]  [SQL SELECT Order]
  - facade.CustomerFacadeImpl.getCustomerById  (via facade.CustomerFacade)
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
    - facade.CustomerFacadeImpl.convertCustomerToReadableCustomer  (see above)
  - ReadableOrderPopulator.populate  (see above)
  - ReadableOrderProductPopulator.setimageUtils
  - ReadableOrderProductPopulator.populate  (see above)
### GET /api/v1/auth/refresh -> AuthenticateUserApi.refreshAndGetAuthenticationToken
- JWTTokenUtil.getUsernameFromToken  (see above)
- EXT UserDetailsService.loadUserByUsername(username)
- JWTTokenUtil.canTokenBeRefreshedWithGrace
  - JWTTokenUtil.getIssuedAtDateFromToken  (see above)
  - JWTTokenUtil.isCreatedBeforeLastPasswordResetWithGrace
    - JWTTokenUtil.addSeconds
  - JWTTokenUtil.isTokenExpiredWithGrace
    - JWTTokenUtil.getExpirationDateFromToken  (see above)
    - JWTTokenUtil.addSeconds
  - JWTTokenUtil.ignoreTokenExpiration  (see above)
- JWTTokenUtil.refreshToken  (see above)
### POST /api/v1/cart -> ShoppingCartApi.addToCart
- facade.ShoppingCartFacadeImpl.addToCart  (via facade.ShoppingCartFacade)
  - facade.ShoppingCartFacadeImpl.uniqueShoppingCartCode
  - facade.ShoppingCartFacadeImpl.readableShoppingCart
    - facade.ShoppingCartFacadeImpl.createCartItem
      - ProductServiceImpl.getBySku  (via ProductService)  (see above)
      - DateUtil.dateBeforeEqualsDate
      - ShoppingCartServiceImpl.populateShoppingCartItem  (via ShoppingCartService)  (see above)
      - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
      - shoppingcart.ShoppingCartItem.addAttributes
    - facade.ShoppingCartFacadeImpl.saveShoppingCart
      - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
    - ShoppingCartServiceImpl.getById  @Transactional  (via ShoppingCartService)  (see above)
    - ShoppingCartCalculationServiceImpl.calculate  (via ShoppingCartCalculationService)  (see above)
    - ReadableShoppingCartMapper.convert  (see above)
### GET /api/v1/cart/{code} -> ShoppingCartApi.getByCode
- facade.ShoppingCartFacadeImpl.getByCode  (via facade.ShoppingCartFacade)
  - ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
  - ReadableShoppingCartMapper.convert  (see above)
### PUT /api/v1/cart/{code} -> ShoppingCartApi.modifyCart
- facade.ShoppingCartFacadeImpl.modifyCart  (via facade.ShoppingCartFacade)
  - facade.ShoppingCartFacadeImpl.getCartModel
    - ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
  - facade.ShoppingCartFacadeImpl.modifyCart
    - facade.ShoppingCartFacadeImpl.createCartItem  (see above)
    - ShoppingCartServiceImpl.deleteShoppingCartItem  @Transactional  (via ShoppingCartService)
      - ShoppingCartItemRepository.findOne [DB SHOPPING_CART_ITEM]  [SQL SELECT ShoppingCartItem]
      - ShoppingCartAttributeRepository.deleteById [DB SHOPPING_CART_ATTR_ITEM]
      - ShoppingCartItemRepository.deleteById [DB SHOPPING_CART_ITEM]  [SQL DELETE ShoppingCartItem]
    - facade.ShoppingCartFacadeImpl.saveShoppingCart  (see above)
    - ShoppingCartServiceImpl.getById  @Transactional  (via ShoppingCartService)  (see above)
    - ShoppingCartCalculationServiceImpl.calculate  (via ShoppingCartCalculationService)  (see above)
    - ReadableShoppingCartMapper.convert  (see above)
### POST /api/v1/cart/{code}/checkout -> OrderApi.checkout
- ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
- CredentialsServiceImpl.validateCredentials  (via CredentialsService)
- facade.CustomerFacadeImpl.populateCustomerModel  (via facade.CustomerFacade)
  - CustomerPopulator.populate  (see above)
  - CustomerServiceImpl.saveOrUpdate  (via CustomerService)  (see above)
- customer.Customer.setAnonymous(false)
- facade.CustomerFacadeImpl.checkIfUserExists  (via facade.CustomerFacade)  (see above)
- facade.OrderFacadeImpl.processOrder  (via facade.OrderFacade)  (see above)
- LocaleUtils.getLocale  (see above)
- order.OrderFacadeImpl.orderConfirmation  (via v1.OrderFacade)  (see above)
### POST /api/v1/cart/{code}/multi -> ShoppingCartApi.modifyCart
- facade.ShoppingCartFacade.modifyCartMulti  (interface, 2 implementations)
  - facade.ShoppingCartFacadeImpl.modifyCartMulti
    - facade.ShoppingCartFacadeImpl.createCartItems
      - facade.ShoppingCartFacadeImpl.fetchProduct
        - ProductServiceImpl.getBySku  (via ProductService)  (see above)
      - ShoppingCartServiceImpl.populateShoppingCartItem  (via ShoppingCartService)  (see above)
      - DateUtil.dateBeforeEqualsDate
      - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
      - shoppingcart.ShoppingCartItem.addAttributes
    - ShoppingCartServiceImpl.deleteShoppingCartItem  @Transactional  (via ShoppingCartService)  (see above)
    - facade.ShoppingCartFacadeImpl.saveShoppingCart  (see above)
    - ShoppingCartServiceImpl.getById  @Transactional  (via ShoppingCartService)  (see above)
    - ShoppingCartCalculationServiceImpl.calculate  (via ShoppingCartCalculationService)  (see above)
    - ReadableShoppingCartMapper.convert  (see above)
  - facade.ShoppingCartFacadeImpl.modifyCartMulti
    - facade.ShoppingCartFacadeImpl.getCartModel  (see above)
    - facade.ShoppingCartFacadeImpl.modifyCartMulti  (see above)
### POST /api/v1/cart/{code}/payment/init -> OrderPaymentApi.init
- ShoppingCartServiceImpl.getByCode  @Transactional  (via ShoppingCartService)  (see above)
- PersistablePaymentPopulator.populate  (see above)
- PaymentServiceImpl.initTransaction  (via PaymentService)  (see above)
- ReadableTransactionPopulator.populate  (see above)
### DELETE /api/v1/cart/{code}/product/{sku} -> ShoppingCartApi.deleteCartItem
- facade.ShoppingCartFacadeImpl.removeShoppingCartItem  (via facade.ShoppingCartFacade)
  - facade.ShoppingCartFacadeImpl.getCartModel  (see above)
  - facade.ShoppingCartFacadeImpl.getEntryToUpdate
  - ShoppingCartServiceImpl.deleteShoppingCartItem  @Transactional  (via ShoppingCartService)  (see above)
  - ShoppingCartServiceImpl.saveOrUpdate  (via ShoppingCartService)  (see above)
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
  - OrderServiceImpl.caculateOrder  (see above)
- ReadableOrderSummaryPopulator.populate  (see above)
### GET /api/v1/category -> CategoryApi.list
- CategoryFacadeImpl.getCategoryHierarchy  (via CategoryFacade)
  - MerchantStoreServiceImpl.getParent  (via MerchantStoreService)
    - MerchantStoreServiceImpl.getByCode  (see above)
    - MerchantRepository.getById [DB MERCHANT_STORE]  [SQL SELECT MerchantStore]
  - CategoryServiceImpl.getListByDepthFilterByFeatured  (via CategoryService)
    - CategoryRepository.findByDepthFilterByFeatured [DB CATEGORY]  [SQL SELECT Category]
  - ReadableList.setTotalPages(1)
  - CategoryServiceImpl.getListByDepth  (via CategoryService)
    - PageableCategoryRepository.listByStore [DB CATEGORY]  [SQL SELECT Category]
  - ReadableCategoryMapper.convert  (see above)
### GET /api/v1/category/product/{ProductId} -> CategoryApi.list
- CategoryFacadeImpl.listByProduct  (via CategoryFacade)
  - CategoryServiceImpl.getByProductId  (via CategoryService)
    - CategoryRepositoryImpl.listByProduct  [SQL SELECT Product]  (via CategoryRepositoryCustom)
  - ReadableCategoryMapper.convert  (see above)
  - ReadableList.setTotalPages(1)
### GET /api/v1/category/{friendlyUrl} -> CategoryApi.getByfriendlyUrl
- CategoryFacadeImpl.getCategoryByFriendlyUrl  (via CategoryFacade)
  - CategoryServiceImpl.getBySeUrl  (via CategoryService)
    - CategoryRepository.findByFriendlyUrl [DB CATEGORY]  [SQL SELECT Category]
  - ReadableCategoryPopulator.populate  (see above)
### GET /api/v1/category/{id} -> CategoryApi.get
- CategoryFacadeImpl.getById  (via CategoryFacade)
  - CategoryFacadeImpl.getCategoryById
    - CategoryServiceImpl.getOneByLanguage  (via CategoryService)
      - CategoryRepository.findByIdAndLanguage [DB CATEGORY]  [SQL SELECT Category]
  - CategoryFacadeImpl.getById
    - CategoryServiceImpl.getById  (via CategoryService)
      - CategoryRepository.findByIdAndStore [DB CATEGORY]  [SQL SELECT Category]
      - CategoryDescriptionRepository.listByCategoryId [DB CATEGORY_DESCRIPTION]  [SQL SELECT CategoryDescription]
  - ReadableCategoryMapper.convert  (see above)
  - CategoryFacadeImpl.getListByLineage
    - CategoryServiceImpl.getListByLineage  (via CategoryService)
      - CategoryRepository.findByLineage [DB CATEGORY]  [SQL SELECT Category]
    - ServiceException.getMessage
  - CategoryFacadeImpl.addChildToParent
### GET /api/v1/category/{id}/manufacturer -> ProductManufacturerApi.list
- ManufacturerFacadeImpl.getByProductInCategory  (via ManufacturerFacade)
  - CategoryServiceImpl.getById  (via CategoryService)  (see above)
  - ManufacturerServiceImpl.listByProductsInCategory  (via ManufacturerService)
    - ManufacturerRepository.findByProductInCategoryId [DB MANUFACTURER]  [SQL SELECT Category,Product]
  - Mapper.convert  (interface, 42 implementations: PersistableCatalogCategoryEntryMapper, PersistableCatalogMapper, PersistableInventoryMapper, PersistableOptinMapper, PersistableProductAttributeMapper, PersistableProductAvailabilityMapper, ...)
### GET /api/v1/config -> PublicConfigsApi.getConfig
- MerchantConfigurationFacadeImpl.getMerchantConfig  (via MerchantConfigurationFacade)
  - MerchantConfigurationFacadeImpl.getMerchantConfig
    - MerchantConfigurationServiceImpl.getMerchantConfig  (via MerchantConfigurationService)
      - MerchantConfigurationRepository.findByMerchantStoreAndKey [DB MERCHANT_CONFIGURATION]  [SQL SELECT MerchantConfiguration]
  - MerchantConfigurationFacadeImpl.getConfigValue
    - MerchantConfigurationFacadeImpl.getMerchantConfiguration
      - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
  - Configs.setDisplayShipping(false)
### POST /api/v1/contact -> ContactApi.contact
- LanguageServiceImpl.toLocale  (via LanguageService)  (see above)
- EmailTemplatesUtils.sendContactEmail  @Async
  - EmailUtils.createEmailObjectsMap  (see above)
  - LabelUtils.getMessage  (see above)
  - LabelUtils.getMessage  (see above)
  - Email.setTemplateName(EmailConstants.EMAIL_CONTACT_TMPL)
  - EmailServiceImpl.sendHtmlEmail  (via EmailService)  (see above)
### GET /api/v1/content/boxes -> ContentApi.boxes
- ContentFacadeImpl.getContentBoxes  (via ContentFacade)
  - ContentServiceImpl.listByType  (via ContentService)
    - PageContentRepository.findByContentType [DB MERCHANT_STORE]  [SQL SELECT Content]
  - ContentFacadeImpl.convertContentToReadableContentBox
    - ContentFacadeImpl.setDescription
      - ContentFacadeImpl.findAppropriateContentDescription
      - ContentFacadeImpl.contentDescription
    - ContentFacadeImpl.contentDescription  (see above)
### GET /api/v1/content/boxes/{code} -> ContentApi.getBoxByCode
- ContentFacadeImpl.getContentBox  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)
    - ContentRepository.findByCode [DB CONTENT]  [SQL SELECT Content]
  - ContentFacadeImpl.findAppropriateContentDescription  (see above)
  - ContentFacadeImpl.contentDescription  (see above)
  - ContentFacadeImpl.fixContentDescription
  - ContentServiceImpl.getByCode  (via ContentService)
    - ContentRepository.findByCode [DB CONTENT]  [SQL SELECT Content]
### DELETE /api/v1/content/folder -> ContentApi.addFolder
- (no project calls)
### GET /api/v1/content/images -> ContentApi.images
- ContentFacadeImpl.getContentFolder  (via ContentFacade)
  - ContentServiceImpl.getContentFilesNames  (via ContentService)
    - FileGet.getFileNames  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
  - ContentFacadeImpl.convertToContentImage
    - ContentFacadeImpl.absolutePath
      - ImageFilePath.buildStaticImageUtils  (interface, 2 implementations)
        - AbstractimageFilePath.buildStaticImageUtils
          - AbstractimageFilePath.getBasePath  (interface, 3 implementations)
            - CloudFilePathUtils.getBasePath
            - ImageFilePathUtils.getBasePath
            - LocalImageFilePathUtils.getBasePath  (see above)
        - CloudFilePathUtils.buildStaticImageUtils
          - CloudFilePathUtils.getBasePath
  - ServiceException.getMessage
### GET /api/v1/content/images/download -> ContentAdministrationApi.download
- (no project calls)
### GET /api/v1/content/pages/name/{name} -> ContentApi.pageByName
- ContentFacadeImpl.getContentPageByName  (via ContentFacade)
  - ContentServiceImpl.getBySeUrl  (via ContentService)
    - ContentRepositoryImpl.getBySeUrl  [SQL SELECT Content]  (via ContentRepositoryCustom)
      - content.Content.getDescription
  - ContentFacadeImpl.contentDescriptionToReadableContent
    - FilePathUtils.buildStaticFilePath
### GET /api/v1/content/pages/{code} -> ContentApi.page
- ContentFacadeImpl.getContentPage  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentToReadableContentPage
    - ContentFacadeImpl.findAppropriateContentDescription  (see above)
    - ContentFacadeImpl.contentDescription  (see above)
  - ServiceException.getMessage
### GET /api/v1/content/summary -> ContentApi.pagesSummary
- (no project calls)
### GET /api/v1/country -> ReferencesApi.getCountry
- StoreFacadeImpl.getByCode  (via StoreFacade)  (see above)
- CountryFacadeImpl.getListCountryZones  (via CountryFacade)
  - CountryFacadeImpl.getListOfCountryZones
    - CountryServiceImpl.listCountryZones  (via CountryService)
      - CountryRepository.listCountryZonesByLanguage [DB COUNTRY]  [SQL SELECT Country]
  - CountryFacadeImpl.convertToReadableCountry
    - ReadableCountryPopulator.populate
### GET /api/v1/currency -> ReferencesApi.getCurrency
- CurrencyFacadeImpl.getList  (via CurrencyFacade)
  - SalesManagerEntityServiceImpl.list  (via SalesManagerEntityService)  (see above)
### POST /api/v1/customer/login -> AuthenticateCustomerApi.authenticate
- EXT AuthenticationManager.authenticate( new UsernamePasswordAuthenticationToken( authenticationRequest.getUse)
- EXT UserDetailsService.loadUserByUsername(authenticationRequest.getUsername())
- JWTTokenUtil.generateToken
  - JWTTokenUtil.doGenerateToken
    - JWTTokenUtil.calculateExpirationDate
  - JWTTokenUtil.generateAudience
### POST /api/v1/customer/password/reset/request -> ResetCustomerPasswordApi.passwordResetRequest
- customer.CustomerFacadeImpl.requestPasswordReset  (via v1.CustomerFacade)
  - CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
  - DateUtil.addDaysToCurrentDate
  - CustomerServiceImpl.saveOrUpdate  (via CustomerService)  (see above)
  - FilePathUtils.buildBaseUrl
    - FilePathUtils.normalizePath
    - FilePathUtils.getScheme
      - FilePathUtils.validUrl
  - customer.CustomerFacadeImpl.resetPasswordRequest  @Async
    - EmailUtils.createEmailObjectsMap  (see above)
    - LabelUtils.getMessage  (see above)
    - LabelUtils.getMessage  (see above)
    - EmailServiceImpl.sendHtmlEmail  (via EmailService)  (see above)
  - LanguageServiceImpl.toLocale  (via LanguageService)  (see above)
### POST /api/v1/customer/register -> AuthenticateCustomerApi.register
- facade.CustomerFacadeImpl.checkIfUserExists  (via facade.CustomerFacade)  (see above)
- facade.CustomerFacadeImpl.registerCustomer  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.userExist
    - CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
  - facade.CustomerFacadeImpl.getCustomerModel
    - CustomerPopulator.populate  (see above)
    - EXT PasswordEncoder.encode(customer.getPassword())
    - facade.CustomerFacadeImpl.setCustomerModelDefaultProperties
      - EXT PasswordEncoder.encode(password)
      - facade.CustomerFacadeImpl.getListOfGroups
        - GroupServiceImpl.listGroup  (via GroupService)
          - GroupRepository.findByType [DB SM_GROUP]  [SQL SELECT Group]
  - CustomerServiceImpl.saveOrUpdate  (via CustomerService)  (see above)
- EXT AuthenticationManager.authenticate( new UsernamePasswordAuthenticationToken( customer.getUserName(), cust)
- EXT UserDetailsService.loadUserByUsername(customer.getUserName())
- JWTTokenUtil.generateToken  (see above)
### POST /api/v1/customer/{store}/password/{token} -> ResetCustomerPasswordApi.changePassword
- customer.CustomerFacadeImpl.resetPassword  (via v1.CustomerFacade)
  - customer.CustomerFacadeImpl.verifyCustomerLink
    - CustomerServiceImpl.getByPasswordResetToken  (via CustomerService)
      - CustomerRepository.findByResetPasswordToken [DB CUSTOMER]  [SQL SELECT Customer]
    - DateUtil.dateBeforeEqualsDate
  - EXT PasswordEncoder.encode(password)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### GET /api/v1/customer/{store}/reset/{token} -> ResetCustomerPasswordApi.passwordResetVerify
- customer.CustomerFacadeImpl.verifyPasswordRequestToken  (via v1.CustomerFacade)
  - customer.CustomerFacadeImpl.verifyCustomerLink  (see above)
### POST /api/v1/customers/{id}/cart -> ShoppingCartApi.addToCart
- (no project calls)
### GET /api/v1/customers/{id}/reviews -> CustomerReviewApi.getAll
- facade.CustomerFacadeImpl.getAllCustomerReviewsByReviewed  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getCustomerById
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - CustomerReviewServiceImpl.getByReviewedCustomer  (via CustomerReviewService)
    - CustomerReviewRepository.findByReviewed [DB CUSTOMER_REVIEW]  [SQL SELECT CustomerReview]
  - facade.CustomerFacadeImpl.convertCustomerReviewToReadableCustomerReview
    - ReadableCustomerReviewPopulator.populate
      - DateUtil.formatDate
### GET /api/v1/languages -> ReferencesApi.getLanguages
- LanguageFacadeImpl.getLanguages  (via LanguageFacade)
  - LanguageServiceImpl.getLanguages  (via LanguageService)  (see above)
### GET /api/v1/manufacturer/{id} -> ProductManufacturerApi.get
- ManufacturerFacadeImpl.getManufacturer  (via ManufacturerFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - ReadableManufacturerPopulator.populate
    - ReadableManufacturerPopulator.populateDescription
### GET /api/v1/manufacturers -> ProductManufacturerApi.list
- ManufacturerFacadeImpl.getAllManufacturers  (via ManufacturerFacade)
  - ManufacturerServiceImpl.count  (via ManufacturerService)
    - ManufacturerRepository.count [DB MANUFACTURER]  [SQL SELECT Manufacturer]
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)
    - ManufacturerRepository.findByStoreAndLanguage [DB MANUFACTURER]  [SQL SELECT Manufacturer]
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)
    - ManufacturerRepository.findByStore [DB MANUFACTURER]  [SQL SELECT Manufacturer]
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)
    - PageableManufacturerRepository.findByStore [DB MANUFACTURER]  [SQL SELECT Manufacturer]
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)
    - PageableManufacturerRepository.findByStore [DB MANUFACTURER]  [SQL SELECT Manufacturer]
  - ReadableManufacturerPopulator.populate  (see above)
### GET /api/v1/measures -> ReferencesApi.measures
- (no project calls)
### POST /api/v1/newsletter -> CustomerNewsletterApi.create
- facade.CustomerFacadeImpl.optinCustomer  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getOptinByCode
    - OptinServiceImpl.getOptinByCode  (via OptinService)
      - OptinRepository.findByMerchantAndCode [DB OPTIN]  [SQL SELECT Optin]
  - facade.CustomerFacadeImpl.getCustomerOptinByEmailAddress
    - CustomerOptinServiceImpl.findByEmailAddress  (via CustomerOptinService)
      - CustomerOptinRepository.findByMerchantAndCodeAndEmail [DB CUSTOMER_OPTIN]  [SQL SELECT CustomerOptin]
  - facade.CustomerFacadeImpl.saveCustomerOption
    - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### DELETE /api/v1/newsletter/{email} -> CustomerNewsletterApi.delete
- (no project calls)
### PUT /api/v1/newsletter/{email} -> CustomerNewsletterApi.update
- (no project calls)
### POST /api/v1/private/catalog -> CatalogApi.createCatalog
- CatalogFacadeImpl.saveCatalog  (via CatalogFacade)
  - PersistableCatalogMapper.convert
    - PersistableCatalogMapper.merge
  - CatalogFacadeImpl.uniqueCatalog
    - CatalogServiceImpl.existByCode  (via CatalogService)
      - CatalogRepository.existsByCode [DB CATALOG]  [SQL SELECT Catalog]
  - CatalogServiceImpl.saveOrUpdate  (via CatalogService)
    - CatalogRepository.save [DB CATALOG]
  - CatalogServiceImpl.getByCode  (via CatalogService)
    - CatalogRepository.findByCode [DB CATALOG]  [SQL SELECT Catalog]
  - ReadableCatalogMapper.convert
    - ReadableCatalogMapper.merge
      - ReadableCatalogMapper.isPositive
      - StoreFacadeImpl.getByCode  (via StoreFacade)
        - StoreFacadeImpl.getMerchantStoreByCode
          - StoreFacadeImpl.get  (see above)
        - StoreFacadeImpl.convertMerchantStoreToReadableMerchantStore
          - ReadableMerchantStorePopulator.populate  (see above)
      - ReadableCatalogMapper.processCategory
        - ReadableCatalogMapper.processCategory  (see above)
        - ReadableCatalogMapper.toReadableCategory
          - ReadableCategoryMapper.convert  (see above)
### GET /api/v1/private/catalog/unique -> CatalogApi.exists
- CatalogFacadeImpl.uniqueCatalog  (via CatalogFacade)  (see above)
### POST /api/v1/private/catalog/{id} -> CatalogApi.addCatalogEntry
- CatalogFacadeImpl.getCatalog  (via CatalogFacade)
  - CatalogServiceImpl.getById  (via CatalogService)
    - CatalogRepository.findById [DB CATALOG]  [SQL SELECT Catalog]
  - ReadableCatalogMapper.convert  (see above)
- CatalogFacadeImpl.addCatalogEntry  (via CatalogFacade)
  - CatalogServiceImpl.getByCode  (via CatalogService)  (see above)
  - Mapper.convert  (interface, 42 implementations: PersistableCatalogCategoryEntryMapper, PersistableCatalogMapper, PersistableInventoryMapper, PersistableOptinMapper, PersistableProductAttributeMapper, PersistableProductAvailabilityMapper, ...)
  - CatalogEntryServiceImpl.add  (via CatalogEntryService)
    - CatalogEntryRepository.save [DB CATALOG_ENTRY]
  - ReadableCatalogCategoryEntryMapper.convert
    - ReadableCatalogCategoryEntryMapper.merge
      - ReadableCategoryMapper.convert  (see above)
### DELETE /api/v1/private/catalog/{id} -> CatalogApi.deleteCatalog
- CatalogFacadeImpl.deleteCatalog  (via CatalogFacade)
  - CatalogServiceImpl.getById  (via CatalogService)  (see above)
  - CatalogServiceImpl.delete  (via CatalogService)
    - CatalogRepository.delete [DB CATALOG]
### GET /api/v1/private/catalog/{id} -> CatalogApi.getCatalog
- CatalogFacadeImpl.getCatalog  (via CatalogFacade)  (see above)
### PATCH /api/v1/private/catalog/{id} -> CatalogApi.updateCatalog
- CatalogFacadeImpl.updateCatalog  (via CatalogFacade)
  - CatalogServiceImpl.getById  (via CatalogService)  (see above)
  - CatalogServiceImpl.saveOrUpdate  (via CatalogService)  (see above)
### GET /api/v1/private/catalog/{id}/entry -> CatalogApi.getCatalogEntry
- CatalogFacadeImpl.listCatalogEntry  (via CatalogFacade)
  - CatalogServiceImpl.getById  (via CatalogService)  (see above)
  - CatalogEntryServiceImpl.list  (via CatalogEntryService)
    - PageableCatalogEntryRepository.listByCatalog [DB CATALOG_ENTRY]  [SQL SELECT CatalogCategoryEntry]
  - ReadableCatalogCategoryEntryMapper.convert  (see above)
  - ReadableEntityUtil.createReadableList
- CatalogApi.catalogEntryFilter
### DELETE /api/v1/private/catalog/{id}/entry/{entryId} -> CatalogApi.removeCatalogEntry
- CatalogFacadeImpl.removeCatalogEntry  (via CatalogFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/catalogs -> CatalogApi.getCatalogs
- CatalogFacadeImpl.getListCatalogs  (via CatalogFacade)
  - CatalogServiceImpl.getCatalogs  (via CatalogService)
    - PageableCatalogRepository.listByStore [DB CATALOG]  [SQL SELECT Catalog]
  - ReadableCatalogMapper.convert  (see above)
  - ReadableEntityUtil.createReadableList  (see above)
### POST /api/v1/private/category -> CategoryApi.create
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)
  - UserFacadeImpl.findByUserName
    - UserFacadeImpl.getByUserName
      - UserServiceImpl.getByUserName  (via UserService)
        - UserRepository.findByUserName [DB USERS]  [SQL SELECT User]
    - UserFacadeImpl.convertUserToReadableUser
      - ReadableUserPopulator.populate
        - DateUtil.formatLongDate
        - UserEntity.setDefaultLanguage(Constants.DEFAULT_LANGUAGE)
      - UserFacadeImpl.findPermissionsByGroups
        - UserFacadeImpl.getPermissionsByIds
          - PermissionServiceImpl.getPermissions  (via PermissionService)
            - PermissionRepository.findByGroups [DB PERMISSION]  [SQL SELECT Permission]
        - UserFacadeImpl.convertPermissionToReadablePermission
  - LanguageServiceImpl.defaultLanguage  (via LanguageService)
    - LanguageServiceImpl.toLanguage
      - LanguageServiceImpl.getLanguagesMap  (see above)
- CategoryFacadeImpl.saveCategory  (via CategoryFacade)
  - CategoryFacadeImpl.populateCategory
    - PersistableCategoryPopulator.populate
      - category.Category.setParent(null)
      - category.Category.setDepth(0)
      - CategoryServiceImpl.getByCode  (via CategoryService)
        - CategoryRepository.findByCode [DB CATEGORY]  [SQL SELECT Category]
      - CategoryServiceImpl.getById  (via CategoryService)  (see above)
      - PersistableCategoryPopulator.populate  (see above)
      - PersistableCategoryPopulator.buildDescription
        - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - CategoryFacadeImpl.saveCategory
    - CategoryServiceImpl.saveOrUpdate  (via CategoryService)
      - SalesManagerEntityServiceImpl.update  (see above)
      - CategoryServiceImpl.create
        - SalesManagerEntityServiceImpl.create  (see above)
        - CategoryServiceImpl.getById  (see above)
        - SalesManagerEntityServiceImpl.update  (see above)
    - CategoryFacadeImpl.saveCategory  (see above)
### GET /api/v1/private/category/unique -> CategoryApi.exists
- CategoryFacadeImpl.existByCode  (via CategoryFacade)
  - CategoryServiceImpl.getByCode  (via CategoryService)
    - CategoryRepository.findByCode [DB CATEGORY]  [SQL SELECT Category]
### DELETE /api/v1/private/category/{id} -> CategoryApi.delete
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- CategoryFacadeImpl.deleteCategory  (via CategoryFacade)
  - CategoryFacadeImpl.getOne
    - CategoryServiceImpl.getById  (via CategoryService)  (see above)
  - CategoryFacadeImpl.deleteCategory
    - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PUT /api/v1/private/category/{id} -> CategoryApi.update
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- CategoryFacadeImpl.saveCategory  (via CategoryFacade)  (see above)
### PUT /api/v1/private/category/{id}/move/{parent} -> CategoryApi.move
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- CategoryFacadeImpl.move  (via CategoryFacade)
  - CategoryServiceImpl.getById  (via CategoryService)  (see above)
  - CategoryServiceImpl.addChild  (via CategoryService)
    - category.Category.setParent(null)
    - category.Category.setDepth(0)
    - CategoryServiceImpl.getById  (see above)
    - SalesManagerEntityServiceImpl.update  (see above)
    - CategoryServiceImpl.getListByLineage  (see above)
    - CategoryServiceImpl.addChild  (see above)
  - AuditSection.setModifiedBy
### PATCH /api/v1/private/category/{id}/visible -> CategoryApi.updateVisible
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- CategoryFacadeImpl.setVisible  (via CategoryFacade)
  - CategoryFacadeImpl.getById  (see above)
  - CategoryServiceImpl.saveOrUpdate  (via CategoryService)  (see above)
### POST /api/v1/private/configurations/payment -> ConfigurationsApi.create
- (no project calls)
### GET /api/v1/private/configurations/payment -> ConfigurationsApi.listPaymentConfigurations
- (no project calls)
### GET /api/v1/private/configurations/shipping -> ConfigurationsApi.listShippingConfigurations
- (no project calls)
### DELETE /api/v1/private/content -> ContentApi.deleteFile
- ContentFacadeImpl.delete  (via ContentFacade)
  - ContentServiceImpl.removeFile  (via ContentService)
    - FileRemove.removeFile  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
### GET /api/v1/private/content/any/{code} -> ContentApi.content
- ContentFacadeImpl.getContent  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentToReadableContentFull
    - ContentFacadeImpl.createContentDescriptionEntitys
      - ContentFacadeImpl.create
### POST /api/v1/private/content/box -> ContentApi.createBox
- ContentFacadeImpl.saveContentBox  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentBoxToContent
    - ContentFacadeImpl.buildDescriptions
      - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
    - content.Content.setContentType(ContentType.BOX)
  - ContentServiceImpl.saveOrUpdate  (via ContentService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.save  (see above)
### GET /api/v1/private/content/box/{code}/exists -> ContentApi.boxExists
- ContentFacadeImpl.codeExist  (via ContentFacade)
  - ContentServiceImpl.exists  (via ContentService)
    - ContentRepository.findByCodeAndType [DB CONTENT]  [SQL SELECT Content]
### DELETE /api/v1/private/content/box/{id} -> ContentApi.deleteBox
- ContentFacadeImpl.delete  (via ContentFacade)
  - ContentServiceImpl.getById  (via ContentService)
    - ContentRepository.findOne [DB CONTENT]  [SQL SELECT Content]
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
  - ServiceException.getMessage
### PUT /api/v1/private/content/box/{id} -> ContentApi.updateBox
- ContentFacadeImpl.updateContentBox  (via ContentFacade)
  - ContentServiceImpl.getById  (via ContentService)
    - ContentRepository.findOne [DB CONTENT]  [SQL SELECT Content]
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
  - ContentServiceImpl.addContentFile  (via ContentService)
    - ContentServiceImpl.addFile
      - FilePut.addFile  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
    - StaticContentFile.setFileContentType(FileContentType.IMAGE)
    - ContentServiceImpl.addImage
      - FilePut.addFile  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
### DELETE /api/v1/private/content/images/remove -> ContentAdministrationApi.remove
- ContentFacadeImpl.delete  (via ContentFacade)  (see above)
- ContentAdministrationApi.FileStatus.setSuccess(false)
### POST /api/v1/private/content/images/rename -> ContentAdministrationApi.rename
- ContentFacadeImpl.renameFile  (via ContentFacade)
  - ContentServiceImpl.renameFile  (via ContentService)
    - FileGet.getFile  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
    - FileRemove.removeFile  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
    - FilePut.addFile  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
  - ServiceException.getMessage
- ContentAdministrationApi.FileStatus.setSuccess(false)
### GET /api/v1/private/content/list -> ContentAdministrationApi.list
- ContentAdministrationApi.decodeContentPath
- ContentFacadeImpl.getContentFolder  (via ContentFacade)  (see above)
- ContentAdministrationApi.convertToImageFile
  - ContentAdministrationApi.ImageFile.setDir(false)
  - ImageFilePath.buildStaticImageUtils  (interface, 2 implementations)
    - AbstractimageFilePath.buildStaticImageUtils  (see above)
    - CloudFilePathUtils.buildStaticImageUtils  (see above)
  - ContentAdministrationApi.ImageFile.setPath("image.png")
  - ContentAdministrationApi.ImageFile.setSize(null)
### POST /api/v1/private/content/page -> ContentApi.createPage
- ContentFacadeImpl.saveContentPage  (via ContentFacade)
  - ContentServiceImpl.getByCode  (via ContentService)  (see above)
  - ContentFacadeImpl.convertContentPageToContent
    - ContentFacadeImpl.buildDescriptions  (see above)
    - content.Content.setContentType(ContentType.PAGE)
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
  - ContentServiceImpl.listByType  (via ContentService)
    - ContentRepository.findByTypes [DB CONTENT]  [SQL SELECT Content]
  - ContentFacadeImpl.convertContentToReadableContentEntity
    - ContentFacadeImpl.create  (see above)
    - content.Content.getDescription  (see above)
### POST /api/v1/private/customer -> CustomerApi.create
- facade.CustomerFacadeImpl.create  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.userExist  (see above)
  - facade.CustomerFacadeImpl.convertPersistableCustomerToCustomer
    - CustomerPopulator.populate  (see above)
    - facade.CustomerFacadeImpl.getListOfGroups  (see above)
  - facade.CustomerFacadeImpl.setCustomerModelDefaultProperties  (see above)
  - facade.CustomerFacadeImpl.saveCustomer  (see above)
  - facade.CustomerFacadeImpl.notifyNewCustomer  @Async
    - LocaleUtils.getLocale  (see above)
    - CoreConfiguration.getProperty
    - EmailTemplatesUtils.sendRegistrationEmail  @Async
      - EmailUtils.createEmailObjectsMap  (see above)
      - LabelUtils.getMessage  (see above)
      - FilePathUtils.buildCustomerUri  (see above)
      - LabelUtils.getMessage  (see above)
      - FilePathUtils.buildStoreUri  (see above)
      - Email.setTemplateName(EmailConstants.EMAIL_CUSTOMER_TPL)
      - EmailServiceImpl.sendHtmlEmail  (via EmailService)  (see above)
  - facade.CustomerFacadeImpl.convertCustomerToReadableCustomer  (see above)
### GET /api/v1/private/customer/profile -> CustomerApi.getAuthUser
- facade.CustomerFacadeImpl.getCustomerByNick  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getByNick
    - CustomerServiceImpl.getByNick  (via CustomerService)  (see above)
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
  - CustomerServiceImpl.getListByStore  (via CustomerService)
    - CustomerRepositoryImpl.listByStore  [SQL SELECT Customer]  (via CustomerRepositoryCustom)
  - facade.CustomerFacadeImpl.convertCustomerListToReadableCustomerList
    - facade.CustomerFacadeImpl.convertCustomerToReadableCustomer  (see above)
### POST /api/v1/private/customers/{id}/reviews -> CustomerReviewApi.create
- facade.CustomerFacadeImpl.createCustomerReview  (via facade.CustomerFacade)
  - CustomerReviewServiceImpl.getByReviewerAndReviewed  (via CustomerReviewService)
    - CustomerReviewRepository.findByRevieweAndReviewed [DB CUSTOMER_REVIEW]  [SQL SELECT CustomerReview]
  - facade.CustomerFacadeImpl.saveOrUpdateCustomerReview
    - facade.CustomerFacadeImpl.convertPersistableCustomerReviewToCustomerReview
      - PersistableCustomerReviewPopulator.populate
        - DateUtil.formatDate
        - DateUtil.getDate
        - Entity.setId(null)
        - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
        - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
        - Description.setName("-")
    - facade.CustomerFacadeImpl.createReview
      - SalesManagerEntityService.create  (interface, 6 implementations: CategoryServiceImpl, CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl, TransactionServiceImpl)
### DELETE /api/v1/private/customers/{id}/reviews/{reviewId} -> CustomerReviewApi.delete
- facade.CustomerFacadeImpl.deleteCustomerReview  (via facade.CustomerFacade)
  - facade.CustomerFacadeImpl.getCustomerReviewById
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - facade.CustomerFacadeImpl.deleteCustomerReview
    - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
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
  - PersistableManufacturerPopulator.populate
    - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - ManufacturerServiceImpl.saveOrUpdate  (via ManufacturerService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.create  (see above)
### GET /api/v1/private/manufacturer/unique -> ProductManufacturerApi.exists
- ManufacturerFacadeImpl.manufacturerExist  (via ManufacturerFacade)
  - ManufacturerServiceImpl.getByCode  (via ManufacturerService)
    - ManufacturerRepository.findByCodeAndMerchandStore [DB MANUFACTURER]  [SQL SELECT Manufacturer]
### DELETE /api/v1/private/manufacturer/{id} -> ProductManufacturerApi.delete
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ManufacturerFacadeImpl.deleteManufacturer  (via ManufacturerFacade)
  - ManufacturerServiceImpl.delete  (via ManufacturerService)
    - ManufacturerServiceImpl.getById
      - ManufacturerRepository.findOne [DB MANUFACTURER]  [SQL SELECT Manufacturer]
    - SalesManagerEntityServiceImpl.delete  (see above)
### PUT /api/v1/private/manufacturer/{id} -> ProductManufacturerApi.update
- ManufacturerFacadeImpl.saveOrUpdateManufacturer  (via ManufacturerFacade)  (see above)
### GET /api/v1/private/manufacturers -> ProductManufacturerApi.listByStore
- ManufacturerFacadeImpl.listByStore  (via ManufacturerFacade)
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)  (see above)
  - ManufacturerServiceImpl.listByStore  (via ManufacturerService)  (see above)
  - ReadableManufacturerPopulator.populate  (see above)
### GET /api/v1/private/marketplace/{store} -> MarketPlaceApi.marketPlace
- LanguageUtils.getServiceLanguage
  - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - LanguageServiceImpl.defaultLanguage  (via LanguageService)  (see above)
- MarketPlaceFacadeImpl.get  (via MarketPlaceFacade)
  - StoreFacadeImpl.getByCode  (via StoreFacade)  (see above)
  - MarketPlaceFacadeImpl.createReadableMarketPlace
### GET /api/v1/private/merchant/{code}/children -> MerchantStoreApi.children
- MerchantStoreApi.getUserFromRequest
- MerchantStoreApi.validateUserPermission
  - UserFacadeImpl.authorizedStore  (via UserFacade)
    - UserFacadeImpl.findByUserName  (see above)
    - LanguageServiceImpl.defaultLanguage  (via LanguageService)  (see above)
    - UserServiceImpl.findByStore  (via UserService)
      - UserRepository.findOne [DB USERS]  [SQL SELECT User]
      - MerchantStoreServiceImpl.isStoreInGroup  (via MerchantStoreService)
        - MerchantStoreServiceImpl.getByCode  (see above)
        - MerchantRepository.listByGroup [DB MERCHANT_STORE]
    - UserServiceImpl.getByUserName  (via UserService)  (see above)
    - MerchantStoreServiceImpl.getParent  (via MerchantStoreService)  (see above)
- StoreFacadeImpl.getChildStores  (via StoreFacade)
  - StoreFacadeImpl.getByCode
    - StoreFacadeImpl.getMerchantStoreByCode  (see above)
  - MerchantStoreServiceImpl.listChildren  (via MerchantStoreService)
    - PageableMerchantRepository.listByStore [DB MERCHANT_STORE]  [SQL SELECT MerchantStore]
  - StoreFacadeImpl.convertMerchantStoreToReadableMerchantStore  (see above)
### GET /api/v1/private/merchant/{code}/stores -> MerchantStoreApi.list
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- StoreFacadeImpl.getChildStores  (via StoreFacade)  (see above)
### POST /api/v1/private/modules/payment -> PaymentApi.configure
- PaymentServiceImpl.getPaymentMethods  (via PaymentService)  (see above)
- PaymentServiceImpl.getPaymentModulesConfigured  (via PaymentService)  (see above)
- PaymentServiceImpl.savePaymentModuleConfiguration  (via PaymentService)
  - PaymentModule.validateModuleConfiguration  (interface, 7 implementations: BeanStreamPayment, BraintreePayment, MoneyOrderPayment, PayPalExpressCheckoutPayment, PayPalRestPayment, Stripe3Payment, ...)
  - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
  - EncryptionImpl.decrypt  (via Encryption)  (see above)
  - ConfigurationModulesLoader.loadIntegrationConfigurations  (see above)
  - MerchantConfiguration.setKey(Constants.PAYMENT_MODULES)
  - ConfigurationModulesLoader.toJSONString
    - IntegrationConfiguration.toJSONString
      - IntegrationConfiguration.getJsonInfo
  - EncryptionImpl.encrypt  (via Encryption)
    - EncryptionImpl.bytesToHex
  - MerchantConfigurationServiceImpl.saveOrUpdate  (via MerchantConfigurationService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.create  (see above)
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
- ShippingServiceImpl.getShippingMethods  (via ShippingService)  (see above)
- ShippingServiceImpl.getShippingModulesConfigured  (via ShippingService)  (see above)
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
  - PersistableOptinMapper.convert
  - OptinFacadeImpl.createOptin
    - SalesManagerEntityService.create  (interface, 6 implementations: CategoryServiceImpl, CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl, TransactionServiceImpl)
  - ReadableOptinMapper.convert
### GET /api/v1/private/orders -> OrderApi.list
- AuthorizationUtils.authenticatedUser
  - UserFacadeImpl.authenticatedUser  (via UserFacade)
- AuthorizationUtils.authorizeUser
  - UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
  - UserFacadeImpl.userInRoles  (via UserFacade)
  - UserFacadeImpl.authorizedStore  (via UserFacade)  (see above)
- facade.OrderFacadeImpl.getReadableOrderList  (via facade.OrderFacade)
  - Criteria.setLegacyPagination(false)
  - OrderServiceImpl.getOrders  (via OrderService)
    - OrderRepositoryImpl.listOrders  [SQL SELECT Order]  (via OrderRepositoryCustom)
      - OrderRepositoryImpl.like
      - RepositoryHelper.paginateQuery
  - ReadableList.setRecordsTotal(0)
  - ReadableOrderPopulator.populate  (see above)
### GET /api/v1/private/orders/customers/{id} -> OrderApi.list
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ReadableCustomerPopulator.populate  (see above)
- facade.OrderFacadeImpl.getReadableOrderList  (via facade.OrderFacade)  (see above)
### GET /api/v1/private/orders/payment/capturable -> OrderPaymentApi.listCapturableOrders
- facade.OrderFacadeImpl.getCapturableOrderList  (via facade.OrderFacade)
  - OrderServiceImpl.getCapturableOrders  (via OrderService)
    - TransactionServiceImpl.listTransactions  (via TransactionService)
      - TransactionRepository.findByDates [DB SM_TRANSACTION]  [SQL SELECT Transaction]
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
  - facade.OrderFacadeImpl.convertBilling
    - CountryServiceImpl.getByCode  @Cacheable  (via CountryService)  (see above)
    - ZoneServiceImpl.getByCode  @Cacheable  (via ZoneService)  (see above)
  - facade.OrderFacadeImpl.convertDelivery
    - CountryServiceImpl.getByCode  @Cacheable  (via CountryService)  (see above)
    - ZoneServiceImpl.getByCode  @Cacheable  (via ZoneService)  (see above)
  - OrderServiceImpl.saveOrUpdate  (via OrderService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.create  (see above)
### POST /api/v1/private/orders/{id}/history -> OrderStatusHistoryApi.create
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.createOrderStatus  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - DateUtil.getDate
  - OrderServiceImpl.addOrderStatusHistory  (via OrderService)
    - SalesManagerEntityServiceImpl.update  (see above)
### GET /api/v1/private/orders/{id}/history -> OrderStatusHistoryApi.list
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.getReadableOrderHistory  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - facade.OrderFacadeImpl.mapToReadbleOrderStatusHistory
    - DateUtil.formatLongDate
### GET /api/v1/private/orders/{id}/payment/nextTransaction -> OrderPaymentApi.nextTransaction
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.nextTransaction  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - TransactionServiceImpl.lastTransaction  (via TransactionService)
    - TransactionRepository.findByOrder [DB SM_TRANSACTION]  [SQL SELECT Transaction]
### GET /api/v1/private/orders/{id}/payment/transactions -> OrderPaymentApi.listTransactions
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- facade.OrderFacadeImpl.listTransactions  (via facade.OrderFacade)
  - OrderServiceImpl.getOrder  (via OrderService)  (see above)
  - TransactionServiceImpl.listTransactions  (via TransactionService)
    - TransactionRepository.findByOrder [DB SM_TRANSACTION]  [SQL SELECT Transaction]
  - ReadableTransactionPopulator.populate  (see above)
### POST /api/v1/private/orders/{id}/refund -> OrderPaymentApi.refundPayment
- (no project calls)
### PUT /api/v1/private/orders/{id}/status -> OrderApi.updateOrderStatus
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- OrderServiceImpl.getOrder  (via OrderService)  (see above)
- facade.OrderFacadeImpl.updateOrderStatus  (via facade.OrderFacade)
  - LabelUtils.getMessage  (see above)
  - LocaleUtils.getLocale  (see above)
  - orderstatus.OrderStatusHistory.setCustomerNotified(0)
  - OrderServiceImpl.addOrderStatusHistory  (via OrderService)  (see above)
  - ServiceException.printStackTrace
### POST /api/v1/private/product -> ProductApi.create
- ProductCommonFacadeImpl.saveProduct  (via ProductCommonFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - PersistableProductMapper.merge
    - product.Product.setId(null)
    - ManufacturerServiceImpl.getByCode  (via ManufacturerService)  (see above)
    - ProductTypeServiceImpl.getByCode  (via ProductTypeService)
      - ProductTypeRepository.findByCode [DB PRODUCT_TYPE]  [SQL SELECT ProductType]
    - DateUtil.getDate
    - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
    - CategoryServiceImpl.getByCode  (via CategoryService)  (see above)
    - CategoryServiceImpl.getById  (via CategoryService)  (see above)
    - PersistableProductMapper.variant
      - PersistableProductVariantMapper.convert
        - PersistableProductVariantMapper.merge
          - ProductVariationServiceImpl.getById  (via ProductVariationService)
            - ProductVariationRepository.findOne [DB PRODUCT_VARIATION]  [SQL SELECT ProductVariation]
          - ProductVariationServiceImpl.getByCode  (via ProductVariationService)
            - ProductVariationRepository.findByCode [DB PRODUCT_VARIATION]  [SQL SELECT ProductVariation]
          - DateUtil.formatDate
          - DateUtil.getDate
          - PersistableProductAvailabilityMapper.convert
            - PersistableProductAvailabilityMapper.merge
              - ProductAvailability.setRegion(Constants.ALL_REGIONS)
              - ProductAvailability.setProductQuantityOrderMin(1)
              - ProductAvailability.setProductQuantityOrderMax(1)
              - DateUtil.getDate
              - Description.setName(ProductPriceDescription.DEFAULT_PRICE_DESCRIPTION)
          - ProductServiceImpl.findOne  (via ProductService)
            - ProductRepositoryImpl.getById  (via ProductRepositoryCustom)
              - ProductRepositoryImpl.get
                - ProductRepositoryImpl.productQueryV2  [SQL SELECT Product]
    - PersistableProductAvailabilityMapper.convert  (see above)
    - PersistableProductMapper.defaultAvailability
  - ProductServiceImpl.saveProduct  (via ProductService)
    - ProductServiceImpl.saveOrUpdate
      - SalesManagerEntityServiceImpl.update  (see above)
      - SalesManagerEntityServiceImpl.create  (see above)
      - StaticContentFile.setFileContentType(FileContentType.PRODUCT)
      - ProductImageServiceImpl.addProductImage  (via ProductImageService)
        - ProductImagePut.addProductImage  (interface, 5 implementations: GCPProductContentFileManager, ProductFileManagerImpl, S3ProductContentFileManager, infinispan.CmsImageFileManagerImpl, local.CmsImageFileManagerImpl)
        - ProductImageServiceImpl.saveOrUpdate
          - ProductImageRepository.save [DB PRODUCT_IMAGE]
        - EXT ApplicationEventPublisher.publishEvent(new SaveProductImageEvent(eventPublisher, img, product))
      - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
      - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/groups -> ProductGroupApi.list
- ProductItemsFacadeImpl.listProductGroups  (via ProductItemsFacade)
  - ProductRelationshipServiceImpl.getGroups  (via ProductRelationshipService)
    - ProductRelationshipRepositoryImpl.getGroups  [SQL SELECT ProductRelationship]  (via ProductRelationshipRepositoryCustom)
### DELETE /api/v1/private/product/image/{id} -> ProductImageApi.deleteImage
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/inventory -> ProductInventoryApi.getByProductId
- ProductInventoryFacadeImpl.get  (via ProductInventoryFacade)
  - ProductAvailabilityServiceImpl.listByProduct  (via ProductAvailabilityService)
    - PageableProductAvailabilityRepository.getByProductId [DB PRODUCT_AVAILABILITY]  [SQL SELECT ProductAvailability]
  - ReadableInventoryMapper.convert  (see above)
  - ReadableEntityUtil.createReadableList  (see above)
### POST /api/v1/private/product/option -> ProductAttributeOptionApi.createOption
- ProductOptionFacadeImpl.saveOption  (via ProductOptionFacade)
  - ProductOptionServiceImpl.getById  (via ProductOptionService)
    - ProductOptionRepository.findOne [DB PRODUCT_OPTION]  [SQL SELECT ProductOption]
  - PersistableProductOptionMapper.merge
    - PersistableProductOptionMapper.description
      - Description.setId(null)
      - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - ProductOptionServiceImpl.saveOrUpdate  (via ProductOptionService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.save  (see above)
  - ReadableProductOptionMapper.convert
    - ReadableProductOptionMapper.merge
      - ReadableProductOptionMapper.description
### GET /api/v1/private/product/option/unique -> ProductAttributeOptionApi.optionExists
- ProductOptionFacadeImpl.optionExists  (via ProductOptionFacade)
  - ProductOptionServiceImpl.getByCode  (via ProductOptionService)
    - ProductOptionRepository.findByCode [DB PRODUCT_OPTION]  [SQL SELECT ProductOption]
### POST /api/v1/private/product/option/value -> ProductAttributeOptionApi.createOptionValue
- ProductOptionFacadeImpl.saveOptionValue  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)
    - ProductOptionValueRepository.findOne [DB PRODUCT_OPTION_VALUE]  [SQL SELECT ProductOptionValue]
  - PersistableProductOptionValueMapper.merge
    - PersistableProductOptionValueMapper.description
      - Description.setId(null)
      - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - ProductOptionValueServiceImpl.saveOrUpdate  (via ProductOptionValueService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.save  (see above)
  - ReadableProductOptionValueMapper.merge
    - ReadableProductOptionValueMapper.description
    - AbstractimageFilePath.buildProductPropertyImageUtils  (via ImageFilePath)  (see above)
### GET /api/v1/private/product/option/value/unique -> ProductAttributeOptionApi.optionValueExists
- ProductOptionFacadeImpl.optionValueExists  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getByCode  (via ProductOptionValueService)
    - ProductOptionValueRepository.findByCode [DB PRODUCT_OPTION_VALUE]  [SQL SELECT ProductOptionValue]
### DELETE /api/v1/private/product/option/value/{id} -> ProductAttributeOptionApi.deleteOptionValue
- ProductOptionFacadeImpl.deleteOptionValue  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/option/value/{id} -> ProductAttributeOptionApi.getOptionValue
- ProductOptionFacadeImpl.getOptionValue  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
  - ReadableProductOptionValueMapper.convert
    - ReadableProductOptionValueMapper.merge  (see above)
### PUT /api/v1/private/product/option/value/{id} -> ProductAttributeOptionApi.updateOptionValue
- ProductOptionFacadeImpl.saveOptionValue  (via ProductOptionFacade)  (see above)
### POST /api/v1/private/product/option/value/{id}/image -> ProductAttributeOptionApi.addOptionValueImage
- ProductOptionFacadeImpl.addOptionValueImage  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
  - ContentServiceImpl.addOptionImage  (via ContentService)
    - StaticContentFile.setFileContentType(FileContentType.PROPERTY)
    - ContentServiceImpl.addImage  (see above)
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
  - ProductOptionServiceImpl.getByMerchant  (via ProductOptionService)
    - PageableProductOptionRepository.listOptions [DB PRODUCT_OPTION]  [SQL SELECT ProductOption]
  - ReadableProductOptionMapper.convert  (see above)
### GET /api/v1/private/product/options/values -> ProductAttributeOptionApi.optionsValues
- ProductOptionFacadeImpl.optionValues  (via ProductOptionFacade)
  - ProductOptionValueServiceImpl.getByMerchant  (via ProductOptionValueService)
    - PageableProductOptionValueRepository.listOptionValues [DB PRODUCT_OPTION_VALUE]  [SQL SELECT ProductOptionValue]
  - ReadableProductOptionValueMapper.convert  (see above)
### POST /api/v1/private/product/property/set -> ProductPropertySetApi.create
- ProductOptionSetFacadeImpl.create  (via ProductOptionSetFacade)
  - ProductOptionSetFacadeImpl.exists
    - ProductOptionSetServiceImpl.getCode  (via ProductOptionSetService)
      - ProductOptionSetRepository.findByCode [DB PRODUCT_OPTION_SET]  [SQL SELECT ProductOptionSet]
  - PersistableProductOptionSetMapper.convert
    - PersistableProductOptionSetMapper.merge
      - ProductOptionServiceImpl.getById  (via ProductOptionService)  (see above)
      - PersistableProductOptionSetMapper.value
        - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
      - ProductTypeServiceImpl.listProductTypes  (via ProductTypeService)
        - ProductTypeRepository.findByIds [DB PRODUCT_TYPE]  [SQL SELECT ProductType]
  - SalesManagerEntityService.create  (interface, 6 implementations: CategoryServiceImpl, CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl, TransactionServiceImpl)
### GET /api/v1/private/product/property/set -> ProductPropertySetApi.list
- ProductOptionSetFacadeImpl.list  (via ProductOptionSetFacade)
  - ProductTypeFacadeImpl.get  (via ProductTypeFacade)
    - ProductTypeServiceImpl.getByCode  (via ProductTypeService)  (see above)
    - ReadableProductTypeMapper.convert  (see above)
  - ProductOptionSetServiceImpl.getByProductType  (via ProductOptionSetService)
    - ProductOptionSetRepository.findByProductType [DB PRODUCT_OPTION_SET]  [SQL SELECT ProductOptionSet]
  - ProductOptionSetFacadeImpl.convert
    - ReadableProductOptionSetMapper.convert
      - ReadableProductOptionSetMapper.merge
        - ReadableProductOptionSetMapper.option
          - ReadableProductOptionSetMapper.optionDescription
        - ReadableProductOptionSetMapper.optionValue
          - ReadableProductOptionSetMapper.optionValueDescription
        - ReadableProductOptionSetMapper.productType
          - ReadableProductTypeMapper.convert  (see above)
- ProductOptionSetFacadeImpl.list  (via ProductOptionSetFacade)
  - ProductOptionSetServiceImpl.listByStore  (via ProductOptionSetService)
    - ProductOptionSetRepository.findByStore [DB PRODUCT_OPTION_SET]  [SQL SELECT ProductOptionSet]
  - ProductOptionSetFacadeImpl.convert  (see above)
### GET /api/v1/private/product/property/set/unique -> ProductPropertySetApi.exists
- ProductOptionSetFacadeImpl.exists  (via ProductOptionSetFacade)  (see above)
### DELETE /api/v1/private/product/property/set/{id} -> ProductPropertySetApi.delete
- ProductOptionSetFacadeImpl.delete  (via ProductOptionSetFacade)
  - ProductOptionSetServiceImpl.getById  (via ProductOptionSetService)
    - ProductOptionSetRepository.findOne [DB PRODUCT_OPTION_SET]  [SQL SELECT ProductOptionSet]
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/property/set/{id} -> ProductPropertySetApi.get
- ProductOptionSetFacadeImpl.get  (via ProductOptionSetFacade)
  - ProductOptionSetServiceImpl.getById  (via ProductOptionSetService)  (see above)
  - ReadableProductOptionSetMapper.convert  (see above)
### PUT /api/v1/private/product/property/set/{id} -> ProductPropertySetApi.update
- ProductOptionSetFacadeImpl.update  (via ProductOptionSetFacade)
  - ProductOptionSetServiceImpl.getById  (via ProductOptionSetService)  (see above)
  - PersistableProductOptionSetMapper.convert  (see above)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### POST /api/v1/private/product/type -> ProductTypeApi.create
- ProductTypeFacadeImpl.save  (via ProductTypeFacade)
  - ProductTypeFacadeImpl.exists
    - ProductTypeServiceImpl.getByCode  (via ProductTypeService)  (see above)
  - PersistableProductTypeMapper.convert
    - PersistableProductTypeMapper.merge
      - PersistableProductTypeMapper.type
        - PersistableProductTypeMapper.typeDescription
          - PersistableProductTypeMapper.findAppropriateDescription
          - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - ProductTypeServiceImpl.saveOrUpdate  (via ProductTypeService)
    - ProductTypeServiceImpl.update
      - ProductTypeRepository.save [DB PRODUCT_TYPE]
    - SalesManagerEntityServiceImpl.saveAndFlush
      - EXT JpaRepository.saveAndFlush(entity)
### GET /api/v1/private/product/type/unique -> ProductTypeApi.exists
- ProductTypeFacadeImpl.exists  (via ProductTypeFacade)  (see above)
### DELETE /api/v1/private/product/type/{id} -> ProductTypeApi.delete
- ProductTypeFacadeImpl.delete  (via ProductTypeFacade)
  - ProductTypeServiceImpl.getById  (via ProductTypeService)
    - ProductTypeRepository.findById [DB PRODUCT_TYPE]  [SQL SELECT ProductType]
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/type/{id} -> ProductTypeApi.get
- ProductTypeFacadeImpl.get  (via ProductTypeFacade)
  - ProductTypeServiceImpl.getById  (via ProductTypeService)
    - ProductTypeRepository.findById [DB PRODUCT_TYPE]  [SQL SELECT ProductType]
  - ProductTypeServiceImpl.getById  (via ProductTypeService)  (see above)
  - ReadableProductTypeMapper.convert  (see above)
### PUT /api/v1/private/product/type/{id} -> ProductTypeApi.update
- ProductTypeFacadeImpl.update  (via ProductTypeFacade)
  - ProductTypeServiceImpl.getById  (via ProductTypeService)  (see above)
  - PersistableProductTypeMapper.merge  (see above)
  - ProductTypeServiceImpl.saveOrUpdate  (via ProductTypeService)  (see above)
### GET /api/v1/private/product/types -> ProductTypeApi.list
- ProductTypeFacadeImpl.getByMerchant  (via ProductTypeFacade)
  - ProductTypeServiceImpl.getByMerchant  (via ProductTypeService)
    - PageableProductTypeRepository.listByStore [DB PRODUCT_TYPE]  [SQL SELECT ProductType]
  - ReadableProductTypeMapper.convert  (see above)
### GET /api/v1/private/product/unique -> ProductApi.exists
- ProductCommonFacadeImpl.exists  (via ProductCommonFacade)
  - ProductServiceImpl.exists  (via ProductService)
    - ProductRepository.existsBySku [DB PRODUCT]  [SQL SELECT MerchantStore,Product,ProductVariant]
### PATCH /api/v1/private/product/{id} -> ProductApi.changeProductOrder
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
### DELETE /api/v1/private/product/{id} -> ProductApi.delete
- ProductCommonFacadeImpl.deleteProduct  (via ProductCommonFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PATCH /api/v1/private/product/{id} -> ProductApi.update
- ProductCommonFacadeImpl.update  (via ProductCommonFacade)
  - ProductServiceImpl.findOne  (via ProductService)  (see above)
  - PricingServiceImpl.getAmount  (via PricingService)  (see above)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### PUT /api/v1/private/product/{id} -> ProductApi.update
- ProductCommonFacadeImpl.saveProduct  (via ProductCommonFacade)  (see above)
### POST /api/v1/private/product/{id}/attribute -> ProductAttributeOptionApi.createAttribute
- ProductOptionFacadeImpl.saveAttribute  (via ProductOptionFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - PersistableProductAttributeMapper.merge
    - ProductOptionServiceImpl.getByCode  (via ProductOptionService)  (see above)
    - ProductOptionServiceImpl.getById  (via ProductOptionService)  (see above)
    - ProductOptionValueServiceImpl.getByCode  (via ProductOptionValueService)  (see above)
    - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
    - attribute.ProductOptionValue.setProductOptionDisplayOnly(true)
    - PersistableProductOptionValueMapper.merge  (see above)
    - ProductOptionValueServiceImpl.saveOrUpdate  (via ProductOptionValueService)  (see above)
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - ProductAttributeServiceImpl.saveOrUpdate  (via ProductAttributeService)
    - ProductAttributeRepository.save [DB PRODUCT_ATTRIBUTE]
  - ReadableProductAttributeMapper.convert
    - ReadableProductAttributeMapper.merge
      - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
      - PricingServiceImpl.getStringAmount  (via PricingService)
        - ProductPriceUtils.getAdminFormatedAmount
      - ReadableProductOptionMapper.convert  (see above)
      - ReadableProductOptionValueMapper.convert  (see above)
### DELETE /api/v1/private/product/{id}/attribute/{attributeId} -> ProductAttributeOptionApi.deleteAttribute
- ProductOptionFacadeImpl.deleteAttribute  (via ProductOptionFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/{id}/attribute/{attributeId} -> ProductAttributeOptionApi.getAttribute
- ProductOptionFacadeImpl.getAttribute  (via ProductOptionFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - ReadableProductAttributeMapper.convert  (see above)
### PUT /api/v1/private/product/{id}/attribute/{attributeId} -> ProductAttributeOptionApi.updateAttribute
- ProductOptionFacadeImpl.saveAttribute  (via ProductOptionFacade)  (see above)
### GET /api/v1/private/product/{id}/attributes -> ProductAttributeOptionApi.attributes
- ProductOptionFacadeImpl.getAttributesList  (via ProductOptionFacade)
  - ProductOptionFacadeImpl.product
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - ProductAttributeServiceImpl.getByProductId  (via ProductAttributeService)
    - PageableProductAttributeRepository.findByProductId [DB CATEGORY]  [SQL SELECT ProductAttribute]
  - ProductAttributeServiceImpl.getByProductId  (via ProductAttributeService)
    - PageableProductAttributeRepository.findByProductId [DB CATEGORY]  [SQL SELECT ProductAttribute]
  - ReadableProductAttributeMapper.convert  (see above)
### POST /api/v1/private/product/{id}/attributes -> ProductAttributeOptionApi.createAttributes
- ProductOptionFacadeImpl.createAttributes  (via ProductOptionFacade)
  - PersistableProductAttributeMapper.convert
    - PersistableProductAttributeMapper.merge  (see above)
  - SalesManagerEntityServiceImpl.saveAll  (via SalesManagerEntityService)
    - EXT JpaRepository.saveAll(entities)
  - ProductOptionFacadeImpl.product  (see above)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
  - ProductOptionFacadeImpl.codeEntity
### POST /api/v1/private/product/{id}/image -> ProductImageApi.uploadImage
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductImage.setDefaultImage(true)
- ProductImageServiceImpl.addProductImages  (via ProductImageService)
  - StaticContentFile.setFileContentType(FileContentType.PRODUCT)
  - ProductImageServiceImpl.addProductImage  (see above)
### DELETE /api/v1/private/product/{id}/image/{imageId} -> ProductImageApi.deleteImage
- ProductImageServiceImpl.getProductImage  (via ProductImageService)
  - ProductImageRepository.finById [DB PRODUCT_IMAGE]  [SQL SELECT ProductImage]
- SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PATCH /api/v1/private/product/{id}/image/{imageId} -> ProductImageApi.imageDetails
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductImageServiceImpl.getProductImage  (via ProductImageService)  (see above)
- ProductImageServiceImpl.updateProductImage  (via ProductImageService)
  - ProductImageRepository.save [DB PRODUCT_IMAGE]
### POST /api/v1/private/product/{productId}/category/{categoryId} -> ProductApi.addProductToCategory
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- CategoryServiceImpl.getById  (via CategoryService)  (see above)
- ProductCommonFacadeImpl.addProductToCategory  (via ProductCommonFacade)
  - ProductServiceImpl.saveProduct  (via ProductService)  (see above)
  - ReadableProductPopulator.setimageUtils
  - ReadableProductPopulator.populate  (see above)
### DELETE /api/v1/private/product/{productId}/category/{categoryId} -> ProductApi.removeProductFromCategory
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- CategoryServiceImpl.getById  (via CategoryService)  (see above)
- ProductCommonFacadeImpl.removeProductFromCategory  (via ProductCommonFacade)
  - ProductServiceImpl.saveProduct  (via ProductService)  (see above)
  - ReadableProductPopulator.setimageUtils
  - ReadableProductPopulator.populate  (see above)
### POST /api/v1/private/product/{productId}/inventory -> ProductInventoryApi.create
- ProductInventoryFacadeImpl.add  (via ProductInventoryFacade)
  - ProductInventoryFacadeImpl.getProductAvailabilityToSave
    - PersistableInventoryMapper.convert
      - PersistableInventoryMapper.merge
        - ProductServiceImpl.findOne  (via ProductService)  (see above)
        - PersistableInventoryMapper.getRegion
        - DateUtil.getDate
        - ProductVariantServiceImpl.getById  (via ProductVariantService)  (see above)
        - NumberUtils.isPositive
        - PersistableInventoryMapper.getProductPriceDescriptions
          - NumberUtils.isPositive
          - PersistableInventoryMapper.getDescription
            - Description.setId(null)
            - NumberUtils.isPositive
            - PersistableInventoryMapper.getLanguage
              - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - ProductInventoryFacadeImpl.saveOrUpdate
    - ProductAvailabilityServiceImpl.saveOrUpdate  (via ProductAvailabilityService)
      - ProductAvailabilityServiceImpl.isPositive
      - SalesManagerEntityServiceImpl.update  (see above)
      - SalesManagerEntityServiceImpl.create  (see above)
  - ReadableInventoryMapper.convert  (see above)
### DELETE /api/v1/private/product/{productId}/inventory/{id} -> ProductInventoryApi.delete
- ProductInventoryFacadeImpl.delete  (via ProductInventoryFacade)
  - ProductAvailabilityServiceImpl.getById  (via ProductAvailabilityService)
    - ProductAvailabilityRepository.getById [DB PRODUCT_AVAILABILITY]  [SQL SELECT ProductAvailability]
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PUT /api/v1/private/product/{productId}/inventory/{id} -> ProductInventoryApi.update
- ProductInventoryFacadeImpl.update  (via ProductInventoryFacade)
  - ProductInventoryFacadeImpl.getProductById
    - ProductServiceImpl.retrieveById  (via ProductService)
      - ProductServiceImpl.findOne  (see above)
  - ProductInventoryFacadeImpl.getProductByInstance
    - ProductVariantServiceImpl.getById  (via ProductVariantService)  (see above)
  - PersistableInventoryMapper.merge  (see above)
  - ProductInventoryFacadeImpl.saveOrUpdate  (see above)
### GET /api/v1/private/product/{sku}/inventory -> ProductInventoryApi.getBySku
- ProductInventoryFacadeImpl.get  (via ProductInventoryFacade)
  - ProductAvailabilityServiceImpl.getBySku  (via ProductAvailabilityService)
    - PageableProductAvailabilityRepository.getBySku [DB PRODUCT_AVAILABILITY]  [SQL SELECT ProductAvailability]
  - ProductServiceImpl.getBySku  (via ProductService)
    - ProductRepository.findBySku [DB PRODUCT]
    - ProductServiceImpl.findOne  (see above)
  - ReadableInventoryMapper.convert  (see above)
  - ReadableEntityUtil.createReadableList  (see above)
### GET /api/v1/private/product/{sku}/inventory/{inventoryId}/price -> ProductPriceApi.list
- ProductPriceFacadeImpl.list  (via ProductPriceFacade)
  - ProductPriceServiceImpl.findByInventoryId  (via ProductPriceService)
    - ProductPriceRepository.findByProductInventoty [DB PRODUCT_PRICE]  [SQL SELECT ProductPrice]
  - ProductPriceFacadeImpl.readablePrice
    - ReadableProductPricePopulator.populate
      - PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
      - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
      - ReadableProductPrice.setDiscounted(true)
      - ReadableProductPricePopulator.populateDescription
### POST /api/v1/private/product/{sku}/inventory/{inventoryId}/price -> ProductPriceApi.save
- ProductPriceFacadeImpl.save  (via ProductPriceFacade)
  - PersistableProductPriceMapper.convert
    - PersistableProductPriceMapper.merge
      - NumberUtils.isPositive
      - ProductAvailabilityServiceImpl.getById  (via ProductAvailabilityService)  (see above)
      - ProductAvailabilityServiceImpl.getBySku  (via ProductAvailabilityService)
        - ProductAvailabilityRepository.getBySku [DB PRODUCT_AVAILABILITY]  [SQL SELECT ProductAvailability]
      - ProductServiceImpl.getBySku  (via ProductService)  (see above)
      - ProductAvailability.setRegion(Constants.ALL_REGIONS)
      - DateUtil.getDate
      - PersistableProductPriceMapper.getProductPriceDescriptions
        - NumberUtils.isPositive
        - PersistableProductPriceMapper.getDescription
          - Description.setId(null)
          - NumberUtils.isPositive
          - PersistableProductPriceMapper.getLanguage
            - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - NumberUtils.isPositive
  - ProductAvailability.setPrices(null)
  - ProductPriceServiceImpl.saveOrUpdate  (via ProductPriceService)
    - ProductPriceRepository.save [DB PRODUCT_PRICE]
### PUT /api/v1/private/product/{sku}/inventory/{inventoryId}/price/{priceId} -> ProductPriceApi.edit
- ProductPriceFacadeImpl.save  (via ProductPriceFacade)  (see above)
### POST /api/v1/private/product/{sku}/price -> ProductPriceApi.save
- ProductPriceFacadeImpl.save  (via ProductPriceFacade)  (see above)
### DELETE /api/v1/private/product/{sku}/price/{priceId} -> ProductPriceApi.delete
- ProductPriceFacadeImpl.delete  (via ProductPriceFacade)
  - ProductPriceServiceImpl.findById  (via ProductPriceService)
    - ProductPriceRepository.findByProduct [DB PRODUCT_PRICE]  [SQL SELECT ProductPrice]
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/product/{sku}/price/{priceId} -> ProductPriceApi.get
- ProductPriceFacadeImpl.get  (via ProductPriceFacade)
  - ProductPriceServiceImpl.findById  (via ProductPriceService)  (see above)
  - ProductPriceFacadeImpl.readablePrice  (see above)
### GET /api/v1/private/product/{sku}/prices -> ProductPriceApi.list
- ProductPriceFacadeImpl.list  (via ProductPriceFacade)
  - ProductPriceServiceImpl.findByProductSku  (via ProductPriceService)
    - ProductPriceRepository.findByProduct [DB PRODUCT_PRICE]  [SQL SELECT ProductPrice]
  - ProductPriceFacadeImpl.readablePrice  (see above)
### POST /api/v1/private/products/group -> ProductGroupApi.creteGroup
- ProductItemsFacadeImpl.createProductGroup  (via ProductItemsFacade)
  - ProductRelationshipServiceImpl.addGroup  (via ProductRelationshipService)
    - ProductRelationship.setActive(true)
    - SalesManagerEntityServiceImpl.save  (see above)
### PATCH /api/v1/private/products/group/{code} -> ProductGroupApi.updateGroup
- ProductItemsFacadeImpl.updateProductGroup  (via ProductItemsFacade)
  - ProductRelationshipServiceImpl.getGroupDefinition  (via ProductRelationshipService)
    - ProductRelationshipRepositoryImpl.getByGroup  [SQL SELECT ProductRelationship]  (via ProductRelationshipRepositoryCustom)
  - ProductRelationshipServiceImpl.activateGroup  (via ProductRelationshipService)
    - ProductRelationshipServiceImpl.getGroupDefinition  (see above)
    - ProductRelationship.setActive(true)
    - ProductRelationshipServiceImpl.saveOrUpdate
      - SalesManagerEntityServiceImpl.update  (see above)
      - SalesManagerEntityServiceImpl.create  (see above)
  - ProductRelationshipServiceImpl.deactivateGroup  (via ProductRelationshipService)
    - ProductRelationshipServiceImpl.getGroupDefinition  (see above)
    - ProductRelationship.setActive(false)
    - ProductRelationshipServiceImpl.saveOrUpdate  (see above)
### POST /api/v1/private/products/{id}/reviews -> ProductReviewApi.create
- ProductReviewServiceImpl.getByProductAndCustomer  (via ProductReviewService)
  - ProductReviewRepository.findByProductAndCustomer [DB PRODUCT_REVIEW]  [SQL SELECT ProductReview]
- ProductCommonFacadeImpl.saveOrUpdateReview  (via ProductCommonFacade)
  - PersistableProductReviewPopulator.populate
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
    - DateUtil.formatDate
    - DateUtil.getDate
    - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
    - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
    - Description.setName("-")
  - SalesManagerEntityService.create  (interface, 6 implementations: CategoryServiceImpl, CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl, TransactionServiceImpl)
  - SalesManagerEntityService.update  (interface, 4 implementations: CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl)
### DELETE /api/v1/private/products/{id}/reviews/{reviewid} -> ProductReviewApi.delete
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductCommonFacadeImpl.deleteReview  (via ProductCommonFacade)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PUT /api/v1/private/products/{id}/reviews/{reviewid} -> ProductReviewApi.update
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductCommonFacadeImpl.saveOrUpdateReview  (via ProductCommonFacade)  (see above)
### POST /api/v1/private/products/{productId}/group/{code} -> ProductGroupApi.addProductToGroup
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductItemsFacadeImpl.addItemToGroup  (via ProductItemsFacade)
  - ProductRelationshipServiceImpl.getByGroup  (via ProductRelationshipService)
    - ProductRelationshipRepositoryImpl.getByType  [SQL SELECT ProductRelationship]  (via ProductRelationshipRepositoryCustom)
  - ProductRelationship.setActive(true)
  - ProductRelationshipServiceImpl.saveOrUpdate  (via ProductRelationshipService)  (see above)
  - ProductItemsFacadeImpl.listItemsByGroup
    - ProductRelationshipServiceImpl.getByGroup  (via ProductRelationshipService)
      - ProductRelationshipRepositoryImpl.getByType  [SQL SELECT ProductRelationship]  (via ProductRelationshipRepositoryCustom)
    - ProductItemsFacadeImpl.listItemsByIds
      - ProductServiceImpl.listByStore  (via ProductService)
        - ProductRepositoryImpl.listByStore  [SQL SELECT Product]  (via ProductRepositoryCustom)
          - RepositoryHelper.paginateQuery  (see above)
      - ReadableProductPopulator.setimageUtils
      - ReadableProductPopulator.populate  (see above)
    - ReadableList.setTotalPages(1)
### DELETE /api/v1/private/products/{productId}/group/{code} -> ProductGroupApi.removeProductFromGroup
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductItemsFacadeImpl.removeItemFromGroup  (via ProductItemsFacade)
  - ProductRelationshipServiceImpl.getByType  (via ProductRelationshipService)
    - ProductRelationshipRepositoryImpl.getByTypeAndRelatedProduct  [SQL SELECT ProductRelationship]  (via ProductRelationshipRepositoryCustom)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
  - ProductItemsFacadeImpl.listItemsByGroup  (see above)
### GET /api/v1/private/shipping/expedition -> ShippingExpeditionApi.expedition
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.getExpeditionConfiguration  (via ShippingFacade)
  - ShippingFacadeImpl.getDbConfig
    - ShippingServiceImpl.getShippingConfiguration  (via ShippingService)  (see above)
    - shipping.ShippingConfiguration.setShippingType(ShippingType.INTERNATIONAL)
  - ShippingServiceImpl.getSupportedCountries  (via ShippingService)  (see above)
### POST /api/v1/private/shipping/expedition -> ShippingExpeditionApi.saveExpedition
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.saveExpeditionConfiguration  (via ShippingFacade)
  - ShippingFacadeImpl.getDbConfig  (see above)
  - ShippingFacadeImpl.saveShippingConfiguration
    - ShippingServiceImpl.saveShippingConfiguration  (via ShippingService)
      - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
      - MerchantConfiguration.setKey(ShippingConstants.SHIPPING_CONFIGURATION)
      - shipping.ShippingConfiguration.toJSONString
        - shipping.ShippingConfiguration.transformPackage
      - MerchantConfigurationServiceImpl.saveOrUpdate  (via MerchantConfigurationService)  (see above)
  - ShippingServiceImpl.setSupportedCountries  (via ShippingService)
    - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
    - MerchantConfigurationServiceImpl.saveOrUpdate  (via MerchantConfigurationService)  (see above)
### POST /api/v1/private/shipping/origin -> ShippingConfigurationApi.saveShippingOrigin
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.saveShippingOrigin  (via ShippingFacade)
  - ShippingOriginServiceImpl.getByStore  (via ShippingOriginService)  (see above)
  - CountryServiceImpl.getByCode  @Cacheable  (via CountryService)  (see above)
  - ZoneServiceImpl.getByCode  @Cacheable  (via ZoneService)  (see above)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### GET /api/v1/private/shipping/origin -> ShippingConfigurationApi.shippingOrigin
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.getShippingOrigin  (via ShippingFacade)
  - ShippingOriginServiceImpl.getByStore  (via ShippingOriginService)  (see above)
### POST /api/v1/private/shipping/package -> ShippingConfigurationApi.createPackage
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.createPackage  (via ShippingFacade)
  - ShippingFacadeImpl.getDbConfig  (see above)
  - ShippingFacadeImpl.packageExists
  - ShippingFacadeImpl.toPackage
  - ShippingFacadeImpl.saveShippingConfiguration  (see above)
### DELETE /api/v1/private/shipping/package/{code} -> ShippingConfigurationApi.deletePackage
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.deletePackage  (via ShippingFacade)
  - ShippingFacadeImpl.getDbConfig  (see above)
  - ShippingFacadeImpl.saveShippingConfiguration  (see above)
### GET /api/v1/private/shipping/package/{code} -> ShippingConfigurationApi.getPackage
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.getPackage  (via ShippingFacade)
  - ShippingFacadeImpl.getDbConfig  (see above)
  - ShippingFacadeImpl.packageDetails
  - ShippingFacadeImpl.toPackageDetails
### PUT /api/v1/private/shipping/package/{code} -> ShippingConfigurationApi.updatePackage
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.updatePackage  (via ShippingFacade)
  - ShippingFacadeImpl.getDbConfig  (see above)
  - ShippingFacadeImpl.packageDetails  (see above)
  - ShippingFacadeImpl.toPackage  (see above)
  - ShippingFacadeImpl.saveShippingConfiguration  (see above)
### GET /api/v1/private/shipping/packages -> ShippingConfigurationApi.listPackages
- AuthorizationUtils.authenticatedUser  (see above)
- AuthorizationUtils.authorizeUser  (see above)
- ShippingFacadeImpl.listPackages  (via ShippingFacade)
  - ShippingFacadeImpl.getDbConfig  (see above)
  - ShippingFacadeImpl.toPackageDetails  (see above)
### POST /api/v1/private/store -> MerchantStoreApi.create
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- StoreFacadeImpl.create  (via StoreFacade)
  - StoreFacadeImpl.get  (see above)
  - StoreFacadeImpl.convertPersistableMerchantStoreToMerchantStore
    - PersistableMerchantStorePopulator.populate
      - DateUtil.getDate
      - MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)  (see above)
      - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
      - CurrencyServiceImpl.getByCode  (via CurrencyService)  (see above)
      - CountryServiceImpl.getByCode  @Cacheable  (via CountryService)  (see above)
      - ZoneServiceImpl.getByCode  @Cacheable  (via ZoneService)  (see above)
  - LanguageServiceImpl.defaultLanguage  (via LanguageService)  (see above)
  - StoreFacadeImpl.createMerchantStore
    - MerchantStoreServiceImpl.saveOrUpdate  (via MerchantStoreService)
      - SalesManagerEntityServiceImpl.save  (see above)
### DELETE /api/v1/private/store/{code} -> MerchantStoreApi.delete
- MerchantStoreApi.getUserFromRequest
- MerchantStoreApi.validateUserPermission  (see above)
- StoreFacadeImpl.delete  (via StoreFacade)
  - StoreFacadeImpl.getMerchantStoreByCode  (see above)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/store/{code} -> MerchantStoreApi.storeFull
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- StoreFacadeImpl.getFullByCode  (via StoreFacade)
  - StoreFacadeImpl.getMerchantStoreByCode  (see above)
  - StoreFacadeImpl.convertMerchantStoreToReadableMerchantStoreWithFullDetails
    - ReadableMerchantStorePopulator.populate  (see above)
### PUT /api/v1/private/store/{code} -> MerchantStoreApi.update
- MerchantStoreApi.getUserFromRequest
- MerchantStoreApi.validateUserPermission  (see above)
- StoreFacadeImpl.update  (via StoreFacade)
  - StoreFacadeImpl.mergePersistableMerchantStoreToMerchantStore
    - StoreFacadeImpl.getMerchantStoreByCode  (see above)
    - PersistableMerchantStorePopulator.populate  (see above)
  - LanguageServiceImpl.defaultLanguage  (via LanguageService)  (see above)
  - StoreFacadeImpl.updateMerchantStore
    - SalesManagerEntityService.update  (interface, 4 implementations: CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl)
### GET /api/v1/private/store/{code}/marketing -> MerchantStoreApi.getStoreMarketing
- MerchantStoreApi.getUserFromRequest
- MerchantStoreApi.validateUserPermission  (see above)
- StoreFacadeImpl.getBrand  (via StoreFacade)
  - StoreFacadeImpl.getMerchantStoreByCode  (see above)
  - ImageFilePath.buildStoreLogoFilePath  (interface, 2 implementations)
    - AbstractimageFilePath.buildStoreLogoFilePath  (see above)
    - LocalImageFilePathUtils.buildStoreLogoFilePath  (see above)
  - StoreFacadeImpl.createReadableImage
  - StoreFacadeImpl.getMerchantConfigEntities
    - StoreFacadeImpl.getMergeConfigurationsByStore
      - MerchantConfigurationServiceImpl.listByType  (via MerchantConfigurationService)
        - MerchantConfigurationRepository.findByMerchantStoreAndType [DB MERCHANT_CONFIGURATION]  [SQL SELECT MerchantConfiguration]
      - ServiceException.getMessage
    - StoreFacadeImpl.convertToMerchantConfigEntity
### POST /api/v1/private/store/{code}/marketing -> MerchantStoreApi.saveStoreMarketing
- MerchantStoreApi.getUserFromRequest
- MerchantStoreApi.validateUserPermission  (see above)
- StoreFacadeImpl.createBrand  (via StoreFacade)
  - StoreFacadeImpl.getMerchantStoreByCode  (see above)
  - StoreFacadeImpl.convertToMerchantConfiguration
  - MerchantConfiguration.setMerchantConfigurationType(MerchantConfigurationType.SOCIAL)
  - MerchantConfigurationServiceImpl.saveOrUpdate  (via MerchantConfigurationService)  (see above)
  - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### POST /api/v1/private/store/{code}/marketing/logo -> MerchantStoreApi.addLogo
- MerchantStoreApi.getUserFromRequest
- MerchantStoreApi.validateUserPermission  (see above)
- MerchantStoreApi.createInputContentFile
  - StaticContentFile.setFileContentType(FileContentType.LOGO)
- StoreFacadeImpl.addStoreLogo  (via StoreFacade)
  - StoreFacadeImpl.getByCode  (see above)
  - StoreFacadeImpl.saveMerchantStore
    - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
  - StoreFacadeImpl.addLogoToStore
    - ContentServiceImpl.addLogo  (via ContentService)
      - StaticContentFile.setFileContentType(FileContentType.LOGO)
      - ContentServiceImpl.addImage  (see above)
### DELETE /api/v1/private/store/{code}/marketing/logo -> MerchantStoreApi.deleteStoreLogo
- MerchantStoreApi.getUserFromRequest
- MerchantStoreApi.validateUserPermission  (see above)
- StoreFacadeImpl.deleteLogo  (via StoreFacade)
  - StoreFacadeImpl.getByCode  (see above)
  - MerchantStore.setStoreLogo(null)
  - StoreFacadeImpl.updateMerchantStore  (see above)
  - ContentServiceImpl.removeFile  (via ContentService)
    - FileRemove.removeFile  (interface, 5 implementations: GCPStaticContentAssetsManagerImpl, S3StaticContentAssetsManagerImpl, StaticContentFileManagerImpl, infinispan.CmsStaticContentFileManagerImpl, local.CmsStaticContentFileManagerImpl)
  - ServiceException.getMessage
### GET /api/v1/private/stores -> MerchantStoreApi.get
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- MerchantStoreApi.createMerchantStoreCriteria
  - ServiceRequestCriteriaBuilderUtils.buildRequestCriterias
    - ServiceRequestCriteriaBuilderUtils.setValue
- UserFacadeImpl.userInRoles  (via UserFacade)
- Criteria.setStoreCode(null)
- StoreFacadeImpl.findAll  (via StoreFacade)
  - MerchantStoreServiceImpl.listByGroup  (via MerchantStoreService)
    - MerchantStoreServiceImpl.getByCode  (see above)
    - PageableMerchantRepository.listByGroup [DB MERCHANT_STORE]  [SQL SELECT MERCHANT_STORE]
  - MerchantStoreServiceImpl.listAllRetailers  (via MerchantStoreService)
    - PageableMerchantRepository.listAllRetailers [DB MERCHANT_STORE]  [SQL SELECT MerchantStore]
  - MerchantStoreServiceImpl.listAll  (via MerchantStoreService)
    - PageableMerchantRepository.listAll [DB MERCHANT_STORE]  [SQL SELECT MerchantStore]
  - StoreFacadeImpl.convertMerchantStoreToReadableMerchantStore  (see above)
### GET /api/v1/private/stores/names -> MerchantStoreApi.list
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- MerchantStoreApi.createMerchantStoreCriteria  (see above)
- UserFacadeImpl.userInRoles  (via UserFacade)
- Criteria.setStoreCode(null)
- StoreFacadeImpl.findAll  (via StoreFacade)  (see above)
### POST /api/v1/private/system/search/index -> SearchToolsApi.contact
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.findByUserName  (via UserFacade)
  - UserFacadeImpl.findByUserName  (see above)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- SearchFacadeImpl.indexAllData  @Async  (via SearchFacade)
  - ProductServiceImpl.listByStore  (via ProductService)
    - ProductRepositoryImpl.listByStore  [SQL SELECT Product]  (via ProductRepositoryCustom)
  - SearchServiceImpl.index  (via SearchService)
    - CoreConfiguration.getProperty
    - SearchServiceImpl.languages
    - SearchServiceImpl.document
      - EXT SearchModule.getDocument(id, languages, options)
    - SearchServiceImpl.variants
    - EXT SearchModule.delete(languages, product.getId())
    - SearchServiceImpl.indexProduct
      - SearchServiceImpl.inventory
        - ProductInventoryServiceImpl.inventory  (via ProductInventoryService)
          - ProductInventoryServiceImpl.defaultAvailability
          - PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
          - ProductInventoryServiceImpl.inventory
      - SearchServiceImpl.inventory
        - ProductInventoryServiceImpl.inventory  (via ProductInventoryService)
          - ProductInventoryServiceImpl.defaultAvailability  (see above)
          - PricingServiceImpl.calculateProductPrice  (via PricingService)
          - PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
          - ProductInventoryServiceImpl.inventory  (see above)
      - SearchServiceImpl.manufacturer
      - SearchServiceImpl.category
      - SearchServiceImpl.attributes
        - SearchServiceImpl.attribute
      - EXT SearchModule.index(item)
### POST /api/v1/private/tax/class -> TaxClassApi.create
- TaxFacadeImpl.createTaxClass  (via TaxFacade)
  - TaxFacadeImpl.existsTaxClass
    - TaxClassServiceImpl.exists  (via TaxClassService)
      - TaxClassRepository.findByStoreAndCode [DB TAX_CLASS]  [SQL SELECT TaxClass]
  - PersistableTaxClassMapper.convert
    - PersistableTaxClassMapper.merge
  - TaxClassServiceImpl.saveOrUpdate  (via TaxClassService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.saveAndFlush  (see above)
### GET /api/v1/private/tax/class -> TaxClassApi.list
- TaxFacadeImpl.taxClasses  (via TaxFacade)
  - TaxClassServiceImpl.listByStore  (via TaxClassService)
    - TaxClassRepository.findByStore [DB TAX_CLASS]  [SQL SELECT TaxClass]
  - TaxFacadeImpl.convertToReadableTaxClass
    - ReadableTaxClassMapper.convert
  - ReadableList.setTotalPages(1)
### GET /api/v1/private/tax/class/unique -> TaxClassApi.exists
- TaxFacadeImpl.existsTaxClass  (via TaxFacade)  (see above)
### GET /api/v1/private/tax/class/{code} -> TaxClassApi.get
- TaxFacadeImpl.taxClass  (via TaxFacade)
  - TaxClassServiceImpl.getByCode  (via TaxClassService)
    - TaxClassRepository.findByStoreAndCode [DB TAX_CLASS]  [SQL SELECT TaxClass]
  - ReadableTaxClassMapper.convert  (see above)
### DELETE /api/v1/private/tax/class/{id} -> TaxClassApi.delete
- TaxFacadeImpl.deleteTaxClass  (via TaxFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PUT /api/v1/private/tax/class/{id} -> TaxClassApi.update
- TaxFacadeImpl.updateTaxClass  (via TaxFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - PersistableTaxClassMapper.convert  (see above)
  - TaxClassServiceImpl.saveOrUpdate  (via TaxClassService)  (see above)
### POST /api/v1/private/tax/rate -> TaxRatesApi.create
- TaxFacadeImpl.createTaxRate  (via TaxFacade)
  - TaxRateServiceImpl.getByCode  (via TaxRateService)
    - TaxRateRepository.findByStoreAndCode [DB TAX_RATE]  [SQL SELECT TaxRate]
  - PersistableTaxRateMapper.convert
    - PersistableTaxRateMapper.merge
      - CountryServiceImpl.getByCode  @Cacheable  (via CountryService)  (see above)
      - ZoneServiceImpl.getByCode  @Cacheable  (via ZoneService)  (see above)
      - TaxClassServiceImpl.getByCode  (via TaxClassService)  (see above)
      - PersistableTaxRateMapper.taxRate
        - PersistableTaxRateMapper.description
          - Description.setId(null)
          - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
  - TaxRateServiceImpl.saveOrUpdate  (via TaxRateService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.saveAndFlush  (see above)
### GET /api/v1/private/tax/rate/unique -> TaxRatesApi.exists
- TaxFacadeImpl.existsTaxRate  (via TaxFacade)
  - TaxFacadeImpl.taxRateByCode
    - TaxRateServiceImpl.getByCode  (via TaxRateService)  (see above)
### DELETE /api/v1/private/tax/rate/{id} -> TaxRatesApi.delete
- TaxFacadeImpl.deleteTaxRate  (via TaxFacade)
  - TaxFacadeImpl.taxRateById
    - TaxRateServiceImpl.getById  (via TaxRateService)
      - TaxRateRepository.findByStoreAndId [DB TAX_RATE]  [SQL SELECT TaxRate]
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v1/private/tax/rate/{id} -> TaxRatesApi.get
- TaxFacadeImpl.taxRate  (via TaxFacade)
  - TaxFacadeImpl.taxRateById  (see above)
  - ReadableTaxRateMapper.convert
    - ReadableTaxRateMapper.merge
      - ReadableTaxRateMapper.convertDescription
        - ReadableTaxRateMapper.convertDescription
### PUT /api/v1/private/tax/rate/{id} -> TaxRatesApi.update
- TaxFacadeImpl.updateTaxRate  (via TaxFacade)
  - TaxFacadeImpl.taxRateById  (see above)
  - PersistableTaxRateMapper.merge  (see above)
  - TaxRateServiceImpl.saveOrUpdate  (via TaxRateService)  (see above)
### GET /api/v1/private/tax/rates -> TaxRatesApi.list
- TaxFacadeImpl.taxRates  (via TaxFacade)
  - TaxRateServiceImpl.listByStore  (via TaxRateService)
    - TaxRateRepository.findByStoreAndLanguage [DB TAX_RATE]  [SQL SELECT TaxRate]
  - ReadableTaxRateMapper.convert  (see above)
  - ReadableList.setTotalPages(1)
### POST /api/v1/private/user -> UserApi.create
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- UserFacadeImpl.userInRoles  (via UserFacade)
- UserFacadeImpl.authorizedStore  (via UserFacade)  (see above)
- UserFacadeImpl.create  (via UserFacade)
  - UserServiceImpl.getByUserName  (via UserService)
    - UserRepository.findByUserName [DB USERS]  [SQL SELECT User]
  - SecurityFacadeImpl.matchRawPasswords  (via SecurityFacade)
  - SecurityFacadeImpl.validateUserPassword  (via SecurityFacade)
  - SecurityFacadeImpl.encodePassword  (via SecurityFacade)
    - EXT PasswordEncoder.encode(password)
  - UserFacadeImpl.converPersistabletUserToUser
    - PersistableUserPopulator.populate
      - EXT PasswordEncoder.encode(source.getPassword())
      - MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)  (see above)
      - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
      - GroupServiceImpl.listGroupByNames  (via GroupService)
        - GroupRepository.findByNames [DB SM_GROUP]  [SQL SELECT Group]
  - LanguageServiceImpl.defaultLanguage  (via LanguageService)  (see above)
  - UserServiceImpl.saveOrUpdate  (via UserService)
    - UserRepository.save [DB USERS]
  - UserServiceImpl.getById  (via UserService)
    - UserRepository.findByUserId [DB USERS]  [SQL SELECT User]
  - UserFacadeImpl.convertUserToReadableUser  (see above)
### GET /api/v1/private/user/profile -> UserApi.getAuthUser
- UserFacadeImpl.findByUserName  (via UserFacade)  (see above)
### POST /api/v1/private/user/unique -> UserApi.exists
- UserFacadeImpl.findByUserName  (via UserFacade)  (see above)
### DELETE /api/v1/private/user/{id} -> UserApi.delete
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.userInRoles  (via UserFacade)
- UserFacadeImpl.authorizedStore  (via UserFacade)  (see above)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- UserFacadeImpl.delete  (via UserFacade)
  - UserServiceImpl.findByStore  (via UserService)  (see above)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### PUT /api/v1/private/user/{id} -> UserApi.update
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroups  (via UserFacade)
  - UserServiceImpl.getByUserName  (via UserService)  (see above)
- UserFacadeImpl.update  (via UserFacade)
  - UserServiceImpl.getById  (via UserService)  (see above)
  - UserServiceImpl.getByUserName  (via UserService)  (see above)
  - UserFacadeImpl.getByUserName  (see above)
  - UserFacadeImpl.converPersistabletUserToUser  (see above)
  - LanguageServiceImpl.defaultLanguage  (via LanguageService)  (see above)
  - SalesManagerEntityService.update  (interface, 4 implementations: CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl)
  - UserFacadeImpl.convertUserToReadableUser  (see above)
### PATCH /api/v1/private/user/{id}/enabled -> UserApi.updateEnabled
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- UserFacadeImpl.updateEnabled  (via UserFacade)
  - UserServiceImpl.findByStore  (via UserService)  (see above)
  - UserServiceImpl.saveOrUpdate  (via UserService)  (see above)
### PATCH /api/v1/private/user/{id}/password -> UserApi.password
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.changePassword  (via UserFacade)
  - UserServiceImpl.getByUserName  (via UserService)  (see above)
  - UserServiceImpl.getById  (via UserService)  (see above)
  - SecurityFacadeImpl.matchPassword  (via SecurityFacade)
    - EXT PasswordEncoder.matches(newPassword, modelPassword)
  - SecurityFacadeImpl.validateUserPassword  (via SecurityFacade)
  - SecurityFacadeImpl.encodePassword  (via SecurityFacade)  (see above)
  - SalesManagerEntityService.update  (interface, 4 implementations: CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl)
### GET /api/v1/private/users -> UserApi.list
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.userInRoles  (via UserFacade)
- UserFacadeImpl.authorizedStore  (via UserFacade)  (see above)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- UserFacadeImpl.listByCriteria  (via UserFacade)
  - MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)  (see above)
  - MerchantStoreServiceImpl.findAllStoreNames  (via MerchantStoreService)
    - MerchantRepository.findAllStoreNames [DB MERCHANT_STORE]  [SQL SELECT MerchantStore]
  - Criteria.setStoreCode(null)
  - UserServiceImpl.listByCriteria  (via UserService)
    - PageableUserRepository.listByStoreIds [DB USERS]  [SQL SELECT User]
    - PageableUserRepository.listAll [DB USERS]  [SQL SELECT User]
    - PageableUserRepository.listByStore [DB USERS]  [SQL SELECT User]
  - UserFacadeImpl.convertUserToReadableUser  (see above)
### GET /api/v1/private/users/{id} -> UserApi.get
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- UserFacadeImpl.findById  (via UserFacade)
  - UserServiceImpl.getById  (via UserService)  (see above)
  - UserFacadeImpl.convertUserToReadableUser  (see above)
### GET /api/v1/product/{friendlyUrl} -> ProductApi.getByfriendlyUrl
- ProductFacade.getProductBySeUrl  (interface, 2 implementations)
  - ProductFacadeImpl.getProductBySeUrl
    - ProductServiceImpl.getBySeUrl  (via ProductService)
      - ProductRepositoryImpl.getByFriendlyUrl  [SQL SELECT Product]  (via ProductRepositoryCustom)
    - LocaleUtils.getLocale  (see above)
    - ReadableProductPopulator.setimageUtils
    - ReadableProductPopulator.populate  (see above)
  - ProductFacadeV2Impl.getProductBySeUrl
    - ProductServiceImpl.getBySeUrl  (via ProductService)  (see above)
    - LocaleUtils.getLocale  (see above)
    - ReadableProductMapper.convert  (see above)
    - ProductVariantServiceImpl.getByProductId  (via ProductVariantService)
      - ProductVariantRepository.findByProductId [DB PRODUCT_VARIANT]  [SQL SELECT ProductVariant]
    - ProductFacadeV2Impl.productVariant
      - ReadableProductVariantMapper.convert  (see above)
### GET /api/v1/product/{id}/related -> ProductRelationshipApi.getAll
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductFacade.relatedItems  (interface, 2 implementations)
  - ProductFacadeImpl.relatedItems
    - ReadableProductPopulator.setimageUtils
    - ProductRelationshipServiceImpl.getByType  (via ProductRelationshipService)
      - ProductRelationshipRepositoryImpl.getByType  [SQL SELECT ProductRelationship]  (via ProductRelationshipRepositoryCustom)
    - ReadableProductPopulator.populate  (see above)
  - ProductFacadeV2Impl.relatedItems
    - ReadableProductPopulator.setimageUtils
    - ProductRelationshipServiceImpl.getByType  (via ProductRelationshipService)  (see above)
    - ReadableProductPopulator.populate  (see above)
### GET /api/v1/product/{id}/reviews -> ProductReviewApi.getAll
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductCommonFacadeImpl.getProductReviews  (via ProductCommonFacade)
  - ProductReviewServiceImpl.getByProduct  (via ProductReviewService)
    - ProductReviewRepository.findByProduct [DB PRODUCT_REVIEW]  [SQL SELECT ProductReview]
  - catalog.ReadableProductReviewPopulator.populate
    - ReadableCustomerPopulator.populate  (see above)
    - DateUtil.formatDate
### GET /api/v1/product/{productId}/images -> ProductImageApi.images
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- ProductImageApi.image
  - ReadableProductImageMapper.convert
    - ReadableProductImageMapper.merge
      - AbstractimageFilePath.buildProductImageUtils  (via ImageFilePath)  (see above)
### GET /api/v1/products -> ProductApi.list
- CategoryServiceImpl.getBySeUrl  (via CategoryService)  (see above)
- ProductFacade.getProductListsByCriterias  (interface, 2 implementations)
  - ProductFacadeImpl.getProductListsByCriterias
    - CategoryServiceImpl.getById  (via CategoryService)  (see above)
    - CategoryServiceImpl.getListByLineage  (via CategoryService)  (see above)
    - ProductServiceImpl.listByStore  (via ProductService)
      - Criteria.setLegacyPagination(false)
      - ProductRepositoryImpl.listByStore  [SQL SELECT Product]  (via ProductRepositoryCustom)  (see above)
    - ReadableProductPopulator.setimageUtils
    - ReadableProductPopulator.populate  (see above)
  - ProductFacadeV2Impl.getProductListsByCriterias
    - CategoryServiceImpl.getById  (via CategoryService)  (see above)
    - CategoryServiceImpl.getListByLineage  (via CategoryService)  (see above)
    - ProductServiceImpl.listByStore  (via ProductService)  (see above)
    - ReadableProductMapper.convert  (see above)
### DELETE /api/v1/products/group/{code} -> ProductGroupApi.deleteGroup
- ProductItemsFacadeImpl.deleteGroup  (via ProductItemsFacade)
  - ProductRelationshipServiceImpl.deleteGroup  (via ProductRelationshipService)
    - ProductRelationshipRepositoryImpl.getByGroup  [SQL SELECT ProductRelationship]  (via ProductRelationshipRepositoryCustom)  (see above)
    - SalesManagerEntityServiceImpl.delete  (see above)
### GET /api/v1/products/group/{code} -> ProductGroupApi.getProductItemsByGroup
- ProductItemsFacadeImpl.listItemsByGroup  (via ProductItemsFacade)  (see above)
### POST /api/v1/search -> SearchApi.search
- SearchFacadeImpl.search  (via SearchFacade)
  - SearchFacadeImpl.search
    - SearchServiceImpl.search  (via SearchService)
      - CoreConfiguration.getProperty
      - EXT SearchModule.searchProducts(search)
### POST /api/v1/search/autocomplete -> SearchApi.autocomplete
- SearchFacadeImpl.autocompleteRequest  (via SearchFacade)
  - SearchServiceImpl.searchKeywords  (via SearchService)
    - CoreConfiguration.getProperty
    - EXT SearchModule.searchKeywords(search)
### GET /api/v1/sec/private/groups -> SecurityApi.groups
- SalesManagerEntityServiceImpl.list  (via SalesManagerEntityService)  (see above)
### GET /api/v1/sec/private/permissions -> SecurityApi.permissions
- SalesManagerEntityServiceImpl.list  (via SalesManagerEntityService)  (see above)
### GET /api/v1/sec/private/{group}/permissions -> SecurityApi.listPermissions
- GroupServiceImpl.findByName  (via GroupService)
  - GroupRepository.findByGroupName [DB SM_GROUP]  [SQL SELECT Group]
### GET /api/v1/shipping/country -> ShippingExpeditionApi.getCountry
- ShippingFacadeImpl.shipToCountry  (via ShippingFacade)
  - ShippingServiceImpl.getShipToCountryList  (via ShippingService)
    - ShippingServiceImpl.getShippingConfiguration  (see above)
    - MerchantConfigurationServiceImpl.getMerchantConfiguration  (via MerchantConfigurationService)  (see above)
    - CountryServiceImpl.getCountries  (via CountryService)
      - CountryServiceImpl.getCountries  (see above)
  - ShippingFacadeImpl.convert
    - ReadableCountryPopulator.populate  (see above)
### GET /api/v1/store/languages -> MerchantStoreApi.supportedLanguages
- StoreFacadeImpl.supportedLanguages  (via StoreFacade)
  - MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)  (see above)
### POST /api/v1/store/signup -> MarketPlaceApi.signup
- UserFacadeImpl.findByUserName  (via UserFacade)
  - UserServiceImpl.getByUserName  (via UserService)  (see above)
  - UserFacadeImpl.convertUserToReadableUser  (see above)
- StoreFacadeImpl.existByCode  (via StoreFacade)
  - MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)  (see above)
### GET /api/v1/store/unique -> MerchantStoreApi.exists
- StoreFacadeImpl.existByCode  (via StoreFacade)  (see above)
### GET /api/v1/store/{code} -> MerchantStoreApi.store
- StoreFacadeImpl.getByCode  (via StoreFacade)
  - StoreFacadeImpl.getLanguage
    - LanguageUtils.getServiceLanguage  (see above)
  - StoreFacadeImpl.getByCode  (see above)
### GET /api/v1/store/{store}/signup/{token} -> MarketPlaceApi.storeSignupVerify
- (no project calls)
### POST /api/v1/user/password/reset/request -> ResetUserPasswordApi.passwordResetRequest
- UserFacadeImpl.requestPasswordReset  (via UserFacade)
  - UserServiceImpl.getByUserName  (via UserService)  (see above)
  - DateUtil.addDaysToCurrentDate
  - UserServiceImpl.saveOrUpdate  (via UserService)  (see above)
  - FilePathUtils.isValidURL
  - UserFacadeImpl.resetPasswordRequest  @Async
    - EmailUtils.createEmailObjectsMap  (see above)
    - LabelUtils.getMessage  (see above)
    - LabelUtils.getMessage  (see above)
    - EmailServiceImpl.sendHtmlEmail  (via EmailService)  (see above)
  - LanguageServiceImpl.toLocale  (via LanguageService)  (see above)
### POST /api/v1/user/{store}/password/{token} -> ResetUserPasswordApi.changePassword
- UserFacadeImpl.resetPassword  (via UserFacade)
  - UserFacadeImpl.verifyUserLink
    - UserServiceImpl.getByPasswordResetToken  (via UserService)
      - UserRepository.findByResetPasswordToken [DB USERS]  [SQL SELECT User]
    - DateUtil.dateBeforeEqualsDate
  - EXT PasswordEncoder.encode(password)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### GET /api/v1/user/{store}/reset/{token} -> ResetUserPasswordApi.passwordResetVerify
- UserFacadeImpl.verifyPasswordRequestToken  (via UserFacade)
  - UserFacadeImpl.verifyUserLink  (see above)
### GET /api/v1/zones -> ReferencesApi.getZones
- StoreFacadeImpl.getByCode  (via StoreFacade)  (see above)
- ZoneFacadeImpl.getZones  (via ZoneFacade)
  - ZoneFacadeImpl.getListZones
    - ZoneServiceImpl.getZones  (via ZoneService)
      - CacheUtils.getFromCache  (see above)
      - ZoneRepository.listByLanguageAndCountry [DB ZONE]  [SQL SELECT Zone]
      - CacheUtils.putInCache  (see above)
  - ZoneFacadeImpl.convertToReadableZone
    - ReadableZonePopulator.populate
### GET /api/v2/category/{id}/variations -> ProductVariationApi.categoryVariantList
- CategoryFacadeImpl.categoryProductVariants  (via CategoryFacade)
  - CategoryServiceImpl.getById  (via CategoryService)  (see above)
  - ProductAttributeServiceImpl.getProductAttributesByCategoryLineage  (via ProductAttributeService)
    - ProductAttributeRepository.findOptionsByCategoryLineage [DB PRODUCT_ATTRIBUTE]  [SQL SELECT Category,ProductAttribute]
### POST /api/v2/private/product -> ProductApiV2.createV2
- Entity.setId(null)
- ProductDefinitionFacadeImpl.saveProductDefinition  (via ProductDefinitionFacade)
  - ProductServiceImpl.retrieveById  (via ProductService)  (see above)
  - PersistableProductDefinitionMapper.merge
    - product.Product.setId(null)
    - ManufacturerServiceImpl.getByCode  (via ManufacturerService)  (see above)
    - ProductTypeServiceImpl.getByCode  (via ProductTypeService)  (see above)
    - DateUtil.getDate
    - LanguageServiceImpl.getByCode  @Cacheable  (via LanguageService)  (see above)
    - ProductAvailability.setProductQuantityOrderMin(1)
    - ProductAvailability.setProductQuantityOrderMax(1)
    - ProductAvailability.setRegion(Constants.ALL_REGIONS)
    - price.ProductPrice.setDefaultPrice(true)
    - price.ProductPrice.setCode(ProductPriceEntity.DEFAULT_PRICE_CODE)
    - Description.setName(ProductPriceDescription.DEFAULT_PRICE_DESCRIPTION)
    - PersistableProductAttributeMapper.convert  (see above)
    - CategoryServiceImpl.getByCode  (via CategoryService)  (see above)
    - CategoryServiceImpl.getById  (via CategoryService)  (see above)
  - ProductServiceImpl.saveProduct  (via ProductService)  (see above)
### POST /api/v2/private/product/inventory -> ProductApiV2.create
- ProductCommonFacadeImpl.saveProduct  (via ProductCommonFacade)  (see above)
### POST /api/v2/private/product/productVariantGroup -> ProductVariantGroupApi.create
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantGroupFacadeImpl.create  (via ProductVariantGroupFacade)
  - PersistableProductVariantGroupMapper.convert
    - PersistableProductVariantGroupMapper.merge
      - PersistableProductVariantGroup.getproductVariants
      - ProductVariantServiceImpl.getByIds  (via ProductVariantService)
        - ProductVariantRepository.findByIds [DB PRODUCT_VARIANT]  [SQL SELECT ProductVariant]
      - ProductVariantImageServiceImpl.listByProductVariantGroup  (via ProductVariantImageService)
        - ProductVariantImageRepository.finByProductVariantGroup [DB PRODUCT_VAR_IMAGE]  [SQL SELECT ProductVariantImage]
  - ProductVariantGroupServiceImpl.saveOrUpdate  (via ProductVariantGroupService)
    - ProductVariantGroupRepository.save [DB PRODUCT_VARIANT_GROUP]
### DELETE /api/v2/private/product/productVariantGroup/{id} -> ProductVariantGroupApi.delete
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantGroupFacadeImpl.delete  (via ProductVariantGroupFacade)
  - ProductVariantGroupFacadeImpl.group
    - ProductVariantGroupServiceImpl.getById  (via ProductVariantGroupService)
      - ProductVariantGroupRepository.findOne [DB PRODUCT_VARIANT_GROUP]  [SQL SELECT ProductVariantGroup]
  - ProductVariantServiceImpl.getById  (via ProductVariantService)  (see above)
  - variant.ProductVariant.setProductVariantGroup(null)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v2/private/product/productVariantGroup/{id} -> ProductVariantGroupApi.get
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantGroupFacadeImpl.get  (via ProductVariantGroupFacade)
  - ProductVariantGroupFacadeImpl.group  (see above)
  - ReadableProductVariantGroupMapper.convert
    - ReadableProductVariantGroupMapper.merge
      - ReadableProductVariantGroup.setproductVariants
      - ReadableProductVariantGroupMapper.instance
        - ReadableProductVariantMapper.convert  (see above)
      - ReadableProductVariantGroupMapper.image
        - AbstractimageFilePath.buildCustomTypeImageUtils  (via ImageFilePath)  (see above)
### PUT /api/v2/private/product/productVariantGroup/{id} -> ProductVariantGroupApi.update
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantGroupFacadeImpl.update  (via ProductVariantGroupFacade)
  - ProductVariantGroupFacadeImpl.group  (see above)
  - PersistableProductVariantGroupMapper.merge  (see above)
  - ProductVariantGroupServiceImpl.saveOrUpdate  (via ProductVariantGroupService)  (see above)
### POST /api/v2/private/product/productVariantGroup/{id}/image -> ProductVariantGroupApi.addImage
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantGroupFacadeImpl.addImage  (via ProductVariantGroupFacade)
  - ProductVariantGroupFacadeImpl.group  (see above)
  - StaticContentFile.setFileContentType(FileContentType.VARIANT)
  - ContentServiceImpl.addContentFile  (via ContentService)  (see above)
  - ProductVariantGroupServiceImpl.saveOrUpdate  (via ProductVariantGroupService)  (see above)
### DELETE /api/v2/private/product/productVariantGroup/{id}/image/{imageId} -> ProductVariantGroupApi.removeImage
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantGroupFacadeImpl.removeImage  (via ProductVariantGroupFacade)
  - SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
  - ProductVariantGroupFacadeImpl.group  (see above)
  - ContentServiceImpl.removeFile  (via ContentService)  (see above)
  - SalesManagerEntityService.update  (interface, 4 implementations: CustomerReviewServiceImpl, ProductReviewServiceImpl, ProductServiceImpl, SalesManagerEntityServiceImpl)
### POST /api/v2/private/product/variation -> ProductVariationApi.create
- ProductVariationFacadeImpl.create  (via ProductVariationFacade)
  - ProductVariationFacadeImpl.exists
    - ProductVariationServiceImpl.getByCode  (via ProductVariationService)  (see above)
  - PersistableProductVariationMapper.convert
    - PersistableProductVariationMapper.merge
      - ProductOptionServiceImpl.getById  (via ProductOptionService)  (see above)
      - ProductOptionValueServiceImpl.getById  (via ProductOptionValueService)  (see above)
  - ProductVariationServiceImpl.saveOrUpdate  (via ProductVariationService)
    - SalesManagerEntityServiceImpl.update  (see above)
    - SalesManagerEntityServiceImpl.save  (see above)
### GET /api/v2/private/product/variation/unique -> ProductVariationApi.exists
- ProductVariationFacadeImpl.exists  (via ProductVariationFacade)  (see above)
### DELETE /api/v2/private/product/variation/{variationId} -> ProductVariationApi.delete
- ProductVariationFacadeImpl.delete  (via ProductVariationFacade)
  - ProductVariationServiceImpl.getById  (via ProductVariationService)
    - ProductVariationRepository.findOne [DB PRODUCT_VARIATION]  [SQL SELECT ProductVariation]
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v2/private/product/variation/{variationId} -> ProductVariationApi.get
- ProductVariationFacadeImpl.get  (via ProductVariationFacade)
  - ProductVariationServiceImpl.getById  (via ProductVariationService)  (see above)
  - ReadableProductVariationMapper.convert  (see above)
### PUT /api/v2/private/product/variation/{variationId} -> ProductVariationApi.update
- ProductVariationFacadeImpl.update  (via ProductVariationFacade)
  - ProductVariationServiceImpl.getById  (via ProductVariationService)  (see above)
  - PersistableProductVariationMapper.merge  (see above)
  - SalesManagerEntityServiceImpl.save  (via SalesManagerEntityService)  (see above)
### GET /api/v2/private/product/variations -> ProductVariationApi.list
- ProductVariationFacadeImpl.list  (via ProductVariationFacade)
  - ProductVariationServiceImpl.getByMerchant  (via ProductVariationService)
    - PageableProductVariationRepository.list [DB PRODUCT_VARIATION]  [SQL SELECT ProductVariation]
  - ProductVariationFacadeImpl.convert
    - ReadableProductVariationMapper.convert  (see above)
### DELETE /api/v2/private/product/{id} -> ProductApiV2.deleteV2
- ProductCommonFacadeImpl.deleteProduct  (via ProductCommonFacade)  (see above)
### GET /api/v2/private/product/{id} -> ProductApiV2.getV2
- ProductDefinitionFacadeImpl.getProduct  (via ProductDefinitionFacade)
  - ProductServiceImpl.findOne  (via ProductService)  (see above)
  - ReadableProductDefinitionMapper.convert
    - ReadableProductDefinitionMapper.merge
      - DateUtil.formatDate
      - ReadableProductDefinitionMapper.populateDescription
      - ReadableManufacturerMapper.convert  (see above)
      - ReadableCategoryMapper.convert  (see above)
      - ReadableProductTypeMapper.convert  (see above)
      - ReadableProductDefinitionMapper.convertImage
        - AbstractimageFilePath.buildProductImageUtils  (via ImageFilePath)  (see above)
      - ReadableInventoryMapper.convert  (see above)
### PUT /api/v2/private/product/{id} -> ProductApiV2.updateV2
- ProductDefinitionFacadeImpl.update  (via ProductDefinitionFacade)
  - ProductDefinitionFacadeImpl.saveProductDefinition  (see above)
### GET /api/v2/private/product/{id}/productVariantGroup -> ProductVariantGroupApi.list
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantGroupFacadeImpl.list  (via ProductVariantGroupFacade)
  - ProductVariantGroupServiceImpl.getByProductId  (via ProductVariantGroupService)
    - PageableProductVariantGroupRepository.findByProductId [DB PRODUCT_VARIANT_GROUP]  [SQL SELECT ProductVariantGroup]
  - ReadableProductVariantGroupMapper.convert  (see above)
  - ReadableEntityUtil.createReadableList  (see above)
### GET /api/v2/private/product/{id}/variant/{sku}/unique -> ProductVariantApi.exists
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantFacadeImpl.exists  (via ProductVariantFacade)
  - ProductCommonFacadeImpl.getProduct  (via ProductCommonFacade)
    - ProductServiceImpl.findOne  (via ProductService)  (see above)
    - ReadableProductPopulator.setimageUtils
    - ReadableProductPopulator.populate  (see above)
  - ProductVariantServiceImpl.exist  (via ProductVariantService)
    - ProductVariantRepository.existsBySkuAndProduct [DB PRODUCT_VARIANT]  [SQL SELECT ProductVariant]
### DELETE /api/v2/private/product/{id}/variant/{variantId} -> ProductVariantApi.delete
- ProductVariantFacadeImpl.delete  (via ProductVariantFacade)
  - ProductVariantFacadeImpl.getproductVariant
    - ProductVariantServiceImpl.getById  (via ProductVariantService)
      - ProductVariantRepository.findById [DB PRODUCT_VARIANT]  [SQL SELECT ProductVariant]
  - SalesManagerEntityService.delete  (interface, 25 implementations: CatalogService, CatalogServiceImpl, CategoryServiceImpl, ContentServiceImpl, CustomerAttributeServiceImpl, CustomerOptionServiceImpl, ...)
### GET /api/v2/private/product/{id}/variant/{variantId} -> ProductVariantApi.get
- ProductVariantFacadeImpl.get  (via ProductVariantFacade)
  - ProductVariantFacadeImpl.getproductVariant  (see above)
  - ReadableProductVariantMapper.convert  (see above)
### PUT /api/v2/private/product/{id}/variant/{variantId} -> ProductVariantApi.update
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantFacadeImpl.update  (via ProductVariantFacade)
  - ProductVariantFacadeImpl.getproductVariant  (see above)
  - PersistableProductVariantMapper.merge  (see above)
  - ProductVariantServiceImpl.saveProductVariant  (via ProductVariantService)
    - ProductVariantRepository.save [DB PRODUCT_VARIANT]
### GET /api/v2/private/product/{id}/variants -> ProductVariantApi.list
- ProductVariantFacadeImpl.list  (via ProductVariantFacade)
  - ProductFacade.getProduct  (interface, 2 implementations)
    - ProductFacadeImpl.getProduct
      - ProductServiceImpl.findOne  (via ProductService)  (see above)
    - ProductFacadeV2Impl.getProduct
      - ProductServiceImpl.findOne  (via ProductService)  (see above)
  - ProductVariantServiceImpl.getByProductId  (via ProductVariantService)
    - PageableProductVariantRepositoty.findByProductId [DB PRODUCT_VARIANT]  [SQL SELECT ProductVariant]
  - ReadableProductVariantMapper.convert  (see above)
  - ReadableEntityUtil.createReadableList  (see above)
### POST /api/v2/private/product/{productId}/variant -> ProductVariantApi.create
- UserFacadeImpl.authenticatedUser  (via UserFacade)
- UserFacadeImpl.authorizedGroup  (via UserFacade)  (see above)
- ProductVariantFacadeImpl.create  (via ProductVariantFacade)
  - ProductVariationServiceImpl.getByIds  (via ProductVariationService)
    - ProductVariationRepository.findByIds [DB PRODUCT_VARIATION]  [SQL SELECT ProductVariation]
  - Entity.setId(null)
  - PersistableProductVariantMapper.convert  (see above)
  - ProductVariantServiceImpl.saveProductVariant  (via ProductVariantService)  (see above)
### PATCH /api/v2/private/product/{sku} -> ProductApiV2.update
- ProductCommonFacadeImpl.update  (via ProductCommonFacade)
  - ProductServiceImpl.getBySku  (via ProductService)  (see above)
  - ProductCommonFacadeImpl.setAvailability
    - PricingServiceImpl.getAmount  (via PricingService)  (see above)
  - ProductServiceImpl.saveProduct  (via ProductService)  (see above)
### GET /api/v2/product/name/{friendlyUrl} -> ProductApiV2.getByfriendlyUrl
- ProductFacade.getProductBySeUrl  (interface, 2 implementations)
  - ProductFacadeImpl.getProductBySeUrl  (see above)
  - ProductFacadeV2Impl.getProductBySeUrl  (see above)
### POST /api/v2/product/{id}/variation -> ProductVariationApi.calculateVariant
- SalesManagerEntityService.getById  (interface, 9 implementations: ContentServiceImpl, CustomerServiceImpl, ManufacturerServiceImpl, PermissionService, PermissionServiceImpl, ProductAttributeServiceImpl, ...)
- PricingServiceImpl.calculateProductPrice  (via PricingService)  (see above)
- ReadableFinalPricePopulator.populate
  - PricingServiceImpl.getDisplayAmount  (via PricingService)  (see above)
  - ReadableProductPrice.setDiscounted(true)
### GET /api/v2/product/{sku} -> ProductApiV2.get
- ProductFacade.getProductByCode  (interface, 2 implementations)
  - ProductFacadeImpl.getProductByCode
    - ProductServiceImpl.getBySku  (via ProductService)  (see above)
    - ReadableProductPopulator.setimageUtils
    - ReadableProductPopulator.populate  (see above)
  - ProductFacadeV2Impl.getProductByCode
    - ProductServiceImpl.getBySku  (via ProductService)  (see above)
    - ReadableProductMapper.convert  (see above)
### GET /api/v2/products -> ProductApiV2.list
- ProductFacade.getProductListsByCriterias  (interface, 2 implementations)
  - ProductFacadeImpl.getProductListsByCriterias  (see above)
  - ProductFacadeV2Impl.getProductListsByCriterias  (see above)
### GET /api/v2/products/category/{friendlyUrl} -> ProductApiV2.list
- CategoryFacadeImpl.getCategoryByFriendlyUrl  (via CategoryFacade)  (see above)
- ProductFacade.getProductListsByCriterias  (interface, 2 implementations)
  - ProductFacadeImpl.getProductListsByCriterias  (see above)
  - ProductFacadeV2Impl.getProductListsByCriterias  (see above)
### GET /error -> ShopErrorController.handleCatchAllException
- (no project calls)
### POST /services/private/system/module -> SystemRESTController.createOrUpdateModule
- ModuleConfigurationServiceImpl.createOrUpdateModule  (via ModuleConfigurationService)
  - IntegrationModulesLoader.loadModule
  - ModuleConfigurationServiceImpl.getByCode
    - ModuleConfigurationRepository.findByCode [DB MODULE_CONFIGURATION]
  - SalesManagerEntityServiceImpl.delete  (see above)
  - SalesManagerEntityServiceImpl.create  (see above)
- AjaxResponse.setStatus(200)
### POST /services/private/system/optin -> SystemRESTController.createOptin
- AjaxResponse.setStatus(200)
### DELETE /services/private/system/optin/{code} -> SystemRESTController.deleteOptin
- AjaxResponse.setStatus(200)
### POST /services/private/system/optin/{code}/customer -> SystemRESTController.createOptinCustomer
- AjaxResponse.setStatus(200)
### GET /services/public/{store} -> StoreContactRESTController.store
- MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)  (see above)
- LanguageServiceImpl.getLanguagesMap  (via LanguageService)  (see above)
### POST /services/public/{store}/contact -> StoreContactRESTController.contact
- MerchantStoreServiceImpl.getByCode  (via MerchantStoreService)  (see above)
- LanguageServiceImpl.getLanguagesMap  (via LanguageService)  (see above)
- LocaleUtils.getLocale  (see above)
- EmailTemplatesUtils.sendContactEmail  @Async  (see above)
- AjaxResponse.setStatus(AjaxResponse.RESPONSE_STATUS_SUCCESS)
### ANY /static/files/{storeCode}/{fileName}.{extension} -> FilesController.downloadFile
- ContentServiceImpl.getContentFile  (via ContentService)  (see above)
### ANY /static/files/{storeCode}/{imageType}/{imageName}.{extension} -> ImagesController.printImage
- ContentServiceImpl.getContentFile  (via ContentService)  (see above)
### ANY /static/products/{storeCode}/{productCode}/{imageName}.{extension} -> ImagesController.printImage
- ProductImageServiceImpl.getProductImage  (via ProductImageService)
  - ProductImageGet.getProductImage  (interface, 7 implementations: GCPProductContentFileManager, ProductFileManagerImpl, S3ProductContentFileManager, infinispan.CmsImageFileManagerImpl, infinispan.CmsImageFileManagerImpl, local.CmsImageFileManagerImpl, ...)
### ANY /static/products/{storeCode}/{productCode}/{imageSize}/{imageName}.{extension} -> ImagesController.printImage
- ProductImageServiceImpl.getProductImage  (via ProductImageService)  (see above)
### ANY /static/{storeCode}/{imageType}/{productCode}/{imageName}.{extension} -> ImagesController.printImage
- ProductImageServiceImpl.getProductImage  (via ProductImageService)  (see above)
### main -> ShopApplication.main
- (no project calls)
### event value=ApplicationReadyEvent.class -> ShopApplicationConfiguration.applicationReadyCode
- (no project calls)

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
- **ApplicationSearchConfiguration** (config class, sm-core/src/main/java/com/salesmanager/core/business/configuration/ApplicationSearchConfiguration.java) — Reads search related properties required for search starter
  config: search.*
  methods: getClusterName(): String; setClusterName(String); getCredentials(): Credentials; setCredentials(Credentials); getHost(): List<SearchHost>; setHost(List<SearchHost>); getSearchLanguages(): List<String>; setSearchLanguages(List<String>)
- **CoreApplicationConfiguration** (config class, sm-core/src/main/java/com/salesmanager/core/business/configuration/CoreApplicationConfiguration.java)
- **DataConfiguration** (config class, sm-core/src/main/java/com/salesmanager/core/business/configuration/DataConfiguration.java)
  config: db.driverClass, db.jdbcUrl, db.user, db.password, hibernate.hbm2ddl.auto, hibernate.dialect, db.show.sql, db.preferredTestQuery, db.schema, db.preferredTestQuery, db.minPoolSize, db.maxPoolSize
  methods: dataSource(): HikariDataSource; entityManagerFactory(): LocalContainerEntityManagerFactoryBean; transactionManager(EntityManagerFactory): PlatformTransactionManager
- **DroolsBeanFactory** (component class, sm-core/src/main/java/com/salesmanager/core/business/configuration/DroolsBeanFactory.java)
  config: config.shipping.rule.priceByDistance, config.shipping.rule.shippingModuleDecision
  methods: getKieContainer(): KieContainer; getKieSession(): KieSession; getKieSession(Resource): KieSession; getDrlFromExcel(String): String
- **ModulesConfiguration** (config class, sm-core/src/main/java/com/salesmanager/core/business/configuration/ModulesConfiguration.java) — Contains injection of external shopizer starter modules
- **ProcessorsConfiguration** (config class, sm-core/src/main/java/com/salesmanager/core/business/configuration/ProcessorsConfiguration.java) — Pre and post processors triggered during certain actions such as order processing and shopping cart processing 2 types of processors - functions processors Triggered during defined simple events - ex add to cart checkout - calculation proce
  methods: orderTotalsPostProcessors(): List<OrderTotalPostProcessorModule> — Calculate processors
- **DbConfig** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/db/DbConfig.java)
  methods: dbCredentials(): DbCredentials
- **AsynchronousEventsConfiguration** (config class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/AsynchronousEventsConfiguration.java) — Events will be asynchronous (in a different thread)
  methods: simpleApplicationEventMulticaster(): ApplicationEventMulticaster
- **DeleteProductAttributeEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/DeleteProductAttributeEvent.java) : ProductEvent
  methods: getProductAttribute(): ProductAttribute
- **DeleteProductEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/DeleteProductEvent.java) : ProductEvent
- **DeleteProductImageEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/DeleteProductImageEvent.java) : ProductEvent
  methods: getProductImage(): ProductImage
- **DeleteProductVariantEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/DeleteProductVariantEvent.java) : ProductEvent
  methods: getVariant(): ProductVariant
- **ProductAttributeEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/ProductAttributeEvent.java) : ProductEvent
- **ProductEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/ProductEvent.java) : ApplicationEvent
  methods: getProduct(): Product
- **PublishProductAspect** (component class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/PublishProductAspect.java) — Aspect class that will trigger an event once a product is created Code inspired from http://www.discoversdk.com/blog/spring-event-handling-and-aop create product update product delete product decorate product variant product attribute produ
  methods: setEventPublisher(ApplicationEventPublisher); serviceMethods(); saveProductMethod(); entityCreationMethods(); createProductEvent(JoinPoint, Object); logBeforeDeleteProduct(JoinPoint); saveProductVariantMethod(); entityProductVariantCreationMethods(); createProductVariantEvent(JoinPoint, Object); logBeforeDeleteProductVariant(JoinPoint); saveProductImageMethod(); entityProductImageCreationMethods(); createProductImageEvent(JoinPoint, Object); logBeforeDeleteProductImage(JoinPoint); saveProductAttributeMethod(); entityProductAttributeCreationMethods(); createProductAttributeEvent(JoinPoint, Object); logBeforeDeleteProductAttribute(JoinPoint)
- **SaveProductAttributeEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/SaveProductAttributeEvent.java) : ProductEvent
  methods: getProductAttribute(): ProductAttribute
- **SaveProductEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/SaveProductEvent.java) : ProductEvent
- **SaveProductImageEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/SaveProductImageEvent.java) : ProductEvent
  methods: getProductImage(): ProductImage
- **SaveProductVariantEvent** (other class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/SaveProductVariantEvent.java) : ProductEvent
  methods: getVariant(): ProductVariant
- **IndexProductEventListener** (component class, sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/listeners/IndexProductEventListener.java) : ApplicationListener<ProductEvent> — Index product in search module if it is configured to do so ! Should receive events that a product was created or updated or deleted
  config: search.noindex
  methods: onApplicationEvent(ProductEvent) — Listens to ProductEvent and ProductVariantEvent
- **constants.Constants** (other class, sm-core/src/main/java/com/salesmanager/core/business/constants/Constants.java) — Constants used for sm-core
- **ShippingConstants** (other class, sm-core/src/main/java/com/salesmanager/core/business/constants/ShippingConstants.java)
- **SystemConstants** (other class, sm-core/src/main/java/com/salesmanager/core/business/constants/SystemConstants.java)
- **ConversionException** (other class, sm-core-model/src/main/java/com/salesmanager/core/business/exception/ConversionException.java) : Exception
- **ServiceException** (other class, sm-core-model/src/main/java/com/salesmanager/core/business/exception/ServiceException.java) : Exception — <p>Exception générée par les services de l'application.</p>
  methods: setMessageCode(String); getExceptionType(): int; setExceptionType(int); getMessageCode(): String
- **AssetsManager** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/common/AssetsManager.java)
- **ImageGet** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/common/ImageGet.java)
  methods: getImages(String, FileContentType): List<OutputContentFile>
- **ImageRemove** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/common/ImageRemove.java)
  methods: removeImages(String)
- **ContentAssetsManager** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ContentAssetsManager.java) : AssetsManager, FileGet, FilePut, FileRemove, FolderPut, FolderList, FolderRemove, Serializable
  methods: getCmsManager(): CMSManager; bucketName(): String; nodePath(String, FileContentType): String; nodePath(String): String; getOutputContentFile(byte[]): OutputContentFile; isInsideSubFolder(String): boolean; getName(String): String; indexOfLastSeparator(String): int
- **ContentImageGet** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ContentImageGet.java) : ImageGet
  methods: getImage(String, String, FileContentType): OutputContentFile; getImageNames(String, FileContentType): List<String>
- **ContentImageRemove** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ContentImageRemove.java) : ImageRemove
  methods: removeImage(String, FileContentType, String)
- **FileGet** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/FileGet.java) — Methods to retrieve the static content from the CMS
  methods: getFile(String, Optional<String>, FileContentType, String): OutputContentFile; getFileNames(String, Optional<String>, FileContentType): List<String>; getFiles(String, Optional<String>, FileContentType): List<OutputContentFile>
- **FilePut** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/FilePut.java)
  methods: addFile(String, Optional<String>, InputContentFile) — Add file to folder; addFiles(String, Optional<String>, List<InputContentFile>) — Add files to folder
- **FileRemove** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/FileRemove.java)
  methods: removeFile(String, FileContentType, String, Optional<String>); removeFiles(String, Optional<String>)
- **FolderList** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/FolderList.java)
  methods: listFolders(String, Optional<String>): List<String>
- **FolderPut** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/FolderPut.java)
  methods: addFolder(String, String, Optional<String>) — Create folder on root or on specific path
- **FolderRemove** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/FolderRemove.java)
  methods: removeFolder(String, String, Optional<String>)
- **ImagePut** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ImagePut.java)
  methods: addImage(String, InputContentFile); addImages(String, List<InputContentFile>)
- **StaticContentFileManager** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/StaticContentFileManager.java) : ContentAssetsManager
- **StaticContentFileManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/StaticContentFileManagerImpl.java) : StaticContentFileManager
  methods: addFile(String, Optional<String>, InputContentFile); addFiles(String, Optional<String>, List<InputContentFile>) — Implementation for add static data files. This method will called respected add files method of underlying CMSStaticContentManager. For CMS Content files {@link CmsStaticContentFileManagerImpl} will take care of adding given content images ; removeFile(String, FileContentType, String, Optional<String>); getFile(String, Optional<String>, FileContentType, String): OutputContentFile; getFileNames(String, Optional<String>, FileContentType): List<String>; getFiles(String, Optional<String>, FileContentType): List<OutputContentFile>; removeFiles(String, Optional<String>); setRemoveFile(FileRemove); getRemoveFile(): FileRemove; setGetFile(FileGet); getGetFile(): FileGet; setUploadFile(FilePut); getUploadFile(): FilePut; removeFolder(String, String, Optional<String>); addFolder(String, String, Optional<String>); getRemoveFolder(): FolderRemove; setRemoveFolder(FolderRemove); getAddFolder(): FolderPut; setAddFolder(FolderPut); listFolders(String, Optional<String>): List<String>; getListFolder(): FolderList; setListFolder(FolderList); getCmsManager(): CMSManager
- **S3StaticContentAssetsManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/aws/S3StaticContentAssetsManagerImpl.java) : ContentAssetsManager — Static content management with S3
  methods: getInstance(): S3StaticContentAssetsManagerImpl; getFile(String, Optional<String>, FileContentType, String): OutputContentFile; getFileNames(String, Optional<String>, FileContentType): List<String>; getFiles(String, Optional<String>, FileContentType): List<OutputContentFile>; addFile(String, Optional<String>, InputContentFile); addFiles(String, Optional<String>, List<InputContentFile>); removeFile(String, FileContentType, String, Optional<String>); removeFiles(String, Optional<String>); getCmsManager(): CMSManager; setCmsManager(CMSManager); addFolder(String, String, Optional<String>); removeFolder(String, String, Optional<String>); listFolders(String, Optional<String>): List<String>
- **GCPDownloadsManagerImpl** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/gcp/GCPDownloadsManagerImpl.java) : GCPStaticContentAssetsManagerImpl
- **GCPStaticContentAssetsManagerImpl** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/gcp/GCPStaticContentAssetsManagerImpl.java) : ContentAssetsManager — Content management for a given retailer using GC{ (Google Cloud Platform) Cloud Storage with buckets Linux/ Mac export GOOGLE_APPLICATION_CREDENTIALS="/path/to/file" For Windows set GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\file" following
  methods: getFile(String, Optional<String>, FileContentType, String): OutputContentFile; getFileNames(String, Optional<String>, FileContentType): List<String>; getFiles(String, Optional<String>, FileContentType): List<OutputContentFile>; addFile(String, Optional<String>, InputContentFile); addFiles(String, Optional<String>, List<InputContentFile>); removeFile(String, FileContentType, String, Optional<String>); removeFiles(String, Optional<String>); getCmsManager(): CMSManager; setCmsManager(CMSManager); addFolder(String, String, Optional<String>); removeFolder(String, String, Optional<String>); listFolders(String, Optional<String>): List<String>
- **infinispan.CmsStaticContentFileManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/infinispan/CmsStaticContentFileManagerImpl.java) : ContentAssetsManager — Manages - Images - Files (js, pdf, css...) on infinispan
  methods: stopFileManager(); getInstance(): CmsStaticContentFileManagerImpl; addFile(String, Optional<String>, InputContentFile) — <p> Method to add static content data for given merchant.Static content data can be of following type <pre> 1. CSS and JS files 2. Digital Data like audio or video </pre> </p> <p> Merchant store code will be used to create cache node where ; addFiles(String, Optional<String>, List<InputContentFile>) — <p> Method to add files for given store.Files will be stored in Infinispan and will be retrieved based on the storeID. Following steps will be performed to store static content files </p> <li>Merchant Node will be retrieved from the cacheTr; getFile(String, Optional<String>, FileContentType, String): OutputContentFile — Method to return static data for given Merchant store based on the file name. Content data will be searched in underlying Infinispan cache tree and {@link OutputStaticContentData} will be returned on finding an associated file. In case of n; getFiles(String, Optional<String>, FileContentType): List<OutputContentFile>; removeFile(String, FileContentType, String, Optional<String>); removeFiles(String, Optional<String>) — Removes the data in a given merchant node; getCacheManager(): CacheManager; setCacheManager(CacheManager); getFileNames(String, Optional<String>, FileContentType): List<String> — Queries the CMS to retrieve all static content files. Only the name of the file will be returned to the client; setRootName(String); getRootName(): String; addFolder(String, String, Optional<String>); removeFolder(String, String, Optional<String>); listFolders(String, Optional<String>): List<String>; getCmsManager(): CMSManager
- **local.CmsStaticContentFileManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/local/CmsStaticContentFileManagerImpl.java) : ContentAssetsManager — Manages - Images - Files (js, pdf, css...) on a local web server
  methods: getInstance(): CmsStaticContentFileManagerImpl; addFile(String, Optional<String>, InputContentFile) — <p> Method to add static content data for given merchant.Static content data can be of following type <pre> 1. CSS and JS files 2. Digital Data like audio or video </pre> </p> <p> Merchant store code will be used to create cache node where ; addFiles(String, Optional<String>, List<InputContentFile>) — <p> Method to add files for given store.Files will be stored in Infinispan and will be retrieved based on the storeID. Following steps will be performed to store static content files </p> <li>Merchant Node will be retrieved from the cacheTr; getFile(String, Optional<String>, FileContentType, String): OutputContentFile — Method to return static data for given Merchant store based on the file name. Content data will be searched in underlying Infinispan cache tree and {@link OutputStaticContentData} will be returned on finding an associated file. In case of n; getFiles(String, Optional<String>, FileContentType): List<OutputContentFile>; removeFile(String, FileContentType, String, Optional<String>); removeFiles(String, Optional<String>) — Removes the data in a given merchant node; getFileNames(String, Optional<String>, FileContentType): List<String> — Queries the CMS to retrieve all static content files. Only the name of the file will be returned to the client; setRootName(String); getRootName(): String; getCacheManager(): LocalCacheManagerImpl; setCacheManager(LocalCacheManagerImpl); addFolder(String, String, Optional<String>); removeFolder(String, String, Optional<String>); listFolders(String, Optional<String>): List<String>; getCmsManager(): CMSManager
- **CMSManager** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/CMSManager.java) — Marker interface
  methods: getRootName(): String; getLocation(): String
- **CacheManager** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/CacheManager.java) : CMSManager
  methods: getManager(): EmbeddedCacheManager; getTreeCache(): TreeCache
- **CacheManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/CacheManagerImpl.java) : CacheManager
  methods: getManager(): EmbeddedCacheManager; getTreeCache(): TreeCache
- **DownloadCacheManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/DownloadCacheManagerImpl.java) : CacheManagerImpl — Infinispan asset manager for download files
  methods: getRootName(): String; getLocation(): String
- **GCPCacheManagerImpl** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/GCPCacheManagerImpl.java) : CMSManager — Interaction with GCP (Google Cloud Platform) with AWS S3 https://cloud.google.com/storage/docs/uploading-objects#storage-upload-object-java
  config: config.cms.gcp.bucket
  methods: getRootName(): String; getBucketName(): String; getLocation(): String; setBucketName(String)
- **LocalCacheManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/LocalCacheManagerImpl.java) : CMSManager — Http server bootstrap
  methods: getRootName(): String; getLocation(): String
- **S3CacheManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/S3CacheManagerImpl.java) : CMSManager — Interaction with AWS S3 https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/examples-s3-transfermanager.html
  methods: getRootName(): String; getLocation(): String; getBucketName(): String; getRegionName(): String
- **StaticContentCacheManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/StaticContentCacheManagerImpl.java) : CacheManagerImpl — Cache manager to handle static content data in Infinispan cache. static content data can be of following type <pre> 1. CSS files. 2. JS Files. 3. Digital Data. </pre>
  methods: getLocation(): String; getRootName(): String
- **StoreCacheManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/StoreCacheManagerImpl.java) : CacheManagerImpl — Infinispan asset manager
  methods: getRootName(): String; getLocation(): String
- **VendorCacheManager** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/impl/VendorCacheManager.java)
  methods: getInstance(): VendorCacheManager; getManager(): EmbeddedCacheManager
- **ProductAssetsManager** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/ProductAssetsManager.java) : AssetsManager, ProductImageGet, ProductImagePut, ProductImageRemove, Serializable
- **ProductFileManager** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/ProductFileManager.java) : ProductImagePut, ProductImageGet, ProductImageRemove
- **ProductFileManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/ProductFileManagerImpl.java) : ProductFileManager
  methods: getConfiguration(): CoreConfiguration; setConfiguration(CoreConfiguration); getRemoveImage(): ProductImageRemove; setRemoveImage(ProductImageRemove); addProductImage(ProductImage, ImageContentFile); getProductImage(ProductImage): OutputContentFile; getImages(String, FileContentType): List<OutputContentFile>; getImages(Product): List<OutputContentFile>; removeProductImage(ProductImage); removeProductImages(Product); removeImages(String); getUploadImage(): ProductImagePut; setUploadImage(ProductImagePut); getGetImage(): ProductImageGet; setGetImage(ProductImageGet); getProductImage(String, String, String): OutputContentFile; getProductImage(String, String, String, ProductImageSize): OutputContentFile
- **ProductImageGet** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/ProductImageGet.java) : ImageGet
  methods: getProductImage(String, String, String): OutputContentFile — Used for accessing the path directly; getProductImage(String, String, String, ProductImageSize): OutputContentFile; getProductImage(ProductImage): OutputContentFile; getImages(Product): List<OutputContentFile>
- **ProductImagePut** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/ProductImagePut.java)
  methods: addProductImage(ProductImage, ImageContentFile)
- **ProductImageRemove** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/ProductImageRemove.java) : ImageRemove
  methods: removeProductImage(ProductImage); removeProductImages(Product)
- **S3ProductContentFileManager** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/aws/S3ProductContentFileManager.java) : ProductAssetsManager — Product content file manager with AWS S3
  methods: getInstance(): S3ProductContentFileManager; getImages(String, FileContentType): List<OutputContentFile>; removeImages(String); removeProductImage(ProductImage); removeProductImages(Product); getProductImage(String, String, String): OutputContentFile; getProductImage(String, String, String, ProductImageSize): OutputContentFile; getProductImage(ProductImage): OutputContentFile; getImages(Product): List<OutputContentFile>; addProductImage(ProductImage, ImageContentFile); getName(String): String; indexOfLastSeparator(String): int; getCmsManager(): CMSManager; setCmsManager(CMSManager)
- **GCPProductContentFileManager** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/gcp/GCPProductContentFileManager.java) : ProductAssetsManager
  methods: getProductImage(String, String, String): OutputContentFile; getProductImage(String, String, String, ProductImageSize): OutputContentFile; getProductImage(ProductImage): OutputContentFile; getImages(Product): List<OutputContentFile>; getImages(String, FileContentType): List<OutputContentFile> — List files; addProductImage(ProductImage, ImageContentFile); removeProductImage(ProductImage); removeProductImages(Product); removeImages(String)
- **infinispan.CmsImageFileManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/infinispan/CmsImageFileManagerImpl.java) : ProductAssetsManager — Manager for storing in retrieving image files from the CMS This is a layer on top of Infinispan https://docs.jboss.org/author/display/ISPN/Tree+API+Module Manages - Product images
  methods: stopFileManager() — Requires to stop the engine when image servlet un-deploys; getInstance(): CmsImageFileManagerImpl; addProductImage(ProductImage, ImageContentFile) — root -productFiles -merchant-id PRODUCT-ID(key) -> CacheAttribute(value) - image 1 - image 2 - image 3; getProductImage(ProductImage): OutputContentFile; getImages(MerchantStore, FileContentType): List<OutputContentFile>; getImages(Product): List<OutputContentFile>; removeImages(String); removeProductImage(ProductImage); removeProductImages(Product); getImages(String, FileContentType): List<OutputContentFile>; getProductImage(String, String, String): OutputContentFile; getProductImage(String, String, String, ProductImageSize): OutputContentFile; getCacheManager(): CacheManager; setCacheManager(CacheManager); setRootName(String); getRootName(): String
- **local.CmsImageFileManagerImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/local/CmsImageFileManagerImpl.java) : ProductAssetsManager — Manager for storing and deleting image files from the CMS which is a web server Manages - Product images
  methods: getInstance(): CmsImageFileManagerImpl; addProductImage(ProductImage, ImageContentFile) — root/products/<merchant id>/<product id>/1.jpg; getProductImage(ProductImage): OutputContentFile; getImages(MerchantStore, FileContentType): List<OutputContentFile>; getImages(Product): List<OutputContentFile>; removeImages(String); removeProductImage(ProductImage); removeProductImages(Product); getImages(String, FileContentType): List<OutputContentFile>; getProductImage(String, String, String): OutputContentFile; getProductImage(String, String, String, ProductImageSize): OutputContentFile; setRootName(String); getRootName(): String; getCacheManager(): LocalCacheManagerImpl; setCacheManager(LocalCacheManagerImpl)
- **DefaultEmailSenderImpl** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/email/DefaultEmailSenderImpl.java) : EmailModule
  methods: send(Email); getFreemarkerMailConfiguration(): Configuration; setFreemarkerMailConfiguration(Configuration); getMailSender(): JavaMailSender; setMailSender(JavaMailSender); getEmailConfig(): EmailConfig; setEmailConfig(EmailConfig)
- **Email** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/email/Email.java) : Serializable
  methods: getFrom(): String; setFrom(String); getTo(): String; setTo(String); getSubject(): String; setSubject(String); getTemplateName(): String; setTemplateName(String); getTemplateTokens(): Map<String, String>; setTemplateTokens(Map<String, String>); setFromEmail(String); getFromEmail(): String
- **EmailComponent** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/email/EmailComponent.java) : HtmlEmailSender
  config: config.emailSender
  methods: send(Email); setEmailConfig(EmailConfig)
- **EmailConfig** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/email/EmailConfig.java) : JSONAware
  methods: toJSONString(): String; isSmtpAuth(): boolean; setSmtpAuth(boolean); isStarttls(): boolean; setStarttls(boolean); setEmailTemplatesPath(String); getEmailTemplatesPath(): String; getHost(): String; setHost(String); getPort(): String; setPort(String); getProtocol(): String; setProtocol(String); getUsername(): String; setUsername(String); getPassword(): String; setPassword(String)
- **EmailModule** (component interface, sm-core/src/main/java/com/salesmanager/core/business/modules/email/EmailModule.java)
  methods: send(Email); setEmailConfig(EmailConfig)
- **HtmlEmailSender** (component interface, sm-core/src/main/java/com/salesmanager/core/business/modules/email/HtmlEmailSender.java)
  methods: send(Email); setEmailConfig(EmailConfig)
- **SESEmailSenderImpl** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/email/SESEmailSenderImpl.java) : EmailModule — AWS HTML email sender
  config: config.emailSender.region
  methods: send(Email); setEmailConfig(EmailConfig)
- **integration.IntegrationException** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/IntegrationException.java) : ServiceException
  methods: getErrorCode(): int; setErrorCode(int); setErrorFields(List<String>); getErrorFields(): List<String>
- **BeanStreamPayment** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/BeanStreamPayment.java) : PaymentModule
  methods: initTransaction(MerchantStore, Customer, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorize(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; capture(MerchantStore, Customer, Order, Transaction, IntegrationConfiguration, IntegrationModule): Transaction; authorizeAndCapture(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; refund(boolean, MerchantStore, Transaction, Order, BigDecimal, IntegrationConfiguration, IntegrationModule): Transaction; validateModuleConfiguration(IntegrationConfiguration, MerchantStore)
- **BraintreePayment** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/BraintreePayment.java) : PaymentModule
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); initTransaction(MerchantStore, Customer, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorize(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; capture(MerchantStore, Customer, Order, Transaction, IntegrationConfiguration, IntegrationModule): Transaction; authorizeAndCapture(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; refund(boolean, MerchantStore, Transaction, Order, BigDecimal, IntegrationConfiguration, IntegrationModule): Transaction
- **MoneyOrderPayment** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/MoneyOrderPayment.java) : PaymentModule
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); initTransaction(MerchantStore, Customer, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorize(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorizeAndCapture(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; refund(boolean, MerchantStore, Transaction, Order, BigDecimal, IntegrationConfiguration, IntegrationModule): Transaction; capture(MerchantStore, Customer, Order, Transaction, IntegrationConfiguration, IntegrationModule): Transaction
- **PayPalExpressCheckoutPayment** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/PayPalExpressCheckoutPayment.java) : PaymentModule
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); initTransaction(MerchantStore, Customer, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorize(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; initPaypalTransaction(MerchantStore, List<ShoppingCartItem>, OrderTotalSummary, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorizeAndCapture(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; refund(boolean, MerchantStore, Transaction, Order, BigDecimal, IntegrationConfiguration, IntegrationModule): Transaction; capture(MerchantStore, Customer, Order, Transaction, IntegrationConfiguration, IntegrationModule): Transaction
- **PayPalRestPayment** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/PayPalRestPayment.java) : PaymentModule
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); initTransaction(MerchantStore, Customer, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorize(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorizeAndCapture(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; refund(boolean, MerchantStore, Transaction, Order, BigDecimal, IntegrationConfiguration, IntegrationModule): Transaction; capture(MerchantStore, Customer, Order, Transaction, IntegrationConfiguration, IntegrationModule): Transaction
- **Stripe3Payment** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/Stripe3Payment.java) : PaymentModule
  methods: initTransaction(MerchantStore, Customer, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; validateModuleConfiguration(IntegrationConfiguration, MerchantStore); authorize(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; capture(MerchantStore, Customer, Order, Transaction, IntegrationConfiguration, IntegrationModule): Transaction; authorizeAndCapture(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; refund(boolean, MerchantStore, Transaction, Order, BigDecimal, IntegrationConfiguration, IntegrationModule): Transaction
- **StripePayment** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/StripePayment.java) : PaymentModule
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); initTransaction(MerchantStore, Customer, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; authorize(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; capture(MerchantStore, Customer, Order, Transaction, IntegrationConfiguration, IntegrationModule): Transaction; authorizeAndCapture(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; refund(boolean, MerchantStore, Transaction, Order, BigDecimal, IntegrationConfiguration, IntegrationModule): Transaction
- **CustomShippingQuoteRules** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/CustomShippingQuoteRules.java) : ShippingQuoteModule
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); getCustomModuleConfiguration(MerchantStore): CustomIntegrationConfiguration; getShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, Locale): List<ShippingOption>
- **CustomWeightBasedShippingQuote** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/CustomWeightBasedShippingQuote.java) : ShippingQuoteModule
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); getCustomModuleConfiguration(MerchantStore): CustomIntegrationConfiguration; getShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, Locale): List<ShippingOption>
- **DecisionResponse** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/DecisionResponse.java)
  methods: getModuleName(): String; setModuleName(String); getCustomPrice(): String; setCustomPrice(String)
- **DefaultPackagingImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/DefaultPackagingImpl.java) : Packaging
  methods: getBoxPackagesDetails(List<ShippingProduct>, MerchantStore): List<PackageDetails>; getItemPackagesDetails(List<ShippingProduct>, MerchantStore): List<PackageDetails>
- **PackingBox** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/DefaultPackagingImpl.java)
  methods: getVolumeLeft(): double; setVolumeLeft(double); getWeight(): double; setWeight(double); getWeightLeft(): double; setWeightLeft(double)
- **PriceByDistanceShippingQuoteRules** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/PriceByDistanceShippingQuoteRules.java) : ShippingQuoteModule — Requires to set pre-processor distance calculator pre-processor calculates the distance (in kilometers [can be changed to miles]) based on delivery address when that module is invoked during process it will calculate the price DISTANCE * PR
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); getCustomModuleConfiguration(MerchantStore): CustomIntegrationConfiguration; getShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, Locale): List<ShippingOption>
- **ShippingDecisionPreProcessorImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/ShippingDecisionPreProcessorImpl.java) : ShippingQuotePrePostProcessModule — Decides which shipping method is going to be used based on a decision table
  methods: prePostProcessShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, List<IntegrationModule>, Locale); getModuleCode(): String
- **ShippingDistancePreProcessorImpl** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/ShippingDistancePreProcessorImpl.java) : ShippingQuotePrePostProcessModule — Uses google api to get lng, lat and distance in km for a given delivery address The route will be displayed on a map to the end user and available from the admin section The module can be configured to use miles by changing distance.inMeter
  config: config.shippingDistancePreProcessor.apiKey, config.shippingDistancePreProcessor.acceptedZones
  methods: getAllowedZonesCodes(): List<String>; setAllowedZonesCodes(List<String>); prePostProcessShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, List<IntegrationModule>, Locale); getModuleCode(): String
- **ShippingInputParameters** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/ShippingInputParameters.java)
  methods: getModuleName(): String; setModuleName(String); getWeight(): long; setWeight(long); getVolume(): long; setVolume(long); getCountry(): String; setCountry(String); getProvince(): String; setProvince(String); getDistance(): long; setDistance(long); getPriceQuote(): String; setPriceQuote(String); toString(): String; getSize(): long; setSize(long); getPrice(): int; setPrice(int)
- **StorePickupShippingQuote** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/StorePickupShippingQuote.java) : ShippingQuoteModule, ShippingQuotePrePostProcessModule — Store pick up shipping module Requires a configuration of a message note to be printed to the client and a price for calculation (should be configured to 0) Calculates a ShippingQuote with a price set to the price configured
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); getShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, Locale): List<ShippingOption>; getCustomModuleConfiguration(MerchantStore): CustomIntegrationConfiguration; prePostProcessShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, List<IntegrationModule>, Locale); getModuleCode(): String
- **UPSParsedElements** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/UPSShippingQuote.java)
  methods: addOption(ShippingOption); getOptions(): List<ShippingOption>; getStatusCode(): String; setStatusCode(String); getStatusMessage(): String; setStatusMessage(String); getError(): String; setError(String); getErrorCode(): String; setErrorCode(String)
- **UPSShippingQuote** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/UPSShippingQuote.java) : ShippingQuoteModule — Integrates with UPS online API
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); getShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, Locale): List<ShippingOption>; getCustomModuleConfiguration(MerchantStore): CustomIntegrationConfiguration
- **USPSParsedElements** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/USPSShippingQuote.java)
  methods: addOption(ShippingOption); getOptions(): List; getStatusCode(): String; setStatusCode(String); getStatusMessage(): String; setStatusMessage(String); getError(): String; setError(String); getErrorCode(): String; setErrorCode(String)
- **USPSShippingQuote** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/USPSShippingQuote.java) : ShippingQuoteModule — Integrates with USPS online API
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); getShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, Locale): List<ShippingOption>; getCustomModuleConfiguration(MerchantStore): CustomIntegrationConfiguration
- **InvoiceModule** (other interface, sm-core/src/main/java/com/salesmanager/core/business/modules/order/InvoiceModule.java)
  methods: createInvoice(MerchantStore, Order, Language): ByteArrayOutputStream
- **ODSInvoiceModule** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/order/ODSInvoiceModule.java) : InvoiceModule
  methods: createInvoice(MerchantStore, Order, Language): ByteArrayOutputStream
- **ManufacturerShippingCodeOrderTotalModuleImpl** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/order/total/ManufacturerShippingCodeOrderTotalModuleImpl.java) : OrderTotalPostProcessorModule — Add variation to the OrderTotal This has to be defined in shopizer-core-ordertotal-processors
  methods: getPricingService(): PricingService; setPricingService(PricingService); caculateProductPiceVariation(OrderSummary, ShoppingCartItem, Product, Customer, MerchantStore): OrderTotal; getName(): String; setName(String); getCode(): String; setCode(String)
- **OrderTotalInputParameters** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/order/total/OrderTotalInputParameters.java) — Input itm to be added to drules engine
  methods: getDiscount(): Double; setDiscount(Double); getTotalCode(): String; setTotalCode(String); getItemManufacturerCode(): String; setItemManufacturerCode(String); getItemCategoryCode(): String; setItemCategoryCode(String); getProductId(): long; setProductId(long); getShippingMethod(): String; setShippingMethod(String); getPromoCode(): String; setPromoCode(String); getDate(): Date; setDate(Date)
- **OrderTotalResponse** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/order/total/OrderTotalResponse.java)
  methods: getDiscount(): Double; setDiscount(Double); getExpiration(): String; setExpiration(String)
- **PromoCodeCalculatorModule** (component class, sm-core/src/main/java/com/salesmanager/core/business/modules/order/total/PromoCodeCalculatorModule.java) : OrderTotalPostProcessorModule
  methods: getName(): String; setName(String); getCode(): String; setCode(String); caculateProductPiceVariation(OrderSummary, ShoppingCartItem, Product, Customer, MerchantStore): OrderTotal
- **EncryptionImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/utils/EncryptionImpl.java) : Encryption
  methods: encrypt(String): String; decrypt(String): String; getSecretKey(): String; setSecretKey(String)
- **GeoLocationImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/modules/utils/GeoLocationImpl.java) : GeoLocation — Using Geolite2 City database http://dev.maxmind.com/geoip/geoip2/geolite2/#Databases
  methods: getAddress(String): Address
- **CatalogEntryRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/catalog/CatalogEntryRepository.java) : JpaRepository<CatalogCategoryEntry, Long>
- **CatalogRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/catalog/CatalogRepository.java) : JpaRepository<Catalog, Long>
  methods: findById(Long, Integer): Optional<Catalog>; findByCode(String, Integer): Optional<Catalog>; existsByCode(String, Integer): boolean
- **PageableCatalogEntryRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/catalog/PageableCatalogEntryRepository.java) : PagingAndSortingRepository<CatalogCategoryEntry, Long>
  methods: listByCatalog(Long, Integer, Integer, String, Pageable): Page<CatalogCategoryEntry>
- **PageableCatalogRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/catalog/PageableCatalogRepository.java) : PagingAndSortingRepository<Catalog, Long>
  methods: listByStore(Integer, String, Pageable): Page<Catalog>
- **CategoryDescriptionRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/category/CategoryDescriptionRepository.java) : JpaRepository<CategoryDescription, Long>
  methods: listByCategoryId(Long): List<CategoryDescription>
- **CategoryRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/category/CategoryRepository.java) : CategoryRepositoryCustom, JpaRepository<Category, Long>
  methods: listByFriendlyUrl(Integer, String): List<Category>; findByFriendlyUrl(Integer, String, Integer): Category; findByName(Integer, String, Integer): List<Category>; findByCode(Integer, String): Category; findByCodes(Integer, List<String>, Integer): List<Category>; findByIds(Integer, List<Long>, Integer): List<Category>; findById(Integer, Long, Integer): Category; findByIdAndLanguage(Long, Integer): Category; findByIdAndStore(Long, Integer): Category; findById(Long, String): Category; findById(Long): Optional<Category>; findByCode(String, String): Category; findOne(Long): Category; findByLineage(Integer, String): List<Category>; findByLineage(String, String): List<Category>; findByDepth(Integer, int): List<Category>; findByDepth(Integer, int, Integer): List<Category>; find(Integer, int, Integer, String): List<Category>; findByDepthFilterByFeatured(Integer, int, Integer): List<Category>; findByParent(Long, Integer): List<Category>; findByStore(Integer, Integer): List<Category>; findByStore(Integer): List<Category>; count(Integer): int
- **CategoryRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/category/CategoryRepositoryCustom.java)
  methods: countProductsByCategories(MerchantStore, List<Long>): List<Object[]>; listByStoreAndParent(MerchantStore, Category): List<Category>; listByProduct(MerchantStore, Long): List<Category>
- **CategoryRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/category/CategoryRepositoryImpl.java) : CategoryRepositoryCustom
  methods: countProductsByCategories(MerchantStore, List<Long>): List<Object[]>; listByStoreAndParent(MerchantStore, Category): List<Category>; listByProduct(MerchantStore, Long): List<Category>
- **PageableCategoryRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/category/PageableCategoryRepository.java) : PagingAndSortingRepository<Category, Long>
  methods: listByStore(Integer, Integer, String, Pageable): Page<Category>
- **PageableCategoryRepositoryCustom** (other interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/category/PageableCategoryRepositoryCustom.java)
  methods: listByStore(Integer, Integer, String, Pageable): Page<Category>
- **PageableCategoryRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/category/PageableCategoryRepositoryImpl.java) : PageableCategoryRepositoryCustom
  methods: listByStore(Integer, Integer, String, Pageable): Page<Category>
- **ProductRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/ProductRepository.java) : ProductRepositoryCustom, JpaRepository<Product, Long>
  methods: existsBySku(String, Integer): boolean; findBySku(String, Integer): List<Object>
- **ProductRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/ProductRepositoryCustom.java)
  methods: listByStore(MerchantStore, Language, ProductCriteria): ProductList; getProductWithOnlyMerchantStoreById(Long): Product; getByFriendlyUrl(MerchantStore, String, Locale): Product; getProductsListByCategories(Set): List<Product>; getProductsListByCategories(Set<Long>, Language): List<Product>; getProductsListByIds(Set<Long>): List<Product>; listByTaxClass(TaxClass): List<Product>; listByStore(MerchantStore): List<Product>; getProductForLocale(long, Language, Locale): Product; getById(Long): Product; getById(Long, MerchantStore): Product; getByCode(String, Language): Product — Get product by code; getByCode(String, MerchantStore): Product — Get product by code; getById(Long, MerchantStore, Language): Product; getProductsForLocale(MerchantStore, Set<Long>, Language, Locale): List<Product>
- **ProductRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/ProductRepositoryImpl.java) : ProductRepositoryCustom
  methods: getById(Long, MerchantStore): Product; getById(Long): Product; getProductWithOnlyMerchantStoreById(Long): Product; getByCode(String, Language): Product; getByCode(String, MerchantStore): Product; getByFriendlyUrl(MerchantStore, String, Locale): Product; getProductsForLocale(MerchantStore, Set<Long>, Language, Locale): List<Product>; getProductForLocale(long, Language, Locale): Product; getProductsListByCategories(Set): List<Product>; getProductsListByCategories(Set<Long>, Language): List<Product>; getProductsListByIds(Set<Long>): List<Product>; listByStore(MerchantStore, Language, ProductCriteria): ProductList — This query is used for filtering products based on criterias Main query for getting product list based on input criteria ze method; listByStore(MerchantStore): List<Product>; listByTaxClass(TaxClass): List<Product>; getById(Long, MerchantStore, Language): Product
- **PageableProductAttributeRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/attribute/PageableProductAttributeRepository.java) : PagingAndSortingRepository<Category, Long>
  methods: findByProductId(Integer, Long, Integer, Pageable): Page<ProductAttribute>; findByProductId(Integer, Long, Pageable): Page<ProductAttribute>
- **PageableProductOptionRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/attribute/PageableProductOptionRepository.java) : PagingAndSortingRepository<ProductOption, Long>
  methods: listOptions(int, String, Pageable): Page<ProductOption>
- **PageableProductOptionValueRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/attribute/PageableProductOptionValueRepository.java) : PagingAndSortingRepository<ProductOptionValue, Long>
  methods: listOptionValues(int, String, Pageable): Page<ProductOptionValue>
- **ProductAttributeRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/attribute/ProductAttributeRepository.java) : JpaRepository<ProductAttribute, Long>
  methods: findOne(Long): ProductAttribute; findByOptionId(Integer, Long): List<ProductAttribute>; findByOptionValueId(Integer, Long): List<ProductAttribute>; findByAttributeIds(Integer, Long, List<Long>): List<ProductAttribute>; findByProductId(Integer, Long): List<ProductAttribute>; findOptionsByCategoryLineage(Integer, String, Integer): List<ProductAttribute>
- **ProductOptionRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/attribute/ProductOptionRepository.java) : JpaRepository<ProductOption, Long>
  methods: findOne(Long): ProductOption; findOne(Integer, Long): ProductOption; findByStoreId(Integer, Integer): List<ProductOption>; findByName(Integer, String, Integer): List<ProductOption>; findByCode(Integer, String): ProductOption; findByReadOnly(Integer, Integer, boolean): List<ProductOption>
- **ProductOptionSetRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/attribute/ProductOptionSetRepository.java) : JpaRepository<ProductOptionSet, Long>
  methods: findOne(Integer, Long, Integer): ProductOptionSet; findByStore(Integer, Integer): List<ProductOptionSet>; findByProductType(Long, Integer, Integer): List<ProductOptionSet>; findByCode(Integer, String): ProductOptionSet
- **ProductOptionValueRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/attribute/ProductOptionValueRepository.java) : JpaRepository<ProductOptionValue, Long>
  methods: findOne(Long): ProductOptionValue; findOne(Integer, Long): ProductOptionValue; findByStoreId(Integer, Integer): List<ProductOptionValue>; findByCode(Integer, String): ProductOptionValue; findByName(Integer, String, Integer): List<ProductOptionValue>; findByReadOnly(Integer, Integer, boolean): List<ProductOptionValue>
- **PageableProductAvailabilityRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/availability/PageableProductAvailabilityRepository.java) : PagingAndSortingRepository<ProductAvailability, Long>
  methods: listByStore(Long, Integer, String, Pageable): Page<ProductAvailability>; listByStore(Integer, Pageable): Page<ProductAvailability>; getByProductId(Long, String, Pageable): Page<ProductAvailability>; getBySku(String, String, Pageable): Page<ProductAvailability>; getBySku(String, Pageable): Page<ProductAvailability>
- **ProductAvailabilityRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/availability/ProductAvailabilityRepository.java) : JpaRepository<ProductAvailability, Long>
  methods: getById(Long): ProductAvailability; getById(Long, int): ProductAvailability; getBySku(String, String): List<ProductAvailability>; getBySku(String): List<ProductAvailability>
- **DigitalProductRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/file/DigitalProductRepository.java) : JpaRepository<DigitalProduct, Long>
  methods: findByProduct(Integer, Long): DigitalProduct; findOne(Long): DigitalProduct
- **ProductImageRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/image/ProductImageRepository.java) : JpaRepository<ProductImage, Long>
  methods: findOne(Long): ProductImage; finById(Long, Long, String): ProductImage
- **ManufacturerRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/manufacturer/ManufacturerRepository.java) : JpaRepository<Manufacturer, Long>
  methods: countByProduct(Long): Long; findByStoreAndLanguage(Integer, Integer): List<Manufacturer>; findOne(Long): Manufacturer; findByStore(Integer): List<Manufacturer>; findByStore(Integer, Integer, String): List<Manufacturer>; findByCategoriesAndLanguage(List<Long>, Integer): List<Manufacturer>; findByCodeAndMerchandStore(String, Integer): Manufacturer; count(Integer): int; findByProductInCategoryId(Integer, String, Integer): List<Manufacturer>
- **PageableManufacturerRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/manufacturer/PageableManufacturerRepository.java) : PagingAndSortingRepository<Manufacturer, Long>
  methods: findByStore(Integer, Integer, String, Pageable): Page<Manufacturer>; findByStore(Integer, String, Pageable): Page<Manufacturer>
- **ProductPriceRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/price/ProductPriceRepository.java) : JpaRepository<ProductPrice, Long>
  methods: findOne(Long): ProductPrice; findByProduct(String, String): List<ProductPrice>; findByProduct(String, Long, String): ProductPrice; findByProductInventoty(String, Long, String): List<ProductPrice>
- **ProductRelationshipRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/relationship/ProductRelationshipRepository.java) : ProductRelationshipRepositoryCustom, JpaRepository<ProductRelationship, Long>
- **ProductRelationshipRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/relationship/ProductRelationshipRepositoryCustom.java)
  methods: getByType(MerchantStore, String, Language): List<ProductRelationship>; getByType(MerchantStore, String, Product, Language): List<ProductRelationship>; getByGroup(MerchantStore, String): List<ProductRelationship>; getGroups(MerchantStore): List<ProductRelationship>; getByType(MerchantStore, String): List<ProductRelationship>; getGroupByType(MerchantStore, String): List<ProductRelationship>; listByProducts(Product): List<ProductRelationship>; getByType(MerchantStore, String, Product): List<ProductRelationship>; getByTypeAndRelatedProduct(MerchantStore, String, Product): List<ProductRelationship>
- **ProductRelationshipRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/relationship/ProductRelationshipRepositoryImpl.java) : ProductRelationshipRepositoryCustom
  methods: getByType(MerchantStore, String, Product, Language): List<ProductRelationship>; getGroupByType(MerchantStore, String): List<ProductRelationship>; getByType(MerchantStore, String, Language): List<ProductRelationship>; getByGroup(MerchantStore, String): List<ProductRelationship>; getGroups(MerchantStore): List<ProductRelationship>; getByType(MerchantStore, String): List<ProductRelationship>; listByProducts(Product): List<ProductRelationship>; getByType(MerchantStore, String, Product): List<ProductRelationship>; getByTypeAndRelatedProduct(MerchantStore, String, Product): List<ProductRelationship>
- **ProductReviewRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/review/ProductReviewRepository.java) : JpaRepository<ProductReview, Long>
  methods: findOne(Long): ProductReview; findByCustomer(Long): List<ProductReview>; findByProduct(Long): List<ProductReview>; findByProductNoCustomers(Long): List<ProductReview>; findByProduct(Long, Integer): List<ProductReview>; findByProductAndCustomer(Long, Long): ProductReview
- **PageableProductTypeRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/type/PageableProductTypeRepository.java) : PagingAndSortingRepository<ProductType, Long>
  methods: listByStore(Integer, Pageable): Page<ProductType>
- **ProductTypeRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/type/ProductTypeRepository.java) : JpaRepository<ProductType, Long>
  methods: findByCode(String): ProductType; findByCode(String, Integer): ProductType; findById(Long, Integer, int): ProductType; findById(Long, Integer): ProductType; findByIds(List<Long>, Integer, int): List<ProductType>
- **PageableProductVariantGroupRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/variant/PageableProductVariantGroupRepository.java) : PagingAndSortingRepository<ProductVariantGroup, Long>
  methods: findByProductId(Integer, Long, Pageable): Page<ProductVariantGroup>
- **PageableProductVariantRepositoty** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/variant/PageableProductVariantRepositoty.java) : PagingAndSortingRepository<ProductVariant, Long>
  methods: findByProductId(Integer, Long, Pageable): Page<ProductVariant>
- **ProductVariantGroupRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/variant/ProductVariantGroupRepository.java) : JpaRepository<ProductVariantGroup, Long>
  methods: findOne(Long, String): Optional<ProductVariantGroup>; finByProductVariant(Long, String): Optional<ProductVariantGroup>; finByProduct(Long, String): List<ProductVariantGroup>
- **ProductVariantImageRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/variant/ProductVariantImageRepository.java) : JpaRepository<ProductVariantImage, Long>
  methods: findOne(Long): ProductVariantImage; finByProduct(Long, String): List<ProductVariantImage>; finByProductVariantGroup(Long, String): List<ProductVariantImage>; finByProductVariant(Long, String): List<ProductVariantImage> — @Query("select p from ProductVariantImage p " + "left join fetch p.descriptions pd " + "join fetch p.productVariantGroup pg " + "join fetch pg.productVariants pi " + "join fetch pi.product ppp " + "join fetch ppp.merchantStore pppm " + "whe
- **ProductVariantRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/variant/ProductVariantRepository.java) : JpaRepository<ProductVariant, Long>
  methods: findOne(Long, Integer): Optional<ProductVariant>; findByIds(List<Long>, Integer): List<ProductVariant>; findById(Long, Long, Integer): Optional<ProductVariant>; findBySku(String, Long, Integer, Integer): Optional<ProductVariant>; findByProductId(Integer, Long): List<ProductVariant> — Gets the whole graph; existsBySkuAndProduct(String, Long): ProductVariant
- **PageableProductVariationRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/variation/PageableProductVariationRepository.java) : PagingAndSortingRepository<ProductVariation, Long>
  methods: list(int, String, Pageable): Page<ProductVariation>
- **ProductVariationRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/catalog/product/variation/ProductVariationRepository.java) : JpaRepository<ProductVariation, Long>
  methods: findOne(Integer, Long, Integer): Optional<ProductVariation>; findOne(Integer, Long): Optional<ProductVariation>; findByCode(String, Integer): Optional<ProductVariation>; findByIds(Integer, List<Long>): List<ProductVariation>
- **ContentRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/content/ContentRepository.java) : ContentRepositoryCustom, JpaRepository<Content, Long>
  methods: findByType(ContentType, Integer, Integer): List<Content>; findByType(ContentType, Integer): List<Content>; findByCodeAndType(String, ContentType, Integer): Content; findByTypes(List<ContentType>, Integer, Integer): List<Content>; findByTypes(List<ContentType>, Integer): List<Content>; findByCode(String, Integer): Content; findByCodeLike(ContentType, String, Integer, Integer): List<Content>; findByCode(String, Integer, Integer): Content; findByIdAndLanguage(Long, Integer): Content; findOne(Long): Content
- **ContentRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/content/ContentRepositoryCustom.java)
  methods: listNameByType(List<ContentType>, MerchantStore, Language): List<ContentDescription>; getBySeUrl(MerchantStore, String): ContentDescription
- **ContentRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/content/ContentRepositoryImpl.java) : ContentRepositoryCustom
  methods: listNameByType(List<ContentType>, MerchantStore, Language): List<ContentDescription>; getBySeUrl(MerchantStore, String): ContentDescription
- **PageContentRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/content/PageContentRepository.java) : PagingAndSortingRepository<MerchantStore, Long>
  methods: findByContentType(ContentType, Integer, Pageable): Page<Content>; findByContentType(ContentType, Integer, Integer, Pageable): Page<Content>
- **CustomerRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/CustomerRepository.java) : CustomerRepositoryCustom, JpaRepository<Customer, Long>
  methods: findOne(Long): Customer; findByName(String): List<Customer>; findByNick(String): Customer; findByNick(String, int): Customer; findByNick(String, String): Customer; findByResetPasswordToken(String, String): Customer; findByStore(int): List<Customer>
- **CustomerRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/CustomerRepositoryCustom.java)
  methods: listByStore(MerchantStore, CustomerCriteria): CustomerList
- **CustomerRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/CustomerRepositoryImpl.java) : CustomerRepositoryCustom
  methods: listByStore(MerchantStore, CustomerCriteria): CustomerList
- **CustomerAttributeRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/attribute/CustomerAttributeRepository.java) : JpaRepository<CustomerAttribute, Long>
  methods: findOne(Long): CustomerAttribute; findByOptionId(Integer, Long, Long): CustomerAttribute; findByOptionId(Integer, Long): List<CustomerAttribute>; findByCustomerId(Integer, Long): List<CustomerAttribute>; findByOptionValueId(Integer, Long): List<CustomerAttribute>
- **CustomerOptionRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/attribute/CustomerOptionRepository.java) : JpaRepository<CustomerOption, Long>
  methods: findOne(Long): CustomerOption; findByCode(Integer, String): CustomerOption; findByStore(Integer, Integer): List<CustomerOption>
- **CustomerOptionSetRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/attribute/CustomerOptionSetRepository.java) : JpaRepository<CustomerOptionSet, Long>
  methods: findOne(Long): CustomerOptionSet; findByOptionId(Integer, Long): List<CustomerOptionSet>; findByOptionValueId(Integer, Long): List<CustomerOptionSet>; findByStore(Integer, Integer): List<CustomerOptionSet>
- **CustomerOptionValueRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/attribute/CustomerOptionValueRepository.java) : JpaRepository<CustomerOptionValue, Long>
  methods: findOne(Long): CustomerOptionValue; findByCode(Integer, String): CustomerOptionValue; findByStore(Integer, Integer): List<CustomerOptionValue>
- **CustomerOptinRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/optin/CustomerOptinRepository.java) : JpaRepository<CustomerOptin, Long>
  methods: findByCode(Integer, String): List<CustomerOptin>; findByMerchantAndCodeAndEmail(Integer, String, String): CustomerOptin
- **CustomerReviewRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/review/CustomerReviewRepository.java) : JpaRepository<CustomerReview, Long>
  methods: findOne(Long): CustomerReview; findByReviewer(Long): List<CustomerReview>; findByReviewed(Long): List<CustomerReview>; findByRevieweAndReviewed(Long, Long): CustomerReview
- **MerchantRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/merchant/MerchantRepository.java) : MerchantRepositoryCustom, JpaRepository<MerchantStore, Integer>
  methods: findByCode(String): MerchantStore; getById(int): MerchantStore; getByParent(String): List<MerchantStore>; existsByCode(String): boolean; findAllStoreNames(): List<MerchantStore>; findAllStoreNames(String): List<MerchantStore>; findAllStoreNames(List<String>): List<MerchantStore>; findAllStoreCodeNameEmail(): List<MerchantStore>; listByGroup(String, Integer): List<MerchantStore>
- **MerchantRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/merchant/MerchantRepositoryCustom.java)
  methods: listByCriteria(MerchantStoreCriteria): GenericEntityList<MerchantStore>
- **MerchantRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/merchant/MerchantRepositoryImpl.java) : MerchantRepositoryCustom
  methods: listByCriteria(MerchantStoreCriteria): GenericEntityList
- **PageableMerchantRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/merchant/PageableMerchantRepository.java) : PagingAndSortingRepository<MerchantStore, Long>
  methods: listByStore(String, Pageable): Page<MerchantStore>; listAll(String, Pageable): Page<MerchantStore>; listAllRetailers(String, Pageable): Page<MerchantStore>; listChilds(String, String, Pageable): Page<MerchantStore>; listByGroup(String, Integer, String, Pageable): Page<MerchantStore>
- **OrderRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/order/OrderRepository.java) : OrderRepositoryCustom, JpaRepository<Order, Long>
  methods: findOne(Long, Integer): Order
- **OrderRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/order/OrderRepositoryCustom.java)
  methods: listByStore(MerchantStore, OrderCriteria): OrderList; listOrders(MerchantStore, OrderCriteria): OrderList
- **OrderRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/order/OrderRepositoryImpl.java) : OrderRepositoryCustom
  methods: listByStore(MerchantStore, OrderCriteria): OrderList; listOrders(MerchantStore, OrderCriteria): OrderList
- **OrderStatusHistoryRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/order/OrderStatusHistoryRepository.java) : JpaRepository<OrderStatusHistory, Long>
  methods: findByOrderId(Long): List<OrderStatusHistory>
- **OrderTotalRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/order/OrderTotalRepository.java) : JpaRepository<OrderTotal, Long>
- **OrderAccountRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/order/orderaccount/OrderAccountRepository.java) : JpaRepository<OrderAccount, Long>
- **OrderProductDownloadRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/order/orderproduct/OrderProductDownloadRepository.java) : JpaRepository<OrderProductDownload, Long>
  methods: findOne(Long): OrderProductDownload; findByOrderId(Long): List<OrderProductDownload>
- **OrderProductRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/order/orderproduct/OrderProductRepository.java) : JpaRepository<OrderProduct, Long>
- **TransactionRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/payments/TransactionRepository.java) : JpaRepository<Transaction, Long>
  methods: findByOrder(Long): List<Transaction>; findByDates(Date, Date): List<Transaction>
- **CountryRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/reference/country/CountryRepository.java) : JpaRepository <Country, Integer>
  methods: findByIsoCode(String): Country; listByLanguage(Integer): List<Country>; listCountryZonesByLanguage(Integer): List<Country> — get country including zones by language *
- **CurrencyRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/reference/currency/CurrencyRepository.java) : JpaRepository <Currency, Long>
  methods: getByCode(String): Currency
- **LanguageRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/reference/language/LanguageRepository.java) : JpaRepository <Language, Integer>
  methods: findByCode(String): Language
- **ZoneRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/reference/zone/ZoneRepository.java) : JpaRepository<Zone, Long>
  methods: findByCode(String): Zone; listByLanguage(Integer): List<Zone>; listByLanguageAndCountry(String, Integer): List<Zone>
- **ShippingOriginRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/shipping/ShippingOriginRepository.java) : JpaRepository<ShippingOrigin, Long>
  methods: findByStore(Integer): ShippingOrigin
- **ShippingQuoteRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/shipping/ShippingQuoteRepository.java) : JpaRepository<Quote, Long>
  methods: findByOrder(Long): List<Quote>
- **ShoppingCartAttributeRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/shoppingcart/ShoppingCartAttributeRepository.java) : JpaRepository<ShoppingCartAttributeItem, Long>
- **ShoppingCartItemRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/shoppingcart/ShoppingCartItemRepository.java) : JpaRepository<ShoppingCartItem, Long>
  methods: findOne(Long): ShoppingCartItem; deleteById(Long)
- **ShoppingCartRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/shoppingcart/ShoppingCartRepository.java) : JpaRepository<ShoppingCart, Long>
  methods: findOne(Long): ShoppingCart; findByCode(String): ShoppingCart; findById(Integer, Long): ShoppingCart; findByCode(Integer, String): ShoppingCart; findByCustomer(Long): List<ShoppingCart>
- **MerchantConfigurationRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/system/MerchantConfigurationRepository.java) : JpaRepository<MerchantConfiguration, Long>
  methods: findByMerchantStore(Integer): List<MerchantConfiguration>; findByMerchantStoreAndKey(Integer, String): MerchantConfiguration; findByMerchantStoreAndType(Integer, MerchantConfigurationType): List<MerchantConfiguration>
- **MerchantLogRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/system/MerchantLogRepository.java) : JpaRepository<MerchantLog, Long>
  methods: findByStore(MerchantStore): List<MerchantLog>
- **ModuleConfigurationRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/system/ModuleConfigurationRepository.java) : JpaRepository<IntegrationModule, Long>
  methods: findByModule(String): List<IntegrationModule>; findByCode(String): IntegrationModule
- **OptinRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/system/OptinRepository.java) : JpaRepository<Optin, Long>
  methods: findByMerchant(Integer): List<Optin>; findByMerchantAndType(Integer, OptinType): Optin; findByMerchantAndCode(Integer, String): Optin
- **SystemConfigurationRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/system/SystemConfigurationRepository.java) : JpaRepository<SystemConfiguration, Long>
  methods: findByKey(String): SystemConfiguration
- **SystemNotificationRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/system/SystemNotificationRepository.java) : JpaRepository<SystemNotification, Long>
- **TaxClassRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/tax/TaxClassRepository.java) : JpaRepository<TaxClass, Long>
  methods: findByStore(Integer): List<TaxClass>; findByCode(String): TaxClass; findByStoreAndCode(Integer, String): TaxClass
- **TaxRateRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/tax/TaxRateRepository.java) : JpaRepository<TaxRate, Long>
  methods: findByStore(Integer): List<TaxRate>; findByStoreAndLanguage(Integer, Integer): List<TaxRate>; findByStoreAndCode(Integer, String): TaxRate; findByStoreAndId(Integer, Long): TaxRate; findOne(Long): TaxRate; findByMerchantAndZoneAndCountryAndLanguage(Integer, Long, Integer, Integer): List<TaxRate>; findByMerchantAndProvinceAndCountryAndLanguage(Integer, String, Integer, Integer): List<TaxRate>
- **GroupRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/user/GroupRepository.java) : JpaRepository<Group, Integer>
  methods: findById(Long): Group; findAll(): List<Group>; findByPermissions(Set<Integer>): List<Group>; findByIds(Set<Integer>): List<Group>; findByNames(List<String>): List<Group>; findByType(GroupType): List<Group>; findByGroupName(String): Group
- **PageableUserRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/user/PageableUserRepository.java) : PagingAndSortingRepository<User, Long>
  methods: listByStore(String, String, Pageable): Page<User>; listAll(String, Pageable): Page<User>; listByStoreIds(List<Integer>, String, Pageable): Page<User>
- **PermissionRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/user/PermissionRepository.java) : PermissionRepositoryCustom, JpaRepository<Permission, Integer>
  methods: findOne(Integer): Permission; findAll(): List<Permission>; findByGroups(Set<Integer>): List<Permission>
- **PermissionRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/user/PermissionRepositoryCustom.java)
  methods: listByCriteria(PermissionCriteria): PermissionList
- **PermissionRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/user/PermissionRepositoryImpl.java) : PermissionRepositoryCustom
  methods: listByCriteria(PermissionCriteria): PermissionList
- **UserRepository** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/user/UserRepository.java) : UserRepositoryCustom, JpaRepository<User, Long>
  methods: findByUserName(String): User; findByUserId(Long, String): User; findByUserName(String, String): User; findOne(Long): User; findAll(): List<User>; findByStore(Integer): List<User>; findByUserAndStore(Long, String): User; findByResetPasswordToken(String, String): User
- **UserRepositoryCustom** (repository interface, sm-core/src/main/java/com/salesmanager/core/business/repositories/user/UserRepositoryCustom.java)
  methods: listByCriteria(Criteria): GenericEntityList<User>
- **UserRepositoryImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/repositories/user/UserRepositoryImpl.java) : UserRepositoryCustom
  methods: listByCriteria(Criteria): GenericEntityList<User>
- **CatalogEntryService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/catalog/CatalogEntryService.java) : SalesManagerEntityService
  methods: add(CatalogCategoryEntry, Catalog); remove(CatalogCategoryEntry); list(Catalog, MerchantStore, Language, String, int, int): Page<CatalogCategoryEntry>
- **CatalogEntryServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/catalog/CatalogEntryServiceImpl.java) : SalesManagerEntityServiceImpl, CatalogEntryService
  methods: add(CatalogCategoryEntry, Catalog); list(Catalog, MerchantStore, Language, String, int, int): Page<CatalogCategoryEntry>; remove(CatalogCategoryEntry)
- **CatalogService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/catalog/CatalogService.java) : SalesManagerEntityService
  methods: saveOrUpdate(Catalog, MerchantStore): Catalog — Creates a new Catalog; getById(Long, MerchantStore): Optional<Catalog>; getByCode(String, MerchantStore): Optional<Catalog>; getCatalogs(MerchantStore, Language, String, int, int): Page<Catalog> — Get a list of Catalog associated with a MarketPlace; delete(Catalog) — Delete a Catalog and related objects; existByCode(String, MerchantStore): boolean
- **CatalogServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/catalog/CatalogServiceImpl.java) : SalesManagerEntityServiceImpl, CatalogService
  methods: saveOrUpdate(Catalog, MerchantStore): Catalog; getCatalogs(MerchantStore, Language, String, int, int): Page<Catalog>; delete(Catalog); getById(Long, MerchantStore): Optional<Catalog>; getByCode(String, MerchantStore): Optional<Catalog>; existByCode(String, MerchantStore): boolean
- **CategoryService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/category/CategoryService.java) : SalesManagerEntityService
  methods: getListByLineage(MerchantStore, String): List<Category>; listBySeUrl(MerchantStore, String): List<Category>; getDescription(Category, Language): CategoryDescription; addCategoryDescription(Category, CategoryDescription); addChild(Category, Category); listByParent(Category): List<Category>; listByStoreAndParent(MerchantStore, Category): List<Category>; getByName(MerchantStore, String, Language): List<Category>; listByStore(MerchantStore): List<Category>; getByCode(MerchantStore, String): Category; listByStore(MerchantStore, Language): List<Category>; saveOrUpdate(Category); getListByDepth(MerchantStore, int): List<Category>; getById(Long, int): Category; getById(Long, int, int): Category; getListByDepth(MerchantStore, Language, String, int, int, int): Page<Category>; getListByDepth(MerchantStore, int, Language): List<Category> — Get root categories by store for a given language; getListByDepthFilterByFeatured(MerchantStore, int, Language): List<Category> — Returns category hierarchy filter by featured; getListByLineage(String, String): List<Category>; getByCode(String, String): Category; getById(MerchantStore, Long): Category; getBySeUrl(MerchantStore, String, Language): Category; listByParent(Category, Language): List<Category>; getOneByLanguage(long, Language): Category; countProductsByCategories(MerchantStore, List<Long>): List<Object[]> — Returns a list by category containing the category code and the number of products 1->obj[0] = 1 obj[1] = 150 2->obj[0] = 2 obj[1] = 35 ...; getByProductId(Long, MerchantStore): List<Category>; listByCodes(MerchantStore, List<String>, Language): List<Category> — Returns a list of Category by category code for a given language; listByIds(MerchantStore, List<Long>, Language): List<Category> — List of Category by id; findById(Long): Category — Returns Category with childs and descriptions; count(MerchantStore): int
- **CategoryServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/category/CategoryServiceImpl.java) : SalesManagerEntityServiceImpl, CategoryService
  methods: create(Category); countProductsByCategories(MerchantStore, List<Long>): List<Object[]>; listByCodes(MerchantStore, List<String>, Language): List<Category>; listByIds(MerchantStore, List<Long>, Language): List<Category>; getOneByLanguage(long, Language): Category; saveOrUpdate(Category); getListByLineage(MerchantStore, String): List<Category>; getListByLineage(String, String): List<Category>; listBySeUrl(MerchantStore, String): List<Category>; getBySeUrl(MerchantStore, String, Language): Category; getByCode(MerchantStore, String): Category; getByCode(String, String): Category; getById(Long, int): Category; listByParent(Category): List<Category>; listByStoreAndParent(MerchantStore, Category): List<Category>; listByParent(Category, Language): List<Category>; addCategoryDescription(Category, CategoryDescription); delete(Category); getDescription(Category, Language): CategoryDescription; addChild(Category, Category); getListByDepth(MerchantStore, int): List<Category>; getListByDepthFilterByFeatured(MerchantStore, int, Language): List<Category>; getByName(MerchantStore, String, Language): List<Category>; listByStore(MerchantStore): List<Category>; listByStore(MerchantStore, Language): List<Category>; getById(MerchantStore, Long): Category; findById(Long): Category; getListByDepth(MerchantStore, Language, String, int, int, int): Page<Category>; getListByDepth(MerchantStore, int, Language): List<Category>; count(MerchantStore): int; getById(Long, int, int): Category; getByProductId(Long, MerchantStore): List<Category>
- **ProductInventoryService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/inventory/ProductInventoryService.java)
  methods: inventory(Product): ProductInventory; inventory(ProductVariant): ProductInventory
- **ProductInventoryServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/inventory/ProductInventoryServiceImpl.java) : ProductInventoryService
  methods: inventory(Product): ProductInventory; inventory(ProductVariant): ProductInventory
- **MarketPlaceService** (other interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/marketplace/MarketPlaceService.java) : SalesManagerEntityService
  methods: create(MerchantStore, String): MarketPlace — Creates a MarketPlace; getByCode(MerchantStore, String): MarketPlace — Fetch a specific marketplace; delete(MarketPlace)
- **PricingService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/pricing/PricingService.java) — Services for Product item price calculation.
  methods: calculateProductPrice(Product): FinalPrice — Calculates the FinalPrice of a Product taking into account all defined prices and possible rebates; calculateProductPrice(ProductVariant): FinalPrice — Calculates variant price specific to variant inventory or parent inventory; calculateProductPrice(ProductAvailability): FinalPrice — Calculates the price on a specific inventory; calculateProductPrice(Product, Customer): FinalPrice — Calculates the FinalPrice of a Product taking into account all defined prices and possible rebates. It also applies other calculation based on the customer; calculateProductPrice(Product, List<ProductAttribute>): FinalPrice — Calculates the FinalPrice of a Product taking into account all defined prices and possible rebates. This method should be used to calculate any additional prices based on the default attributes or based on the user selected attributes.; calculateProductPrice(Product, List<ProductAttribute>, Customer): FinalPrice — Calculates the FinalPrice of a Product taking into account all defined prices and possible rebates. This method should be used to calculate any additional prices based on the default attributes or based on the user selected attributes. It a; getDisplayAmount(BigDecimal, MerchantStore): String — Method to be used to print a displayable formated amount to the end user; getDisplayAmount(BigDecimal, Locale, Currency, MerchantStore): String — Method to be used when building an amount formatted with the appropriate currency; getAmount(String): BigDecimal — Converts a String amount to BigDecimal Takes care of String amount validation; getStringAmount(BigDecimal, MerchantStore): String — String format of the money amount without currency symbol; calculatePriceQuantity(BigDecimal, int): BigDecimal — Method for calculating sub total
- **PricingServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/pricing/PricingServiceImpl.java) : PricingService — Contains all the logic required to calculate product price
  methods: calculateProductPrice(Product): FinalPrice; calculateProductPrice(Product, Customer): FinalPrice; calculateProductPrice(Product, List<ProductAttribute>): FinalPrice; calculateProductPrice(Product, List<ProductAttribute>, Customer): FinalPrice; calculatePriceQuantity(BigDecimal, int): BigDecimal; getDisplayAmount(BigDecimal, MerchantStore): String; getDisplayAmount(BigDecimal, Locale, Currency, MerchantStore): String; getStringAmount(BigDecimal, MerchantStore): String; getAmount(String): BigDecimal; calculateProductPrice(ProductAvailability): FinalPrice; calculateProductPrice(ProductVariant): FinalPrice
- **ProductService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/ProductService.java) : SalesManagerEntityService
  methods: retrieveById(Long, MerchantStore): Optional<Product>; addProductDescription(Product, ProductDescription); getProductDescription(Product, Language): ProductDescription; getProductForLocale(long, Language, Locale): Product; getProductsForLocale(Category, Language, Locale): List<Product>; getProducts(List<Long>): List<Product>; getProductsByIds(List<Long>): List<Product>; saveProduct(Product): Product — The method to be used; getProductWithOnlyMerchantStoreById(Long): Product — Get a product with only MerchantStore object; listByStore(MerchantStore, Language, ProductCriteria): ProductList; exists(String, MerchantStore): boolean; listByStore(MerchantStore, Language, ProductCriteria, int, int): Page<Product> — List using Page interface in order to unify all page requests (since 2.16.0); listByStore(MerchantStore): List<Product>; listByTaxClass(TaxClass): List<Product>; getProducts(List<Long>, Language): List<Product>; getBySeUrl(MerchantStore, String, Locale): Product; getBySku(String, MerchantStore, Language): Product — Product and or product variant; getBySku(String, MerchantStore): Product; findOne(Long, MerchantStore): Product — Find a product for a specific merchant
- **ProductServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/ProductServiceImpl.java) : SalesManagerEntityServiceImpl, ProductService
  methods: retrieveById(Long, MerchantStore): Optional<Product>; addProductDescription(Product, ProductDescription); getProducts(List<Long>): List<Product>; getProductsByIds(List<Long>): List<Product>; getProductWithOnlyMerchantStoreById(Long): Product; getProducts(List<Long>, Language): List<Product>; getProductDescription(Product, Language): ProductDescription; getBySeUrl(MerchantStore, String, Locale): Product; getProductForLocale(long, Language, Locale): Product; getProductsForLocale(Category, Language, Locale): List<Product>; listByStore(MerchantStore, Language, ProductCriteria): ProductList; listByStore(MerchantStore): List<Product>; listByTaxClass(TaxClass): List<Product>; delete(Product); create(Product); update(Product); findOne(Long, MerchantStore): Product; listByStore(MerchantStore, Language, ProductCriteria, int, int): Page<Product>; saveProduct(Product): Product; getBySku(String, MerchantStore, Language): Product; getBySku(String, MerchantStore): Product; exists(String, MerchantStore): boolean
- **ProductAttributeService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductAttributeService.java) : SalesManagerEntityService
  methods: saveOrUpdate(ProductAttribute): ProductAttribute; getByOptionId(MerchantStore, Long): List<ProductAttribute>; getByOptionValueId(MerchantStore, Long): List<ProductAttribute>; getByProductId(MerchantStore, Product, Language, int, int): Page<ProductAttribute>; getByProductId(MerchantStore, Product, int, int): Page<ProductAttribute>; getByAttributeIds(MerchantStore, Product, List<Long>): List<ProductAttribute>; getProductAttributesByCategoryLineage(MerchantStore, String, Language): List<ProductAttribute>
- **ProductAttributeServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductAttributeServiceImpl.java) : SalesManagerEntityServiceImpl, ProductAttributeService
  methods: getById(Long): ProductAttribute; getByOptionId(MerchantStore, Long): List<ProductAttribute>; getByAttributeIds(MerchantStore, Product, List<Long>): List<ProductAttribute>; getByOptionValueId(MerchantStore, Long): List<ProductAttribute>; getByProductId(MerchantStore, Product, Language, int, int): Page<ProductAttribute> — Returns all product attributes; getByProductId(MerchantStore, Product, int, int): Page<ProductAttribute>; saveOrUpdate(ProductAttribute): ProductAttribute; delete(ProductAttribute); getProductAttributesByCategoryLineage(MerchantStore, String, Language): List<ProductAttribute>
- **ProductOptionService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductOptionService.java) : SalesManagerEntityService
  methods: listByStore(MerchantStore, Language): List<ProductOption>; getByName(MerchantStore, String, Language): List<ProductOption>; saveOrUpdate(ProductOption); listReadOnly(MerchantStore, Language): List<ProductOption>; getByCode(MerchantStore, String): ProductOption; getById(MerchantStore, Long): ProductOption; getByMerchant(MerchantStore, Language, String, int, int): Page<ProductOption>
- **ProductOptionServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductOptionServiceImpl.java) : SalesManagerEntityServiceImpl, ProductOptionService
  methods: listByStore(MerchantStore, Language): List<ProductOption>; listReadOnly(MerchantStore, Language): List<ProductOption>; getByName(MerchantStore, String, Language): List<ProductOption>; saveOrUpdate(ProductOption); delete(ProductOption); getByCode(MerchantStore, String): ProductOption; getById(MerchantStore, Long): ProductOption; getByMerchant(MerchantStore, Language, String, int, int): Page<ProductOption>
- **ProductOptionSetService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductOptionSetService.java) : SalesManagerEntityService
  methods: listByStore(MerchantStore, Language): List<ProductOptionSet>; getById(MerchantStore, Long, Language): ProductOptionSet; getCode(MerchantStore, String): ProductOptionSet; getByProductType(Long, MerchantStore, Language): List<ProductOptionSet>
- **ProductOptionSetServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductOptionSetServiceImpl.java) : SalesManagerEntityServiceImpl, ProductOptionSetService
  methods: listByStore(MerchantStore, Language): List<ProductOptionSet>; getById(MerchantStore, Long, Language): ProductOptionSet; getCode(MerchantStore, String): ProductOptionSet; getByProductType(Long, MerchantStore, Language): List<ProductOptionSet>
- **ProductOptionValueService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductOptionValueService.java) : SalesManagerEntityService
  methods: saveOrUpdate(ProductOptionValue); getByName(MerchantStore, String, Language): List<ProductOptionValue>; listByStore(MerchantStore, Language): List<ProductOptionValue>; listByStoreNoReadOnly(MerchantStore, Language): List<ProductOptionValue>; getByCode(MerchantStore, String): ProductOptionValue; getById(MerchantStore, Long): ProductOptionValue; getByMerchant(MerchantStore, Language, String, int, int): Page<ProductOptionValue>
- **ProductOptionValueServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/attribute/ProductOptionValueServiceImpl.java) : SalesManagerEntityServiceImpl, ProductOptionValueService
  methods: listByStore(MerchantStore, Language): List<ProductOptionValue>; listByStoreNoReadOnly(MerchantStore, Language): List<ProductOptionValue>; getByName(MerchantStore, String, Language): List<ProductOptionValue>; saveOrUpdate(ProductOptionValue); delete(ProductOptionValue); getByCode(MerchantStore, String): ProductOptionValue; getById(MerchantStore, Long): ProductOptionValue; getByMerchant(MerchantStore, Language, String, int, int): Page<ProductOptionValue>
- **ProductAvailabilityService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/availability/ProductAvailabilityService.java) : SalesManagerEntityService
  methods: saveOrUpdate(ProductAvailability): ProductAvailability; listByProduct(Long, MerchantStore, int, int): Page<ProductAvailability>; getBySku(String, MerchantStore, int, int): Page<ProductAvailability> — Get by product sku and store; getBySku(String, int, int): Page<ProductAvailability> — Get by sku; getBySku(String, MerchantStore): List<ProductAvailability> — All availability by product / product variant sku and store; getById(Long, MerchantStore): Optional<ProductAvailability>
- **ProductAvailabilityServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/availability/ProductAvailabilityServiceImpl.java) : SalesManagerEntityServiceImpl, ProductAvailabilityService — Availability -> Inventory
  methods: saveOrUpdate(ProductAvailability): ProductAvailability; listByProduct(Long, MerchantStore, int, int): Page<ProductAvailability>; getById(Long, MerchantStore): Optional<ProductAvailability>; getBySku(String, MerchantStore, int, int): Page<ProductAvailability>; getBySku(String, int, int): Page<ProductAvailability>; getBySku(String, MerchantStore): List<ProductAvailability>
- **DigitalProductService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/file/DigitalProductService.java) : SalesManagerEntityService
  methods: saveOrUpdate(DigitalProduct); addProductFile(Product, DigitalProduct, InputContentFile); getByProduct(MerchantStore, Product): DigitalProduct
- **DigitalProductServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/file/DigitalProductServiceImpl.java) : SalesManagerEntityServiceImpl, DigitalProductService
  methods: addProductFile(Product, DigitalProduct, InputContentFile); getByProduct(MerchantStore, Product): DigitalProduct; delete(DigitalProduct); saveOrUpdate(DigitalProduct)
- **ProductImageService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/image/ProductImageService.java) : SalesManagerEntityService
  methods: addProductImage(Product, ProductImage, ImageContentFile) — Add a ProductImage to the persistence and an entry to the CMS; getProductImage(ProductImage, ProductImageSize): OutputContentFile — Get the image ByteArrayOutputStream and content description from CMS; getProductImages(Product): List<OutputContentFile> — Returns all Images for a given product; getProductImage(Long, Long, MerchantStore): Optional<ProductImage> — Get a product image by name for a given product id; removeProductImage(ProductImage); saveOrUpdate(ProductImage): ProductImage; getProductImage(String, String, String, ProductImageSize): OutputContentFile — Returns an image file from required identifier. This method is used by the image servlet; addProductImages(Product, List<ProductImage>); updateProductImage(Product, ProductImage)
- **ProductImageServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/image/ProductImageServiceImpl.java) : SalesManagerEntityServiceImpl, ProductImageService
  methods: getById(Long): ProductImage; addProductImages(Product, List<ProductImage>); addProductImage(Product, ProductImage, ImageContentFile); saveOrUpdate(ProductImage): ProductImage; addProductImageDescription(ProductImage, ProductImageDescription); getProductImage(ProductImage, ProductImageSize): OutputContentFile; getProductImage(String, String, String, ProductImageSize): OutputContentFile; getProductImages(Product): List<OutputContentFile>; removeProductImage(ProductImage); getProductImage(Long, Long, MerchantStore): Optional<ProductImage>; updateProductImage(Product, ProductImage)
- **ManufacturerService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/manufacturer/ManufacturerService.java) : SalesManagerEntityService
  methods: listByStore(MerchantStore, Language): List<Manufacturer>; listByStore(MerchantStore): List<Manufacturer>; listByStore(MerchantStore, Language, int, int): Page<Manufacturer>; listByStore(MerchantStore, Language, String, int, int): Page<Manufacturer>; saveOrUpdate(Manufacturer); addManufacturerDescription(Manufacturer, ManufacturerDescription); getCountManufAttachedProducts(Manufacturer): Long; delete(Manufacturer); getByCode(MerchantStore, String): Manufacturer; listByProductsByCategoriesId(MerchantStore, List<Long>, Language): List<Manufacturer> — List manufacturers by products from a given list of categories; listByProductsInCategory(MerchantStore, Category, Language): List<Manufacturer> — List by product in category lineage; listByStore(MerchantStore, String, int, int): Page<Manufacturer>; count(MerchantStore): int
- **ManufacturerServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/manufacturer/ManufacturerServiceImpl.java) : SalesManagerEntityServiceImpl, ManufacturerService
  methods: delete(Manufacturer); getCountManufAttachedProducts(Manufacturer): Long; listByStore(MerchantStore, Language): List<Manufacturer>; listByStore(MerchantStore): List<Manufacturer>; listByProductsByCategoriesId(MerchantStore, List<Long>, Language): List<Manufacturer>; addManufacturerDescription(Manufacturer, ManufacturerDescription); saveOrUpdate(Manufacturer); getByCode(com.salesmanager.core.model.merchant.MerchantStore, String): Manufacturer; getById(Long): Manufacturer; listByProductsInCategory(MerchantStore, Category, Language): List<Manufacturer>; listByStore(MerchantStore, Language, int, int): Page<Manufacturer>; count(MerchantStore): int; listByStore(MerchantStore, Language, String, int, int): Page<Manufacturer>; listByStore(MerchantStore, String, int, int): Page<Manufacturer>
- **ProductPriceService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/price/ProductPriceService.java) : SalesManagerEntityService
  methods: addDescription(ProductPrice, ProductPriceDescription); saveOrUpdate(ProductPrice): ProductPrice; findByProductSku(String, MerchantStore): List<ProductPrice>; findById(Long, String, MerchantStore): ProductPrice; findByInventoryId(Long, String, MerchantStore): List<ProductPrice>
- **ProductPriceServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/price/ProductPriceServiceImpl.java) : SalesManagerEntityServiceImpl, ProductPriceService
  methods: addDescription(ProductPrice, ProductPriceDescription); saveOrUpdate(ProductPrice): ProductPrice; delete(ProductPrice); findByProductSku(String, MerchantStore): List<ProductPrice>; findById(Long, String, MerchantStore): ProductPrice; findByInventoryId(Long, String, MerchantStore): List<ProductPrice>
- **ProductRelationshipService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/relationship/ProductRelationshipService.java) : SalesManagerEntityService
  methods: saveOrUpdate(ProductRelationship); getByType(MerchantStore, Product, ProductRelationshipType, Language): List<ProductRelationship> — Get product relationship List for a given type (RELATED, FEATURED...) and language allows to return the product description in the appropriate language; getByType(MerchantStore, Product, String): List<ProductRelationship> — Find by product and group name; getByType(MerchantStore, Product, ProductRelationshipType): List<ProductRelationship> — Get product relationship List for a given type (RELATED, FEATURED...) and a given base product; getByType(MerchantStore, ProductRelationshipType): List<ProductRelationship> — Get product relationship List for a given type (RELATED, FEATURED...); listByProduct(Product): List<ProductRelationship>; getByType(MerchantStore, ProductRelationshipType, Language): List<ProductRelationship>; getGroups(MerchantStore): List<ProductRelationship> — Get a list of relationship acting as groups of products; getGroupDefinition(MerchantStore, String): List<ProductRelationship> — Get group by store and group name (code); addGroup(MerchantStore, String) — Creates a product group; getByGroup(MerchantStore, String): List<ProductRelationship>; deleteGroup(MerchantStore, String); deactivateGroup(MerchantStore, String); deleteRelationship(ProductRelationship); activateGroup(MerchantStore, String); getByGroup(MerchantStore, String, Language): List<ProductRelationship>
- **ProductRelationshipServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/relationship/ProductRelationshipServiceImpl.java) : SalesManagerEntityServiceImpl, ProductRelationshipService
  methods: saveOrUpdate(ProductRelationship); addGroup(MerchantStore, String); getGroups(MerchantStore): List<ProductRelationship>; deleteGroup(MerchantStore, String); deactivateGroup(MerchantStore, String); activateGroup(MerchantStore, String); deleteRelationship(ProductRelationship); listByProduct(Product): List<ProductRelationship>; getByType(MerchantStore, Product, ProductRelationshipType, Language): List<ProductRelationship>; getByType(MerchantStore, ProductRelationshipType, Language): List<ProductRelationship>; getByType(MerchantStore, ProductRelationshipType): List<ProductRelationship>; getByGroup(MerchantStore, String): List<ProductRelationship>; getByGroup(MerchantStore, String, Language): List<ProductRelationship>; getByType(MerchantStore, Product, ProductRelationshipType): List<ProductRelationship>; getGroupDefinition(MerchantStore, String): List<ProductRelationship>; getByType(MerchantStore, Product, String): List<ProductRelationship>
- **ProductReviewService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/review/ProductReviewService.java) : SalesManagerEntityService
  methods: getByCustomer(Customer): List<ProductReview>; getByProduct(Product): List<ProductReview>; getByProduct(Product, Language): List<ProductReview>; getByProductAndCustomer(Long, Long): ProductReview; getByProductNoCustomers(Product): List<ProductReview>
- **ProductReviewServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/review/ProductReviewServiceImpl.java) : SalesManagerEntityServiceImpl, ProductReviewService
  methods: getByCustomer(Customer): List<ProductReview>; getByProduct(Product): List<ProductReview>; getByProductAndCustomer(Long, Long): ProductReview; getByProduct(Product, Language): List<ProductReview>; update(ProductReview); create(ProductReview); getByProductNoCustomers(Product): List<ProductReview>
- **ProductTypeService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/type/ProductTypeService.java) : SalesManagerEntityService
  methods: getProductType(String): ProductType; getByMerchant(MerchantStore, Language, int, int): Page<ProductType>; getByCode(String, MerchantStore, Language): ProductType; getById(Long, MerchantStore, Language): ProductType; getById(Long, MerchantStore): ProductType; update(String, MerchantStore, ProductType); saveOrUpdate(ProductType): ProductType; listProductTypes(List<Long>, MerchantStore, Language): List<ProductType>
- **ProductTypeServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/type/ProductTypeServiceImpl.java) : SalesManagerEntityServiceImpl, ProductTypeService
  methods: getByCode(String, MerchantStore, Language): ProductType; update(String, MerchantStore, ProductType); getProductType(String): ProductType; getByMerchant(MerchantStore, Language, int, int): Page<ProductType>; getById(Long, MerchantStore, Language): ProductType; saveOrUpdate(ProductType): ProductType; listProductTypes(List<Long>, MerchantStore, Language): List<ProductType>; getById(Long, MerchantStore): ProductType
- **ProductVariantGroupService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/variant/ProductVariantGroupService.java) : SalesManagerEntityService
  methods: getById(Long, MerchantStore): Optional<ProductVariantGroup>; getByProductVariant(Long, MerchantStore, Language): Optional<ProductVariantGroup>; getByProductId(MerchantStore, Long, Language, int, int): Page<ProductVariantGroup>; saveOrUpdate(ProductVariantGroup): ProductVariantGroup
- **ProductVariantGroupServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/variant/ProductVariantGroupServiceImpl.java) : SalesManagerEntityServiceImpl, ProductVariantGroupService
  methods: getById(Long, MerchantStore): Optional<ProductVariantGroup>; getByProductVariant(Long, MerchantStore, Language): Optional<ProductVariantGroup>; saveOrUpdate(ProductVariantGroup): ProductVariantGroup; getByProductId(MerchantStore, Long, Language, int, int): Page<ProductVariantGroup>
- **ProductVariantImageService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/variant/ProductVariantImageService.java) : SalesManagerEntityService
  methods: list(Long, MerchantStore): List<ProductVariantImage>; listByProduct(Long, MerchantStore): List<ProductVariantImage>; listByProductVariantGroup(Long, MerchantStore): List<ProductVariantImage>
- **ProductVariantImageServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/variant/ProductVariantImageServiceImpl.java) : SalesManagerEntityServiceImpl, ProductVariantImageService
  methods: list(Long, MerchantStore): List<ProductVariantImage>; listByProduct(Long, MerchantStore): List<ProductVariantImage>; listByProductVariantGroup(Long, MerchantStore): List<ProductVariantImage>
- **ProductVariantService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/variant/ProductVariantService.java) : SalesManagerEntityService
  methods: getById(Long, Long, MerchantStore): Optional<ProductVariant>; getByIds(List<Long>, MerchantStore): List<ProductVariant>; getById(Long, MerchantStore): Optional<ProductVariant>; getBySku(String, Long, MerchantStore, Language): Optional<ProductVariant>; getByProductId(MerchantStore, Product, Language): List<ProductVariant>; getByProductId(MerchantStore, Product, Language, int, int): Page<ProductVariant>; exist(String, Long): boolean; saveProductVariant(ProductVariant): ProductVariant
- **ProductVariantServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/variant/ProductVariantServiceImpl.java) : SalesManagerEntityServiceImpl, ProductVariantService
  methods: getById(Long, Long, MerchantStore): Optional<ProductVariant>; getByProductId(MerchantStore, Product, Language, int, int): Page<ProductVariant>; getByProductId(MerchantStore, Product, Language): List<ProductVariant>; getBySku(String, Long, MerchantStore, Language): Optional<ProductVariant>; exist(String, Long): boolean; getById(Long, MerchantStore): Optional<ProductVariant>; getByIds(List<Long>, MerchantStore): List<ProductVariant>; saveProductVariant(ProductVariant): ProductVariant; delete(ProductVariant)
- **ProductVariationService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/variation/ProductVariationService.java) : SalesManagerEntityService
  methods: saveOrUpdate(ProductVariation); getById(MerchantStore, Long, Language): Optional<ProductVariation>; getById(MerchantStore, Long): Optional<ProductVariation>; getByCode(MerchantStore, String): Optional<ProductVariation>; getByMerchant(MerchantStore, Language, String, int, int): Page<ProductVariation>; getByIds(List<Long>, MerchantStore): List<ProductVariation>
- **ProductVariationServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/variation/ProductVariationServiceImpl.java) : SalesManagerEntityServiceImpl, ProductVariationService
  methods: getById(MerchantStore, Long, Language): Optional<ProductVariation>; getByCode(MerchantStore, String): Optional<ProductVariation>; getByMerchant(MerchantStore, Language, String, int, int): Page<ProductVariation>; getById(MerchantStore, Long): Optional<ProductVariation>; saveOrUpdate(ProductVariation); getByIds(List<Long>, MerchantStore): List<ProductVariation>
- **SalesManagerEntityService** (other interface, sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityService.java) : TransactionalAspectAwareService — <p>Service racine pour la gestion des entités.</p>
  methods: save(E) — Crée l'entité dans la base de données. Mis à part dans les tests pour faire des sauvegardes simples, utiliser create() car il est possible qu'il y ait des listeners sur la création d'une entité.; saveAll(Iterable<E>) — Save all; update(E) — Met à jour l'entité dans la base de données.; create(E) — Crée l'entité dans la base de données.; delete(E) — Supprime l'entité de la base de données; getById(K): E — Retourne une entité à partir de son id.; list(): List<E> — Renvoie la liste de l'ensemble des entités de ce type.; count(): Long — Compte le nombre d'entités de ce type présentes dans la base.; flush() — Flushe la session.
- **SalesManagerEntityServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java) : SalesManagerEntityService
  methods: getById(K): E; save(E); saveAll(Iterable<E>); create(E); update(E); delete(E); flush(); list(): List<E>; count(): Long
- **TransactionalAspectAwareService** (other interface, sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/TransactionalAspectAwareService.java) — Indique que le service doit être rendu transactionnel via un aspect. Cela permet de simplifier la configuration Spring de la partie transactionnelle car il suffit alors de déclarer le pointcut de l'aspect sur this(com.salesmanager.core.busi
- **ContentService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/content/ContentService.java) : SalesManagerEntityService — Interface defining methods responsible for CMSContentService. ContentServive will be be entry point for CMS and take care of following functionalities. <li>Adding,removing Content images for given merchant store</li> <li>Get,Save,Update Con
  methods: listByType(ContentType, MerchantStore, Language): List<Content>; listByType(List<ContentType>, MerchantStore, Language): List<Content>; getByCode(String, MerchantStore): Content; saveOrUpdate(Content); exists(String, ContentType, MerchantStore): boolean; getByCode(String, MerchantStore, Language): Content; getById(Long, MerchantStore, Language): Content; getById(Long, MerchantStore): Content; addContentFile(String, InputContentFile) — Method responsible for storing content file for given Store.Files for given merchant store will be stored in Infinispan.; addContentFiles(String, List<InputContentFile>) — Method responsible for storing list of content image for given Store.Images for given merchant store will be stored in Infinispan.; removeFile(String, FileContentType, String) — Method to remove given content image.Images are stored in underlying system based on there name. Name will be used to search given image for removal; removeFile(String, String) — Removes static file FileType is no more important; removeFiles(String) — Method to remove all images for a given merchant.It will take merchant store as an input and will remove all images associated with given merchant store.; renameFile(String, FileContentType, Optional<String>, String, String) — Rename file; getContentFile(String, FileContentType, String): OutputContentFile — Method responsible for fetching particular content image for a given merchant store. Requested image will be search in Infinispan tree cache and OutputContentImage will be sent, in case no image is found null will returned.; getContentFiles(String, FileContentType): List<OutputContentFile> — Method to get list of all images associated with a given merchant store.In case of no image method will return an empty list.; getContentFilesNames(String, FileContentType): List<String>; addLogo(String, InputContentFile) — Add the store logo; addOptionImage(String, InputContentFile) — Adds a property (option) image; listByType(List<ContentType>, MerchantStore): List<Content>; listByType(ContentType, MerchantStore, int, int): Page<Content>; listByType(ContentType, MerchantStore, Language, int, int): Page<Content>; listNameByType(List<ContentType>, MerchantStore, Language): List<ContentDescription>; getByLanguage(Long, Language): Content; getBySeUrl(MerchantStore, String): ContentDescription; getByCodeLike(ContentType, String, MerchantStore, Language): List<Content> — Finds content for a specific Merchant for a specific ContentType where content code is like a given prefix in a specific language; addFolder(MerchantStore, Optional<String>, String); listFolders(MerchantStore, Optional<String>): List<String>; removeFolder(MerchantStore, Optional<String>, String)
- **ContentServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/content/ContentServiceImpl.java) : SalesManagerEntityServiceImpl, ContentService
  methods: listByType(ContentType, MerchantStore, Language): List<Content>; delete(Content); getByLanguage(Long, Language): Content; listByType(List<ContentType>, MerchantStore, Language): List<Content>; listNameByType(List<ContentType>, MerchantStore, Language): List<ContentDescription>; listByType(List<ContentType>, MerchantStore): List<Content>; getByCode(String, MerchantStore): Content; getById(Long): Content; saveOrUpdate(Content); getByCode(String, MerchantStore, Language): Content; addContentFile(String, InputContentFile) — Method responsible for adding content file for given merchant store in underlying Infinispan tree cache. It will take {@link InputContentFile} and will store file for given merchant store according to its type. it can save an image or any t; addLogo(String, InputContentFile); addOptionImage(String, InputContentFile); addContentFiles(String, List<InputContentFile>) — Method responsible for adding list of content images for given merchant store in underlying Infinispan tree cache. It will take list of {@link CMSContentImage} and will store them for given merchant store.; removeFile(String, FileContentType, String) — Method to remove given content image.Images are stored in underlying system based on there name. Name will be used to search given image for removal; removeFile(String, String); removeFiles(String) — Method to remove all images for a given merchant.It will take merchant store as an input and will remove all images associated with given merchant store.; getContentFile(String, FileContentType, String): OutputContentFile — Implementation for getContentImage method defined in {@link ContentService} interface. Methods will return Content image with given image name for the Merchant store or will return null if no image with given name found for requested Mercha; getContentFiles(String, FileContentType): List<OutputContentFile> — Implementation for getContentImages method defined in {@link ContentService} interface. Methods will return list of all Content image associated with given Merchant store or will return empty list if no image is associated with given Mercha; getContentFilesNames(String, FileContentType): List<String> — Returns the image names for a given merchant and store; getBySeUrl(MerchantStore, String): ContentDescription; getByCodeLike(ContentType, String, MerchantStore, Language): List<Content>; getById(Long, MerchantStore, Language): Content; getById(Long, MerchantStore): Content; addFolder(MerchantStore, Optional<String>, String); listFolders(MerchantStore, Optional<String>): List<String>; removeFolder(MerchantStore, Optional<String>, String); isValidLinuxDirectory(String): boolean; renameFile(String, FileContentType, Optional<String>, String, String); listByType(ContentType, MerchantStore, int, int): Page<Content>; listByType(ContentType, MerchantStore, Language, int, int): Page<Content>; exists(String, ContentType, MerchantStore): boolean
- **CustomerService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/customer/CustomerService.java) : SalesManagerEntityService
  methods: getByName(String): List<Customer>; getListByStore(MerchantStore): List<Customer>; getByNick(String): Customer; saveOrUpdate(Customer); getListByStore(MerchantStore, CustomerCriteria): CustomerList; getByNick(String, int): Customer; getByNick(String, String): Customer; getByPasswordResetToken(String, String): Customer — Password reset token; getCustomerAddress(MerchantStore, String): Address — Return an {@link com.salesmanager.core.business.common.model.Address} object from the client IP address. Uses underlying GeoLocation module
- **CustomerServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/customer/CustomerServiceImpl.java) : SalesManagerEntityServiceImpl, CustomerService
  methods: getByName(String): List<Customer>; getById(Long): Customer; getByNick(String): Customer; getByNick(String, int): Customer; getListByStore(MerchantStore): List<Customer>; getListByStore(MerchantStore, CustomerCriteria): CustomerList; getCustomerAddress(MerchantStore, String): Address; saveOrUpdate(Customer); delete(Customer); getByNick(String, String): Customer; getByPasswordResetToken(String, String): Customer
- **CustomerAttributeService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/customer/attribute/CustomerAttributeService.java) : SalesManagerEntityService
  methods: saveOrUpdate(CustomerAttribute); getByCustomerOptionId(MerchantStore, Long, Long): CustomerAttribute; getByCustomerOptionValueId(MerchantStore, Long): List<CustomerAttribute>; getByOptionId(MerchantStore, Long): List<CustomerAttribute>; getByCustomer(MerchantStore, Customer): List<CustomerAttribute>
- **CustomerAttributeServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/customer/attribute/CustomerAttributeServiceImpl.java) : SalesManagerEntityServiceImpl, CustomerAttributeService
  methods: saveOrUpdate(CustomerAttribute); delete(CustomerAttribute); getByCustomerOptionId(MerchantStore, Long, Long): CustomerAttribute; getByCustomer(MerchantStore, Customer): List<CustomerAttribute>; getByCustomerOptionValueId(MerchantStore, Long): List<CustomerAttribute>; getByOptionId(MerchantStore, Long): List<CustomerAttribute>
- **CustomerOptionService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/customer/attribute/CustomerOptionService.java) : SalesManagerEntityService
  methods: listByStore(MerchantStore, Language): List<CustomerOption>; saveOrUpdate(CustomerOption); getByCode(MerchantStore, String): CustomerOption
- **CustomerOptionServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/customer/attribute/CustomerOptionServiceImpl.java) : SalesManagerEntityServiceImpl, CustomerOptionService
  methods: listByStore(MerchantStore, Language): List<CustomerOption>; saveOrUpdate(CustomerOption); delete(CustomerOption); getByCode(MerchantStore, String): CustomerOption
- **CustomerOptionSetService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/customer/attribute/CustomerOptionSetService.java) : SalesManagerEntityService
  methods: saveOrUpdate(CustomerOptionSet); listByStore(MerchantStore, Language): List<CustomerOptionSet>; listByOption(CustomerOption, MerchantStore): List<CustomerOptionSet>; listByOptionValue(CustomerOptionValue, MerchantStore): List<CustomerOptionSet>
- **CustomerOptionSetServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/customer/attribute/CustomerOptionSetServiceImpl.java) : SalesManagerEntityServiceImpl, CustomerOptionSetService
  methods: listByOption(CustomerOption, MerchantStore): List<CustomerOptionSet>; delete(CustomerOptionSet); listByStore(MerchantStore, Language): List<CustomerOptionSet>; saveOrUpdate(CustomerOptionSet); listByOptionValue(CustomerOptionValue, MerchantStore): List<CustomerOptionSet>
- **CustomerOptionValueService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/customer/attribute/CustomerOptionValueService.java) : SalesManagerEntityService
  methods: listByStore(MerchantStore, Language): List<CustomerOptionValue>; saveOrUpdate(CustomerOptionValue); getByCode(MerchantStore, String): CustomerOptionValue
- **CustomerOptionValueServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/customer/attribute/CustomerOptionValueServiceImpl.java) : SalesManagerEntityServiceImpl, CustomerOptionValueService
  methods: listByStore(MerchantStore, Language): List<CustomerOptionValue>; saveOrUpdate(CustomerOptionValue); delete(CustomerOptionValue); getByCode(MerchantStore, String): CustomerOptionValue
- **CustomerOptinService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/customer/optin/CustomerOptinService.java) : SalesManagerEntityService — Used for optin in customers An implementation example is for signin in users
  methods: optinCumtomer(CustomerOptin) — Optin a given customer. This has no reference to a specific Customer object but contains only email, first name and lastname; optoutCumtomer(CustomerOptin) — Removes a specific CustomerOptin; findByEmailAddress(MerchantStore, String, String): CustomerOptin — Find an existing CustomerOptin
- **CustomerOptinServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/customer/optin/CustomerOptinServiceImpl.java) : SalesManagerEntityServiceImpl, CustomerOptinService
  methods: optinCumtomer(CustomerOptin); optoutCumtomer(CustomerOptin); findByEmailAddress(MerchantStore, String, String): CustomerOptin
- **CustomerReviewService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/customer/review/CustomerReviewService.java) : SalesManagerEntityService
  methods: getByCustomer(Customer): List<CustomerReview> — All reviews created by a given customer; getByReviewedCustomer(Customer): List<CustomerReview> — All reviews received by a given customer; getByReviewerAndReviewed(Long, Long): CustomerReview — Get a review made by a customer to another customer
- **CustomerReviewServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/customer/review/CustomerReviewServiceImpl.java) : SalesManagerEntityServiceImpl, CustomerReviewService
  methods: update(CustomerReview); create(CustomerReview); getByCustomer(Customer): List<CustomerReview>; getByReviewedCustomer(Customer): List<CustomerReview>; getByReviewerAndReviewed(Long, Long): CustomerReview
- **MerchantStoreService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/merchant/MerchantStoreService.java) : SalesManagerEntityService
  methods: getByCode(String): MerchantStore; getParent(String): MerchantStore; findAllStoreNames(): List<MerchantStore>; findAllStoreNames(String): List<MerchantStore>; findAllStoreCodeNameEmail(): List<MerchantStore>; listAll(Optional<String>, int, int): Page<MerchantStore>; listByGroup(Optional<String>, String, int, int): Page<MerchantStore>; listAllRetailers(Optional<String>, int, int): Page<MerchantStore>; listChildren(String, int, int): Page<MerchantStore>; existByCode(String): boolean; isStoreInGroup(String): boolean — Is parent or child and part of a specific group; saveOrUpdate(MerchantStore); getByCriteria(MerchantStoreCriteria): GenericEntityList<MerchantStore>
- **MerchantStoreServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/merchant/MerchantStoreServiceImpl.java) : SalesManagerEntityServiceImpl, MerchantStoreService
  methods: saveOrUpdate(MerchantStore); getByCode(String): MerchantStore; existByCode(String): boolean; getByCriteria(MerchantStoreCriteria): GenericEntityList<MerchantStore>; listChildren(String, int, int): Page<MerchantStore>; listAll(Optional<String>, int, int): Page<MerchantStore>; findAllStoreCodeNameEmail(): List<MerchantStore>; listAllRetailers(Optional<String>, int, int): Page<MerchantStore>; findAllStoreNames(): List<MerchantStore>; getParent(String): MerchantStore; findAllStoreNames(String): List<MerchantStore>; listByGroup(Optional<String>, String, int, int): Page<MerchantStore> — Store might be alone (known as retailer) A retailer can have multiple child attached This method from a store code is able to retrieve parent and childs. Method can also filter on storeName; isStoreInGroup(String): boolean
- **OrderService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/order/OrderService.java) : SalesManagerEntityService
  methods: addOrderStatusHistory(Order, OrderStatusHistory); caculateOrderTotal(OrderSummary, Customer, MerchantStore, Language): OrderTotalSummary — Can be used to calculates the final prices of all items contained in checkout page; caculateOrderTotal(OrderSummary, MerchantStore, Language): OrderTotalSummary — Can be used to calculates the final prices of all items contained in a ShoppingCart; calculateShoppingCartTotal(ShoppingCart, Customer, MerchantStore, Language): OrderTotalSummary — Can be used to calculates the final prices of all items contained in checkout page; calculateShoppingCartTotal(ShoppingCart, MerchantStore, Language): OrderTotalSummary — Can be used to calculates the final prices of all items contained in a ShoppingCart; generateInvoice(MerchantStore, Order, Language): ByteArrayOutputStream; getOrder(Long, MerchantStore): Order; listByStore(MerchantStore, OrderCriteria): OrderList — For finding orders. Mainly used in the administration tool; getOrders(OrderCriteria, MerchantStore): OrderList — get all orders. Mainly used in the administration tool; saveOrUpdate(Order); processOrder(Order, Customer, List<ShoppingCartItem>, OrderTotalSummary, Payment, MerchantStore): Order; processOrder(Order, Customer, List<ShoppingCartItem>, OrderTotalSummary, Payment, Transaction, MerchantStore): Order; hasDownloadFiles(Order): boolean — Determines if an Order has download files; getCapturableOrders(MerchantStore, Date, Date): List<Order> — List all orders that have been pre-authorized but not captured
- **OrderServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/order/OrderServiceImpl.java) : SalesManagerEntityServiceImpl, OrderService
  methods: addOrderStatusHistory(Order, OrderStatusHistory); processOrder(Order, Customer, List<ShoppingCartItem>, OrderTotalSummary, Payment, MerchantStore): Order; processOrder(Order, Customer, List<ShoppingCartItem>, OrderTotalSummary, Payment, Transaction, MerchantStore): Order; caculateOrderTotal(OrderSummary, Customer, MerchantStore, Language): OrderTotalSummary; caculateOrderTotal(OrderSummary, MerchantStore, Language): OrderTotalSummary; calculateShoppingCartTotal(ShoppingCart, Customer, MerchantStore, Language): OrderTotalSummary — <p>Method will be used to calculate Shopping cart total as well will update price for each line items. </p>; calculateShoppingCartTotal(ShoppingCart, MerchantStore, Language): OrderTotalSummary — <p>Method will be used to calculate Shopping cart total as well will update price for each line items. </p>; delete(Order); generateInvoice(MerchantStore, Order, Language): ByteArrayOutputStream; getOrder(Long, MerchantStore): Order; listByStore(MerchantStore, OrderCriteria): OrderList — legacy *; getOrders(OrderCriteria, MerchantStore): OrderList; saveOrUpdate(Order); hasDownloadFiles(Order): boolean; getCapturableOrders(MerchantStore, Date, Date): List<Order>
- **OrderProductDownloadService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/order/orderproduct/OrderProductDownloadService.java) : SalesManagerEntityService
  methods: getByOrderId(Long): List<OrderProductDownload> — List {@link OrderProductDownload} by order id
- **OrderProductDownloadServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/order/orderproduct/OrderProductDownloadServiceImpl.java) : SalesManagerEntityServiceImpl, OrderProductDownloadService
  methods: getByOrderId(Long): List<OrderProductDownload>
- **OrderStatusHistoryService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/order/orderstatushistory/OrderStatusHistoryService.java)
  methods: findByOrder(Order): List<OrderStatusHistory>
- **OrderStatusHistoryServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/order/orderstatushistory/OrderStatusHistoryServiceImpl.java) : OrderStatusHistoryService
  methods: findByOrder(Order): List<OrderStatusHistory>
- **OrderTotalService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/order/ordertotal/OrderTotalService.java) — Additional dynamic order total calculation from the rules engine and other modules
  methods: findOrderTotalVariation(OrderSummary, Customer, MerchantStore, Language): OrderTotalVariation
- **OrderTotalServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/order/ordertotal/OrderTotalServiceImpl.java) : OrderTotalService
  methods: findOrderTotalVariation(OrderSummary, Customer, MerchantStore, Language): OrderTotalVariation
- **PaymentService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/payments/PaymentService.java)
  methods: getPaymentMethods(MerchantStore): List<IntegrationModule>; getPaymentModulesConfigured(MerchantStore): Map<String, IntegrationConfiguration>; processPayment(Customer, MerchantStore, Payment, List<ShoppingCartItem>, Order): Transaction; processRefund(Order, Customer, MerchantStore, BigDecimal): Transaction; getPaymentMethodByType(MerchantStore, String): IntegrationModule — Get a specific Payment module by payment type CREDITCART, MONEYORDER ...; getPaymentMethodByCode(MerchantStore, String): IntegrationModule — Get a specific Payment module by payment code (defined in integrationmoduel.json) paypal, authorizenet ..; savePaymentModuleConfiguration(IntegrationConfiguration, MerchantStore) — Saves a payment module configuration; validateCreditCard(String, CreditCardType, String, String) — Validates if the credit card input information are correct; getPaymentConfiguration(String, MerchantStore): IntegrationConfiguration — Get the integration configuration for a specific payment module; removePaymentModuleConfiguration(String, MerchantStore); processCapturePayment(Order, Customer, MerchantStore): Transaction; initTransaction(Order, Customer, Payment, MerchantStore): Transaction — Initializes a transaction; initTransaction(Customer, Payment, MerchantStore): Transaction — Initializes a transaction without an order; getAcceptedPaymentMethods(MerchantStore): List<PaymentMethod>; getPaymentModule(String): PaymentModule — Returns a PaymentModule based on the payment code
- **PaymentServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/payments/PaymentServiceImpl.java) : PaymentService
  methods: getPaymentMethods(MerchantStore): List<IntegrationModule>; getAcceptedPaymentMethods(MerchantStore): List<PaymentMethod>; getPaymentMethodByType(MerchantStore, String): IntegrationModule; getPaymentMethodByCode(MerchantStore, String): IntegrationModule; getPaymentConfiguration(String, MerchantStore): IntegrationConfiguration; getPaymentModulesConfigured(MerchantStore): Map<String,IntegrationConfiguration>; savePaymentModuleConfiguration(IntegrationConfiguration, MerchantStore); removePaymentModuleConfiguration(String, MerchantStore); processPayment(Customer, MerchantStore, Payment, List<ShoppingCartItem>, Order): Transaction; getPaymentModule(String): PaymentModule; processCapturePayment(Order, Customer, MerchantStore): Transaction; processRefund(Order, Customer, MerchantStore, BigDecimal): Transaction; validateCreditCard(String, CreditCardType, String, String); initTransaction(Order, Customer, Payment, MerchantStore): Transaction; initTransaction(Customer, Payment, MerchantStore): Transaction
- **TransactionService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/payments/TransactionService.java) : SalesManagerEntityService
  methods: getCapturableTransaction(Order): Transaction — Obtain a previous transaction that has type authorize for a give order; getRefundableTransaction(Order): Transaction; listTransactions(Order): List<Transaction>; listTransactions(Date, Date): List<Transaction>; lastTransaction(Order, MerchantStore): Transaction
- **TransactionServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/payments/TransactionServiceImpl.java) : SalesManagerEntityServiceImpl, TransactionService
  methods: create(Transaction); listTransactions(Order): List<Transaction>; lastTransaction(Order, MerchantStore): Transaction — Authorize AuthorizeAndCapture Capture Refund Check transactions next transaction flow is Build map of transactions map filter get last from date get last transaction type verify which step transaction it if check if target transaction is in; getCapturableTransaction(Order): Transaction; getRefundableTransaction(Order): Transaction; listTransactions(Date, Date): List<Transaction>
- **CountryService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/reference/country/CountryService.java) : SalesManagerEntityService
  methods: getByCode(String): Country; addCountryDescription(Country, CountryDescription); getCountries(Language): List<Country>; getCountriesMap(Language): Map<String, Country>; getCountries(List<String>, Language): List<Country>; listCountryZones(Language): List<Country> — List country - zone objects by language
- **CountryServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/country/CountryServiceImpl.java) : SalesManagerEntityServiceImpl, CountryService
  methods: getByCode(String): Country; addCountryDescription(Country, CountryDescription); getCountriesMap(Language): Map<String,Country>; getCountries(List<String>, Language): List<Country>; getCountries(Language): List<Country>; listCountryZones(Language): List<Country>
- **CurrencyService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/reference/currency/CurrencyService.java) : SalesManagerEntityService
  methods: getByCode(String): Currency
- **CurrencyServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/currency/CurrencyServiceImpl.java) : SalesManagerEntityServiceImpl, CurrencyService
  methods: getByCode(String): Currency
- **InitializationDatabase** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/reference/init/InitializationDatabase.java)
  methods: isEmpty(): boolean; populate(String)
- **InitializationDatabaseImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/init/InitializationDatabaseImpl.java) : InitializationDatabase
  methods: isEmpty(): boolean; populate(String)
- **LanguageService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/reference/language/LanguageService.java) : SalesManagerEntityService
  methods: getByCode(String): Language; getLanguagesMap(): Map<String, Language>; getLanguages(): List<Language>; toLocale(Language, MerchantStore): Locale; toLanguage(Locale): Language; defaultLanguage(): Language
- **LanguageServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/language/LanguageServiceImpl.java) : SalesManagerEntityServiceImpl, LanguageService — https://samerabdelkafi.wordpress.com/2014/05/29/spring-data-jpa/
  methods: getByCode(String): Language; toLocale(Language, MerchantStore): Locale; toLanguage(Locale): Language; getLanguagesMap(): Map<String,Language>; getLanguages(): List<Language>; defaultLanguage(): Language
- **ConfigurationModulesLoader** (other class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/loader/ConfigurationModulesLoader.java) — Loads all modules in the database
  methods: toJSONString(Map<String,IntegrationConfiguration>): String; loadIntegrationConfigurations(String): Map<String,IntegrationConfiguration>
- **IntegrationModulesLoader** (component class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/loader/IntegrationModulesLoader.java)
  methods: loadIntegrationModules(String): List<IntegrationModule>; loadModule(Map): IntegrationModule
- **ZonesLoader** (component class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/loader/ZonesLoader.java) — Drop files in reference/zones with following format <country code>_<language code>.json All lower cases
  methods: loadIndividualZones(): List<Map<String, Zone>>; loadZones(String): Map<String, Zone>
- **ZoneService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/reference/zone/ZoneService.java) : SalesManagerEntityService
  methods: getByCode(String): Zone; addDescription(Zone, ZoneDescription); getZones(Country, Language): List<Zone>; getZones(Language): Map<String, Zone>; getZones(String, Language): List<Zone>
- **ZoneServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/zone/ZoneServiceImpl.java) : SalesManagerEntityServiceImpl, ZoneService
  methods: getByCode(String): Zone; addDescription(Zone, ZoneDescription); getZones(Country, Language): List<Zone>; getZones(String, Language): List<Zone>; getZones(Language): Map<String, Zone>
- **ZoneTransient** (other class, sm-core/src/main/java/com/salesmanager/core/business/services/reference/zone/ZoneTransient.java)
  methods: getZoneCode(): String; setZoneCode(String); getZoneName(): String; setZoneName(String); getCountryCode(): String; setCountryCode(String)
- **SearchService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/search/SearchService.java)
  methods: index(MerchantStore, Product) — The indexing service for products. The index service must be invoked when a product is created or updated; deleteDocument(MerchantStore, Product) — Deletes a document in the appropriate language. Must be invoked when a product is deleted; searchKeywords(MerchantStore, String, SearchRequest, int): SearchResponse — Similar keywords based on a a series of characters. Used in the auto-complete; search(MerchantStore, String, SearchRequest, int, int): SearchResponse — Search products based on user entry; getDocument(String, MerchantStore, Long): Optional<Document>
- **SearchServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/search/SearchServiceImpl.java) : SearchService
  config: search.noindex
  methods: init(); index(MerchantStore, Product); deleteDocument(MerchantStore, Product); searchKeywords(MerchantStore, String, SearchRequest, int): SearchResponse; search(MerchantStore, String, SearchRequest, int, int): SearchResponse; getDocument(String, MerchantStore, Long): Optional<Document>; loadClassPathResource(String): String
- **ShippingOriginService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingOriginService.java) : SalesManagerEntityService — ShippingOrigin object if different from MerchantStore address. Can be managed through this service.
  methods: getByStore(MerchantStore): ShippingOrigin
- **ShippingOriginServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingOriginServiceImpl.java) : SalesManagerEntityServiceImpl, ShippingOriginService
  methods: getByStore(MerchantStore): ShippingOrigin
- **ShippingQuoteService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingQuoteService.java) : SalesManagerEntityService — Saves and retrieves various shipping quotes done by the system
  methods: findByOrder(Order): List<Quote> — Find shipping quotes by Order; getShippingSummary(Long, MerchantStore): ShippingSummary — Each quote asked for a given shopping cart creates individual Quote object in the table ShippingQuote. This method allows the creation of a ShippingSummary object to work with in the services and in the api.
- **ShippingQuoteServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingQuoteServiceImpl.java) : SalesManagerEntityServiceImpl, ShippingQuoteService
  methods: findByOrder(Order): List<Quote>; getShippingSummary(Long, MerchantStore): ShippingSummary
- **ShippingService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingService.java)
  methods: getSupportedCountries(MerchantStore): List<String> — Returns a list of supported countries (ship to country list) configured by merchant when the merchant configured shipping National and has saved a list of ship to country from the list; setSupportedCountries(MerchantStore, List<String>); getShippingMethods(MerchantStore): List<IntegrationModule> — Returns a list of available shipping modules; getShippingModulesConfigured(MerchantStore): Map<String, IntegrationConfiguration> — Returns a list of configured shipping modules for a given merchant; saveShippingQuoteModuleConfiguration(IntegrationConfiguration, MerchantStore) — Adds a Shipping configuration; getShippingConfiguration(MerchantStore): ShippingConfiguration — ShippingType (NATIONAL, INTERNATIONSL) ShippingBasisType (SHIPPING, BILLING) ShippingPriceOptionType (ALL, LEAST, HIGHEST) Packages Handling; saveShippingConfiguration(ShippingConfiguration, MerchantStore) — Saves ShippingConfiguration for a given MerchantStore; removeShippingQuoteModuleConfiguration(String, MerchantStore); getPackagesDetails(List<ShippingProduct>, MerchantStore): List<PackageDetails> — Provides detailed information on boxes that will be used when getting a ShippingQuote; getShippingQuote(Long, MerchantStore, Delivery, List<ShippingProduct>, Language): ShippingQuote — Get a list of ShippingQuote from a configured shipping gateway. The quotes are displayed to the end user so he can pick the ShippingOption he wants; getShippingConfiguration(String, MerchantStore): IntegrationConfiguration — Returns a shipping module configuration given a moduleCode; getCustomShippingConfiguration(String, MerchantStore): CustomIntegrationConfiguration — Retrieves the custom configuration for a given module; saveCustomShippingConfiguration(String, CustomIntegrationConfiguration, MerchantStore) — Weight based configuration; removeCustomShippingQuoteModuleConfiguration(String, MerchantStore) — Removes a custom shipping quote module; getShippingSummary(MerchantStore, ShippingQuote, ShippingOption): ShippingSummary — The {@link ShippingSummary} is built from the ShippingOption the user has selected The ShippingSummary is used for order calculation; getShipToCountryList(MerchantStore, Language): List<Country> — Returns a list of supported countries (ship to country list) configured by merchant If the merchant configured shipping National, then only store country will be in the list If the merchant configured shipping International, then the list o; requiresShipping(List<ShoppingCartItem>, MerchantStore): boolean — Determines if Shipping should be proposed to the customer; getShippingMetaData(MerchantStore): ShippingMetaData — Returns shipping metadata and how shipping is configured for a given store; hasTaxOnShipping(MerchantStore): boolean — Based on merchant configurations will return if tax must be calculated on shipping
- **ShippingServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/shipping/ShippingServiceImpl.java) : ShippingService
  methods: getShippingConfiguration(MerchantStore): ShippingConfiguration; getShippingConfiguration(String, MerchantStore): IntegrationConfiguration; getCustomShippingConfiguration(String, MerchantStore): CustomIntegrationConfiguration; saveShippingConfiguration(ShippingConfiguration, MerchantStore); saveCustomShippingConfiguration(String, CustomIntegrationConfiguration, MerchantStore); getShippingMethods(MerchantStore): List<IntegrationModule>; saveShippingQuoteModuleConfiguration(IntegrationConfiguration, MerchantStore); removeShippingQuoteModuleConfiguration(String, MerchantStore); removeCustomShippingQuoteModuleConfiguration(String, MerchantStore); getShippingModulesConfigured(MerchantStore): Map<String,IntegrationConfiguration>; getShippingSummary(MerchantStore, ShippingQuote, ShippingOption): ShippingSummary; getShippingQuote(Long, MerchantStore, Delivery, List<ShippingProduct>, Language): ShippingQuote; getSupportedCountries(MerchantStore): List<String>; getShipToCountryList(MerchantStore, Language): List<Country>; setSupportedCountries(MerchantStore, List<String>); getPackagesDetails(List<ShippingProduct>, MerchantStore): List<PackageDetails>; requiresShipping(List<ShoppingCartItem>, MerchantStore): boolean; getShippingMetaData(MerchantStore): ShippingMetaData; hasTaxOnShipping(MerchantStore): boolean
- **ShoppingCartCalculationService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/shoppingcart/ShoppingCartCalculationService.java) — Interface declaring various methods used to calculate {@link ShoppingCart} object details.
  methods: calculate(ShoppingCart, Customer, MerchantStore, Language): OrderTotalSummary — Method which will be used to calculate price for each line items as well Total and Sub-total for {@link ShoppingCart}.; calculate(ShoppingCart, MerchantStore, Language): OrderTotalSummary — Method which will be used to calculate price for each line items as well Total and Sub-total for {@link ShoppingCart}.
- **ShoppingCartCalculationServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/shoppingcart/ShoppingCartCalculationServiceImpl.java) : ShoppingCartCalculationService — <p> Implementation class responsible for calculating state of shopping cart. This class will take care of calculating price of each line items of shopping cart as well any discount including sub-total and total amount. </p>
  methods: calculate(ShoppingCart, Customer, MerchantStore, Language): OrderTotalSummary — <p> Method used to recalculate state of shopping cart every time any change has been made to underlying {@link ShoppingCart} object in DB. </p> Following operations will be performed by this method. <li>Calculate price for each {@link Shopp; calculate(ShoppingCart, MerchantStore, Language): OrderTotalSummary — <p> Method used to recalculate state of shopping cart every time any change has been made to underlying {@link ShoppingCart} object in DB. </p> Following operations will be performed by this method. <li>Calculate price for each {@link Shopp; getShoppingCartService(): ShoppingCartService
- **ShoppingCartService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/shoppingcart/ShoppingCartService.java) : SalesManagerEntityService
  methods: getShoppingCart(Customer, MerchantStore): ShoppingCart; saveOrUpdate(ShoppingCart); getById(Long, MerchantStore): ShoppingCart; getByCode(String, MerchantStore): ShoppingCart; createShippingProduct(ShoppingCart): List<ShippingProduct> — Creates a list of ShippingProduct based on the ShoppingCart if items are virtual return list will be null; populateShoppingCartItem(Product, MerchantStore): ShoppingCartItem — Populates a ShoppingCartItem from a Product and attributes if any. Calculate price based on availability; deleteCart(ShoppingCart); removeShoppingCart(ShoppingCart); mergeShoppingCarts(ShoppingCart, ShoppingCart, MerchantStore): ShoppingCart; deleteShoppingCartItem(Long) — Removes a shopping cart item
- **ShoppingCartServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/shoppingcart/ShoppingCartServiceImpl.java) : SalesManagerEntityServiceImpl, ShoppingCartService
  methods: getShoppingCart(Customer, MerchantStore): ShoppingCart — Retrieve a {@link ShoppingCart} cart for a given customer; saveOrUpdate(ShoppingCart) — Save or update a {@link ShoppingCart} for a given customer; getById(Long, MerchantStore): ShoppingCart — Get a {@link ShoppingCart} for a given id and MerchantStore. Will update the shopping cart prices and items based on the actual inventory. This method will remove the shopping cart if no items are attached.; getByCode(String, MerchantStore): ShoppingCart — Get a {@link ShoppingCart} for a given code. Will update the shopping cart prices and items based on the actual inventory. This method will remove the shopping cart if no items are attached.; deleteCart(ShoppingCart); populateShoppingCartItem(Product, MerchantStore): ShoppingCartItem; createShippingProduct(ShoppingCart): List<ShippingProduct>; removeShoppingCart(ShoppingCart); mergeShoppingCarts(ShoppingCart, ShoppingCart, MerchantStore): ShoppingCart; deleteShoppingCartItem(Long)
- **EmailService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/system/EmailService.java)
  methods: sendHtmlEmail(MerchantStore, Email); getEmailConfiguration(MerchantStore): EmailConfig; saveEmailConfiguration(EmailConfig, MerchantStore)
- **EmailServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/system/EmailServiceImpl.java) : EmailService
  methods: sendHtmlEmail(MerchantStore, Email); getEmailConfiguration(MerchantStore): EmailConfig; saveEmailConfiguration(EmailConfig, MerchantStore)
- **MerchantConfigurationService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/system/MerchantConfigurationService.java) : SalesManagerEntityService
  methods: getMerchantConfiguration(String, MerchantStore): MerchantConfiguration; saveOrUpdate(MerchantConfiguration); listByStore(MerchantStore): List<MerchantConfiguration>; listByType(MerchantConfigurationType, MerchantStore): List<MerchantConfiguration>; getMerchantConfig(MerchantStore): MerchantConfig; saveMerchantConfig(MerchantConfig, MerchantStore)
- **MerchantConfigurationServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/system/MerchantConfigurationServiceImpl.java) : SalesManagerEntityServiceImpl, MerchantConfigurationService
  methods: getMerchantConfiguration(String, MerchantStore): MerchantConfiguration; listByStore(MerchantStore): List<MerchantConfiguration>; listByType(MerchantConfigurationType, MerchantStore): List<MerchantConfiguration>; saveOrUpdate(MerchantConfiguration); delete(MerchantConfiguration); getMerchantConfig(MerchantStore): MerchantConfig; saveMerchantConfig(MerchantConfig, MerchantStore)
- **MerchantLogService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/system/MerchantLogService.java) : SalesManagerEntityService
- **MerchantLogServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/system/MerchantLogServiceImpl.java) : SalesManagerEntityServiceImpl, MerchantLogService
- **ModuleConfigurationService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/system/ModuleConfigurationService.java) : SalesManagerEntityService
  methods: getIntegrationModules(String): List<IntegrationModule> — List all integration modules ready to be used by integrations such as payment and shipping; getByCode(String): IntegrationModule; createOrUpdateModule(String)
- **ModuleConfigurationServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/system/ModuleConfigurationServiceImpl.java) : SalesManagerEntityServiceImpl, ModuleConfigurationService
  methods: getByCode(String): IntegrationModule; getIntegrationModules(String): List<IntegrationModule>; createOrUpdateModule(String)
- **SystemConfigurationService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/system/SystemConfigurationService.java) : SalesManagerEntityService
  methods: getByKey(String): SystemConfiguration
- **SystemConfigurationServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/system/SystemConfigurationServiceImpl.java) : SalesManagerEntityServiceImpl, SystemConfigurationService
  methods: getByKey(String): SystemConfiguration
- **OptinService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/system/optin/OptinService.java) : SalesManagerEntityService — Registers Optin events
  methods: getOptinByMerchantAndType(MerchantStore, OptinType): Optin; getOptinByCode(MerchantStore, String): Optin
- **OptinServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/system/optin/OptinServiceImpl.java) : SalesManagerEntityServiceImpl, OptinService
  methods: getOptinByCode(MerchantStore, String): Optin; getOptinByMerchantAndType(MerchantStore, OptinType): Optin
- **TaxClassService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/tax/TaxClassService.java) : SalesManagerEntityService
  methods: listByStore(MerchantStore): List<TaxClass>; getByCode(String): TaxClass; getByCode(String, MerchantStore): TaxClass; exists(String, MerchantStore): boolean; saveOrUpdate(TaxClass): TaxClass
- **TaxClassServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/tax/TaxClassServiceImpl.java) : SalesManagerEntityServiceImpl, TaxClassService
  methods: listByStore(MerchantStore): List<TaxClass>; getByCode(String): TaxClass; getByCode(String, MerchantStore): TaxClass; delete(TaxClass); getById(Long): TaxClass; exists(String, MerchantStore): boolean; saveOrUpdate(TaxClass): TaxClass
- **TaxRateService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/tax/TaxRateService.java) : SalesManagerEntityService
  methods: listByStore(MerchantStore): List<TaxRate>; listByCountryZoneAndTaxClass(Country, Zone, TaxClass, MerchantStore, Language): List<TaxRate>; listByCountryStateProvinceAndTaxClass(Country, String, TaxClass, MerchantStore, Language): List<TaxRate>; getByCode(String, MerchantStore): TaxRate; getById(Long, MerchantStore): TaxRate; listByStore(MerchantStore, Language): List<TaxRate>; saveOrUpdate(TaxRate): TaxRate
- **TaxRateServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/tax/TaxRateServiceImpl.java) : SalesManagerEntityServiceImpl, TaxRateService
  methods: listByStore(MerchantStore): List<TaxRate>; listByStore(MerchantStore, Language): List<TaxRate>; getByCode(String, MerchantStore): TaxRate; listByCountryZoneAndTaxClass(Country, Zone, TaxClass, MerchantStore, Language): List<TaxRate>; listByCountryStateProvinceAndTaxClass(Country, String, TaxClass, MerchantStore, Language): List<TaxRate>; delete(TaxRate); saveOrUpdate(TaxRate): TaxRate; getById(Long, MerchantStore): TaxRate
- **TaxService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/tax/TaxService.java)
  methods: getTaxConfiguration(MerchantStore): TaxConfiguration — Retrieves tax configurations (TaxConfiguration) for a given MerchantStore; saveTaxConfiguration(TaxConfiguration, MerchantStore) — Saves ShippingConfiguration to MerchantConfiguration table; calculateTax(OrderSummary, Customer, MerchantStore, Language): List<TaxItem> — Calculates tax over an OrderSummary
- **TaxServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/tax/TaxServiceImpl.java) : TaxService
  methods: getTaxConfiguration(MerchantStore): TaxConfiguration; saveTaxConfiguration(TaxConfiguration, MerchantStore); calculateTax(OrderSummary, Customer, MerchantStore, Language): List<TaxItem>
- **GroupService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/user/GroupService.java) : SalesManagerEntityService
  methods: listGroup(GroupType): List<Group>; listGroupByIds(Set<Integer>): List<Group>; listGroupByNames(List<String>): List<Group>; findByName(String): Group
- **GroupServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/user/GroupServiceImpl.java) : SalesManagerEntityServiceImpl, GroupService
  methods: listGroup(GroupType): List<Group>; listGroupByIds(Set<Integer>): List<Group>; findByName(String): Group; listGroupByNames(List<String>): List<Group>
- **PermissionService** (service interface, sm-core/src/main/java/com/salesmanager/core/business/services/user/PermissionService.java) : SalesManagerEntityService
  methods: getByName(): List<Permission>; listPermission(): List<Permission>; getById(Integer): Permission; getPermissions(List<Integer>): List<Permission>; deletePermission(Permission); listByCriteria(PermissionCriteria): PermissionList; removePermission(Permission, Group)
- **PermissionServiceImpl** (service class, sm-core/src/main/java/com/salesmanager/core/business/services/user/PermissionServiceImpl.java) : SalesManagerEntityServiceImpl, PermissionService
  methods: getByName(): List<Permission>; getById(Integer): Permission; deletePermission(Permission); getPermissions(List<Integer>): List<Permission>; listByCriteria(PermissionCriteria): PermissionList; removePermission(Permission, Group); listPermission(): List<Permission>
- **UserService** (other interface, sm-core/src/main/java/com/salesmanager/core/business/services/user/UserService.java) : SalesManagerEntityService
  methods: getByUserName(String): User; getByUserName(String, String): User; listUser(): List<User>; getById(Long, MerchantStore): User; getByPasswordResetToken(String, String): User; saveOrUpdate(User) — Create or update a User; listByStore(MerchantStore): List<User>; findByStore(Long, String): User; listByCriteria(Criteria): GenericEntityList<User>; listByCriteria(UserCriteria, int, int): Page<User>; findByResetPasswordToken(String, String, MerchantStore): User
- **UserServiceImpl** (other class, sm-core/src/main/java/com/salesmanager/core/business/services/user/UserServiceImpl.java) : SalesManagerEntityServiceImpl, UserService
  methods: getByUserName(String): User; delete(User); listUser(): List<User>; listByStore(MerchantStore): List<User>; saveOrUpdate(User); findByStore(Long, String): User; listByCriteria(Criteria): GenericEntityList<User>; getByUserName(String, String): User; listByCriteria(UserCriteria, int, int): Page<User>; getById(Long, MerchantStore): User; findByResetPasswordToken(String, String, MerchantStore): User; getByPasswordResetToken(String, String): User
- **AbstractDataPopulator** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/AbstractDataPopulator.java) : DataPopulator
  methods: setLocale(Locale); getLocale(): Locale; populate(Source, MerchantStore, Language): Target
- **CacheUtils** (component class, sm-core/src/main/java/com/salesmanager/core/business/utils/CacheUtils.java)
  methods: putInCache(Object, String); getFromCache(String): Object; getCacheKeys(MerchantStore): List<String>; shutDownCache(); removeFromCache(String); removeAllFromCache(MerchantStore)
- **CatalogServiceHelper** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/CatalogServiceHelper.java)
  methods: setToLanguage(Product, int) — Filters descriptions and set the appropriate language; setToAvailability(Product, Locale) — Overwrites the availability in order to return 1 price / region
- **CoreConfiguration** (component class, sm-core/src/main/java/com/salesmanager/core/business/utils/CoreConfiguration.java)
  methods: getProperties(): Properties; setProperties(Properties); getProperty(String): String; getProperty(String, String): String
- **CreditCardUtils** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/CreditCardUtils.java)
  methods: maskCardNumber(String): String
- **DataPopulator** (other interface, sm-core/src/main/java/com/salesmanager/core/business/utils/DataPopulator.java)
  methods: populate(Source, Target, MerchantStore, Language): Target; populate(Source, MerchantStore, Language): Target
- **DataUtils** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/DataUtils.java)
  methods: trimPostalCode(String): String — Removes dashes; getWeight(double, MerchantStore, String): double — Get the measure according to the appropriate measure base. If the measure configured in store is LB and it needs KG then the appropriate calculation is done; getMeasure(double, MerchantStore, String): double — Get the measure according to the appropriate measure base. If the measure configured in store is IN and it needs CM or vise versa then the appropriate calculation is done
- **EntityPopulator** (other interface, sm-core/src/main/java/com/salesmanager/core/business/utils/EntityPopulator.java)
  methods: populateToEntity(Source, Target, MerchantStore): Target; populateToEntity(Source): Target
- **NumberUtils** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/NumberUtils.java)
  methods: isPositive(Long): boolean
- **ProductImageCropUtils** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/ProductImageCropUtils.java)
  methods: getCroppedImage(File, int, int, int, int): File; getCroppedImage(): BufferedImage; getCropAreaWidth(): double; setCropAreaWidth(int); getCropAreaHeight(): double; setCropAreaHeight(int); setCropeable(boolean); isCropeable(): boolean
- **ProductImageSizeUtils** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/ProductImageSizeUtils.java) — Utility class for image resize functions
  methods: resize(BufferedImage, int, int): BufferedImage — Simple resize, does not maintain aspect ratio; resizeWithHint(BufferedImage, int, int, Object, boolean): BufferedImage; resizeWithRatio(BufferedImage, int, int): BufferedImage
- **ProductPriceUtils** (component class, sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java) — This class determines the price that is displayed in the catalogue for a given item. It does not calculate the total price for a given item
  methods: getPrice(MerchantStore, Product, Locale): BigDecimal; getFinalPrice(Product, List<ProductAttribute>): FinalPrice; getFinalPrice(Product): FinalPrice; getFinalPrice(ProductVariant): FinalPrice; getFinalPrice(ProductAvailability): FinalPrice; getAdminFormatedAmount(MerchantStore, BigDecimal): String — This is the format that will be displayed in the admin input text fields when editing an entity having a BigDecimal to be displayed as a raw amount 1,299.99 The admin user will also be force to input the amount using that format; getStringAmount(BigDecimal): String; getStoreFormatedAmountWithCurrency(MerchantStore, BigDecimal): String; getFormatedAmountWithCurrency(Locale, com.salesmanager.core.model.reference.currency.Currency, BigDecimal): String; getAdminFormatedAmountWithCurrency(MerchantStore, BigDecimal): String — This method will return the required formated amount with the appropriate currency; getFormatedAmountWithCurrency(com.salesmanager.core.model.reference.currency.Currency, BigDecimal): String; getFormatedAmountWithCurrency(MerchantStore, BigDecimal, Locale): String; getAmount(String): BigDecimal; getOrderProductTotalPrice(MerchantStore, OrderProduct): BigDecimal; hasDiscount(ProductPrice): boolean
- **ProductUtils** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/ProductUtils.java)
  methods: buildOrderProductDisplayName(OrderProduct): String
- **RepositoryHelper** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/RepositoryHelper.java) — Helper for Spring Data JPA
  methods: paginateQuery(Query, Number, GenericEntityList, Criteria): Query
- **SecurityGroupsBuilder** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/SecurityGroupsBuilder.java) — Helper for building security groups and permissions
  methods: addGroup(String, GroupType): SecurityGroupsBuilder; addPermission(String): SecurityGroupsBuilder; addPermission(Permission): SecurityGroupsBuilder; build(): List<Group>
- **AjaxPageableResponse** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/ajax/AjaxPageableResponse.java) : AjaxResponse
  methods: getStartRow(): int; setStartRow(int); toJSONString(): String; getEndRow(): int; setEndRow(int); getTotalRow(): int; setTotalRow(int)
- **AjaxResponse** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/ajax/AjaxResponse.java) : JSONAware
  methods: getValidationMessages(): Map<String, String>; setValidationMessages(Map<String, String>); getStatus(): int; setStatus(int); addDataEntry(Map<String,String>); addEntry(String, String); setErrorMessage(Throwable); setErrorString(String); addValidationMessage(String, String); getStatusMessage(): String; setStatusMessage(String); toJSONString(): String; getDataMap(): Map<String,String>; setDataMap(Map<String,String>)
- **ProductQueryBuilder** (other class, sm-core/src/main/java/com/salesmanager/core/business/utils/query/ProductQueryBuilder.java)
  methods: buildProductQuery(): String
- **constants.MeasureUnit** (other enum, sm-core-model/src/main/java/com/salesmanager/core/constants/MeasureUnit.java)
  values: KG, LB, CM, IN
- **SchemaConstant** (other class, sm-core-model/src/main/java/com/salesmanager/core/constants/SchemaConstant.java)
- **catalog.Catalog** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/catalog/Catalog.java) : SalesManagerEntity, Auditable — Allows grouping products and category Catalog - category 1 - category 2 - product 1 - product 2 - product 3 - product 4
  fields: id:Long, auditSection:AuditSection, entry:Set<CatalogCategoryEntry>, merchantStore:MerchantStore, visible:boolean, defaultCatalog:boolean, code:String, sortOrder:Integer
- **CatalogCategoryEntry** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/catalog/CatalogCategoryEntry.java) : SalesManagerEntity, Auditable
  fields: auditSection:AuditSection, id:Long, category:Category, catalog:Catalog, visible:boolean
- **category.Category** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/category/Category.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, descriptions:Set<CategoryDescription>, merchantStore:MerchantStore, parent:Category, categories:List<Category>, categoryImage:String, sortOrder:Integer, categoryStatus:boolean, visible:boolean, depth:Integer, lineage:String, featured:boolean, code:String
  methods: getDescription(): CategoryDescription
- **category.CategoryDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/category/CategoryDescription.java) : Description
  fields: category:Category, seUrl:String, categoryHighlight:String, metatagTitle:String, metatagKeywords:String, metatagDescription:String
- **marketplace.Catalog** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/marketplace/Catalog.java) : SalesManagerEntity, Auditable — A catalog is used to classify products of a given merchant to be displayed in a specific marketplace
  methods: getAuditSection(): AuditSection; setAuditSection(AuditSection); getId(): Long; setId(Long); getStore(): MerchantStore; setStore(MerchantStore); getCode(): String; setCode(String); getDescriptions(): List<CatalogDescription>; setDescriptions(List<CatalogDescription>)
- **CatalogDescription** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/marketplace/CatalogDescription.java) : Description
  methods: getCatalog(): Catalog; setCatalog(Catalog)
- **MarketPlace** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/marketplace/MarketPlace.java) : SalesManagerEntity, Auditable — A marketplace is the main grouping for the state of product presentation. MarketPlace belongs to a main MerchantStore A MerchantStore can have a single MarketPlace A MarketPlace allows to determine the main MerchantStore allowing determinat
  methods: getAuditSection(): AuditSection; setAuditSection(AuditSection); getId(): Long; setId(Long); getStore(): MerchantStore; setStore(MerchantStore); getCode(): String; setCode(String)
- **product.Product** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/Product.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, descriptions:Set<ProductDescription>, availabilities:Set<ProductAvailability>, attributes:Set<ProductAttribute>, images:Set<ProductImage>, relationships:Set<ProductRelationship>, merchantStore:MerchantStore, categories:Set<Category>, variants:Set<ProductVariant>, dateAvailable:Date, available:boolean, preOrder:boolean, manufacturer:Manufacturer, type:ProductType, taxClass:TaxClass, productVirtual:boolean, productShipeable:boolean, productIsFree:boolean, productLength:BigDecimal, productWidth:BigDecimal, productHeight:BigDecimal, productWeight:BigDecimal, productReviewAvg:BigDecimal, productReviewCount:Integer, productOrdered:Integer, sortOrder:Integer, sku:String, refSku:String, condition:ProductCondition, rentalStatus:RentalStatus, rentalDuration:Integer, rentalPeriod:Integer, owner:Customer
  methods: getProductDescription(): ProductDescription; getProductImage(): ProductImage
- **ProductCondition** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/ProductCondition.java)
  values: NEW, USED
- **ProductCriteria** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/ProductCriteria.java) : Criteria
  methods: getProductName(): String; setProductName(String); getCategoryIds(): List<Long>; setCategoryIds(List<Long>); getAvailabilities(): List<String>; setAvailabilities(List<String>); getAvailable(): Boolean; setAvailable(Boolean); setAttributeCriteria(List<AttributeCriteria>); getAttributeCriteria(): List<AttributeCriteria>; setProductIds(List<Long>); getProductIds(): List<Long>; setManufacturerId(Long); getManufacturerId(): Long; getStatus(): String; setStatus(String); getOwnerId(): Long; setOwnerId(Long); getOptionValueIds(): List<Long>; setOptionValueIds(List<Long>); getOrigin(): String; setOrigin(String); getOptionValueCodes(): List<String>; setOptionValueCodes(List<String>); getOption(): String; setOption(String); getSku(): String; setSku(String)
- **ProductDimensions** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/ProductDimensions.java)
  fields: length:BigDecimal, width:BigDecimal, height:BigDecimal, weight:BigDecimal
- **product.ProductList** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/ProductList.java) : EntityList
  methods: getProducts(): List<Product>; setProducts(List<Product>)
- **RentalStatus** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/RentalStatus.java)
  values: RENTED, AVAILABLE
- **AttributeCriteria** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/AttributeCriteria.java) : Serializable
  methods: setAttributeCode(String); getAttributeCode(): String; setAttributeValue(String); getAttributeValue(): String
- **Optionable** (entity interface, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/Optionable.java)
  fields: 
- **attribute.ProductAttribute** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductAttribute.java) : SalesManagerEntity, Optionable
  fields: id:Long, productAttributePrice:BigDecimal, productOptionSortOrder:Integer, productAttributeIsFree:boolean, productAttributeWeight:BigDecimal, attributeDefault:boolean, attributeRequired:boolean, attributeDisplayOnly:boolean, attributeDiscounted:boolean, productOption:ProductOption, productOptionValue:ProductOptionValue, attributePrice:String, attributeSortOrder:String, attributeAdditionalWeight:String, product:Product
- **ProductOption** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOption.java) : SalesManagerEntity
  fields: id:Long, productOptionSortOrder:Integer, productOptionType:String, descriptions:Set<ProductOptionDescription>, descriptionsList:List<ProductOptionDescription>, merchantStore:MerchantStore, readOnly:boolean, code:String
  methods: getDescriptionsSettoList(): List<ProductOptionDescription>
- **attribute.ProductOptionDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionDescription.java) : Description
  fields: productOption:ProductOption, productOptionComment:String
- **ProductOptionSet** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionSet.java) : SalesManagerEntity — Create a list of option and option value in order to accelerate and prepare product attribute creation
  fields: id:Long, code:String, option:ProductOption, values:List<ProductOptionValue>, productTypes:Set<ProductType>, store:MerchantStore, optionDisplayOnly:boolean
- **ProductOptionType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionType.java)
  values: Text, Radio, Select, Checkbox
- **attribute.ProductOptionValue** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionValue.java) : SalesManagerEntity
  fields: id:Long, productOptionValueSortOrder:Integer, productOptionValueImage:String, productOptionDisplayOnly:boolean, code:String, descriptions:Set<ProductOptionValueDescription>, image:MultipartFile, descriptionsList:List<ProductOptionValueDescription>, merchantStore:MerchantStore
  methods: getDescriptionsSettoList(): List<ProductOptionValueDescription>
- **attribute.ProductOptionValueDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionValueDescription.java) : Description
  fields: productOptionValue:ProductOptionValue
- **ProductAvailability** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/availability/ProductAvailability.java) : SalesManagerEntity, Auditable
  fields: auditSection:AuditSection, id:Long, product:Product, merchantStore:MerchantStore, productVariant:ProductVariant, sku:String, dimensions:ProductDimensions, productQuantity:Integer, productDateAvailable:Date, region:String, regionVariant:String, owner:String, productStatus:boolean, productIsAlwaysFreeShipping:boolean, available:Boolean, productQuantityOrderMin:Integer, productQuantityOrderMax:Integer, prices:Set<ProductPrice>
  methods: defaultPrice(): ProductPrice
- **description.ProductDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/description/ProductDescription.java) : Description
  fields: product:Product, productHighlight:String, productExternalDl:String, seUrl:String, metatagTitle:String, metatagKeywords:String, metatagDescription:String
- **DigitalProduct** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/file/DigitalProduct.java) : SalesManagerEntity — Representation of a digital product
  fields: id:Long, product:Product, productFileName:String
- **ProductImageSize** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/file/ProductImageSize.java)
  values: LARGE, SMALL
- **ProductImage** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/image/ProductImage.java) : SalesManagerEntity
  fields: id:Long, descriptions:List<ProductImageDescription>, productImage:String, defaultImage:boolean, imageType:int, productImageUrl:String, imageCrop:boolean, product:Product, sortOrder:Integer, image:InputStream
- **ProductImageDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/image/ProductImageDescription.java) : Description
  fields: productImage:ProductImage, altTag:String
- **ProductInventory** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/inventory/ProductInventory.java) : Serializable
  methods: getSku(): String; setSku(String); getQuantity(): long; setQuantity(long); getPrice(): FinalPrice; setPrice(FinalPrice)
- **manufacturer.Manufacturer** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/manufacturer/Manufacturer.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, descriptions:Set<ManufacturerDescription>, image:String, order:Integer, merchantStore:MerchantStore, code:String
- **manufacturer.ManufacturerDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/manufacturer/ManufacturerDescription.java) : Description
  fields: manufacturer:Manufacturer, url:String, urlClicked:Integer, dateLastClick:Date
- **FinalPrice** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/price/FinalPrice.java) : Serializable — Transient entity used to display different price information in the catalogue
  methods: getAdditionalPrices(): List<FinalPrice>; setAdditionalPrices(List<FinalPrice>); getOriginalPrice(): BigDecimal; setOriginalPrice(BigDecimal); getDiscountPercent(): int; setDiscountPercent(int); getDiscountEndDate(): Date; setDiscountEndDate(Date); isDiscounted(): boolean; setDiscounted(boolean); setDiscountedPrice(BigDecimal); getDiscountedPrice(): BigDecimal; setFinalPrice(BigDecimal); getFinalPrice(): BigDecimal; setDefaultPrice(boolean); isDefaultPrice(): boolean; setProductPrice(ProductPrice); getProductPrice(): ProductPrice; getStringPrice(): String; setStringPrice(String); getStringDiscountedPrice(): String; setStringDiscountedPrice(String)
- **price.ProductPrice** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/price/ProductPrice.java) : SalesManagerEntity
  fields: id:Long, descriptions:Set<ProductPriceDescription>, code:String, productPriceAmount:BigDecimal, productPriceType:ProductPriceType, defaultPrice:boolean, productPriceSpecialStartDate:Date, productPriceSpecialEndDate:Date, productPriceSpecialAmount:BigDecimal, productAvailability:ProductAvailability, productIdentifierId:Long
- **price.ProductPriceDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/price/ProductPriceDescription.java) : Description
  fields: productPrice:ProductPrice, priceAppender:String
- **ProductPriceType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/price/ProductPriceType.java)
  values: ONE_TIME, MONTHLY
- **ProductRelationship** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/relationship/ProductRelationship.java) : SalesManagerEntity, Serializable
  fields: id:Long, store:MerchantStore, product:Product, relatedProduct:Product, code:String, active:boolean
- **ProductRelationshipType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/relationship/ProductRelationshipType.java)
  values: FEATURED_ITEM, RELATED_ITEM, BUNDLED_ITEM
- **ProductReview** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/review/ProductReview.java) : SalesManagerEntity, Auditable
  fields: id:Long, audit:AuditSection, reviewRating:Double, reviewRead:Long, reviewDate:Date, status:Integer, customer:Customer, product:Product, descriptions:Set<ProductReviewDescription>
- **ProductReviewDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/review/ProductReviewDescription.java) : Description
  fields: productReview:ProductReview
- **ProductType** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/type/ProductType.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, descriptions:Set<ProductTypeDescription>, code:String, allowAddToCart:Boolean, visible:Boolean, merchantStore:MerchantStore
- **type.ProductTypeDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/type/ProductTypeDescription.java) : Description
  fields: productType:ProductType
- **variant.ProductVariant** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariant.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, dateAvailable:Date, available:boolean, defaultSelection:boolean, variation:ProductVariation, product:Product, code:String, sortOrder:Integer, variationValue:ProductVariation, sku:String, productVariantGroup:ProductVariantGroup, availabilities:Set<ProductAvailability>
- **variant.ProductVariantGroup** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantGroup.java) : SalesManagerEntity — Extra properties on a group of variants
  fields: id:Long, images:List<ProductVariantImage>, productVariants:Set<ProductVariant>, merchantStore:MerchantStore
- **ProductVariantImage** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantImage.java) : SalesManagerEntity
  fields: id:Long, productImage:String, defaultImage:boolean, productVariantGroup:ProductVariantGroup, descriptions:Set<ProductVariantImageDescription>
- **ProductVariantImageDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantImageDescription.java) : Description
  fields: productVariantImage:ProductVariantImage, product:Product, altTag:String
- **ProductVariation** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variation/ProductVariation.java) : SalesManagerEntity, Optionable, Auditable — Product configuration pre 3.0 Contains possible product variations color - red size - small
  fields: auditSection:AuditSection, id:Long, merchantStore:MerchantStore, productOption:ProductOption, productOptionValue:ProductOptionValue, code:String, sortOrder:Integer, variantDefault:boolean
- **common.Address** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/common/Address.java) : Serializable
  methods: setStateProvince(String); setCountry(String); getCity(): String; setCity(String); getPostalCode(): String; setPostalCode(String); getStateProvince(): String; getCountry(): String; setZone(String); getZone(): String
- **Billing** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/common/Billing.java)
  fields: lastName:String, firstName:String, company:String, address:String, city:String, postalCode:String, telephone:String, state:String, longitude:String, latitude:String, country:Country, zone:Zone
- **CredentialsReset** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/common/CredentialsReset.java)
  fields: credentialsRequest:String, credentialsRequestExpiry:Date
- **Criteria** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/common/Criteria.java)
  methods: getMaxCount(): int; setMaxCount(int); getStartIndex(): int; setStartIndex(int); getCode(): String; setCode(String); setOrderBy(CriteriaOrderBy); getOrderBy(): CriteriaOrderBy; getLanguage(): String; setLanguage(String); getUser(): String; setUser(String); getName(): String; setName(String); getCriteriaOrderByField(): String; setCriteriaOrderByField(String); getSearch(): String; setSearch(String); getStoreCode(): String; setStoreCode(String); getPageSize(): int; setPageSize(int); getStartPage(): int; setStartPage(int); isLegacyPagination(): boolean; setLegacyPagination(boolean); getStoreIds(): List<Integer>; setStoreIds(List<Integer>)
- **CriteriaOrderBy** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/common/CriteriaOrderBy.java)
  values: ASC, DESC
- **Delivery** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/common/Delivery.java)
  fields: lastName:String, firstName:String, company:String, address:String, city:String, postalCode:String, state:String, telephone:String, country:Country, zone:Zone, latitude:String, longitude:String
- **EntityList** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/common/EntityList.java) : Serializable
  methods: getTotalPages(): int; setTotalPages(int); getTotalCount(): long; setTotalCount(long)
- **GenericEntityList** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/common/GenericEntityList.java) : EntityList
  methods: getList(): List<T>; setList(List<T>)
- **UserContext** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/common/UserContext.java) : AutoCloseable
  methods: create(): UserContext; close(); getCurrentInstance(): UserContext; getIpAddress(): String; setIpAddress(String)
- **AuditListener** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/common/audit/AuditListener.java)
  methods: onSave(Object); onUpdate(Object)
- **AuditSection** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/common/audit/AuditSection.java) : Serializable
  fields: dateCreated:Date, dateModified:Date, modifiedBy:String
  methods: setModifiedBy(String)
- **Auditable** (other interface, sm-core-model/src/main/java/com/salesmanager/core/model/common/audit/Auditable.java)
  methods: getAuditSection(): AuditSection; setAuditSection(AuditSection)
- **Description** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/common/description/Description.java) : Auditable, Serializable
  methods: getAuditSection(): AuditSection; setAuditSection(AuditSection); getLanguage(): Language; setLanguage(Language); getName(): String; setName(String); getTitle(): String; setTitle(String); getDescription(): String; setDescription(String); getId(): Long; setId(Long)
- **content.Content** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/content/Content.java) : SalesManagerEntity, Serializable
  fields: id:Long, auditSection:AuditSection, descriptions:List<ContentDescription>, merchantStore:MerchantStore, code:String, visible:boolean, linkToMenu:boolean, contentPosition:ContentPosition, contentType:ContentType, sortOrder:Integer, productGroup:String
  methods: getDescription(): ContentDescription
- **content.ContentDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/content/ContentDescription.java) : Description, Serializable
  fields: content:Content, seUrl:String, metatagKeywords:String, metatagTitle:String, metatagDescription:String
- **content.ContentFile** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/content/ContentFile.java)
  methods: setMimeType(String); getMimeType(): String; setFileName(String); getFileName(): String
- **ContentPosition** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/content/ContentPosition.java)
  values: LEFT, RIGHT
- **ContentType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/content/ContentType.java)
  values: BOX, PAGE, SECTION
- **FileContentType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/content/FileContentType.java) — Enum defining type of static content. Currently following type of static content can be store and managed within Shopizer CMS system <pre> 1. Static content like JS, CSS file etc 2. Digital Data (audio,video) </pre> StaticContentType will b
  values: STATIC_FILE, IMAGE, LOGO, PRODUCT, PRODUCTLG, PROPERTY, VARIANT, MANUFACTURER, PRODUCT_DIGITAL, API_IMAGE, API_FILE
- **ImageContentFile** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/content/ImageContentFile.java) : InputContentFile, Serializable
- **InputContentFile** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/content/InputContentFile.java) : StaticContentFile, Serializable
  methods: getFile(): InputStream; setFile(InputStream); getPath(): String; setPath(String)
- **OutputContentFile** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/content/OutputContentFile.java) : StaticContentFile, Serializable — Data class responsible for carrying out static content data from Infispan cache to service layer.
  methods: getFile(): ByteArrayOutputStream; setFile(ByteArrayOutputStream)
- **StaticContentFile** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/content/StaticContentFile.java) : content.ContentFile
  methods: getFileContentType(): FileContentType; setFileContentType(FileContentType)
- **customer.Customer** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/Customer.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, attributes:Set<CustomerAttribute>, gender:CustomerGender, dateOfBirth:Date, emailAddress:String, nick:String, company:String, password:String, anonymous:boolean, customerReviewAvg:BigDecimal, customerReviewCount:Integer, provider:String, defaultLanguage:Language, reviews:List<ProductReview>, merchantStore:MerchantStore, delivery:Delivery, billing:Billing, groups:List<Group>, showCustomerStateList:String, showBillingStateList:String, showDeliveryStateList:String, credentialsResetRequest:CredentialsReset
- **CustomerCriteria** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/CustomerCriteria.java) : Criteria
  methods: getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String); getName(): String; setName(String); getEmail(): String; setEmail(String); getCountry(): String; setCountry(String)
- **CustomerGender** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/customer/CustomerGender.java)
  values: M, F
- **CustomerList** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/CustomerList.java) : EntityList
  methods: setCustomers(List<Customer>); getCustomers(): List<Customer>
- **attribute.CustomerAttribute** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerAttribute.java) : SalesManagerEntity
  fields: id:Long, customerOption:CustomerOption, customerOptionValue:CustomerOptionValue, textValue:String, customer:Customer
- **attribute.CustomerOption** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOption.java) : SalesManagerEntity
  fields: id:Long, sortOrder:Integer, customerOptionType:String, code:String, active:boolean, publicOption:boolean, descriptions:Set<CustomerOptionDescription>, descriptionsList:List<CustomerOptionDescription>, merchantStore:MerchantStore
  methods: getDescriptionsSettoList(): List<CustomerOptionDescription>
- **attribute.CustomerOptionDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionDescription.java) : Description
  fields: customerOption:CustomerOption, customerOptionComment:String
- **CustomerOptionSet** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionSet.java) : SalesManagerEntity
  fields: id:Long, customerOption:CustomerOption, customerOptionValue:CustomerOptionValue, sortOrder:Integer
- **CustomerOptionType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionType.java)
  values: Text, Radio, Select, Checkbox
- **attribute.CustomerOptionValue** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionValue.java) : SalesManagerEntity
  fields: id:Long, sortOrder:Integer, customerOptionValueImage:String, code:String, descriptions:Set<CustomerOptionValueDescription>, descriptionsList:List<CustomerOptionValueDescription>, merchantStore:MerchantStore
  methods: getDescriptionsSettoList(): List<CustomerOptionValueDescription>
- **attribute.CustomerOptionValueDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionValueDescription.java) : Description
  fields: customerOptionValue:CustomerOptionValue
- **AbstractUserConnection** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/AbstractUserConnection.java) : RemoteUser, Serializable
  fields: accessToken:String, displayName:String, expireTime:Long, imageUrl:String, profileUrl:String, userRank:int, refreshToken:String, secret:String
- **AbstractUserConnectionWithCompositeKey** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/AbstractUserConnectionWithCompositeKey.java) : AbstractUserConnection
  fields: primaryKey:UserConnectionPK
- **RemoteUser** (entity interface, sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/RemoteUser.java)
  fields: 
- **UserConnection** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnection.java) : AbstractUserConnectionWithCompositeKey
  fields: 
- **UserConnectionPK** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnectionPK.java) : Serializable — Identity key for storing spring social objects
  fields: userId:String, providerId:String, providerUserId:String
  methods: equals(Object): boolean; hashCode(): int
- **CustomerReview** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/review/CustomerReview.java) : SalesManagerEntity, Auditable
  fields: id:Long, audit:AuditSection, reviewRating:Double, reviewRead:Long, reviewDate:Date, status:Integer, customer:Customer, reviewedCustomer:Customer, descriptions:Set<CustomerReviewDescription>
- **CustomerReviewDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/customer/review/CustomerReviewDescription.java) : Description
  fields: customerReview:CustomerReview
- **SalesManagerEntity** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/generic/SalesManagerEntity.java) : Serializable, Comparable<E> — <p>Entité racine pour la persistence des objets via JPA.</p>
  methods: getId(): K — Retourne la valeur de l'identifiant unique.; setId(K) — Définit la valeur de l'identifiant unique.; isNew(): boolean — Indique si l'objet a déjà été persisté ou non; equals(Object): boolean; hashCode(): int; compareTo(E): int; toString(): String
- **MerchantStore** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/merchant/MerchantStore.java) : SalesManagerEntity, Auditable
  fields: id:Integer, auditSection:AuditSection, parent:MerchantStore, stores:Set<MerchantStore>, retailer:Boolean, storename:String, code:String, lineage:String, storephone:String, storeaddress:String, storecity:String, storepostalcode:String, country:Country, zone:Zone, storestateprovince:String, weightunitcode:String, seizeunitcode:String, inBusinessSince:Date, dateBusinessSince:String, defaultLanguage:Language, languages:List<Language>, useCache:boolean, storeTemplate:String, invoiceTemplate:String, domainName:String, continueshoppingurl:String, storeEmailAddress:String, storeLogo:String, currency:Currency, currencyFormatNational:boolean
- **MerchantStoreCriteria** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/merchant/MerchantStoreCriteria.java) : Criteria
  methods: isRetailers(): boolean; setRetailers(boolean); isStores(): boolean; setStores(boolean)
- **order.Order** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/Order.java) : SalesManagerEntity
  fields: id:Long, status:OrderStatus, lastModified:Date, customerId:Long, datePurchased:Date, orderDateFinished:Date, currencyValue:BigDecimal, total:BigDecimal, ipAddress:String, shoppingCartCode:String, channel:OrderChannel, orderType:OrderType, paymentType:PaymentType, paymentModuleCode:String, shippingModuleCode:String, customerAgreement:Boolean, confirmedAddress:Boolean, delivery:Delivery, billing:Billing, creditCard:CreditCard, currency:Currency, locale:Locale, merchant:MerchantStore, orderProducts:Set<OrderProduct>, orderTotal:Set<OrderTotal>, orderHistory:Set<OrderStatusHistory>, orderAttributes:Set<OrderAttribute>, customerEmailAddress:String
- **OrderChannel** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderChannel.java)
  values: ONLINE, API
- **OrderCriteria** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderCriteria.java) : Criteria
  methods: setPaymentMethod(String); getPaymentMethod(): String; setCustomerName(String); getCustomerName(): String; getCustomerId(): Long; setCustomerId(Long); getCustomerPhone(): String; setCustomerPhone(String); getStatus(): String; setStatus(String); getId(): Long; setId(Long); getEmail(): String; setEmail(String)
- **OrderList** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderList.java) : EntityList
  methods: setOrders(List<Order>); getOrders(): List<Order>
- **OrderSummary** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderSummary.java) : Serializable — This object is used as input object for many services such as order total calculation and tax calculation
  methods: setProducts(List<ShoppingCartItem>); getProducts(): List<ShoppingCartItem>; setShippingSummary(ShippingSummary); getShippingSummary(): ShippingSummary; getOrderSummaryType(): OrderSummaryType; setOrderSummaryType(OrderSummaryType); getPromoCode(): String; setPromoCode(String)
- **OrderSummaryType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderSummaryType.java)
  values: SHOPPINGCART, ORDERTOTAL
- **order.OrderTotal** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderTotal.java) : SalesManagerEntity — Order line items related to an order.
  fields: id:Long, orderTotalCode:String, title:String, text:String, value:BigDecimal, module:String, orderValueType:OrderValueType, orderTotalType:OrderTotalType, sortOrder:int, order:Order
- **OrderTotalItem** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderTotalItem.java) : Serializable
  methods: setItemPrice(BigDecimal); getItemPrice(): BigDecimal; setItemCode(String); getItemCode(): String
- **OrderTotalSummary** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderTotalSummary.java) : Serializable — Output object after total calculation
  methods: getSubTotal(): BigDecimal; setSubTotal(BigDecimal); getTotal(): BigDecimal; setTotal(BigDecimal); getTotals(): List<OrderTotal>; setTotals(List<OrderTotal>); getTaxTotal(): BigDecimal; setTaxTotal(BigDecimal)
- **OrderTotalType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderTotalType.java)
  values: SHIPPING, HANDLING, TAX, PRODUCT, SUBTOTAL, TOTAL, CREDIT, REFUND
- **OrderTotalVariation** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderTotalVariation.java) — Contains a list of negative OrderTotal variation that will be shown in the order summary
  methods: getVariations(): List<OrderTotal>; setVariations(List<OrderTotal>)
- **OrderType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderType.java)
  values: ORDER, BOOKING
- **OrderValueType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderValueType.java)
  values: ONE_TIME, MONTHLY
- **RebatesOrderTotalVariation** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/order/RebatesOrderTotalVariation.java) : OrderTotalVariation — Implementation of rebates calculated used in the ordertotal calculation engine
- **attributes.OrderAttribute** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/attributes/OrderAttribute.java) : SalesManagerEntity — Entity used for storing various attributes related to an Order
  fields: id:Long, key:String, value:String, order:Order
- **FileHistory** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/filehistory/FileHistory.java) : Serializable
  fields: id:Long, store:MerchantStore, fileId:Long, filesize:Integer, dateAdded:Date, dateDeleted:Date, accountedDate:Date, downloadCount:Integer
- **OrderAccount** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/orderaccount/OrderAccount.java) : SalesManagerEntity
  fields: id:Long, order:Order, orderAccountStartDate:Date, orderAccountEndDate:Date, orderAccountBillDay:Integer, orderAccountProducts:Set<OrderAccountProduct>
- **OrderAccountProduct** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/orderaccount/OrderAccountProduct.java) : Serializable
  fields: orderAccountProductId:Long, orderAccount:OrderAccount, orderProduct:OrderProduct, orderAccountProductStartDate:Date, orderAccountProductEndDate:Date, orderAccountProductEot:Date, orderAccountProductAccountedDate:Date, orderAccountProductLastStatusDate:Date, orderAccountProductLastTransactionStatus:Integer, orderAccountProductPaymentFrequencyType:Integer, orderAccountProductStatus:Integer
- **orderproduct.OrderProduct** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProduct.java) : SalesManagerEntity
  fields: id:Long, sku:String, productName:String, productQuantity:int, oneTimeCharge:BigDecimal, order:Order, orderAttributes:Set<OrderProductAttribute>, prices:Set<OrderProductPrice>, downloads:Set<OrderProductDownload>
- **OrderProductAttribute** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductAttribute.java) : Serializable
  fields: id:Long, productAttributePrice:BigDecimal, productAttributeIsFree:boolean, productAttributeWeight:java.math.BigDecimal, orderProduct:OrderProduct, productOptionId:Long, productOptionValueId:Long, productAttributeName:String, productAttributeValueName:String
- **OrderProductDownload** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductDownload.java) : SalesManagerEntity, Serializable
  fields: id:Long, orderProduct:OrderProduct, orderProductFilename:String, maxdays:Integer, downloadCount:Integer
- **OrderProductPrice** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductPrice.java) : Serializable
  fields: id:Long, orderProduct:OrderProduct, productPriceCode:String, productPrice:BigDecimal, productPriceSpecial:BigDecimal, productPriceSpecialStartDate:Date, productPriceSpecialEndDate:Date, defaultPrice:Boolean, productPriceName:String
- **OrderStatus** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/order/orderstatus/OrderStatus.java)
  values: ORDERED, PROCESSED, DELIVERED, REFUNDED, CANCELED
- **orderstatus.OrderStatusHistory** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/orderstatus/OrderStatusHistory.java) : Serializable
  fields: id:Long, order:Order, status:OrderStatus, dateAdded:Date, customerNotified:java.lang.Integer, comments:String
- **CreditCard** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/order/payment/CreditCard.java)
  fields: cardType:CreditCardType, ccOwner:String, ccNumber:String, ccExpires:String, ccCvv:String
- **BasicPayment** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/payments/BasicPayment.java) : Payment — When the user performs a payment using money order or cheque
- **CreditCardPayment** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/payments/CreditCardPayment.java) : Payment — When the user performs a payment using a credit card
  methods: getCreditCardNumber(): String; setCreditCardNumber(String); getCredidCardValidationNumber(): String; setCredidCardValidationNumber(String); getExpirationMonth(): String; setExpirationMonth(String); getExpirationYear(): String; setExpirationYear(String); getCardOwner(): String; setCardOwner(String); getCreditCard(): CreditCardType; setCreditCard(CreditCardType)
- **CreditCardType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/payments/CreditCardType.java)
  values: AMEX, VISA, MASTERCARD, DINERS, DISCOVERY
- **Payment** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/payments/Payment.java)
  methods: setPaymentType(PaymentType); getPaymentType(): PaymentType; setTransactionType(TransactionType); getTransactionType(): TransactionType; setModuleName(String); getModuleName(): String; getCurrency(): Currency; setCurrency(Currency); getPaymentMetaData(): Map<String,String>; setPaymentMetaData(Map<String,String>); getAmount(): BigDecimal; setAmount(BigDecimal)
- **PaymentMethod** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/payments/PaymentMethod.java) : Serializable — Object to be used in store front with meta data and configuration informations required to display to the end user
  methods: getPaymentType(): PaymentType; setPaymentType(PaymentType); getPaymentMethodCode(): String; setPaymentMethodCode(String); isDefaultSelected(): boolean; setDefaultSelected(boolean); getModule(): IntegrationModule; setModule(IntegrationModule); getInformations(): IntegrationConfiguration; setInformations(IntegrationConfiguration)
- **PaymentType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/payments/PaymentType.java)
  values: CREDITCARD, FREE, COD, MONEYORDER, PAYPAL, INVOICE, DIRECTBANK, PAYMENTPLAN, ACCOUNTCREDIT
- **PaypalPayment** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/payments/PaypalPayment.java) : Payment — When the user performs a payment using paypal
  methods: setPayerId(String); getPayerId(): String; setPaymentToken(String); getPaymentToken(): String
- **Transaction** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/payments/Transaction.java) : SalesManagerEntity, Auditable, Serializable, JSONAware
  fields: id:Long, auditSection:AuditSection, order:Order, amount:BigDecimal, transactionDate:Date, transactionType:TransactionType, paymentType:PaymentType, details:String, transactionDetails:Map<String,String>
  methods: toJSONString(): String
- **TransactionType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/payments/TransactionType.java)
  values: INIT, AUTHORIZE, CAPTURE, AUTHORIZECAPTURE, REFUND, OK
- **Country** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/country/Country.java) : SalesManagerEntity
  fields: id:Integer, descriptions:Set<CountryDescription>, zones:Set<Zone>, geoZone:GeoZone, supported:boolean, isoCode:String, name:String
- **CountryDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/country/CountryDescription.java) : Description
  fields: country:Country
- **Currency** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/currency/Currency.java) : SalesManagerEntity, Serializable
  fields: id:Long, currency:java.util.Currency, supported:Boolean, code:String, name:String
  methods: getCode(): String
- **GeoZone** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/geozone/GeoZone.java) : SalesManagerEntity
  fields: id:Long, descriptions:List<GeoZoneDescription>, countries:List<Country>, name:String, code:String
- **GeoZoneDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/geozone/GeoZoneDescription.java) : Description
  fields: geoZone:GeoZone
- **Language** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/language/Language.java) : SalesManagerEntity, Auditable
  fields: id:Integer, auditSection:AuditSection, code:String, sortOrder:Integer, storesDefaultLanguage:List<MerchantStore>, stores:List<MerchantStore>
  methods: equals(Object): boolean
- **Zone** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/zone/Zone.java) : SalesManagerEntity
  fields: id:Long, descriptions:List<ZoneDescription>, country:Country, name:String, code:String
- **ZoneDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/reference/zone/ZoneDescription.java) : Description
  fields: zone:Zone
- **Secrets** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/security/Secrets.java) : Serializable
  methods: getUserName(): String; setUserName(String); getPassword(): String; setPassword(String)
- **Package** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/Package.java) : Serializable
  methods: getTreshold(): int; setTreshold(int); getCode(): String; setCode(String); getBoxWidth(): double; setBoxWidth(double); getBoxHeight(): double; setBoxHeight(double); getBoxLength(): double; setBoxLength(double); getBoxWeight(): double; setBoxWeight(double); getMaxWeight(): double; setMaxWeight(double); isDefaultPackaging(): boolean; setDefaultPackaging(boolean); getShipPackageType(): ShippingPackageType; setShipPackageType(ShippingPackageType)
- **PackageDetails** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/PackageDetails.java)
  methods: getItemName(): String; setItemName(String); getShippingWeight(): double; setShippingWeight(double); getShippingMaxWeight(): double; setShippingMaxWeight(double); getShippingLength(): double; setShippingLength(double); getShippingHeight(): double; setShippingHeight(double); getShippingWidth(): double; setShippingWidth(double); getShippingQuantity(): int; setShippingQuantity(int); getTreshold(): int; setTreshold(int); getCode(): String; setCode(String); getType(): String; setType(String)
- **Quote** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/Quote.java) : SalesManagerEntity — Shipping quote received from external shipping quote module or calculated internally
  fields: id:Long, orderId:Long, customerId:Long, cartId:Long, module:String, optionName:String, optionCode:String, optionDeliveryDate:Date, optionShippingDate:Date, quoteDate:Date, estimatedNumberOfDays:Integer, price:BigDecimal, handling:BigDecimal, freeShipping:boolean, ipAddress:String, delivery:Delivery
- **ShippingBasisType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingBasisType.java)
  values: BILLING, SHIPPING
- **shipping.ShippingConfiguration** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingConfiguration.java) : JSONAware — Object saved in the database maintaining various shipping options
  methods: getShipType(): String; getShipBaseType(): String; getShipOptionPriceType(): String; setShippingOptionPriceType(ShippingOptionPriceType); getShippingOptionPriceType(): ShippingOptionPriceType; setShippingBasisType(ShippingBasisType); getShippingBasisType(): ShippingBasisType; setShippingType(ShippingType); getShippingType(): ShippingType; getShippingPackageType(): ShippingPackageType; setShippingPackageType(ShippingPackageType); getShipPackageType(): String; setShipType(String) — JSON bindding *; setShipOptionPriceType(String); setShipBaseType(String); setShipPackageType(String); setShipDescription(String); setShipFreeType(String); toJSONString(): String; getBoxWidth(): int; setBoxWidth(int); getBoxHeight(): int; setBoxHeight(int); getBoxLength(): int; setBoxLength(int); getBoxWeight(): double; setBoxWeight(double); getMaxWeight(): double; setMaxWeight(double); isFreeShippingEnabled(): boolean; setFreeShippingEnabled(boolean); getOrderTotalFreeShipping(): BigDecimal; setOrderTotalFreeShipping(BigDecimal); setHandlingFees(BigDecimal); getHandlingFees(): BigDecimal; setTaxOnShipping(boolean); isTaxOnShipping(): boolean; getShipDescription(): String; setShippingDescription(ShippingDescription); getShippingDescription(): ShippingDescription; setFreeShippingType(ShippingType); getFreeShippingType(): ShippingType; getShipFreeType(): String; setOrderTotalFreeShippingText(String); getOrderTotalFreeShippingText(): String; setHandlingFeesText(String); getHandlingFeesText(): String; getPackages(): List<Package>; setPackages(List<Package>)
- **ShippingDescription** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingDescription.java)
  values: SHORT_DESCRIPTION, LONG_DESCRIPTION
- **ShippingMetaData** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingMetaData.java) — Describes how shipping is configured for a given store
  methods: getModules(): List<String>; setModules(List<String>); getPreProcessors(): List<String>; setPreProcessors(List<String>); getPostProcessors(): List<String>; setPostProcessors(List<String>); getShipToCountry(): List<Country>; setShipToCountry(List<Country>); isUseDistanceModule(): boolean; setUseDistanceModule(boolean); isUseAddressAutoComplete(): boolean; setUseAddressAutoComplete(boolean)
- **ShippingOption** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingOption.java) : Serializable
  methods: getOptionPrice(): BigDecimal; setOptionPrice(BigDecimal); setOptionCode(String); getOptionCode(): String; setOptionName(String); getOptionName(): String; setOptionPriceText(String); getOptionPriceText(): String; setOptionId(String); getOptionId(): String; setOptionDeliveryDate(String); getOptionDeliveryDate(): String; setOptionShippingDate(String); getOptionShippingDate(): String; setDescription(String); getDescription(): String; setEstimatedNumberOfDays(String); getEstimatedNumberOfDays(): String; getShippingModuleCode(): String; setShippingModuleCode(String); getNote(): String; setNote(String); getShippingQuoteOptionId(): Long; setShippingQuoteOptionId(Long)
- **ShippingOptionPriceType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingOptionPriceType.java)
  values: LEAST, HIGHEST, ALL
- **ShippingOrigin** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingOrigin.java) : SalesManagerEntity
  fields: id:Long, active:boolean, merchantStore:MerchantStore, address:String, city:String, postalCode:String, state:String, country:Country, zone:Zone
- **ShippingPackageType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingPackageType.java)
  values: ITEM, BOX
- **ShippingProduct** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingProduct.java)
  methods: setQuantity(int); getQuantity(): int; setProduct(Product); getProduct(): Product; getFinalPrice(): FinalPrice; setFinalPrice(FinalPrice)
- **ShippingQuote** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingQuote.java) : Serializable
  methods: setShippingOptions(List<ShippingOption>); getShippingOptions(): List<ShippingOption>; setShippingModuleCode(String); getShippingModuleCode(): String; setShippingReturnCode(String); getShippingReturnCode(): String; setFreeShipping(boolean); isFreeShipping(): boolean; setFreeShippingAmount(BigDecimal); getFreeShippingAmount(): BigDecimal; setHandlingFees(BigDecimal); getHandlingFees(): BigDecimal; setApplyTaxOnShipping(boolean); isApplyTaxOnShipping(): boolean; setSelectedShippingOption(ShippingOption); getSelectedShippingOption(): ShippingOption; getQuoteError(): String; setQuoteError(String); getQuoteInformations(): Map<String,Object>; setQuoteInformations(Map<String,Object>); getCurrentShippingModule(): IntegrationModule; setCurrentShippingModule(IntegrationModule); getWarnings(): List<String>; setWarnings(List<String>); getDeliveryAddress(): Delivery; setDeliveryAddress(Delivery)
- **ShippingSummary** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingSummary.java) : Serializable — Contains shipping fees according to user selections
  methods: getShipping(): BigDecimal; setShipping(BigDecimal); getHandling(): BigDecimal; setHandling(BigDecimal); getShippingModule(): String; setShippingModule(String); getShippingOption(): String; setShippingOption(String); isFreeShipping(): boolean; setFreeShipping(boolean); isTaxOnShipping(): boolean; setTaxOnShipping(boolean); getDeliveryAddress(): Delivery; setDeliveryAddress(Delivery); getShippingOptionCode(): String; setShippingOptionCode(String); isShippingQuote(): boolean; setShippingQuote(boolean)
- **ShippingType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingType.java)
  values: NATIONAL, INTERNATIONAL
- **shoppingcart.ShoppingCart** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCart.java) : SalesManagerEntity, Auditable — <p>Shopping cart is responsible for storing and carrying shopping cart information.Shopping Cart consists of {@link ShoppingCartItem} which represents individual lines items associated with the shopping cart</p>
  fields: auditSection:AuditSection, id:Long, shoppingCartCode:String, lineItems:Set<ShoppingCartItem>, merchantStore:MerchantStore, customerId:Long, orderId:Long, ipAddress:String, promoCode:String, promoAdded:Date, obsolete:boolean
- **ShoppingCartAttributeItem** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCartAttributeItem.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, productAttributeId:Long, productAttribute:ProductAttribute, shoppingCartItem:ShoppingCartItem
- **shoppingcart.ShoppingCartItem** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCartItem.java) : SalesManagerEntity, Auditable, Serializable
  fields: id:Long, shoppingCart:ShoppingCart, quantity:Integer, auditSection:AuditSection, productId:Long, sku:String, productVirtual:boolean, attributes:Set<ShoppingCartAttributeItem>, variant:Long, itemPrice:BigDecimal, subTotal:BigDecimal, finalPrice:FinalPrice, product:Product, obsolete:boolean
  methods: addAttributes(ShoppingCartAttributeItem); removeAttributes(ShoppingCartAttributeItem); removeAllAttributes()
- **CustomIntegrationConfiguration** (other interface, sm-core-model/src/main/java/com/salesmanager/core/model/system/CustomIntegrationConfiguration.java) : JSONAware — Used as a marker interface to commit additional integration module information to the database
- **Environment** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/system/Environment.java)
  values: TEST, PRODUCTION
- **IntegrationConfiguration** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/system/IntegrationConfiguration.java) : JSONAware — Object used to contain the integration information with an external gateway Uses simple JSON to encode the object in JSON by implementing JSONAware and uses jackson JSON decode to parse JSON String to an Object
  methods: getModuleCode(): String; setModuleCode(String); isActive(): boolean; setActive(boolean); getIntegrationKeys(): Map<String, String>; setIntegrationKeys(Map<String, String>); toJSONString(): String; setEnvironment(String); getEnvironment(): String; getIntegrationOptions(): Map<String, List<String>>; setIntegrationOptions(Map<String, List<String>>); isDefaultSelected(): boolean; setDefaultSelected(boolean)
- **IntegrationModule** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/system/IntegrationModule.java) : SalesManagerEntity, Auditable, Serializable
  fields: id:Long, module:String, code:String, regions:String, configuration:String, configDetails:String, type:String, image:String, customModule:boolean, regionsSet:Set<String>, binaryImage:String, moduleConfigs:Map<String, ModuleConfig>, details:Map<String, String>, configurable:String, auditSection:AuditSection
- **MerchantConfig** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/system/MerchantConfig.java) : Serializable, JSONAware
  methods: toJSONString(): String; setDisplayCustomerSection(boolean); isDisplayCustomerSection(): boolean; setDisplayContactUs(boolean); isDisplayContactUs(): boolean; isDisplayStoreAddress(): boolean; setDisplayStoreAddress(boolean); setUseDefaultSearchConfig(Map<String,Boolean>); getUseDefaultSearchConfig(): Map<String,Boolean>; setDefaultSearchConfigPath(Map<String,String>); getDefaultSearchConfigPath(): Map<String,String>; setDisplayAddToCartOnFeaturedItems(boolean); isDisplayAddToCartOnFeaturedItems(): boolean; isDisplayCustomerAgreement(): boolean; setDisplayCustomerAgreement(boolean); isAllowPurchaseItems(): boolean; setAllowPurchaseItems(boolean); isDisplaySearchBox(): boolean; setDisplaySearchBox(boolean); isTestMode(): boolean; setTestMode(boolean); isDebugMode(): boolean; setDebugMode(boolean); isDisplayPagesMenu(): boolean; setDisplayPagesMenu(boolean)
- **MerchantConfiguration** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/system/MerchantConfiguration.java) : SalesManagerEntity, Auditable, Serializable — Merchant configuration information
  fields: id:Long, merchantStore:MerchantStore, auditSection:AuditSection, key:String, active:Boolean, value:String, merchantConfigurationType:MerchantConfigurationType
- **MerchantConfigurationType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/system/MerchantConfigurationType.java)
  values: INTEGRATION, SHOP, CONFIG, SOCIAL
- **MerchantLog** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/system/MerchantLog.java) : SalesManagerEntity, Serializable
  fields: id:Long, store:MerchantStore, module:String, log:String
- **system.Module** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/system/Module.java)
  values: PAYMENT, SHIPPING
- **ModuleConfig** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/system/ModuleConfig.java)
  methods: getScheme(): String; setScheme(String); getHost(): String; setHost(String); getPort(): String; setPort(String); getUri(): String; setUri(String); setEnv(String); getEnv(): String; getConfig1(): String; setConfig1(String); getConfig2(): String; setConfig2(String)
- **SystemConfiguration** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/system/SystemConfiguration.java) : SalesManagerEntity, Auditable, Serializable — Global system configuration information
  fields: id:Long, key:String, value:String, auditSection:AuditSection
- **SystemNotification** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/system/SystemNotification.java) : SalesManagerEntity, Auditable, Serializable
  fields: id:Long, key:String, value:String, merchantStore:MerchantStore, user:User, startDate:Date, endDate:Date, auditSection:AuditSection
- **Credentials** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/system/credentials/Credentials.java)
  methods: getUserName(): String; setUserName(String); getPassword(): String; setPassword(String)
- **DbCredentials** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/system/credentials/DbCredentials.java) : Credentials
- **optin.CustomerOptin** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/system/optin/CustomerOptin.java) : SalesManagerEntity, Serializable — Optin defines optin campaigns for the system.
  fields: id:Long, optinDate:Date, optin:Optin, merchantStore:MerchantStore, firstName:String, lastName:String, email:String, value:String
- **optin.Optin** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/system/optin/Optin.java) : SalesManagerEntity, Serializable — Optin defines optin campaigns for the system.
  fields: id:Long, startDate:Date, endDate:Date, optinType:OptinType, merchant:MerchantStore, code:String, description:String
- **OptinType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/system/optin/OptinType.java)
  values: NEWSLETTER, PROMOTIONS
- **TaxBasisCalculation** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/tax/TaxBasisCalculation.java)
  values: STOREADDRESS, SHIPPINGADDRESS, BILLINGADDRESS
- **TaxConfiguration** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/tax/TaxConfiguration.java) : JSONAware — Set of various tax configuration settings saved in MerchantConfiguration
  methods: toJSONString(): String; setTaxBasisCalculation(TaxBasisCalculation); getTaxBasisCalculation(): TaxBasisCalculation; setCollectTaxIfDifferentProvinceOfStoreCountry(boolean); isCollectTaxIfDifferentProvinceOfStoreCountry(): boolean; setCollectTaxIfDifferentCountryOfStoreCountry(boolean); isCollectTaxIfDifferentCountryOfStoreCountry(): boolean
- **TaxItem** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/tax/TaxItem.java) : OrderTotalItem
  methods: setLabel(String); getLabel(): String; setTaxRate(TaxRate); getTaxRate(): TaxRate
- **TaxClass** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxclass/TaxClass.java) : SalesManagerEntity
  fields: id:Long, code:String, title:String, products:List<Product>, merchantStore:MerchantStore, taxRates:List<TaxRate>
- **TaxRate** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxrate/TaxRate.java) : SalesManagerEntity, Auditable
  fields: id:Long, auditSection:AuditSection, taxPriority:Integer, taxRate:BigDecimal, code:String, piggyback:boolean, taxClass:TaxClass, merchantStore:MerchantStore, descriptions:List<TaxRateDescription>, country:Country, zone:Zone, stateProvince:String, parent:TaxRate, taxRates:List<TaxRate>, rateText:String
- **taxrate.TaxRateDescription** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxrate/TaxRateDescription.java) : Description
  fields: taxRate:TaxRate
- **Group** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/user/Group.java) : SalesManagerEntity, Auditable
  fields: id:Integer, groupType:GroupType, groupName:String, permissions:Set<Permission>, auditSection:AuditSection
- **GroupType** (other enum, sm-core-model/src/main/java/com/salesmanager/core/model/user/GroupType.java)
  values: ADMIN, CUSTOMER
- **Permission** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/user/Permission.java) : SalesManagerEntity, Auditable
  fields: id:Integer, permissionName:String, groups:List<Group>, auditSection:AuditSection
- **PermissionCriteria** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/user/PermissionCriteria.java) : Criteria
  methods: getAvailabilities(): List<String>; setAvailabilities(List<String>); getAvailable(): Boolean; setAvailable(Boolean); getPermissionName(): String; setPermissionName(String); getGroupIds(): Set<Integer>; setGroupIds(Set<Integer>)
- **PermissionList** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/user/PermissionList.java) : Serializable
  methods: getTotalCount(): int; setTotalCount(int); getPermissions(): List<Permission>; setPermissions(List<Permission>)
- **user.User** (entity class, sm-core-model/src/main/java/com/salesmanager/core/model/user/User.java) : SalesManagerEntity, Auditable — User management
  fields: id:Long, adminName:String, groups:List<Group>, adminEmail:String, adminPassword:String, merchantStore:MerchantStore, firstName:String, active:boolean, lastName:String, defaultLanguage:Language, question1:String, question2:String, question3:String, answer1:String, answer2:String, answer3:String, auditSection:AuditSection, lastAccess:Date, loginTime:Date, credentialsResetRequest:CredentialsReset
- **UserCriteria** (other class, sm-core-model/src/main/java/com/salesmanager/core/model/user/UserCriteria.java) : Criteria
  methods: getAdminEmail(): String; setAdminEmail(String); isActive(): boolean; setActive(boolean); getAdminName(): String; setAdminName(String)
- **modules.Module** (other interface, sm-core-modules/src/main/java/com/salesmanager/core/modules/Module.java) — Root interface for all modules
  methods: getName(): String; setName(String); getCode(): String; setCode(String)
- **constants.Constants** (other class, sm-core-modules/src/main/java/com/salesmanager/core/modules/constants/Constants.java)
- **integration.IntegrationException** (other class, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/IntegrationException.java) : ServiceException
  methods: getErrorCode(): int; setErrorCode(int); setErrorFields(List<String>); getErrorFields(): List<String>
- **PaymentModule** (other interface, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/payment/model/PaymentModule.java)
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); initTransaction(MerchantStore, Customer, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction — Returns token-value related to the initialization of the transaction This method is invoked for paypal express checkout; authorize(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; capture(MerchantStore, Customer, Order, Transaction, IntegrationConfiguration, IntegrationModule): Transaction; authorizeAndCapture(MerchantStore, Customer, List<ShoppingCartItem>, BigDecimal, Payment, IntegrationConfiguration, IntegrationModule): Transaction; refund(boolean, MerchantStore, Transaction, Order, BigDecimal, IntegrationConfiguration, IntegrationModule): Transaction
- **CustomShippingQuoteItem** (other class, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/shipping/model/CustomShippingQuoteItem.java)
  methods: setPriceText(String); getPriceText(): String; setPrice(BigDecimal); getPrice(): BigDecimal
- **CustomShippingQuoteWeightItem** (other class, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/shipping/model/CustomShippingQuoteWeightItem.java) : CustomShippingQuoteItem, JSONAware
  methods: getPriceText(): String; setPriceText(String); setMaximumWeight(int); getMaximumWeight(): int; toJSONString(): String
- **CustomShippingQuotesConfiguration** (other class, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/shipping/model/CustomShippingQuotesConfiguration.java) : IntegrationConfiguration, CustomIntegrationConfiguration, Serializable
  methods: toJSONString(): String; getModuleCode(): String; setModuleCode(String); setRegions(List<CustomShippingQuotesRegion>); getRegions(): List<CustomShippingQuotesRegion>
- **CustomShippingQuotesRegion** (other class, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/shipping/model/CustomShippingQuotesRegion.java) : JSONAware
  methods: setQuoteItems(List<CustomShippingQuoteWeightItem>); getQuoteItems(): List<CustomShippingQuoteWeightItem>; setCountries(List<String>); getCountries(): List<String>; setCustomRegionName(String); getCustomRegionName(): String; toJSONString(): String
- **Packaging** (other interface, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/shipping/model/Packaging.java)
  methods: getBoxPackagesDetails(List<ShippingProduct>, MerchantStore): List<PackageDetails>; getItemPackagesDetails(List<ShippingProduct>, MerchantStore): List<PackageDetails>
- **ShippingQuoteModule** (other interface, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/shipping/model/ShippingQuoteModule.java)
  methods: validateModuleConfiguration(IntegrationConfiguration, MerchantStore); getCustomModuleConfiguration(MerchantStore): CustomIntegrationConfiguration; getShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, Locale): List<ShippingOption>
- **ShippingQuotePrePostProcessModule** (other interface, sm-core-modules/src/main/java/com/salesmanager/core/modules/integration/shipping/model/ShippingQuotePrePostProcessModule.java) — Invoked before or after quote processing
  methods: getModuleCode(): String; prePostProcessShippingQuotes(ShippingQuote, List<PackageDetails>, BigDecimal, Delivery, ShippingOrigin, MerchantStore, IntegrationConfiguration, IntegrationModule, ShippingConfiguration, List<IntegrationModule>, Locale)
- **OrderTotalPostProcessorModule** (component interface, sm-core-modules/src/main/java/com/salesmanager/core/modules/order/total/OrderTotalPostProcessorModule.java) : modules.Module — Calculates order total based on specific modules implementation
  methods: caculateProductPiceVariation(OrderSummary, ShoppingCartItem, Product, Customer, MerchantStore): OrderTotal — Uses the OrderSummary and external tools for applying if necessary variations on the OrderTotal calculation.
- **Encryption** (other interface, sm-core-modules/src/main/java/com/salesmanager/core/modules/utils/Encryption.java) — Can be used to encrypt block or information that has to be maintained secret
  methods: encrypt(String): String — Encrypts a string value; decrypt(String): String — Decrypts a string value
- **GeoLocation** (other interface, sm-core-modules/src/main/java/com/salesmanager/core/modules/utils/GeoLocation.java)
  methods: getAddress(String): Address
- **CloneUtils** (other class, sm-core-model/src/main/java/com/salesmanager/core/utils/CloneUtils.java)
  methods: clone(Date): Date
- **AbstractAuthenticatinSuccessHandler** (other class, sm-shop/src/main/java/com/salesmanager/shop/admin/security/AbstractAuthenticatinSuccessHandler.java) : SavedRequestAwareAuthenticationSuccessHandler
  methods: onAuthenticationSuccess(HttpServletRequest, HttpServletResponse, Authentication)
- **SecurityDataAccessException** (other class, sm-shop/src/main/java/com/salesmanager/shop/admin/security/SecurityDataAccessException.java) : DataAccessException
- **UserAuthenticationSuccessHandler** (other class, sm-shop/src/main/java/com/salesmanager/shop/admin/security/UserAuthenticationSuccessHandler.java) : AbstractAuthenticatinSuccessHandler
  methods: setRedirectStrategy(RedirectStrategy)
- **UserServicesImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/admin/security/UserServicesImpl.java) : WebUserServices
  methods: loadUserByUsername(String): UserDetails; createDefaultAdmin()
- **WebUserServices** (service interface, sm-shop/src/main/java/com/salesmanager/shop/admin/security/WebUserServices.java) : UserDetailsService
  methods: createDefaultAdmin()
- **ShopApplication** (other class, sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java)
  methods: main(String[])
- **AsyncConfig** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/AsyncConfig.java) : AsyncConfigurer
  methods: getAsyncExecutor(): Executor; getAsyncUncaughtExceptionHandler(): AsyncUncaughtExceptionHandler
- **DocumentationConfiguration** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/DocumentationConfiguration.java)
  methods: api(): Docket — http://localhost:8080/swagger-ui.html#/ http://localhost:8080/v2/api-docs
- **LanguageArgumentResolver** (component class, sm-shop/src/main/java/com/salesmanager/shop/application/config/LanguageArgumentResolver.java) : HandlerMethodArgumentResolver
  methods: supportsParameter(MethodParameter): boolean; resolveArgument(MethodParameter, ModelAndViewContainer, NativeWebRequest, WebDataBinderFactory): Object
- **LocationImageConfig** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/LocationImageConfig.java)
  config: config.cms.contentUrl, config.cms.method, config.cms.static.path
  methods: img(): ImageFilePath
- **MerchantStoreArgumentResolver** (component class, sm-shop/src/main/java/com/salesmanager/shop/application/config/MerchantStoreArgumentResolver.java) : HandlerMethodArgumentResolver
  methods: supportsParameter(MethodParameter): boolean; resolveArgument(MethodParameter, ModelAndViewContainer, NativeWebRequest, WebDataBinderFactory): Object
- **MethodSecurityConfig** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/MethodSecurityConfig.java) : GlobalMethodSecurityConfiguration
- **MultipleEntryPointsSecurityConfig** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/MultipleEntryPointsSecurityConfig.java) — Main entry point for security - admin - customer - auth - private - services
  methods: authenticationTokenFilter(): AuthenticationTokenFilter; credentialsService(): CredentialsService; passwordEncoder(): PasswordEncoder; userAuthenticationSuccessHandler(): UserAuthenticationSuccessHandler; servicesAuthenticationSuccessHandler(): ServicesAuthenticationSuccessHandler; customerFacade(): CustomerFacade
- **MultipleEntryPointsSecurityConfig.CustomeApiConfigurationAdapter** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/MultipleEntryPointsSecurityConfig.java) : WebSecurityConfigurerAdapter — customer api
  methods: authenticationManagerBean(): AuthenticationManager; configure(AuthenticationManagerBuilder); authenticationProvider(): AuthenticationProvider; apiCustomerAuthenticationEntryPoint(): AuthenticationEntryPoint
- **MultipleEntryPointsSecurityConfig.CustomerConfigurationAdapter** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/MultipleEntryPointsSecurityConfig.java) : WebSecurityConfigurerAdapter — shop / customer
  methods: authenticationManagerBean(): AuthenticationManager; configure(WebSecurity); configure(AuthenticationManagerBuilder); shopAuthenticationEntryPoint(): AuthenticationEntryPoint
- **MultipleEntryPointsSecurityConfig.ServicesApiConfigurationAdapter** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/MultipleEntryPointsSecurityConfig.java) : WebSecurityConfigurerAdapter — services api v0
  methods: configure(AuthenticationManagerBuilder); servicesAuthenticationEntryPoint(): AuthenticationEntryPoint
- **MultipleEntryPointsSecurityConfig.UserApiConfigurationAdapter** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/MultipleEntryPointsSecurityConfig.java) : WebSecurityConfigurerAdapter — api - private
  methods: authenticationManagerBean(): AuthenticationManager; configure(AuthenticationManagerBuilder); configure(WebSecurity); authenticationProvider(): AuthenticationProvider; apiAdminAuthenticationEntryPoint(): AuthenticationEntryPoint
- **ShopApplicationConfiguration** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/ShopApplicationConfiguration.java) : WebMvcConfigurer
  methods: applicationReadyCode(); croseSiteFilter(): FilterRegistrationBean<XssFilter>; configureMessageConverters(List<HttpMessageConverter<?>>); addViewControllers(ViewControllerRegistry); addInterceptors(InterceptorRegistry); byteArrayHttpMessageConverter(): ByteArrayHttpMessageConverter; localeChangeInterceptor(): LocaleChangeInterceptor; corsFilter(): CorsFilter; localeResolver(): SessionLocaleResolver; messageSource(): ReloadableResourceBundleMessageSource; messages(): LabelUtils
- **ShopServletContextListener** (other class, sm-shop/src/main/java/com/salesmanager/shop/application/config/ShopServletContextListener.java) : ServletContextListener
  methods: contextInitialized(ServletContextEvent); contextDestroyed(ServletContextEvent)
- **ShopizerPropertiesConfig** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/ShopizerPropertiesConfig.java)
  methods: mapper(): PropertiesFactoryBean
- **WebConfig** (config class, sm-shop/src/main/java/com/salesmanager/shop/application/config/WebConfig.java) : WebMvcConfigurer
  methods: addArgumentResolvers(List<HandlerMethodArgumentResolver>)
- **ApplicationConstants** (other class, sm-shop/src/main/java/com/salesmanager/shop/constants/ApplicationConstants.java)
- **constants.Constants** (other class, sm-shop/src/main/java/com/salesmanager/shop/constants/Constants.java)
- **EmailConstants** (other class, sm-shop/src/main/java/com/salesmanager/shop/constants/EmailConstants.java)
- **FilesController** (controller class, sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java) : AbstractController
  methods: downloadFile(String, String, String, HttpServletRequest, HttpServletResponse): byte[] — Serves static files (css, js ...) the repository is a single node by merchant; downloadProduct(String, String, String, HttpServletRequest, HttpServletResponse): byte[] — Requires admin with roles admin, superadmin or product
- **ImagesController** (controller class, sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java) — When handling images and files from the application server
  methods: init(); printImage(String, String, String, String): byte[] — Logo, content image; printImage(String, String, String, String, String): byte[] — For product images; printImage(String, String, String, String, String, HttpServletRequest): byte[] — Exclusive method for dealing with product images; printImage(String, String, String, String, HttpServletRequest): byte[] — Exclusive method for dealing with product images
- **CorsFilter** (other class, sm-shop/src/main/java/com/salesmanager/shop/filter/CorsFilter.java) : HandlerInterceptorAdapter
  methods: preHandle(HttpServletRequest, HttpServletResponse, Object): boolean — Allows public web services to work from remote hosts
- **XssFilter** (component class, sm-shop/src/main/java/com/salesmanager/shop/filter/XssFilter.java) : Filter
  methods: init(FilterConfig); doFilter(ServletRequest, ServletResponse, FilterChain); destroy()
- **XssHttpServletRequestWrapper** (other class, sm-shop/src/main/java/com/salesmanager/shop/filter/XssHttpServletRequestWrapper.java) : HttpServletRequestWrapper — Cross Site Scripting filter enforcing html encoding of request parameters
  methods: getHeader(String): String; getParameterValues(String): String[]; getParameter(String): String
- **InitData** (other interface, sm-shop/src/main/java/com/salesmanager/shop/init/data/InitData.java)
  methods: initInitialData()
- **InitializationLoader** (component class, sm-shop/src/main/java/com/salesmanager/shop/init/data/InitializationLoader.java)
  config: db.init.data
  methods: init()
- **Mapper** (component interface, sm-shop/src/main/java/com/salesmanager/shop/mapper/Mapper.java)
  methods: convert(S, MerchantStore, Language): T; merge(S, T, MerchantStore, Language): T
- **ReadableShoppingCartMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/cart/ReadableShoppingCartMapper.java) : Mapper
  methods: convert(ShoppingCart, MerchantStore, Language): ReadableShoppingCart; merge(ShoppingCart, ReadableShoppingCart, MerchantStore, Language): ReadableShoppingCart
- **PersistableCatalogCategoryEntryMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableCatalogCategoryEntryMapper.java) : Mapper
  methods: convert(PersistableCatalogCategoryEntry, MerchantStore, Language): CatalogCategoryEntry; merge(PersistableCatalogCategoryEntry, CatalogCategoryEntry, MerchantStore, Language): CatalogCategoryEntry
- **PersistableCatalogMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableCatalogMapper.java) : Mapper
  methods: convert(PersistableCatalog, MerchantStore, Language): Catalog; merge(PersistableCatalog, Catalog, MerchantStore, Language): Catalog
- **PersistableProductAttributeMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableProductAttributeMapper.java) : Mapper
  methods: convert(PersistableProductAttribute, MerchantStore, Language): ProductAttribute; merge(PersistableProductAttribute, ProductAttribute, MerchantStore, Language): ProductAttribute
- **PersistableProductOptionMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableProductOptionMapper.java) : Mapper
  methods: convert(PersistableProductOptionEntity, MerchantStore, Language): ProductOption; merge(PersistableProductOptionEntity, ProductOption, MerchantStore, Language): ProductOption
- **PersistableProductOptionSetMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableProductOptionSetMapper.java) : Mapper
  methods: convert(PersistableProductOptionSet, MerchantStore, Language): ProductOptionSet; merge(PersistableProductOptionSet, ProductOptionSet, MerchantStore, Language): ProductOptionSet
- **PersistableProductOptionValueMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableProductOptionValueMapper.java) : Mapper
  methods: merge(PersistableProductOptionValue, ProductOptionValue, MerchantStore, Language): ProductOptionValue; convert(PersistableProductOptionValue, MerchantStore, Language): ProductOptionValue
- **PersistableProductTypeMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableProductTypeMapper.java) : Mapper
  methods: convert(PersistableProductType, MerchantStore, Language): ProductType; merge(PersistableProductType, ProductType, MerchantStore, Language): ProductType
- **PersistableProductVariationMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/PersistableProductVariationMapper.java) : Mapper
  methods: convert(PersistableProductVariation, MerchantStore, Language): ProductVariation; merge(PersistableProductVariation, ProductVariation, MerchantStore, Language): ProductVariation
- **ReadableCatalogCategoryEntryMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableCatalogCategoryEntryMapper.java) : Mapper
  methods: convert(CatalogCategoryEntry, MerchantStore, Language): ReadableCatalogCategoryEntry; merge(CatalogCategoryEntry, ReadableCatalogCategoryEntry, MerchantStore, Language): ReadableCatalogCategoryEntry
- **ReadableCatalogMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableCatalogMapper.java) : Mapper
  methods: convert(Catalog, MerchantStore, Language): ReadableCatalog; merge(Catalog, ReadableCatalog, MerchantStore, Language): ReadableCatalog
- **ReadableCategoryMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableCategoryMapper.java) : Mapper
  methods: convert(Category, MerchantStore, Language): ReadableCategory; merge(Category, ReadableCategory, MerchantStore, Language): ReadableCategory
- **ReadableManufacturerMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableManufacturerMapper.java) : Mapper
  methods: convert(Manufacturer, MerchantStore, Language): ReadableManufacturer; merge(Manufacturer, ReadableManufacturer, MerchantStore, Language): ReadableManufacturer
- **ReadableMinimalProductMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableMinimalProductMapper.java) : Mapper
  methods: convert(Product, MerchantStore, Language): ReadableMinimalProduct; merge(Product, ReadableMinimalProduct, MerchantStore, Language): ReadableMinimalProduct
- **ReadableProductAttributeMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableProductAttributeMapper.java) : Mapper
  methods: convert(ProductAttribute, MerchantStore, Language): ReadableProductAttributeEntity; merge(ProductAttribute, ReadableProductAttributeEntity, MerchantStore, Language): ReadableProductAttributeEntity
- **ReadableProductImageMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableProductImageMapper.java) : Mapper
  methods: convert(ProductImage, MerchantStore, Language): ReadableImage; merge(ProductImage, ReadableImage, MerchantStore, Language): ReadableImage
- **ReadableProductOptionMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableProductOptionMapper.java) : Mapper
  methods: convert(ProductOption, MerchantStore, Language): ReadableProductOptionEntity; merge(ProductOption, ReadableProductOptionEntity, MerchantStore, Language): ReadableProductOptionEntity
- **ReadableProductOptionSetMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableProductOptionSetMapper.java) : Mapper
  methods: convert(ProductOptionSet, MerchantStore, Language): ReadableProductOptionSet; merge(ProductOptionSet, ReadableProductOptionSet, MerchantStore, Language): ReadableProductOptionSet
- **ReadableProductOptionValueMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableProductOptionValueMapper.java) : Mapper
  methods: merge(ProductOptionValue, ReadableProductOptionValue, MerchantStore, Language): ReadableProductOptionValue; convert(ProductOptionValue, MerchantStore, Language): ReadableProductOptionValue
- **ReadableProductTypeMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableProductTypeMapper.java) : Mapper
  methods: convert(ProductType, MerchantStore, Language): ReadableProductType; merge(ProductType, ReadableProductType, MerchantStore, Language): ReadableProductType
- **ReadableProductVariationMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableProductVariationMapper.java) : Mapper
  methods: convert(ProductVariation, MerchantStore, Language): ReadableProductVariation; merge(ProductVariation, ReadableProductVariation, MerchantStore, Language): ReadableProductVariation
- **PersistableProductAvailabilityMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductAvailabilityMapper.java) : Mapper
  methods: convert(PersistableProductInventory, MerchantStore, Language): ProductAvailability; merge(PersistableProductInventory, ProductAvailability, MerchantStore, Language): ProductAvailability
- **PersistableProductDefinitionMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductDefinitionMapper.java) : Mapper
  methods: convert(PersistableProductDefinition, MerchantStore, Language): Product; merge(PersistableProductDefinition, Product, MerchantStore, Language): Product
- **PersistableProductMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductMapper.java) : Mapper — Transforms a fully configured PersistableProduct to a Product with inventory and Variants if any
  methods: convert(PersistableProduct, MerchantStore, Language): Product; merge(PersistableProduct, Product, MerchantStore, Language): Product
- **PersistableProductVariantGroupMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductVariantGroupMapper.java) : Mapper
  methods: convert(PersistableProductVariantGroup, MerchantStore, Language): ProductVariantGroup; merge(PersistableProductVariantGroup, ProductVariantGroup, MerchantStore, Language): ProductVariantGroup
- **PersistableProductVariantMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductVariantMapper.java) : Mapper
  methods: convert(PersistableProductVariant, MerchantStore, Language): ProductVariant; merge(PersistableProductVariant, ProductVariant, MerchantStore, Language): ProductVariant
- **ReadableProductDefinitionMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/ReadableProductDefinitionMapper.java) : Mapper
  methods: convert(Product, MerchantStore, Language): ReadableProductDefinition; merge(Product, ReadableProductDefinition, MerchantStore, Language): ReadableProductDefinition
- **ReadableProductMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/ReadableProductMapper.java) : Mapper — Works for product v2 model
  methods: convert(Product, MerchantStore, Language): ReadableProduct; merge(Product, ReadableProduct, MerchantStore, Language): ReadableProduct
- **ReadableProductVariantGroupMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/ReadableProductVariantGroupMapper.java) : Mapper
  methods: convert(ProductVariantGroup, MerchantStore, Language): ReadableProductVariantGroup; merge(ProductVariantGroup, ReadableProductVariantGroup, MerchantStore, Language): ReadableProductVariantGroup
- **ReadableProductVariantMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/ReadableProductVariantMapper.java) : Mapper
  methods: convert(ProductVariant, MerchantStore, Language): ReadableProductVariant; merge(ProductVariant, ReadableProductVariant, MerchantStore, Language): ReadableProductVariant
- **ReadableCustomerMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/customer/ReadableCustomerMapper.java) : Mapper
  methods: convert(Customer, MerchantStore, Language): ReadableCustomer; merge(Customer, ReadableCustomer, MerchantStore, Language): ReadableCustomer
- **PersistableInventoryMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/inventory/PersistableInventoryMapper.java) : Mapper
  methods: convert(PersistableInventory, MerchantStore, Language): ProductAvailability; merge(PersistableInventory, ProductAvailability, MerchantStore, Language): ProductAvailability
- **PersistableProductPriceMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/inventory/PersistableProductPriceMapper.java) : Mapper
  methods: convert(PersistableProductPrice, MerchantStore, Language): ProductPrice; merge(PersistableProductPrice, ProductPrice, MerchantStore, Language): ProductPrice
- **ReadableInventoryMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/inventory/ReadableInventoryMapper.java) : Mapper
  methods: convert(ProductAvailability, MerchantStore, Language): ReadableInventory; merge(ProductAvailability, ReadableInventory, MerchantStore, Language): ReadableInventory
- **PersistableOptinMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/optin/PersistableOptinMapper.java) : Mapper
  methods: convert(PersistableOptin, MerchantStore, Language): Optin; merge(PersistableOptin, Optin, MerchantStore, Language): Optin
- **ReadableOptinMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/optin/ReadableOptinMapper.java) : Mapper
  methods: convert(Optin, MerchantStore, Language): ReadableOptin; merge(Optin, ReadableOptin, MerchantStore, Language): ReadableOptin
- **ReadableOrderProductMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/order/ReadableOrderProductMapper.java) : Mapper
  methods: convert(OrderProduct, MerchantStore, Language): ReadableOrderProduct; merge(OrderProduct, ReadableOrderProduct, MerchantStore, Language): ReadableOrderProduct
- **ReadableOrderTotalMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/order/ReadableOrderTotalMapper.java) : Mapper
  methods: convert(OrderTotal, MerchantStore, Language): ReadableOrderTotal; merge(OrderTotal, ReadableOrderTotal, MerchantStore, Language): ReadableOrderTotal
- **PersistableTaxClassMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/tax/PersistableTaxClassMapper.java) : Mapper
  methods: convert(PersistableTaxClass, MerchantStore, Language): TaxClass; merge(PersistableTaxClass, TaxClass, MerchantStore, Language): TaxClass
- **PersistableTaxRateMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/tax/PersistableTaxRateMapper.java) : Mapper
  methods: convert(PersistableTaxRate, MerchantStore, Language): TaxRate; merge(PersistableTaxRate, TaxRate, MerchantStore, Language): TaxRate
- **ReadableTaxClassMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/tax/ReadableTaxClassMapper.java) : Mapper
  methods: convert(TaxClass, MerchantStore, Language): ReadableTaxClass; merge(TaxClass, ReadableTaxClass, MerchantStore, Language): ReadableTaxClass
- **ReadableTaxRateMapper** (component class, sm-shop/src/main/java/com/salesmanager/shop/mapper/tax/ReadableTaxRateMapper.java) : Mapper
  methods: convert(TaxRate, MerchantStore, Language): ReadableTaxRate; merge(TaxRate, ReadableTaxRate, MerchantStore, Language): ReadableTaxRate
- **NamedEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/NamedEntity.java) : ShopEntity, Serializable
  methods: getName(): String; setName(String); getDescription(): String; setDescription(String); getFriendlyUrl(): String; setFriendlyUrl(String); getKeyWords(): String; setKeyWords(String); getHighlights(): String; setHighlights(String); getMetaDescription(): String; setMetaDescription(String); getTitle(): String; setTitle(String)
- **catalog.ProductList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/ProductList.java) : Serializable
  methods: setProducts(List<ReadableProduct>); getProducts(): List<ReadableProduct>; getProductCount(): int; setProductCount(int); getMinPrice(): BigDecimal; setMinPrice(BigDecimal); getMaxPrice(): BigDecimal; setMaxPrice(BigDecimal)
- **SearchProductList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/SearchProductList.java) : catalog.ProductList — Object representing the results of a search query
  methods: getCategoryFacets(): List<ReadableCategory>; setCategoryFacets(List<ReadableCategory>)
- **SearchProductRequest** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/SearchProductRequest.java) : Serializable — Search product request
  methods: getQuery(): String; setQuery(String); getStart(): int; setStart(int); getCount(): int; setCount(int)
- **CatalogEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/CatalogEntity.java) : Entity, Serializable
  methods: isVisible(): boolean; setVisible(boolean); isDefaultCatalog(): boolean; setDefaultCatalog(boolean); getCode(): String; setCode(String)
- **CatalogEntryEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/CatalogEntryEntity.java) : Entity
  methods: getCatalog(): String; setCatalog(String); isVisible(): boolean; setVisible(boolean)
- **PersistableCatalog** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/PersistableCatalog.java) : CatalogEntity
- **PersistableCatalogCategoryEntry** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/PersistableCatalogCategoryEntry.java) : CatalogEntryEntity
  methods: getProductCode(): String; setProductCode(String); getCategoryCode(): String; setCategoryCode(String)
- **ReadableCatalog** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/ReadableCatalog.java) : ReadableCatalogName
  methods: getStore(): ReadableMerchantStore; setStore(ReadableMerchantStore); getCategory(): List<ReadableCategory>; setCategory(List<ReadableCategory>)
- **ReadableCatalogCategoryEntry** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/ReadableCatalogCategoryEntry.java) : CatalogEntryEntity
  methods: getCreationDate(): String; setCreationDate(String); getCategory(): ReadableCategory; setCategory(ReadableCategory)
- **ReadableCatalogList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/ReadableCatalogList.java) : ReadableList
  methods: getCatalogs(): List<ReadableCatalog>; setCatalogs(List<ReadableCatalog>)
- **ReadableCatalogName** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/ReadableCatalogName.java) : CatalogEntity
  methods: getCreationDate(): String; setCreationDate(String)
- **category.Category** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/Category.java) : Entity, Serializable
  methods: getCode(): String; setCode(String)
- **category.CategoryDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/CategoryDescription.java) : NamedEntity, Serializable
- **CategoryEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/CategoryEntity.java) : category.Category, Serializable
  methods: getSortOrder(): int; setSortOrder(int); isVisible(): boolean; setVisible(boolean); getLineage(): String; setLineage(String); getDepth(): int; setDepth(int); getParent(): Category; setParent(Category); isFeatured(): boolean; setFeatured(boolean)
- **PersistableCategory** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/PersistableCategory.java) : CategoryEntity, Serializable
  methods: getDescriptions(): List<CategoryDescription>; setDescriptions(List<CategoryDescription>); getChildren(): List<PersistableCategory>; setChildren(List<PersistableCategory>)
- **ReadableCategory** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/ReadableCategory.java) : CategoryEntity
  methods: setDescription(CategoryDescription); getDescription(): CategoryDescription; getProductCount(): int; setProductCount(int); getChildren(): List<ReadableCategory>; setChildren(List<ReadableCategory>); getStore(): String; setStore(String)
- **ReadableCategoryFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/ReadableCategoryFull.java) : ReadableCategory
  methods: getDescriptions(): List<CategoryDescription>; setDescriptions(List<CategoryDescription>)
- **ReadableCategoryList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/ReadableCategoryList.java) : ReadableList
  methods: getCategories(): List<ReadableCategory>; setCategories(List<ReadableCategory>)
- **ReadableCategoryName** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/ReadableCategoryName.java) : CategoryEntity
  methods: getName(): String; setName(String)
- **manufacturer.Manufacturer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/manufacturer/Manufacturer.java) : Entity, Serializable
  methods: getCode(): String; setCode(String)
- **manufacturer.ManufacturerDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/manufacturer/ManufacturerDescription.java) : NamedEntity, Serializable
- **ManufacturerEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/manufacturer/ManufacturerEntity.java) : manufacturer.Manufacturer, Serializable
  methods: setOrder(int); getOrder(): int
- **PersistableManufacturer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/manufacturer/PersistableManufacturer.java) : ManufacturerEntity, Serializable
  methods: setDescriptions(List<ManufacturerDescription>); getDescriptions(): List<ManufacturerDescription>
- **ReadableManufacturer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/manufacturer/ReadableManufacturer.java) : ManufacturerEntity, Serializable
  methods: setDescription(ManufacturerDescription); getDescription(): ManufacturerDescription
- **ReadableManufacturerFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/manufacturer/ReadableManufacturerFull.java) : ReadableManufacturer
  methods: getDescriptions(): List<ManufacturerDescription>; setDescriptions(List<ManufacturerDescription>)
- **ReadableManufacturerList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/manufacturer/ReadableManufacturerList.java) : ReadableList
  methods: getManufacturers(): List<ReadableManufacturer>; setManufacturers(List<ReadableManufacturer>)
- **LightPersistableProduct** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/LightPersistableProduct.java) : Serializable — Lightweight version of Persistable product
  methods: getPrice(): String; setPrice(String); getQuantity(): int; setQuantity(int); isAvailable(): boolean; setAvailable(boolean); isProductShipeable(): boolean; setProductShipeable(Boolean)
- **PersistableImage** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/PersistableImage.java) : Entity
  methods: setBytes(byte[]); getBytes(): byte[]; setContentType(String); getContentType(): String; getImageUrl(): String; setImageUrl(String); getImageType(): int; setImageType(int); isDefaultImage(): boolean; setDefaultImage(boolean); getName(): String; setName(String); getPath(): String; setPath(String); getFiles(): MultipartFile[]; setFiles(MultipartFile[])
- **PersistableProductPrice** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/PersistableProductPrice.java) : ProductPriceEntity
  methods: getDescriptions(): List<ProductPriceDescription>; setDescriptions(List<ProductPriceDescription>); getProductAvailabilityId(): Long; setProductAvailabilityId(Long); getSku(): String; setSku(String)
- **PersistableProductReview** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/PersistableProductReview.java) : ProductReviewEntity, Serializable
  methods: getCustomerId(): Long; setCustomerId(Long)
- **product.Product** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/Product.java) : Entity, Serializable
  methods: isProductShipeable(): boolean; setProductShipeable(boolean); isAvailable(): boolean; setAvailable(boolean); getSortOrder(): int; setSortOrder(int); getDateAvailable(): String; setDateAvailable(String); getCreationDate(): String; setCreationDate(String); isVisible(): boolean; setVisible(boolean)
- **product.ProductDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ProductDescription.java) : NamedEntity
- **product.ProductPrice** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ProductPrice.java) : Entity
- **product.ProductPriceDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ProductPriceDescription.java) : NamedEntity
  methods: getPriceAppender(): String; setPriceAppender(String)
- **ProductPriceEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ProductPriceEntity.java) : product.ProductPrice, Serializable — A product entity is used by services API to populate or retrieve a Product price entity
  methods: isDiscounted(): boolean; setDiscounted(boolean); getDiscountStartDate(): String; setDiscountStartDate(String); getDiscountEndDate(): String; setDiscountEndDate(String); isDefaultPrice(): boolean; setDefaultPrice(boolean); getDiscountedPrice(): BigDecimal; setDiscountedPrice(BigDecimal); getCode(): String; setCode(String); getPrice(): BigDecimal; setPrice(BigDecimal)
- **ProductPriceRequest** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ProductPriceRequest.java) : Serializable
  methods: getOptions(): List<ProductAttribute>; setOptions(List<ProductAttribute>); getSku(): String; setSku(String)
- **ProductReviewEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ProductReviewEntity.java) : ShopEntity, Serializable
  methods: getDescription(): String; setDescription(String); getProductId(): Long; setProductId(Long); getRating(): Double; setRating(Double); getDate(): String; setDate(String)
- **product.ReadableImage** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableImage.java) : Entity, Serializable
  methods: setImageName(String); getImageName(): String; setImageUrl(String); getImageUrl(): String; getImageType(): int; setImageType(int); getExternalUrl(): String; setExternalUrl(String); getVideoUrl(): String; setVideoUrl(String); isDefaultImage(): boolean; setDefaultImage(boolean); getOrder(): int; setOrder(int)
- **ReadableMinimalProduct** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableMinimalProduct.java) : ProductEntity, Serializable
  methods: getDescription(): ReadableDescription; setDescription(ReadableDescription); getProductPrice(): ReadableProductPrice; setProductPrice(ReadableProductPrice); getFinalPrice(): String; setFinalPrice(String); getOriginalPrice(): String; setOriginalPrice(String); getImage(): ReadableImage; setImage(ReadableImage); getImages(): List<ReadableImage>; setImages(List<ReadableImage>)
- **ReadableProduct** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableProduct.java) : ProductEntity, Serializable
  methods: getDescription(): ProductDescription; setDescription(ProductDescription); getFinalPrice(): String; setFinalPrice(String); getOriginalPrice(): String; setOriginalPrice(String); isDiscounted(): boolean; setDiscounted(boolean); setImages(List<ReadableImage>); getImages(): List<ReadableImage>; setImage(ReadableImage); getImage(): ReadableImage; setAttributes(List<ReadableProductAttribute>); getAttributes(): List<ReadableProductAttribute>; setManufacturer(ReadableManufacturer); getManufacturer(): ReadableManufacturer; isCanBePurchased(): boolean; setCanBePurchased(boolean); getOwner(): RentalOwner; setOwner(RentalOwner); getCategories(): List<ReadableCategory>; setCategories(List<ReadableCategory>); getOptions(): List<ReadableProductOption>; setOptions(List<ReadableProductOption>); getType(): ReadableProductType; setType(ReadableProductType); getProductPrice(): ReadableProductPrice; setProductPrice(ReadableProductPrice); getProperties(): List<ReadableProductProperty>; setProperties(List<ReadableProductProperty>); getVariants(): List<ReadableProductVariant>; setVariants(List<ReadableProductVariant>)
- **ReadableProductFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableProductFull.java) : ReadableProduct
  methods: getDescriptions(): List<ProductDescription>; setDescriptions(List<ProductDescription>)
- **ReadableProductList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableProductList.java) : ReadableList
  methods: setProducts(List<ReadableProduct>); getProducts(): List<ReadableProduct>
- **ReadableProductName** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableProductName.java) : ProductEntity
  methods: getName(): String; setName(String)
- **ReadableProductPrice** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableProductPrice.java) : Entity, Serializable
  methods: getOriginalPrice(): String; setOriginalPrice(String); getFinalPrice(): String; setFinalPrice(String); isDiscounted(): boolean; setDiscounted(boolean); getDescription(): ProductPriceDescription; setDescription(ProductPriceDescription); isDefaultPrice(): boolean; setDefaultPrice(boolean)
- **ReadableProductPriceFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableProductPriceFull.java) : ReadableProductPrice
  methods: getDescriptions(): List<ProductPriceDescription>; setDescriptions(List<ProductPriceDescription>)
- **ReadableProductReview** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableProductReview.java) : ProductReviewEntity, Serializable
  methods: getCustomer(): ReadableCustomer; setCustomer(ReadableCustomer)
- **RelatedProduct** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/RelatedProduct.java) : product.Product, Serializable
  methods: setRelationShipType(String); getRelationShipType(): String
- **RentalOwner** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/RentalOwner.java) : Entity — RENTAL customer
  methods: getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String); getAddress(): Address; setAddress(Address); getEmailAddress(): String; setEmailAddress(String)
- **PersistableProductAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/PersistableProductAttribute.java) : ProductAttributeEntity, Serializable
  methods: setOption(ProductPropertyOption); getOption(): ProductPropertyOption; getProductAttributeWeight(): BigDecimal; setProductAttributeWeight(BigDecimal); getProductAttributePrice(): BigDecimal; setProductAttributePrice(BigDecimal); getProductId(): Long; setProductId(Long); getOptionValue(): PersistableProductOptionValue; setOptionValue(PersistableProductOptionValue)
- **PersistableProductOption** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/PersistableProductOption.java) : ProductOptionEntity, Serializable
  methods: setDescriptions(List<ProductOptionDescription>); getDescriptions(): List<ProductOptionDescription>
- **PersistableProductOptionValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/PersistableProductOptionValue.java) : ProductOptionValueEntity, Serializable
  methods: setDescriptions(List<ProductOptionValueDescription>); getDescriptions(): List<ProductOptionValueDescription>
- **attribute.ProductAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ProductAttribute.java) : Entity, Serializable
- **ProductAttributeValueDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ProductAttributeValueDescription.java) : NamedEntity, Serializable
- **attribute.ProductOptionDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ProductOptionDescription.java) : NamedEntity, Serializable
- **ProductOptionEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ProductOptionEntity.java) : ProductPropertyOption, Serializable
  methods: setOrder(int); getOrder(): int; setType(String); getType(): String
- **attribute.ProductOptionValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ProductOptionValue.java) : Entity, Serializable
  methods: getCode(): String; setCode(String); isDefaultValue(): boolean; setDefaultValue(boolean); getSortOrder(): int; setSortOrder(int); getImage(): String; setImage(String); getName(): String; setName(String)
- **attribute.ProductOptionValueDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ProductOptionValueDescription.java) : NamedEntity, Serializable
- **ProductPropertyOption** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ProductPropertyOption.java) : Entity, Serializable
  methods: getCode(): String; setCode(String); getType(): String; setType(String); isReadOnly(): boolean; setReadOnly(boolean)
- **ReadableProductAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableProductAttribute.java) : ProductAttributeEntity, Serializable
  methods: getName(): String; setName(String); getLang(): String; setLang(String); getAttributeValues(): List<ReadableProductAttributeValue>; setAttributeValues(List<ReadableProductAttributeValue>); getCode(): String; setCode(String); getType(): String; setType(String)
- **ReadableProductAttributeValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableProductAttributeValue.java) : attribute.ProductOptionValue
  methods: getName(): String; setName(String); getLang(): String; setLang(String); getDescription(): String; setDescription(String)
- **ReadableProductOption** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableProductOption.java) : ProductPropertyOption
  methods: getName(): String; setName(String); getLang(): String; setLang(String); getOptionValues(): List<ReadableProductOptionValue>; setOptionValues(List<ReadableProductOptionValue>); isVariant(): boolean; setVariant(boolean)
- **attribute.ReadableProductOptionValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableProductOptionValue.java) : attribute.ProductOptionValue
  methods: getPrice(): String; setPrice(String); getImage(): String; setImage(String); getDescription(): String; setDescription(String)
- **ReadableProductProperty** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableProductProperty.java) : ProductPropertyOption
  methods: getProperty(): ReadableProductOption; setProperty(ReadableProductOption); getPropertyValue(): ReadableProductPropertyValue; setPropertyValue(ReadableProductPropertyValue)
- **ReadableProductPropertyValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableProductPropertyValue.java) : attribute.ProductOptionValue
  methods: getValues(): List<ProductOptionValueDescription>; setValues(List<ProductOptionValueDescription>)
- **attribute.ReadableProductVariant** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableProductVariant.java) : Entity, Serializable
  methods: getOptions(): List<ReadableProductVariantValue>; setOptions(List<ReadableProductVariantValue>); getName(): String; setName(String); getCode(): String; setCode(String)
- **ReadableProductVariantValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableProductVariantValue.java) : Serializable
  methods: getValue(): Long; setValue(Long); getOption(): Long; setOption(Long); getName(): String; setName(String); getDescription(): String; setDescription(String); getCode(): String; setCode(String); hashCode(): int; equals(Object): boolean; getOrder(): int; setOrder(int)
- **ReadableSelectedProductVariant** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ReadableSelectedProductVariant.java) : Serializable — Input object used when selecting an item option
  methods: getOptions(): List<ReadableProductVariantValue>; setOptions(List<ReadableProductVariantValue>)
- **PersistableProductOptionEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/PersistableProductOptionEntity.java) : ProductOptionEntity
  methods: getDescriptions(): List<ProductOptionDescription>; setDescriptions(List<ProductOptionDescription>)
- **PersistableProductOptionValueEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/PersistableProductOptionValueEntity.java) : ProductOptionValueEntity
  methods: getDescriptions(): List<ProductOptionValueDescription>; setDescriptions(List<ProductOptionValueDescription>)
- **ProductAttributeEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ProductAttributeEntity.java) : attribute.ProductAttribute, Serializable
  methods: setSortOrder(int); getSortOrder(): int; setAttributeDefault(boolean); isAttributeDefault(): boolean; isAttributeDisplayOnly(): boolean; setAttributeDisplayOnly(boolean)
- **ProductOptionValueEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ProductOptionValueEntity.java) : attribute.ProductOptionValue, Serializable
  methods: setOrder(int); getOrder(): int
- **ReadableProductAttributeEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ReadableProductAttributeEntity.java) : ProductAttributeEntity
  methods: getProductAttributeWeight(): String; setProductAttributeWeight(String); getProductAttributePrice(): String; setProductAttributePrice(String); getOption(): ReadableProductOptionEntity; setOption(ReadableProductOptionEntity); getOptionValue(): ReadableProductOptionValue; setOptionValue(ReadableProductOptionValue); getProductAttributeUnformattedPrice(): String; setProductAttributeUnformattedPrice(String)
- **ReadableProductAttributeList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ReadableProductAttributeList.java) : ReadableList
  methods: getAttributes(): List<ReadableProductAttributeEntity>; setAttributes(List<ReadableProductAttributeEntity>)
- **ReadableProductOptionEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ReadableProductOptionEntity.java) : ProductOptionEntity
  methods: getDescription(): ProductOptionDescription; setDescription(ProductOptionDescription)
- **ReadableProductOptionFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ReadableProductOptionFull.java) : ReadableProductOptionEntity
  methods: getDescriptions(): List<ProductOptionDescription>; setDescriptions(List<ProductOptionDescription>)
- **ReadableProductOptionList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ReadableProductOptionList.java) : ReadableList
  methods: getOptions(): List<ReadableProductOptionEntity>; setOptions(List<ReadableProductOptionEntity>)
- **api.ReadableProductOptionValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ReadableProductOptionValue.java) : ProductOptionValueEntity
  methods: getDescription(): ProductOptionValueDescription; setDescription(ProductOptionValueDescription); getPrice(): String; setPrice(String)
- **ReadableProductOptionValueFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ReadableProductOptionValueFull.java) : api.ReadableProductOptionValue
  methods: getDescriptions(): List<ProductOptionValueDescription>; setDescriptions(List<ProductOptionValueDescription>)
- **ReadableProductOptionValueList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/ReadableProductOptionValueList.java) : ReadableList
  methods: getOptionValues(): List<ReadableProductOptionValue>; setOptionValues(List<ReadableProductOptionValue>)
- **PersistableProductOptionSet** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/optionset/PersistableProductOptionSet.java) : ProductOptionSetEntity
  methods: getOptionValues(): List<Long>; setOptionValues(List<Long>); getOption(): Long; setOption(Long); getProductTypes(): List<Long>; setProductTypes(List<Long>)
- **ProductOptionSetEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/optionset/ProductOptionSetEntity.java) : Serializable
  methods: getId(): Long; setId(Long); getCode(): String; setCode(String); isReadOnly(): boolean; setReadOnly(boolean)
- **ReadableProductOptionSet** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/optionset/ReadableProductOptionSet.java) : ProductOptionSetEntity
  methods: getOption(): ReadableProductOption; setOption(ReadableProductOption); getValues(): List<ReadableProductOptionValue>; setValues(List<ReadableProductOptionValue>); getProductTypes(): List<ReadableProductType>; setProductTypes(List<ReadableProductType>)
- **ProductGroup** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/group/ProductGroup.java)
  methods: getCode(): String; setCode(String); isActive(): boolean; setActive(boolean); getId(): Long; setId(Long)
- **InventoryEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/inventory/InventoryEntity.java) : Entity
  methods: getQuantity(): int; setQuantity(int); getRegion(): String; setRegion(String); getRegionVariant(): String; setRegionVariant(String); getOwner(): String; setOwner(String); isAvailable(): boolean; setAvailable(boolean); getProductQuantityOrderMin(): int; setProductQuantityOrderMin(int); getProductQuantityOrderMax(): int; setProductQuantityOrderMax(int); getDateAvailable(): String; setDateAvailable(String)
- **PersistableInventory** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/inventory/PersistableInventory.java) : InventoryEntity
  methods: getStore(): String; setStore(String); getPrices(): List<PersistableProductPrice>; setPrices(List<PersistableProductPrice>); getProductId(): Long; setProductId(Long); getVariant(): Long; setVariant(Long)
- **ReadableInventory** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/inventory/ReadableInventory.java) : InventoryEntity
  methods: getStore(): ReadableMerchantStore; setStore(ReadableMerchantStore); getPrices(): List<ReadableProductPrice>; setPrices(List<ReadableProductPrice>); getCreationDate(): String; setCreationDate(String); getSku(): String; setSku(String); getPrice(): String; setPrice(String)
- **ReadableInventoryList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/inventory/ReadableInventoryList.java) : ReadableList
  methods: getInventory(): List<ReadableInventory>; setInventory(List<ReadableInventory>)
- **PersistableProduct** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/PersistableProduct.java) : ProductEntity, Serializable
  methods: getDescriptions(): List<ProductDescription>; setDescriptions(List<ProductDescription>); getImages(): List<PersistableImage>; setImages(List<PersistableImage>); getCategories(): List<Category>; setCategories(List<Category>); setAttributes(List<PersistableProductAttribute>); getAttributes(): List<PersistableProductAttribute>; getType(): String; setType(String); getInventory(): PersistableProductInventory; setInventory(PersistableProductInventory); getVariants(): List<PersistableProductVariant>; setVariants(List<PersistableProductVariant>)
- **PersistableProductInventory** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/PersistableProductInventory.java) : Serializable
  methods: getSku(): String; setSku(String); getQuantity(): int; setQuantity(int); getPrice(): PersistableProductPrice; setPrice(PersistableProductPrice)
- **ProductEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/ProductEntity.java) : product.Product, Serializable — A product entity is used by services API to populate or retrieve a Product entity
  methods: getPrice(): BigDecimal — End RENTAL fields; setPrice(BigDecimal); getQuantity(): int; setQuantity(int); getSku(): String; setSku(String); isProductIsFree(): boolean; setProductIsFree(boolean); getSortOrder(): int; setSortOrder(int); setQuantityOrderMaximum(int); getQuantityOrderMaximum(): int; setProductVirtual(boolean); isProductVirtual(): boolean; getQuantityOrderMinimum(): int; setQuantityOrderMinimum(int); getRatingCount(): int; setRatingCount(int); getRating(): Double; setRating(Double); isPreOrder(): boolean; setPreOrder(boolean); getRefSku(): String; setRefSku(String); getRentalDuration(): int; setRentalDuration(int); getRentalPeriod(): int; setRentalPeriod(int); getProductSpecifications(): ProductSpecification; setProductSpecifications(ProductSpecification)
- **ProductSpecification** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/ProductSpecification.java) : Serializable — Specs weight dimension model and manufacturer
  methods: getManufacturer(): String; setManufacturer(String); getModel(): String; setModel(String); getHeight(): BigDecimal; setHeight(BigDecimal); getWeight(): BigDecimal; setWeight(BigDecimal); getLength(): BigDecimal; setLength(BigDecimal); getWidth(): BigDecimal; setWidth(BigDecimal); getDimensionUnitOfMeasure(): DimensionUnitOfMeasure; setDimensionUnitOfMeasure(DimensionUnitOfMeasure); getWeightUnitOfMeasure(): WeightUnitOfMeasure; setWeightUnitOfMeasure(WeightUnitOfMeasure); getSerialversionuid(): long
- **PersistableProductDefinition** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/definition/PersistableProductDefinition.java) : ProductDefinition
  methods: getDescriptions(): List<ProductDescription>; setDescriptions(List<ProductDescription>); getProperties(): List<PersistableProductAttribute>; setProperties(List<PersistableProductAttribute>); getCategories(): List<Category>; setCategories(List<Category>); getType(): String; setType(String); getManufacturer(): String; setManufacturer(String); getPrice(): BigDecimal; setPrice(BigDecimal); getQuantity(): int; setQuantity(int)
- **ProductDefinition** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/definition/ProductDefinition.java) : Entity — Applies to product version 2 management
  methods: isVisible(): boolean; setVisible(boolean); getDateAvailable(): String; setDateAvailable(String); getIdentifier(): String; setIdentifier(String); getProductSpecifications(): ProductSpecification; setProductSpecifications(ProductSpecification); getSortOrder(): int; setSortOrder(int); isShipeable(): boolean; setShipeable(boolean); isVirtual(): boolean; setVirtual(boolean); isCanBePurchased(): boolean; setCanBePurchased(boolean); getSku(): String; setSku(String)
- **ReadableProductDefinition** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/definition/ReadableProductDefinition.java) : ProductDefinition
  methods: getType(): ReadableProductType; setType(ReadableProductType); getCategories(): List<ReadableCategory>; setCategories(List<ReadableCategory>); getManufacturer(): ReadableManufacturer; setManufacturer(ReadableManufacturer); getProperties(): List<PersistableProductAttribute>; setProperties(List<PersistableProductAttribute>); getDescription(): ProductDescription; setDescription(ProductDescription); getImages(): List<ReadableImage>; setImages(List<ReadableImage>); getInventory(): ReadableInventory; setInventory(ReadableInventory)
- **ReadableProductDefinitionFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/definition/ReadableProductDefinitionFull.java) : ReadableProductDefinition
  methods: getDescriptions(): List<ProductDescription>; setDescriptions(List<ProductDescription>)
- **PersistableProductVariant** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/variant/PersistableProductVariant.java) : variant.ProductVariant
  methods: getVariation(): Long; setVariation(Long); getVariationValue(): Long; setVariationValue(Long); getVariationCode(): String; setVariationCode(String); getVariationValueCode(): String; setVariationValueCode(String); getInventory(): PersistableProductInventory; setInventory(PersistableProductInventory)
- **variant.ProductVariant** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/variant/ProductVariant.java) : product.Product
  methods: getStore(): String; setStore(String); isDefaultSelection(): boolean; setDefaultSelection(boolean); getProductId(): Long; setProductId(Long); getSku(): String; setSku(String); isAvailable(): boolean; setAvailable(boolean); getDateAvailable(): String; setDateAvailable(String); getSortOrder(): int; setSortOrder(int)
- **variant.ReadableProductVariant** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/variant/ReadableProductVariant.java) : variant.ProductVariant
  methods: getVariation(): ReadableProductVariation; setVariation(ReadableProductVariation); getVariationValue(): ReadableProductVariation; setVariationValue(ReadableProductVariation); getImages(): List<ReadableImage>; setImages(List<ReadableImage>); getCode(): String; setCode(String); getInventory(): List<ReadableInventory>; setInventory(List<ReadableInventory>)
- **PersistableProductVariantGroup** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/variantGroup/PersistableProductVariantGroup.java) : variantGroup.ProductVariantGroup
  methods: getproductVariants(): List<Long>; setproductVariants(List<Long>)
- **variantGroup.ProductVariantGroup** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/variantGroup/ProductVariantGroup.java) : Entity
- **ReadableProductVariantGroup** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/variantGroup/ReadableProductVariantGroup.java) : variantGroup.ProductVariantGroup
  methods: getproductVariants(): List<ReadableProductVariant>; setproductVariants(List<ReadableProductVariant>); getImages(): List<ReadableImage>; setImages(List<ReadableImage>)
- **PersistableProductType** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/type/PersistableProductType.java) : ProductTypeEntity
  methods: getDescriptions(): List<ProductTypeDescription>; setDescriptions(List<ProductTypeDescription>)
- **type.ProductTypeDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/type/ProductTypeDescription.java) : NamedEntity
- **ProductTypeEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/type/ProductTypeEntity.java) : Entity, Serializable
  methods: isAllowAddToCart(): boolean; setAllowAddToCart(boolean); getCode(): String; setCode(String); isVisible(): boolean; setVisible(boolean)
- **ReadableProductType** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/type/ReadableProductType.java) : ProductTypeEntity
  methods: getDescription(): ProductTypeDescription; setDescription(ProductTypeDescription)
- **ReadableProductTypeFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/type/ReadableProductTypeFull.java) : ReadableProductType
  methods: getDescriptions(): List<ProductTypeDescription>; setDescriptions(List<ProductTypeDescription>)
- **ReadableProductTypeList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/type/ReadableProductTypeList.java) : ReadableList
  methods: getList(): List<ReadableProductType>; setList(List<ReadableProductType>)
- **PersistableProductVariation** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/variation/PersistableProductVariation.java) : ProductVariationEntity — A Variant
  methods: getOption(): Long; setOption(Long); getOptionValue(): Long; setOptionValue(Long)
- **ProductVariationEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/variation/ProductVariationEntity.java) : Entity
  methods: getCode(): String; setCode(String); getSortOrder(): int; setSortOrder(int); isDefaultValue(): boolean; setDefaultValue(boolean); getDate(): String; setDate(String)
- **ReadableProductVariation** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/variation/ReadableProductVariation.java) : ProductVariationEntity
  methods: getOption(): ReadableProductOption; setOption(ReadableProductOption); getOptionValue(): ReadableProductOptionValue; setOptionValue(ReadableProductOptionValue)
- **ConfigurationEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/configuration/ConfigurationEntity.java) : Entity
  methods: getKey(): String; setKey(String); isActive(): boolean; setActive(boolean); getValue(): String; setValue(String); getType(): String; setType(String); getKeys(): Map<String, String>; setKeys(Map<String, String>); getCode(): String; setCode(String); getIntegrationOptions(): Map<String, List<String>>; setIntegrationOptions(Map<String, List<String>>)
- **PersistableConfiguration** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/configuration/PersistableConfiguration.java) : ConfigurationEntity
- **ReadableConfiguration** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/configuration/ReadableConfiguration.java) : ConfigurationEntity
- **content.Content** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/Content.java) : Serializable
  methods: setName(String); getName(): String; getContentType(): String; setContentType(String)
- **ContentDescriptionEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentDescriptionEntity.java) : NamedEntity
- **ContentEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentEntity.java) : Entity
  methods: getCode(): String; setCode(String); getContentType(): String; setContentType(String); isDisplayedInMenu(): boolean; setDisplayedInMenu(boolean); isVisible(): boolean; setVisible(boolean); getSerialversionuid(): long
- **content.ContentFile** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentFile.java) : ContentPath — Model object used in webservice when creatin files
  methods: getFile(): byte[]; setFile(byte[])
- **ContentFolder** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentFolder.java) — Folder containing content images and other files
  methods: getPath(): String; setPath(String); getContent(): List<Content>; setContent(List<Content>)
- **ContentImage** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentImage.java) : ContentPath
- **ContentName** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentName.java) : content.Content — Input Object used in REST request
- **ContentPath** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentPath.java) : ContentName
  methods: getPath(): String; setPath(String)
- **ContentSettings** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentSettings.java) : Serializable — System configuration settings for content management
  methods: getHttpBasePath(): String; setHttpBasePath(String)
- **ObjectContent** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ObjectContent.java) : ContentPath, ResourceUrlAccess
  methods: getPageContent(): String; setPageContent(String); getSlug(): String; setSlug(String); getMetaDetails(): String; setMetaDetails(String); getTitle(): String; setTitle(String); getLanguage(): String; setLanguage(String)
- **PersistableContent** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/PersistableContent.java) : Entity, Serializable
  methods: getCode(): String; setCode(String); getDescriptions(): List<ObjectContent>; setDescriptions(List<ObjectContent>); isDisplayedInMenu(): boolean; setDisplayedInMenu(boolean)
- **PersistableContentEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/PersistableContentEntity.java) : ContentEntity, Serializable
  methods: getDescriptions(): List<ContentDescriptionEntity>; setDescriptions(List<ContentDescriptionEntity>)
- **ReadableContent** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ReadableContent.java) : content.Content — A simple piece of content
  methods: getContent(): String; setContent(String)
- **ReadableContentEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ReadableContentEntity.java) : ContentEntity
  methods: getDescription(): ContentDescriptionEntity; setDescription(ContentDescriptionEntity)
- **ReadableContentFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ReadableContentFull.java) : Entity
  methods: getDescriptions(): List<ContentDescriptionEntity>; setDescriptions(List<ContentDescriptionEntity>); getCode(): String; setCode(String); isVisible(): boolean; setVisible(boolean); getContentType(): String; setContentType(String); isDisplayedInMenu(): boolean; setDisplayedInMenu(boolean)
- **ReadableContentObject** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ReadableContentObject.java) : ObjectContent
  methods: isDisplayedInMenu(): boolean; setDisplayedInMenu(boolean); getCode(): String; setCode(String); getId(): Long; setId(Long)
- **content.ReadableImage** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ReadableImage.java) : Serializable — Used for defining an image name and its path
  methods: getPath(): String; setPath(String); getName(): String; setName(String)
- **ContentBox** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/box/ContentBox.java) : common.Content
- **PersistableContentBox** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/box/PersistableContentBox.java) : ContentBox
  methods: getDescriptions(): List<ContentDescription>; setDescriptions(List<ContentDescription>)
- **ReadableContentBox** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/box/ReadableContentBox.java) : common.Content
  methods: getDescription(): ContentDescription; setDescription(ContentDescription)
- **ReadableContentBoxFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/box/ReadableContentBoxFull.java) : ReadableContentBox
  methods: getDescriptions(): List<ContentDescription>; setDescriptions(List<ContentDescription>)
- **common.Content** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/common/Content.java) : Entity
  methods: getCode(): String; setCode(String); isVisible(): boolean; setVisible(boolean); getContentType(): String; setContentType(String)
- **common.ContentDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/common/ContentDescription.java) : NamedEntity
- **ContentPage** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/page/ContentPage.java) : common.Content
  methods: isLinkToMenu(): boolean; setLinkToMenu(boolean)
- **PersistableContentPage** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/page/PersistableContentPage.java) : ContentPage
  methods: getDescriptions(): List<ContentDescription>; setDescriptions(List<ContentDescription>)
- **ReadableContentPage** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/page/ReadableContentPage.java) : ContentPage
  methods: getDescription(): ContentDescription; setDescription(ContentDescription); getPath(): String; setPath(String)
- **ReadableContentPageFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/content/page/ReadableContentPageFull.java) : ReadableContentPage
  methods: getDescriptions(): List<ContentDescription>; setDescriptions(List<ContentDescription>)
- **AnonymousCustomer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/AnonymousCustomer.java) : PersistableCustomer
- **BillingEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/BillingEntity.java) : address.Address
  methods: getCountryName(): String; setCountryName(String); getProvinceName(): String; setProvinceName(String); getEmail(): String; setEmail(String)
- **customer.Customer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/Customer.java) : Entity, Serializable
- **CustomerEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/CustomerEntity.java) : customer.Customer, Serializable
  methods: setUserName(String); getUserName(): String; setStoreCode(String); getStoreCode(): String; setEmailAddress(String); getEmailAddress(): String; setLanguage(String); getLanguage(): String; getBilling(): Address; setBilling(Address); getDelivery(): Address; setDelivery(Address); setGender(String); getGender(): String; getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String); getRatingCount(): int; setRatingCount(int); getRating(): Double; setRating(Double); getProvider(): String; setProvider(String)
- **CustomerPassword** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/CustomerPassword.java) : Serializable
  methods: getCurrentPassword(): String; setCurrentPassword(String); getPassword(): String; setPassword(String); getCheckPassword(): String; setCheckPassword(String)
- **CustomerReviewEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/CustomerReviewEntity.java) : ShopEntity, Serializable
  methods: getDescription(): String; setDescription(String); getRating(): Double; setRating(Double); getDate(): String; setDate(String); getCustomerId(): Long; setCustomerId(Long)
- **DeliveryEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/DeliveryEntity.java) : address.Address, Serializable
  methods: getCountryName(): String; setCountryName(String); getProvinceName(): String; setProvinceName(String)
- **PersistableCustomer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/PersistableCustomer.java) : CustomerEntity
  methods: setAttributes(List<PersistableCustomerAttribute>); getAttributes(): List<PersistableCustomerAttribute>; getPassword(): String; setPassword(String); getGroups(): List<PersistableGroup>; setGroups(List<PersistableGroup>); getRepeatPassword(): String; setRepeatPassword(String)
- **PersistableCustomerReview** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/PersistableCustomerReview.java) : CustomerReviewEntity
  methods: getReviewedCustomer(): Long; setReviewedCustomer(Long)
- **ReadableBilling** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/ReadableBilling.java) : BillingEntity
- **ReadableCustomer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/ReadableCustomer.java) : CustomerEntity, Serializable
  methods: setAttributes(List<ReadableCustomerAttribute>); getAttributes(): List<ReadableCustomerAttribute>; getGroups(): List<ReadableGroup>; setGroups(List<ReadableGroup>)
- **ReadableCustomerReview** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/ReadableCustomerReview.java) : CustomerReviewEntity
  methods: getReviewedCustomer(): ReadableCustomer; setReviewedCustomer(ReadableCustomer)
- **ReadableDelivery** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/ReadableDelivery.java) : DeliveryEntity
- **SecuredCustomer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/SecuredCustomer.java) : PersistableCustomer, Serializable
  methods: getPassword(): String; setPassword(String); getCheckPassword(): String; setCheckPassword(String)
- **SecuredShopPersistableCustomer** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/SecuredShopPersistableCustomer.java) : SecuredCustomer
  methods: getCheckPassword(): String; setCheckPassword(String)
- **UserAlreadyExistException** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/UserAlreadyExistException.java) : Exception
- **address.Address** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/address/Address.java) : AddressLocation, Serializable — Customer or someone address
  methods: setStateProvince(String); setCountry(String); getCompany(): String; setCompany(String); getAddress(): String; setAddress(String); getCity(): String; setCity(String); getStateProvince(): String; getCountry(): String; setZone(String); getZone(): String; setPhone(String); getPhone(): String; getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String); isBillingAddress(): boolean; setBillingAddress(boolean); getBilstateOther(): String; setBilstateOther(String); getLatitude(): String; setLatitude(String); getLongitude(): String; setLongitude(String)
- **AddressLocation** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/address/AddressLocation.java) : Serializable
  methods: getPostalCode(): String; setPostalCode(String); getCountryCode(): String; setCountryCode(String)
- **attribute.CustomerAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/CustomerAttribute.java) : Entity, Serializable
- **CustomerAttributeEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/CustomerAttributeEntity.java) : attribute.CustomerAttribute, Serializable
  methods: setTextValue(String); getTextValue(): String
- **attribute.CustomerOption** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/CustomerOption.java) : Entity, Serializable
- **attribute.CustomerOptionDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/CustomerOptionDescription.java) : NamedEntity, Serializable
- **CustomerOptionEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/CustomerOptionEntity.java) : attribute.CustomerOption, Serializable
  methods: setOrder(int); getOrder(): int; setCode(String); getCode(): String; getType(): String; setType(String)
- **attribute.CustomerOptionValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/CustomerOptionValue.java) : Entity, Serializable
- **attribute.CustomerOptionValueDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/CustomerOptionValueDescription.java) : NamedEntity, Serializable
- **CustomerOptionValueEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/CustomerOptionValueEntity.java) : attribute.CustomerOptionValue, Serializable
  methods: setOrder(int); getOrder(): int; setCode(String); getCode(): String
- **PersistableCustomerAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/PersistableCustomerAttribute.java) : CustomerAttributeEntity
  methods: setCustomerOptionValue(CustomerOptionValue); getCustomerOptionValue(): CustomerOptionValue; setCustomerOption(CustomerOption); getCustomerOption(): CustomerOption
- **PersistableCustomerOption** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/PersistableCustomerOption.java) : CustomerOptionEntity, Serializable
  methods: setDescriptions(List<CustomerOptionDescription>); getDescriptions(): List<CustomerOptionDescription>
- **PersistableCustomerOptionValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/PersistableCustomerOptionValue.java) : CustomerOptionValueEntity, Serializable
  methods: setDescriptions(List<CustomerOptionValueDescription>); getDescriptions(): List<CustomerOptionValueDescription>
- **ReadableCustomerAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/ReadableCustomerAttribute.java) : CustomerAttributeEntity
  methods: setCustomerOption(ReadableCustomerOption); getCustomerOption(): ReadableCustomerOption; setCustomerOptionValue(ReadableCustomerOptionValue); getCustomerOptionValue(): ReadableCustomerOptionValue
- **ReadableCustomerOption** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/ReadableCustomerOption.java) : CustomerOptionEntity, Serializable
  methods: setDescription(CustomerOptionDescription); getDescription(): CustomerOptionDescription
- **ReadableCustomerOptionValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/attribute/ReadableCustomerOptionValue.java) : CustomerOptionValueEntity, Serializable
  methods: setDescription(CustomerOptionValueDescription); getDescription(): CustomerOptionValueDescription
- **optin.CustomerOptin** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/optin/CustomerOptin.java) : Entity, Serializable
- **CustomerOptinEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/optin/CustomerOptinEntity.java) : optin.CustomerOptin
  methods: getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String); getEmail(): String; setEmail(String)
- **PersistableCustomerOptin** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/optin/PersistableCustomerOptin.java) : CustomerOptinEntity
- **CodeEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/CodeEntity.java) : Entity
  methods: getCode(): String; setCode(String)
- **Entity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/Entity.java) : Serializable
  methods: setId(Long); getId(): Long
- **EntityExists** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/EntityExists.java) : Serializable
  methods: isExists(): boolean; setExists(boolean)
- **ListCriteria** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ListCriteria.java) — Used for filtering lists
  methods: getType(): String; setType(String); getName(): String; setName(String)
- **NameEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/NameEntity.java) : Entity — Used as an input request object where an entity name and or id is important
  methods: getName(): String; setName(String)
- **ReadableAudit** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ReadableAudit.java)
  methods: getCreated(): String; setCreated(String); getModified(): String; setModified(String); getUser(): String; setUser(String)
- **ReadableAuditable** (other interface, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ReadableAuditable.java)
  methods: setReadableAudit(ReadableAudit); getReadableAudit(): ReadableAudit
- **ReadableDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ReadableDescription.java) : NamedEntity
- **ReadableEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ReadableEntity.java) : Entity
- **ReadableEntityList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ReadableEntityList.java) : ReadableList
  methods: getItems(): List<T>; setItems(List<T>)
- **ReadableList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ReadableList.java) : Serializable
  methods: getTotalPages(): int; setTotalPages(int); getRecordsTotal(): long; setRecordsTotal(long); getRecordsFiltered(): int; setRecordsFiltered(int); getNumber(): int; setNumber(int)
- **ResourceUrlAccess** (other interface, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ResourceUrlAccess.java) — A slug is a seo type url
  methods: getSlug(): String; setSlug(String)
- **ServiceEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ServiceEntity.java)
  methods: getStatus(): int; setStatus(int); getMessage(): String; setMessage(String)
- **ShopEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ShopEntity.java) : Entity, Serializable
  methods: setLanguage(String); getLanguage(): String
- **UniqueEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/UniqueEntity.java) : Serializable
  methods: getUnique(): String; setUnique(String); getMerchant(): String; setMerchant(String)
- **ValueList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ValueList.java) : Serializable
  methods: getValues(): List<String>; setValues(List<String>)
- **MarketPlaceEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/marketplace/MarketPlaceEntity.java) : Entity
- **ReadableMarketPlace** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/marketplace/ReadableMarketPlace.java) : MarketPlaceEntity
  methods: getStore(): ReadableMerchantStore; setStore(ReadableMerchantStore)
- **SignupStore** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/marketplace/SignupStore.java) : Serializable
  methods: getReturnUrl(): String; setReturnUrl(String); getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String); getEmail(): String; setEmail(String); getPassword(): String; setPassword(String); getRepeatPassword(): String; setRepeatPassword(String); getName(): String; setName(String); getCode(): String; setCode(String); getAddress(): String; setAddress(String); getCity(): String; setCity(String); getPostalCode(): String; setPostalCode(String); getStateProvince(): String; setStateProvince(String); getCountry(): String; setCountry(String)
- **order.OrderAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/OrderAttribute.java)
  methods: getKey(): String; setKey(String); getValue(): String; setValue(String)
- **OrderEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/OrderEntity.java) : v0.Order, Serializable
  methods: setTotals(List<OrderTotal>); getTotals(): List<OrderTotal>; getPaymentType(): PaymentType; setPaymentType(PaymentType); getPaymentModule(): String; setPaymentModule(String); getShippingModule(): String; setShippingModule(String); getCreditCard(): CreditCard; setCreditCard(CreditCard); getDatePurchased(): Date; setDatePurchased(Date); setPreviousOrderStatus(List<OrderStatus>); getPreviousOrderStatus(): List<OrderStatus>; setOrderStatus(OrderStatus); getOrderStatus(): OrderStatus; getCurrency(): String; setCurrency(String); isCustomerAgreed(): boolean; setCustomerAgreed(boolean); isConfirmedAddress(): boolean; setConfirmedAddress(boolean); getComments(): String; setComments(String); getAttributes(): List<OrderAttribute>; setAttributes(List<OrderAttribute>)
- **order.OrderProduct** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/OrderProduct.java) : Entity, Serializable
  methods: getSku(): String; setSku(String)
- **OrderProductEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/OrderProductEntity.java) : order.OrderProduct, Serializable
  methods: setOrderedQuantity(int); getOrderedQuantity(): int; getProduct(): ReadableProduct; setProduct(ReadableProduct)
- **PersistableOrderProduct** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/PersistableOrderProduct.java) : OrderProductEntity, Serializable
  methods: setAttributes(List<ProductAttribute>); getAttributes(): List<ProductAttribute>; getPrice(): BigDecimal; setPrice(BigDecimal)
- **ReadableOrderProduct** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/ReadableOrderProduct.java) : OrderProductEntity, Serializable
  methods: getProductName(): String; setProductName(String); getSku(): String; setSku(String); getImage(): String; setImage(String); getPrice(): String; setPrice(String); getSubTotal(): String; setSubTotal(String); getAttributes(): List<ReadableOrderProductAttribute>; setAttributes(List<ReadableOrderProductAttribute>)
- **ReadableOrderProductAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/ReadableOrderProductAttribute.java) : Entity, Serializable
  methods: getAttributeName(): String; setAttributeName(String); getAttributePrice(): String; setAttributePrice(String); getAttributeValue(): String; setAttributeValue(String)
- **ReadableOrderProductDownload** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/ReadableOrderProductDownload.java) : Entity, Serializable
  methods: getDownloadExpiryDays(): int; setDownloadExpiryDays(int); getDownloadCount(): int; setDownloadCount(int); getProductName(): String; setProductName(String); getDownloadUrl(): String; setDownloadUrl(String); getOrderId(): long; setOrderId(long); getFileName(): String; setFileName(String)
- **ReadableOrderTotalSummary** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/ReadableOrderTotalSummary.java) : Serializable
  methods: getSubTotal(): String; setSubTotal(String); getTotal(): String; setTotal(String); getTaxTotal(): String; setTaxTotal(String); getTotals(): List<ReadableOrderTotal>; setTotals(List<ReadableOrderTotal>)
- **ReadableShopOrder** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/ReadableShopOrder.java) : v0.ReadableOrder, Serializable
  methods: getErrorMessage(): String; setErrorMessage(String); getGrandTotal(): String; setGrandTotal(String); getSubTotals(): List<ReadableOrderTotal>; setSubTotals(List<ReadableOrderTotal>); getShippingSummary(): ReadableShippingSummary; setShippingSummary(ReadableShippingSummary)
- **ShopOrder** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/ShopOrder.java) : v0.PersistableOrder, Serializable — Orders saved on the website
  methods: setShoppingCartItems(List<ShoppingCartItem>); getShoppingCartItems(): List<ShoppingCartItem>; setOrderTotalSummary(OrderTotalSummary); getOrderTotalSummary(): OrderTotalSummary; getShippingSummary(): ShippingSummary; setShippingSummary(ShippingSummary); getSelectedShippingOption(): ShippingOption; setSelectedShippingOption(ShippingOption); getErrorMessage(): String; setErrorMessage(String); getPaymentMethodType(): String; setPaymentMethodType(String); getPayment(): Map<String,String>; setPayment(Map<String,String>); getDefaultPaymentMethodCode(): String; setDefaultPaymentMethodCode(String); getCartCode(): String; setCartCode(String)
- **history.OrderStatusHistory** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/history/OrderStatusHistory.java) : Entity
  methods: getOrderId(): long; setOrderId(long); getOrderStatus(): String; setOrderStatus(String); getComments(): String; setComments(String)
- **PersistableOrderStatusHistory** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/history/PersistableOrderStatusHistory.java) : orderstatus.OrderStatusHistory
  methods: getDate(): String; setDate(String)
- **ReadableOrderStatusHistory** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/history/ReadableOrderStatusHistory.java) : history.OrderStatusHistory
  methods: getDate(): String; setDate(String)
- **ReadableShippingSummary** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/shipping/ReadableShippingSummary.java) : Serializable
  methods: getShipping(): BigDecimal; setShipping(BigDecimal); getHandling(): BigDecimal; setHandling(BigDecimal); getShippingModule(): String; setShippingModule(String); getShippingOption(): String; setShippingOption(String); isFreeShipping(): boolean; setFreeShipping(boolean); isTaxOnShipping(): boolean; setTaxOnShipping(boolean); getShippingText(): String; setShippingText(String); getHandlingText(): String; setHandlingText(String); getSerialversionuid(): long; getShippingOptions(): List<ShippingOption>; setShippingOptions(List<ShippingOption>); getSelectedShippingOption(): ShippingOption; setSelectedShippingOption(ShippingOption); getQuoteInformations(): Map<String,String>; setQuoteInformations(Map<String,String>); getDelivery(): Address; setDelivery(ReadableDelivery); isShippingQuote(): boolean; setShippingQuote(boolean)
- **total.OrderTotal** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/total/OrderTotal.java) : Entity, Serializable
  methods: getTitle(): String; setTitle(String); getCode(): String; setCode(String); getOrder(): int; setOrder(int); getModule(): String; setModule(String); getValue(): BigDecimal; setValue(BigDecimal); getText(): String; setText(String)
- **ReadableOrderTotal** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/total/ReadableOrderTotal.java) : total.OrderTotal, Serializable
  methods: getTotal(): String; setTotal(String); isDiscounted(): boolean; setDiscounted(boolean)
- **ReadableTotal** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/total/ReadableTotal.java) : Serializable — Serves as the order total summary calculation
  methods: getTotals(): List<ReadableOrderTotal>; setTotals(List<ReadableOrderTotal>); getGrandTotal(): String; setGrandTotal(String)
- **PaymentEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/transaction/PaymentEntity.java) : Serializable
  methods: getPaymentModule(): String; setPaymentModule(String); getAmount(): String; setAmount(String)
- **PersistablePayment** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/transaction/PersistablePayment.java) : PaymentEntity
  methods: getPaymentType(): String; setPaymentType(String); getTransactionType(): String; setTransactionType(String); getPaymentToken(): String; setPaymentToken(String)
- **PersistableTransaction** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/transaction/PersistableTransaction.java) : TransactionEntity, Serializable — This class is used for writing a transaction in the System
  methods: getPaymentType(): String; setPaymentType(String); getTransactionType(): String; setTransactionType(String)
- **ReadablePayment** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/transaction/ReadablePayment.java) : PaymentEntity
  methods: getTransactionType(): TransactionType; setTransactionType(TransactionType); getPaymentType(): PaymentType; setPaymentType(PaymentType)
- **ReadableTransaction** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/transaction/ReadableTransaction.java) : TransactionEntity, Serializable
  methods: getPaymentType(): PaymentType; setPaymentType(PaymentType); getTransactionType(): TransactionType; setTransactionType(TransactionType)
- **TransactionEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/transaction/TransactionEntity.java) : Entity, Serializable — Readable version of Transaction entity object
  methods: getTransactionDate(): String; setTransactionDate(String); getOrderId(): Long; setOrderId(Long); getDetails(): String; setDetails(String); getAmount(): String; setAmount(String)
- **v0.Order** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v0/Order.java) : Entity, Serializable
- **v0.PersistableOrder** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v0/PersistableOrder.java) : OrderEntity, Serializable
  methods: setOrderProductItems(List<PersistableOrderProduct>); getOrderProductItems(): List<PersistableOrderProduct>; setCustomer(PersistableCustomer); getCustomer(): PersistableCustomer; isShipToBillingAdress(): boolean; setShipToBillingAdress(boolean); isShipToDeliveryAddress(): boolean; setShipToDeliveryAddress(boolean)
- **v0.ReadableOrder** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v0/ReadableOrder.java) : OrderEntity, Serializable
  methods: setCustomer(ReadableCustomer); getCustomer(): ReadableCustomer; getTotal(): OrderTotal; setTotal(OrderTotal); getTax(): OrderTotal; setTax(OrderTotal); getShipping(): OrderTotal; setShipping(OrderTotal); getProducts(): List<ReadableOrderProduct>; setProducts(List<ReadableOrderProduct>); setCurrencyModel(Currency); getBilling(): ReadableBilling; setBilling(ReadableBilling); getDelivery(): Address; setDelivery(ReadableDelivery); getStore(): ReadableMerchantStore; setStore(ReadableMerchantStore)
- **v0.ReadableOrderList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v0/ReadableOrderList.java) : ReadableList, Serializable
  methods: getOrders(): List<ReadableOrder>; setOrders(List<ReadableOrder>)
- **v1.Order** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v1/Order.java) : Entity
  methods: isCustomerAgreement(): boolean; setCustomerAgreement(boolean); getComments(): String; setComments(String); getCurrency(): String; setCurrency(String); getAttributes(): List<OrderAttribute>; setAttributes(List<OrderAttribute>)
- **PersistableAnonymousOrder** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v1/PersistableAnonymousOrder.java) : v1.PersistableOrder
  methods: getCustomer(): PersistableCustomer; setCustomer(PersistableCustomer)
- **v1.PersistableOrder** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v1/PersistableOrder.java) : v1.Order — This object is used when processing an order from the API It will be used for processing the payment and as Order meta data
  methods: getShoppingCartId(): Long; setShoppingCartId(Long); getCustomerId(): Long; setCustomerId(Long); getPayment(): PersistablePayment; setPayment(PersistablePayment); getShippingQuote(): Long; setShippingQuote(Long)
- **v1.ReadableOrder** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v1/ReadableOrder.java) : v1.Order
  methods: getProducts(): List<ReadableOrderProduct>; setProducts(List<ReadableOrderProduct>); getDelivery(): ReadableDelivery; setDelivery(ReadableDelivery); getPayment(): ReadablePayment; setPayment(ReadablePayment); getTotal(): ReadableTotal; setTotal(ReadableTotal); getShippingOption(): ShippingOption; setShippingOption(ShippingOption); getBilling(): ReadableBilling; setBilling(ReadableBilling)
- **ReadableOrderConfirmation** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v1/ReadableOrderConfirmation.java) : Entity
  methods: getShipping(): String; setShipping(String); getPayment(): String; setPayment(String); getTotal(): ReadableTotal; setTotal(ReadableTotal); getProducts(): List<ReadableOrderProduct>; setProducts(List<ReadableOrderProduct>); getBilling(): Address; setBilling(Address); getDelivery(): Address; setDelivery(Address)
- **v1.ReadableOrderList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/order/v1/ReadableOrderList.java) : ReadableList, Serializable
  methods: getOrders(): List<ReadableOrder>; setOrders(List<ReadableOrder>)
- **references.Address** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/Address.java) : Serializable
  methods: isActive(): boolean; setActive(boolean); getCountry(): String; setCountry(String); getAddress(): String; setAddress(String); getPostalCode(): String; setPostalCode(String); getCity(): String; setCity(String); getStateProvince(): String; setStateProvince(String)
- **CountryEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/CountryEntity.java) : Entity
  methods: getCode(): String; setCode(String); isSupported(): boolean; setSupported(boolean)
- **DimensionUnitOfMeasure** (other enum, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/DimensionUnitOfMeasure.java)
  values: cm, cu, ft, in, m
- **references.MeasureUnit** (other enum, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/MeasureUnit.java)
  values: CM, IN
- **PersistableAddress** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/PersistableAddress.java) : references.Address
- **ReadableAddress** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/ReadableAddress.java) : references.Address
- **ReadableCountry** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/ReadableCountry.java) : CountryEntity
  methods: getName(): String; setName(String); getZones(): List<ReadableZone>; setZones(List<ReadableZone>)
- **ReadableLanguage** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/ReadableLanguage.java) : Serializable
  methods: getCode(): String; setCode(String); getId(): int; setId(int)
- **ReadableZone** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/ReadableZone.java) : ZoneEntity
  methods: getName(): String; setName(String)
- **SizeReferences** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/SizeReferences.java)
  methods: getWeights(): List<WeightUnit>; setWeights(List<WeightUnit>); getMeasures(): List<MeasureUnit>; setMeasures(List<MeasureUnit>)
- **WeightUnit** (other enum, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/WeightUnit.java)
  values: LB, KG
- **WeightUnitOfMeasure** (other enum, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/WeightUnitOfMeasure.java)
  values: g, kg, l, lb, T
- **ZoneEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/references/ZoneEntity.java) : Entity
  methods: getCountryCode(): String; setCountryCode(String); getCode(): String; setCode(String)
- **GroupEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/security/GroupEntity.java) : Serializable
  methods: getName(): String; setName(String); getType(): String; setType(String)
- **PermissionEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/security/PermissionEntity.java) : Serializable
  methods: getName(): String; setName(String); getId(): Integer; setId(Integer)
- **PersistableGroup** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/security/PersistableGroup.java) : GroupEntity — Object used for saving a group
- **ReadableGroup** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/security/ReadableGroup.java) : GroupEntity — Object used for reading a group
  methods: setId(Long); getId(): Long
- **ReadablePermission** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/security/ReadablePermission.java) : PermissionEntity
- **BoxConfiguration** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shipping/BoxConfiguration.java) : Serializable
- **ExpeditionConfiguration** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shipping/ExpeditionConfiguration.java)
  methods: isIternationalShipping(): boolean; setIternationalShipping(boolean); getShipToCountry(): List<String>; setShipToCountry(List<String>); isTaxOnShipping(): boolean; setTaxOnShipping(boolean)
- **shipping.ShippingConfiguration** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shipping/ShippingConfiguration.java) : Serializable
  methods: isTaxOnShipping(): boolean; setTaxOnShipping(boolean); getBoxConfigurations(): List<BoxConfiguration>; setBoxConfigurations(List<BoxConfiguration>)
- **ContactForm** (other class, sm-shop/src/main/java/com/salesmanager/shop/model/shop/ContactForm.java)
  methods: getName(): String; setName(String); getEmail(): String; setEmail(String); getComment(): String; setComment(String); getSubject(): String; setSubject(String)
- **PageInformation** (other class, sm-shop/src/main/java/com/salesmanager/shop/model/shop/PageInformation.java) : Serializable
  methods: getPageTitle(): String; setPageTitle(String); getPageDescription(): String; setPageDescription(String); getPageKeywords(): String; setPageKeywords(String); setPageUrl(String); getPageUrl(): String; getPageImageUrl(): String; setPageImageUrl(String)
- **CartModificationException** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/CartModificationException.java) : Exception
- **PersistableShoppingCartItem** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/PersistableShoppingCartItem.java) : Serializable — Compatible with v1
  methods: getPromoCode(): String; setPromoCode(String); getQuantity(): int; setQuantity(int); getAttributes(): List<ProductAttribute>; setAttributes(List<ProductAttribute>); getProduct(): String; setProduct(String)
- **ReadableShoppingCart** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ReadableShoppingCart.java) : ShoppingCartEntity — Compatible with v1 + v2
  methods: getCustomer(): Long; setCustomer(Long); getTotals(): List<ReadableOrderTotal>; setTotals(List<ReadableOrderTotal>); getProducts(): List<ReadableShoppingCartItem>; setProducts(List<ReadableShoppingCartItem>); getCode(): String; setCode(String); getSubtotal(): BigDecimal; setSubtotal(BigDecimal); getDisplaySubTotal(): String; setDisplaySubTotal(String); getTotal(): BigDecimal; setTotal(BigDecimal); getDisplayTotal(): String; setDisplayTotal(String); getQuantity(): int; setQuantity(int); getOrder(): Long; setOrder(Long); getPromoCode(): String; setPromoCode(String); getVariant(): ReadableProductVariant; setVariant(ReadableProductVariant)
- **ReadableShoppingCartAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ReadableShoppingCartAttribute.java) : ShopEntity
  methods: getOption(): ReadableShoppingCartAttributeOption; setOption(ReadableShoppingCartAttributeOption); getOptionValue(): ReadableShoppingCartAttributeOptionValue; setOptionValue(ReadableShoppingCartAttributeOptionValue)
- **ReadableShoppingCartAttributeOption** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ReadableShoppingCartAttributeOption.java) : ReadableProductOption
- **ReadableShoppingCartAttributeOptionValue** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ReadableShoppingCartAttributeOptionValue.java) : attribute.ReadableProductOptionValue
  methods: getName(): String; setName(String)
- **ReadableShoppingCartItem** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ReadableShoppingCartItem.java) : ReadableMinimalProduct, Serializable — compatible with v1 version
  methods: getSubTotal(): BigDecimal; setSubTotal(BigDecimal); getDisplaySubTotal(): String; setDisplaySubTotal(String); getCartItemattributes(): List<ReadableShoppingCartAttribute>; setCartItemattributes(List<ReadableShoppingCartAttribute>); getVariant(): ReadableProductVariation; setVariant(ReadableProductVariation); getVariantValue(): ReadableProductVariation; setVariantValue(ReadableProductVariation)
- **ShoppingCartAttribute** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ShoppingCartAttribute.java) : ShopEntity, Serializable
  methods: getOptionId(): long; setOptionId(long); getOptionValueId(): long; setOptionValueId(long); getOptionName(): String; setOptionName(String); getOptionValue(): String; setOptionValue(String); getAttributeId(): long; setAttributeId(long)
- **ShoppingCartData** (component class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ShoppingCartData.java) : ShopEntity, Serializable
  methods: getMessage(): String; setMessage(String); getCode(): String; setCode(String); getQuantity(): int; setQuantity(int); getTotal(): String; setTotal(String); getShoppingCartItems(): List<ShoppingCartItem>; setShoppingCartItems(List<ShoppingCartItem>); getSubTotal(): String; setSubTotal(String); getTotals(): List<OrderTotal>; setTotals(List<OrderTotal>); getUnavailables(): List<ShoppingCartItem>; setUnavailables(List<ShoppingCartItem>); getOrderId(): Long; setOrderId(Long)
- **ShoppingCartEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ShoppingCartEntity.java) : ShopEntity
- **shoppingcart.ShoppingCartItem** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/shoppingcart/ShoppingCartItem.java) : ShopEntity, Serializable
  methods: getSku(): String; setSku(String); getName(): String; setName(String); getPrice(): String; setPrice(String); getQuantity(): int; setQuantity(int); getCode(): String; setCode(String); getShoppingCartAttributes(): List<ShoppingCartAttribute>; setShoppingCartAttributes(List<ShoppingCartAttribute>); setProductPrice(BigDecimal); getProductPrice(): BigDecimal; setImage(String); getImage(): String; setSubTotal(String); getSubTotal(): String; isProductVirtual(): boolean; setProductVirtual(boolean)
- **MerchantConfigEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/store/MerchantConfigEntity.java) : Entity
  methods: getKey(): String; setKey(String); getType(): MerchantConfigurationType; setType(MerchantConfigurationType); getValue(): String; setValue(String); isActive(): boolean; setActive(boolean)
- **MerchantStoreBrand** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/store/MerchantStoreBrand.java)
  methods: getSocialNetworks(): List<MerchantConfigEntity>; setSocialNetworks(List<MerchantConfigEntity>)
- **MerchantStoreEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/store/MerchantStoreEntity.java) : Serializable
  methods: getId(): int; setId(int); getCode(): String; setCode(String); getDefaultLanguage(): String; setDefaultLanguage(String); getName(): String; setName(String); getCurrency(): String; setCurrency(String); getInBusinessSince(): String; setInBusinessSince(String); getEmail(): String; setEmail(String); getTemplate(): String; setTemplate(String); isCurrencyFormatNational(): boolean; setCurrencyFormatNational(boolean); getPhone(): String; setPhone(String); isUseCache(): boolean; setUseCache(boolean); getDimension(): MeasureUnit; setDimension(MeasureUnit); getWeight(): WeightUnit; setWeight(WeightUnit); isRetailer(): boolean; setRetailer(boolean)
- **PersistableBrand** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/store/PersistableBrand.java) : MerchantStoreBrand
- **PersistableMerchantStore** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/store/PersistableMerchantStore.java) : MerchantStoreEntity
  methods: getSupportedLanguages(): List<String>; setSupportedLanguages(List<String>); getAddress(): PersistableAddress; setAddress(PersistableAddress); getRetailerStore(): String; setRetailerStore(String)
- **ReadableBrand** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/store/ReadableBrand.java) : MerchantStoreBrand
  methods: getLogo(): ReadableImage; setLogo(ReadableImage)
- **ReadableMerchantStore** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/store/ReadableMerchantStore.java) : MerchantStoreEntity, ReadableAuditable, Serializable
  methods: getCurrentUserLanguage(): String; setCurrentUserLanguage(String); getAddress(): ReadableAddress; setAddress(ReadableAddress); getLogo(): ReadableImage; setLogo(ReadableImage); setReadableAudit(ReadableAudit); getReadableAudit(): ReadableAudit; getParent(): ReadableMerchantStore; setParent(ReadableMerchantStore); getSupportedLanguages(): List<ReadableLanguage>; setSupportedLanguages(List<ReadableLanguage>)
- **ReadableMerchantStoreList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/store/ReadableMerchantStoreList.java) : ReadableList
  methods: getData(): List<ReadableMerchantStore>; setData(List<ReadableMerchantStore>)
- **Configs** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/system/Configs.java)
  methods: getFacebook(): String; setFacebook(String); getPinterest(): String; setPinterest(String); getGa(): String; setGa(String); getInstagram(): String; setInstagram(String); isAllowOnlinePurchase(): boolean; setAllowOnlinePurchase(boolean); isDisplaySearchBox(): boolean; setDisplaySearchBox(boolean); isDisplayContactUs(): boolean; setDisplayContactUs(boolean); isDisplayShipping(): boolean; setDisplayShipping(boolean); isDisplayCustomerSection(): boolean; setDisplayCustomerSection(boolean); isDisplayAddToCartOnFeaturedItems(): boolean; setDisplayAddToCartOnFeaturedItems(boolean); isDisplayCustomerAgreement(): boolean; setDisplayCustomerAgreement(boolean); isDisplayPagesMenu(): boolean; setDisplayPagesMenu(boolean)
- **IntegrationModuleConfiguration** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/system/IntegrationModuleConfiguration.java) : IntegrationModuleEntity
  methods: isDefaultSelected(): boolean; setDefaultSelected(boolean); getIntegrationKeys(): Map<String, String>; setIntegrationKeys(Map<String, String>); getIntegrationOptions(): Map<String, List<String>>; setIntegrationOptions(Map<String, List<String>>); getRequiredKeys(): List<String>; setRequiredKeys(List<String>); getConfigurable(): String; setConfigurable(String)
- **IntegrationModuleEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/system/IntegrationModuleEntity.java) : Serializable
  methods: getCode(): String; setCode(String); isActive(): boolean; setActive(boolean)
- **IntegrationModuleSummaryEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/system/IntegrationModuleSummaryEntity.java) : IntegrationModuleEntity
  methods: getRequiredKeys(): List<String>; setRequiredKeys(List<String>); getImage(): String; setImage(String); isConfigured(): boolean; setConfigured(boolean); getBinaryImage(): String; setBinaryImage(String); getConfigurable(): String; setConfigurable(String)
- **system.Optin** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/system/Optin.java) : Entity
- **OptinEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/system/OptinEntity.java) : system.Optin
  methods: getStartDate(): Date; setStartDate(Date); getEndDate(): Date; setEndDate(Date); getStore(): String; setStore(String); getCode(): String; setCode(String); getDescription(): String; setDescription(String); getOptinType(): String; setOptinType(String)
- **PersistableOptin** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/system/PersistableOptin.java) : OptinEntity
- **ReadableOptin** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/system/ReadableOptin.java) : OptinEntity
- **PersistableTaxClass** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/PersistableTaxClass.java) : TaxClassEntity
- **PersistableTaxRate** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/PersistableTaxRate.java) : TaxRateEntity
  methods: getRate(): BigDecimal; setRate(BigDecimal); getStore(): String; setStore(String); getZone(): String; setZone(String); getCountry(): String; setCountry(String); getDescriptions(): List<TaxRateDescription>; setDescriptions(List<TaxRateDescription>); getTaxClass(): String; setTaxClass(String)
- **ReadableTaxClass** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/ReadableTaxClass.java) : TaxClassEntity
- **ReadableTaxRate** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/ReadableTaxRate.java) : TaxRateEntity
  methods: getTaxClass(): ReadableTaxClass; setTaxClass(ReadableTaxClass); getDescription(): ReadableTaxRateDescription; setDescription(ReadableTaxRateDescription); getRate(): String; setRate(String); getStore(): String; setStore(String); getZone(): String; setZone(String); getCountry(): String; setCountry(String)
- **ReadableTaxRateDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/ReadableTaxRateDescription.java) : NamedEntity
- **ReadableTaxRateFull** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/ReadableTaxRateFull.java) : TaxRateEntity
  methods: getDescriptions(): List<ReadableTaxRateDescription>; setDescriptions(List<ReadableTaxRateDescription>)
- **TaxClassEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/TaxClassEntity.java) : Entity
  methods: getStore(): String; setStore(String); getCode(): String; setCode(String); getName(): String; setName(String)
- **tax.TaxRateDescription** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/TaxRateDescription.java) : NamedEntity
- **TaxRateEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/TaxRateEntity.java) : Entity
  methods: getPriority(): int; setPriority(int); getCode(): String; setCode(String)
- **PersistableUser** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/user/PersistableUser.java) : UserEntity
  methods: getUserName(): String; setUserName(String); getPassword(): String; setPassword(String); getGroups(): List<PersistableGroup>; setGroups(List<PersistableGroup>); getStore(): String; setStore(String); isActive(): boolean; setActive(boolean); getRepeatPassword(): String; setRepeatPassword(String)
- **ReadableUser** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/user/ReadableUser.java) : UserEntity
  methods: getGroups(): List<ReadableGroup>; setGroups(List<ReadableGroup>); getLastAccess(): String; setLastAccess(String); getLoginTime(): String; setLoginTime(String); getMerchant(): String; setMerchant(String); getPermissions(): List<ReadablePermission>; setPermissions(List<ReadablePermission>); getUserName(): String; setUserName(String); isActive(): boolean; setActive(boolean)
- **ReadableUserList** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/user/ReadableUserList.java) : ReadableList
  methods: getData(): List<ReadableUser>; setData(List<ReadableUser>)
- **user.User** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/user/User.java) : Entity, Serializable — Admin users
- **UserEntity** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/user/UserEntity.java) : user.User
  methods: getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String); getEmailAddress(): String; setEmailAddress(String); getDefaultLanguage(): String; setDefaultLanguage(String); isActive(): boolean; setActive(boolean); getUserName(): String; setUserName(String)
- **UserPassword** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/model/user/UserPassword.java) : Serializable — Object containing password information for change password request
  methods: getPassword(): String; setPassword(String); getChangePassword(): String; setChangePassword(String)
- **PersistableAuditAspect** (config class, sm-shop/src/main/java/com/salesmanager/shop/populator/PersistableAuditAspect.java) — Create audit section
  methods: afterReturning(JoinPoint, Object)
- **PersistableCategoryPopulator** (component class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/PersistableCategoryPopulator.java) : AbstractDataPopulator
  methods: setCategoryService(CategoryService); getCategoryService(): CategoryService; setLanguageService(LanguageService); getLanguageService(): LanguageService; populate(PersistableCategory, Category, MerchantStore, Language): Category
- **PersistableProductImagePopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/PersistableProductImagePopulator.java) : AbstractDataPopulator
  methods: populate(PersistableImage, ProductImage, MerchantStore, Language): ProductImage; getProduct(): Product; setProduct(Product)
- **PersistableProductOptionPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/PersistableProductOptionPopulator.java) : AbstractDataPopulator
  methods: getLanguageService(): LanguageService; setLanguageService(LanguageService); populate(PersistableProductOption, ProductOption, MerchantStore, Language): ProductOption
- **PersistableProductOptionValuePopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/PersistableProductOptionValuePopulator.java) : AbstractDataPopulator — Converts a PersistableProductOptionValue to a ProductOptionValue model object
  methods: getLanguageService(): LanguageService; setLanguageService(LanguageService); populate(PersistableProductOptionValue, ProductOptionValue, MerchantStore, Language): ProductOptionValue
- **PersistableProductReviewPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/PersistableProductReviewPopulator.java) : AbstractDataPopulator
  methods: getLanguageService(): LanguageService; setLanguageService(LanguageService); populate(PersistableProductReview, ProductReview, MerchantStore, Language): ProductReview; getCustomerService(): CustomerService; setCustomerService(CustomerService); getProductService(): ProductService; setProductService(ProductService)
- **ReadableCategoryPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableCategoryPopulator.java) : AbstractDataPopulator
  methods: populate(Category, ReadableCategory, MerchantStore, Language): ReadableCategory
- **ReadableFinalPricePopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableFinalPricePopulator.java) : AbstractDataPopulator
  methods: getPricingService(): PricingService; setPricingService(PricingService); populate(FinalPrice, ReadableProductPrice, MerchantStore, Language): ReadableProductPrice
- **ReadableProductPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableProductPopulator.java) : AbstractDataPopulator
  methods: getimageUtils(): ImageFilePath; setimageUtils(ImageFilePath); getPricingService(): PricingService; setPricingService(PricingService); populate(Product, ReadableProduct, MerchantStore, Language): ReadableProduct
- **ReadableProductPricePopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableProductPricePopulator.java) : AbstractDataPopulator
  methods: getPricingService(): PricingService; setPricingService(PricingService); populate(ProductPrice, ReadableProductPrice, MerchantStore, Language): ReadableProductPrice
- **catalog.ReadableProductReviewPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableProductReviewPopulator.java) : AbstractDataPopulator
  methods: populate(ProductReview, ReadableProductReview, MerchantStore, Language): ReadableProductReview
- **CustomerBillingAddressPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/CustomerBillingAddressPopulator.java) : AbstractDataPopulator
  methods: populate(Customer, Address, MerchantStore, Language): Address
- **CustomerDeliveryAddressPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/CustomerDeliveryAddressPopulator.java) : AbstractDataPopulator
  methods: populate(Customer, Address, MerchantStore, Language): Address
- **CustomerEntityPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/CustomerEntityPopulator.java) : AbstractDataPopulator — <p> CustomerEntityPopulator will help to populate {@link CustomerEntity} from {@link Customer} CustomerEntity will be used to show data on the UI side. </p>
  methods: populate(Customer, CustomerEntity, MerchantStore, Language): CustomerEntity
- **CustomerOptionPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/CustomerOptionPopulator.java) — Used in the admin section
- **CustomerPopulator** (component class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/CustomerPopulator.java) : AbstractDataPopulator
  methods: populate(PersistableCustomer, Customer, MerchantStore, Language): Customer — Creates a Customer entity ready to be saved
- **PersistableCustomerBillingAddressPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/PersistableCustomerBillingAddressPopulator.java) : AbstractDataPopulator
  methods: populate(Address, Customer, MerchantStore, Language): Customer
- **PersistableCustomerOptionPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/PersistableCustomerOptionPopulator.java) : AbstractDataPopulator
  methods: populate(PersistableCustomerOption, CustomerOption, MerchantStore, Language): CustomerOption; setLanguageService(LanguageService); getLanguageService(): LanguageService
- **PersistableCustomerOptionValuePopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/PersistableCustomerOptionValuePopulator.java) : AbstractDataPopulator
  methods: populate(PersistableCustomerOptionValue, CustomerOptionValue, MerchantStore, Language): CustomerOptionValue; setLanguageService(LanguageService); getLanguageService(): LanguageService
- **PersistableCustomerPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/PersistableCustomerPopulator.java) : AbstractDataPopulator
  methods: populate(Customer, PersistableCustomer, MerchantStore, Language): PersistableCustomer
- **PersistableCustomerReviewPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/PersistableCustomerReviewPopulator.java) : AbstractDataPopulator
  methods: getLanguageService(): LanguageService; setLanguageService(LanguageService); populate(PersistableCustomerReview, CustomerReview, MerchantStore, Language): CustomerReview; getCustomerService(): CustomerService; setCustomerService(CustomerService)
- **PersistableCustomerShippingAddressPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/PersistableCustomerShippingAddressPopulator.java) : AbstractDataPopulator
  methods: populate(Address, Customer, MerchantStore, Language): Customer
- **ReadableCustomerDeliveryAddressPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/ReadableCustomerDeliveryAddressPopulator.java) : AbstractDataPopulator
  methods: populate(Delivery, ReadableDelivery, MerchantStore, Language): ReadableDelivery; getCountryService(): CountryService; setCountryService(CountryService); getZoneService(): ZoneService; setZoneService(ZoneService)
- **ReadableCustomerList** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/ReadableCustomerList.java) : ReadableList
  methods: getCustomers(): List<ReadableCustomer>; setCustomers(List<ReadableCustomer>)
- **ReadableCustomerOptionPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/ReadableCustomerOptionPopulator.java)
- **ReadableCustomerPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/ReadableCustomerPopulator.java) : AbstractDataPopulator
  methods: populate(Customer, ReadableCustomer, MerchantStore, Language): ReadableCustomer
- **ReadableCustomerReviewPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/ReadableCustomerReviewPopulator.java) : AbstractDataPopulator
  methods: populate(CustomerReview, ReadableCustomerReview, MerchantStore, Language): ReadableCustomerReview
- **customer.ReadableProductReviewPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/customer/ReadableProductReviewPopulator.java) : AbstractDataPopulator
  methods: populate(CustomerReview, ReadableCustomerReview, MerchantStore, Language): ReadableCustomerReview
- **PersistableManufacturerPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/manufacturer/PersistableManufacturerPopulator.java) : AbstractDataPopulator
  methods: populate(PersistableManufacturer, Manufacturer, MerchantStore, Language): Manufacturer; setLanguageService(LanguageService); getLanguageService(): LanguageService
- **ReadableManufacturerPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/manufacturer/ReadableManufacturerPopulator.java) : AbstractDataPopulator
  methods: populate(com.salesmanager.core.model.catalog.product.manufacturer.Manufacturer, ReadableManufacturer, MerchantStore, Language): ReadableManufacturer
- **OrderProductPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/OrderProductPopulator.java) : AbstractDataPopulator
  methods: getProductAttributeService(): ProductAttributeService; setProductAttributeService(ProductAttributeService); getDigitalProductService(): DigitalProductService; setDigitalProductService(DigitalProductService); populate(ShoppingCartItem, OrderProduct, MerchantStore, Language): OrderProduct — Converts a ShoppingCartItem carried in the ShoppingCart to an OrderProduct that will be saved in the system; setProductService(ProductService); getProductService(): ProductService
- **PersistableOrderApiPopulator** (component class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/PersistableOrderApiPopulator.java) : AbstractDataPopulator
  methods: populate(PersistableOrder, Order, MerchantStore, Language): Order
- **PersistableOrderPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/PersistableOrderPopulator.java) : AbstractDataPopulator
  methods: populate(PersistableOrder, Order, MerchantStore, Language): Order; setProductService(ProductService); getProductService(): ProductService; setDigitalProductService(DigitalProductService); getDigitalProductService(): DigitalProductService; setProductAttributeService(ProductAttributeService); getProductAttributeService(): ProductAttributeService; getCustomerService(): CustomerService; setCustomerService(CustomerService); getCountryService(): CountryService; setCountryService(CountryService); getCurrencyService(): CurrencyService; setCurrencyService(CurrencyService); getZoneService(): ZoneService; setZoneService(ZoneService)
- **PersistableOrderProductPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/PersistableOrderProductPopulator.java) : AbstractDataPopulator
  methods: getProductAttributeService(): ProductAttributeService; setProductAttributeService(ProductAttributeService); getDigitalProductService(): DigitalProductService; setDigitalProductService(DigitalProductService); populate(PersistableOrderProduct, OrderProduct, MerchantStore, Language): OrderProduct — Converts a ShoppingCartItem carried in the ShoppingCart to an OrderProduct that will be saved in the system; setProductService(ProductService); getProductService(): ProductService
- **ReadableOrderPopulator** (component class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/ReadableOrderPopulator.java) : AbstractDataPopulator
  methods: populate(Order, ReadableOrder, MerchantStore, Language): ReadableOrder
- **ReadableOrderProductDownloadPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/ReadableOrderProductDownloadPopulator.java) : AbstractDataPopulator
  methods: populate(OrderProductDownload, ReadableOrderProductDownload, MerchantStore, Language): ReadableOrderProductDownload
- **ReadableOrderProductPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/ReadableOrderProductPopulator.java) : AbstractDataPopulator — Use mappers
  methods: getimageUtils(): ImageFilePath; setimageUtils(ImageFilePath); populate(OrderProduct, ReadableOrderProduct, MerchantStore, Language): ReadableOrderProduct; getProductService(): ProductService; setProductService(ProductService); getPricingService(): PricingService; setPricingService(PricingService)
- **ReadableOrderSummaryPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/ReadableOrderSummaryPopulator.java) : AbstractDataPopulator
  methods: populate(OrderTotalSummary, ReadableOrderTotalSummary, MerchantStore, Language): ReadableOrderTotalSummary; getPricingService(): PricingService; setPricingService(PricingService); getMessages(): LabelUtils; setMessages(LabelUtils)
- **ReadableOrderTotalPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/ReadableOrderTotalPopulator.java) : AbstractDataPopulator
  methods: populate(OrderTotal, ReadableOrderTotal, MerchantStore, Language): ReadableOrderTotal; getPricingService(): PricingService; setPricingService(PricingService); getMessages(): LabelUtils; setMessages(LabelUtils)
- **ReadableShippingSummaryPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/ReadableShippingSummaryPopulator.java) : AbstractDataPopulator
  methods: populate(ShippingSummary, ReadableShippingSummary, MerchantStore, Language): ReadableShippingSummary; getPricingService(): PricingService; setPricingService(PricingService)
- **ReadableShopOrderPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/ReadableShopOrderPopulator.java) : AbstractDataPopulator
  methods: populate(ShopOrder, ReadableShopOrder, MerchantStore, Language): ReadableShopOrder
- **ShoppingCartItemPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/ShoppingCartItemPopulator.java) : AbstractDataPopulator
  methods: populate(PersistableOrderProduct, ShoppingCartItem, MerchantStore, Language): ShoppingCartItem; setProductAttributeService(ProductAttributeService); getProductAttributeService(): ProductAttributeService; setProductService(ProductService); getProductService(): ProductService; setShoppingCartService(ShoppingCartService); getShoppingCartService(): ShoppingCartService
- **PersistablePaymentPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/transaction/PersistablePaymentPopulator.java) : AbstractDataPopulator
  methods: populate(PersistablePayment, Payment, MerchantStore, Language): Payment; getPricingService(): PricingService; setPricingService(PricingService)
- **PersistableTransactionPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/transaction/PersistableTransactionPopulator.java) : AbstractDataPopulator
  methods: populate(PersistableTransaction, Transaction, MerchantStore, Language): Transaction; getOrderService(): OrderService; setOrderService(OrderService); getPricingService(): PricingService; setPricingService(PricingService)
- **ReadableTransactionPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/order/transaction/ReadableTransactionPopulator.java) : AbstractDataPopulator
  methods: populate(Transaction, ReadableTransaction, MerchantStore, Language): ReadableTransaction; getOrderService(): OrderService; setOrderService(OrderService); getPricingService(): PricingService; setPricingService(PricingService)
- **ReadableCountryPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/references/ReadableCountryPopulator.java) : AbstractDataPopulator
  methods: populate(Country, ReadableCountry, MerchantStore, Language): ReadableCountry
- **ReadableZonePopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/references/ReadableZonePopulator.java) : AbstractDataPopulator
  methods: populate(Zone, ReadableZone, MerchantStore, Language): ReadableZone
- **ReadablePermissionPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/security/ReadablePermissionPopulator.java) : AbstractDataPopulator
  methods: populate(Permission, ReadablePermission, MerchantStore, Language): ReadablePermission
- **ShoppingCartDataPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/shoppingCart/ShoppingCartDataPopulator.java) : AbstractDataPopulator
  methods: getimageUtils(): ImageFilePath; setimageUtils(ImageFilePath); createTarget(): ShoppingCartData; getOrderService(): ShoppingCartCalculationService; getPricingService(): PricingService; populate(ShoppingCart, ShoppingCartData, MerchantStore, Language): ShoppingCartData; setPricingService(PricingService); setShoppingCartCalculationService(ShoppingCartCalculationService)
- **ShoppingCartModelPopulator** (service class, sm-shop/src/main/java/com/salesmanager/shop/populator/shoppingCart/ShoppingCartModelPopulator.java) : AbstractDataPopulator
  methods: getShoppingCartService(): ShoppingCartService; setShoppingCartService(ShoppingCartService); getProductService(): ProductService; setProductService(ProductService); getProductAttributeService(): ProductAttributeService; setProductAttributeService(ProductAttributeService); populate(ShoppingCartData, ShoppingCart, MerchantStore, Language): ShoppingCart; getCustomer(): Customer; setCustomer(Customer)
- **PersistableMerchantStorePopulator** (component class, sm-shop/src/main/java/com/salesmanager/shop/populator/store/PersistableMerchantStorePopulator.java) : AbstractDataPopulator
  methods: populate(PersistableMerchantStore, MerchantStore, MerchantStore, Language): MerchantStore; getZoneService(): ZoneService; setZoneService(ZoneService); getCountryService(): CountryService; setCountryService(CountryService); getLanguageService(): LanguageService; setLanguageService(LanguageService); getCurrencyService(): CurrencyService; setCurrencyService(CurrencyService)
- **ReadableMerchantStorePopulator** (component class, sm-shop/src/main/java/com/salesmanager/shop/populator/store/ReadableMerchantStorePopulator.java) : AbstractDataPopulator — Populates MerchantStore core entity model object
  methods: populate(MerchantStore, ReadableMerchantStore, MerchantStore, Language): ReadableMerchantStore
- **ReadableMerchantStorePopulatorWithDetails** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/store/ReadableMerchantStorePopulatorWithDetails.java) : ReadableMerchantStorePopulator — Populates MerchantStore core entity model object with more complete details than the traditional ReadableMerchantStorePopulator
  methods: populate(MerchantStore, ReadableMerchantStore, MerchantStore, Language): ReadableMerchantStore
- **ReadableOptinPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/system/ReadableOptinPopulator.java) : AbstractDataPopulator
  methods: populate(Optin, ReadableOptin, MerchantStore, Language): ReadableOptin
- **PersistableUserPopulator** (component class, sm-shop/src/main/java/com/salesmanager/shop/populator/user/PersistableUserPopulator.java) : AbstractDataPopulator
  methods: populate(PersistableUser, User, MerchantStore, Language): User
- **ReadableUserPopulator** (other class, sm-shop/src/main/java/com/salesmanager/shop/populator/user/ReadableUserPopulator.java) : AbstractDataPopulator — Converts user model to readable user
  methods: populate(User, ReadableUser, MerchantStore, Language): ReadableUser
- **DefaultController** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/DefaultController.java)
  methods: version(Model): String
- **ConstraintException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/ConstraintException.java) : GenericRuntimeException
- **ConversionRuntimeException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/ConversionRuntimeException.java) : GenericRuntimeException
- **ErrorEntity** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/ErrorEntity.java)
  methods: getErrorCode(): String; setErrorCode(String); getMessage(): String; setMessage(String)
- **FileUploadExceptionAdvice** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/FileUploadExceptionAdvice.java)
  methods: handleFileException(Exception): ErrorEntity
- **GenericRuntimeException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/GenericRuntimeException.java) : RuntimeException
  methods: getErrorCode(): String; setErrorCode(String); getErrorMessage(): String; setErrorMessage(String)
- **OperationNotAllowedException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/OperationNotAllowedException.java) : ServiceRuntimeException
- **ResourceNotFoundException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/ResourceNotFoundException.java) : ServiceRuntimeException
- **RestApiException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestApiException.java) : GenericRuntimeException
- **RestErrorHandler** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java)
  methods: handleServiceException(Exception): ErrorEntity; handleServiceException(ServiceRuntimeException): ErrorEntity — Generic exception serviceException handler; handleServiceException(ConversionRuntimeException): ErrorEntity; handleServiceException(ResourceNotFoundException): ErrorEntity; handleServiceException(UnauthorizedException): ErrorEntity; handleRestApiException(RestApiException): ErrorEntity
- **ServiceRuntimeException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/ServiceRuntimeException.java) : GenericRuntimeException
- **UnauthorizedException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/UnauthorizedException.java) : GenericRuntimeException
- **StoreContactRESTController** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java) — Rest services for sending contact
  methods: store(String, HttpServletRequest, HttpServletResponse): AjaxResponse; contact(String, ContactForm, HttpServletRequest, HttpServletResponse): AjaxResponse
- **SystemRESTController** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java) — Rest services for the system configuration
  methods: createOrUpdateModule(String, HttpServletRequest, HttpServletResponse): AjaxResponse — Creates or updates a configuration module. A JSON has to be created on the client side which represents an object that will create a new module (payment, shipping ...) which can be used and configured from the administration tool. Here is a; createOptin(String, HttpServletRequest, HttpServletResponse): AjaxResponse; deleteOptin(String, HttpServletRequest, HttpServletResponse): AjaxResponse; createOptinCustomer(String, HttpServletRequest, HttpServletResponse): AjaxResponse
- **CatalogApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java)
  methods: getCatalogs(MerchantStore, Language, Optional<String>, Integer, Integer): ReadableEntityList<ReadableCatalog>; exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; createCatalog(PersistableCatalog, MerchantStore, Language): ReadableCatalog; updateCatalog(Long, PersistableCatalog, MerchantStore, Language); getCatalog(Long, MerchantStore, Language): ReadableCatalog; deleteCatalog(Long, MerchantStore, Language); addCatalogEntry(Long, PersistableCatalogCategoryEntry, MerchantStore, Language): ReadableCatalogCategoryEntry; removeCatalogEntry(Long, Long, MerchantStore, Language); getCatalogEntry(Long, MerchantStore, Language, Integer, Integer, HttpServletRequest): ReadableEntityList<ReadableCatalogCategoryEntry>
- **CategoryApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java)
  methods: get(Long, MerchantStore, Language): ReadableCategory; getByfriendlyUrl(String, MerchantStore, Language): ReadableCategory; exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; list(List<String>, String, MerchantStore, Language, Integer, Integer): ReadableCategoryList — Get all category starting from root filter can be used for filtering on fields only featured is supported; list(Long, MerchantStore, Language): ReadableCategoryList; create(PersistableCategory, MerchantStore, Language): PersistableCategory; update(Long, PersistableCategory, MerchantStore): PersistableCategory; updateVisible(Long, PersistableCategory, MerchantStore); move(Long, Long, MerchantStore); delete(Long, MerchantStore)
- **CacheApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/CacheApi.java)
  methods: clearCache(String, String): ResponseEntity<String>
- **ConfigurationsApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java)
  methods: create(MerchantStore, Language): Void — Configurations of modules; listPaymentConfigurations(MerchantStore, Language): List<ReadableConfiguration> — Configurations of payment modules; listShippingConfigurations(MerchantStore, Language): List<ReadableConfiguration> — Configurations of shipping modules
- **ContentAdministrationApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java) — Administration tool dedicated api
  methods: list(String, MerchantStore, Language): List<ImageFile> — Works with ng-file-man client; folder(String, MerchantStore, Language): ContentFolder; upload(MultipartFile, String, String, Long, String, Integer, Integer, MerchantStore, Language): FileStatus — works with file manager (javascript client); download(String, MerchantStore, Language): String; rename(String, String, MerchantStore, Language): FileStatus; remove(String, MerchantStore, Language): FileStatus
- **ContentAdministrationApi.FileStatus** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java) : Serializable
  methods: isSuccess(): boolean; setSuccess(boolean); getError(): String; setError(String); isPreventRetry(): boolean; setPreventRetry(boolean)
- **ContentAdministrationApi.ImageFile** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java) : Serializable
  methods: getUrl(): String; setUrl(String); getName(): String; setName(String); getSize(): String; setSize(String); isDir(): boolean; setDir(boolean); getPath(): String; setPath(String); getId(): String; setId(String)
- **ContentApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java)
  methods: pages(MerchantStore, Language, int, int): ReadableEntityList<ReadableContentPage> — List content pages; pagesSummary(MerchantStore, Language): List<ReadableContentBox>; boxes(MerchantStore, Language, int, int): ReadableEntityList<ReadableContentBox> — List all boxes; page(String, MerchantStore, Language): ReadableContentPage — List specific content box; pageByName(String, MerchantStore, Language): ReadableContentPage — Get content page by name; createBox(PersistableContentBox, MerchantStore, Language): Entity — Create content box; boxExists(String, MerchantStore, Language): EntityExists; pageExists(String, MerchantStore, Language): EntityExists; createPage(PersistableContentPage, MerchantStore, Language): Entity — Create content page; deletePage(Long, MerchantStore, Language) — Delete content page; deleteBox(Long, MerchantStore, Language) — Delete content box; updatePage(PersistableContentPage, Long, MerchantStore, Language); updateBox(PersistableContentBox, Long, MerchantStore, Language); content(String, MerchantStore, Language): ReadableContentFull; contents(MerchantStore, Language): List<ReadableContentEntity>; manageBoxByCode(String, MerchantStore, Language): ReadableContentBox; getBoxByCode(String, MerchantStore, Language): ReadableContentBox; addFolder(String, String, MerchantStore, Language); images(MerchantStore, Language, String, HttpServletRequest, HttpServletResponse): ContentFolder; upload(MultipartFile, MerchantStore, Language) — Need type, name and entity; uploadMultipleFiles(MultipartFile[], MerchantStore, Language); updatePage(Long, PersistableContentEntity, MerchantStore, Language); deleteContent(Long, MerchantStore) — Deletes a content from CMS; deleteFile(ContentName, MerchantStore, Language) — Deletes a file from CMS
- **AuthenticateCustomerApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java)
  config: authToken.header
  methods: register(PersistableCustomer, MerchantStore, Language): ResponseEntity<?> — Create new customer for a given MerchantStore, then authenticate that customer; authenticate(AuthenticationRequest): ResponseEntity<?> — Authenticate a customer using username & password; refreshToken(HttpServletRequest): ResponseEntity<?>; changePassword(PasswordRequest, HttpServletRequest): ResponseEntity<?>
- **CustomerApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java)
  methods: create(MerchantStore, Language, PersistableCustomer): ReadableCustomer — Create new customer for a given MerchantStore; update(Long, MerchantStore, PersistableCustomer): PersistableCustomer; updateAddress(Long, MerchantStore, PersistableCustomer); delete(Long, MerchantStore); list(Integer, Integer, MerchantStore, Language): ReadableCustomerList — Get all customers; get(Long, MerchantStore, Language): ReadableCustomer; getAuthUser(MerchantStore, Language, HttpServletRequest): ReadableCustomer — Get logged in customer profile; updateAuthUserAddress(MerchantStore, PersistableCustomer, HttpServletRequest); update(MerchantStore, PersistableCustomer, HttpServletRequest): PersistableCustomer; delete(MerchantStore, Language, HttpServletRequest)
- **CustomerNewsletterApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java) — Optin a customer to newsletter
  methods: create(PersistableCustomerOptin, MerchantStore, Language) — Create new optin; update(String, PersistableCustomer, HttpServletRequest, HttpServletResponse); delete(String, HttpServletRequest, HttpServletResponse): ResponseEntity<Void>
- **CustomerReviewApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java)
  methods: create(Long, PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview — Reviews made for a given customer; getAll(Long, MerchantStore, Language): List<ReadableCustomerReview>; update(Long, Long, PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; delete(Long, Long, MerchantStore, Language)
- **ResetCustomerPasswordApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java)
  methods: passwordResetRequest(MerchantStore, Language, ResetPasswordRequest) — Request a reset password token; passwordResetVerify(String, String, MerchantStore, Language) — Verify a password token; changePassword(PasswordRequest, String, String, MerchantStore, Language, HttpServletRequest) — Change password
- **MarketPlaceApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java)
  methods: marketPlace(String, String): ReadableMarketPlace — Get a marketplace from storeCode returns market place details and merchant store; signup(SignupStore, Language); storeSignupVerify(String, String, MerchantStore, Language)
- **OrderApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java)
  methods: list(Long, Integer, Integer, MerchantStore, Language, HttpServletResponse): ReadableOrderList — Get a list of orders for a given customer accept request parameter 'start' start index for count accept request parameter 'max' maximum number count, otherwise returns all Used for administrators; list(Integer, Integer, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableOrderList — List orders for authenticated customers; list(Integer, Integer, String, Long, String, String, String, MerchantStore, Language): ReadableOrderList — This method returns list of all the orders for a store.This is not bound to any specific stores and will get list of all the orders available for this instance; get(Long, MerchantStore, Language): ReadableOrder — Order details; getOrder(Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableOrder — Get a given order by id; checkout(String, PersistableOrder, MerchantStore, Language, HttpServletRequest, HttpServletResponse, Locale): ReadableOrderConfirmation — Action for performing a checkout on a given shopping cart; checkout(String, PersistableAnonymousOrder, MerchantStore, Language): ReadableOrderConfirmation — Main checkout resource that will complete the order flow; updateOrderCustomer(Long, PersistableCustomer, MerchantStore, Language); updateOrderStatus(Long, String, MerchantStore, Language)
- **OrderPaymentApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java)
  methods: init(PersistablePayment, String, MerchantStore, Language): ReadableTransaction; init(PersistablePayment, String, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableTransaction; nextTransaction(Long, MerchantStore, Language): String; listTransactions(Long, MerchantStore, Language): List<ReadableTransaction>; listCapturableOrders(LocalDate, LocalDate, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableOrderList — An order can be pre-authorized but un captured. This metho returns all order subject to be capturable For a given time frame; capturePayment(Long, MerchantStore, Language): ReadableTransaction — Capture payment transaction for a given order id; refundPayment(Long, MerchantStore, Language): ReadableTransaction — Refund payment; authorizePayment(Long, MerchantStore, Language): ReadableTransaction — Capture payment
- **OrderShippingApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderShippingApi.java)
  methods: shipping(String, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableShippingSummary — Get shipping quote for a given shopping cart; shipping(String, AddressLocation, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableShippingSummary — Get shipping quote based on postal code
- **OrderStatusHistoryApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderStatusHistoryApi.java)
  methods: list(Long, MerchantStore, Language): List<ReadableOrderStatusHistory>; create(Long, PersistableOrderStatusHistory, MerchantStore, Language)
- **OrderTotalApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderTotalApi.java)
  methods: payment(Long, Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableOrderTotalSummary — This service calculates order total for a given shopping cart This method takes in consideration any applicable sales tax An optional request parameter accepts a quote id that was received using shipping api; calculateTotal(String, Long, MerchantStore, Language, HttpServletResponse): ReadableOrderTotalSummary — Public api
- **PaymentApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java) — This API is for payment modules configurations. For payment of orders see order
  methods: paymentModules(MerchantStore, Language): List<IntegrationModuleSummaryEntity> — Get available payment modules; configure(IntegrationModuleConfiguration, MerchantStore); paymentModule(String, MerchantStore, Language): IntegrationModuleConfiguration — Get merchant payment module details
- **ProductApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java) — API to create, read, update and delete a Product API.
  methods: create(PersistableProduct, MerchantStore, Language): Entity — Create product; update(Long, PersistableProduct, MerchantStore, HttpServletRequest, HttpServletResponse); update(Long, LightPersistableProduct, MerchantStore, Language) — updates price quantity *; delete(Long, MerchantStore, Language); list(String, Long, String, String, Long, List<Long>, String, Long, Integer, String, Integer, String, Boolean, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableProductList — List products Filtering product lists based on product option and option value ?category=1 &manufacturer=2 &type=... &lang=en|fr NOT REQUIRED, will use request language &start=0 NOT REQUIRED, can be used for pagination &count=10 NOT REQUIRE; getByfriendlyUrl(String, String, MerchantStore, Language, HttpServletResponse): ReadableProduct — API for getting a product; exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; addProductToCategory(Long, Long, MerchantStore, Language, HttpServletResponse); removeProductFromCategory(Long, Long, MerchantStore, Language); changeProductOrder(Long, Integer, MerchantStore, Language) — Change product sort order
- **ProductAttributeOptionApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java)
  methods: createOption(PersistableProductOptionEntity, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableProductOptionEntity; optionExists(String, MerchantStore, Language): ResponseEntity<EntityExists>; optionValueExists(String, MerchantStore, Language): ResponseEntity<EntityExists>; createOptionValue(PersistableProductOptionValue, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableProductOptionValue; addOptionValueImage(Long, MultipartFile, MerchantStore, Language, HttpServletRequest, HttpServletResponse); removeOptionValueImage(Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse); getOption(Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableProductOptionEntity; getOptionValue(Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableProductOptionValue; updateOption(PersistableProductOptionEntity, Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse); deleteOption(Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse); updateOptionValue(Long, PersistableProductOptionValue, MerchantStore, Language, HttpServletRequest, HttpServletResponse); deleteOptionValue(Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse); options(MerchantStore, Language, String, Integer, Integer): ReadableProductOptionList; optionsValues(MerchantStore, Language, String, Integer, Integer): ReadableProductOptionValueList; attributes(Long, MerchantStore, Language, Integer, Integer): ReadableProductAttributeList — Product attributes; getAttribute(Long, Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableProductAttributeEntity; createAttribute(Long, PersistableProductAttribute, MerchantStore, Language, HttpServletRequest, HttpServletResponse): Entity; createAttributes(Long, List<PersistableProductAttribute>, MerchantStore, Language): List<CodeEntity> — Create multiple attributes; updateAttribute(Long, PersistableProductAttribute, Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse); deleteAttribute(Long, Long, MerchantStore, Language, HttpServletRequest, HttpServletResponse)
- **ProductGroupApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java) — Used for product grouping such as featured items
  methods: creteGroup(ProductGroup, MerchantStore, Language, HttpServletResponse): ProductGroup; updateGroup(ProductGroup, String, MerchantStore, Language, HttpServletResponse); list(MerchantStore, Language, HttpServletResponse): java.util.List<ProductGroup>; getProductItemsByGroup(String, MerchantStore, Language, HttpServletResponse): ReadableProductList — Query for a product group public/product/group/{code}?lang=fr|en no lang it will take session lang or default store lang code can be any code used while creating product group, defeult being FEATURED; addProductToGroup(Long, String, MerchantStore, Language, HttpServletResponse): ReadableProductList; removeProductFromGroup(Long, String, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableProductList; deleteGroup(String, MerchantStore, Language, HttpServletResponse)
- **ProductImageApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java)
  methods: uploadImage(Long, MultipartFile[], Integer, boolean, MerchantStore, Language) — To be used with MultipartFile; deleteImage(Long, HttpServletRequest, HttpServletResponse); deleteImage(Long, Long, NameEntity, MerchantStore, Language); images(Long, MerchantStore, Language): List<ReadableImage> — Get product images; imageDetails(Long, Long, Integer, MerchantStore, Language) — Patch image (change position)
- **ProductInventoryApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java)
  methods: create(Long, PersistableInventory, MerchantStore, Language): ReadableInventory; update(Long, Long, PersistableInventory, MerchantStore, Language); delete(Long, Long, MerchantStore, Language); getBySku(String, MerchantStore, Language, Integer, Integer): ReadableEntityList<ReadableInventory>; getByProductId(Long, MerchantStore, Language, Integer, Integer): ReadableEntityList<ReadableInventory>
- **ProductManufacturerApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java) — Manufacturer management Collection, Manufacturer ...
  methods: create(PersistableManufacturer, MerchantStore, Language, HttpServletResponse): PersistableManufacturer — Method for creating a manufacturer; get(Long, MerchantStore, Language, HttpServletResponse): ReadableManufacturer; listByStore(MerchantStore, Language, String, Integer, Integer): ReadableManufacturerList; list(MerchantStore, Language, String, Integer, Integer): ReadableManufacturerList; exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; update(Long, PersistableManufacturer, MerchantStore, Language, HttpServletRequest, HttpServletResponse); delete(Long, MerchantStore, Language, HttpServletResponse); list(Long, MerchantStore, Language, HttpServletResponse): List<ReadableManufacturer>
- **ProductPriceApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java) — Use inventory
  methods: save(String, Long, PersistableProductPrice, MerchantStore, Language): Entity; save(String, PersistableProductPrice, MerchantStore, Language): Entity; edit(String, Long, Long, PersistableProductPrice, MerchantStore, Language); get(String, Long, PersistableProductPrice, MerchantStore, Language): ReadableProductPrice; list(String, Long, MerchantStore, Language): List<ReadableProductPrice>; list(String, MerchantStore, Language): List<ReadableProductPrice>; delete(String, Long, MerchantStore, Language)
- **ProductPropertySetApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java)
  methods: create(PersistableProductOptionSet, MerchantStore, Language); exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; get(Long, MerchantStore, Language): ReadableProductOptionSet; update(PersistableProductOptionSet, Long, MerchantStore, Language); delete(Long, MerchantStore, Language); list(MerchantStore, Language, String): List<ReadableProductOptionSet> — Get property set by store filter by product type
- **ProductRelationshipApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductRelationshipApi.java)
  methods: getAll(Long, MerchantStore, Language, HttpServletResponse): List<ReadableProduct>
- **ProductReviewApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java)
  methods: create(Long, PersistableProductReview, MerchantStore, Language, HttpServletRequest, HttpServletResponse): PersistableProductReview; getAll(Long, MerchantStore, Language, HttpServletResponse): List<ReadableProductReview>; update(Long, Long, PersistableProductReview, MerchantStore, Language, HttpServletRequest, HttpServletResponse): PersistableProductReview; delete(Long, Long, MerchantStore, Language, HttpServletResponse)
- **ProductTypeApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java) — API to create, read, update and delete a Product API to create Manufacturer
  methods: list(int, int, MerchantStore, Language): ReadableProductTypeList; get(Long, MerchantStore, Language): ReadableProductType; exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; create(PersistableProductType, MerchantStore, Language): Entity; update(PersistableProductType, Long, MerchantStore, Language); delete(Long, MerchantStore, Language)
- **ReferencesApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java) — Get system Language, Country and Currency objects
  methods: getLanguages(): List<Language> — Search languages by language code private/languages returns everything; getCountry(Language, HttpServletRequest): List<ReadableCountry> — Returns a country with zones (provinces, states) supports language set in parameter ?lang=en|fr|ru...; getZones(String, Language, HttpServletRequest): List<ReadableZone>; getCurrency(): List<Currency> — Currency; measures(): SizeReferences
- **SearchApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/search/SearchApi.java) — Api for searching shopizer catalog based on search term when filtering products based on product attribute is required, see /api/v1/product
  methods: search(SearchProductRequest, MerchantStore, Language): List<SearchItem> — Search products from underlying elastic search; autocomplete(SearchProductRequest, MerchantStore, Language): ValueList
- **SecurityApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java) — Api for managing security
  methods: listPermissions(String): List<ReadablePermission>; permissions(): List<ReadablePermission> — Permissions Requires service user authentication; groups(): List<ReadableGroup> — Load groups Requires service user authentication
- **ShippingConfigurationApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java)
  methods: shippingOrigin(MerchantStore, Language): ReadableAddress; saveShippingOrigin(PersistableAddress, MerchantStore, Language); listPackages(MerchantStore, Language): List<PackageDetails>; getPackage(String, MerchantStore, Language): PackageDetails; createPackage(PackageDetails, MerchantStore, Language); updatePackage(String, PackageDetails, MerchantStore, Language); deletePackage(String, MerchantStore, Language); shippingModules(MerchantStore, Language): List<IntegrationModuleSummaryEntity> — Get available shipping modules; shippingModule(String, MerchantStore, Language): IntegrationConfiguration — Get merchant shipping module details; configure(IntegrationModuleConfiguration, MerchantStore)
- **ShippingExpeditionApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java)
  methods: expedition(MerchantStore, Language): ExpeditionConfiguration; getCountry(MerchantStore, Language): List<ReadableCountry>; saveExpedition(ExpeditionConfiguration, MerchantStore, Language)
- **ShoppingCartApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java)
  methods: addToCart(PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart; modifyCart(String, PersistableShoppingCartItem, MerchantStore, Language, HttpServletResponse): ResponseEntity<ReadableShoppingCart>; modifyCart(String, String, MerchantStore, Language, HttpServletResponse): ResponseEntity<ReadableShoppingCart>; modifyCart(String, PersistableShoppingCartItem[], MerchantStore, Language): ResponseEntity<ReadableShoppingCart>; getByCode(String, MerchantStore, Language, HttpServletResponse): ReadableShoppingCart; addToCart(Long, PersistableShoppingCartItem, MerchantStore, Language, HttpServletResponse): ReadableShoppingCart; getByCustomer(Long, Optional<String>, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableShoppingCart; getByCustomer(Optional<String>, MerchantStore, Language, HttpServletRequest, HttpServletResponse): ReadableShoppingCart; deleteCartItem(String, String, MerchantStore, Language, boolean): ResponseEntity<ReadableShoppingCart>
- **MerchantStoreApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java)
  methods: store(String, String): ReadableMerchantStore; storeFull(String, Language): ReadableMerchantStore; list(String, Language, Integer, Integer): ReadableMerchantStoreList; get(MerchantStore, Language, Integer, Integer, HttpServletRequest): ReadableMerchantStoreList; list(MerchantStore, Language, Integer, Integer, HttpServletRequest): List<ReadableMerchantStore> — List of store names; supportedLanguages(MerchantStore, HttpServletRequest): List<Language>; create(PersistableMerchantStore); update(String, PersistableMerchantStore, HttpServletRequest); getStoreMarketing(String, HttpServletRequest): ReadableBrand; children(String, Language, Integer, Integer, HttpServletRequest): ReadableMerchantStoreList — List child stores; saveStoreMarketing(String, PersistableBrand, HttpServletRequest); addLogo(String, MultipartFile, HttpServletRequest); deleteStoreLogo(String, HttpServletRequest); exists(String): ResponseEntity<EntityExists>; delete(String, HttpServletRequest)
- **ContactApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/ContactApi.java)
  methods: contact(ContactForm, MerchantStore, Language, HttpServletRequest): ResponseEntity<Void>
- **ModulesApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/ModulesApi.java)
- **OptinApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/OptinApi.java) — Optin a customer to events such s newsletter
  methods: create(PersistableOptin, MerchantStore, Language, HttpServletRequest): ReadableOptin — Create new optin
- **PublicConfigsApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/PublicConfigsApi.java)
  methods: getConfig(MerchantStore, Language): Configs — Get public set of merchant configuration --- allow online purchase --- social links
- **SearchToolsApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/SearchToolsApi.java) — Searching and indexing products
  methods: contact(MerchantStore, Language, HttpServletRequest): ResponseEntity<Void>
- **TaxClassApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java) — Tax class management
  methods: create(MerchantStore, Language, PersistableTaxClass): Entity — Create new tax class for a given MerchantStore; exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; update(MerchantStore, Long, Language, PersistableTaxClass) — Update tax class for a given MerchantStore; list(int, int, MerchantStore, Language): ReadableEntityList<ReadableTaxClass>; get(MerchantStore, String, Language): ReadableTaxClass; delete(Long, MerchantStore, Language)
- **TaxRatesApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java) — Tax class management
  methods: create(MerchantStore, Language, PersistableTaxRate): Entity — Create new tax rate for a given MerchantStore; exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; update(MerchantStore, Long, Language, PersistableTaxRate) — Update tax rate for a given MerchantStore; list(int, int, MerchantStore, Language): ReadableEntityList<ReadableTaxRate>; get(MerchantStore, Long, Language): ReadableTaxRate; delete(Long, MerchantStore, Language)
- **AuthenticateUserApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/AuthenticateUserApi.java) — Authenticates a User (Administration purpose)
  config: authToken.header
  methods: authenticate(AuthenticationRequest): ResponseEntity<?> — Authenticate a user using username & password; refreshAndGetAuthenticationToken(HttpServletRequest): ResponseEntity<AuthenticationResponse>
- **ResetUserPasswordApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java)
  methods: passwordResetRequest(MerchantStore, Language, ResetPasswordRequest, HttpServletRequest) — Request a reset password token; passwordResetVerify(String, String, MerchantStore, Language, HttpServletRequest) — Verify a password token; changePassword(PasswordRequest, String, String, MerchantStore, Language, HttpServletRequest) — Change password
- **UserApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java) — Api for managing admin users
  methods: get(MerchantStore, Language, Long, HttpServletRequest): ReadableUser — Get userName by merchant code and userName; create(MerchantStore, Language, PersistableUser, HttpServletRequest): ReadableUser — Creates a new user; update(PersistableUser, Long, MerchantStore, Language): ReadableUser; password(UserPassword, Long); list(MerchantStore, Language, Integer, Integer, String): ReadableUserList; updateEnabled(Long, PersistableUser, MerchantStore); delete(MerchantStore, Language, Long, HttpServletRequest); exists(MerchantStore, Language, UniqueEntity): ResponseEntity<EntityExists>; getAuthUser(Language, HttpServletRequest): ReadableUser — Get logged in customer profile
- **ProductApiV2** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java) — API to create, read, update and delete a Product API.
  methods: create(PersistableProduct, MerchantStore, Language): Entity — Create product inventory with variants, quantity and prices; createV2(PersistableProductDefinition, MerchantStore, Language): Entity — ------------ V2 --- product definition; updateV2(Long, PersistableProductDefinition, MerchantStore, Language); getV2(Long, MerchantStore, Language): ReadableProductDefinition; deleteV2(Long, MerchantStore, Language); getByfriendlyUrl(String, String, MerchantStore, Language, HttpServletResponse): ReadableProduct — API for getting a product; list(String, String, Integer, Integer, MerchantStore, Language): ReadableProductList — List products by category count and page are supported. Default values are set when not specified; list(String, ProductCriteria, Integer, MerchantStore, Language): ReadableProductList — List products Filtering product lists based on product option and option value ?category=1 &manufacturer=2 &type=... &lang=en|fr NOT REQUIRED, will use request language &start=0 NOT REQUIRED, can be used for pagination &count=10 NOT REQUIRE; update(String, LightPersistableProduct, MerchantStore, Language) — updates price quantity *; get(String, String, MerchantStore, Language): ReadableProduct — API for getting a product using sku in v2
- **ProductVariantApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java) — Api to manage productVariant Product variant allows to specify product size, sku and options related to this product variant
  methods: create(PersistableProductVariant, Long, MerchantStore, Language): Entity; update(Long, Long, PersistableProductVariant, MerchantStore, Language); exists(Long, String, MerchantStore, Language): ResponseEntity<EntityExists>; get(Long, Long, String, MerchantStore, Language): ReadableProductVariant; list(Long, MerchantStore, Language, Integer, Integer): ReadableEntityList<ReadableProductVariant>; delete(Long, Long, MerchantStore, Language)
- **ProductVariantGroupApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java)
  methods: create(PersistableProductVariantGroup, MerchantStore, Language): Entity; update(Long, PersistableProductVariantGroup, MerchantStore, Language); get(Long, MerchantStore, Language): ReadableProductVariantGroup; delete(Long, MerchantStore, Language); list(Long, MerchantStore, Language, Integer, Integer): ReadableEntityList<ReadableProductVariantGroup>; addImage(Long, MultipartFile, Integer, MerchantStore, Language); removeImage(Long, Long, MerchantStore, Language)
- **ProductVariationApi** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java) — API to manage product variant The flow is the following - create a product definition - create a product variant
  methods: calculateVariant(Long, ReadableSelectedProductVariant, MerchantStore, Language, HttpServletResponse): ReadableProductPrice — Calculates the price based on selected options if any; categoryVariantList(Long, MerchantStore, Language, HttpServletResponse): List<ReadableProductVariant>; create(PersistableProductVariation, MerchantStore, Language): Entity; exists(String, MerchantStore, Language): ResponseEntity<EntityExists>; get(Long, MerchantStore, Language): ReadableProductVariation; update(PersistableProductVariation, Long, MerchantStore, Language); delete(Long, MerchantStore, Language); list(MerchantStore, Language, Integer, Integer): ReadableEntityList<ReadableProductVariation>
- **AbstractController** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/AbstractController.java)
- **ControllerConstants** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java) — Interface contain constant for Controller.These constant will be used throughout sm-shop to providing constant values to various Controllers being used in the application.
- **ControllerConstants.Tiles** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Category** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Checkout** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Content** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Customer** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Error** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Items** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Merchant** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Pages** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Product** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.Search** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Tiles.ShoppingCart** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Views** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Views.Controllers** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **ControllerConstants.Views.Controllers.Registration** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- **CatalogFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/catalog/facade/CatalogFacade.java)
  methods: saveCatalog(PersistableCatalog, MerchantStore, Language): ReadableCatalog; updateCatalog(Long, PersistableCatalog, MerchantStore, Language); deleteCatalog(Long, MerchantStore, Language); uniqueCatalog(String, MerchantStore): boolean; getCatalog(String, MerchantStore, Language): ReadableCatalog; getCatalog(String, MerchantStore): Catalog; getCatalog(Long, MerchantStore, Language): ReadableCatalog; getListCatalogs(Optional<String>, MerchantStore, Language, int, int): ReadableEntityList<ReadableCatalog>; listCatalogEntry(Optional<String>, Long, MerchantStore, Language, int, int): ReadableEntityList<ReadableCatalogCategoryEntry>; getCatalogEntry(Long, MerchantStore, Language): ReadableCatalogCategoryEntry; addCatalogEntry(PersistableCatalogCategoryEntry, MerchantStore, Language): ReadableCatalogCategoryEntry; removeCatalogEntry(Long, Long, MerchantStore, Language)
- **CategoryFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/category/facade/CategoryFacade.java)
  methods: getCategoryHierarchy(MerchantStore, ListCriteria, int, Language, List<String>, int, int): ReadableCategoryList — Returns a list of ReadableCategory ordered and built according to a given depth; saveCategory(MerchantStore, PersistableCategory): PersistableCategory; getById(MerchantStore, Long, Language): ReadableCategory; getByCode(MerchantStore, String, Language): ReadableCategory; getCategoryByFriendlyUrl(MerchantStore, String, Language): ReadableCategory — Get a Category by the Search Engine friendly URL slug; getByCode(String, MerchantStore): Category; deleteCategory(Long, MerchantStore); deleteCategory(Category); categoryProductVariants(Long, MerchantStore, Language): List<ReadableProductVariant> — List product options variations for a given category; existByCode(MerchantStore, String): boolean — Check if category code already exist; move(Long, Long, MerchantStore) — Move a Category from a node to another node; setVisible(PersistableCategory, MerchantStore) — Set category visible or not; listByProduct(MerchantStore, Long, Language): ReadableCategoryList — List category by product
- **ConfigurationsFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/configurations/ConfigurationsFacade.java)
  methods: configurations(MerchantStore): List<ReadableConfiguration>; configuration(String, MerchantStore): ReadableConfiguration; saveConfiguration(PersistableConfiguration, MerchantStore); deleteConfiguration(String, MerchantStore)
- **ContentFacade** (component interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/content/facade/ContentFacade.java) — Images and files management
  methods: getContentFolder(String, MerchantStore): ContentFolder; absolutePath(MerchantStore, String): String — File pth; delete(MerchantStore, String, String) — Deletes a file from CMS; delete(MerchantStore, Long) — Delete content page; getContentPages(MerchantStore, Language, int, int): ReadableEntityList<ReadableContentPage> — Returns page names and urls configured for a given MerchantStore; getContentPage(String, MerchantStore, Language): ReadableContentPage — Returns page name by code; getContentPageByName(String, MerchantStore, Language): ReadableContentPage — Returns page by name; getContentBox(String, MerchantStore, Language): ReadableContentBox — Returns a content box for a given code and merchant store; codeExist(String, String, MerchantStore): boolean; getContentBoxes(ContentType, String, MerchantStore, Language, int, int): ReadableEntityList<ReadableContentBox> — Returns content boxes created with code prefix for example return boxes with code starting with <code>_; getContentBoxes(ContentType, MerchantStore, Language, int, int): ReadableEntityList<ReadableContentBox>; addContentFile(ContentFile, String); addContentFiles(List<ContentFile>, String) — Add multiple files; saveContentPage(PersistableContentPage, MerchantStore, Language): Long — Creates content page; updateContentPage(Long, PersistableContentPage, MerchantStore, Language); deleteContent(Long, MerchantStore); saveContentBox(PersistableContentBox, MerchantStore, Language): Long — Creates content box; updateContentBox(Long, PersistableContentBox, MerchantStore, Language); getContent(String, MerchantStore, Language): ReadableContentFull; getContents(Optional<String>, MerchantStore, Language): List<ReadableContentEntity> — Get all content types; renameFile(MerchantStore, FileContentType, String, String) — Rename file; download(MerchantStore, FileContentType, String): OutputContentFile — Download file
- **CountryFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/country/facade/CountryFacade.java)
  methods: getListCountryZones(Language, MerchantStore): List<ReadableCountry>
- **CountryFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/country/facade/CountryFacadeImpl.java) : CountryFacade
  methods: getListCountryZones(Language, MerchantStore): List<ReadableCountry>
- **CurrencyFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/currency/facade/CurrencyFacade.java)
  methods: getList(): List<Currency>
- **CurrencyFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/currency/facade/CurrencyFacadeImpl.java) : CurrencyFacade
  methods: getList(): List<Currency>
- **facade.CustomerFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/customer/facade/CustomerFacade.java) — <p>Customer facade working as a bridge between {@link CustomerService} and Controller It will take care about interacting with Service API and doing any pre and post processing </p>
  methods: getCustomerDataByUserName(String, MerchantStore, Language): CustomerEntity — Method used to fetch customer based on the username and storecode. Customer username is unique to each store.; getCustomerById(Long, MerchantStore, Language): ReadableCustomer — Creates a ReadableCustomer; getByUserName(String, MerchantStore, Language): ReadableCustomer — Get Customer using unique username; mergeCart(Customer, String, MerchantStore, Language): ShoppingCart — <p>Method responsible for merging cart during authentication, Method will perform following operations <li> Merge Customer Shopping Cart with Session Cart if any.</li> <li> Convert Customer to {@link CustomerEntity} </li> </p>; getCustomerByUserName(String, MerchantStore): Customer; checkIfUserExists(String, MerchantStore): boolean; registerCustomer(PersistableCustomer, MerchantStore, Language): PersistableCustomer; getAddress(Long, MerchantStore, boolean): Address; updateAddress(Long, MerchantStore, Address, Language); setCustomerModelDefaultProperties(Customer, MerchantStore); authenticate(Customer, String, String); getCustomerModel(PersistableCustomer, MerchantStore, Language): Customer; populateCustomerModel(Customer, PersistableCustomer, MerchantStore, Language): Customer; create(PersistableCustomer, MerchantStore, Language): ReadableCustomer; resetPassword(Customer, MerchantStore, Language) — Reset customer password; update(PersistableCustomer, MerchantStore): PersistableCustomer — Updates a Customer; update(String, PersistableCustomer, MerchantStore): PersistableCustomer; updateAddress(PersistableCustomer, MerchantStore) — Updates only shipping and billing addresses; updateAddress(String, PersistableCustomer, MerchantStore); saveOrUpdateCustomerReview(PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview — Save or update a CustomerReview; getAllCustomerReviewsByReviewed(Long, MerchantStore, Language): List<ReadableCustomerReview> — List all customer reviews by reviewed; deleteCustomerReview(Long, Long, MerchantStore, Language) — Deletes a customer review; optinCustomer(PersistableCustomerOptin, MerchantStore) — Optin a customer to newsletter; getCustomerByNick(String, MerchantStore, Language): ReadableCustomer; deleteByNick(String); deleteById(Long); delete(Customer); getListByStore(MerchantStore, CustomerCriteria, Language): ReadableCustomerList; createCustomerReview(Long, PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; updateCustomerReview(Long, Long, PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; passwordMatch(String, Customer): boolean; changePassword(Customer, String)
- **facade.CustomerFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/customer/facade/CustomerFacadeImpl.java) : facade.CustomerFacade — Customer Facade work as an abstraction layer between Controller and Service layer. It work as an entry point to service layer.
  methods: getCustomerDataByUserName(String, MerchantStore, Language): CustomerEntity — Method used to fetch customer based on the username and storecode. Customer username is unique to each store.; mergeCart(Customer, String, MerchantStore, Language): ShoppingCart; getCustomerByUserName(String, MerchantStore): Customer; getByUserName(String, MerchantStore, Language): ReadableCustomer; checkIfUserExists(String, MerchantStore): boolean — <p> Method to check if given user exists for given username under given store. System treat username as unique for a given store, customer is not allowed to use same username twice for a given store, however it can be used for different sto; registerCustomer(PersistableCustomer, MerchantStore, Language): PersistableCustomer; getCustomerModel(PersistableCustomer, MerchantStore, Language): Customer; setCustomerModelDefaultProperties(Customer, MerchantStore); authenticate(Customer, String, String); getAddress(Long, MerchantStore, boolean): Address; updateAddress(Long, MerchantStore, Address, Language); getCustomerById(Long, MerchantStore, Language): ReadableCustomer; populateCustomerModel(Customer, PersistableCustomer, MerchantStore, Language): Customer; create(PersistableCustomer, MerchantStore, Language): ReadableCustomer; update(PersistableCustomer, MerchantStore): PersistableCustomer; saveOrUpdateCustomerReview(PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; getAllCustomerReviewsByReviewed(Long, MerchantStore, Language): List<ReadableCustomerReview>; deleteCustomerReview(Long, Long, MerchantStore, Language); optinCustomer(PersistableCustomerOptin, MerchantStore); resetPassword(Customer, MerchantStore, Language); getCustomerByNick(String, MerchantStore, Language): ReadableCustomer; deleteByNick(String); delete(Customer); getListByStore(MerchantStore, CustomerCriteria, Language): ReadableCustomerList; createCustomerReview(Long, PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; updateCustomerReview(Long, Long, PersistableCustomerReview, MerchantStore, Language): PersistableCustomerReview; deleteById(Long); updateAddress(PersistableCustomer, MerchantStore); updateAddress(String, PersistableCustomer, MerchantStore); update(String, PersistableCustomer, MerchantStore): PersistableCustomer; passwordMatch(String, Customer): boolean; changePassword(Customer, String)
- **v1.CustomerFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/customer/facade/v1/CustomerFacade.java)
  methods: authorize(Customer, Principal) — validates username with principal *; requestPasswordReset(String, String, MerchantStore, Language) — Forgot password functionality; verifyPasswordRequestToken(String, String) — Validates if a password request is valid; resetPassword(String, String, String) — Reset password; customerExists(String, MerchantStore): boolean — Check if customer exist
- **ShopErrorController** (controller class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/error/ShopErrorController.java)
  methods: handleException(Exception): ModelAndView; handleRuntimeException(Exception): ModelAndView; handleCatchAllException(Model): ModelAndView — Generic exception catch allpage
- **ProductItemsFacade** (component interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/items/facade/ProductItemsFacade.java)
  methods: listItemsByManufacturer(MerchantStore, Language, Long, int, int): ReadableProductList — List items attached to a Manufacturer; createProductGroup(ProductGroup, MerchantStore): ProductGroup; listProductGroups(MerchantStore, Language): List<ProductGroup>; updateProductGroup(String, ProductGroup, MerchantStore) — Update product group visible flag; listItemsByIds(MerchantStore, Language, List<Long>, int, int): ReadableProductList — List product items by id; listItemsByGroup(String, MerchantStore, Language): ReadableProductList — List products created in a group, for instance FEATURED group; addItemToGroup(Product, String, MerchantStore, Language): ReadableProductList — Add product to a group; removeItemFromGroup(Product, String, MerchantStore, Language): ReadableProductList — Removes a product from a group; deleteGroup(String, MerchantStore)
- **LanguageFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/language/facade/LanguageFacade.java)
  methods: getLanguages(): List<Language>
- **LanguageFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/language/facade/LanguageFacadeImpl.java) : LanguageFacade
  methods: getLanguages(): List<Language>
- **ManufacturerFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/manufacturer/facade/ManufacturerFacade.java) — Manufacturer / brand / collection product grouping
  methods: getByProductInCategory(MerchantStore, Language, Long): List<ReadableManufacturer>; saveOrUpdateManufacturer(PersistableManufacturer, MerchantStore, Language) — Creates or saves a manufacturer; deleteManufacturer(Manufacturer, MerchantStore, Language) — Deletes a manufacturer; getManufacturer(Long, MerchantStore, Language): ReadableManufacturer — Get a Manufacturer by id; getAllManufacturers(MerchantStore, Language, ListCriteria, int, int): ReadableManufacturerList — Get all Manufacturer; listByStore(MerchantStore, Language, ListCriteria, int, int): ReadableManufacturerList — List manufacturers by a specific store; manufacturerExist(MerchantStore, String): boolean — Determines if manufacturer code already exists
- **MarketPlaceFacade** (component interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/marketplace/facade/MarketPlaceFacade.java) — Builds market places objects for shop and REST api
  methods: get(String, Language): ReadableMarketPlace — Get a MarketPlace from store code; findByMerchantAndType(MerchantStore, OptinType): ReadableOptin — Finds an optin by merchant and type
- **MarketPlaceFacadeImpl** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/marketplace/facade/MarketPlaceFacadeImpl.java) : MarketPlaceFacade
  methods: get(String, Language): ReadableMarketPlace; findByMerchantAndType(MerchantStore, OptinType): ReadableOptin
- **OptinFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/optin/OptinFacade.java)
  methods: create(PersistableOptin, MerchantStore, Language): ReadableOptin
- **OptinFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/optin/OptinFacadeImpl.java) : OptinFacade
  methods: create(PersistableOptin, MerchantStore, Language): ReadableOptin
- **facade.OrderFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacade.java)
  methods: initializeOrder(MerchantStore, Customer, ShoppingCart, Language): ShopOrder; refreshOrder(ShopOrder, MerchantStore, Customer, ShoppingCart, Language); calculateOrderTotal(MerchantStore, ShopOrder, Language): OrderTotalSummary — used in website *; calculateOrderTotal(MerchantStore, com.salesmanager.shop.model.order.v0.PersistableOrder, Language): OrderTotalSummary — used in the API *; processOrder(ShopOrder, Customer, MerchantStore, Language): Order — process a valid order *; processOrder(ShopOrder, Customer, Transaction, MerchantStore, Language): Order — process a valid order against an initial transaction *; processOrder(com.salesmanager.shop.model.order.v1.PersistableOrder, Customer, MerchantStore, Language, Locale): Order — process a valid order submitted from the API *; initEmptyCustomer(MerchantStore): Customer — creates a working copy of customer when the user is anonymous *; getShipToCountry(MerchantStore, Language): List<Country>; getShippingQuote(PersistableCustomer, ShoppingCart, ShopOrder, MerchantStore, Language): ShippingQuote — Get a ShippingQuote based on merchant configuration and items to be shipped; getShippingQuote(Customer, ShoppingCart, com.salesmanager.shop.model.order.v0.PersistableOrder, MerchantStore, Language): ShippingQuote; getShippingQuote(Customer, ShoppingCart, MerchantStore, Language): ShippingQuote; getShippingSummary(ShippingQuote, MerchantStore, Language): ShippingSummary — Creates a ShippingSummary object for OrderTotal calculation based on a ShippingQuote; validateOrder(ShopOrder, BindingResult, Map<String, String>, MerchantStore, Locale) — Validates an order submitted from the web application; getReadableOrder(Long, MerchantStore, Language): com.salesmanager.shop.model.order.v0.ReadableOrder — Creates a ReadableOrder object from an orderId; getReadableOrderHistory(Long, MerchantStore, Language): List<ReadableOrderStatusHistory> — List of orderstatus history; getReadableOrderList(MerchantStore, Customer, int, int, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList — <p>Method used to fetch all orders associated with customer customer. It will used current customer ID to fetch all orders which has been placed by customer for current store.</p>; getReadableOrderList(OrderCriteria, MerchantStore): com.salesmanager.shop.model.order.v0.ReadableOrderList — <p>Method used to fetch all orders associated with customer customer. It will used current customer ID to fetch all orders which has been placed by customer for current store.</p>; getCapturableOrderList(MerchantStore, Date, Date, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList — Get a list of Order on which payment capture must be done; captureOrder(MerchantStore, Order, Customer, Language): ReadableTransaction — Capture a pre-authorized transaction. Candidate order ids can be obtained from getCapturableOrderList; nextTransaction(Long, MerchantStore): TransactionType — Returns next TransactionType expected if any.; getReadableOrderList(MerchantStore, int, int, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList — Get orders for a given store; createOrderStatus(PersistableOrderStatusHistory, Long, MerchantStore) — Adds a status to an order status history; updateOrderCustomre(Long, PersistableCustomer, MerchantStore) — Updates order customer Only updates customer information from the order It won't update customer object from Customer entity; listTransactions(Long, MerchantStore): List<ReadableTransaction>; updateOrderStatus(Order, OrderStatus, MerchantStore) — Update Order status and create order_status_history record
- **facade.OrderFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java) : facade.OrderFacade
  methods: initializeOrder(MerchantStore, Customer, ShoppingCart, Language): ShopOrder; calculateOrderTotal(MerchantStore, ShopOrder, Language): OrderTotalSummary; calculateOrderTotal(MerchantStore, com.salesmanager.shop.model.order.v0.PersistableOrder, Language): OrderTotalSummary; processOrder(ShopOrder, Customer, MerchantStore, Language): Order — Submitted object must be valided prior to the invocation of this method; processOrder(ShopOrder, Customer, Transaction, MerchantStore, Language): Order; initEmptyCustomer(MerchantStore): Customer; refreshOrder(ShopOrder, MerchantStore, Customer, ShoppingCart, Language); getShippingQuote(PersistableCustomer, ShoppingCart, ShopOrder, MerchantStore, Language): ShippingQuote; getShipToCountry(MerchantStore, Language): List<Country>; getShippingSummary(ShippingQuote, MerchantStore, Language): ShippingSummary — ShippingSummary contains the subset of information of a ShippingQuote; validateOrder(ShopOrder, BindingResult, Map<String, String>, MerchantStore, Locale); getReadableOrderList(MerchantStore, Customer, int, int, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList; getReadableOrderList(OrderCriteria, MerchantStore): com.salesmanager.shop.model.order.v0.ReadableOrderList; getShippingQuote(Customer, ShoppingCart, com.salesmanager.shop.model.order.v0.PersistableOrder, MerchantStore, Language): ShippingQuote; getReadableOrderList(MerchantStore, int, int, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList; getReadableOrder(Long, MerchantStore, Language): com.salesmanager.shop.model.order.v0.ReadableOrder; getShippingQuote(Customer, ShoppingCart, MerchantStore, Language): ShippingQuote; processOrder(com.salesmanager.shop.model.order.v1.PersistableOrder, Customer, MerchantStore, Language, Locale): Order — Process order from api; getCapturableOrderList(MerchantStore, Date, Date, Language): com.salesmanager.shop.model.order.v0.ReadableOrderList; captureOrder(MerchantStore, Order, Customer, Language): ReadableTransaction; getReadableOrderHistory(Long, MerchantStore, Language): List<ReadableOrderStatusHistory>; createOrderStatus(PersistableOrderStatusHistory, Long, MerchantStore); updateOrderCustomre(Long, PersistableCustomer, MerchantStore); nextTransaction(Long, MerchantStore): TransactionType; listTransactions(Long, MerchantStore): List<ReadableTransaction>; updateOrderStatus(Order, OrderStatus, MerchantStore)
- **v1.OrderFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/order/facade/v1/OrderFacade.java)
  methods: orderConfirmation(Order, Customer, MerchantStore, Language): ReadableOrderConfirmation
- **ProductCommonFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductCommonFacade.java)
  methods: saveProduct(MerchantStore, PersistableProduct, Language): Long — Create / Update product; update(Long, LightPersistableProduct, MerchantStore, Language) — Update minimal product details; update(String, LightPersistableProduct, MerchantStore, Language) — Patch inventory by sku; getProduct(MerchantStore, Long, Language): ReadableProduct — Get a Product by id and store; getProduct(Long, MerchantStore): Product; getProductByCode(MerchantStore, String, Language): ReadableProduct — Reads a product by code; updateProductPrice(ReadableProduct, ProductPriceEntity, Language): ReadableProduct — Sets a new price to an existing product; updateProductQuantity(ReadableProduct, int, Language): ReadableProduct — Sets a new price to an existing product; deleteProduct(Product) — Deletes a product for a given product id; deleteProduct(Long, MerchantStore) — Delete product; addProductToCategory(Category, Product, Language): ReadableProduct — Adds a product to a category; removeProductFromCategory(Category, Product, Language): ReadableProduct — Removes item from a category; saveOrUpdateReview(PersistableProductReview, MerchantStore, Language) — Saves or updates a Product review; deleteReview(ProductReview, MerchantStore, Language) — Deletes a product review; getProductReviews(Product, MerchantStore, Language): List<ReadableProductReview> — Get reviews for a given product; exists(String, MerchantStore): boolean — validates if product exists
- **ProductDefinitionFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductDefinitionFacade.java)
  methods: saveProductDefinition(MerchantStore, PersistableProductDefinition, Language): Long; update(Long, PersistableProductDefinition, MerchantStore, Language); getProduct(MerchantStore, Long, Language): ReadableProductDefinition; getProductBySku(MerchantStore, String, Language): ReadableProductDefinition
- **ProductFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductFacade.java)
  methods: getProduct(Long, MerchantStore): Product; getProductByCode(MerchantStore, String, Language): ReadableProduct — Reads a product by code; getProduct(MerchantStore, String, Language): ReadableProduct — Get a product by sku and store; getProductBySeUrl(MerchantStore, String, Language): ReadableProduct — Get a Product by friendlyUrl (slug), store and language; getProductListsByCriterias(MerchantStore, Language, ProductCriteria): ReadableProductList — Filters a list of product based on criteria; relatedItems(MerchantStore, Product, Language): List<ReadableProduct> — Get related items
- **ProductInventoryFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductInventoryFacade.java)
  methods: get(Long, MerchantStore, Language): ReadableInventory; get(String, MerchantStore, Language, int, int): ReadableEntityList<ReadableInventory>; add(PersistableInventory, MerchantStore, Language): ReadableInventory; update(PersistableInventory, MerchantStore, Language); delete(Long, Long, MerchantStore); get(Long, MerchantStore, Language, int, int): ReadableEntityList<ReadableInventory>
- **ProductOptionFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductOptionFacade.java)
  methods: getOption(Long, MerchantStore, Language): ReadableProductOptionEntity; getOptionValue(Long, MerchantStore, Language): ReadableProductOptionValue; saveOption(PersistableProductOptionEntity, MerchantStore, Language): ReadableProductOptionEntity; saveOptionValue(PersistableProductOptionValue, MerchantStore, Language): ReadableProductOptionValue; createAttributes(List<PersistableProductAttribute>, Long, MerchantStore): List<CodeEntity>; updateAttributes(List<PersistableProductAttribute>, Long, MerchantStore); addOptionValueImage(MultipartFile, Long, MerchantStore, Language); removeOptionValueImage(Long, MerchantStore, Language); optionExists(String, MerchantStore): boolean; optionValueExists(String, MerchantStore): boolean; deleteOption(Long, MerchantStore); deleteOptionValue(Long, MerchantStore); options(MerchantStore, Language, String, int, int): ReadableProductOptionList; optionValues(MerchantStore, Language, String, int, int): ReadableProductOptionValueList; saveAttribute(Long, PersistableProductAttribute, MerchantStore, Language): ReadableProductAttributeEntity; getAttribute(Long, Long, MerchantStore, Language): ReadableProductAttributeEntity; getAttributesList(Long, MerchantStore, Language, int, int): ReadableProductAttributeList; deleteAttribute(Long, Long, MerchantStore)
- **ProductOptionSetFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductOptionSetFacade.java)
  methods: get(Long, MerchantStore, Language): ReadableProductOptionSet; exists(String, MerchantStore): boolean; list(MerchantStore, Language): List<ReadableProductOptionSet>; list(MerchantStore, Language, String): List<ReadableProductOptionSet>; create(PersistableProductOptionSet, MerchantStore, Language); update(Long, PersistableProductOptionSet, MerchantStore, Language); delete(Long, MerchantStore)
- **ProductPriceFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductPriceFacade.java) — Product price management api
  methods: save(PersistableProductPrice, MerchantStore): Long — Creates a product price; delete(Long, String, MerchantStore) — Product price deletion; list(String, Long, MerchantStore, Language): List<ReadableProductPrice> — List product prices by product and inventory (product and variants); list(String, MerchantStore, Language): List<ReadableProductPrice> — List product prices by product; get(String, Long, MerchantStore, Language): ReadableProductPrice — Get ProductPrice
- **ProductTypeFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductTypeFacade.java)
  methods: getByMerchant(MerchantStore, Language, int, int): ReadableProductTypeList; get(MerchantStore, Long, Language): ReadableProductType; get(MerchantStore, String, Language): ReadableProductType; save(PersistableProductType, MerchantStore, Language): Long; update(PersistableProductType, Long, MerchantStore, Language); delete(Long, MerchantStore, Language); exists(String, MerchantStore, Language): boolean
- **ProductVariantFacade** (component interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductVariantFacade.java)
  methods: get(Long, Long, MerchantStore, Language): ReadableProductVariant; exists(String, MerchantStore, Long, Language): boolean; create(PersistableProductVariant, Long, MerchantStore, Language): Long; update(Long, PersistableProductVariant, Long, MerchantStore, Language); delete(Long, Long, MerchantStore); list(Long, MerchantStore, Language, int, int): ReadableEntityList<ReadableProductVariant>
- **ProductVariantGroupFacade** (component interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductVariantGroupFacade.java)
  methods: get(Long, MerchantStore, Language): ReadableProductVariantGroup; create(PersistableProductVariantGroup, MerchantStore, Language): Long; update(Long, PersistableProductVariantGroup, MerchantStore, Language); delete(Long, Long, MerchantStore); list(Long, MerchantStore, Language, int, int): ReadableEntityList<ReadableProductVariantGroup>; addImage(MultipartFile, Long, MerchantStore, Language); removeImage(Long, Long, MerchantStore)
- **ProductVariationFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/product/facade/ProductVariationFacade.java)
  methods: get(Long, MerchantStore, Language): ReadableProductVariation; exists(String, MerchantStore): boolean; create(PersistableProductVariation, MerchantStore, Language): Long; update(Long, PersistableProductVariation, MerchantStore, Language); delete(Long, MerchantStore); list(MerchantStore, Language, int, int): ReadableEntityList<ReadableProductVariation>
- **SearchFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/search/facade/SearchFacade.java) — Different services for searching and indexing data
  methods: indexAllData(MerchantStore) — This utility method will re-index all products in the catalogue; search(MerchantStore, Language, SearchProductRequest): List<SearchItem> — Produces a search request against elastic search; autocompleteRequest(String, MerchantStore, Language): ValueList — List of keywords / autocompletes for a given word being typed
- **SearchFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/search/facade/SearchFacadeImpl.java) : SearchFacade
  methods: indexAllData(MerchantStore) — Index all products from the catalogue Better stop the system, remove ES indexex manually restart ES and run this query; search(MerchantStore, Language, SearchProductRequest): List<SearchItem>; autocompleteRequest(String, MerchantStore, Language): ValueList
- **SecurityFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/security/facade/SecurityFacade.java)
  methods: getPermissions(List<String>): List<ReadablePermission> — Get permissions by group; validateUserPassword(String): boolean — Validates password format; encodePassword(String): String — Encode clear password; matchPassword(String, String): boolean — Validate if both passwords match; matchRawPasswords(String, String): boolean
- **SecurityFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/security/facade/SecurityFacadeImpl.java) : SecurityFacade
  methods: getPermissions(List<String>): List<ReadablePermission>; validateUserPassword(String): boolean; encodePassword(String): String; matchPassword(String, String): boolean — Match non encoded to encoded Don't use this as a simple raw password check; matchRawPasswords(String, String): boolean
- **ShippingFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/shipping/facade/ShippingFacade.java)
  methods: getExpeditionConfiguration(MerchantStore, Language): ExpeditionConfiguration; saveExpeditionConfiguration(ExpeditionConfiguration, MerchantStore); getShippingOrigin(MerchantStore): ReadableAddress; saveShippingOrigin(PersistableAddress, MerchantStore); createPackage(PackageDetails, MerchantStore); getPackage(String, MerchantStore): PackageDetails; shipToCountry(MerchantStore, Language): List<ReadableCountry> — List of configured ShippingCountry for a given store; listPackages(MerchantStore): List<PackageDetails>; updatePackage(String, PackageDetails, MerchantStore); deletePackage(String, MerchantStore)
- **ShippingFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/shipping/facade/ShippingFacadeImpl.java) : ShippingFacade
  methods: getExpeditionConfiguration(MerchantStore, Language): ExpeditionConfiguration; saveExpeditionConfiguration(ExpeditionConfiguration, MerchantStore); getShippingOrigin(MerchantStore): ReadableAddress; saveShippingOrigin(PersistableAddress, MerchantStore); createPackage(PackageDetails, MerchantStore); getPackage(String, MerchantStore): PackageDetails; listPackages(MerchantStore): List<PackageDetails>; updatePackage(String, PackageDetails, MerchantStore); deletePackage(String, MerchantStore); shipToCountry(MerchantStore, Language): List<ReadableCountry>
- **ShippingModuleConfigurationFacade** (other interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/shipping/facade/ShippingModuleConfigurationFacade.java)
- **facade.ShoppingCartFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacade.java) — </p>Shopping cart Facade which provide abstraction layer between SM core module and Controller. Only Data Object will be exposed to controller by hiding model object from view.</p>
  methods: addItemsToShoppingCart(ShoppingCartData, ShoppingCartItem, MerchantStore, Language, Customer): ShoppingCartData; createCartModel(String, MerchantStore, Customer): ShoppingCart; deleteShoppingCart(Long, MerchantStore); getShoppingCartModel(String, MerchantStore): ShoppingCart; getShoppingCartModel(Long, MerchantStore): ShoppingCart; getShoppingCartModel(Customer, MerchantStore): ShoppingCart; deleteShoppingCart(String, MerchantStore); saveOrUpdateShoppingCart(ShoppingCart); getCart(Customer, MerchantStore, Language): ReadableShoppingCart — Get ShoppingCart This method is used by the API; modifyCart(String, PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart — Modify an item to an existing cart, quantity of line item will reflect item.getQuantity; modifyCart(String, String, MerchantStore, Language): ReadableShoppingCart — Adds a promo code / coupon code to an existing code; modifyCartMulti(String, List<PersistableShoppingCartItem>, MerchantStore, Language): ReadableShoppingCart — Modify a list of items to an existing cart, quantity of line item will reflect item.getQuantity; addToCart(PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart — Add item to shopping cart; removeShoppingCartItem(String, String, MerchantStore, Language, boolean): ReadableShoppingCart — Removes a shopping cart item; addToCart(Customer, PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart — Add product to ShoppingCart This method is used by the API; getById(Long, MerchantStore, Language): ReadableShoppingCart — Retrieves a shopping cart by ID; getByCode(String, MerchantStore, Language): ReadableShoppingCart — Retrieves a shopping cart; setOrderId(String, Long, MerchantStore) — Set an order id to a shopping cart; readableCart(ShoppingCart, MerchantStore, Language): ReadableShoppingCart — Transform cart model to readable cart
- **facade.ShoppingCartFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java) : facade.ShoppingCartFacade
  methods: deleteShoppingCart(Long, MerchantStore); deleteShoppingCart(String, MerchantStore); addItemsToShoppingCart(ShoppingCartData, ShoppingCartItem, MerchantStore, Language, Customer): ShoppingCartData; createCartModel(String, MerchantStore, Customer): ShoppingCart; getShoppingCartData(Customer, MerchantStore, String, Language): ShoppingCartData; getShoppingCartData(ShoppingCart, Language): ShoppingCartData; removeCartItem(Long, String, MerchantStore, Language): ShoppingCartData; updateCartItem(Long, String, long, MerchantStore, Language): ShoppingCartData; updateCartItems(Optional<String>, List<ShoppingCartItem>, MerchantStore, Language): ShoppingCartData; getShoppingCartData(String, MerchantStore, Language): ShoppingCartData; getShoppingCartModel(String, MerchantStore): ShoppingCart; getShoppingCartModel(Customer, MerchantStore): ShoppingCart; saveOrUpdateShoppingCart(ShoppingCart); getCart(Customer, MerchantStore, Language): ReadableShoppingCart; addToCart(PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart; removeShoppingCartItem(String, String, MerchantStore, Language, boolean): ReadableShoppingCart; readableCart(ShoppingCart, MerchantStore, Language): ReadableShoppingCart; addToCart(Customer, PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart; modifyCart(String, PersistableShoppingCartItem, MerchantStore, Language): ReadableShoppingCart; modifyCartMulti(String, List<PersistableShoppingCartItem>, MerchantStore, Language): ReadableShoppingCart; getById(Long, MerchantStore, Language): ReadableShoppingCart; getShoppingCartModel(Long, MerchantStore): ShoppingCart; getByCode(String, MerchantStore, Language): ReadableShoppingCart; setOrderId(String, Long, MerchantStore); modifyCart(String, String, MerchantStore, Language): ReadableShoppingCart
- **v1.ShoppingCartFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/v1/ShoppingCartFacade.java)
  methods: get(Optional<String>, Long, MerchantStore, Language): ReadableShoppingCart
- **StoreFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/store/facade/StoreFacade.java) — Layer between shop controllers, services and API with sm-core
  methods: getByCode(HttpServletRequest): MerchantStore — Find MerchantStore model from store code; get(String): MerchantStore; getByCode(String): MerchantStore; supportedLanguages(MerchantStore): List<Language>; getByCode(String, String): ReadableMerchantStore; getFullByCode(String, String): ReadableMerchantStore; findAll(MerchantStoreCriteria, Language, int, int): ReadableMerchantStoreList; getChildStores(Language, String, int, int): ReadableMerchantStoreList — List child stores; getByCode(String, Language): ReadableMerchantStore; getFullByCode(String, Language): ReadableMerchantStore; existByCode(String): boolean; getByCriteria(MerchantStoreCriteria, Language): ReadableMerchantStoreList — List MerchantStore using various criterias; create(PersistableMerchantStore); update(PersistableMerchantStore); delete(String) — Deletes a MerchantStore based on store code; getBrand(String): ReadableBrand — Get Logo, social networks and other brand configurations; createBrand(String, PersistableBrand) — Create store brand; deleteLogo(String) — Delete store logo; addStoreLogo(String, InputContentFile) — Add MerchantStore logo; getMerchantStoreNames(MerchantStoreCriteria): List<ReadableMerchantStore> — Returns store id, code and name only
- **StoreFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/store/facade/StoreFacadeImpl.java) : StoreFacade
  methods: getByCode(HttpServletRequest): MerchantStore; get(String): MerchantStore; getByCode(String, String): ReadableMerchantStore; getFullByCode(String, String): ReadableMerchantStore; getByCode(String, Language): ReadableMerchantStore; getFullByCode(String, Language): ReadableMerchantStore; existByCode(String): boolean; create(PersistableMerchantStore); update(PersistableMerchantStore); getByCriteria(MerchantStoreCriteria, Language): ReadableMerchantStoreList; delete(String); getBrand(String): ReadableBrand; deleteLogo(String); getByCode(String): MerchantStore; addStoreLogo(String, InputContentFile); createBrand(String, PersistableBrand); getChildStores(Language, String, int, int): ReadableMerchantStoreList; findAll(MerchantStoreCriteria, Language, int, int): ReadableMerchantStoreList; getMerchantStoreNames(MerchantStoreCriteria): List<ReadableMerchantStore>; supportedLanguages(MerchantStore): List<Language>
- **MerchantConfigurationFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/system/MerchantConfigurationFacade.java)
  methods: getMerchantConfig(MerchantStore, Language): Configs
- **MerchantConfigurationFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/system/MerchantConfigurationFacadeImpl.java) : MerchantConfigurationFacade
  config: config.displayShipping
  methods: getMerchantConfig(MerchantStore, Language): Configs
- **TaxFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/tax/facade/TaxFacade.java)
  methods: createTaxClass(PersistableTaxClass, MerchantStore, Language): Entity; updateTaxClass(Long, PersistableTaxClass, MerchantStore, Language); deleteTaxClass(Long, MerchantStore, Language); existsTaxClass(String, MerchantStore, Language): boolean; taxClasses(MerchantStore, Language): ReadableEntityList<ReadableTaxClass>; taxClass(String, MerchantStore, Language): ReadableTaxClass; createTaxRate(PersistableTaxRate, MerchantStore, Language): Entity; updateTaxRate(Long, PersistableTaxRate, MerchantStore, Language); deleteTaxRate(Long, MerchantStore, Language); existsTaxRate(String, MerchantStore, Language): boolean; taxRates(MerchantStore, Language): ReadableEntityList<ReadableTaxRate>; taxRate(Long, MerchantStore, Language): ReadableTaxRate
- **UserFacade** (service interface, sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/user/facade/UserFacade.java) — Access to all methods for managing users
  methods: findByUserName(String, String, Language): ReadableUser — Finds a User by userName; findByUserName(String): ReadableUser — Find user by userName; findById(Long, MerchantStore, Language): ReadableUser — Find user by id; create(PersistableUser, MerchantStore): ReadableUser — Creates a User; findPermissionsByGroups(List<Integer>): List<ReadablePermission> — List permissions by group; authorizedStore(String, String): boolean — Determines if a user is authorized to perform an action on a specific store; authorizeStore(MerchantStore, String): boolean — Method to be used in argument resolver.; authorizedGroup(String, List<String>) — Determines if a user is in a specific group; userInRoles(String, List<String>): boolean — Check if user is in specific list of roles; sendResetPasswordEmail(ReadableUser, MerchantStore, Language) — Sends reset password email; authenticatedUser(): String — Retrieve authenticated user; getByCriteria(Language, String, Criteria): ReadableUserList — Get by criteria; listByCriteria(UserCriteria, int, int, Language): ReadableUserList — List users; delete(Long, String) — Delete user; update(Long, String, MerchantStore, PersistableUser): ReadableUser — Update User; changePassword(Long, String, UserPassword) — Change password request; authorizedGroups(String, PersistableUser); updateEnabled(MerchantStore, PersistableUser) — Update user enable / disabled flag; requestPasswordReset(String, String, MerchantStore, Language) — Forgot password functionality; verifyPasswordRequestToken(String, String) — Validates if a password request is valid; resetPassword(String, String, String) — Reset password
- **ZoneFacade** (service interface, sm-shop/src/main/java/com/salesmanager/shop/store/controller/zone/facade/ZoneFacade.java)
  methods: getZones(String, Language, MerchantStore): List<ReadableZone>
- **ZoneFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/controller/zone/facade/ZoneFacadeImpl.java) : ZoneFacade
  methods: getZones(String, Language, MerchantStore): List<ReadableZone>
- **CatalogFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/catalog/CatalogFacadeImpl.java) : CatalogFacade
  methods: saveCatalog(PersistableCatalog, MerchantStore, Language): ReadableCatalog; deleteCatalog(Long, MerchantStore, Language); getCatalog(String, MerchantStore, Language): ReadableCatalog; updateCatalog(Long, PersistableCatalog, MerchantStore, Language); getCatalog(Long, MerchantStore, Language): ReadableCatalog; getCatalog(String, MerchantStore): Catalog; getListCatalogs(Optional<String>, MerchantStore, Language, int, int): ReadableEntityList<ReadableCatalog>; listCatalogEntry(Optional<String>, Long, MerchantStore, Language, int, int): ReadableEntityList<ReadableCatalogCategoryEntry>; getCatalogEntry(Long, MerchantStore, Language): ReadableCatalogCategoryEntry; addCatalogEntry(PersistableCatalogCategoryEntry, MerchantStore, Language): ReadableCatalogCategoryEntry; removeCatalogEntry(Long, Long, MerchantStore, Language); uniqueCatalog(String, MerchantStore): boolean
- **CategoryFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/category/CategoryFacadeImpl.java) : CategoryFacade
  methods: getCategoryHierarchy(MerchantStore, ListCriteria, int, Language, List<String>, int, int): ReadableCategoryList; existByCode(MerchantStore, String): boolean; saveCategory(MerchantStore, PersistableCategory): PersistableCategory; getById(MerchantStore, Long, Language): ReadableCategory; deleteCategory(Category); getByCode(MerchantStore, String, Language): ReadableCategory; getCategoryByFriendlyUrl(MerchantStore, String, Language): ReadableCategory; deleteCategory(Long, MerchantStore); categoryProductVariants(Long, MerchantStore, Language): List<ReadableProductVariant>; move(Long, Long, MerchantStore); getByCode(String, MerchantStore): Category; setVisible(PersistableCategory, MerchantStore); listByProduct(MerchantStore, Long, Language): ReadableCategoryList
- **AbstractConfigurationFacadeImpl** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/configuration/AbstractConfigurationFacadeImpl.java)
- **ContentFacadeImpl** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/content/ContentFacadeImpl.java) : ContentFacade
  methods: getContentFolder(String, MerchantStore): ContentFolder; absolutePath(MerchantStore, String): String; delete(MerchantStore, String, String); getContentPages(MerchantStore, Language, int, int): ReadableEntityList<ReadableContentPage>; getContentPage(String, MerchantStore, Language): ReadableContentPage; getContentBoxes(ContentType, String, MerchantStore, Language, int, int): ReadableEntityList<ReadableContentBox>; getContentBoxes(ContentType, MerchantStore, Language, int, int): ReadableEntityList<ReadableContentBox>; addContentFile(ContentFile, String); getContentBox(String, MerchantStore, Language): ReadableContentBox; saveContentPage(PersistableContentPage, MerchantStore, Language): Long; saveContentBox(PersistableContentBox, MerchantStore, Language): Long; addContentFiles(List<ContentFile>, String); delete(MerchantStore, Long); getContent(String, MerchantStore, Language): ReadableContentFull; getContents(Optional<String>, MerchantStore, Language): List<ReadableContentEntity>; getContentPageByName(String, MerchantStore, Language): ReadableContentPage; renameFile(MerchantStore, FileContentType, String, String); download(MerchantStore, FileContentType, String): OutputContentFile; updateContentPage(Long, PersistableContentPage, MerchantStore, Language); deleteContent(Long, MerchantStore); updateContentBox(Long, PersistableContentBox, MerchantStore, Language); codeExist(String, String, MerchantStore): boolean
- **customer.CustomerFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/customer/CustomerFacadeImpl.java) : v1.CustomerFacade
  methods: authorize(Customer, Principal); requestPasswordReset(String, String, MerchantStore, Language); verifyPasswordRequestToken(String, String); resetPassword(String, String, String); customerExists(String, MerchantStore): boolean
- **ProductItemsFacadeImpl** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/items/ProductItemsFacadeImpl.java) : ProductItemsFacade
  methods: listItemsByManufacturer(MerchantStore, Language, Long, int, int): ReadableProductList; listItemsByIds(MerchantStore, Language, List<Long>, int, int): ReadableProductList; listItemsByGroup(String, MerchantStore, Language): ReadableProductList; addItemToGroup(Product, String, MerchantStore, Language): ReadableProductList; removeItemFromGroup(Product, String, MerchantStore, Language): ReadableProductList; deleteGroup(String, MerchantStore); createProductGroup(ProductGroup, MerchantStore): ProductGroup; updateProductGroup(String, ProductGroup, MerchantStore); listProductGroups(MerchantStore, Language): List<ProductGroup>
- **ManufacturerFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/manufacturer/ManufacturerFacadeImpl.java) : ManufacturerFacade
  methods: getByProductInCategory(MerchantStore, Language, Long): List<ReadableManufacturer>; saveOrUpdateManufacturer(PersistableManufacturer, MerchantStore, Language); deleteManufacturer(Manufacturer, MerchantStore, Language); getManufacturer(Long, MerchantStore, Language): ReadableManufacturer; getAllManufacturers(MerchantStore, Language, ListCriteria, int, int): ReadableManufacturerList; manufacturerExist(MerchantStore, String): boolean; listByStore(MerchantStore, Language, ListCriteria, int, int): ReadableManufacturerList
- **order.OrderFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/order/OrderFacadeImpl.java) : v1.OrderFacade
  methods: orderConfirmation(Order, Customer, MerchantStore, Language): ReadableOrderConfirmation
- **PaymentConfigurationFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/payment/PaymentConfigurationFacadeImpl.java) : ConfigurationsFacade
  methods: configurations(MerchantStore): List<ReadableConfiguration>; configuration(String, MerchantStore): ReadableConfiguration; saveConfiguration(PersistableConfiguration, MerchantStore); deleteConfiguration(String, MerchantStore)
- **ProductCommonFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductCommonFacadeImpl.java) : ProductCommonFacade — Version 1 Product management Version 2 Recommends using productVariant
  methods: saveProduct(MerchantStore, PersistableProduct, Language): Long; updateProduct(MerchantStore, PersistableProduct, Language); getProduct(MerchantStore, Long, Language): ReadableProduct; updateProductPrice(ReadableProduct, ProductPriceEntity, Language): ReadableProduct; updateProductQuantity(ReadableProduct, int, Language): ReadableProduct; deleteProduct(Product); addProductToCategory(Category, Product, Language): ReadableProduct; removeProductFromCategory(Category, Product, Language): ReadableProduct; getProductByCode(MerchantStore, String, Language): ReadableProduct; saveOrUpdateReview(PersistableProductReview, MerchantStore, Language); deleteReview(ProductReview, MerchantStore, Language); getProductReviews(Product, MerchantStore, Language): List<ReadableProductReview>; update(Long, LightPersistableProduct, MerchantStore, Language); exists(String, MerchantStore): boolean; deleteProduct(Long, MerchantStore); getProduct(Long, MerchantStore): Product; update(String, LightPersistableProduct, MerchantStore, Language)
- **ProductDefinitionFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductDefinitionFacadeImpl.java) : ProductDefinitionFacade @Profile({ "default", "cloud", "gcp", "aws", "mysql", "local" })
  methods: saveProductDefinition(MerchantStore, PersistableProductDefinition, Language): Long; update(Long, PersistableProductDefinition, MerchantStore, Language); getProduct(MerchantStore, Long, Language): ReadableProductDefinition; getProductBySku(MerchantStore, String, Language): ReadableProductDefinition
- **ProductFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductFacadeImpl.java) : ProductFacade @Profile({ "default", "cloud", "gcp", "aws", "mysql" , "local" })
  methods: updateProduct(MerchantStore, PersistableProduct, Language); getProduct(MerchantStore, String, Language): ReadableProduct; getProductListsByCriterias(MerchantStore, Language, ProductCriteria): ReadableProductList; getProductByCode(MerchantStore, String, Language): ReadableProduct; relatedItems(MerchantStore, Product, Language): List<ReadableProduct>; getProductBySeUrl(MerchantStore, String, Language): ReadableProduct; getProduct(Long, MerchantStore): Product — @Override public ReadableProductPrice getProductPrice(Long id, ProductPriceRequest priceRequest, MerchantStore store, Language language) { Validate.notNull(id, "Product id cannot be null"); Validate.notNull(priceRequest, "Product price requ
- **ProductFacadeV2Impl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductFacadeV2Impl.java) : ProductFacade @Profile({ "default", "cloud", "gcp", "aws", "mysql" , "local" })
  methods: getProduct(Long, MerchantStore): Product; getProductByCode(MerchantStore, String, Language): ReadableProduct; getProduct(MerchantStore, String, Language): ReadableProduct; getProductBySeUrl(MerchantStore, String, Language): ReadableProduct; getProductListsByCriterias(MerchantStore, Language, ProductCriteria): ReadableProductList — Filters on otion, optionValues and other criterias; relatedItems(MerchantStore, Product, Language): List<ReadableProduct>
- **ProductInventoryFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductInventoryFacadeImpl.java) : ProductInventoryFacade @Profile({ "default", "cloud", "gcp", "aws", "mysql", "local" })
  methods: delete(Long, Long, MerchantStore); add(PersistableInventory, MerchantStore, Language): ReadableInventory; get(Long, MerchantStore, Language): ReadableInventory; update(PersistableInventory, MerchantStore, Language); get(String, MerchantStore, Language, int, int): ReadableEntityList<ReadableInventory>; get(Long, MerchantStore, Language, int, int): ReadableEntityList<ReadableInventory>
- **ProductOptionFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductOptionFacadeImpl.java) : ProductOptionFacade
  methods: saveOption(PersistableProductOptionEntity, MerchantStore, Language): ReadableProductOptionEntity; deleteOption(Long, MerchantStore); deleteOptionValue(Long, MerchantStore); optionValues(MerchantStore, Language, String, int, int): ReadableProductOptionValueList; options(MerchantStore, Language, String, int, int): ReadableProductOptionList; getOption(Long, MerchantStore, Language): ReadableProductOptionEntity; optionExists(String, MerchantStore): boolean; optionValueExists(String, MerchantStore): boolean; saveOptionValue(PersistableProductOptionValue, MerchantStore, Language): ReadableProductOptionValue; getOptionValue(Long, MerchantStore, Language): ReadableProductOptionValue; saveAttribute(Long, PersistableProductAttribute, MerchantStore, Language): ReadableProductAttributeEntity; getAttribute(Long, Long, MerchantStore, Language): ReadableProductAttributeEntity; getAttributesList(Long, MerchantStore, Language, int, int): ReadableProductAttributeList; deleteAttribute(Long, Long, MerchantStore); addOptionValueImage(MultipartFile, Long, MerchantStore, Language); removeOptionValueImage(Long, MerchantStore, Language); createAttributes(List<PersistableProductAttribute>, Long, MerchantStore): List<CodeEntity>; updateAttributes(List<PersistableProductAttribute>, Long, MerchantStore)
- **ProductOptionSetFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductOptionSetFacadeImpl.java) : ProductOptionSetFacade
  methods: get(Long, MerchantStore, Language): ReadableProductOptionSet; list(MerchantStore, Language): List<ReadableProductOptionSet>; create(PersistableProductOptionSet, MerchantStore, Language); update(Long, PersistableProductOptionSet, MerchantStore, Language); delete(Long, MerchantStore); exists(String, MerchantStore): boolean; list(MerchantStore, Language, String): List<ReadableProductOptionSet>
- **ProductPriceFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductPriceFacadeImpl.java) : ProductPriceFacade
  methods: save(PersistableProductPrice, MerchantStore): Long; list(String, Long, MerchantStore, Language): List<ReadableProductPrice>; list(String, MerchantStore, Language): List<ReadableProductPrice>; delete(Long, String, MerchantStore); get(String, Long, MerchantStore, Language): ReadableProductPrice
- **ProductTypeFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductTypeFacadeImpl.java) : ProductTypeFacade
  methods: getByMerchant(MerchantStore, Language, int, int): ReadableProductTypeList; get(MerchantStore, Long, Language): ReadableProductType; save(PersistableProductType, MerchantStore, Language): Long; update(PersistableProductType, Long, MerchantStore, Language); delete(Long, MerchantStore, Language); exists(String, MerchantStore, Language): boolean; get(MerchantStore, String, Language): ReadableProductType
- **ProductVariantFacadeImpl** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductVariantFacadeImpl.java) : ProductVariantFacade — Product instance management facade
  methods: get(Long, Long, MerchantStore, Language): ReadableProductVariant; exists(String, MerchantStore, Long, Language): boolean; create(PersistableProductVariant, Long, MerchantStore, Language): Long; update(Long, PersistableProductVariant, Long, MerchantStore, Language); delete(Long, Long, MerchantStore); list(Long, MerchantStore, Language, int, int): ReadableEntityList<ReadableProductVariant>
- **ProductVariantGroupFacadeImpl** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductVariantGroupFacadeImpl.java) : ProductVariantGroupFacade
  methods: get(Long, MerchantStore, Language): ReadableProductVariantGroup; create(PersistableProductVariantGroup, MerchantStore, Language): Long; update(Long, PersistableProductVariantGroup, MerchantStore, Language); delete(Long, Long, MerchantStore); list(Long, MerchantStore, Language, int, int): ReadableEntityList<ReadableProductVariantGroup>; addImage(MultipartFile, Long, MerchantStore, Language); removeImage(Long, Long, MerchantStore)
- **ProductVariationFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductVariationFacadeImpl.java) : ProductVariationFacade
  methods: get(Long, MerchantStore, Language): ReadableProductVariation; list(MerchantStore, Language, int, int): ReadableEntityList<ReadableProductVariation>; create(PersistableProductVariation, MerchantStore, Language): Long; update(Long, PersistableProductVariation, MerchantStore, Language); delete(Long, MerchantStore); exists(String, MerchantStore): boolean
- **ShippingConfigurationFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/shipping/ShippingConfigurationFacadeImpl.java) : ConfigurationsFacade
  methods: configurations(MerchantStore): List<ReadableConfiguration>; configuration(String, MerchantStore): ReadableConfiguration; saveConfiguration(PersistableConfiguration, MerchantStore); deleteConfiguration(String, MerchantStore)
- **shoppingCart.ShoppingCartFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/shoppingCart/ShoppingCartFacadeImpl.java) : v1.ShoppingCartFacade
  methods: get(Optional<String>, Long, MerchantStore, Language): ReadableShoppingCart
- **TaxFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/tax/TaxFacadeImpl.java) : TaxFacade
  methods: createTaxClass(PersistableTaxClass, MerchantStore, Language): Entity; deleteTaxClass(Long, MerchantStore, Language); taxClasses(MerchantStore, Language): ReadableEntityList<ReadableTaxClass>; updateTaxClass(Long, PersistableTaxClass, MerchantStore, Language); taxClass(String, MerchantStore, Language): ReadableTaxClass; existsTaxClass(String, MerchantStore, Language): boolean; deleteTaxRate(Long, MerchantStore, Language); taxRate(Long, MerchantStore, Language): ReadableTaxRate; createTaxRate(PersistableTaxRate, MerchantStore, Language): Entity; updateTaxRate(Long, PersistableTaxRate, MerchantStore, Language); existsTaxRate(String, MerchantStore, Language): boolean; taxRates(MerchantStore, Language): ReadableEntityList<ReadableTaxRate>
- **UserFacadeImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java) : UserFacade
  methods: findByUserName(String, String, Language): ReadableUser; findPermissionsByGroups(List<Integer>): List<ReadablePermission>; authorizedStore(String, String): boolean; authorizedGroup(String, List<String>); authenticatedUser(): String; create(PersistableUser, MerchantStore): ReadableUser; getByCriteria(Language, String, Criteria): ReadableUserList; delete(Long, String); update(Long, String, MerchantStore, PersistableUser): ReadableUser; changePassword(Long, String, UserPassword); listByCriteria(UserCriteria, int, int, Language): ReadableUserList; authorizedGroups(String, PersistableUser); userInRoles(String, List<String>): boolean; updateEnabled(MerchantStore, PersistableUser); authorizeStore(MerchantStore, String): boolean; findById(Long, MerchantStore, Language): ReadableUser; findByUserName(String): ReadableUser; sendResetPasswordEmail(ReadableUser, MerchantStore, Language); requestPasswordReset(String, String, MerchantStore, Language); verifyPasswordRequestToken(String, String); resetPassword(String, String, String)
- **Attribute** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/model/catalog/Attribute.java) : ShopEntity, Serializable
  methods: getName(): String; setName(String); getType(): String; setType(String); setValues(List<AttributeValue>); getValues(): List<AttributeValue>; setCode(String); getCode(): String; setReadOnlyValue(AttributeValue); getReadOnlyValue(): AttributeValue
- **AttributeValue** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/model/catalog/AttributeValue.java) : ShopEntity, Serializable
  methods: getName(): String; setName(String); isDefaultAttribute(): boolean; setDefaultAttribute(boolean); getImage(): String; setImage(String); getPrice(): String; setPrice(String); getDescription(): String; setDescription(String); getSortOrder(): int; setSortOrder(int)
- **QueryFilter** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/model/filter/QueryFilter.java) — Used in Category and Search to filter display based on other entities such as Manufacturer
  methods: getFilterCode(): String; setFilterCode(String); getFilterId(): Long; setFilterId(Long); getFilterType(): QueryFilterType; setFilterType(QueryFilterType)
- **QueryFilterType** (other enum, sm-shop/src/main/java/com/salesmanager/shop/store/model/filter/QueryFilterType.java)
  values: BRAND
- **PaginationData** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/model/paging/PaginationData.java) : Serializable — POJO representation of pagination
  methods: getPageSize(): int; getPageNumber(): int — The current page number this pagination object represents; getOffset(): int — The offset for this pagination object. The offset determines what index (0 index) to start retrieving results from.; getNext(): PaginationData — Creates a new pagination object representing the next page; getPrevious(): PaginationData — Creates a new pagination object representing the previous page; getCurrentPage(): int; setCurrentPage(int); getTotalCount(): int; setTotalCount(int); getTotalPages(): int; getCountByPage(): int; setCountByPage(int); setTotalPages(int)
- **AutoCompleteRequest** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/model/search/AutoCompleteRequest.java)
  methods: toJSONString(String): String; getCollectionName(): String — keyword_en_default *; getMerchantCode(): String; setMerchantCode(String); getLanguageCode(): String; setLanguageCode(String)
- **AbstractCustomerServices** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/security/AbstractCustomerServices.java) : UserDetailsService
  methods: loadUserByUsername(String): UserDetails
- **AuthenticationRequest** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/AuthenticationRequest.java) : Serializable
  methods: getUsername(): String; setUsername(String); getPassword(): String; setPassword(String)
- **AuthenticationResponse** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/AuthenticationResponse.java) : Entity, Serializable
  methods: getToken(): String
- **AuthenticationTokenFilter** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/AuthenticationTokenFilter.java) : OncePerRequestFilter
  config: authToken.header
- **CustomerServicesImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/security/CustomerServicesImpl.java) : AbstractCustomerServices
- **JWTTokenUtil** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/security/JWTTokenUtil.java) : Serializable — Used for managing token based authentication for customer and user
  config: jwt.secret, jwt.expiration
  methods: getUsernameFromToken(String): String; getIssuedAtDateFromToken(String): Date; getExpirationDateFromToken(String): Date; getAudienceFromToken(String): String; getClaimFromToken(String, Function<Claims, T>): T; generateToken(UserDetails): String; canTokenBeRefreshedWithGrace(String, Date): Boolean; canTokenBeRefreshed(String, Date): Boolean; refreshToken(String): String; validateToken(String, UserDetails): Boolean
- **PasswordRequest** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/PasswordRequest.java) : AuthenticationRequest
  methods: getCurrent(): String; setCurrent(String); getRepeatPassword(): String; setRepeatPassword(String)
- **ResetPasswordRequest** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/ResetPasswordRequest.java) : Serializable
  methods: getUsername(): String; setUsername(String); getReturnUrl(): String; setReturnUrl(String)
- **RestAuthenticationEntryPoint** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/security/RestAuthenticationEntryPoint.java) : AuthenticationEntryPoint, InitializingBean, Ordered
  methods: commence(HttpServletRequest, HttpServletResponse, AuthenticationException); getOrder(): int; afterPropertiesSet()
- **ServicesAuthenticationEntryPoint** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/ServicesAuthenticationEntryPoint.java) : AuthenticationEntryPoint, InitializingBean, Ordered
  methods: commence(HttpServletRequest, HttpServletResponse, AuthenticationException); getOrder(): int; afterPropertiesSet()
- **ServicesAuthenticationSuccessHandler** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/ServicesAuthenticationSuccessHandler.java) : SimpleUrlAuthenticationSuccessHandler
  methods: onAuthenticationSuccess(HttpServletRequest, HttpServletResponse, Authentication); setRequestCache(RequestCache)
- **SocialCustomerServicesImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/security/SocialCustomerServicesImpl.java) : UserDetailsService
  methods: loadUserByUsername(String): UserDetails
- **admin.AdminAccessDeniedHandler** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/admin/AdminAccessDeniedHandler.java) : AccessDeniedHandler
  methods: handle(HttpServletRequest, HttpServletResponse, AccessDeniedException); getAccessDeniedUrl(): String; setAccessDeniedUrl(String)
- **JWTAdminAuthenticationManager** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/security/admin/JWTAdminAuthenticationManager.java) : CustomAuthenticationManager
  methods: attemptAuthentication(HttpServletRequest, HttpServletResponse): Authentication; successfullAuthentication(HttpServletRequest, HttpServletResponse, Authentication); unSuccessfullAuthentication(HttpServletRequest, HttpServletResponse)
- **JWTAdminAuthenticationProvider** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/admin/JWTAdminAuthenticationProvider.java) : DaoAuthenticationProvider — Custom authautentication provider for admin api
  methods: getJwtAdminDetailsService(): UserDetailsService; setJwtAdminDetailsService(UserDetailsService); authenticate(Authentication): Authentication; supports(Class<?>): boolean
- **JWTAdminServicesImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/security/admin/JWTAdminServicesImpl.java) : UserDetailsService
  methods: loadUserByUsername(String): UserDetails
- **CustomAuthenticationException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/common/CustomAuthenticationException.java) : AuthenticationException
- **CustomAuthenticationManager** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/security/common/CustomAuthenticationManager.java) — Abstract authentication manager to be used by various internal Authentication manager invoked from a SecurityFilter placed in the security filter chain of given http configuration.
  config: authToken.header
  methods: getTokenHeader(): String; setTokenHeader(String); authenticateRequest(HttpServletRequest, HttpServletResponse); attemptAuthentication(HttpServletRequest, HttpServletResponse): Authentication; successfullAuthentication(HttpServletRequest, HttpServletResponse, Authentication); unSuccessfullAuthentication(HttpServletRequest, HttpServletResponse)
- **JWTCustomerAuthenticationManager** (component class, sm-shop/src/main/java/com/salesmanager/shop/store/security/customer/JWTCustomerAuthenticationManager.java) : CustomAuthenticationManager
  methods: attemptAuthentication(HttpServletRequest, HttpServletResponse): Authentication; successfullAuthentication(HttpServletRequest, HttpServletResponse, Authentication); unSuccessfullAuthentication(HttpServletRequest, HttpServletResponse)
- **JWTCustomerAuthenticationProvider** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/customer/JWTCustomerAuthenticationProvider.java) : DaoAuthenticationProvider — Custom authautentication provider for customer api
  methods: authenticate(Authentication): Authentication; supports(Class<?>): boolean; getJwtCustomerDetailsService(): UserDetailsService; setJwtCustomerDetailsService(UserDetailsService)
- **JWTCustomerServicesImpl** (service class, sm-shop/src/main/java/com/salesmanager/shop/store/security/customer/JWTCustomerServicesImpl.java) : AbstractCustomerServices
- **CredentialsException** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/services/CredentialsException.java) : Exception
- **CredentialsService** (other interface, sm-shop/src/main/java/com/salesmanager/shop/store/security/services/CredentialsService.java)
  methods: validateCredentials(String, String, MerchantStore, Language) — Password validation with specific rules; generatePassword(MerchantStore, Language): String — Generates password based on specific rules
- **CredentialsServiceImpl** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/services/CredentialsServiceImpl.java) : CredentialsService — Internal credentials service
  methods: validateCredentials(String, String, MerchantStore, Language); generatePassword(MerchantStore, Language): String
- **CustomerDetails** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/user/CustomerDetails.java) : User
  methods: getEmail(): String; setEmail(String); getId(): Long; setId(Long); getFirstName(): String; setFirstName(String); getLastName(): String; setLastName(String)
- **JWTUser** (other class, sm-shop/src/main/java/com/salesmanager/shop/store/security/user/JWTUser.java) : UserDetails
  methods: getId(): Long; getUsername(): String; isAccountNonExpired(): boolean; isAccountNonLocked(): boolean; isCredentialsNonExpired(): boolean; getFirstname(): String; getLastname(): String; getEmail(): String; getPassword(): String; getAuthorities(): Collection<? extends GrantedAuthority>; isEnabled(): boolean; getLastPasswordResetDate(): Date
- **ReadableEntityUtil** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/util/ReadableEntityUtil.java)
  methods: createReadableList(Page<T>, List<R>): ReadableEntityList<R>
- **AbstractimageFilePath** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/AbstractimageFilePath.java) : ImageFilePath
  methods: getBasePath(MerchantStore): String; setBasePath(String); setContentUrlPath(String); getProperties(): Properties; setProperties(Properties); buildStaticImageUtils(MerchantStore, String): String — Builds a static content image file path that can be used by image servlet utility for getting the physical image; buildStaticImageUtils(MerchantStore, String, String): String — Builds a static content image file path that can be used by image servlet utility for getting the physical image by specifying the image type; buildManufacturerImageUtils(MerchantStore, Manufacturer, String): String — Builds a manufacturer image file path that can be used by image servlet utility for getting the physical image; buildProductImageUtils(MerchantStore, Product, String): String — Builds a product image file path that can be used by image servlet utility for getting the physical image; buildProductImageUtils(MerchantStore, String, String): String — Builds a default product image file path that can be used by image servlet utility for getting the physical image; buildLargeProductImageUtils(MerchantStore, String, String): String — Builds a large product image file path that can be used by the image servlet; buildStoreLogoFilePath(MerchantStore): String — Builds a merchant store logo path; buildProductPropertyImageFilePath(MerchantStore, String): String — Builds product property image url path; buildProductPropertyImageUtils(MerchantStore, String): String; buildCustomTypeImageUtils(MerchantStore, String, FileContentType): String; buildStaticContentFilePath(MerchantStore, String): String — Builds static file url path
- **utils.AdminAccessDeniedHandler** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/AdminAccessDeniedHandler.java) : AccessDeniedHandler
  methods: handle(HttpServletRequest, HttpServletResponse, AccessDeniedException); getAccessDeniedUrl(): String; setAccessDeniedUrl(String)
- **AppConfiguration** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/AppConfiguration.java)
  methods: getProperties(): Properties; setProperties(Properties); getProperty(String): String
- **AuthorizationUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/AuthorizationUtils.java) — Performs authorization check for REST Api - check if user is in role - check if user can perform actions on marchant
  methods: authenticatedUser(): String; authorizeUser(String, List<String>, MerchantStore)
- **utils.BeanUtils** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/BeanUtils.java)
  methods: newInstance(): BeanUtils; getPropertyValue(Object, String): Object
- **CaptchaRequestUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/CaptchaRequestUtils.java) — Creates a request to reCaptcha 2 https://www.google.com/recaptcha/api/siteverify Throws an exception if it can't connect to reCaptcha returns true or false if validation has passed
  config: config.recaptcha.secretKey
  methods: checkCaptcha(String): boolean
- **CloudFilePathUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/CloudFilePathUtils.java) : AbstractimageFilePath
  methods: getBasePath(MerchantStore): String; setBasePath(String); getContextPath(): String; buildStaticImageUtils(MerchantStore, String): String — Builds a static content image file path that can be used by image servlet utility for getting the physical image; buildStaticImageUtils(MerchantStore, String, String): String — Builds a static content image file path that can be used by image servlet utility for getting the physical image by specifying the image type; setContentUrlPath(String)
- **DateUtil** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/DateUtil.java)
  methods: generateTimeStamp(): String — Generates a time stamp yyyymmddhhmmss; formatDate(Date): String — yyyy-MM-dd; formatYear(Date): String; formatLongDate(Date): String; formatDateMonthString(Date): String — yy-MMM-dd; getDate(String): Date; addDaysToCurrentDate(int): Date; getDate(): Date; getPresentDate(): String; getPresentYear(): String; dateBeforeEqualsDate(Date, Date): boolean; processPostedDates(HttpServletRequest); getEndDate(): Date; getStartDate(): Date
- **EmailTemplatesUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/EmailTemplatesUtils.java)
  methods: sendOrderEmail(String, Customer, Order, Locale, Language, MerchantStore, String) — Sends an email to the customer after a completed order; sendRegistrationEmail(PersistableCustomer, MerchantStore, Locale, String) — Sends an email to the customer after registration; sendContactEmail(ContactForm, MerchantStore, Locale, String); sendUpdateOrderStatusEmail(Customer, Order, OrderStatusHistory, MerchantStore, Locale, String) — Send an email to the customer with last order status; sendOrderDownloadEmail(Customer, Order, MerchantStore, Locale, String) — Send download email instructions to customer; changePasswordNotificationEmail(Customer, MerchantStore, Locale, String) — Sends a change password notification email to the Customer
- **EmailUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/EmailUtils.java)
  methods: createEmailObjectsMap(String, MerchantStore, LabelUtils, Locale): Map<String, String> — Builds generic html email information
- **utils.Enum** (other annotation, sm-shop/src/main/java/com/salesmanager/shop/utils/Enum.java)
- **utils.EnumValidator** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/EnumValidator.java) : ConstraintValidator<Enum, String> — Validates values of a String used as payload in REST service Solution taken from https://funofprograming.wordpress.com/2016/09/29/java-enum-validator/
  methods: initialize(Enum); isValid(String, ConstraintValidatorContext): boolean
- **utils.FieldMatch** (other annotation, sm-shop/src/main/java/com/salesmanager/shop/utils/FieldMatch.java) — Validation annotation to validate that 2 fields have the same value. An array of fields and their matching confirmation fields can be supplied. Example, compare 1 pair of fields:
- **utils.FieldMatch.List** (other annotation, sm-shop/src/main/java/com/salesmanager/shop/utils/FieldMatch.java) — Defines several <code>@FieldMatch</code> annotations on the same element
- **utils.FieldMatchValidator** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/FieldMatchValidator.java) : ConstraintValidator<FieldMatch, Object>
  methods: initialize(FieldMatch); isValid(Object, ConstraintValidatorContext): boolean
- **FileNameUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/FileNameUtils.java) — Determines if a file name seems to be valid. This utility opens the door to the validation of a file name and see if it meets the following - has an extension - has a name - ... your own rules ...
  methods: validFileName(String): boolean
- **FilePathUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java)
  methods: buildStaticFilePath(String, String): String — Builds a static content content file path that can be used by image servlet utility for getting the physical image Example: /files/<storeCode>/; buildStaticFilePath(MerchantStore): String; buildAdminDownloadProductFilePath(MerchantStore, DigitalProduct): String — Example: /admin/files/downloads/<storeCode>/<product>; buildOrderDownloadProductFilePath(MerchantStore, ReadableOrderProductDownload, Long): String — Example: /shop/order/download/<orderId>.html; buildStaticFileAbsolutePath(MerchantStore, String): String — Example: /<baseImagePath>/files/<storeCode>/STATIC_FILE/<fileName> Or example: /<shopScheme>://<domainName>/<contextPath>/files/<storeCode>/; buildStoreUri(MerchantStore, HttpServletRequest): String — Example: http[s]://<scheme>/<domainName>/<contextPath>; buildStoreUri(MerchantStore, String): String — \/<contextPath>; buildRelativeStoreUri(HttpServletRequest, MerchantStore): String; buildCustomerUri(MerchantStore, String): String — Access to the customer section; buildAdminUri(MerchantStore, HttpServletRequest): String; buildCategoryUrl(MerchantStore, String, String): String; buildProductUrl(MerchantStore, String, String): String; getContextPath(): String; validUrl(String): String; buildBaseUrl(String, MerchantStore): String; buildStoreForwardedUri(MerchantStore, HttpServletRequest): String — Requires web server headers to build image URL for social media sharing.<br/> Nginx configuration example: <pre> proxy_set_header X-Forwarded-Proto $scheme; proxy_set_header X-Forwarded-Host $scheme://$host; proxy_set_header X-Forwarded-Ser; isValidURL(String): boolean
- **GeoLocationUtils** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/GeoLocationUtils.java)
  methods: getClientIpAddress(HttpServletRequest): String
- **ImageFilePath** (component interface, sm-shop/src/main/java/com/salesmanager/shop/utils/ImageFilePath.java)
  methods: getContextPath(): String — Context path configured in shopizer-properties.xml; getBasePath(MerchantStore): String; buildStaticImageUtils(MerchantStore, String): String — Builds a static content image file path that can be used by image servlet utility for getting the physical image; buildStaticImageUtils(MerchantStore, String, String): String — Builds a static content image file path that can be used by image servlet utility for getting the physical image by specifying the image type; buildManufacturerImageUtils(MerchantStore, Manufacturer, String): String — Builds a manufacturer image file path that can be used by image servlet utility for getting the physical image; buildProductImageUtils(MerchantStore, Product, String): String — Builds a product image file path that can be used by image servlet utility for getting the physical image; buildProductImageUtils(MerchantStore, String, String): String — Builds a default product image file path that can be used by image servlet utility for getting the physical image; buildLargeProductImageUtils(MerchantStore, String, String): String — Builds a large product image file path that can be used by the image servlet; buildStoreLogoFilePath(MerchantStore): String — Builds a merchant store logo path; buildProductPropertyImageUtils(MerchantStore, String): String — Builds product property image url path; buildCustomTypeImageUtils(MerchantStore, String, FileContentType): String — A custom file type image handler; buildStaticContentFilePath(MerchantStore, String): String — Builds static file path
- **ImageFilePathUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/ImageFilePathUtils.java) : AbstractimageFilePath — To be used when using an external web server for managing images <beans:bean id="img" class="com.salesmanager.shop.utils.LocalImageFilePathUtils"> <beans:property name="basePath" value="/static" /> </beans:bean>
  methods: getBasePath(MerchantStore): String; setBasePath(String); getContextPath(): String; setContentUrlPath(String)
- **LabelUtils** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/LabelUtils.java) : ApplicationContextAware
  methods: setApplicationContext(ApplicationContext); getMessage(String, Locale): String; getMessage(String, Locale, String): String; getMessage(String, String[], Locale): String
- **LanguageUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/LanguageUtils.java)
  methods: getServiceLanguage(String): Language; getRequestLanguage(HttpServletRequest, HttpServletResponse): Language — Determines request language based on store rules; getRESTLanguage(HttpServletRequest, NativeWebRequest): Language — Should be used by rest web services
- **LocalImageFilePathUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/LocalImageFilePathUtils.java) : AbstractimageFilePath
  methods: getBasePath(MerchantStore): String; setBasePath(String); buildStaticimageUtils(MerchantStore, String): String — Builds a static content image file path that can be used by image servlet utility for getting the physical image; buildStaticimageUtils(MerchantStore, String, String): String — Builds a static content image file path that can be used by image servlet utility for getting the physical image by specifying the image type; buildManufacturerimageUtils(MerchantStore, Manufacturer, String): String — Builds a manufacturer image file path that can be used by image servlet utility for getting the physical image; buildProductimageUtils(MerchantStore, Product, String): String — Builds a product image file path that can be used by image servlet utility for getting the physical image; buildProductimageUtils(MerchantStore, String, String): String — Builds a default product image file path that can be used by image servlet utility for getting the physical image; buildLargeProductimageUtils(MerchantStore, String, String): String — Builds a large product image file path that can be used by the image servlet; buildStoreLogoFilePath(MerchantStore): String — Builds a merchant store logo path; buildProductPropertyimageUtils(MerchantStore, String): String — Builds product property image url path; getContextPath(): String; setContentUrlPath(String)
- **LocaleUtils** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/LocaleUtils.java)
  methods: getLocale(Language): Locale; getLocale(MerchantStore): Locale — Creates a Locale object for currency format only with country code This method ignoes the language
- **MerchantUtils** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/MerchantUtils.java)
  methods: getFooterMessage(MerchantStore, String, String): String; getBigDecimal(String): BigDecimal — Locale based bigdecimal parser
- **SanitizeUtils** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/SanitizeUtils.java)
  methods: getSafeString(String): String; getSafeRequestParamString(String): String
- **ServerConfig** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/ServerConfig.java) : ApplicationListener<WebServerInitializedEvent>
  methods: onApplicationEvent(WebServerInitializedEvent); getApplicationHost(): String; setApplicationHost(String)
- **ServiceRequestCriteriaBuilderUtils** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/ServiceRequestCriteriaBuilderUtils.java)
  methods: buildRequestCriterias(Criteria, Map<String, String>, HttpServletRequest): Criteria — Binds request parameter values to specific request criterias; buildRequest(Map<String, String>, HttpServletRequest): Criteria — deprecated *
- **SessionUtil** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/SessionUtil.java)
  methods: getSessionAttribute(String, HttpServletRequest): T; removeSessionAttribute(String, HttpServletRequest); setSessionAttribute(String, Object, HttpServletRequest)
- **TokenizeTool** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/TokenizeTool.java)
  methods: tokenizeString(String): String
- **UserUtils** (other class, sm-shop/src/main/java/com/salesmanager/shop/utils/UserUtils.java)
  methods: userInGroup(User, String): boolean
- **WebApplicationCacheUtils** (component class, sm-shop/src/main/java/com/salesmanager/shop/utils/WebApplicationCacheUtils.java)
  methods: getFromCache(String): Object; putInCache(String, Object)
- **validation.BeanUtils** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/validation/BeanUtils.java)
  methods: newInstance(): BeanUtils; getPropertyValue(Object, String): Object
- **validation.Enum** (other annotation, sm-shop-model/src/main/java/com/salesmanager/shop/validation/Enum.java)
- **validation.EnumValidator** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/validation/EnumValidator.java) : ConstraintValidator<Enum, String> — Validates values of a String used as payload in REST service Solution taken from https://funofprograming.wordpress.com/2016/09/29/java-enum-validator/
  methods: initialize(Enum); isValid(String, ConstraintValidatorContext): boolean
- **validation.FieldMatch** (other annotation, sm-shop-model/src/main/java/com/salesmanager/shop/validation/FieldMatch.java) — Validation annotation to validate that 2 fields have the same value. An array of fields and their matching confirmation fields can be supplied. Example, compare 1 pair of fields:
- **validation.FieldMatch.List** (other annotation, sm-shop-model/src/main/java/com/salesmanager/shop/validation/FieldMatch.java) — Defines several <code>@FieldMatch</code> annotations on the same element
- **validation.FieldMatchValidator** (other class, sm-shop-model/src/main/java/com/salesmanager/shop/validation/FieldMatchValidator.java) : ConstraintValidator<FieldMatch, Object>
  methods: initialize(FieldMatch); isValid(Object, ConstraintValidatorContext): boolean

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
