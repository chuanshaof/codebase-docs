# API reference (every detail)
Read in order: [0-overview](../0-overview.md) > [1-architecture](../1-architecture.md) > [2-data-model](../2-data-model.md) > [3-flows](../3-flows.md) > [4-risks](../4-risks.md) | Look up: [5-api](../5-api.md) · [6-integrations](../6-integrations.md) | Readable summary of this page: one folder up.

313 HTTP endpoints in 56 controllers. "Reaches" = tables and external systems found by following calls up to 6 levels from the handler (static analysis: interface calls may miss some).

## Controllers
| controller | base path | endpoints | purpose |
|---|---|---|---|
| [AuthenticateCustomerApi](#authenticatecustomerapi) | `/api/v1` | 4 | customer login, registration, token refresh and password change. |
| [AuthenticateUserApi](#authenticateuserapi) | `/api/v1` | 2 | admin user login and JWT token refresh. |
| [CacheApi](#cacheapi) | `/api/v1/auth/cache/store` | 1 | clears a store's cache entries. |
| [CatalogApi](#catalogapi) | `/api/v1/private` | 9 | admin CRUD for catalogs and their category entries. |
| [CategoryApi](#categoryapi) | `/api/v1` | 10 | public category browsing and admin category create, update, move, delete. |
| [ConfigurationsApi](#configurationsapi) | `/api/v1/private/configurations` | 3 | admin payment and shipping configuration endpoints; bodies make no project calls. |
| [ContactApi](#contactapi) | `/api/v1/contact` | 1 | sends the store contact-form email. |
| [ContentAdministrationApi](#contentadministrationapi) | `/api/v1` | 6 | admin file manager: list, upload, rename, remove, download content images. |
| [ContentApi](#contentapi) | `/api/v1` | 24 | content pages, content boxes and file uploads, public and admin. |
| [CustomerApi](#customerapi) | `/api/v1` | 10 | admin customer CRUD and logged-in customer profile and address updates. |
| [CustomerNewsletterApi](#customernewsletterapi) | `/api/v1/newsletter` | 3 | newsletter opt-in for customers; update and delete are empty. |
| [CustomerReviewApi](#customerreviewapi) | `/api/v1` | 4 | reviews written about customers: list, create, update, delete. |
| [DefaultController](#defaultcontroller) | `/` | 1 | returns application version and build timestamp at root. |
| [FilesController](#filescontroller) | `/` | 2 | serves static store files and protected digital product downloads. |
| [ImagesController](#imagescontroller) | `/static` | 4 | serves product images, logos and content images, with placeholder fallback. |
| [MarketPlaceApi](#marketplaceapi) | `/api/v1` | 3 | marketplace view and store signup with email verification. |
| [MerchantStoreApi](#merchantstoreapi) | `/api/v1` | 15 | admin store CRUD, branding, logo, child stores, public store info. |
| [OptinApi](#optinapi) | `/api/v1/private/optin` | 1 | admin creation of opt-in (newsletter) definitions. |
| [OrderApi](#orderapi) | `/api/v1` | 9 | checkout, customer order history, admin order list, status and customer updates. |
| [OrderPaymentApi](#orderpaymentapi) | `/api/v1` | 8 | payment init, transaction listing; capture, refund, authorize look unimplemented. |
| [OrderShippingApi](#ordershippingapi) | `/api/v1` | 2 | shipping quotes for a cart. |
| [OrderStatusHistoryApi](#orderstatushistoryapi) | `/api/v1/private/orders` | 2 | admin read and add order status history. |
| [OrderTotalApi](#ordertotalapi) | `/api/v1` | 2 | computes cart and order totals with shipping and tax. |
| [PaymentApi](#paymentapi) | `/api/v1/private/modules/payment` | 3 | admin list and configure payment modules. |
| [ProductApi](#productapi) | `/api/v1` | 10 | v1 product CRUD, category links, listing and friendly-URL lookup. |
| [ProductApiV2](#productapiv2) | `/api/v2` | 10 | v2 product CRUD, listing, and lookups by SKU or friendly URL. |
| [ProductAttributeOptionApi](#productattributeoptionapi) | `/api/v1/private/product` | 20 | admin product options, option values, attributes and option images. |
| [ProductGroupApi](#productgroupapi) | `/api/v1` | 7 | product groups (featured lists): create, update, add, remove products. |
| [ProductImageApi](#productimageapi) | `/api/v1` | 5 | upload, update, delete and list product images. |
| [ProductInventoryApi](#productinventoryapi) | `/api/v1/private/product` | 5 | product inventory (availability) records per product or SKU. |
| [ProductManufacturerApi](#productmanufacturerapi) | `/api/v1` | 8 | manufacturer CRUD and lists by store or category. |
| [ProductPriceApi](#productpriceapi) | `/api/v1/private/product` | 7 | prices per product inventory record. |
| [ProductPropertySetApi](#productpropertysetapi) | `/api/v1/private/product/property/set` | 6 | product option sets per product type. |
| [ProductRelationshipApi](#productrelationshipapi) | `/api/v1/product` | 1 | lists products related to a product. |
| [ProductReviewApi](#productreviewapi) | `/api/v1` | 4 | product reviews: list, create, update, delete. |
| [ProductTypeApi](#producttypeapi) | `/api/v1/private/product` | 6 | product type CRUD. |
| [ProductVariantApi](#productvariantapi) | `/api/v2/private/product` | 6 | v2 product variants (SKU-level) CRUD. |
| [ProductVariantGroupApi](#productvariantgroupapi) | `/api/v2/private/product` | 7 | v2 variant groups and their images. |
| [ProductVariationApi](#productvariationapi) | `/api/v2` | 8 | v2 variations (option/value pairs) and variant price calculation. |
| [PublicConfigsApi](#publicconfigsapi) | `/api/v1/config` | 1 | public store configuration for storefronts. |
| [ReferencesApi](#referencesapi) | `/api/v1` | 5 | countries, zones, languages, currencies and measure units. |
| [ResetCustomerPasswordApi](#resetcustomerpasswordapi) | `/api/v1/customer` | 3 | customer password reset request, token check and new password. |
| [ResetUserPasswordApi](#resetuserpasswordapi) | `/api/v1/user` | 3 | admin user password reset request, token check and new password. |
| [RestErrorHandler](#resterrorhandler) | `/` | 6 | maps exceptions to JSON error responses with HTTP status. |
| [SearchApi](#searchapi) | `/api/v1/search` | 2 | product search and autocomplete. |
| [SearchToolsApi](#searchtoolsapi) | `/api/v1/private/system/search/index` | 1 | triggers search re-indexing; method misnamed `contact`. |
| [SecurityApi](#securityapi) | `/api/v1/sec/private` | 3 | lists security groups and permissions. |
| [ShippingConfigurationApi](#shippingconfigurationapi) | `/api/v1/private` | 10 | shipping modules, origin address and package definitions. |
| [ShippingExpeditionApi](#shippingexpeditionapi) | `/api/v1` | 3 | shipping expedition settings and ship-to countries. |
| [ShopErrorController](#shoperrorcontroller) | `/error` | 1 | catch-all handler for `/error`. |
| [ShoppingCartApi](#shoppingcartapi) | `/api/v1` | 9 | create, read, modify carts, promo codes, remove items. |
| [StoreContactRESTController](#storecontactrestcontroller) | `/services/public` | 2 | legacy public store info and contact endpoint. |
| [SystemRESTController](#systemrestcontroller) | `/services/private/system` | 4 | legacy admin endpoints for integration modules and opt-ins. |
| [TaxClassApi](#taxclassapi) | `/api/v1/private/tax/class` | 6 | tax class CRUD. |
| [TaxRatesApi](#taxratesapi) | `/api/v1/private/tax` | 6 | tax rate CRUD. |
| [UserApi](#userapi) | `/api/v1/private` | 9 | admin user CRUD, enable/disable, password change, profile. |

## AuthenticateCustomerApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java`
customer login, registration, token refresh and password change.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/auth/customer/password` | `changePassword` (line 215) | CUSTOMER, CUSTOMER_ATTRIBUTE | MERCHANT_STORE | PasswordEncoder | StoreFacade, StoreFacadeImpl, CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl +5 |
| GET | `/api/v1/auth/customer/refresh` | `refreshToken` (line 198) |  |  | UserDetailsService | JWTTokenUtil |
| POST | `/api/v1/customer/login` | `authenticate` (line 157) |  |  | AuthenticationManager, UserDetailsService | JWTTokenUtil |
| POST | `/api/v1/customer/register` | `register` (line 94) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, CUSTOMER_OPTION, LANGUAGE, SM_GROUP, ZONE | AuthenticationManager, Cache, PasswordEncoder +1 | CustomerFacade, CustomerFacadeImpl, JWTTokenUtil, CustomerService, CustomerServiceImpl, CustomerRepository +16 |

## AuthenticateUserApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/AuthenticateUserApi.java` — Authenticates a User (Administration purpose)
admin user login and JWT token refresh.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/auth/refresh` | `refreshAndGetAuthenticationToken` (line 107) |  |  | UserDetailsService | JWTTokenUtil |
| POST | `/api/v1/private/login` | `authenticate` (line 66) |  |  | AuthenticationManager, UserDetailsService | JWTTokenUtil |

## CacheApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/CacheApi.java`
clears a store's cache entries.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| DELETE | `/api/v1/auth/cache/store/{storeId}/clear` | `clearCache` (line 36) |  | MERCHANT_STORE | Cache | StoreFacade, StoreFacadeImpl, CacheUtils, MerchantStoreService, MerchantStoreServiceImpl, MerchantRepository |

## CatalogApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java`
admin CRUD for catalogs and their category entries.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/catalog` | `createCatalog` (line 76) | CATALOG, CATALOG_ENTRY |  |  | CatalogFacade, CatalogFacadeImpl, PersistableCatalogMapper, CatalogService, CatalogServiceImpl, ReadableCatalogMapper +6 |
| GET | `/api/v1/private/catalog/unique` | `exists` (line 59) |  | CATALOG |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, CatalogRepository |
| DELETE | `/api/v1/private/catalog/{id}` | `deleteCatalog` (line 125) | CATALOG, CATALOG_ENTRY |  |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, CatalogRepository |
| GET | `/api/v1/private/catalog/{id}` | `getCatalog` (line 108) |  | CATALOG |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, ReadableCatalogMapper, CatalogRepository +5 |
| PATCH | `/api/v1/private/catalog/{id}` | `updateCatalog` (line 91) | CATALOG, CATALOG_ENTRY |  |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, CatalogRepository |
| POST | `/api/v1/private/catalog/{id}` | `addCatalogEntry` (line 139) | CATALOG_ENTRY | CATALOG |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, ReadableCatalogMapper, Mapper +10 |
| GET | `/api/v1/private/catalog/{id}/entry` | `getCatalogEntry` (line 184) |  | CATALOG, CATALOG_ENTRY |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, CatalogEntryService, CatalogEntryServiceImpl +5 |
| DELETE | `/api/v1/private/catalog/{id}/entry/{entryId}` | `removeCatalogEntry` (line 165) | CATALOG_ENTRY |  |  | CatalogFacade, CatalogFacadeImpl, CatalogEntryService, SalesManagerEntityServiceImpl |
| GET | `/api/v1/private/catalogs` | `getCatalogs` (line 41) |  | CATALOG |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, ReadableCatalogMapper, ReadableEntityUtil +6 |

## CategoryApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java`
public category browsing and admin category create, update, move, delete.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/category` | `list` (line 112) |  | CATEGORY, MERCHANT_STORE |  | CategoryFacade, CategoryFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl, CategoryService, CategoryServiceImpl +4 |
| GET | `/api/v1/category/product/{ProductId}` | `list` (line 132) |  | PRODUCT |  | CategoryFacade, CategoryFacadeImpl, CategoryService, CategoryServiceImpl, ReadableCategoryMapper, CategoryRepository +1 |
| GET | `/api/v1/category/{friendlyUrl}` | `getByfriendlyUrl` (line 79) |  | CATEGORY |  | CategoryFacade, CategoryFacadeImpl, CategoryService, CategoryServiceImpl, ReadableCategoryPopulator, CategoryRepository |
| GET | `/api/v1/category/{id}` | `get` (line 65) |  | CATEGORY, CATEGORY_DESCRIPTION |  | CategoryFacade, CategoryFacadeImpl, ReadableCategoryMapper, CategoryService, CategoryServiceImpl, ServiceException +2 |
| POST | `/api/v1/private/category` | `create` (line 146) | CATEGORY, CATEGORY_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| GET | `/api/v1/private/category/unique` | `exists` (line 95) |  | CATEGORY |  | CategoryFacade, CategoryFacadeImpl, CategoryService, CategoryServiceImpl, CategoryRepository |
| DELETE | `/api/v1/private/category/{id}` | `delete` (line 222) | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT | LANGUAGE, USERS | ApplicationEventPublisher, Cache | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +27 |
| PUT | `/api/v1/private/category/{id}` | `update` (line 166) | CATEGORY, CATEGORY_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| PUT | `/api/v1/private/category/{id}/move/{parent}` | `move` (line 202) | CATEGORY, CATEGORY_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +13 |
| PATCH | `/api/v1/private/category/{id}/visible` | `updateVisible` (line 184) | CATEGORY, CATEGORY_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, CategoryFacade, LanguageService, LanguageServiceImpl, CategoryFacadeImpl +13 |

## ConfigurationsApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java`
admin payment and shipping configuration endpoints; bodies make no project calls.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/configurations/payment` | `listPaymentConfigurations` (line 51) |  |  |  |  |
| POST | `/api/v1/private/configurations/payment` | `create` (line 31) |  |  |  |  |
| GET | `/api/v1/private/configurations/shipping` | `listShippingConfigurations` (line 73) |  |  |  |  |

## ContactApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/ContactApi.java`
sends the store contact-form email.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/contact` | `contact` (line 43) |  | MERCHANT_CONFIGURATION | AmazonSimpleEmailService, ApplicationContext, Configuration +1 | LanguageService, LanguageServiceImpl, EmailTemplatesUtils, EmailUtils, LabelUtils, EmailService +14 |

## ContentAdministrationApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java` — Administration tool dedicated api
admin file manager: list, upload, rename, remove, download content images.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/content/images/download` | `download` (line 164) |  |  |  |  |
| GET | `/api/v1/private/content/folder` | `folder` (line 105) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, StaticContentFileManagerImpl +5 |
| POST | `/api/v1/private/content/images/add` | `upload` (line 123) |  |  |  | FileNameUtils, ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| DELETE | `/api/v1/private/content/images/remove` | `remove` (line 213) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| POST | `/api/v1/private/content/images/rename` | `rename` (line 186) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, StaticContentFileManagerImpl |
| GET | `/api/v1/private/content/list` | `list` (line 83) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ImageFilePath +5 |

## ContentApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java`
content pages, content boxes and file uploads, public and admin.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/content/boxes` | `boxes` (line 118) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, PageContentRepository |
| GET | `/api/v1/content/boxes/{code}` | `getBoxByCode` (line 355) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| DELETE | `/api/v1/content/folder` | `addFolder` (line 375) |  |  |  |  |
| GET | `/api/v1/content/images` | `images` (line 392) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, StaticContentFileManagerImpl +5 |
| GET | `/api/v1/content/pages/name/{name}` | `pageByName` (line 157) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, ContentRepositoryImpl +1 |
| GET | `/api/v1/content/pages/{code}` | `page` (line 139) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ContentRepository |
| GET | `/api/v1/content/summary` | `pagesSummary` (line 99) |  |  |  |  |
| DELETE | `/api/v1/private/content` | `deleteFile` (line 510) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| GET | `/api/v1/private/content/any/{code}` | `content` (line 321) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| POST | `/api/v1/private/content/box` | `createBox` (line 176) | CONTENT, CONTENT_DESCRIPTION | LANGUAGE |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/content/box/{code}/exists` | `boxExists` (line 193) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| DELETE | `/api/v1/private/content/box/{id}` | `deleteBox` (line 276) | CONTENT, CONTENT_DESCRIPTION |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ContentRepository +1 |
| PUT | `/api/v1/private/content/box/{id}` | `updateBox` (line 306) | CONTENT, CONTENT_DESCRIPTION | LANGUAGE |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/content/boxes/{code}` | `manageBoxByCode` (line 346) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| POST | `/api/v1/private/content/page` | `createPage` (line 231) | CONTENT, CONTENT_DESCRIPTION | LANGUAGE |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/content/page/{code}/exists` | `pageExists` (line 209) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| DELETE | `/api/v1/private/content/page/{id}` | `deletePage` (line 255) | CONTENT, CONTENT_DESCRIPTION |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ContentRepository +1 |
| PUT | `/api/v1/private/content/page/{id}` | `updatePage` (line 291) | CONTENT, CONTENT_DESCRIPTION | LANGUAGE |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/content/pages` | `pages` (line 86) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, PageContentRepository |
| DELETE | `/api/v1/private/content/{id}` | `deleteContent` (line 477) | CONTENT, CONTENT_DESCRIPTION |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ContentRepository +1 |
| PUT | `/api/v1/private/content/{id}` | `updatePage` (line 457) |  |  |  |  |
| GET | `/api/v1/private/contents/any` | `contents` (line 333) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| POST | `/api/v1/private/file` | `upload` (line 412) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| POST | `/api/v1/private/files` | `uploadMultipleFiles` (line 432) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |

## CustomerApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java`
admin customer CRUD and logged-in customer profile and address updates.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| DELETE | `/api/v1/auth/customer` | `delete` (line 183) | CUSTOMER, CUSTOMER_ATTRIBUTE |  |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerRepository, CustomerAttributeService +3 |
| PATCH | `/api/v1/auth/customer` | `update` (line 171) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, CUSTOMER_OPTION, LANGUAGE, ZONE | Cache, PasswordEncoder | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerPopulator, ReadableCustomerPopulator +13 |
| PATCH | `/api/v1/auth/customer/address` | `updateAuthUserAddress` (line 159) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, ZONE | Cache | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, ReadableCustomerPopulator, CountryService +10 |
| POST | `/api/v1/private/customer` | `create` (line 62) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, CUSTOMER_OPTION, LANGUAGE, SM_GROUP, ZONE | AmazonSimpleEmailService, ApplicationContext, Cache +3 | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerPopulator, SalesManagerEntityServiceImpl +36 |
| GET | `/api/v1/private/customer/profile` | `getAuthUser` (line 149) |  | CUSTOMER |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, ReadableCustomerPopulator, CustomerRepository |
| DELETE | `/api/v1/private/customer/{id}` | `delete` (line 91) | CUSTOMER, CUSTOMER_ATTRIBUTE | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, CustomerFacade, CustomerFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| GET | `/api/v1/private/customer/{id}` | `get` (line 133) |  | CUSTOMER |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerRepository, ReadableCustomerPopulator |
| PUT | `/api/v1/private/customer/{id}` | `update` (line 71) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, CUSTOMER_OPTION, LANGUAGE, ZONE | Cache, PasswordEncoder | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerPopulator, CustomerRepository +12 |
| PATCH | `/api/v1/private/customer/{id}/address` | `updateAddress` (line 81) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, ZONE | Cache | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CountryService, CountryServiceImpl +9 |
| GET | `/api/v1/private/customers` | `list` (line 116) |  | CUSTOMER |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerRepository, CustomerRepositoryImpl +1 |

## CustomerNewsletterApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java` — Optin a customer to newsletter
newsletter opt-in for customers; update and delete are empty.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/newsletter` | `create` (line 49) | CUSTOMER_OPTIN | OPTIN |  | CustomerFacade, CustomerFacadeImpl, OptinService, OptinServiceImpl, CustomerOptinService, CustomerOptinServiceImpl +3 |
| DELETE | `/api/v1/newsletter/{email}` | `delete` (line 81) |  |  |  |  |
| PUT | `/api/v1/newsletter/{email}` | `update` (line 66) |  |  |  |  |

## CustomerReviewApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java`
reviews written about customers: list, create, update, delete.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/customers/{id}/reviews` | `getAll` (line 78) |  | CUSTOMER, CUSTOMER_REVIEW |  | CustomerFacade, CustomerFacadeImpl, CustomerReviewService, CustomerReviewServiceImpl, CustomerService, CustomerServiceImpl +4 |
| POST | `/api/v1/private/customers/{id}/reviews` | `create` (line 64) | CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION | CUSTOMER, LANGUAGE |  | CustomerFacade, CustomerFacadeImpl, CustomerReviewService, CustomerReviewServiceImpl, CustomerReviewRepository, PersistableCustomerReviewPopulator +8 |
| DELETE | `/api/v1/private/customers/{id}/reviews/{reviewId}` | `delete` (line 98) | CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION |  |  | CustomerFacade, CustomerFacadeImpl, CustomerReviewService, SalesManagerEntityServiceImpl |
| PUT | `/api/v1/private/customers/{id}/reviews/{reviewid}` | `update` (line 88) |  | CUSTOMER_REVIEW |  | CustomerFacade, CustomerFacadeImpl, CustomerReviewService, SalesManagerEntityServiceImpl |

## DefaultController
`sm-shop/src/main/java/com/salesmanager/shop/store/api/DefaultController.java`
returns application version and build timestamp at root.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/` | `version` (line 18) |  |  | Environment |  |

## FilesController
`sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java`
serves static store files and protected digital product downloads.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| ANY | `/admin/files/downloads/{storeCode}/{fileName}.{extension}` | `downloadProduct` (line 70) |  |  |  | ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| ANY | `/static/files/{storeCode}/{fileName}.{extension}` | `downloadFile` (line 41) |  |  |  | ContentService, ContentServiceImpl, StaticContentFileManagerImpl |

## ImagesController
`sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java` — When handling images and files from the application server
serves product images, logos and content images, with placeholder fallback.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| ANY | `/static/files/{storeCode}/{imageType}/{imageName}.{extension}` | `printImage` (line 71) |  |  |  | ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| ANY | `/static/products/{storeCode}/{productCode}/{imageName}.{extension}` | `printImage` (line 211) |  |  |  | ProductImageService, ProductImageServiceImpl, ProductFileManagerImpl |
| ANY | `/static/products/{storeCode}/{productCode}/{imageSize}/{imageName}.{extension}` | `printImage` (line 161) |  |  |  | ProductImageService, ProductImageServiceImpl, ProductFileManagerImpl |
| ANY | `/static/{storeCode}/{imageType}/{productCode}/{imageName}.{extension}` | `printImage` (line 113) |  |  |  | ProductImageService, ProductImageServiceImpl, ProductFileManagerImpl |

## MarketPlaceApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java`
marketplace view and store signup with email verification.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/marketplace/{store}` | `marketPlace` (line 54) |  | LANGUAGE, MERCHANT_STORE, ZONE | Cache | LanguageUtils, MarketPlaceFacade, MarketPlaceFacadeImpl, LanguageService, LanguageServiceImpl, StoreFacade +21 |
| POST | `/api/v1/store/signup` | `signup` (line 64) |  | MERCHANT_STORE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, UserService, UserServiceImpl +9 |
| GET | `/api/v1/store/{store}/signup/{token}` | `storeSignupVerify` (line 95) |  |  |  |  |

## MerchantStoreApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java`
admin store CRUD, branding, logo, child stores, public store info.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/merchant/{code}/children` | `children` (line 268) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, USERS, ZONE | Cache | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl +25 |
| GET | `/api/v1/private/merchant/{code}/stores` | `list` (line 104) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, USERS, ZONE | Cache | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +27 |
| POST | `/api/v1/private/store` | `create` (line 210) | MERCHANT_STORE | COUNTRY, CURRENCY, LANGUAGE, USERS, ZONE | Cache | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +24 |
| DELETE | `/api/v1/private/store/{code}` | `delete` (line 356) | MERCHANT_STORE | USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, MerchantStoreService, SalesManagerEntityServiceImpl +9 |
| GET | `/api/v1/private/store/{code}` | `storeFull` (line 88) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, USERS, ZONE | Cache | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +26 |
| PUT | `/api/v1/private/store/{code}` | `update` (line 227) | MERCHANT_STORE | COUNTRY, CURRENCY, LANGUAGE, USERS, ZONE | Cache | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl +22 |
| GET | `/api/v1/private/store/{code}/marketing` | `getStoreMarketing` (line 252) |  | MERCHANT_CONFIGURATION, MERCHANT_STORE, USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, ImageFilePath, AbstractimageFilePath +17 |
| POST | `/api/v1/private/store/{code}/marketing` | `saveStoreMarketing` (line 283) | MERCHANT_CONFIGURATION | MERCHANT_STORE, USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +12 |
| DELETE | `/api/v1/private/store/{code}/marketing/logo` | `deleteStoreLogo` (line 333) | MERCHANT_STORE | USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, ContentService, ContentServiceImpl +13 |
| POST | `/api/v1/private/store/{code}/marketing/logo` | `addLogo` (line 294) | MERCHANT_STORE | USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl +12 |
| GET | `/api/v1/private/stores` | `get` (line 124) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, USERS, ZONE | Cache | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +28 |
| GET | `/api/v1/private/stores/names` | `list` (line 166) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, USERS, ZONE | Cache | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +28 |
| GET | `/api/v1/store/languages` | `supportedLanguages` (line 200) |  | MERCHANT_STORE |  | StoreFacade, StoreFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl, MerchantRepository |
| GET | `/api/v1/store/unique` | `exists` (line 346) |  | MERCHANT_STORE |  | StoreFacade, StoreFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl, MerchantRepository |
| GET | `/api/v1/store/{code}` | `store` (line 79) |  | LANGUAGE, MERCHANT_STORE, ZONE | Cache | StoreFacade, StoreFacadeImpl, LanguageUtils, LanguageService, LanguageServiceImpl, ReadableMerchantStorePopulator +18 |

## OptinApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/OptinApi.java` — Optin a customer to events such s newsletter
admin creation of opt-in (newsletter) definitions.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/optin` | `create` (line 33) | OPTIN |  |  | OptinFacade, OptinFacadeImpl, PersistableOptinMapper, ReadableOptinMapper, OptinService, SalesManagerEntityServiceImpl |

## OrderApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java`
checkout, customer order history, admin order list, status and customer updates.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/auth/cart/{code}/checkout` | `checkout` (line 343) | CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION | COUNTRY, CURRENCY, CUSTOMER_OPTION, LANGUAGE, MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_DIGITAL, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE, ZONE | AmazonSimpleEmailService, ApplicationContext, Cache +5 | CustomerService, CustomerServiceImpl, ShoppingCartService, ShoppingCartServiceImpl, OrderFacade, OrderFacadeImpl +102 |
| GET | `/api/v1/auth/orders` | `list` (line 165) |  | CUSTOMER, ORDERS, ZONE | Cache | CustomerService, CustomerServiceImpl, ReadableCustomerPopulator, OrderFacade, OrderFacadeImpl, CustomerRepository +28 |
| GET | `/api/v1/auth/orders/{id}` | `getOrder` (line 292) |  | COUNTRY, CUSTOMER, LANGUAGE, ORDERS, PRODUCT, ZONE | Cache | CustomerService, CustomerServiceImpl, OrderFacade, OrderFacadeImpl, CustomerRepository, OrderService +34 |
| POST | `/api/v1/cart/{code}/checkout` | `checkout` (line 402) | CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION | COUNTRY, CURRENCY, CUSTOMER_OPTION, LANGUAGE, MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_DIGITAL, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE, ZONE | AmazonSimpleEmailService, ApplicationContext, Cache +5 | ShoppingCartService, ShoppingCartServiceImpl, CredentialsService, CredentialsServiceImpl, CustomerFacade, CustomerFacadeImpl +104 |
| GET | `/api/v1/private/orders` | `list` (line 220) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, ORDERS, USERS, ZONE | Cache | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +31 |
| GET | `/api/v1/private/orders/customers/{id}` | `list` (line 112) |  | CUSTOMER, ORDERS, ZONE | Cache | CustomerService, CustomerServiceImpl, ReadableCustomerPopulator, OrderFacade, OrderFacadeImpl, CustomerRepository +28 |
| GET | `/api/v1/private/orders/{id}` | `get` (line 263) |  | COUNTRY, CUSTOMER, LANGUAGE, MERCHANT_STORE, ORDERS, PRODUCT, USERS, ZONE | Cache | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +45 |
| PATCH | `/api/v1/private/orders/{id}/customer` | `updateOrderCustomer` (line 473) | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL | COUNTRY, MERCHANT_STORE, USERS, ZONE |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +19 |
| PUT | `/api/v1/private/orders/{id}/status` | `updateOrderStatus` (line 494) | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL | MERCHANT_STORE, USERS | ApplicationContext | AuthorizationUtils, OrderService, OrderServiceImpl, OrderFacade, OrderFacadeImpl, UserFacade +17 |

## OrderPaymentApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java`
payment init, transaction listing; capture, refund, authorize look unimplemented.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/auth/cart/{code}/payment/init` | `init` (line 120) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION | CUSTOMER, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT | Cache | CustomerService, CustomerServiceImpl, ShoppingCartService, ShoppingCartServiceImpl, PersistablePaymentPopulator, PaymentService +33 |
| POST | `/api/v1/cart/{code}/payment/init` | `init` (line 88) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT | Cache | ShoppingCartService, ShoppingCartServiceImpl, PersistablePaymentPopulator, PaymentService, PaymentServiceImpl, ReadableTransactionPopulator +30 |
| GET | `/api/v1/private/orders/payment/capturable` | `listCapturableOrders` (line 236) |  | COUNTRY, LANGUAGE, SM_TRANSACTION, ZONE | Cache | OrderFacade, OrderFacadeImpl, OrderService, OrderServiceImpl, LocaleUtils, ReadableOrderPopulator +21 |
| POST | `/api/v1/private/orders/{id}/authorize` | `authorizePayment` (line 353) |  |  |  |  |
| POST | `/api/v1/private/orders/{id}/capture` | `capturePayment` (line 292) |  |  |  |  |
| GET | `/api/v1/private/orders/{id}/payment/nextTransaction` | `nextTransaction` (line 183) |  | MERCHANT_STORE, ORDERS, SM_TRANSACTION, USERS |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +15 |
| GET | `/api/v1/private/orders/{id}/payment/transactions` | `listTransactions` (line 204) |  | MERCHANT_STORE, ORDERS, SM_TRANSACTION, USERS |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +19 |
| POST | `/api/v1/private/orders/{id}/refund` | `refundPayment` (line 335) |  |  |  |  |

## OrderShippingApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderShippingApi.java`
shipping quotes for a cart.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/auth/cart/{code}/shipping` | `shipping` (line 79) | MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | COUNTRY, CUSTOMER, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT, SHIPING_ORIGIN | ApplicationContext, Cache, KieServices +1 | CustomerService, CustomerServiceImpl, ShoppingCartFacade, ShoppingCartFacadeImpl, OrderFacade, OrderFacadeImpl +52 |
| POST | `/api/v1/cart/{code}/shipping` | `shipping` (line 190) | MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | COUNTRY, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT, SHIPING_ORIGIN | ApplicationContext, Cache, KieServices +1 | ShoppingCartFacade, ShoppingCartFacadeImpl, CountryService, CountryServiceImpl, OrderFacade, OrderFacadeImpl +49 |

## OrderStatusHistoryApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderStatusHistoryApi.java`
admin read and add order status history.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/orders/{id}/history` | `list` (line 45) |  | MERCHANT_STORE, ORDERS, USERS |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +13 |
| POST | `/api/v1/private/orders/{id}/history` | `create` (line 59) | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL | MERCHANT_STORE, USERS |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +14 |

## OrderTotalApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderTotalApi.java`
computes cart and order totals with shipping and tax.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/auth/cart/{id}/total` | `payment` (line 75) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | CUSTOMER, MERCHANT_CONFIGURATION, PRODUCT, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE | ApplicationContext, KieServices | CustomerService, CustomerServiceImpl, ShoppingCartFacade, ShoppingCartFacadeImpl, ShippingQuoteService, ShippingQuoteServiceImpl +39 |
| GET | `/api/v1/cart/{code}/total` | `calculateTotal` (line 165) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | MERCHANT_CONFIGURATION, PRODUCT, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE | ApplicationContext, KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, ShippingQuoteService, ShippingQuoteServiceImpl, OrderService, OrderServiceImpl +36 |

## PaymentApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java` — This API is for payment modules configurations. For payment of orders see order
admin list and configure payment modules.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/modules/payment` | `paymentModules` (line 61) |  | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION | Cache | PaymentService, PaymentServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +6 |
| POST | `/api/v1/private/modules/payment` | `configure` (line 83) | MERCHANT_CONFIGURATION | MODULE_CONFIGURATION | Cache | PaymentService, PaymentServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +19 |
| GET | `/api/v1/private/modules/payment/{code}` | `paymentModule` (line 134) |  | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION | Cache | PaymentService, PaymentServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +6 |

## ProductApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java` — API to create, read, update and delete a Product API.
v1 product CRUD, category links, listing and friendly-URL lookup.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/product` | `create` (line 102) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE | ApplicationEventPublisher | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, PersistableProductMapper, ProductServiceImpl +25 |
| GET | `/api/v1/private/product/unique` | `exists` (line 384) |  | MERCHANT_STORE, PRODUCT_VARIANT |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, ProductServiceImpl, ProductRepository |
| DELETE | `/api/v1/private/product/{id}` | `delete` (line 164) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT |  | ApplicationEventPublisher | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, ProductServiceImpl, ProductImageService +10 |
| PATCH | `/api/v1/private/product/{id}` | `update` (line 148) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT |  |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, ProductServiceImpl, PricingService, PricingServiceImpl +4 |
| PATCH | `/api/v1/private/product/{id}` | `changeProductOrder` (line 482) |  | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl |
| PUT | `/api/v1/private/product/{id}` | `update` (line 120) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE | ApplicationEventPublisher | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, PersistableProductMapper, ProductServiceImpl +25 |
| DELETE | `/api/v1/private/product/{productId}/category/{categoryId}` | `removeProductFromCategory` (line 435) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION | ApplicationEventPublisher | ProductService, SalesManagerEntityServiceImpl, CategoryService, CategoryServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl +21 |
| POST | `/api/v1/private/product/{productId}/category/{categoryId}` | `addProductToCategory` (line 396) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION | ApplicationEventPublisher | ProductService, SalesManagerEntityServiceImpl, CategoryService, CategoryServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl +21 |
| GET | `/api/v1/product/{friendlyUrl}` | `getByfriendlyUrl` (line 362) |  | PRODUCT, PRODUCT_VARIANT |  | ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ProductService, ProductServiceImpl, LocaleUtils +24 |
| GET | `/api/v1/products` | `list` (line 185) |  | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT |  | CategoryService, CategoryServiceImpl, ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, CategoryRepository +25 |

## ProductApiV2
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java` — API to create, read, update and delete a Product API.
v2 product CRUD, listing, and lookups by SKU or friendly URL.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v2/private/product` | `createV2` (line 118) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_OPTION, PRODUCT_TYPE | ApplicationEventPublisher | ProductDefinitionFacade, ProductDefinitionFacadeImpl, ProductService, ProductServiceImpl, PersistableProductDefinitionMapper, ManufacturerService +30 |
| POST | `/api/v2/private/product/inventory` | `create` (line 93) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE | ApplicationEventPublisher | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, PersistableProductMapper, ProductServiceImpl +25 |
| DELETE | `/api/v2/private/product/{id}` | `deleteV2` (line 160) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT |  | ApplicationEventPublisher | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, ProductServiceImpl, ProductImageService +10 |
| GET | `/api/v2/private/product/{id}` | `getV2` (line 146) |  | PRODUCT |  | ProductDefinitionFacade, ProductDefinitionFacadeImpl, ProductService, ProductServiceImpl, ReadableProductDefinitionMapper, ProductRepository +13 |
| PUT | `/api/v2/private/product/{id}` | `updateV2` (line 134) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE | ApplicationEventPublisher | ProductDefinitionFacade, ProductDefinitionFacadeImpl, ProductService, ProductServiceImpl, PersistableProductDefinitionMapper, ManufacturerService +25 |
| PATCH | `/api/v2/private/product/{sku}` | `update` (line 310) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT |  | ApplicationEventPublisher | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, ProductServiceImpl, ProductRepository, ProductRepositoryImpl +10 |
| GET | `/api/v2/product/name/{friendlyUrl}` | `getByfriendlyUrl` (line 180) |  | PRODUCT, PRODUCT_VARIANT |  | ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ProductService, ProductServiceImpl, LocaleUtils +24 |
| GET | `/api/v2/product/{sku}` | `get` (line 338) |  | PRODUCT |  | ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ProductService, ProductServiceImpl, ReadableProductPopulator +20 |
| GET | `/api/v2/products` | `list` (line 268) |  | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT |  | ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, CategoryService, CategoryServiceImpl, ProductService +25 |
| GET | `/api/v2/products/category/{friendlyUrl}` | `list` (line 214) |  | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT |  | CategoryFacade, CategoryFacadeImpl, ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, CategoryService +27 |

## ProductAttributeOptionApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java`
admin product options, option values, attributes and option images.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/product/option` | `createOption` (line 58) | PRODUCT_OPTION, PRODUCT_OPTION_DESC | LANGUAGE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, PersistableProductOptionMapper, ReadableProductOptionMapper +5 |
| GET | `/api/v1/private/product/option/unique` | `optionExists` (line 71) |  | PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, ProductOptionRepository |
| POST | `/api/v1/private/product/option/value` | `createOptionValue` (line 94) | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | LANGUAGE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, PersistableProductOptionValueMapper, ReadableProductOptionValueMapper +10 |
| GET | `/api/v1/private/product/option/value/unique` | `optionValueExists` (line 83) |  | PRODUCT_OPTION_VALUE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ProductOptionValueRepository |
| DELETE | `/api/v1/private/product/option/value/{id}` | `deleteOptionValue` (line 209) | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ProductOptionValueRepository, ProductAttributeService +3 |
| GET | `/api/v1/private/product/option/value/{id}` | `getOptionValue` (line 155) |  | PRODUCT_OPTION_VALUE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ReadableProductOptionValueMapper, ProductOptionValueRepository +5 |
| PUT | `/api/v1/private/product/option/value/{id}` | `updateOptionValue` (line 192) | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | LANGUAGE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, PersistableProductOptionValueMapper, ReadableProductOptionValueMapper +10 |
| DELETE | `/api/v1/private/product/option/value/{id}/image` | `removeOptionValueImage` (line 129) | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ContentService, ContentServiceImpl +3 |
| POST | `/api/v1/private/product/option/value/{id}/image` | `addOptionValueImage` (line 112) | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ContentService, ContentServiceImpl +3 |
| GET | `/api/v1/private/product/option/{id}` | `getOption` (line 143) |  | PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, ReadableProductOptionMapper, ProductOptionRepository |
| DELETE | `/api/v1/private/product/option/{optionId}` | `deleteOption` (line 180) | PRODUCT_ATTRIBUTE, PRODUCT_OPTION, PRODUCT_OPTION_DESC |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, ProductOptionRepository, ProductAttributeService +3 |
| PUT | `/api/v1/private/product/option/{optionId}` | `updateOption` (line 167) | PRODUCT_OPTION, PRODUCT_OPTION_DESC | LANGUAGE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, PersistableProductOptionMapper, ReadableProductOptionMapper +5 |
| GET | `/api/v1/private/product/options` | `options` (line 224) |  | PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, ReadableProductOptionMapper, PageableProductOptionRepository |
| GET | `/api/v1/private/product/options/values` | `optionsValues` (line 239) |  | PRODUCT_OPTION_VALUE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ReadableProductOptionValueMapper, PageableProductOptionValueRepository +5 |
| POST | `/api/v1/private/product/{id}/attribute` | `createAttribute` (line 297) | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | LANGUAGE, PRODUCT, PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, PersistableProductAttributeMapper, ReadableProductAttributeMapper +20 |
| DELETE | `/api/v1/private/product/{id}/attribute/{attributeId}` | `deleteAttribute` (line 359) | PRODUCT_ATTRIBUTE |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, ProductAttributeRepository, SalesManagerEntityServiceImpl |
| GET | `/api/v1/private/product/{id}/attribute/{attributeId}` | `getAttribute` (line 280) |  | PRODUCT_ATTRIBUTE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, ReadableProductAttributeMapper, ProductAttributeRepository +7 |
| PUT | `/api/v1/private/product/{id}/attribute/{attributeId}` | `updateAttribute` (line 343) | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | LANGUAGE, PRODUCT, PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, PersistableProductAttributeMapper, ReadableProductAttributeMapper +20 |
| GET | `/api/v1/private/product/{id}/attributes` | `attributes` (line 263) |  | PRODUCT, PRODUCT_ATTRIBUTE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, ReadableProductAttributeMapper, ProductService +9 |
| POST | `/api/v1/private/product/{id}/attributes` | `createAttributes` (line 327) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, PersistableProductAttributeMapper, ProductAttributeService, SalesManagerEntityServiceImpl, ProductService +9 |

## ProductGroupApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java` — Used for product grouping such as featured items
product groups (featured lists): create, update, add, remove products.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/product/groups` | `list` (line 94) |  |  |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, ProductRelationshipRepository, ProductRelationshipRepositoryImpl |
| POST | `/api/v1/private/products/group` | `creteGroup` (line 57) | PRODUCT_RELATIONSHIP |  |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, SalesManagerEntityServiceImpl |
| PATCH | `/api/v1/private/products/group/{code}` | `updateGroup` (line 75) | PRODUCT_RELATIONSHIP |  |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, ProductRelationshipRepository, ProductRelationshipRepositoryImpl +1 |
| DELETE | `/api/v1/private/products/{productId}/group/{code}` | `removeProductFromGroup` (line 197) | PRODUCT_RELATIONSHIP | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl +18 |
| POST | `/api/v1/private/products/{productId}/group/{code}` | `addProductToGroup` (line 155) | PRODUCT_RELATIONSHIP | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl +18 |
| DELETE | `/api/v1/products/group/{code}` | `deleteGroup` (line 238) | PRODUCT_RELATIONSHIP |  |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, ProductRelationshipRepository, ProductRelationshipRepositoryImpl +1 |
| GET | `/api/v1/products/group/{code}` | `getProductItemsByGroup` (line 124) |  | PRODUCT |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, ProductRelationshipRepository, ProductRelationshipRepositoryImpl +17 |

## ProductImageApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java`
upload, update, delete and list product images.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| DELETE | `/api/v1/private/product/image/{id}` | `deleteImage` (line 149) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION |  |  | ProductImageService, ProductImageServiceImpl, SalesManagerEntityServiceImpl, ProductImageRepository |
| POST | `/api/v1/private/product/{id}/image` | `uploadImage` (line 82) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | PRODUCT | ApplicationEventPublisher | ProductService, SalesManagerEntityServiceImpl, ProductImageService, ProductImageServiceImpl, ProductFileManagerImpl, CoreConfiguration +2 |
| DELETE | `/api/v1/private/product/{id}/image/{imageId}` | `deleteImage` (line 173) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION |  |  | ProductImageService, ProductImageServiceImpl, SalesManagerEntityServiceImpl, ProductImageRepository |
| PATCH | `/api/v1/private/product/{id}/image/{imageId}` | `imageDetails` (line 266) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ProductImageService, ProductImageServiceImpl, ProductImageRepository |
| GET | `/api/v1/product/{productId}/images` | `images` (line 206) |  | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ReadableProductImageMapper, ImageFilePath, AbstractimageFilePath, CloudFilePathUtils +2 |

## ProductInventoryApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java`
product inventory (availability) records per product or SKU.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/product/inventory` | `getByProductId` (line 103) |  | PRODUCT_AVAILABILITY |  | ProductInventoryFacade, ProductInventoryFacadeImpl, ProductAvailabilityService, ProductAvailabilityServiceImpl, ReadableInventoryMapper, ReadableEntityUtil +17 |
| POST | `/api/v1/private/product/{productId}/inventory` | `create` (line 46) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | PRODUCT_VARIANT |  | ProductInventoryFacade, ProductInventoryFacadeImpl, ReadableInventoryMapper, PersistableInventoryMapper, ProductAvailabilityService, ProductAvailabilityServiceImpl +25 |
| DELETE | `/api/v1/private/product/{productId}/inventory/{id}` | `delete` (line 74) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION |  |  | ProductInventoryFacade, ProductInventoryFacadeImpl, ProductAvailabilityService, ProductAvailabilityServiceImpl, SalesManagerEntityServiceImpl, ProductAvailabilityRepository |
| PUT | `/api/v1/private/product/{productId}/inventory/{id}` | `update` (line 57) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | PRODUCT, PRODUCT_VARIANT |  | ProductInventoryFacade, ProductInventoryFacadeImpl, PersistableInventoryMapper, ProductService, ProductServiceImpl, ProductVariantService +12 |
| GET | `/api/v1/private/product/{sku}/inventory` | `getBySku` (line 88) |  | PRODUCT, PRODUCT_AVAILABILITY |  | ProductInventoryFacade, ProductInventoryFacadeImpl, ProductAvailabilityService, ProductAvailabilityServiceImpl, ProductService, ProductServiceImpl +21 |

## ProductManufacturerApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java` — Manufacturer management Collection, Manufacturer ...
manufacturer CRUD and lists by store or category.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/category/{id}/manufacturer` | `list` (line 216) |  | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT |  | ManufacturerFacade, ManufacturerFacadeImpl, CategoryService, CategoryServiceImpl, ManufacturerService, ManufacturerServiceImpl +4 |
| GET | `/api/v1/manufacturer/{id}` | `get` (line 93) |  | MANUFACTURER |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, ReadableManufacturerPopulator, ManufacturerRepository |
| GET | `/api/v1/manufacturers` | `list` (line 141) |  | MANUFACTURER |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, ReadableManufacturerPopulator, ManufacturerRepository +1 |
| POST | `/api/v1/private/manufacturer` | `create` (line 69) | MANUFACTURER, MANUFACTURER_DESCRIPTION | LANGUAGE |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, PersistableManufacturerPopulator, ManufacturerRepository +4 |
| GET | `/api/v1/private/manufacturer/unique` | `exists` (line 157) |  | MANUFACTURER |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, ManufacturerRepository |
| DELETE | `/api/v1/private/manufacturer/{id}` | `delete` (line 190) | MANUFACTURER, MANUFACTURER_DESCRIPTION |  |  | ManufacturerService, ManufacturerServiceImpl, ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerRepository, SalesManagerEntityServiceImpl |
| PUT | `/api/v1/private/manufacturer/{id}` | `update` (line 169) | MANUFACTURER, MANUFACTURER_DESCRIPTION | LANGUAGE |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, PersistableManufacturerPopulator, ManufacturerRepository +4 |
| GET | `/api/v1/private/manufacturers` | `listByStore` (line 122) |  | MANUFACTURER |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, ReadableManufacturerPopulator, PageableManufacturerRepository |

## ProductPriceApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java` — Use inventory
prices per product inventory record.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/product/{sku}/inventory/{inventoryId}/price` | `list` (line 135) |  | PRODUCT_PRICE |  | ProductPriceFacade, ProductPriceFacadeImpl, ProductPriceService, ProductPriceServiceImpl, ProductPriceRepository, ReadableProductPricePopulator +3 |
| POST | `/api/v1/private/product/{sku}/inventory/{inventoryId}/price` | `save` (line 52) | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | PRODUCT, PRODUCT_AVAILABILITY |  | ProductPriceFacade, ProductPriceFacadeImpl, PersistableProductPriceMapper, NumberUtils, ProductPriceService, ProductPriceServiceImpl +10 |
| PUT | `/api/v1/private/product/{sku}/inventory/{inventoryId}/price/{priceId}` | `edit` (line 92) | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | PRODUCT, PRODUCT_AVAILABILITY |  | ProductPriceFacade, ProductPriceFacadeImpl, PersistableProductPriceMapper, NumberUtils, ProductPriceService, ProductPriceServiceImpl +10 |
| POST | `/api/v1/private/product/{sku}/price` | `save` (line 73) | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | PRODUCT, PRODUCT_AVAILABILITY |  | ProductPriceFacade, ProductPriceFacadeImpl, PersistableProductPriceMapper, NumberUtils, ProductPriceService, ProductPriceServiceImpl +10 |
| DELETE | `/api/v1/private/product/{sku}/price/{priceId}` | `delete` (line 167) | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION |  |  | ProductPriceFacade, ProductPriceFacadeImpl, ProductPriceService, ProductPriceServiceImpl, ProductPriceRepository, SalesManagerEntityServiceImpl |
| GET | `/api/v1/private/product/{sku}/price/{priceId}` | `get` (line 115) |  | PRODUCT_PRICE |  | ProductPriceFacade, ProductPriceFacadeImpl, ProductPriceService, ProductPriceServiceImpl, ProductPriceRepository, ReadableProductPricePopulator +3 |
| GET | `/api/v1/private/product/{sku}/prices` | `list` (line 152) |  | PRODUCT_PRICE |  | ProductPriceFacade, ProductPriceFacadeImpl, ProductPriceService, ProductPriceServiceImpl, ProductPriceRepository, ReadableProductPricePopulator +3 |

## ProductPropertySetApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java`
product option sets per product type.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/product/property/set` | `list` (line 127) |  | PRODUCT_OPTION_SET, PRODUCT_TYPE |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductTypeFacade, ProductTypeFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl +6 |
| POST | `/api/v1/private/product/property/set` | `create` (line 47) | PRODUCT_OPTION_SET | PRODUCT_OPTION, PRODUCT_OPTION_VALUE, PRODUCT_TYPE |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, PersistableProductOptionSetMapper, ProductOptionSetService, SalesManagerEntityServiceImpl, ProductOptionSetServiceImpl +10 |
| GET | `/api/v1/private/product/property/set/unique` | `exists` (line 60) |  | PRODUCT_OPTION_SET |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl, ProductOptionSetRepository |
| DELETE | `/api/v1/private/product/property/set/{id}` | `delete` (line 106) | PRODUCT_OPTION_SET |  |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl, SalesManagerEntityServiceImpl, ProductOptionSetRepository |
| GET | `/api/v1/private/product/property/set/{id}` | `get` (line 75) |  | PRODUCT_OPTION_SET |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl, ReadableProductOptionSetMapper, ProductOptionSetRepository +1 |
| PUT | `/api/v1/private/product/property/set/{id}` | `update` (line 90) | PRODUCT_OPTION_SET | PRODUCT_OPTION, PRODUCT_OPTION_VALUE, PRODUCT_TYPE |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl, PersistableProductOptionSetMapper, SalesManagerEntityServiceImpl +10 |

## ProductRelationshipApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductRelationshipApi.java`
lists products related to a product.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/product/{id}/related` | `getAll` (line 41) |  | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ReadableProductPopulator +15 |

## ProductReviewApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java`
product reviews: list, create, update, delete.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/products/{id}/reviews` | `create` (line 48) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION | CUSTOMER, LANGUAGE, PRODUCT | ApplicationEventPublisher | ProductReviewService, ProductReviewServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl, ProductReviewRepository, PersistableProductReviewPopulator +12 |
| DELETE | `/api/v1/private/products/{id}/reviews/{reviewid}` | `delete` (line 197) | PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION |  |  | ProductReviewService, SalesManagerEntityServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl |
| PUT | `/api/v1/private/products/{id}/reviews/{reviewid}` | `update` (line 141) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION | CUSTOMER, LANGUAGE, PRODUCT | ApplicationEventPublisher | ProductReviewService, SalesManagerEntityServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl, PersistableProductReviewPopulator, ProductReviewServiceImpl +11 |
| GET | `/api/v1/product/{id}/reviews` | `getAll` (line 103) |  | PRODUCT, PRODUCT_REVIEW |  | ProductService, SalesManagerEntityServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl, ProductReviewService, ProductReviewServiceImpl +4 |

## ProductTypeApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java` — API to create, read, update and delete a Product API to create Manufacturer
product type CRUD.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/product/type` | `create` (line 86) | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION |  |  | ProductTypeFacade, ProductTypeFacadeImpl, PersistableProductTypeMapper, ProductTypeService, ProductTypeServiceImpl, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/product/type/unique` | `exists` (line 74) |  | PRODUCT_TYPE |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, ProductTypeRepository |
| DELETE | `/api/v1/private/product/type/{id}` | `delete` (line 111) | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION |  |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, SalesManagerEntityServiceImpl, ProductTypeRepository |
| GET | `/api/v1/private/product/type/{id}` | `get` (line 63) |  | PRODUCT_TYPE |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, ReadableProductTypeMapper, ProductTypeRepository |
| PUT | `/api/v1/private/product/type/{id}` | `update` (line 100) | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | LANGUAGE |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, PersistableProductTypeMapper, ProductTypeRepository +4 |
| GET | `/api/v1/private/product/types` | `list` (line 51) |  | PRODUCT_TYPE |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, ReadableProductTypeMapper, PageableProductTypeRepository |

## ProductVariantApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java` — Api to manage productVariant Product variant allows to specify product size, sku and options related to this product variant
v2 product variants (SKU-level) CRUD.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v2/private/product/{id}/variant/{sku}/unique` | `exists` (line 114) |  | LANGUAGE, PRODUCT, PRODUCT_VARIANT, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantFacade, ProductVariantFacadeImpl, LanguageService, LanguageServiceImpl +29 |
| DELETE | `/api/v2/private/product/{id}/variant/{variantId}` | `delete` (line 168) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT |  |  | ProductVariantFacade, ProductVariantFacadeImpl, ProductVariantService, ProductVariantServiceImpl, SalesManagerEntityServiceImpl, ProductVariantRepository |
| GET | `/api/v2/private/product/{id}/variant/{variantId}` | `get` (line 138) |  | PRODUCT_VARIANT |  | ProductVariantFacade, ProductVariantFacadeImpl, ReadableProductVariantMapper, ProductVariantService, ProductVariantServiceImpl, ProductVariantRepository +10 |
| PUT | `/api/v2/private/product/{id}/variant/{variantId}` | `update` (line 96) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT | LANGUAGE, PRODUCT, PRODUCT_VARIATION, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantFacade, ProductVariantFacadeImpl, LanguageService, LanguageServiceImpl +22 |
| GET | `/api/v2/private/product/{id}/variants` | `list` (line 155) |  | PRODUCT, PRODUCT_VARIANT |  | ProductVariantFacade, ProductVariantFacadeImpl, ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ProductVariantService +18 |
| POST | `/api/v2/private/product/{productId}/variant` | `create` (line 72) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT | LANGUAGE, PRODUCT_VARIATION, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantFacade, ProductVariantFacadeImpl, LanguageService, LanguageServiceImpl +21 |

## ProductVariantGroupApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java`
v2 variant groups and their images.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v2/private/product/productVariantGroup` | `create` (line 57) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +20 |
| DELETE | `/api/v2/private/product/productVariantGroup/{id}` | `delete` (line 118) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| GET | `/api/v2/private/product/productVariantGroup/{id}` | `get` (line 98) |  | LANGUAGE, PRODUCT_VARIANT_GROUP, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +20 |
| PUT | `/api/v2/private/product/productVariantGroup/{id}` | `update` (line 79) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +20 |
| POST | `/api/v2/private/product/productVariantGroup/{id}/image` | `addImage` (line 158) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| DELETE | `/api/v2/private/product/productVariantGroup/{id}/image/{imageId}` | `removeImage` (line 183) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +16 |
| GET | `/api/v2/private/product/{id}/productVariantGroup` | `list` (line 136) |  | LANGUAGE, PRODUCT_VARIANT_GROUP, USERS | Cache | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +21 |

## ProductVariationApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java` — API to manage product variant The flow is the following - create a product definition - create a product variant
v2 variations (option/value pairs) and variant price calculation.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v2/category/{id}/variations` | `categoryVariantList` (line 162) |  | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT_ATTRIBUTE |  | CategoryFacade, CategoryFacadeImpl, CategoryService, CategoryServiceImpl, ProductAttributeService, ProductAttributeServiceImpl +3 |
| POST | `/api/v2/private/product/variation` | `create` (line 186) | PRODUCT_VARIATION | PRODUCT_OPTION, PRODUCT_OPTION_VALUE |  | ProductVariationFacade, ProductVariationFacadeImpl, PersistableProductVariationMapper, ProductVariationService, ProductVariationServiceImpl, SalesManagerEntityServiceImpl +7 |
| GET | `/api/v2/private/product/variation/unique` | `exists` (line 206) |  | PRODUCT_VARIATION |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, ProductVariationRepository |
| DELETE | `/api/v2/private/product/variation/{variationId}` | `delete` (line 253) | PRODUCT_VARIATION |  |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, SalesManagerEntityServiceImpl, ProductVariationRepository |
| GET | `/api/v2/private/product/variation/{variationId}` | `get` (line 222) |  | PRODUCT_VARIATION |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, ReadableProductVariationMapper, ProductVariationRepository |
| PUT | `/api/v2/private/product/variation/{variationId}` | `update` (line 237) | PRODUCT_VARIATION | PRODUCT_OPTION, PRODUCT_OPTION_VALUE |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, PersistableProductVariationMapper, SalesManagerEntityServiceImpl +7 |
| GET | `/api/v2/private/product/variations` | `list` (line 268) |  | PRODUCT_VARIATION |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, PageableProductVariationRepository, ReadableProductVariationMapper |
| POST | `/api/v2/product/{id}/variation` | `calculateVariant` (line 103) |  | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, PricingService, PricingServiceImpl, ReadableFinalPricePopulator, ProductPriceUtils +1 |

## PublicConfigsApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/PublicConfigsApi.java`
public store configuration for storefronts.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/config` | `getConfig` (line 37) |  | MERCHANT_CONFIGURATION |  | MerchantConfigurationFacade, MerchantConfigurationFacadeImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl, MerchantConfigurationRepository |

## ReferencesApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java` — Get system Language, Country and Currency objects
countries, zones, languages, currencies and measure units.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/country` | `getCountry` (line 74) |  | COUNTRY, MERCHANT_STORE |  | StoreFacade, StoreFacadeImpl, CountryFacade, CountryFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl +5 |
| GET | `/api/v1/currency` | `getCurrency` (line 92) |  | CURRENCY |  | CurrencyFacade, CurrencyService, SalesManagerEntityServiceImpl |
| GET | `/api/v1/languages` | `getLanguages` (line 62) |  | LANGUAGE | Cache | LanguageFacade, LanguageService, CacheUtils, SalesManagerEntityServiceImpl |
| GET | `/api/v1/measures` | `measures` (line 97) |  |  |  |  |
| GET | `/api/v1/zones` | `getZones` (line 80) |  | MERCHANT_STORE, ZONE | Cache | StoreFacade, StoreFacadeImpl, ZoneFacade, ZoneFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl +6 |

## ResetCustomerPasswordApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java`
customer password reset request, token check and new password.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/customer/password/reset/request` | `passwordResetRequest` (line 55) | CUSTOMER, CUSTOMER_ATTRIBUTE | MERCHANT_CONFIGURATION | AmazonSimpleEmailService, ApplicationContext, Configuration +1 | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, DateUtil, FilePathUtils +21 |
| POST | `/api/v1/customer/{store}/password/{token}` | `changePassword` (line 105) | CUSTOMER, CUSTOMER_ATTRIBUTE |  | PasswordEncoder | CustomerFacade, CustomerFacadeImpl, CustomerService, SalesManagerEntityServiceImpl, CustomerServiceImpl, DateUtil +1 |
| GET | `/api/v1/customer/{store}/reset/{token}` | `passwordResetVerify` (line 75) |  | CUSTOMER |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, DateUtil, CustomerRepository |

## ResetUserPasswordApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java`
admin user password reset request, token check and new password.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/user/password/reset/request` | `passwordResetRequest` (line 57) | USERS | MERCHANT_CONFIGURATION | AmazonSimpleEmailService, ApplicationContext, Configuration +1 | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, DateUtil, FilePathUtils +20 |
| POST | `/api/v1/user/{store}/password/{token}` | `changePassword` (line 109) | USERS |  | PasswordEncoder | UserFacade, UserFacadeImpl, UserService, SalesManagerEntityServiceImpl, UserServiceImpl, DateUtil +1 |
| GET | `/api/v1/user/{store}/reset/{token}` | `passwordResetVerify` (line 80) |  | USERS |  | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, DateUtil, UserRepository |

## RestErrorHandler
`sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java`
maps exceptions to JSON error responses with HTTP status.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| ANY | `/` | `handleServiceException` (line 24) |  |  |  |  |
| ANY | `/` | `handleServiceException` (line 43) |  |  |  | ServiceRuntimeException |
| ANY | `/` | `handleServiceException` (line 57) |  |  |  | ConversionRuntimeException |
| ANY | `/` | `handleServiceException` (line 67) |  |  |  | ResourceNotFoundException |
| ANY | `/` | `handleServiceException` (line 78) |  |  |  | UnauthorizedException |
| ANY | `/` | `handleRestApiException` (line 89) |  |  |  | RestApiException |

## SearchApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/search/SearchApi.java` — Api for searching shopizer catalog based on search term when filtering products based on product attribute is required, see /api/v1/product
product search and autocomplete.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/search` | `search` (line 47) |  |  | SearchModule | SearchFacade, SearchFacadeImpl, SearchService, SearchServiceImpl, CoreConfiguration |
| POST | `/api/v1/search/autocomplete` | `autocomplete` (line 62) |  |  | SearchModule | SearchFacade, SearchFacadeImpl, SearchService, SearchServiceImpl, CoreConfiguration |

## SearchToolsApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/SearchToolsApi.java` — Searching and indexing products
triggers search re-indexing; method misnamed `contact`.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/system/search/index` | `contact` (line 51) |  | LANGUAGE, PRODUCT, USERS | Cache, SearchModule | UserFacade, UserFacadeImpl, SearchFacade, SearchFacadeImpl, LanguageService, LanguageServiceImpl +20 |

## SecurityApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java` — Api for managing security
lists security groups and permissions.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/sec/private/groups` | `groups` (line 105) |  | SM_GROUP |  | GroupService, SalesManagerEntityServiceImpl |
| GET | `/api/v1/sec/private/permissions` | `permissions` (line 87) |  | PERMISSION |  | PermissionService, SalesManagerEntityServiceImpl |
| GET | `/api/v1/sec/private/{group}/permissions` | `listPermissions` (line 54) |  | SM_GROUP |  | GroupService, GroupServiceImpl, GroupRepository |

## ShippingConfigurationApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java`
shipping modules, origin address and package definitions.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/modules/shipping` | `shippingModules` (line 174) |  | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION | Cache | ShippingService, ShippingServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +6 |
| POST | `/api/v1/private/modules/shipping` | `configure` (line 246) | MERCHANT_CONFIGURATION | MODULE_CONFIGURATION | Cache | ShippingService, ShippingServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +18 |
| GET | `/api/v1/private/modules/shipping/{code}` | `shippingModule` (line 203) |  | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION | Cache | ShippingService, ShippingServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, CacheUtils, ModuleConfigurationRepository +6 |
| GET | `/api/v1/private/shipping/origin` | `shippingOrigin` (line 66) |  | MERCHANT_STORE, SHIPING_ORIGIN, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, ShippingOriginService +12 |
| POST | `/api/v1/private/shipping/origin` | `saveShippingOrigin` (line 80) | SHIPING_ORIGIN | COUNTRY, MERCHANT_STORE, USERS, ZONE |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, ShippingOriginService +19 |
| POST | `/api/v1/private/shipping/package` | `createPackage` (line 123) | MERCHANT_CONFIGURATION | MERCHANT_STORE, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +16 |
| DELETE | `/api/v1/private/shipping/package/{code}` | `deletePackage` (line 153) | MERCHANT_CONFIGURATION | MERCHANT_STORE, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +16 |
| GET | `/api/v1/private/shipping/package/{code}` | `getPackage` (line 108) |  | MERCHANT_CONFIGURATION, MERCHANT_STORE, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +14 |
| PUT | `/api/v1/private/shipping/package/{code}` | `updatePackage` (line 138) | MERCHANT_CONFIGURATION | MERCHANT_STORE, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +16 |
| GET | `/api/v1/private/shipping/packages` | `listPackages` (line 94) |  | MERCHANT_CONFIGURATION, MERCHANT_STORE, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +14 |

## ShippingExpeditionApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java`
shipping expedition settings and ship-to countries.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/shipping/expedition` | `expedition` (line 49) |  | MERCHANT_CONFIGURATION, MERCHANT_STORE, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, ShippingService +14 |
| POST | `/api/v1/private/shipping/expedition` | `saveExpedition` (line 74) | MERCHANT_CONFIGURATION | MERCHANT_STORE, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, ShippingService +16 |
| GET | `/api/v1/shipping/country` | `getCountry` (line 65) |  | COUNTRY, MERCHANT_CONFIGURATION | Cache | ShippingFacade, ShippingFacadeImpl, ShippingService, ShippingServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +6 |

## ShopErrorController
`sm-shop/src/main/java/com/salesmanager/shop/store/controller/error/ShopErrorController.java`
catch-all handler for `/error`.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/error` | `handleCatchAllException` (line 78) |  |  |  |  |

## ShoppingCartApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java`
create, read, modify carts, promo codes, remove items.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/auth/customer/cart` | `getByCustomer` (line 251) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | CUSTOMER, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT | ThreadLocal | CustomerFacade, CustomerFacadeImpl, ShoppingCartFacade, ShoppingCartFacadeImpl, CustomerService, CustomerServiceImpl +29 |
| GET | `/api/v1/auth/customer/{id}/cart` | `getByCustomer` (line 218) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | CUSTOMER, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT | ThreadLocal | CustomerService, CustomerServiceImpl, CustomerFacade, CustomerFacadeImpl, ShoppingCartFacade, ShoppingCartFacadeImpl +29 |
| POST | `/api/v1/cart` | `addToCart` (line 75) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT | ThreadLocal | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ShoppingCartCalculationService, ShoppingCartCalculationServiceImpl +24 |
| GET | `/api/v1/cart/{code}` | `getByCode` (line 175) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT |  | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ReadableShoppingCartMapper, ShoppingCartRepository +27 |
| PUT | `/api/v1/cart/{code}` | `modifyCart` (line 87) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT | ThreadLocal | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ShoppingCartCalculationService, ShoppingCartCalculationServiceImpl +25 |
| POST | `/api/v1/cart/{code}/multi` | `modifyCart` (line 149) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT | ThreadLocal | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ShoppingCartCalculationService, ShoppingCartCalculationServiceImpl +25 |
| DELETE | `/api/v1/cart/{code}/product/{sku}` | `deleteCartItem` (line 286) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | PRODUCT_ATTRIBUTE, PRODUCT_VARIANT | ThreadLocal | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ShoppingCartItemRepository, ShoppingCartAttributeRepository +23 |
| POST | `/api/v1/cart/{code}/promo/{promo}` | `modifyCart` (line 118) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT |  | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, SalesManagerEntityServiceImpl, ReadableShoppingCartMapper +27 |
| POST | `/api/v1/customers/{id}/cart` | `addToCart` (line 204) |  |  |  |  |

## StoreContactRESTController
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java` — Rest services for sending contact
legacy public store info and contact endpoint.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/services/public/{store}` | `store` (line 61) |  | LANGUAGE, MERCHANT_STORE | Cache | MerchantStoreService, MerchantStoreServiceImpl, LanguageService, MerchantRepository, CacheUtils, SalesManagerEntityServiceImpl |
| POST | `/services/public/{store}/contact` | `contact` (line 107) |  | LANGUAGE, MERCHANT_CONFIGURATION, MERCHANT_STORE | AmazonSimpleEmailService, ApplicationContext, Cache +2 | MerchantStoreService, MerchantStoreServiceImpl, LanguageService, LocaleUtils, EmailTemplatesUtils, MerchantRepository +19 |

## SystemRESTController
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java` — Rest services for the system configuration
legacy admin endpoints for integration modules and opt-ins.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/services/private/system/module` | `createOrUpdateModule` (line 58) | MODULE_CONFIGURATION |  |  | ModuleConfigurationService, ModuleConfigurationServiceImpl, IntegrationModulesLoader, SalesManagerEntityServiceImpl, ModuleConfigurationRepository |
| POST | `/services/private/system/optin` | `createOptin` (line 87) |  |  |  |  |
| DELETE | `/services/private/system/optin/{code}` | `deleteOptin` (line 110) |  |  |  |  |
| POST | `/services/private/system/optin/{code}/customer` | `createOptinCustomer` (line 133) |  |  |  |  |

## TaxClassApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java` — Tax class management
tax class CRUD.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/tax/class` | `list` (line 91) |  | TAX_CLASS |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, TaxClassRepository, ReadableTaxClassMapper |
| POST | `/api/v1/private/tax/class` | `create` (line 57) | TAX_CLASS |  |  | TaxFacade, TaxFacadeImpl, PersistableTaxClassMapper, TaxClassService, TaxClassServiceImpl, SalesManagerEntityServiceImpl +1 |
| GET | `/api/v1/private/tax/class/unique` | `exists` (line 67) |  | TAX_CLASS |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, TaxClassRepository |
| GET | `/api/v1/private/tax/class/{code}` | `get` (line 103) |  | TAX_CLASS |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, ReadableTaxClassMapper, TaxClassRepository |
| DELETE | `/api/v1/private/tax/class/{id}` | `delete` (line 112) | TAX_CLASS |  |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, TaxClassRepository, SalesManagerEntityServiceImpl |
| PUT | `/api/v1/private/tax/class/{id}` | `update` (line 80) | TAX_CLASS |  |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, PersistableTaxClassMapper, TaxClassRepository +1 |

## TaxRatesApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java` — Tax class management
tax rate CRUD.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/tax/rate` | `create` (line 57) | TAX_RATE, TAX_RATE_DESCRIPTION | COUNTRY, TAX_CLASS, ZONE |  | TaxFacade, TaxFacadeImpl, TaxRateService, TaxRateServiceImpl, PersistableTaxRateMapper, TaxRateRepository +12 |
| GET | `/api/v1/private/tax/rate/unique` | `exists` (line 67) |  | TAX_RATE |  | TaxFacade, TaxFacadeImpl, TaxRateService, TaxRateServiceImpl, TaxRateRepository |
| DELETE | `/api/v1/private/tax/rate/{id}` | `delete` (line 112) | TAX_RATE, TAX_RATE_DESCRIPTION |  |  | TaxFacade, TaxFacadeImpl, TaxRateService, TaxRateServiceImpl, TaxRateRepository |
| GET | `/api/v1/private/tax/rate/{id}` | `get` (line 103) |  | TAX_RATE |  | TaxFacade, TaxFacadeImpl, ReadableTaxRateMapper, TaxRateService, TaxRateServiceImpl, TaxRateRepository |
| PUT | `/api/v1/private/tax/rate/{id}` | `update` (line 80) | TAX_RATE, TAX_RATE_DESCRIPTION | COUNTRY, LANGUAGE, TAX_CLASS, ZONE |  | TaxFacade, TaxFacadeImpl, PersistableTaxRateMapper, TaxRateService, TaxRateServiceImpl, CountryService +13 |
| GET | `/api/v1/private/tax/rates` | `list` (line 91) |  | TAX_RATE |  | TaxFacade, TaxFacadeImpl, TaxRateService, TaxRateServiceImpl, ReadableTaxRateMapper, TaxRateRepository |

## UserApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java` — Api for managing admin users
admin user CRUD, enable/disable, password change, profile.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/user` | `create` (line 106) | USERS | LANGUAGE, MERCHANT_STORE, PERMISSION, SM_GROUP | Cache, PasswordEncoder | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +18 |
| GET | `/api/v1/private/user/profile` | `getAuthUser` (line 270) |  | USERS |  | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, ReadableUserPopulator, UserRepository +3 |
| POST | `/api/v1/private/user/unique` | `exists` (line 245) |  | USERS |  | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, ReadableUserPopulator, UserRepository +3 |
| DELETE | `/api/v1/private/user/{id}` | `delete` (line 222) | USERS | LANGUAGE, MERCHANT_STORE | Cache | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +10 |
| PUT | `/api/v1/private/user/{id}` | `update` (line 134) | USERS | LANGUAGE, MERCHANT_STORE, PERMISSION, SM_GROUP | Cache, PasswordEncoder | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, LanguageService, LanguageServiceImpl +16 |
| PATCH | `/api/v1/private/user/{id}/enabled` | `updateEnabled` (line 202) | USERS | LANGUAGE, MERCHANT_STORE | Cache | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +10 |
| PATCH | `/api/v1/private/user/{id}/password` | `password` (line 154) | USERS |  | PasswordEncoder | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, SecurityFacade, SecurityFacadeImpl +2 |
| GET | `/api/v1/private/users` | `list` (line 166) |  | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS | Cache | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +12 |
| GET | `/api/v1/private/users/{id}` | `get` (line 77) |  | LANGUAGE, PERMISSION, USERS | Cache | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +8 |

## Other entry points (messages, schedules, startup)
| kind | detail | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| event | value=ApplicationReadyEvent.class | `ShopApplicationConfiguration.applicationReadyCode` (sm-shop/src/main/java/com/salesmanager/shop/application/config/ShopApplicationConfiguration.java) |  |  |  |  |
| main |  | `ShopApplication.main` (sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java) |  |  |  |  |
