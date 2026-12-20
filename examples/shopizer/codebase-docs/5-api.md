# API
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

313 HTTP endpoints, grouped by business area. **changes** = tables the endpoint may write ("reads only" when it writes none). Every detail per endpoint (tables read, outside systems, classes it goes through): [reference/api](reference/api.md).

Areas: [Catalog](#catalog) (9) · [Category](#category) (10) · [Configurations](#configurations) (4) · [Content](#content) (30) · [Customer](#customer) (24) · [Default](#default) (1) · [Error](#error) (1) · [Exception](#exception) (6) · [Files](#files) (2) · [Images](#images) (4) · [Marketplace](#marketplace) (3) · [Merchant store](#merchant-store) (15) · [Order](#order) (23) · [Payment](#payment) (3) · [Product](#product) (110) · [References](#references) (5) · [Search](#search) (2) · [Security](#security) (3) · [Shipping](#shipping) (13) · [Shopping cart](#shopping-cart) (9) · [System](#system) (8) · [Tax](#tax) (12) · [User](#user) (14) · [V0](#v0) (2)

## Catalog
9 endpoints in CatalogApi.
- **CatalogApi**: admin management of catalogs and their category entries.

| endpoint | changes | handler |
|---|---|---|
| `POST /api/v1/private/catalog` | CATALOG, CATALOG_ENTRY | [`CatalogApi.createCatalog`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L76) |
| `GET /api/v1/private/catalog/unique` | reads only | [`CatalogApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L59) |
| `DELETE /api/v1/private/catalog/{id}` | CATALOG, CATALOG_ENTRY | [`CatalogApi.deleteCatalog`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L125) |
| `GET /api/v1/private/catalog/{id}` | reads only | [`CatalogApi.getCatalog`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L108) |
| `PATCH /api/v1/private/catalog/{id}` | CATALOG, CATALOG_ENTRY | [`CatalogApi.updateCatalog`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L91) |
| `POST /api/v1/private/catalog/{id}` | CATALOG_ENTRY | [`CatalogApi.addCatalogEntry`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L139) |
| `GET /api/v1/private/catalog/{id}/entry` | reads only | [`CatalogApi.getCatalogEntry`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L184) |
| `DELETE /api/v1/private/catalog/{id}/entry/{entryId}` | CATALOG_ENTRY | [`CatalogApi.removeCatalogEntry`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L165) |
| `GET /api/v1/private/catalogs` | reads only | [`CatalogApi.getCatalogs`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L41) |

## Category
10 endpoints in CategoryApi.
- **CategoryApi**: public category browsing and admin create, update, move, delete.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/category` | reads only | [`CategoryApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L112) |
| `GET /api/v1/category/product/{ProductId}` | reads only | [`CategoryApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L132) |
| `GET /api/v1/category/{friendlyUrl}` | reads only | [`CategoryApi.getByfriendlyUrl`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L79) |
| `GET /api/v1/category/{id}` | reads only | [`CategoryApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L65) |
| `POST /api/v1/private/category` | CATEGORY, CATEGORY_DESCRIPTION | [`CategoryApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L146) |
| `GET /api/v1/private/category/unique` | reads only | [`CategoryApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L95) |
| `DELETE /api/v1/private/category/{id}` | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT +11 | [`CategoryApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L222) |
| `PUT /api/v1/private/category/{id}` | CATEGORY, CATEGORY_DESCRIPTION | [`CategoryApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L166) |
| `PUT /api/v1/private/category/{id}/move/{parent}` | CATEGORY, CATEGORY_DESCRIPTION | [`CategoryApi.move`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L202) |
| `PATCH /api/v1/private/category/{id}/visible` | CATEGORY, CATEGORY_DESCRIPTION | [`CategoryApi.updateVisible`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L184) |

## Configurations
4 endpoints in CacheApi, ConfigurationsApi.
- **CacheApi**: clears cached entries for one store.
- **ConfigurationsApi**: admin payment and shipping configuration endpoints; flows show no project calls.

| endpoint | changes | handler |
|---|---|---|
| `DELETE /api/v1/auth/cache/store/{storeId}/clear` | reads only | [`CacheApi.clearCache`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/CacheApi.java#L36) |
| `GET /api/v1/private/configurations/payment` | - | [`ConfigurationsApi.listPaymentConfigurations`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java#L51) |
| `POST /api/v1/private/configurations/payment` | - | [`ConfigurationsApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java#L31) |
| `GET /api/v1/private/configurations/shipping` | - | [`ConfigurationsApi.listShippingConfigurations`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java#L73) |

## Content
30 endpoints in ContentAdministrationApi, ContentApi.
- **ContentAdministrationApi**: admin file browser: list, upload, rename, remove and download content images.
- **ContentApi**: content pages, boxes and files, public reads and admin edits.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/content/boxes` | reads only | [`ContentApi.boxes`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L118) |
| `GET /api/v1/content/boxes/{code}` | reads only | [`ContentApi.getBoxByCode`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L355) |
| `DELETE /api/v1/content/folder` | - | [`ContentApi.addFolder`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L375) |
| `GET /api/v1/content/images` | - | [`ContentApi.images`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L392) |
| `GET /api/v1/content/images/download` | - | [`ContentAdministrationApi.download`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L164) |
| `GET /api/v1/content/pages/name/{name}` | reads only | [`ContentApi.pageByName`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L157) |
| `GET /api/v1/content/pages/{code}` | reads only | [`ContentApi.page`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L139) |
| `GET /api/v1/content/summary` | - | [`ContentApi.pagesSummary`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L99) |
| `DELETE /api/v1/private/content` | - | [`ContentApi.deleteFile`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L510) |
| `GET /api/v1/private/content/any/{code}` | reads only | [`ContentApi.content`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L321) |
| `POST /api/v1/private/content/box` | CONTENT, CONTENT_DESCRIPTION | [`ContentApi.createBox`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L176) |
| `GET /api/v1/private/content/box/{code}/exists` | reads only | [`ContentApi.boxExists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L193) |
| `DELETE /api/v1/private/content/box/{id}` | CONTENT, CONTENT_DESCRIPTION | [`ContentApi.deleteBox`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L276) |
| `PUT /api/v1/private/content/box/{id}` | CONTENT, CONTENT_DESCRIPTION | [`ContentApi.updateBox`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L306) |
| `GET /api/v1/private/content/boxes/{code}` | reads only | [`ContentApi.manageBoxByCode`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L346) |
| `GET /api/v1/private/content/folder` | - | [`ContentAdministrationApi.folder`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L105) |
| `POST /api/v1/private/content/images/add` | - | [`ContentAdministrationApi.upload`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L123) |
| `DELETE /api/v1/private/content/images/remove` | - | [`ContentAdministrationApi.remove`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L213) |
| `POST /api/v1/private/content/images/rename` | - | [`ContentAdministrationApi.rename`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L186) |
| `GET /api/v1/private/content/list` | - | [`ContentAdministrationApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L83) |
| `POST /api/v1/private/content/page` | CONTENT, CONTENT_DESCRIPTION | [`ContentApi.createPage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L231) |
| `GET /api/v1/private/content/page/{code}/exists` | reads only | [`ContentApi.pageExists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L209) |
| `DELETE /api/v1/private/content/page/{id}` | CONTENT, CONTENT_DESCRIPTION | [`ContentApi.deletePage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L255) |
| `PUT /api/v1/private/content/page/{id}` | CONTENT, CONTENT_DESCRIPTION | [`ContentApi.updatePage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L291) |
| `GET /api/v1/private/content/pages` | reads only | [`ContentApi.pages`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L86) |
| `DELETE /api/v1/private/content/{id}` | CONTENT, CONTENT_DESCRIPTION | [`ContentApi.deleteContent`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L477) |
| `PUT /api/v1/private/content/{id}` | - | [`ContentApi.updatePage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L457) |
| `GET /api/v1/private/contents/any` | reads only | [`ContentApi.contents`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L333) |
| `POST /api/v1/private/file` | - | [`ContentApi.upload`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L412) |
| `POST /api/v1/private/files` | - | [`ContentApi.uploadMultipleFiles`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L432) |

## Customer
24 endpoints in AuthenticateCustomerApi, CustomerApi, CustomerNewsletterApi, CustomerReviewApi, ResetCustomerPasswordApi.
- **AuthenticateCustomerApi**: customer register, login, token refresh and password change.
- **CustomerApi**: admin customer management and the logged-in customer's profile and address.
- **CustomerNewsletterApi**: newsletter sign-up, update and removal by email.
- **CustomerReviewApi**: reviews written about customers.
- **ResetCustomerPasswordApi**: customer password reset request, token check and new password.

| endpoint | changes | handler |
|---|---|---|
| `DELETE /api/v1/auth/customer` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`CustomerApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L183) |
| `PATCH /api/v1/auth/customer` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`CustomerApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L171) |
| `PATCH /api/v1/auth/customer/address` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`CustomerApi.updateAuthUserAddress`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L159) |
| `POST /api/v1/auth/customer/password` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`AuthenticateCustomerApi.changePassword`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java#L215) |
| `GET /api/v1/auth/customer/refresh` | - | [`AuthenticateCustomerApi.refreshToken`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java#L198) |
| `POST /api/v1/customer/login` | - | [`AuthenticateCustomerApi.authenticate`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java#L157) |
| `POST /api/v1/customer/password/reset/request` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`ResetCustomerPasswordApi.passwordResetRequest`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java#L55) |
| `POST /api/v1/customer/register` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`AuthenticateCustomerApi.register`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java#L94) |
| `POST /api/v1/customer/{store}/password/{token}` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`ResetCustomerPasswordApi.changePassword`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java#L105) |
| `GET /api/v1/customer/{store}/reset/{token}` | reads only | [`ResetCustomerPasswordApi.passwordResetVerify`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java#L75) |
| `GET /api/v1/customers/{id}/reviews` | reads only | [`CustomerReviewApi.getAll`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java#L78) |
| `POST /api/v1/newsletter` | CUSTOMER_OPTIN | [`CustomerNewsletterApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java#L49) |
| `DELETE /api/v1/newsletter/{email}` | - | [`CustomerNewsletterApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java#L81) |
| `PUT /api/v1/newsletter/{email}` | - | [`CustomerNewsletterApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java#L66) |
| `POST /api/v1/private/customer` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`CustomerApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L62) |
| `GET /api/v1/private/customer/profile` | reads only | [`CustomerApi.getAuthUser`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L149) |
| `DELETE /api/v1/private/customer/{id}` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`CustomerApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L91) |
| `GET /api/v1/private/customer/{id}` | reads only | [`CustomerApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L133) |
| `PUT /api/v1/private/customer/{id}` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`CustomerApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L71) |
| `PATCH /api/v1/private/customer/{id}/address` | CUSTOMER, CUSTOMER_ATTRIBUTE | [`CustomerApi.updateAddress`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L81) |
| `GET /api/v1/private/customers` | reads only | [`CustomerApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L116) |
| `POST /api/v1/private/customers/{id}/reviews` | CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION | [`CustomerReviewApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java#L64) |
| `DELETE /api/v1/private/customers/{id}/reviews/{reviewId}` | CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION | [`CustomerReviewApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java#L98) |
| `PUT /api/v1/private/customers/{id}/reviews/{reviewid}` | reads only | [`CustomerReviewApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java#L88) |

## Default
1 endpoints in DefaultController.
- **DefaultController**: returns application version and build time at `GET /`.

| endpoint | changes | handler |
|---|---|---|
| `GET /` | - | [`DefaultController.version`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/DefaultController.java#L18) |

## Error
1 endpoints in ShopErrorController.
- **ShopErrorController**: catch-all handler for `/error`.

| endpoint | changes | handler |
|---|---|---|
| `GET /error` | - | [`ShopErrorController.handleCatchAllException`](../sm-shop/src/main/java/com/salesmanager/shop/store/controller/error/ShopErrorController.java#L78) |

## Exception
6 endpoints in RestErrorHandler.
- **RestErrorHandler**: maps exceptions to JSON error responses with HTTP status.

| endpoint | changes | handler |
|---|---|---|
| `ANY /` | - | [`RestErrorHandler.handleServiceException`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L24) |
| `ANY /` | - | [`RestErrorHandler.handleServiceException`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L43) |
| `ANY /` | - | [`RestErrorHandler.handleServiceException`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L57) |
| `ANY /` | - | [`RestErrorHandler.handleServiceException`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L67) |
| `ANY /` | - | [`RestErrorHandler.handleServiceException`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L78) |
| `ANY /` | - | [`RestErrorHandler.handleRestApiException`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L89) |

## Files
2 endpoints in FilesController.
- **FilesController**: serves static files and digital product downloads.

| endpoint | changes | handler |
|---|---|---|
| `ANY /admin/files/downloads/{storeCode}/{fileName}.{extension}` | - | [`FilesController.downloadProduct`](../sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java#L70) |
| `ANY /static/files/{storeCode}/{fileName}.{extension}` | - | [`FilesController.downloadFile`](../sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java#L41) |

## Images
4 endpoints in ImagesController.
- **ImagesController**: serves product, logo and content images, with a placeholder when missing.

| endpoint | changes | handler |
|---|---|---|
| `ANY /static/files/{storeCode}/{imageType}/{imageName}.{extension}` | - | [`ImagesController.printImage`](../sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java#L71) |
| `ANY /static/products/{storeCode}/{productCode}/{imageName}.{extension}` | - | [`ImagesController.printImage`](../sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java#L211) |
| `ANY /static/products/{storeCode}/{productCode}/{imageSize}/{imageName}.{extension}` | - | [`ImagesController.printImage`](../sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java#L161) |
| `ANY /static/{storeCode}/{imageType}/{productCode}/{imageName}.{extension}` | - | [`ImagesController.printImage`](../sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java#L113) |

## Marketplace
3 endpoints in MarketPlaceApi.
- **MarketPlaceApi**: marketplace view and new store signup with token verification.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/marketplace/{store}` | reads only | [`MarketPlaceApi.marketPlace`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java#L54) |
| `POST /api/v1/store/signup` | reads only | [`MarketPlaceApi.signup`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java#L64) |
| `GET /api/v1/store/{store}/signup/{token}` | - | [`MarketPlaceApi.storeSignupVerify`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java#L95) |

## Merchant store
15 endpoints in MerchantStoreApi.
- **MerchantStoreApi**: store create, update, delete, branding, child stores and languages.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/merchant/{code}/children` | reads only | [`MerchantStoreApi.children`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L268) |
| `GET /api/v1/private/merchant/{code}/stores` | reads only | [`MerchantStoreApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L104) |
| `POST /api/v1/private/store` | MERCHANT_STORE | [`MerchantStoreApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L210) |
| `DELETE /api/v1/private/store/{code}` | MERCHANT_STORE | [`MerchantStoreApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L356) |
| `GET /api/v1/private/store/{code}` | reads only | [`MerchantStoreApi.storeFull`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L88) |
| `PUT /api/v1/private/store/{code}` | MERCHANT_STORE | [`MerchantStoreApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L227) |
| `GET /api/v1/private/store/{code}/marketing` | reads only | [`MerchantStoreApi.getStoreMarketing`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L252) |
| `POST /api/v1/private/store/{code}/marketing` | MERCHANT_CONFIGURATION | [`MerchantStoreApi.saveStoreMarketing`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L283) |
| `DELETE /api/v1/private/store/{code}/marketing/logo` | MERCHANT_STORE | [`MerchantStoreApi.deleteStoreLogo`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L333) |
| `POST /api/v1/private/store/{code}/marketing/logo` | MERCHANT_STORE | [`MerchantStoreApi.addLogo`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L294) |
| `GET /api/v1/private/stores` | reads only | [`MerchantStoreApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L124) |
| `GET /api/v1/private/stores/names` | reads only | [`MerchantStoreApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L166) |
| `GET /api/v1/store/languages` | reads only | [`MerchantStoreApi.supportedLanguages`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L200) |
| `GET /api/v1/store/unique` | reads only | [`MerchantStoreApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L346) |
| `GET /api/v1/store/{code}` | reads only | [`MerchantStoreApi.store`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L79) |

## Order
23 endpoints in OrderApi, OrderPaymentApi, OrderShippingApi, OrderStatusHistoryApi, OrderTotalApi.
- **OrderApi**: checkout, customer order history and admin order list, status and customer edits.
- **OrderPaymentApi**: payment start, transactions list, capturable orders, capture and refund.
- **OrderShippingApi**: shipping quotes for a cart.
- **OrderStatusHistoryApi**: read and add order status history entries.
- **OrderTotalApi**: computes cart totals with shipping and tax.

| endpoint | changes | handler |
|---|---|---|
| `POST /api/v1/auth/cart/{code}/checkout` | CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS +11 | [`OrderApi.checkout`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L343) |
| `POST /api/v1/auth/cart/{code}/payment/init` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM +1 | [`OrderPaymentApi.init`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L120) |
| `GET /api/v1/auth/cart/{code}/shipping` | MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART +2 | [`OrderShippingApi.shipping`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderShippingApi.java#L79) |
| `GET /api/v1/auth/cart/{id}/total` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`OrderTotalApi.payment`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderTotalApi.java#L75) |
| `GET /api/v1/auth/orders` | reads only | [`OrderApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L165) |
| `GET /api/v1/auth/orders/{id}` | reads only | [`OrderApi.getOrder`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L292) |
| `POST /api/v1/cart/{code}/checkout` | CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS +11 | [`OrderApi.checkout`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L402) |
| `POST /api/v1/cart/{code}/payment/init` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM +1 | [`OrderPaymentApi.init`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L88) |
| `POST /api/v1/cart/{code}/shipping` | MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART +2 | [`OrderShippingApi.shipping`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderShippingApi.java#L190) |
| `GET /api/v1/cart/{code}/total` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`OrderTotalApi.calculateTotal`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderTotalApi.java#L165) |
| `GET /api/v1/private/orders` | reads only | [`OrderApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L220) |
| `GET /api/v1/private/orders/customers/{id}` | reads only | [`OrderApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L112) |
| `GET /api/v1/private/orders/payment/capturable` | reads only | [`OrderPaymentApi.listCapturableOrders`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L236) |
| `GET /api/v1/private/orders/{id}` | reads only | [`OrderApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L263) |
| `POST /api/v1/private/orders/{id}/authorize` | - | [`OrderPaymentApi.authorizePayment`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L353) |
| `POST /api/v1/private/orders/{id}/capture` | - | [`OrderPaymentApi.capturePayment`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L292) |
| `PATCH /api/v1/private/orders/{id}/customer` | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT +5 | [`OrderApi.updateOrderCustomer`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L473) |
| `GET /api/v1/private/orders/{id}/history` | reads only | [`OrderStatusHistoryApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderStatusHistoryApi.java#L45) |
| `POST /api/v1/private/orders/{id}/history` | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT +5 | [`OrderStatusHistoryApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderStatusHistoryApi.java#L59) |
| `GET /api/v1/private/orders/{id}/payment/nextTransaction` | reads only | [`OrderPaymentApi.nextTransaction`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L183) |
| `GET /api/v1/private/orders/{id}/payment/transactions` | reads only | [`OrderPaymentApi.listTransactions`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L204) |
| `POST /api/v1/private/orders/{id}/refund` | - | [`OrderPaymentApi.refundPayment`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L335) |
| `PUT /api/v1/private/orders/{id}/status` | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT +5 | [`OrderApi.updateOrderStatus`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L494) |

## Payment
3 endpoints in PaymentApi.
- **PaymentApi**: lists and configures payment modules for a store.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/modules/payment` | reads only | [`PaymentApi.paymentModules`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java#L61) |
| `POST /api/v1/private/modules/payment` | MERCHANT_CONFIGURATION | [`PaymentApi.configure`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java#L83) |
| `GET /api/v1/private/modules/payment/{code}` | reads only | [`PaymentApi.paymentModule`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java#L134) |

## Product
110 endpoints in ProductApi, ProductApiV2, ProductAttributeOptionApi, ProductGroupApi, ProductImageApi, ProductInventoryApi, ProductManufacturerApi, ProductPriceApi, ProductPropertySetApi, ProductRelationshipApi, ProductReviewApi, ProductTypeApi, ProductVariantApi, ProductVariantGroupApi, ProductVariationApi.
- **ProductApi**: v1 product create, update, delete, lookup and category links.
- **ProductApiV2**: v2 product create, read, update, delete and listing.
- **ProductAttributeOptionApi**: product options, option values and product attributes.
- **ProductGroupApi**: product groups such as featured items.
- **ProductImageApi**: upload, update, list and delete product images.
- **ProductInventoryApi**: stock records per product or SKU.
- **ProductManufacturerApi**: manufacturer lookup and admin management.
- **ProductPriceApi**: prices per product SKU and inventory record.
- **ProductPropertySetApi**: option sets grouping properties for product types.
- **ProductRelationshipApi**: related products for a product.
- **ProductReviewApi**: product reviews, read and admin create, update, delete.
- **ProductTypeApi**: product types management.
- **ProductVariantApi**: v2 product variants (sellable SKUs).
- **ProductVariantGroupApi**: v2 variant groups and their images.
- **ProductVariationApi**: v2 variations and variant price calculation.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/category/{id}/manufacturer` | reads only | [`ProductManufacturerApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L216) |
| `GET /api/v1/manufacturer/{id}` | reads only | [`ProductManufacturerApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L93) |
| `GET /api/v1/manufacturers` | reads only | [`ProductManufacturerApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L141) |
| `POST /api/v1/private/manufacturer` | MANUFACTURER, MANUFACTURER_DESCRIPTION | [`ProductManufacturerApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L69) |
| `GET /api/v1/private/manufacturer/unique` | reads only | [`ProductManufacturerApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L157) |
| `DELETE /api/v1/private/manufacturer/{id}` | MANUFACTURER, MANUFACTURER_DESCRIPTION | [`ProductManufacturerApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L190) |
| `PUT /api/v1/private/manufacturer/{id}` | MANUFACTURER, MANUFACTURER_DESCRIPTION | [`ProductManufacturerApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L169) |
| `GET /api/v1/private/manufacturers` | reads only | [`ProductManufacturerApi.listByStore`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L122) |
| `POST /api/v1/private/product` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | [`ProductApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L102) |
| `GET /api/v1/private/product/groups` | - | [`ProductGroupApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L94) |
| `DELETE /api/v1/private/product/image/{id}` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | [`ProductImageApi.deleteImage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L149) |
| `GET /api/v1/private/product/inventory` | reads only | [`ProductInventoryApi.getByProductId`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L103) |
| `POST /api/v1/private/product/option` | PRODUCT_OPTION, PRODUCT_OPTION_DESC | [`ProductAttributeOptionApi.createOption`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L58) |
| `GET /api/v1/private/product/option/unique` | reads only | [`ProductAttributeOptionApi.optionExists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L71) |
| `POST /api/v1/private/product/option/value` | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | [`ProductAttributeOptionApi.createOptionValue`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L94) |
| `GET /api/v1/private/product/option/value/unique` | reads only | [`ProductAttributeOptionApi.optionValueExists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L83) |
| `DELETE /api/v1/private/product/option/value/{id}` | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | [`ProductAttributeOptionApi.deleteOptionValue`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L209) |
| `GET /api/v1/private/product/option/value/{id}` | reads only | [`ProductAttributeOptionApi.getOptionValue`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L155) |
| `PUT /api/v1/private/product/option/value/{id}` | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | [`ProductAttributeOptionApi.updateOptionValue`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L192) |
| `DELETE /api/v1/private/product/option/value/{id}/image` | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | [`ProductAttributeOptionApi.removeOptionValueImage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L129) |
| `POST /api/v1/private/product/option/value/{id}/image` | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | [`ProductAttributeOptionApi.addOptionValueImage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L112) |
| `GET /api/v1/private/product/option/{id}` | reads only | [`ProductAttributeOptionApi.getOption`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L143) |
| `DELETE /api/v1/private/product/option/{optionId}` | PRODUCT_ATTRIBUTE, PRODUCT_OPTION, PRODUCT_OPTION_DESC | [`ProductAttributeOptionApi.deleteOption`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L180) |
| `PUT /api/v1/private/product/option/{optionId}` | PRODUCT_OPTION, PRODUCT_OPTION_DESC | [`ProductAttributeOptionApi.updateOption`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L167) |
| `GET /api/v1/private/product/options` | reads only | [`ProductAttributeOptionApi.options`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L224) |
| `GET /api/v1/private/product/options/values` | reads only | [`ProductAttributeOptionApi.optionsValues`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L239) |
| `GET /api/v1/private/product/property/set` | reads only | [`ProductPropertySetApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L127) |
| `POST /api/v1/private/product/property/set` | PRODUCT_OPTION_SET | [`ProductPropertySetApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L47) |
| `GET /api/v1/private/product/property/set/unique` | reads only | [`ProductPropertySetApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L60) |
| `DELETE /api/v1/private/product/property/set/{id}` | PRODUCT_OPTION_SET | [`ProductPropertySetApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L106) |
| `GET /api/v1/private/product/property/set/{id}` | reads only | [`ProductPropertySetApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L75) |
| `PUT /api/v1/private/product/property/set/{id}` | PRODUCT_OPTION_SET | [`ProductPropertySetApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L90) |
| `POST /api/v1/private/product/type` | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | [`ProductTypeApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L86) |
| `GET /api/v1/private/product/type/unique` | reads only | [`ProductTypeApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L74) |
| `DELETE /api/v1/private/product/type/{id}` | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | [`ProductTypeApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L111) |
| `GET /api/v1/private/product/type/{id}` | reads only | [`ProductTypeApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L63) |
| `PUT /api/v1/private/product/type/{id}` | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | [`ProductTypeApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L100) |
| `GET /api/v1/private/product/types` | reads only | [`ProductTypeApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L51) |
| `GET /api/v1/private/product/unique` | reads only | [`ProductApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L384) |
| `DELETE /api/v1/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +9 | [`ProductApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L164) |
| `PATCH /api/v1/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +5 | [`ProductApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L148) |
| `PATCH /api/v1/private/product/{id}` | reads only | [`ProductApi.changeProductOrder`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L482) |
| `PUT /api/v1/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | [`ProductApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L120) |
| `POST /api/v1/private/product/{id}/attribute` | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | [`ProductAttributeOptionApi.createAttribute`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L297) |
| `DELETE /api/v1/private/product/{id}/attribute/{attributeId}` | PRODUCT_ATTRIBUTE | [`ProductAttributeOptionApi.deleteAttribute`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L359) |
| `GET /api/v1/private/product/{id}/attribute/{attributeId}` | reads only | [`ProductAttributeOptionApi.getAttribute`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L280) |
| `PUT /api/v1/private/product/{id}/attribute/{attributeId}` | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | [`ProductAttributeOptionApi.updateAttribute`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L343) |
| `GET /api/v1/private/product/{id}/attributes` | reads only | [`ProductAttributeOptionApi.attributes`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L263) |
| `POST /api/v1/private/product/{id}/attributes` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | [`ProductAttributeOptionApi.createAttributes`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L327) |
| `POST /api/v1/private/product/{id}/image` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | [`ProductImageApi.uploadImage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L82) |
| `DELETE /api/v1/private/product/{id}/image/{imageId}` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | [`ProductImageApi.deleteImage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L173) |
| `PATCH /api/v1/private/product/{id}/image/{imageId}` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | [`ProductImageApi.imageDetails`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L266) |
| `DELETE /api/v1/private/product/{productId}/category/{categoryId}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | [`ProductApi.removeProductFromCategory`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L435) |
| `POST /api/v1/private/product/{productId}/category/{categoryId}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | [`ProductApi.addProductToCategory`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L396) |
| `POST /api/v1/private/product/{productId}/inventory` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | [`ProductInventoryApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L46) |
| `DELETE /api/v1/private/product/{productId}/inventory/{id}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | [`ProductInventoryApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L74) |
| `PUT /api/v1/private/product/{productId}/inventory/{id}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | [`ProductInventoryApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L57) |
| `GET /api/v1/private/product/{sku}/inventory` | reads only | [`ProductInventoryApi.getBySku`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L88) |
| `GET /api/v1/private/product/{sku}/inventory/{inventoryId}/price` | reads only | [`ProductPriceApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L135) |
| `POST /api/v1/private/product/{sku}/inventory/{inventoryId}/price` | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | [`ProductPriceApi.save`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L52) |
| `PUT /api/v1/private/product/{sku}/inventory/{inventoryId}/price/{priceId}` | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | [`ProductPriceApi.edit`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L92) |
| `POST /api/v1/private/product/{sku}/price` | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | [`ProductPriceApi.save`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L73) |
| `DELETE /api/v1/private/product/{sku}/price/{priceId}` | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | [`ProductPriceApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L167) |
| `GET /api/v1/private/product/{sku}/price/{priceId}` | reads only | [`ProductPriceApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L115) |
| `GET /api/v1/private/product/{sku}/prices` | reads only | [`ProductPriceApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L152) |
| `POST /api/v1/private/products/group` | PRODUCT_RELATIONSHIP | [`ProductGroupApi.creteGroup`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L57) |
| `PATCH /api/v1/private/products/group/{code}` | PRODUCT_RELATIONSHIP | [`ProductGroupApi.updateGroup`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L75) |
| `POST /api/v1/private/products/{id}/reviews` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_REVIEW +1 | [`ProductReviewApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java#L48) |
| `DELETE /api/v1/private/products/{id}/reviews/{reviewid}` | PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION | [`ProductReviewApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java#L197) |
| `PUT /api/v1/private/products/{id}/reviews/{reviewid}` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_REVIEW +1 | [`ProductReviewApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java#L141) |
| `DELETE /api/v1/private/products/{productId}/group/{code}` | PRODUCT_RELATIONSHIP | [`ProductGroupApi.removeProductFromGroup`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L197) |
| `POST /api/v1/private/products/{productId}/group/{code}` | PRODUCT_RELATIONSHIP | [`ProductGroupApi.addProductToGroup`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L155) |
| `GET /api/v1/product/{friendlyUrl}` | reads only | [`ProductApi.getByfriendlyUrl`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L362) |
| `GET /api/v1/product/{id}/related` | reads only | [`ProductRelationshipApi.getAll`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductRelationshipApi.java#L41) |
| `GET /api/v1/product/{id}/reviews` | reads only | [`ProductReviewApi.getAll`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java#L103) |
| `GET /api/v1/product/{productId}/images` | reads only | [`ProductImageApi.images`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L206) |
| `GET /api/v1/products` | reads only | [`ProductApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L185) |
| `DELETE /api/v1/products/group/{code}` | PRODUCT_RELATIONSHIP | [`ProductGroupApi.deleteGroup`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L238) |
| `GET /api/v1/products/group/{code}` | reads only | [`ProductGroupApi.getProductItemsByGroup`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L124) |
| `GET /api/v2/category/{id}/variations` | reads only | [`ProductVariationApi.categoryVariantList`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L162) |
| `POST /api/v2/private/product` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +9 | [`ProductApiV2.createV2`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L118) |
| `POST /api/v2/private/product/inventory` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | [`ProductApiV2.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L93) |
| `POST /api/v2/private/product/productVariantGroup` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | [`ProductVariantGroupApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L57) |
| `DELETE /api/v2/private/product/productVariantGroup/{id}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | [`ProductVariantGroupApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L118) |
| `GET /api/v2/private/product/productVariantGroup/{id}` | reads only | [`ProductVariantGroupApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L98) |
| `PUT /api/v2/private/product/productVariantGroup/{id}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | [`ProductVariantGroupApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L79) |
| `POST /api/v2/private/product/productVariantGroup/{id}/image` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | [`ProductVariantGroupApi.addImage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L158) |
| `DELETE /api/v2/private/product/productVariantGroup/{id}/image/{imageId}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | [`ProductVariantGroupApi.removeImage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L183) |
| `POST /api/v2/private/product/variation` | PRODUCT_VARIATION | [`ProductVariationApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L186) |
| `GET /api/v2/private/product/variation/unique` | reads only | [`ProductVariationApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L206) |
| `DELETE /api/v2/private/product/variation/{variationId}` | PRODUCT_VARIATION | [`ProductVariationApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L253) |
| `GET /api/v2/private/product/variation/{variationId}` | reads only | [`ProductVariationApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L222) |
| `PUT /api/v2/private/product/variation/{variationId}` | PRODUCT_VARIATION | [`ProductVariationApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L237) |
| `GET /api/v2/private/product/variations` | reads only | [`ProductVariationApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L268) |
| `DELETE /api/v2/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +9 | [`ProductApiV2.deleteV2`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L160) |
| `GET /api/v2/private/product/{id}` | reads only | [`ProductApiV2.getV2`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L146) |
| `PUT /api/v2/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | [`ProductApiV2.updateV2`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L134) |
| `GET /api/v2/private/product/{id}/productVariantGroup` | reads only | [`ProductVariantGroupApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L136) |
| `GET /api/v2/private/product/{id}/variant/{sku}/unique` | reads only | [`ProductVariantApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L114) |
| `DELETE /api/v2/private/product/{id}/variant/{variantId}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +1 | [`ProductVariantApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L168) |
| `GET /api/v2/private/product/{id}/variant/{variantId}` | reads only | [`ProductVariantApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L138) |
| `PUT /api/v2/private/product/{id}/variant/{variantId}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +1 | [`ProductVariantApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L96) |
| `GET /api/v2/private/product/{id}/variants` | reads only | [`ProductVariantApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L155) |
| `POST /api/v2/private/product/{productId}/variant` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +1 | [`ProductVariantApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L72) |
| `PATCH /api/v2/private/product/{sku}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | [`ProductApiV2.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L310) |
| `GET /api/v2/product/name/{friendlyUrl}` | reads only | [`ProductApiV2.getByfriendlyUrl`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L180) |
| `POST /api/v2/product/{id}/variation` | reads only | [`ProductVariationApi.calculateVariant`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L103) |
| `GET /api/v2/product/{sku}` | reads only | [`ProductApiV2.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L338) |
| `GET /api/v2/products` | reads only | [`ProductApiV2.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L268) |
| `GET /api/v2/products/category/{friendlyUrl}` | reads only | [`ProductApiV2.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L214) |

## References
5 endpoints in ReferencesApi.
- **ReferencesApi**: countries, zones, currencies, languages and measure units.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/country` | reads only | [`ReferencesApi.getCountry`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L74) |
| `GET /api/v1/currency` | reads only | [`ReferencesApi.getCurrency`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L92) |
| `GET /api/v1/languages` | reads only | [`ReferencesApi.getLanguages`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L62) |
| `GET /api/v1/measures` | - | [`ReferencesApi.measures`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L97) |
| `GET /api/v1/zones` | reads only | [`ReferencesApi.getZones`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L80) |

## Search
2 endpoints in SearchApi.
- **SearchApi**: product search and autocomplete.

| endpoint | changes | handler |
|---|---|---|
| `POST /api/v1/search` | - | [`SearchApi.search`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/search/SearchApi.java#L47) |
| `POST /api/v1/search/autocomplete` | - | [`SearchApi.autocomplete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/search/SearchApi.java#L62) |

## Security
3 endpoints in SecurityApi.
- **SecurityApi**: lists groups and permissions.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/sec/private/groups` | reads only | [`SecurityApi.groups`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java#L105) |
| `GET /api/v1/sec/private/permissions` | reads only | [`SecurityApi.permissions`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java#L87) |
| `GET /api/v1/sec/private/{group}/permissions` | reads only | [`SecurityApi.listPermissions`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java#L54) |

## Shipping
13 endpoints in ShippingConfigurationApi, ShippingExpeditionApi.
- **ShippingConfigurationApi**: shipping modules, origin address and package definitions.
- **ShippingExpeditionApi**: shipping expedition settings and ship-to countries.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/modules/shipping` | reads only | [`ShippingConfigurationApi.shippingModules`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L174) |
| `POST /api/v1/private/modules/shipping` | MERCHANT_CONFIGURATION | [`ShippingConfigurationApi.configure`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L246) |
| `GET /api/v1/private/modules/shipping/{code}` | reads only | [`ShippingConfigurationApi.shippingModule`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L203) |
| `GET /api/v1/private/shipping/expedition` | reads only | [`ShippingExpeditionApi.expedition`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java#L49) |
| `POST /api/v1/private/shipping/expedition` | MERCHANT_CONFIGURATION | [`ShippingExpeditionApi.saveExpedition`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java#L74) |
| `GET /api/v1/private/shipping/origin` | reads only | [`ShippingConfigurationApi.shippingOrigin`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L66) |
| `POST /api/v1/private/shipping/origin` | SHIPING_ORIGIN | [`ShippingConfigurationApi.saveShippingOrigin`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L80) |
| `POST /api/v1/private/shipping/package` | MERCHANT_CONFIGURATION | [`ShippingConfigurationApi.createPackage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L123) |
| `DELETE /api/v1/private/shipping/package/{code}` | MERCHANT_CONFIGURATION | [`ShippingConfigurationApi.deletePackage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L153) |
| `GET /api/v1/private/shipping/package/{code}` | reads only | [`ShippingConfigurationApi.getPackage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L108) |
| `PUT /api/v1/private/shipping/package/{code}` | MERCHANT_CONFIGURATION | [`ShippingConfigurationApi.updatePackage`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L138) |
| `GET /api/v1/private/shipping/packages` | reads only | [`ShippingConfigurationApi.listPackages`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L94) |
| `GET /api/v1/shipping/country` | reads only | [`ShippingExpeditionApi.getCountry`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java#L65) |

## Shopping cart
9 endpoints in ShoppingCartApi.
- **ShoppingCartApi**: cart create, read, modify, promo codes and item removal.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/auth/customer/cart` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`ShoppingCartApi.getByCustomer`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L251) |
| `GET /api/v1/auth/customer/{id}/cart` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`ShoppingCartApi.getByCustomer`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L218) |
| `POST /api/v1/cart` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`ShoppingCartApi.addToCart`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L75) |
| `GET /api/v1/cart/{code}` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`ShoppingCartApi.getByCode`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L175) |
| `PUT /api/v1/cart/{code}` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`ShoppingCartApi.modifyCart`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L87) |
| `POST /api/v1/cart/{code}/multi` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`ShoppingCartApi.modifyCart`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L149) |
| `DELETE /api/v1/cart/{code}/product/{sku}` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`ShoppingCartApi.deleteCartItem`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L286) |
| `POST /api/v1/cart/{code}/promo/{promo}` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | [`ShoppingCartApi.modifyCart`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L118) |
| `POST /api/v1/customers/{id}/cart` | - | [`ShoppingCartApi.addToCart`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L204) |

## System
8 endpoints in ContactApi, OptinApi, PublicConfigsApi, SearchToolsApi, SystemRESTController.
- **ContactApi**: sends the storefront contact form by email.
- **OptinApi**: admin creation of opt-in types.
- **PublicConfigsApi**: public store settings for the storefront.
- **SearchToolsApi**: admin trigger to rebuild the search index.
- **SystemRESTController**: older admin endpoints for modules and opt-ins under `/services/private`.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/config` | reads only | [`PublicConfigsApi.getConfig`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/PublicConfigsApi.java#L37) |
| `POST /api/v1/contact` | reads only | [`ContactApi.contact`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/ContactApi.java#L43) |
| `POST /api/v1/private/optin` | OPTIN | [`OptinApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/OptinApi.java#L33) |
| `POST /api/v1/private/system/search/index` | reads only | [`SearchToolsApi.contact`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/SearchToolsApi.java#L51) |
| `POST /services/private/system/module` | MODULE_CONFIGURATION | [`SystemRESTController.createOrUpdateModule`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java#L58) |
| `POST /services/private/system/optin` | - | [`SystemRESTController.createOptin`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java#L87) |
| `DELETE /services/private/system/optin/{code}` | - | [`SystemRESTController.deleteOptin`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java#L110) |
| `POST /services/private/system/optin/{code}/customer` | - | [`SystemRESTController.createOptinCustomer`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java#L133) |

## Tax
12 endpoints in TaxClassApi, TaxRatesApi.
- **TaxClassApi**: tax classes management.
- **TaxRatesApi**: tax rates management.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/tax/class` | reads only | [`TaxClassApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L91) |
| `POST /api/v1/private/tax/class` | TAX_CLASS | [`TaxClassApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L57) |
| `GET /api/v1/private/tax/class/unique` | reads only | [`TaxClassApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L67) |
| `GET /api/v1/private/tax/class/{code}` | reads only | [`TaxClassApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L103) |
| `DELETE /api/v1/private/tax/class/{id}` | TAX_CLASS | [`TaxClassApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L112) |
| `PUT /api/v1/private/tax/class/{id}` | TAX_CLASS | [`TaxClassApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L80) |
| `POST /api/v1/private/tax/rate` | TAX_RATE, TAX_RATE_DESCRIPTION | [`TaxRatesApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L57) |
| `GET /api/v1/private/tax/rate/unique` | reads only | [`TaxRatesApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L67) |
| `DELETE /api/v1/private/tax/rate/{id}` | TAX_RATE, TAX_RATE_DESCRIPTION | [`TaxRatesApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L112) |
| `GET /api/v1/private/tax/rate/{id}` | reads only | [`TaxRatesApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L103) |
| `PUT /api/v1/private/tax/rate/{id}` | TAX_RATE, TAX_RATE_DESCRIPTION | [`TaxRatesApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L80) |
| `GET /api/v1/private/tax/rates` | reads only | [`TaxRatesApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L91) |

## User
14 endpoints in AuthenticateUserApi, ResetUserPasswordApi, UserApi.
- **AuthenticateUserApi**: admin user login and token refresh.
- **ResetUserPasswordApi**: admin user password reset request, token check and new password.
- **UserApi**: admin users: create, update, enable, password and listing.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/auth/refresh` | - | [`AuthenticateUserApi.refreshAndGetAuthenticationToken`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/AuthenticateUserApi.java#L107) |
| `POST /api/v1/private/login` | - | [`AuthenticateUserApi.authenticate`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/AuthenticateUserApi.java#L66) |
| `POST /api/v1/private/user` | USERS | [`UserApi.create`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L106) |
| `GET /api/v1/private/user/profile` | reads only | [`UserApi.getAuthUser`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L270) |
| `POST /api/v1/private/user/unique` | reads only | [`UserApi.exists`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L245) |
| `DELETE /api/v1/private/user/{id}` | USERS | [`UserApi.delete`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L222) |
| `PUT /api/v1/private/user/{id}` | USERS | [`UserApi.update`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L134) |
| `PATCH /api/v1/private/user/{id}/enabled` | USERS | [`UserApi.updateEnabled`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L202) |
| `PATCH /api/v1/private/user/{id}/password` | USERS | [`UserApi.password`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L154) |
| `GET /api/v1/private/users` | reads only | [`UserApi.list`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L166) |
| `GET /api/v1/private/users/{id}` | reads only | [`UserApi.get`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L77) |
| `POST /api/v1/user/password/reset/request` | USERS | [`ResetUserPasswordApi.passwordResetRequest`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java#L57) |
| `POST /api/v1/user/{store}/password/{token}` | USERS | [`ResetUserPasswordApi.changePassword`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java#L109) |
| `GET /api/v1/user/{store}/reset/{token}` | reads only | [`ResetUserPasswordApi.passwordResetVerify`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java#L80) |

## V0
2 endpoints in StoreContactRESTController.
- **StoreContactRESTController**: older store info and contact form endpoints under `/services/public`.

| endpoint | changes | handler |
|---|---|---|
| `GET /services/public/{store}` | reads only | [`StoreContactRESTController.store`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java#L61) |
| `POST /services/public/{store}/contact` | reads only | [`StoreContactRESTController.contact`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java#L107) |

## Other entry points
| trigger | handler | changes |
|---|---|---|
| event value=ApplicationReadyEvent.class | [`ShopApplicationConfiguration.applicationReadyCode`](../sm-shop/src/main/java/com/salesmanager/shop/application/config/ShopApplicationConfiguration.java#L48) | - |
| main  | [`ShopApplication.main`](../sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java#L11) | - |
