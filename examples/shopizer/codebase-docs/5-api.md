# API
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

313 HTTP endpoints, grouped by business area. **changes** = tables the endpoint may write ("reads only" when it writes none). Every detail per endpoint (tables read, outside systems, classes it goes through): [reference/api](reference/api.md).

Areas: [Catalog](#catalog) (9) · [Category](#category) (10) · [Configurations](#configurations) (4) · [Content](#content) (30) · [Customer](#customer) (24) · [Default](#default) (1) · [Error](#error) (1) · [Exception](#exception) (6) · [Files](#files) (2) · [Images](#images) (4) · [Marketplace](#marketplace) (3) · [Merchant store](#merchant-store) (15) · [Order](#order) (23) · [Payment](#payment) (3) · [Product](#product) (110) · [References](#references) (5) · [Search](#search) (2) · [Security](#security) (3) · [Shipping](#shipping) (13) · [Shopping cart](#shopping-cart) (9) · [System](#system) (8) · [Tax](#tax) (12) · [User](#user) (14) · [V0](#v0) (2)

## Catalog
9 endpoints in CatalogApi.
- **CatalogApi**: admin CRUD for catalogs and their category entries.

| endpoint | changes | handler |
|---|---|---|
| `POST /api/v1/private/catalog` | CATALOG, CATALOG_ENTRY | `CatalogApi.createCatalog` |
| `GET /api/v1/private/catalog/unique` | reads only | `CatalogApi.exists` |
| `DELETE /api/v1/private/catalog/{id}` | CATALOG, CATALOG_ENTRY | `CatalogApi.deleteCatalog` |
| `GET /api/v1/private/catalog/{id}` | reads only | `CatalogApi.getCatalog` |
| `PATCH /api/v1/private/catalog/{id}` | CATALOG, CATALOG_ENTRY | `CatalogApi.updateCatalog` |
| `POST /api/v1/private/catalog/{id}` | CATALOG_ENTRY | `CatalogApi.addCatalogEntry` |
| `GET /api/v1/private/catalog/{id}/entry` | reads only | `CatalogApi.getCatalogEntry` |
| `DELETE /api/v1/private/catalog/{id}/entry/{entryId}` | CATALOG_ENTRY | `CatalogApi.removeCatalogEntry` |
| `GET /api/v1/private/catalogs` | reads only | `CatalogApi.getCatalogs` |

## Category
10 endpoints in CategoryApi.
- **CategoryApi**: public category browsing and admin category create, update, move, delete.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/category` | reads only | `CategoryApi.list` |
| `GET /api/v1/category/product/{ProductId}` | reads only | `CategoryApi.list` |
| `GET /api/v1/category/{friendlyUrl}` | reads only | `CategoryApi.getByfriendlyUrl` |
| `GET /api/v1/category/{id}` | reads only | `CategoryApi.get` |
| `POST /api/v1/private/category` | CATEGORY, CATEGORY_DESCRIPTION | `CategoryApi.create` |
| `GET /api/v1/private/category/unique` | reads only | `CategoryApi.exists` |
| `DELETE /api/v1/private/category/{id}` | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT +11 | `CategoryApi.delete` |
| `PUT /api/v1/private/category/{id}` | CATEGORY, CATEGORY_DESCRIPTION | `CategoryApi.update` |
| `PUT /api/v1/private/category/{id}/move/{parent}` | CATEGORY, CATEGORY_DESCRIPTION | `CategoryApi.move` |
| `PATCH /api/v1/private/category/{id}/visible` | CATEGORY, CATEGORY_DESCRIPTION | `CategoryApi.updateVisible` |

## Configurations
4 endpoints in CacheApi, ConfigurationsApi.
- **CacheApi**: clears a store's cache entries.
- **ConfigurationsApi**: admin payment and shipping configuration endpoints; bodies make no project calls.

| endpoint | changes | handler |
|---|---|---|
| `DELETE /api/v1/auth/cache/store/{storeId}/clear` | reads only | `CacheApi.clearCache` |
| `GET /api/v1/private/configurations/payment` | - | `ConfigurationsApi.listPaymentConfigurations` |
| `POST /api/v1/private/configurations/payment` | - | `ConfigurationsApi.create` |
| `GET /api/v1/private/configurations/shipping` | - | `ConfigurationsApi.listShippingConfigurations` |

## Content
30 endpoints in ContentAdministrationApi, ContentApi.
- **ContentAdministrationApi**: admin file manager: list, upload, rename, remove, download content images.
- **ContentApi**: content pages, content boxes and file uploads, public and admin.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/content/boxes` | reads only | `ContentApi.boxes` |
| `GET /api/v1/content/boxes/{code}` | reads only | `ContentApi.getBoxByCode` |
| `DELETE /api/v1/content/folder` | - | `ContentApi.addFolder` |
| `GET /api/v1/content/images` | - | `ContentApi.images` |
| `GET /api/v1/content/images/download` | - | `ContentAdministrationApi.download` |
| `GET /api/v1/content/pages/name/{name}` | reads only | `ContentApi.pageByName` |
| `GET /api/v1/content/pages/{code}` | reads only | `ContentApi.page` |
| `GET /api/v1/content/summary` | - | `ContentApi.pagesSummary` |
| `DELETE /api/v1/private/content` | - | `ContentApi.deleteFile` |
| `GET /api/v1/private/content/any/{code}` | reads only | `ContentApi.content` |
| `POST /api/v1/private/content/box` | CONTENT, CONTENT_DESCRIPTION | `ContentApi.createBox` |
| `GET /api/v1/private/content/box/{code}/exists` | reads only | `ContentApi.boxExists` |
| `DELETE /api/v1/private/content/box/{id}` | CONTENT, CONTENT_DESCRIPTION | `ContentApi.deleteBox` |
| `PUT /api/v1/private/content/box/{id}` | CONTENT, CONTENT_DESCRIPTION | `ContentApi.updateBox` |
| `GET /api/v1/private/content/boxes/{code}` | reads only | `ContentApi.manageBoxByCode` |
| `GET /api/v1/private/content/folder` | - | `ContentAdministrationApi.folder` |
| `POST /api/v1/private/content/images/add` | - | `ContentAdministrationApi.upload` |
| `DELETE /api/v1/private/content/images/remove` | - | `ContentAdministrationApi.remove` |
| `POST /api/v1/private/content/images/rename` | - | `ContentAdministrationApi.rename` |
| `GET /api/v1/private/content/list` | - | `ContentAdministrationApi.list` |
| `POST /api/v1/private/content/page` | CONTENT, CONTENT_DESCRIPTION | `ContentApi.createPage` |
| `GET /api/v1/private/content/page/{code}/exists` | reads only | `ContentApi.pageExists` |
| `DELETE /api/v1/private/content/page/{id}` | CONTENT, CONTENT_DESCRIPTION | `ContentApi.deletePage` |
| `PUT /api/v1/private/content/page/{id}` | CONTENT, CONTENT_DESCRIPTION | `ContentApi.updatePage` |
| `GET /api/v1/private/content/pages` | reads only | `ContentApi.pages` |
| `DELETE /api/v1/private/content/{id}` | CONTENT, CONTENT_DESCRIPTION | `ContentApi.deleteContent` |
| `PUT /api/v1/private/content/{id}` | - | `ContentApi.updatePage` |
| `GET /api/v1/private/contents/any` | reads only | `ContentApi.contents` |
| `POST /api/v1/private/file` | - | `ContentApi.upload` |
| `POST /api/v1/private/files` | - | `ContentApi.uploadMultipleFiles` |

## Customer
24 endpoints in AuthenticateCustomerApi, CustomerApi, CustomerNewsletterApi, CustomerReviewApi, ResetCustomerPasswordApi.
- **AuthenticateCustomerApi**: customer login, registration, token refresh and password change.
- **CustomerApi**: admin customer CRUD and logged-in customer profile and address updates.
- **CustomerNewsletterApi**: newsletter opt-in for customers; update and delete are empty.
- **CustomerReviewApi**: reviews written about customers: list, create, update, delete.
- **ResetCustomerPasswordApi**: customer password reset request, token check and new password.

| endpoint | changes | handler |
|---|---|---|
| `DELETE /api/v1/auth/customer` | CUSTOMER, CUSTOMER_ATTRIBUTE | `CustomerApi.delete` |
| `PATCH /api/v1/auth/customer` | CUSTOMER, CUSTOMER_ATTRIBUTE | `CustomerApi.update` |
| `PATCH /api/v1/auth/customer/address` | CUSTOMER, CUSTOMER_ATTRIBUTE | `CustomerApi.updateAuthUserAddress` |
| `POST /api/v1/auth/customer/password` | CUSTOMER, CUSTOMER_ATTRIBUTE | `AuthenticateCustomerApi.changePassword` |
| `GET /api/v1/auth/customer/refresh` | - | `AuthenticateCustomerApi.refreshToken` |
| `POST /api/v1/customer/login` | - | `AuthenticateCustomerApi.authenticate` |
| `POST /api/v1/customer/password/reset/request` | CUSTOMER, CUSTOMER_ATTRIBUTE | `ResetCustomerPasswordApi.passwordResetRequest` |
| `POST /api/v1/customer/register` | CUSTOMER, CUSTOMER_ATTRIBUTE | `AuthenticateCustomerApi.register` |
| `POST /api/v1/customer/{store}/password/{token}` | CUSTOMER, CUSTOMER_ATTRIBUTE | `ResetCustomerPasswordApi.changePassword` |
| `GET /api/v1/customer/{store}/reset/{token}` | reads only | `ResetCustomerPasswordApi.passwordResetVerify` |
| `GET /api/v1/customers/{id}/reviews` | reads only | `CustomerReviewApi.getAll` |
| `POST /api/v1/newsletter` | CUSTOMER_OPTIN | `CustomerNewsletterApi.create` |
| `DELETE /api/v1/newsletter/{email}` | - | `CustomerNewsletterApi.delete` |
| `PUT /api/v1/newsletter/{email}` | - | `CustomerNewsletterApi.update` |
| `POST /api/v1/private/customer` | CUSTOMER, CUSTOMER_ATTRIBUTE | `CustomerApi.create` |
| `GET /api/v1/private/customer/profile` | reads only | `CustomerApi.getAuthUser` |
| `DELETE /api/v1/private/customer/{id}` | CUSTOMER, CUSTOMER_ATTRIBUTE | `CustomerApi.delete` |
| `GET /api/v1/private/customer/{id}` | reads only | `CustomerApi.get` |
| `PUT /api/v1/private/customer/{id}` | CUSTOMER, CUSTOMER_ATTRIBUTE | `CustomerApi.update` |
| `PATCH /api/v1/private/customer/{id}/address` | CUSTOMER, CUSTOMER_ATTRIBUTE | `CustomerApi.updateAddress` |
| `GET /api/v1/private/customers` | reads only | `CustomerApi.list` |
| `POST /api/v1/private/customers/{id}/reviews` | CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION | `CustomerReviewApi.create` |
| `DELETE /api/v1/private/customers/{id}/reviews/{reviewId}` | CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION | `CustomerReviewApi.delete` |
| `PUT /api/v1/private/customers/{id}/reviews/{reviewid}` | reads only | `CustomerReviewApi.update` |

## Default
1 endpoints in DefaultController.
- **DefaultController**: returns application version and build timestamp at root.

| endpoint | changes | handler |
|---|---|---|
| `GET /` | - | `DefaultController.version` |

## Error
1 endpoints in ShopErrorController.
- **ShopErrorController**: catch-all handler for `/error`.

| endpoint | changes | handler |
|---|---|---|
| `GET /error` | - | `ShopErrorController.handleCatchAllException` |

## Exception
6 endpoints in RestErrorHandler.
- **RestErrorHandler**: maps exceptions to JSON error responses with HTTP status.

| endpoint | changes | handler |
|---|---|---|
| `ANY /` | - | `RestErrorHandler.handleServiceException` |
| `ANY /` | - | `RestErrorHandler.handleServiceException` |
| `ANY /` | - | `RestErrorHandler.handleServiceException` |
| `ANY /` | - | `RestErrorHandler.handleServiceException` |
| `ANY /` | - | `RestErrorHandler.handleServiceException` |
| `ANY /` | - | `RestErrorHandler.handleRestApiException` |

## Files
2 endpoints in FilesController.
- **FilesController**: serves static store files and protected digital product downloads.

| endpoint | changes | handler |
|---|---|---|
| `ANY /admin/files/downloads/{storeCode}/{fileName}.{extension}` | - | `FilesController.downloadProduct` |
| `ANY /static/files/{storeCode}/{fileName}.{extension}` | - | `FilesController.downloadFile` |

## Images
4 endpoints in ImagesController.
- **ImagesController**: serves product images, logos and content images, with placeholder fallback.

| endpoint | changes | handler |
|---|---|---|
| `ANY /static/files/{storeCode}/{imageType}/{imageName}.{extension}` | - | `ImagesController.printImage` |
| `ANY /static/products/{storeCode}/{productCode}/{imageName}.{extension}` | - | `ImagesController.printImage` |
| `ANY /static/products/{storeCode}/{productCode}/{imageSize}/{imageName}.{extension}` | - | `ImagesController.printImage` |
| `ANY /static/{storeCode}/{imageType}/{productCode}/{imageName}.{extension}` | - | `ImagesController.printImage` |

## Marketplace
3 endpoints in MarketPlaceApi.
- **MarketPlaceApi**: marketplace view and store signup with email verification.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/marketplace/{store}` | reads only | `MarketPlaceApi.marketPlace` |
| `POST /api/v1/store/signup` | reads only | `MarketPlaceApi.signup` |
| `GET /api/v1/store/{store}/signup/{token}` | - | `MarketPlaceApi.storeSignupVerify` |

## Merchant store
15 endpoints in MerchantStoreApi.
- **MerchantStoreApi**: admin store CRUD, branding, logo, child stores, public store info.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/merchant/{code}/children` | reads only | `MerchantStoreApi.children` |
| `GET /api/v1/private/merchant/{code}/stores` | reads only | `MerchantStoreApi.list` |
| `POST /api/v1/private/store` | MERCHANT_STORE | `MerchantStoreApi.create` |
| `DELETE /api/v1/private/store/{code}` | MERCHANT_STORE | `MerchantStoreApi.delete` |
| `GET /api/v1/private/store/{code}` | reads only | `MerchantStoreApi.storeFull` |
| `PUT /api/v1/private/store/{code}` | MERCHANT_STORE | `MerchantStoreApi.update` |
| `GET /api/v1/private/store/{code}/marketing` | reads only | `MerchantStoreApi.getStoreMarketing` |
| `POST /api/v1/private/store/{code}/marketing` | MERCHANT_CONFIGURATION | `MerchantStoreApi.saveStoreMarketing` |
| `DELETE /api/v1/private/store/{code}/marketing/logo` | MERCHANT_STORE | `MerchantStoreApi.deleteStoreLogo` |
| `POST /api/v1/private/store/{code}/marketing/logo` | MERCHANT_STORE | `MerchantStoreApi.addLogo` |
| `GET /api/v1/private/stores` | reads only | `MerchantStoreApi.get` |
| `GET /api/v1/private/stores/names` | reads only | `MerchantStoreApi.list` |
| `GET /api/v1/store/languages` | reads only | `MerchantStoreApi.supportedLanguages` |
| `GET /api/v1/store/unique` | reads only | `MerchantStoreApi.exists` |
| `GET /api/v1/store/{code}` | reads only | `MerchantStoreApi.store` |

## Order
23 endpoints in OrderApi, OrderPaymentApi, OrderShippingApi, OrderStatusHistoryApi, OrderTotalApi.
- **OrderApi**: checkout, customer order history, admin order list, status and customer updates.
- **OrderPaymentApi**: payment init, transaction listing; capture, refund, authorize look unimplemented.
- **OrderShippingApi**: shipping quotes for a cart.
- **OrderStatusHistoryApi**: admin read and add order status history.
- **OrderTotalApi**: computes cart and order totals with shipping and tax.

| endpoint | changes | handler |
|---|---|---|
| `POST /api/v1/auth/cart/{code}/checkout` | CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS +11 | `OrderApi.checkout` |
| `POST /api/v1/auth/cart/{code}/payment/init` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM +1 | `OrderPaymentApi.init` |
| `GET /api/v1/auth/cart/{code}/shipping` | MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART +2 | `OrderShippingApi.shipping` |
| `GET /api/v1/auth/cart/{id}/total` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `OrderTotalApi.payment` |
| `GET /api/v1/auth/orders` | reads only | `OrderApi.list` |
| `GET /api/v1/auth/orders/{id}` | reads only | `OrderApi.getOrder` |
| `POST /api/v1/cart/{code}/checkout` | CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS +11 | `OrderApi.checkout` |
| `POST /api/v1/cart/{code}/payment/init` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM +1 | `OrderPaymentApi.init` |
| `POST /api/v1/cart/{code}/shipping` | MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART +2 | `OrderShippingApi.shipping` |
| `GET /api/v1/cart/{code}/total` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `OrderTotalApi.calculateTotal` |
| `GET /api/v1/private/orders` | reads only | `OrderApi.list` |
| `GET /api/v1/private/orders/customers/{id}` | reads only | `OrderApi.list` |
| `GET /api/v1/private/orders/payment/capturable` | reads only | `OrderPaymentApi.listCapturableOrders` |
| `GET /api/v1/private/orders/{id}` | reads only | `OrderApi.get` |
| `POST /api/v1/private/orders/{id}/authorize` | - | `OrderPaymentApi.authorizePayment` |
| `POST /api/v1/private/orders/{id}/capture` | - | `OrderPaymentApi.capturePayment` |
| `PATCH /api/v1/private/orders/{id}/customer` | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT +5 | `OrderApi.updateOrderCustomer` |
| `GET /api/v1/private/orders/{id}/history` | reads only | `OrderStatusHistoryApi.list` |
| `POST /api/v1/private/orders/{id}/history` | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT +5 | `OrderStatusHistoryApi.create` |
| `GET /api/v1/private/orders/{id}/payment/nextTransaction` | reads only | `OrderPaymentApi.nextTransaction` |
| `GET /api/v1/private/orders/{id}/payment/transactions` | reads only | `OrderPaymentApi.listTransactions` |
| `POST /api/v1/private/orders/{id}/refund` | - | `OrderPaymentApi.refundPayment` |
| `PUT /api/v1/private/orders/{id}/status` | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT +5 | `OrderApi.updateOrderStatus` |

## Payment
3 endpoints in PaymentApi.
- **PaymentApi**: admin list and configure payment modules.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/modules/payment` | reads only | `PaymentApi.paymentModules` |
| `POST /api/v1/private/modules/payment` | MERCHANT_CONFIGURATION | `PaymentApi.configure` |
| `GET /api/v1/private/modules/payment/{code}` | reads only | `PaymentApi.paymentModule` |

## Product
110 endpoints in ProductApi, ProductApiV2, ProductAttributeOptionApi, ProductGroupApi, ProductImageApi, ProductInventoryApi, ProductManufacturerApi, ProductPriceApi, ProductPropertySetApi, ProductRelationshipApi, ProductReviewApi, ProductTypeApi, ProductVariantApi, ProductVariantGroupApi, ProductVariationApi.
- **ProductApi**: v1 product CRUD, category links, listing and friendly-URL lookup.
- **ProductApiV2**: v2 product CRUD, listing, and lookups by SKU or friendly URL.
- **ProductAttributeOptionApi**: admin product options, option values, attributes and option images.
- **ProductGroupApi**: product groups (featured lists): create, update, add, remove products.
- **ProductImageApi**: upload, update, delete and list product images.
- **ProductInventoryApi**: product inventory (availability) records per product or SKU.
- **ProductManufacturerApi**: manufacturer CRUD and lists by store or category.
- **ProductPriceApi**: prices per product inventory record.
- **ProductPropertySetApi**: product option sets per product type.
- **ProductRelationshipApi**: lists products related to a product.
- **ProductReviewApi**: product reviews: list, create, update, delete.
- **ProductTypeApi**: product type CRUD.
- **ProductVariantApi**: v2 product variants (SKU-level) CRUD.
- **ProductVariantGroupApi**: v2 variant groups and their images.
- **ProductVariationApi**: v2 variations (option/value pairs) and variant price calculation.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/category/{id}/manufacturer` | reads only | `ProductManufacturerApi.list` |
| `GET /api/v1/manufacturer/{id}` | reads only | `ProductManufacturerApi.get` |
| `GET /api/v1/manufacturers` | reads only | `ProductManufacturerApi.list` |
| `POST /api/v1/private/manufacturer` | MANUFACTURER, MANUFACTURER_DESCRIPTION | `ProductManufacturerApi.create` |
| `GET /api/v1/private/manufacturer/unique` | reads only | `ProductManufacturerApi.exists` |
| `DELETE /api/v1/private/manufacturer/{id}` | MANUFACTURER, MANUFACTURER_DESCRIPTION | `ProductManufacturerApi.delete` |
| `PUT /api/v1/private/manufacturer/{id}` | MANUFACTURER, MANUFACTURER_DESCRIPTION | `ProductManufacturerApi.update` |
| `GET /api/v1/private/manufacturers` | reads only | `ProductManufacturerApi.listByStore` |
| `POST /api/v1/private/product` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | `ProductApi.create` |
| `GET /api/v1/private/product/groups` | - | `ProductGroupApi.list` |
| `DELETE /api/v1/private/product/image/{id}` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | `ProductImageApi.deleteImage` |
| `GET /api/v1/private/product/inventory` | reads only | `ProductInventoryApi.getByProductId` |
| `POST /api/v1/private/product/option` | PRODUCT_OPTION, PRODUCT_OPTION_DESC | `ProductAttributeOptionApi.createOption` |
| `GET /api/v1/private/product/option/unique` | reads only | `ProductAttributeOptionApi.optionExists` |
| `POST /api/v1/private/product/option/value` | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | `ProductAttributeOptionApi.createOptionValue` |
| `GET /api/v1/private/product/option/value/unique` | reads only | `ProductAttributeOptionApi.optionValueExists` |
| `DELETE /api/v1/private/product/option/value/{id}` | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | `ProductAttributeOptionApi.deleteOptionValue` |
| `GET /api/v1/private/product/option/value/{id}` | reads only | `ProductAttributeOptionApi.getOptionValue` |
| `PUT /api/v1/private/product/option/value/{id}` | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | `ProductAttributeOptionApi.updateOptionValue` |
| `DELETE /api/v1/private/product/option/value/{id}/image` | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | `ProductAttributeOptionApi.removeOptionValueImage` |
| `POST /api/v1/private/product/option/value/{id}/image` | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | `ProductAttributeOptionApi.addOptionValueImage` |
| `GET /api/v1/private/product/option/{id}` | reads only | `ProductAttributeOptionApi.getOption` |
| `DELETE /api/v1/private/product/option/{optionId}` | PRODUCT_ATTRIBUTE, PRODUCT_OPTION, PRODUCT_OPTION_DESC | `ProductAttributeOptionApi.deleteOption` |
| `PUT /api/v1/private/product/option/{optionId}` | PRODUCT_OPTION, PRODUCT_OPTION_DESC | `ProductAttributeOptionApi.updateOption` |
| `GET /api/v1/private/product/options` | reads only | `ProductAttributeOptionApi.options` |
| `GET /api/v1/private/product/options/values` | reads only | `ProductAttributeOptionApi.optionsValues` |
| `GET /api/v1/private/product/property/set` | reads only | `ProductPropertySetApi.list` |
| `POST /api/v1/private/product/property/set` | PRODUCT_OPTION_SET | `ProductPropertySetApi.create` |
| `GET /api/v1/private/product/property/set/unique` | reads only | `ProductPropertySetApi.exists` |
| `DELETE /api/v1/private/product/property/set/{id}` | PRODUCT_OPTION_SET | `ProductPropertySetApi.delete` |
| `GET /api/v1/private/product/property/set/{id}` | reads only | `ProductPropertySetApi.get` |
| `PUT /api/v1/private/product/property/set/{id}` | PRODUCT_OPTION_SET | `ProductPropertySetApi.update` |
| `POST /api/v1/private/product/type` | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | `ProductTypeApi.create` |
| `GET /api/v1/private/product/type/unique` | reads only | `ProductTypeApi.exists` |
| `DELETE /api/v1/private/product/type/{id}` | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | `ProductTypeApi.delete` |
| `GET /api/v1/private/product/type/{id}` | reads only | `ProductTypeApi.get` |
| `PUT /api/v1/private/product/type/{id}` | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | `ProductTypeApi.update` |
| `GET /api/v1/private/product/types` | reads only | `ProductTypeApi.list` |
| `GET /api/v1/private/product/unique` | reads only | `ProductApi.exists` |
| `DELETE /api/v1/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +9 | `ProductApi.delete` |
| `PATCH /api/v1/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +5 | `ProductApi.update` |
| `PATCH /api/v1/private/product/{id}` | reads only | `ProductApi.changeProductOrder` |
| `PUT /api/v1/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | `ProductApi.update` |
| `POST /api/v1/private/product/{id}/attribute` | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | `ProductAttributeOptionApi.createAttribute` |
| `DELETE /api/v1/private/product/{id}/attribute/{attributeId}` | PRODUCT_ATTRIBUTE | `ProductAttributeOptionApi.deleteAttribute` |
| `GET /api/v1/private/product/{id}/attribute/{attributeId}` | reads only | `ProductAttributeOptionApi.getAttribute` |
| `PUT /api/v1/private/product/{id}/attribute/{attributeId}` | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | `ProductAttributeOptionApi.updateAttribute` |
| `GET /api/v1/private/product/{id}/attributes` | reads only | `ProductAttributeOptionApi.attributes` |
| `POST /api/v1/private/product/{id}/attributes` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | `ProductAttributeOptionApi.createAttributes` |
| `POST /api/v1/private/product/{id}/image` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | `ProductImageApi.uploadImage` |
| `DELETE /api/v1/private/product/{id}/image/{imageId}` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | `ProductImageApi.deleteImage` |
| `PATCH /api/v1/private/product/{id}/image/{imageId}` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | `ProductImageApi.imageDetails` |
| `DELETE /api/v1/private/product/{productId}/category/{categoryId}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | `ProductApi.removeProductFromCategory` |
| `POST /api/v1/private/product/{productId}/category/{categoryId}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | `ProductApi.addProductToCategory` |
| `POST /api/v1/private/product/{productId}/inventory` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | `ProductInventoryApi.create` |
| `DELETE /api/v1/private/product/{productId}/inventory/{id}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | `ProductInventoryApi.delete` |
| `PUT /api/v1/private/product/{productId}/inventory/{id}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | `ProductInventoryApi.update` |
| `GET /api/v1/private/product/{sku}/inventory` | reads only | `ProductInventoryApi.getBySku` |
| `GET /api/v1/private/product/{sku}/inventory/{inventoryId}/price` | reads only | `ProductPriceApi.list` |
| `POST /api/v1/private/product/{sku}/inventory/{inventoryId}/price` | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | `ProductPriceApi.save` |
| `PUT /api/v1/private/product/{sku}/inventory/{inventoryId}/price/{priceId}` | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | `ProductPriceApi.edit` |
| `POST /api/v1/private/product/{sku}/price` | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | `ProductPriceApi.save` |
| `DELETE /api/v1/private/product/{sku}/price/{priceId}` | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | `ProductPriceApi.delete` |
| `GET /api/v1/private/product/{sku}/price/{priceId}` | reads only | `ProductPriceApi.get` |
| `GET /api/v1/private/product/{sku}/prices` | reads only | `ProductPriceApi.list` |
| `POST /api/v1/private/products/group` | PRODUCT_RELATIONSHIP | `ProductGroupApi.creteGroup` |
| `PATCH /api/v1/private/products/group/{code}` | PRODUCT_RELATIONSHIP | `ProductGroupApi.updateGroup` |
| `POST /api/v1/private/products/{id}/reviews` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_REVIEW +1 | `ProductReviewApi.create` |
| `DELETE /api/v1/private/products/{id}/reviews/{reviewid}` | PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION | `ProductReviewApi.delete` |
| `PUT /api/v1/private/products/{id}/reviews/{reviewid}` | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_REVIEW +1 | `ProductReviewApi.update` |
| `DELETE /api/v1/private/products/{productId}/group/{code}` | PRODUCT_RELATIONSHIP | `ProductGroupApi.removeProductFromGroup` |
| `POST /api/v1/private/products/{productId}/group/{code}` | PRODUCT_RELATIONSHIP | `ProductGroupApi.addProductToGroup` |
| `GET /api/v1/product/{friendlyUrl}` | reads only | `ProductApi.getByfriendlyUrl` |
| `GET /api/v1/product/{id}/related` | reads only | `ProductRelationshipApi.getAll` |
| `GET /api/v1/product/{id}/reviews` | reads only | `ProductReviewApi.getAll` |
| `GET /api/v1/product/{productId}/images` | reads only | `ProductImageApi.images` |
| `GET /api/v1/products` | reads only | `ProductApi.list` |
| `DELETE /api/v1/products/group/{code}` | PRODUCT_RELATIONSHIP | `ProductGroupApi.deleteGroup` |
| `GET /api/v1/products/group/{code}` | reads only | `ProductGroupApi.getProductItemsByGroup` |
| `GET /api/v2/category/{id}/variations` | reads only | `ProductVariationApi.categoryVariantList` |
| `POST /api/v2/private/product` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +9 | `ProductApiV2.createV2` |
| `POST /api/v2/private/product/inventory` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | `ProductApiV2.create` |
| `POST /api/v2/private/product/productVariantGroup` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | `ProductVariantGroupApi.create` |
| `DELETE /api/v2/private/product/productVariantGroup/{id}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | `ProductVariantGroupApi.delete` |
| `GET /api/v2/private/product/productVariantGroup/{id}` | reads only | `ProductVariantGroupApi.get` |
| `PUT /api/v2/private/product/productVariantGroup/{id}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | `ProductVariantGroupApi.update` |
| `POST /api/v2/private/product/productVariantGroup/{id}/image` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | `ProductVariantGroupApi.addImage` |
| `DELETE /api/v2/private/product/productVariantGroup/{id}/image/{imageId}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +4 | `ProductVariantGroupApi.removeImage` |
| `POST /api/v2/private/product/variation` | PRODUCT_VARIATION | `ProductVariationApi.create` |
| `GET /api/v2/private/product/variation/unique` | reads only | `ProductVariationApi.exists` |
| `DELETE /api/v2/private/product/variation/{variationId}` | PRODUCT_VARIATION | `ProductVariationApi.delete` |
| `GET /api/v2/private/product/variation/{variationId}` | reads only | `ProductVariationApi.get` |
| `PUT /api/v2/private/product/variation/{variationId}` | PRODUCT_VARIATION | `ProductVariationApi.update` |
| `GET /api/v2/private/product/variations` | reads only | `ProductVariationApi.list` |
| `DELETE /api/v2/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +9 | `ProductApiV2.deleteV2` |
| `GET /api/v2/private/product/{id}` | reads only | `ProductApiV2.getV2` |
| `PUT /api/v2/private/product/{id}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | `ProductApiV2.updateV2` |
| `GET /api/v2/private/product/{id}/productVariantGroup` | reads only | `ProductVariantGroupApi.list` |
| `GET /api/v2/private/product/{id}/variant/{sku}/unique` | reads only | `ProductVariantApi.exists` |
| `DELETE /api/v2/private/product/{id}/variant/{variantId}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +1 | `ProductVariantApi.delete` |
| `GET /api/v2/private/product/{id}/variant/{variantId}` | reads only | `ProductVariantApi.get` |
| `PUT /api/v2/private/product/{id}/variant/{variantId}` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +1 | `ProductVariantApi.update` |
| `GET /api/v2/private/product/{id}/variants` | reads only | `ProductVariantApi.list` |
| `POST /api/v2/private/product/{productId}/variant` | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION +1 | `ProductVariantApi.create` |
| `PATCH /api/v2/private/product/{sku}` | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY +7 | `ProductApiV2.update` |
| `GET /api/v2/product/name/{friendlyUrl}` | reads only | `ProductApiV2.getByfriendlyUrl` |
| `POST /api/v2/product/{id}/variation` | reads only | `ProductVariationApi.calculateVariant` |
| `GET /api/v2/product/{sku}` | reads only | `ProductApiV2.get` |
| `GET /api/v2/products` | reads only | `ProductApiV2.list` |
| `GET /api/v2/products/category/{friendlyUrl}` | reads only | `ProductApiV2.list` |

## References
5 endpoints in ReferencesApi.
- **ReferencesApi**: countries, zones, languages, currencies and measure units.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/country` | reads only | `ReferencesApi.getCountry` |
| `GET /api/v1/currency` | reads only | `ReferencesApi.getCurrency` |
| `GET /api/v1/languages` | reads only | `ReferencesApi.getLanguages` |
| `GET /api/v1/measures` | - | `ReferencesApi.measures` |
| `GET /api/v1/zones` | reads only | `ReferencesApi.getZones` |

## Search
2 endpoints in SearchApi.
- **SearchApi**: product search and autocomplete.

| endpoint | changes | handler |
|---|---|---|
| `POST /api/v1/search` | - | `SearchApi.search` |
| `POST /api/v1/search/autocomplete` | - | `SearchApi.autocomplete` |

## Security
3 endpoints in SecurityApi.
- **SecurityApi**: lists security groups and permissions.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/sec/private/groups` | reads only | `SecurityApi.groups` |
| `GET /api/v1/sec/private/permissions` | reads only | `SecurityApi.permissions` |
| `GET /api/v1/sec/private/{group}/permissions` | reads only | `SecurityApi.listPermissions` |

## Shipping
13 endpoints in ShippingConfigurationApi, ShippingExpeditionApi.
- **ShippingConfigurationApi**: shipping modules, origin address and package definitions.
- **ShippingExpeditionApi**: shipping expedition settings and ship-to countries.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/modules/shipping` | reads only | `ShippingConfigurationApi.shippingModules` |
| `POST /api/v1/private/modules/shipping` | MERCHANT_CONFIGURATION | `ShippingConfigurationApi.configure` |
| `GET /api/v1/private/modules/shipping/{code}` | reads only | `ShippingConfigurationApi.shippingModule` |
| `GET /api/v1/private/shipping/expedition` | reads only | `ShippingExpeditionApi.expedition` |
| `POST /api/v1/private/shipping/expedition` | MERCHANT_CONFIGURATION | `ShippingExpeditionApi.saveExpedition` |
| `GET /api/v1/private/shipping/origin` | reads only | `ShippingConfigurationApi.shippingOrigin` |
| `POST /api/v1/private/shipping/origin` | SHIPING_ORIGIN | `ShippingConfigurationApi.saveShippingOrigin` |
| `POST /api/v1/private/shipping/package` | MERCHANT_CONFIGURATION | `ShippingConfigurationApi.createPackage` |
| `DELETE /api/v1/private/shipping/package/{code}` | MERCHANT_CONFIGURATION | `ShippingConfigurationApi.deletePackage` |
| `GET /api/v1/private/shipping/package/{code}` | reads only | `ShippingConfigurationApi.getPackage` |
| `PUT /api/v1/private/shipping/package/{code}` | MERCHANT_CONFIGURATION | `ShippingConfigurationApi.updatePackage` |
| `GET /api/v1/private/shipping/packages` | reads only | `ShippingConfigurationApi.listPackages` |
| `GET /api/v1/shipping/country` | reads only | `ShippingExpeditionApi.getCountry` |

## Shopping cart
9 endpoints in ShoppingCartApi.
- **ShoppingCartApi**: create, read, modify carts, promo codes, remove items.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/auth/customer/cart` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `ShoppingCartApi.getByCustomer` |
| `GET /api/v1/auth/customer/{id}/cart` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `ShoppingCartApi.getByCustomer` |
| `POST /api/v1/cart` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `ShoppingCartApi.addToCart` |
| `GET /api/v1/cart/{code}` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `ShoppingCartApi.getByCode` |
| `PUT /api/v1/cart/{code}` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `ShoppingCartApi.modifyCart` |
| `POST /api/v1/cart/{code}/multi` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `ShoppingCartApi.modifyCart` |
| `DELETE /api/v1/cart/{code}/product/{sku}` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `ShoppingCartApi.deleteCartItem` |
| `POST /api/v1/cart/{code}/promo/{promo}` | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | `ShoppingCartApi.modifyCart` |
| `POST /api/v1/customers/{id}/cart` | - | `ShoppingCartApi.addToCart` |

## System
8 endpoints in ContactApi, OptinApi, PublicConfigsApi, SearchToolsApi, SystemRESTController.
- **ContactApi**: sends the store contact-form email.
- **OptinApi**: admin creation of opt-in (newsletter) definitions.
- **PublicConfigsApi**: public store configuration for storefronts.
- **SearchToolsApi**: triggers search re-indexing; method misnamed `contact`.
- **SystemRESTController**: legacy admin endpoints for integration modules and opt-ins.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/config` | reads only | `PublicConfigsApi.getConfig` |
| `POST /api/v1/contact` | reads only | `ContactApi.contact` |
| `POST /api/v1/private/optin` | OPTIN | `OptinApi.create` |
| `POST /api/v1/private/system/search/index` | reads only | `SearchToolsApi.contact` |
| `POST /services/private/system/module` | MODULE_CONFIGURATION | `SystemRESTController.createOrUpdateModule` |
| `POST /services/private/system/optin` | - | `SystemRESTController.createOptin` |
| `DELETE /services/private/system/optin/{code}` | - | `SystemRESTController.deleteOptin` |
| `POST /services/private/system/optin/{code}/customer` | - | `SystemRESTController.createOptinCustomer` |

## Tax
12 endpoints in TaxClassApi, TaxRatesApi.
- **TaxClassApi**: tax class CRUD.
- **TaxRatesApi**: tax rate CRUD.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/private/tax/class` | reads only | `TaxClassApi.list` |
| `POST /api/v1/private/tax/class` | TAX_CLASS | `TaxClassApi.create` |
| `GET /api/v1/private/tax/class/unique` | reads only | `TaxClassApi.exists` |
| `GET /api/v1/private/tax/class/{code}` | reads only | `TaxClassApi.get` |
| `DELETE /api/v1/private/tax/class/{id}` | TAX_CLASS | `TaxClassApi.delete` |
| `PUT /api/v1/private/tax/class/{id}` | TAX_CLASS | `TaxClassApi.update` |
| `POST /api/v1/private/tax/rate` | TAX_RATE, TAX_RATE_DESCRIPTION | `TaxRatesApi.create` |
| `GET /api/v1/private/tax/rate/unique` | reads only | `TaxRatesApi.exists` |
| `DELETE /api/v1/private/tax/rate/{id}` | TAX_RATE, TAX_RATE_DESCRIPTION | `TaxRatesApi.delete` |
| `GET /api/v1/private/tax/rate/{id}` | reads only | `TaxRatesApi.get` |
| `PUT /api/v1/private/tax/rate/{id}` | TAX_RATE, TAX_RATE_DESCRIPTION | `TaxRatesApi.update` |
| `GET /api/v1/private/tax/rates` | reads only | `TaxRatesApi.list` |

## User
14 endpoints in AuthenticateUserApi, ResetUserPasswordApi, UserApi.
- **AuthenticateUserApi**: admin user login and JWT token refresh.
- **ResetUserPasswordApi**: admin user password reset request, token check and new password.
- **UserApi**: admin user CRUD, enable/disable, password change, profile.

| endpoint | changes | handler |
|---|---|---|
| `GET /api/v1/auth/refresh` | - | `AuthenticateUserApi.refreshAndGetAuthenticationToken` |
| `POST /api/v1/private/login` | - | `AuthenticateUserApi.authenticate` |
| `POST /api/v1/private/user` | USERS | `UserApi.create` |
| `GET /api/v1/private/user/profile` | reads only | `UserApi.getAuthUser` |
| `POST /api/v1/private/user/unique` | reads only | `UserApi.exists` |
| `DELETE /api/v1/private/user/{id}` | USERS | `UserApi.delete` |
| `PUT /api/v1/private/user/{id}` | USERS | `UserApi.update` |
| `PATCH /api/v1/private/user/{id}/enabled` | USERS | `UserApi.updateEnabled` |
| `PATCH /api/v1/private/user/{id}/password` | USERS | `UserApi.password` |
| `GET /api/v1/private/users` | reads only | `UserApi.list` |
| `GET /api/v1/private/users/{id}` | reads only | `UserApi.get` |
| `POST /api/v1/user/password/reset/request` | USERS | `ResetUserPasswordApi.passwordResetRequest` |
| `POST /api/v1/user/{store}/password/{token}` | USERS | `ResetUserPasswordApi.changePassword` |
| `GET /api/v1/user/{store}/reset/{token}` | reads only | `ResetUserPasswordApi.passwordResetVerify` |

## V0
2 endpoints in StoreContactRESTController.
- **StoreContactRESTController**: legacy public store info and contact endpoint.

| endpoint | changes | handler |
|---|---|---|
| `GET /services/public/{store}` | reads only | `StoreContactRESTController.store` |
| `POST /services/public/{store}/contact` | reads only | `StoreContactRESTController.contact` |

## Other entry points
| trigger | handler | changes |
|---|---|---|
| event value=ApplicationReadyEvent.class | `ShopApplicationConfiguration.applicationReadyCode` | - |
| main  | `ShopApplication.main` | - |
