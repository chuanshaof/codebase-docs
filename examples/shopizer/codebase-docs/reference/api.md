# API reference (every detail)
Read in order: [0-overview](../0-overview.md) > [1-architecture](../1-architecture.md) > [2-data-model](../2-data-model.md) > [3-flows](../3-flows.md) > [4-risks](../4-risks.md) | Look up: [5-api](../5-api.md) · [6-integrations](../6-integrations.md) | Readable summary of this page: one folder up.

313 HTTP endpoints in 56 controllers. "Reaches" = tables and external systems found by following calls up to 6 levels from the handler (static analysis: interface calls may miss some).

## Controllers
| controller | base path | endpoints | purpose |
|---|---|---|---|
| [AuthenticateCustomerApi](#authenticatecustomerapi) | `/api/v1` | 4 | customer registration, login, token refresh and password change. |
| [AuthenticateUserApi](#authenticateuserapi) | `/api/v1` | 2 | admin user login and JWT token refresh. |
| [CacheApi](#cacheapi) | `/api/v1/auth/cache/store` | 1 | clears one cache key or all cache entries of a store. |
| [CatalogApi](#catalogapi) | `/api/v1/private` | 9 | admin management of catalogs and their category entries. |
| [CategoryApi](#categoryapi) | `/api/v1` | 10 | public category reads; admin create, update, move, hide and delete. |
| [ConfigurationsApi](#configurationsapi) | `/api/v1/private/configurations` | 3 | payment and shipping configuration endpoints that currently return null. |
| [ContactApi](#contactapi) | `/api/v1/contact` | 1 | sends the store contact form by email. |
| [ContentAdministrationApi](#contentadministrationapi) | `/api/v1` | 6 | admin file browser to list, upload, rename and remove content images. |
| [ContentApi](#contentapi) | `/api/v1` | 24 | CMS pages, boxes and files; public reads and admin writes. |
| [CustomerApi](#customerapi) | `/api/v1` | 10 | admin customer management plus the logged-in customer's profile and address. |
| [CustomerNewsletterApi](#customernewsletterapi) | `/api/v1/newsletter` | 3 | newsletter opt-in; update and delete throw unsupported. |
| [CustomerReviewApi](#customerreviewapi) | `/api/v1` | 4 | reviews written about customers. |
| [DefaultController](#defaultcontroller) | `/` | 1 | root endpoint returning application version and build timestamp. |
| [FilesController](#filescontroller) | `/` | 2 | serves static store files and admin digital product downloads. |
| [ImagesController](#imagescontroller) | `/static` | 4 | serves store and product images, or a placeholder when missing. |
| [MarketPlaceApi](#marketplaceapi) | `/api/v1` | 3 | marketplace metadata; store signup endpoints are unfinished. |
| [MerchantStoreApi](#merchantstoreapi) | `/api/v1` | 15 | store management, marketing, logo, child stores and languages. |
| [OptinApi](#optinapi) | `/api/v1/private/optin` | 1 | admin creation of opt-in campaigns. |
| [OrderApi](#orderapi) | `/api/v1` | 9 | checkout, customer and admin order lists, order status and customer updates. |
| [OrderPaymentApi](#orderpaymentapi) | `/api/v1` | 8 | payment init, transactions, capturable orders; capture, authorize, refund are stubs. |
| [OrderShippingApi](#ordershippingapi) | `/api/v1` | 2 | shipping quotes and summaries for a cart. |
| [OrderStatusHistoryApi](#orderstatushistoryapi) | `/api/v1/private/orders` | 2 | reads and adds order status history. |
| [OrderTotalApi](#ordertotalapi) | `/api/v1` | 2 | computes cart totals with shipping and tax. |
| [PaymentApi](#paymentapi) | `/api/v1/private/modules/payment` | 3 | lists and configures payment modules per store. |
| [ProductApi](#productapi) | `/api/v1` | 10 | v1 product create, update, delete, listing and category links. |
| [ProductApiV2](#productapiv2) | `/api/v2` | 10 | v2 product definitions with variants and inventory. |
| [ProductAttributeOptionApi](#productattributeoptionapi) | `/api/v1/private/product` | 20 | product options, option values and product attributes. |
| [ProductGroupApi](#productgroupapi) | `/api/v1` | 7 | named product groups built on product relationships. |
| [ProductImageApi](#productimageapi) | `/api/v1` | 5 | upload, list, update and delete product images. |
| [ProductInventoryApi](#productinventoryapi) | `/api/v1/private/product` | 5 | inventory records of a product or sku. |
| [ProductManufacturerApi](#productmanufacturerapi) | `/api/v1` | 8 | manufacturer management and lists by store or category. |
| [ProductPriceApi](#productpriceapi) | `/api/v1/private/product` | 7 | prices attached to inventory records. |
| [ProductPropertySetApi](#productpropertysetapi) | `/api/v1/private/product/property/set` | 6 | option sets tied to product types. |
| [ProductRelationshipApi](#productrelationshipapi) | `/api/v1/product` | 1 | related products of a product. |
| [ProductReviewApi](#productreviewapi) | `/api/v1` | 4 | product reviews. |
| [ProductTypeApi](#producttypeapi) | `/api/v1/private/product` | 6 | product types. |
| [ProductVariantApi](#productvariantapi) | `/api/v2/private/product` | 6 | sellable variants of a product. |
| [ProductVariantGroupApi](#productvariantgroupapi) | `/api/v2/private/product` | 7 | variant groups and their shared images. |
| [ProductVariationApi](#productvariationapi) | `/api/v2` | 8 | variations (option/value pairs) and variant price calculation. |
| [PublicConfigsApi](#publicconfigsapi) | `/api/v1/config` | 1 | public store configuration flags for the storefront. |
| [ReferencesApi](#referencesapi) | `/api/v1` | 5 | countries, zones, languages, currencies and measures. |
| [ResetCustomerPasswordApi](#resetcustomerpasswordapi) | `/api/v1/customer` | 3 | customer password reset through an emailed token. |
| [ResetUserPasswordApi](#resetuserpasswordapi) | `/api/v1/user` | 3 | admin user password reset through an emailed token. |
| [RestErrorHandler](#resterrorhandler) | `/` | 6 | turns exceptions into JSON error bodies and HTTP codes. |
| [SearchApi](#searchapi) | `/api/v1/search` | 2 | product search and autocomplete. |
| [SearchToolsApi](#searchtoolsapi) | `/api/v1/private/system/search/index` | 1 | admin trigger to rebuild the search index. |
| [SecurityApi](#securityapi) | `/api/v1/sec/private` | 3 | lists security groups and permissions. |
| [ShippingConfigurationApi](#shippingconfigurationapi) | `/api/v1/private` | 10 | shipping modules, shipping origin and packages. |
| [ShippingExpeditionApi](#shippingexpeditionapi) | `/api/v1` | 3 | shipping expedition settings and ship-to countries. |
| [ShopErrorController](#shoperrorcontroller) | `/error` | 1 | catch-all `/error` handler. |
| [ShoppingCartApi](#shoppingcartapi) | `/api/v1` | 9 | cart create, read, modify, item delete and promo codes. |
| [StoreContactRESTController](#storecontactrestcontroller) | `/services/public` | 2 | legacy v0 store read (returns null) and contact email. |
| [SystemRESTController](#systemrestcontroller) | `/services/private/system` | 4 | legacy v0 integration module import; optin endpoints do nothing. |
| [TaxClassApi](#taxclassapi) | `/api/v1/private/tax/class` | 6 | tax classes. |
| [TaxRatesApi](#taxratesapi) | `/api/v1/private/tax` | 6 | tax rates. |
| [UserApi](#userapi) | `/api/v1/private` | 9 | admin user management, enabling and password change. |

## AuthenticateCustomerApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java`
customer registration, login, token refresh and password change.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/auth/customer/password` | [`changePassword`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java#L215) (line 215) | CUSTOMER, CUSTOMER_ATTRIBUTE | MERCHANT_STORE |  | StoreFacade, StoreFacadeImpl, CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl +5 |
| GET | `/api/v1/auth/customer/refresh` | [`refreshToken`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java#L198) (line 198) |  |  |  | JWTTokenUtil |
| POST | `/api/v1/customer/login` | [`authenticate`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java#L157) (line 157) |  |  |  | JWTTokenUtil |
| POST | `/api/v1/customer/register` | [`register`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/AuthenticateCustomerApi.java#L94) (line 94) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, SM_GROUP, ZONE |  | CustomerFacade, CustomerFacadeImpl, JWTTokenUtil, CustomerService, CustomerServiceImpl, CustomerRepository +17 |

## AuthenticateUserApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/AuthenticateUserApi.java` — Authenticates a User (Administration purpose)
admin user login and JWT token refresh.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/auth/refresh` | [`refreshAndGetAuthenticationToken`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/AuthenticateUserApi.java#L107) (line 107) |  |  |  | JWTTokenUtil |
| POST | `/api/v1/private/login` | [`authenticate`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/AuthenticateUserApi.java#L66) (line 66) |  |  |  | JWTTokenUtil |

## CacheApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/CacheApi.java`
clears one cache key or all cache entries of a store.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| DELETE | `/api/v1/auth/cache/store/{storeId}/clear` | [`clearCache`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/CacheApi.java#L36) (line 36) |  | MERCHANT_STORE |  | StoreFacade, StoreFacadeImpl, CacheUtils, MerchantStoreService, MerchantStoreServiceImpl, MerchantRepository |

## CatalogApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java`
admin management of catalogs and their category entries.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/catalog` | [`createCatalog`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L76) (line 76) | CATALOG, CATALOG_ENTRY | COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE |  | CatalogFacade, CatalogFacadeImpl, PersistableCatalogMapper, CatalogService, CatalogServiceImpl, ReadableCatalogMapper +6 |
| GET | `/api/v1/private/catalog/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L59) (line 59) |  | CATALOG |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, CatalogRepository |
| DELETE | `/api/v1/private/catalog/{id}` | [`deleteCatalog`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L125) (line 125) | CATALOG, CATALOG_ENTRY |  |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, CatalogRepository |
| GET | `/api/v1/private/catalog/{id}` | [`getCatalog`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L108) (line 108) |  | CATALOG, COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, ReadableCatalogMapper, CatalogRepository +5 |
| PATCH | `/api/v1/private/catalog/{id}` | [`updateCatalog`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L91) (line 91) | CATALOG, CATALOG_ENTRY |  |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, CatalogRepository |
| POST | `/api/v1/private/catalog/{id}` | [`addCatalogEntry`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L139) (line 139) | CATALOG_ENTRY | CATALOG, COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, ReadableCatalogMapper, Mapper +10 |
| GET | `/api/v1/private/catalog/{id}/entry` | [`getCatalogEntry`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L184) (line 184) |  | CATALOG, CATALOG_ENTRY |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, CatalogEntryService, CatalogEntryServiceImpl +5 |
| DELETE | `/api/v1/private/catalog/{id}/entry/{entryId}` | [`removeCatalogEntry`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L165) (line 165) | CATALOG_ENTRY |  |  | CatalogFacade, CatalogFacadeImpl, CatalogEntryService, SalesManagerEntityServiceImpl |
| GET | `/api/v1/private/catalogs` | [`getCatalogs`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java#L41) (line 41) |  | CATALOG, COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE |  | CatalogFacade, CatalogFacadeImpl, CatalogService, CatalogServiceImpl, ReadableCatalogMapper, ReadableEntityUtil +6 |

## CategoryApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java`
public category reads; admin create, update, move, hide and delete.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/category` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L112) (line 112) |  | CATEGORY, MERCHANT_STORE |  | CategoryFacade, CategoryFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl, CategoryService, CategoryServiceImpl +4 |
| GET | `/api/v1/category/product/{ProductId}` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L132) (line 132) |  | PRODUCT |  | CategoryFacade, CategoryFacadeImpl, CategoryService, CategoryServiceImpl, ReadableCategoryMapper, CategoryRepository +1 |
| GET | `/api/v1/category/{friendlyUrl}` | [`getByfriendlyUrl`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L79) (line 79) |  | CATEGORY |  | CategoryFacade, CategoryFacadeImpl, CategoryService, CategoryServiceImpl, ReadableCategoryPopulator, CategoryRepository |
| GET | `/api/v1/category/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L65) (line 65) |  | CATEGORY, CATEGORY_DESCRIPTION |  | CategoryFacade, CategoryFacadeImpl, ReadableCategoryMapper, CategoryService, CategoryServiceImpl, ServiceException +2 |
| POST | `/api/v1/private/category` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L146) (line 146) | CATEGORY, CATEGORY_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| GET | `/api/v1/private/category/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L95) (line 95) |  | CATEGORY |  | CategoryFacade, CategoryFacadeImpl, CategoryService, CategoryServiceImpl, CategoryRepository |
| DELETE | `/api/v1/private/category/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L222) (line 222) | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +27 |
| PUT | `/api/v1/private/category/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L166) (line 166) | CATEGORY, CATEGORY_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| PUT | `/api/v1/private/category/{id}/move/{parent}` | [`move`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L202) (line 202) | CATEGORY, CATEGORY_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +13 |
| PATCH | `/api/v1/private/category/{id}/visible` | [`updateVisible`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/category/CategoryApi.java#L184) (line 184) | CATEGORY, CATEGORY_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, CategoryFacade, CategoryFacadeImpl, LanguageService, LanguageServiceImpl +13 |

## ConfigurationsApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java`
payment and shipping configuration endpoints that currently return null.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/configurations/payment` | [`listPaymentConfigurations`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java#L51) (line 51) |  |  |  |  |
| POST | `/api/v1/private/configurations/payment` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java#L31) (line 31) |  |  |  |  |
| GET | `/api/v1/private/configurations/shipping` | [`listShippingConfigurations`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/configurations/ConfigurationsApi.java#L73) (line 73) |  |  |  |  |

## ContactApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/ContactApi.java`
sends the store contact form by email.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/contact` | [`contact`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/ContactApi.java#L43) (line 43) |  | MERCHANT_CONFIGURATION | AmazonSimpleEmailService, Configuration, JavaMailSender | LanguageService, LanguageServiceImpl, EmailTemplatesUtils, EmailUtils, LabelUtils, EmailService +15 |

## ContentAdministrationApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java` — Administration tool dedicated api
admin file browser to list, upload, rename and remove content images.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/content/images/download` | [`download`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L164) (line 164) |  |  |  |  |
| GET | `/api/v1/private/content/folder` | [`folder`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L105) (line 105) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, StaticContentFileManagerImpl +5 |
| POST | `/api/v1/private/content/images/add` | [`upload`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L123) (line 123) |  |  |  | FileNameUtils, ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| DELETE | `/api/v1/private/content/images/remove` | [`remove`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L213) (line 213) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| POST | `/api/v1/private/content/images/rename` | [`rename`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L186) (line 186) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, StaticContentFileManagerImpl |
| GET | `/api/v1/private/content/list` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java#L83) (line 83) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ImageFilePath +5 |

## ContentApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java`
CMS pages, boxes and files; public reads and admin writes.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/content/boxes` | [`boxes`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L118) (line 118) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, PageContentRepository |
| GET | `/api/v1/content/boxes/{code}` | [`getBoxByCode`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L355) (line 355) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| DELETE | `/api/v1/content/folder` | [`addFolder`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L375) (line 375) |  |  |  |  |
| GET | `/api/v1/content/images` | [`images`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L392) (line 392) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, StaticContentFileManagerImpl +5 |
| GET | `/api/v1/content/pages/name/{name}` | [`pageByName`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L157) (line 157) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, ContentRepositoryImpl +1 |
| GET | `/api/v1/content/pages/{code}` | [`page`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L139) (line 139) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ContentRepository |
| GET | `/api/v1/content/summary` | [`pagesSummary`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L99) (line 99) |  |  |  |  |
| DELETE | `/api/v1/private/content` | [`deleteFile`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L510) (line 510) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| GET | `/api/v1/private/content/any/{code}` | [`content`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L321) (line 321) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| POST | `/api/v1/private/content/box` | [`createBox`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L176) (line 176) | CONTENT, CONTENT_DESCRIPTION | LANGUAGE |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/content/box/{code}/exists` | [`boxExists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L193) (line 193) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| DELETE | `/api/v1/private/content/box/{id}` | [`deleteBox`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L276) (line 276) | CONTENT, CONTENT_DESCRIPTION |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ContentRepository +1 |
| PUT | `/api/v1/private/content/box/{id}` | [`updateBox`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L306) (line 306) | CONTENT, CONTENT_DESCRIPTION | LANGUAGE |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/content/boxes/{code}` | [`manageBoxByCode`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L346) (line 346) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| POST | `/api/v1/private/content/page` | [`createPage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L231) (line 231) | CONTENT, CONTENT_DESCRIPTION | LANGUAGE |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/content/page/{code}/exists` | [`pageExists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L209) (line 209) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| DELETE | `/api/v1/private/content/page/{id}` | [`deletePage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L255) (line 255) | CONTENT, CONTENT_DESCRIPTION |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ContentRepository +1 |
| PUT | `/api/v1/private/content/page/{id}` | [`updatePage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L291) (line 291) | CONTENT, CONTENT_DESCRIPTION | LANGUAGE |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/content/pages` | [`pages`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L86) (line 86) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, PageContentRepository |
| DELETE | `/api/v1/private/content/{id}` | [`deleteContent`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L477) (line 477) | CONTENT, CONTENT_DESCRIPTION |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ServiceException, ContentRepository +1 |
| PUT | `/api/v1/private/content/{id}` | [`updatePage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L457) (line 457) |  |  |  |  |
| GET | `/api/v1/private/contents/any` | [`contents`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L333) (line 333) |  | CONTENT |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, ContentRepository |
| POST | `/api/v1/private/file` | [`upload`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L412) (line 412) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| POST | `/api/v1/private/files` | [`uploadMultipleFiles`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentApi.java#L432) (line 432) |  |  |  | ContentFacade, ContentFacadeImpl, ContentService, ContentServiceImpl, StaticContentFileManagerImpl |

## CustomerApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java`
admin customer management plus the logged-in customer's profile and address.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| DELETE | `/api/v1/auth/customer` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L183) (line 183) | CUSTOMER, CUSTOMER_ATTRIBUTE |  |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerRepository, CustomerAttributeService +3 |
| PATCH | `/api/v1/auth/customer` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L171) (line 171) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, ZONE |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerPopulator, ReadableCustomerPopulator +14 |
| PATCH | `/api/v1/auth/customer/address` | [`updateAuthUserAddress`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L159) (line 159) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, ZONE |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, ReadableCustomerPopulator, CountryService +10 |
| POST | `/api/v1/private/customer` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L62) (line 62) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, MERCHANT_CONFIGURATION, SM_GROUP, ZONE | AmazonSimpleEmailService, Configuration, JavaMailSender | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerPopulator, SalesManagerEntityServiceImpl +38 |
| GET | `/api/v1/private/customer/profile` | [`getAuthUser`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L149) (line 149) |  | CUSTOMER |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, ReadableCustomerPopulator, CustomerRepository |
| DELETE | `/api/v1/private/customer/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L91) (line 91) | CUSTOMER, CUSTOMER_ATTRIBUTE | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, CustomerFacade, CustomerFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| GET | `/api/v1/private/customer/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L133) (line 133) |  | CUSTOMER |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerRepository, ReadableCustomerPopulator |
| PUT | `/api/v1/private/customer/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L71) (line 71) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, ZONE |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerPopulator, CustomerRepository +13 |
| PATCH | `/api/v1/private/customer/{id}/address` | [`updateAddress`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L81) (line 81) | CUSTOMER, CUSTOMER_ATTRIBUTE | COUNTRY, ZONE |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CountryService, CountryServiceImpl +9 |
| GET | `/api/v1/private/customers` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerApi.java#L116) (line 116) |  | CUSTOMER |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, CustomerRepository, CustomerRepositoryImpl +1 |

## CustomerNewsletterApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java` — Optin a customer to newsletter
newsletter opt-in; update and delete throw unsupported.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/newsletter` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java#L49) (line 49) | CUSTOMER_OPTIN | OPTIN |  | CustomerFacade, CustomerFacadeImpl, OptinService, OptinServiceImpl, CustomerOptinService, CustomerOptinServiceImpl +3 |
| DELETE | `/api/v1/newsletter/{email}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java#L81) (line 81) |  |  |  |  |
| PUT | `/api/v1/newsletter/{email}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerNewsletterApi.java#L66) (line 66) |  |  |  |  |

## CustomerReviewApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java`
reviews written about customers.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/customers/{id}/reviews` | [`getAll`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java#L78) (line 78) |  | CUSTOMER, CUSTOMER_REVIEW |  | CustomerFacade, CustomerFacadeImpl, CustomerReviewService, CustomerReviewServiceImpl, CustomerService, CustomerServiceImpl +4 |
| POST | `/api/v1/private/customers/{id}/reviews` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java#L64) (line 64) | CUSTOMER, CUSTOMER_ATTRIBUTE, CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION | LANGUAGE |  | CustomerFacade, CustomerFacadeImpl, CustomerReviewService, CustomerReviewServiceImpl, CustomerReviewRepository, PersistableCustomerReviewPopulator +8 |
| DELETE | `/api/v1/private/customers/{id}/reviews/{reviewId}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java#L98) (line 98) | CUSTOMER_REVIEW, CUSTOMER_REVIEW_DESCRIPTION |  |  | CustomerFacade, CustomerFacadeImpl, CustomerReviewService, SalesManagerEntityServiceImpl |
| PUT | `/api/v1/private/customers/{id}/reviews/{reviewid}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/CustomerReviewApi.java#L88) (line 88) |  | CUSTOMER_REVIEW |  | CustomerFacade, CustomerFacadeImpl, CustomerReviewService, SalesManagerEntityServiceImpl |

## DefaultController
`sm-shop/src/main/java/com/salesmanager/shop/store/api/DefaultController.java`
root endpoint returning application version and build timestamp.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/` | [`version`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/DefaultController.java#L18) (line 18) |  |  |  |  |

## FilesController
`sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java`
serves static store files and admin digital product downloads.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| ANY | `/admin/files/downloads/{storeCode}/{fileName}.{extension}` | [`downloadProduct`](../../sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java#L70) (line 70) |  |  |  | ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| ANY | `/static/files/{storeCode}/{fileName}.{extension}` | [`downloadFile`](../../sm-shop/src/main/java/com/salesmanager/shop/controller/FilesController.java#L41) (line 41) |  |  |  | ContentService, ContentServiceImpl, StaticContentFileManagerImpl |

## ImagesController
`sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java` — When handling images and files from the application server
serves store and product images, or a placeholder when missing.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| ANY | `/static/files/{storeCode}/{imageType}/{imageName}.{extension}` | [`printImage`](../../sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java#L71) (line 71) |  |  |  | ContentService, ContentServiceImpl, StaticContentFileManagerImpl |
| ANY | `/static/products/{storeCode}/{productCode}/{imageName}.{extension}` | [`printImage`](../../sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java#L211) (line 211) |  |  |  | ProductImageService, ProductImageServiceImpl, ProductFileManagerImpl |
| ANY | `/static/products/{storeCode}/{productCode}/{imageSize}/{imageName}.{extension}` | [`printImage`](../../sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java#L161) (line 161) |  |  |  | ProductImageService, ProductImageServiceImpl, ProductFileManagerImpl |
| ANY | `/static/{storeCode}/{imageType}/{productCode}/{imageName}.{extension}` | [`printImage`](../../sm-shop/src/main/java/com/salesmanager/shop/controller/ImagesController.java#L113) (line 113) |  |  |  | ProductImageService, ProductImageServiceImpl, ProductFileManagerImpl |

## MarketPlaceApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java`
marketplace metadata; store signup endpoints are unfinished.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/marketplace/{store}` | [`marketPlace`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java#L54) (line 54) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE |  | LanguageUtils, MarketPlaceFacade, MarketPlaceFacadeImpl, LanguageService, LanguageServiceImpl, StoreFacade +21 |
| POST | `/api/v1/store/signup` | [`signup`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java#L64) (line 64) |  | MERCHANT_STORE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, UserService, UserServiceImpl +9 |
| GET | `/api/v1/store/{store}/signup/{token}` | [`storeSignupVerify`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/marketplace/MarketPlaceApi.java#L95) (line 95) |  |  |  |  |

## MerchantStoreApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java`
store management, marketing, logo, child stores and languages.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/merchant/{code}/children` | [`children`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L268) (line 268) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl +25 |
| GET | `/api/v1/private/merchant/{code}/stores` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L104) (line 104) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE |  | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +27 |
| POST | `/api/v1/private/store` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L210) (line 210) | MERCHANT_STORE | COUNTRY, CURRENCY, LANGUAGE, PERMISSION, USERS, ZONE |  | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +24 |
| DELETE | `/api/v1/private/store/{code}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L356) (line 356) | MERCHANT_STORE | LANGUAGE, PERMISSION, USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, MerchantStoreService, SalesManagerEntityServiceImpl +9 |
| GET | `/api/v1/private/store/{code}` | [`storeFull`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L88) (line 88) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE |  | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +26 |
| PUT | `/api/v1/private/store/{code}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L227) (line 227) | MERCHANT_STORE | COUNTRY, CURRENCY, LANGUAGE, PERMISSION, USERS, ZONE |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl +22 |
| GET | `/api/v1/private/store/{code}/marketing` | [`getStoreMarketing`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L252) (line 252) |  | LANGUAGE, MERCHANT_CONFIGURATION, MERCHANT_STORE, PERMISSION, USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, ImageFilePath, AbstractimageFilePath +17 |
| POST | `/api/v1/private/store/{code}/marketing` | [`saveStoreMarketing`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L283) (line 283) | MERCHANT_CONFIGURATION | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +12 |
| DELETE | `/api/v1/private/store/{code}/marketing/logo` | [`deleteStoreLogo`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L333) (line 333) | MERCHANT_STORE | LANGUAGE, PERMISSION, USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, ContentService, ContentServiceImpl +13 |
| POST | `/api/v1/private/store/{code}/marketing/logo` | [`addLogo`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L294) (line 294) | MERCHANT_STORE | LANGUAGE, PERMISSION, USERS |  | StoreFacade, StoreFacadeImpl, UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl +12 |
| GET | `/api/v1/private/stores` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L124) (line 124) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE |  | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +28 |
| GET | `/api/v1/private/stores/names` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L166) (line 166) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE |  | UserFacade, UserFacadeImpl, StoreFacade, StoreFacadeImpl, LanguageService, LanguageServiceImpl +28 |
| GET | `/api/v1/store/languages` | [`supportedLanguages`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L200) (line 200) |  | MERCHANT_STORE |  | StoreFacade, StoreFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl, MerchantRepository |
| GET | `/api/v1/store/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L346) (line 346) |  | MERCHANT_STORE |  | StoreFacade, StoreFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl, MerchantRepository |
| GET | `/api/v1/store/{code}` | [`store`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/store/MerchantStoreApi.java#L79) (line 79) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, ZONE |  | StoreFacade, StoreFacadeImpl, LanguageUtils, LanguageService, LanguageServiceImpl, ReadableMerchantStorePopulator +18 |

## OptinApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/OptinApi.java` — Optin a customer to events such s newsletter
admin creation of opt-in campaigns.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/optin` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/OptinApi.java#L33) (line 33) | OPTIN |  |  | OptinFacade, OptinFacadeImpl, PersistableOptinMapper, ReadableOptinMapper, OptinService, SalesManagerEntityServiceImpl |

## OrderApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java`
checkout, customer and admin order lists, order status and customer updates.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/auth/cart/{code}/checkout` | [`checkout`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L343) (line 343) | CUSTOMER, CUSTOMER_ATTRIBUTE, MERCHANT_LOG, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION | COUNTRY, CURRENCY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT_DIGITAL, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE, ZONE | AmazonSimpleEmailService, Configuration, JavaMailSender +1 | CustomerService, CustomerServiceImpl, ShoppingCartService, ShoppingCartServiceImpl, OrderFacade, OrderFacadeImpl +106 |
| GET | `/api/v1/auth/orders` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L165) (line 165) |  | COUNTRY, CUSTOMER, LANGUAGE, ORDERS, PRODUCT, ZONE |  | CustomerService, CustomerServiceImpl, ReadableCustomerPopulator, OrderFacade, OrderFacadeImpl, CustomerRepository +29 |
| GET | `/api/v1/auth/orders/{id}` | [`getOrder`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L292) (line 292) |  | COUNTRY, CUSTOMER, LANGUAGE, ORDERS, PRODUCT, ZONE |  | CustomerService, CustomerServiceImpl, OrderFacade, OrderFacadeImpl, CustomerRepository, OrderService +35 |
| POST | `/api/v1/cart/{code}/checkout` | [`checkout`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L402) (line 402) | CUSTOMER, CUSTOMER_ATTRIBUTE, MERCHANT_LOG, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION | COUNTRY, CURRENCY, CUSTOMER_OPTION, CUSTOMER_OPTION_VALUE, LANGUAGE, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT_DIGITAL, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE, ZONE | AmazonSimpleEmailService, Configuration, JavaMailSender +1 | ShoppingCartService, ShoppingCartServiceImpl, CredentialsService, CredentialsServiceImpl, CustomerFacade, CustomerFacadeImpl +108 |
| GET | `/api/v1/private/orders` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L220) (line 220) |  | COUNTRY, LANGUAGE, MERCHANT_STORE, ORDERS, PERMISSION, USERS, ZONE |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +31 |
| GET | `/api/v1/private/orders/customers/{id}` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L112) (line 112) |  | COUNTRY, CUSTOMER, LANGUAGE, ORDERS, PRODUCT, ZONE |  | CustomerService, CustomerServiceImpl, ReadableCustomerPopulator, OrderFacade, OrderFacadeImpl, CustomerRepository +29 |
| GET | `/api/v1/private/orders/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L263) (line 263) |  | COUNTRY, CUSTOMER, LANGUAGE, MERCHANT_STORE, ORDERS, PERMISSION, PRODUCT, USERS, ZONE |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +45 |
| PATCH | `/api/v1/private/orders/{id}/customer` | [`updateOrderCustomer`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L473) (line 473) | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL | COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +19 |
| PUT | `/api/v1/private/orders/{id}/status` | [`updateOrderStatus`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java#L494) (line 494) | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, OrderService, OrderServiceImpl, OrderFacade, OrderFacadeImpl, UserFacade +17 |

## OrderPaymentApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java`
payment init, transactions, capturable orders; capture, authorize, refund are stubs.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/auth/cart/{code}/payment/init` | [`init`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L120) (line 120) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION | CUSTOMER, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT |  | CustomerService, CustomerServiceImpl, ShoppingCartService, ShoppingCartServiceImpl, PersistablePaymentPopulator, PaymentService +33 |
| POST | `/api/v1/cart/{code}/payment/init` | [`init`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L88) (line 88) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT |  | ShoppingCartService, ShoppingCartServiceImpl, PersistablePaymentPopulator, PaymentService, PaymentServiceImpl, ReadableTransactionPopulator +30 |
| GET | `/api/v1/private/orders/payment/capturable` | [`listCapturableOrders`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L236) (line 236) |  | COUNTRY, LANGUAGE, SM_TRANSACTION, ZONE |  | OrderFacade, OrderFacadeImpl, OrderService, OrderServiceImpl, LocaleUtils, ReadableOrderPopulator +22 |
| POST | `/api/v1/private/orders/{id}/authorize` | [`authorizePayment`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L353) (line 353) |  |  |  |  |
| POST | `/api/v1/private/orders/{id}/capture` | [`capturePayment`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L292) (line 292) |  |  |  |  |
| GET | `/api/v1/private/orders/{id}/payment/nextTransaction` | [`nextTransaction`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L183) (line 183) |  | LANGUAGE, MERCHANT_STORE, ORDERS, PERMISSION, SM_TRANSACTION, USERS |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +15 |
| GET | `/api/v1/private/orders/{id}/payment/transactions` | [`listTransactions`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L204) (line 204) |  | LANGUAGE, MERCHANT_STORE, ORDERS, PERMISSION, SM_TRANSACTION, USERS |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +19 |
| POST | `/api/v1/private/orders/{id}/refund` | [`refundPayment`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderPaymentApi.java#L335) (line 335) |  |  |  |  |

## OrderShippingApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderShippingApi.java`
shipping quotes and summaries for a cart.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/auth/cart/{code}/shipping` | [`shipping`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderShippingApi.java#L79) (line 79) | MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | COUNTRY, CUSTOMER, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT, SHIPING_ORIGIN | KieServices | CustomerService, CustomerServiceImpl, ShoppingCartFacade, ShoppingCartFacadeImpl, OrderFacade, OrderFacadeImpl +54 |
| POST | `/api/v1/cart/{code}/shipping` | [`shipping`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderShippingApi.java#L190) (line 190) | MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | COUNTRY, MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT, SHIPING_ORIGIN | KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, CountryService, CountryServiceImpl, OrderFacade, OrderFacadeImpl +51 |

## OrderStatusHistoryApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderStatusHistoryApi.java`
reads and adds order status history.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/orders/{id}/history` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderStatusHistoryApi.java#L45) (line 45) |  | LANGUAGE, MERCHANT_STORE, ORDERS, PERMISSION, USERS |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +13 |
| POST | `/api/v1/private/orders/{id}/history` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderStatusHistoryApi.java#L59) (line 59) | ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE, ORDER_STATUS_HISTORY, ORDER_TOTAL | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, OrderFacade, OrderFacadeImpl, UserFacade, UserFacadeImpl, OrderService +14 |

## OrderTotalApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderTotalApi.java`
computes cart totals with shipping and tax.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/auth/cart/{id}/total` | [`payment`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderTotalApi.java#L75) (line 75) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | CUSTOMER, MERCHANT_CONFIGURATION, PRODUCT, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE | KieServices | CustomerService, CustomerServiceImpl, ShoppingCartFacade, ShoppingCartFacadeImpl, ShippingQuoteService, ShippingQuoteServiceImpl +39 |
| GET | `/api/v1/cart/{code}/total` | [`calculateTotal`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderTotalApi.java#L165) (line 165) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | MERCHANT_CONFIGURATION, PRODUCT, SHIPPING_QUOTE, TAX_CLASS, TAX_RATE | KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, ShippingQuoteService, ShippingQuoteServiceImpl, OrderService, OrderServiceImpl +36 |

## PaymentApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java` — This API is for payment modules configurations. For payment of orders see order
lists and configures payment modules per store.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/modules/payment` | [`paymentModules`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java#L61) (line 61) |  | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION |  | PaymentService, PaymentServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +6 |
| POST | `/api/v1/private/modules/payment` | [`configure`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java#L83) (line 83) | MERCHANT_CONFIGURATION | MODULE_CONFIGURATION |  | PaymentService, PaymentServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +19 |
| GET | `/api/v1/private/modules/payment/{code}` | [`paymentModule`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/payment/PaymentApi.java#L134) (line 134) |  | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION |  | PaymentService, PaymentServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +6 |

## ProductApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java` — API to create, read, update and delete a Product API.
v1 product create, update, delete, listing and category links.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/product` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L102) (line 102) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE, PRODUCT_VARIATION |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, PersistableProductMapper, ProductServiceImpl +26 |
| GET | `/api/v1/private/product/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L384) (line 384) |  | MERCHANT_STORE, PRODUCT, PRODUCT_VARIANT |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, ProductServiceImpl, ProductRepository |
| DELETE | `/api/v1/private/product/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L164) (line 164) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT |  |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, ProductServiceImpl, ProductImageService +10 |
| PATCH | `/api/v1/private/product/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L148) (line 148) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT |  |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, ProductServiceImpl, PricingService, PricingServiceImpl +4 |
| PATCH | `/api/v1/private/product/{id}` | [`changeProductOrder`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L482) (line 482) |  | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl |
| PUT | `/api/v1/private/product/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L120) (line 120) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE, PRODUCT_VARIATION |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, PersistableProductMapper, ProductServiceImpl +26 |
| DELETE | `/api/v1/private/product/{productId}/category/{categoryId}` | [`removeProductFromCategory`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L435) (line 435) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION |  | ProductService, SalesManagerEntityServiceImpl, CategoryService, CategoryServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl +22 |
| POST | `/api/v1/private/product/{productId}/category/{categoryId}` | [`addProductToCategory`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L396) (line 396) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION |  | ProductService, SalesManagerEntityServiceImpl, CategoryService, CategoryServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl +22 |
| GET | `/api/v1/product/{friendlyUrl}` | [`getByfriendlyUrl`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L362) (line 362) |  | COUNTRY, LANGUAGE, PRODUCT, PRODUCT_VARIANT, ZONE |  | ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ProductService, ProductServiceImpl, LocaleUtils +24 |
| GET | `/api/v1/products` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductApi.java#L185) (line 185) |  | CATEGORY, CATEGORY_DESCRIPTION, COUNTRY, LANGUAGE, PRODUCT, ZONE |  | CategoryService, CategoryServiceImpl, ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, CategoryRepository +25 |

## ProductApiV2
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java` — API to create, read, update and delete a Product API.
v2 product definitions with variants and inventory.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v2/private/product` | [`createV2`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L118) (line 118) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_OPTION, PRODUCT_TYPE |  | ProductDefinitionFacade, ProductDefinitionFacadeImpl, ProductService, ProductServiceImpl, PersistableProductDefinitionMapper, ManufacturerService +31 |
| POST | `/api/v2/private/product/inventory` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L93) (line 93) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_TYPE, PRODUCT_VARIATION |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, PersistableProductMapper, ProductServiceImpl +26 |
| DELETE | `/api/v2/private/product/{id}` | [`deleteV2`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L160) (line 160) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT |  |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, SalesManagerEntityServiceImpl, ProductServiceImpl, ProductImageService +10 |
| GET | `/api/v2/private/product/{id}` | [`getV2`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L146) (line 146) |  | COUNTRY, LANGUAGE, PRODUCT, ZONE |  | ProductDefinitionFacade, ProductDefinitionFacadeImpl, ProductService, ProductServiceImpl, ReadableProductDefinitionMapper, ProductRepository +13 |
| PUT | `/api/v2/private/product/{id}` | [`updateV2`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L134) (line 134) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | CATEGORY, CATEGORY_DESCRIPTION, LANGUAGE, MANUFACTURER, PRODUCT_OPTION, PRODUCT_TYPE |  | ProductDefinitionFacade, ProductDefinitionFacadeImpl, ProductService, ProductServiceImpl, PersistableProductDefinitionMapper, ManufacturerService +25 |
| PATCH | `/api/v2/private/product/{sku}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L310) (line 310) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT |  |  | ProductCommonFacade, ProductCommonFacadeImpl, ProductService, ProductServiceImpl, ProductRepository, ProductRepositoryImpl +11 |
| GET | `/api/v2/product/name/{friendlyUrl}` | [`getByfriendlyUrl`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L180) (line 180) |  | COUNTRY, LANGUAGE, PRODUCT, PRODUCT_VARIANT, ZONE |  | ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ProductService, ProductServiceImpl, LocaleUtils +24 |
| GET | `/api/v2/product/{sku}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L338) (line 338) |  | COUNTRY, LANGUAGE, PRODUCT, ZONE |  | ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ProductService, ProductServiceImpl, ReadableProductPopulator +20 |
| GET | `/api/v2/products` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L268) (line 268) |  | CATEGORY, CATEGORY_DESCRIPTION, COUNTRY, LANGUAGE, PRODUCT, ZONE |  | ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, CategoryService, CategoryServiceImpl, ProductService +25 |
| GET | `/api/v2/products/category/{friendlyUrl}` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductApiV2.java#L214) (line 214) |  | CATEGORY, CATEGORY_DESCRIPTION, COUNTRY, LANGUAGE, PRODUCT, ZONE |  | CategoryFacade, CategoryFacadeImpl, ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, CategoryService +27 |

## ProductAttributeOptionApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java`
product options, option values and product attributes.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/product/option` | [`createOption`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L58) (line 58) | PRODUCT_OPTION, PRODUCT_OPTION_DESC | LANGUAGE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, PersistableProductOptionMapper, ReadableProductOptionMapper +5 |
| GET | `/api/v1/private/product/option/unique` | [`optionExists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L71) (line 71) |  | PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, ProductOptionRepository |
| POST | `/api/v1/private/product/option/value` | [`createOptionValue`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L94) (line 94) | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | LANGUAGE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, PersistableProductOptionValueMapper, ReadableProductOptionValueMapper +10 |
| GET | `/api/v1/private/product/option/value/unique` | [`optionValueExists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L83) (line 83) |  | PRODUCT_OPTION_VALUE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ProductOptionValueRepository |
| DELETE | `/api/v1/private/product/option/value/{id}` | [`deleteOptionValue`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L209) (line 209) | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ProductOptionValueRepository, ProductAttributeService +3 |
| GET | `/api/v1/private/product/option/value/{id}` | [`getOptionValue`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L155) (line 155) |  | PRODUCT_OPTION_VALUE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ReadableProductOptionValueMapper, ProductOptionValueRepository +5 |
| PUT | `/api/v1/private/product/option/value/{id}` | [`updateOptionValue`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L192) (line 192) | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | LANGUAGE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, PersistableProductOptionValueMapper, ReadableProductOptionValueMapper +10 |
| DELETE | `/api/v1/private/product/option/value/{id}/image` | [`removeOptionValueImage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L129) (line 129) | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ContentService, ContentServiceImpl +3 |
| POST | `/api/v1/private/product/option/value/{id}/image` | [`addOptionValueImage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L112) (line 112) | PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ContentService, ContentServiceImpl +3 |
| GET | `/api/v1/private/product/option/{id}` | [`getOption`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L143) (line 143) |  | PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, ReadableProductOptionMapper, ProductOptionRepository |
| DELETE | `/api/v1/private/product/option/{optionId}` | [`deleteOption`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L180) (line 180) | PRODUCT_ATTRIBUTE, PRODUCT_OPTION, PRODUCT_OPTION_DESC |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, ProductOptionRepository, ProductAttributeService +3 |
| PUT | `/api/v1/private/product/option/{optionId}` | [`updateOption`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L167) (line 167) | PRODUCT_OPTION, PRODUCT_OPTION_DESC | LANGUAGE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, PersistableProductOptionMapper, ReadableProductOptionMapper +5 |
| GET | `/api/v1/private/product/options` | [`options`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L224) (line 224) |  | PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionService, ProductOptionServiceImpl, ReadableProductOptionMapper, PageableProductOptionRepository |
| GET | `/api/v1/private/product/options/values` | [`optionsValues`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L239) (line 239) |  | PRODUCT_OPTION_VALUE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductOptionValueService, ProductOptionValueServiceImpl, ReadableProductOptionValueMapper, PageableProductOptionValueRepository +5 |
| POST | `/api/v1/private/product/{id}/attribute` | [`createAttribute`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L297) (line 297) | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | LANGUAGE, PRODUCT, PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, PersistableProductAttributeMapper, ReadableProductAttributeMapper +20 |
| DELETE | `/api/v1/private/product/{id}/attribute/{attributeId}` | [`deleteAttribute`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L359) (line 359) | PRODUCT_ATTRIBUTE |  |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, ProductAttributeRepository, SalesManagerEntityServiceImpl |
| GET | `/api/v1/private/product/{id}/attribute/{attributeId}` | [`getAttribute`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L280) (line 280) |  | PRODUCT_ATTRIBUTE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, ReadableProductAttributeMapper, ProductAttributeRepository +7 |
| PUT | `/api/v1/private/product/{id}/attribute/{attributeId}` | [`updateAttribute`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L343) (line 343) | PRODUCT_ATTRIBUTE, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION | LANGUAGE, PRODUCT, PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, PersistableProductAttributeMapper, ReadableProductAttributeMapper +20 |
| GET | `/api/v1/private/product/{id}/attributes` | [`attributes`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L263) (line 263) |  | PRODUCT, PRODUCT_ATTRIBUTE |  | ProductOptionFacade, ProductOptionFacadeImpl, ProductAttributeService, ProductAttributeServiceImpl, ReadableProductAttributeMapper, ProductService +9 |
| POST | `/api/v1/private/product/{id}/attributes` | [`createAttributes`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductAttributeOptionApi.java#L327) (line 327) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_OPTION_VALUE, PRODUCT_OPTION_VALUE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_VARIANT | LANGUAGE, PRODUCT_OPTION |  | ProductOptionFacade, ProductOptionFacadeImpl, PersistableProductAttributeMapper, ProductAttributeService, SalesManagerEntityServiceImpl, ProductService +9 |

## ProductGroupApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java` — Used for product grouping such as featured items
named product groups built on product relationships.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/product/groups` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L94) (line 94) |  | PRODUCT_RELATIONSHIP |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, ProductRelationshipRepository, ProductRelationshipRepositoryImpl |
| POST | `/api/v1/private/products/group` | [`creteGroup`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L57) (line 57) | PRODUCT_RELATIONSHIP |  |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, SalesManagerEntityServiceImpl |
| PATCH | `/api/v1/private/products/group/{code}` | [`updateGroup`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L75) (line 75) | PRODUCT_RELATIONSHIP |  |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, ProductRelationshipRepository, ProductRelationshipRepositoryImpl +1 |
| DELETE | `/api/v1/private/products/{productId}/group/{code}` | [`removeProductFromGroup`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L197) (line 197) | PRODUCT_RELATIONSHIP | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl +18 |
| POST | `/api/v1/private/products/{productId}/group/{code}` | [`addProductToGroup`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L155) (line 155) | PRODUCT_RELATIONSHIP | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl +18 |
| DELETE | `/api/v1/products/group/{code}` | [`deleteGroup`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L238) (line 238) | PRODUCT_RELATIONSHIP |  |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, ProductRelationshipRepository, ProductRelationshipRepositoryImpl +1 |
| GET | `/api/v1/products/group/{code}` | [`getProductItemsByGroup`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductGroupApi.java#L124) (line 124) |  | PRODUCT, PRODUCT_RELATIONSHIP |  | ProductItemsFacade, ProductItemsFacadeImpl, ProductRelationshipService, ProductRelationshipServiceImpl, ProductRelationshipRepository, ProductRelationshipRepositoryImpl +17 |

## ProductImageApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java`
upload, list, update and delete product images.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| DELETE | `/api/v1/private/product/image/{id}` | [`deleteImage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L149) (line 149) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION |  |  | ProductImageService, ProductImageServiceImpl, SalesManagerEntityServiceImpl, ProductImageRepository |
| POST | `/api/v1/private/product/{id}/image` | [`uploadImage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L82) (line 82) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ProductImageService, ProductImageServiceImpl, ProductFileManagerImpl, CoreConfiguration +3 |
| DELETE | `/api/v1/private/product/{id}/image/{imageId}` | [`deleteImage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L173) (line 173) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION |  |  | ProductImageService, ProductImageServiceImpl, SalesManagerEntityServiceImpl, ProductImageRepository |
| PATCH | `/api/v1/private/product/{id}/image/{imageId}` | [`imageDetails`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L266) (line 266) | PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ProductImageService, ProductImageServiceImpl, ProductImageRepository |
| GET | `/api/v1/product/{productId}/images` | [`images`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductImageApi.java#L206) (line 206) |  | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, ReadableProductImageMapper, ImageFilePath, AbstractimageFilePath, CloudFilePathUtils +2 |

## ProductInventoryApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java`
inventory records of a product or sku.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/product/inventory` | [`getByProductId`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L103) (line 103) |  | COUNTRY, LANGUAGE, PRODUCT_AVAILABILITY, ZONE |  | ProductInventoryFacade, ProductInventoryFacadeImpl, ProductAvailabilityService, ProductAvailabilityServiceImpl, ReadableInventoryMapper, ReadableEntityUtil +18 |
| POST | `/api/v1/private/product/{productId}/inventory` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L46) (line 46) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | COUNTRY, LANGUAGE, PRODUCT, PRODUCT_VARIANT, ZONE |  | ProductInventoryFacade, ProductInventoryFacadeImpl, ReadableInventoryMapper, PersistableInventoryMapper, ProductAvailabilityService, ProductAvailabilityServiceImpl +26 |
| DELETE | `/api/v1/private/product/{productId}/inventory/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L74) (line 74) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION |  |  | ProductInventoryFacade, ProductInventoryFacadeImpl, ProductAvailabilityService, ProductAvailabilityServiceImpl, SalesManagerEntityServiceImpl, ProductAvailabilityRepository |
| PUT | `/api/v1/private/product/{productId}/inventory/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L57) (line 57) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | LANGUAGE, PRODUCT, PRODUCT_VARIANT |  | ProductInventoryFacade, ProductInventoryFacadeImpl, PersistableInventoryMapper, ProductService, ProductServiceImpl, ProductVariantService +12 |
| GET | `/api/v1/private/product/{sku}/inventory` | [`getBySku`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductInventoryApi.java#L88) (line 88) |  | COUNTRY, LANGUAGE, PRODUCT, PRODUCT_AVAILABILITY, ZONE |  | ProductInventoryFacade, ProductInventoryFacadeImpl, ProductAvailabilityService, ProductAvailabilityServiceImpl, ProductService, ProductServiceImpl +22 |

## ProductManufacturerApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java` — Manufacturer management Collection, Manufacturer ...
manufacturer management and lists by store or category.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/category/{id}/manufacturer` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L216) (line 216) |  | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT |  | ManufacturerFacade, ManufacturerFacadeImpl, CategoryService, CategoryServiceImpl, ManufacturerService, ManufacturerServiceImpl +4 |
| GET | `/api/v1/manufacturer/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L93) (line 93) |  | MANUFACTURER |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, ReadableManufacturerPopulator, ManufacturerRepository |
| GET | `/api/v1/manufacturers` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L141) (line 141) |  | MANUFACTURER |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, ReadableManufacturerPopulator, ManufacturerRepository +1 |
| POST | `/api/v1/private/manufacturer` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L69) (line 69) | MANUFACTURER, MANUFACTURER_DESCRIPTION | LANGUAGE |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, PersistableManufacturerPopulator, ManufacturerRepository +4 |
| GET | `/api/v1/private/manufacturer/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L157) (line 157) |  | MANUFACTURER |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, ManufacturerRepository |
| DELETE | `/api/v1/private/manufacturer/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L190) (line 190) | MANUFACTURER, MANUFACTURER_DESCRIPTION |  |  | ManufacturerService, ManufacturerServiceImpl, ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerRepository, SalesManagerEntityServiceImpl |
| PUT | `/api/v1/private/manufacturer/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L169) (line 169) | MANUFACTURER, MANUFACTURER_DESCRIPTION | LANGUAGE |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, PersistableManufacturerPopulator, ManufacturerRepository +4 |
| GET | `/api/v1/private/manufacturers` | [`listByStore`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductManufacturerApi.java#L122) (line 122) |  | MANUFACTURER |  | ManufacturerFacade, ManufacturerFacadeImpl, ManufacturerService, ManufacturerServiceImpl, ReadableManufacturerPopulator, PageableManufacturerRepository |

## ProductPriceApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java` — Use inventory
prices attached to inventory records.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/product/{sku}/inventory/{inventoryId}/price` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L135) (line 135) |  | PRODUCT_PRICE |  | ProductPriceFacade, ProductPriceFacadeImpl, ProductPriceService, ProductPriceServiceImpl, ProductPriceRepository, ReadableProductPricePopulator +3 |
| POST | `/api/v1/private/product/{sku}/inventory/{inventoryId}/price` | [`save`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L52) (line 52) | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | LANGUAGE, PRODUCT, PRODUCT_AVAILABILITY |  | ProductPriceFacade, ProductPriceFacadeImpl, PersistableProductPriceMapper, NumberUtils, ProductPriceService, ProductPriceServiceImpl +10 |
| PUT | `/api/v1/private/product/{sku}/inventory/{inventoryId}/price/{priceId}` | [`edit`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L92) (line 92) | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | LANGUAGE, PRODUCT, PRODUCT_AVAILABILITY |  | ProductPriceFacade, ProductPriceFacadeImpl, PersistableProductPriceMapper, NumberUtils, ProductPriceService, ProductPriceServiceImpl +10 |
| POST | `/api/v1/private/product/{sku}/price` | [`save`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L73) (line 73) | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION | LANGUAGE, PRODUCT, PRODUCT_AVAILABILITY |  | ProductPriceFacade, ProductPriceFacadeImpl, PersistableProductPriceMapper, NumberUtils, ProductPriceService, ProductPriceServiceImpl +10 |
| DELETE | `/api/v1/private/product/{sku}/price/{priceId}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L167) (line 167) | PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION |  |  | ProductPriceFacade, ProductPriceFacadeImpl, ProductPriceService, ProductPriceServiceImpl, ProductPriceRepository, SalesManagerEntityServiceImpl |
| GET | `/api/v1/private/product/{sku}/price/{priceId}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L115) (line 115) |  | PRODUCT_PRICE |  | ProductPriceFacade, ProductPriceFacadeImpl, ProductPriceService, ProductPriceServiceImpl, ProductPriceRepository, ReadableProductPricePopulator +3 |
| GET | `/api/v1/private/product/{sku}/prices` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPriceApi.java#L152) (line 152) |  | PRODUCT_PRICE |  | ProductPriceFacade, ProductPriceFacadeImpl, ProductPriceService, ProductPriceServiceImpl, ProductPriceRepository, ReadableProductPricePopulator +3 |

## ProductPropertySetApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java`
option sets tied to product types.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/product/property/set` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L127) (line 127) |  | PRODUCT_OPTION_SET, PRODUCT_TYPE |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductTypeFacade, ProductTypeFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl +6 |
| POST | `/api/v1/private/product/property/set` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L47) (line 47) | PRODUCT_OPTION_SET | PRODUCT_OPTION, PRODUCT_OPTION_VALUE, PRODUCT_TYPE |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, PersistableProductOptionSetMapper, ProductOptionSetService, SalesManagerEntityServiceImpl, ProductOptionSetServiceImpl +10 |
| GET | `/api/v1/private/product/property/set/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L60) (line 60) |  | PRODUCT_OPTION_SET |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl, ProductOptionSetRepository |
| DELETE | `/api/v1/private/product/property/set/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L106) (line 106) | PRODUCT_OPTION_SET |  |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl, SalesManagerEntityServiceImpl, ProductOptionSetRepository |
| GET | `/api/v1/private/product/property/set/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L75) (line 75) |  | PRODUCT_OPTION_SET |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl, ReadableProductOptionSetMapper, ProductOptionSetRepository +1 |
| PUT | `/api/v1/private/product/property/set/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductPropertySetApi.java#L90) (line 90) | PRODUCT_OPTION_SET | PRODUCT_OPTION, PRODUCT_OPTION_VALUE, PRODUCT_TYPE |  | ProductOptionSetFacade, ProductOptionSetFacadeImpl, ProductOptionSetService, ProductOptionSetServiceImpl, PersistableProductOptionSetMapper, SalesManagerEntityServiceImpl +10 |

## ProductRelationshipApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductRelationshipApi.java`
related products of a product.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/product/{id}/related` | [`getAll`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductRelationshipApi.java#L41) (line 41) |  | PRODUCT, PRODUCT_RELATIONSHIP |  | ProductService, SalesManagerEntityServiceImpl, ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ReadableProductPopulator +15 |

## ProductReviewApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java`
product reviews.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/products/{id}/reviews` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java#L48) (line 48) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT | CUSTOMER, LANGUAGE |  | ProductReviewService, ProductReviewServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl, ProductReviewRepository, PersistableProductReviewPopulator +12 |
| DELETE | `/api/v1/private/products/{id}/reviews/{reviewid}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java#L197) (line 197) | PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION |  |  | ProductReviewService, SalesManagerEntityServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl |
| PUT | `/api/v1/private/products/{id}/reviews/{reviewid}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java#L141) (line 141) | PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_RELATIONSHIP, PRODUCT_REVIEW, PRODUCT_REVIEW_DESCRIPTION, PRODUCT_VARIANT | CUSTOMER, LANGUAGE |  | ProductReviewService, SalesManagerEntityServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl, PersistableProductReviewPopulator, ProductReviewServiceImpl +11 |
| GET | `/api/v1/product/{id}/reviews` | [`getAll`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductReviewApi.java#L103) (line 103) |  | PRODUCT, PRODUCT_REVIEW |  | ProductService, SalesManagerEntityServiceImpl, ProductCommonFacade, ProductCommonFacadeImpl, ProductReviewService, ProductReviewServiceImpl +4 |

## ProductTypeApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java` — API to create, read, update and delete a Product API to create Manufacturer
product types.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/product/type` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L86) (line 86) | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | LANGUAGE |  | ProductTypeFacade, ProductTypeFacadeImpl, PersistableProductTypeMapper, ProductTypeService, ProductTypeServiceImpl, SalesManagerEntityServiceImpl +3 |
| GET | `/api/v1/private/product/type/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L74) (line 74) |  | PRODUCT_TYPE |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, ProductTypeRepository |
| DELETE | `/api/v1/private/product/type/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L111) (line 111) | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION |  |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, SalesManagerEntityServiceImpl, ProductTypeRepository |
| GET | `/api/v1/private/product/type/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L63) (line 63) |  | PRODUCT_TYPE |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, ReadableProductTypeMapper, ProductTypeRepository |
| PUT | `/api/v1/private/product/type/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L100) (line 100) | PRODUCT_TYPE, PRODUCT_TYPE_DESCRIPTION | LANGUAGE |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, PersistableProductTypeMapper, ProductTypeRepository +4 |
| GET | `/api/v1/private/product/types` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/product/ProductTypeApi.java#L51) (line 51) |  | PRODUCT_TYPE |  | ProductTypeFacade, ProductTypeFacadeImpl, ProductTypeService, ProductTypeServiceImpl, ReadableProductTypeMapper, PageableProductTypeRepository |

## ProductVariantApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java` — Api to manage productVariant Product variant allows to specify product size, sku and options related to this product variant
sellable variants of a product.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v2/private/product/{id}/variant/{sku}/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L114) (line 114) |  | LANGUAGE, PERMISSION, PRODUCT, PRODUCT_VARIANT, USERS |  | UserFacade, UserFacadeImpl, ProductVariantFacade, ProductVariantFacadeImpl, LanguageService, LanguageServiceImpl +29 |
| DELETE | `/api/v2/private/product/{id}/variant/{variantId}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L168) (line 168) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT |  |  | ProductVariantFacade, ProductVariantFacadeImpl, ProductVariantService, ProductVariantServiceImpl, SalesManagerEntityServiceImpl, ProductVariantRepository |
| GET | `/api/v2/private/product/{id}/variant/{variantId}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L138) (line 138) |  | COUNTRY, LANGUAGE, PRODUCT_VARIANT, ZONE |  | ProductVariantFacade, ProductVariantFacadeImpl, ReadableProductVariantMapper, ProductVariantService, ProductVariantServiceImpl, ProductVariantRepository +10 |
| PUT | `/api/v2/private/product/{id}/variant/{variantId}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L96) (line 96) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT | LANGUAGE, PERMISSION, PRODUCT, PRODUCT_VARIATION, USERS |  | UserFacade, UserFacadeImpl, ProductVariantFacade, ProductVariantFacadeImpl, LanguageService, LanguageServiceImpl +22 |
| GET | `/api/v2/private/product/{id}/variants` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L155) (line 155) |  | COUNTRY, LANGUAGE, PRODUCT, PRODUCT_VARIANT, ZONE |  | ProductVariantFacade, ProductVariantFacadeImpl, ProductFacade, ProductFacadeImpl, ProductFacadeV2Impl, ProductVariantService +18 |
| POST | `/api/v2/private/product/{productId}/variant` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantApi.java#L72) (line 72) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT | LANGUAGE, PERMISSION, PRODUCT, PRODUCT_VARIATION, USERS |  | UserFacade, UserFacadeImpl, ProductVariantFacade, ProductVariantFacadeImpl, LanguageService, LanguageServiceImpl +21 |

## ProductVariantGroupApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java`
variant groups and their shared images.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v2/private/product/productVariantGroup` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L57) (line 57) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +20 |
| DELETE | `/api/v2/private/product/productVariantGroup/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L118) (line 118) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| GET | `/api/v2/private/product/productVariantGroup/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L98) (line 98) |  | COUNTRY, LANGUAGE, PERMISSION, PRODUCT_VARIANT_GROUP, USERS, ZONE |  | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +20 |
| PUT | `/api/v2/private/product/productVariantGroup/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L79) (line 79) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +20 |
| POST | `/api/v2/private/product/productVariantGroup/{id}/image` | [`addImage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L158) (line 158) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +15 |
| DELETE | `/api/v2/private/product/productVariantGroup/{id}/image/{imageId}` | [`removeImage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L183) (line 183) | PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_PRICE_DESCRIPTION, PRODUCT_VARIANT, PRODUCT_VARIANT_GROUP, PRODUCT_VAR_IMAGE, PRODUCT_VAR_IMAGE_DESCRIPTION | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +16 |
| GET | `/api/v2/private/product/{id}/productVariantGroup` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariantGroupApi.java#L136) (line 136) |  | COUNTRY, LANGUAGE, PERMISSION, PRODUCT_VARIANT_GROUP, USERS, ZONE |  | UserFacade, UserFacadeImpl, ProductVariantGroupFacade, ProductVariantGroupFacadeImpl, LanguageService, LanguageServiceImpl +21 |

## ProductVariationApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java` — API to manage product variant The flow is the following - create a product definition - create a product variant
variations (option/value pairs) and variant price calculation.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v2/category/{id}/variations` | [`categoryVariantList`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L162) (line 162) |  | CATEGORY, CATEGORY_DESCRIPTION, PRODUCT_ATTRIBUTE |  | CategoryFacade, CategoryFacadeImpl, CategoryService, CategoryServiceImpl, ProductAttributeService, ProductAttributeServiceImpl +3 |
| POST | `/api/v2/private/product/variation` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L186) (line 186) | PRODUCT_VARIATION | PRODUCT_OPTION, PRODUCT_OPTION_VALUE |  | ProductVariationFacade, ProductVariationFacadeImpl, PersistableProductVariationMapper, ProductVariationService, ProductVariationServiceImpl, SalesManagerEntityServiceImpl +7 |
| GET | `/api/v2/private/product/variation/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L206) (line 206) |  | PRODUCT_VARIATION |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, ProductVariationRepository |
| DELETE | `/api/v2/private/product/variation/{variationId}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L253) (line 253) | PRODUCT_VARIATION |  |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, SalesManagerEntityServiceImpl, ProductVariationRepository |
| GET | `/api/v2/private/product/variation/{variationId}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L222) (line 222) |  | PRODUCT_VARIATION |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, ReadableProductVariationMapper, ProductVariationRepository |
| PUT | `/api/v2/private/product/variation/{variationId}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L237) (line 237) | PRODUCT_VARIATION | PRODUCT_OPTION, PRODUCT_OPTION_VALUE |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, PersistableProductVariationMapper, SalesManagerEntityServiceImpl +7 |
| GET | `/api/v2/private/product/variations` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L268) (line 268) |  | PRODUCT_VARIATION |  | ProductVariationFacade, ProductVariationFacadeImpl, ProductVariationService, ProductVariationServiceImpl, PageableProductVariationRepository, ReadableProductVariationMapper |
| POST | `/api/v2/product/{id}/variation` | [`calculateVariant`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v2/product/ProductVariationApi.java#L103) (line 103) |  | PRODUCT |  | ProductService, SalesManagerEntityServiceImpl, PricingService, PricingServiceImpl, ReadableFinalPricePopulator, ProductPriceUtils +1 |

## PublicConfigsApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/PublicConfigsApi.java`
public store configuration flags for the storefront.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/config` | [`getConfig`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/PublicConfigsApi.java#L37) (line 37) |  | MERCHANT_CONFIGURATION |  | MerchantConfigurationFacade, MerchantConfigurationFacadeImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl, MerchantConfigurationRepository |

## ReferencesApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java` — Get system Language, Country and Currency objects
countries, zones, languages, currencies and measures.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/country` | [`getCountry`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L74) (line 74) |  | COUNTRY, MERCHANT_STORE |  | StoreFacade, StoreFacadeImpl, CountryFacade, CountryFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl +5 |
| GET | `/api/v1/currency` | [`getCurrency`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L92) (line 92) |  | CURRENCY |  | CurrencyFacade, CurrencyFacadeImpl, CurrencyService, SalesManagerEntityServiceImpl |
| GET | `/api/v1/languages` | [`getLanguages`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L62) (line 62) |  | LANGUAGE |  | LanguageFacade, LanguageFacadeImpl, LanguageService, LanguageServiceImpl, CacheUtils, SalesManagerEntityServiceImpl |
| GET | `/api/v1/measures` | [`measures`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L97) (line 97) |  |  |  |  |
| GET | `/api/v1/zones` | [`getZones`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/references/ReferencesApi.java#L80) (line 80) |  | MERCHANT_STORE, ZONE |  | StoreFacade, StoreFacadeImpl, ZoneFacade, ZoneFacadeImpl, MerchantStoreService, MerchantStoreServiceImpl +6 |

## ResetCustomerPasswordApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java`
customer password reset through an emailed token.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/customer/password/reset/request` | [`passwordResetRequest`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java#L55) (line 55) | CUSTOMER, CUSTOMER_ATTRIBUTE | MERCHANT_CONFIGURATION | AmazonSimpleEmailService, Configuration, JavaMailSender | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, DateUtil, FilePathUtils +21 |
| POST | `/api/v1/customer/{store}/password/{token}` | [`changePassword`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java#L105) (line 105) | CUSTOMER, CUSTOMER_ATTRIBUTE |  |  | CustomerFacade, CustomerFacadeImpl, CustomerService, SalesManagerEntityServiceImpl, CustomerServiceImpl, DateUtil +1 |
| GET | `/api/v1/customer/{store}/reset/{token}` | [`passwordResetVerify`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/customer/ResetCustomerPasswordApi.java#L75) (line 75) |  | CUSTOMER |  | CustomerFacade, CustomerFacadeImpl, CustomerService, CustomerServiceImpl, DateUtil, CustomerRepository |

## ResetUserPasswordApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java`
admin user password reset through an emailed token.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/user/password/reset/request` | [`passwordResetRequest`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java#L57) (line 57) | USERS | MERCHANT_CONFIGURATION | AmazonSimpleEmailService, Configuration, JavaMailSender | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, DateUtil, FilePathUtils +20 |
| POST | `/api/v1/user/{store}/password/{token}` | [`changePassword`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java#L109) (line 109) | USERS |  |  | UserFacade, UserFacadeImpl, UserService, SalesManagerEntityServiceImpl, UserServiceImpl, DateUtil +1 |
| GET | `/api/v1/user/{store}/reset/{token}` | [`passwordResetVerify`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/ResetUserPasswordApi.java#L80) (line 80) |  | USERS |  | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, DateUtil, UserRepository |

## RestErrorHandler
`sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java`
turns exceptions into JSON error bodies and HTTP codes.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| ANY | `/` | [`handleServiceException`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L24) (line 24) |  |  |  |  |
| ANY | `/` | [`handleServiceException`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L43) (line 43) |  |  |  | ServiceRuntimeException |
| ANY | `/` | [`handleServiceException`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L57) (line 57) |  |  |  | ConversionRuntimeException |
| ANY | `/` | [`handleServiceException`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L67) (line 67) |  |  |  | ResourceNotFoundException |
| ANY | `/` | [`handleServiceException`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L78) (line 78) |  |  |  | UnauthorizedException |
| ANY | `/` | [`handleRestApiException`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java#L89) (line 89) |  |  |  | RestApiException |

## SearchApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/search/SearchApi.java` — Api for searching shopizer catalog based on search term when filtering products based on product attribute is required, see /api/v1/product
product search and autocomplete.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/search` | [`search`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/search/SearchApi.java#L47) (line 47) |  |  | SearchModule | SearchFacade, SearchFacadeImpl, SearchService, SearchServiceImpl, CoreConfiguration |
| POST | `/api/v1/search/autocomplete` | [`autocomplete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/search/SearchApi.java#L62) (line 62) |  |  | SearchModule | SearchFacade, SearchFacadeImpl, SearchService, SearchServiceImpl, CoreConfiguration |

## SearchToolsApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/SearchToolsApi.java` — Searching and indexing products
admin trigger to rebuild the search index.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/system/search/index` | [`contact`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/system/SearchToolsApi.java#L51) (line 51) |  | LANGUAGE, PERMISSION, PRODUCT, USERS | SearchModule | UserFacade, UserFacadeImpl, SearchFacade, SearchFacadeImpl, LanguageService, LanguageServiceImpl +20 |

## SecurityApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java` — Api for managing security
lists security groups and permissions.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/sec/private/groups` | [`groups`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java#L105) (line 105) |  | SM_GROUP |  | GroupService, SalesManagerEntityServiceImpl |
| GET | `/api/v1/sec/private/permissions` | [`permissions`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java#L87) (line 87) |  | PERMISSION |  | PermissionService, SalesManagerEntityServiceImpl |
| GET | `/api/v1/sec/private/{group}/permissions` | [`listPermissions`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/security/SecurityApi.java#L54) (line 54) |  | SM_GROUP |  | GroupService, GroupServiceImpl, GroupRepository |

## ShippingConfigurationApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java`
shipping modules, shipping origin and packages.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/modules/shipping` | [`shippingModules`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L174) (line 174) |  | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION |  | ShippingService, ShippingServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +6 |
| POST | `/api/v1/private/modules/shipping` | [`configure`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L246) (line 246) | MERCHANT_CONFIGURATION | MODULE_CONFIGURATION |  | ShippingService, ShippingServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +18 |
| GET | `/api/v1/private/modules/shipping/{code}` | [`shippingModule`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L203) (line 203) |  | MERCHANT_CONFIGURATION, MODULE_CONFIGURATION |  | ShippingService, ShippingServiceImpl, ModuleConfigurationService, ModuleConfigurationServiceImpl, CacheUtils, ModuleConfigurationRepository +6 |
| GET | `/api/v1/private/shipping/origin` | [`shippingOrigin`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L66) (line 66) |  | LANGUAGE, MERCHANT_STORE, PERMISSION, SHIPING_ORIGIN, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, ShippingOriginService +12 |
| POST | `/api/v1/private/shipping/origin` | [`saveShippingOrigin`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L80) (line 80) | SHIPING_ORIGIN | COUNTRY, LANGUAGE, MERCHANT_STORE, PERMISSION, USERS, ZONE |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, ShippingOriginService +19 |
| POST | `/api/v1/private/shipping/package` | [`createPackage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L123) (line 123) | MERCHANT_CONFIGURATION | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +16 |
| DELETE | `/api/v1/private/shipping/package/{code}` | [`deletePackage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L153) (line 153) | MERCHANT_CONFIGURATION | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +16 |
| GET | `/api/v1/private/shipping/package/{code}` | [`getPackage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L108) (line 108) |  | LANGUAGE, MERCHANT_CONFIGURATION, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +14 |
| PUT | `/api/v1/private/shipping/package/{code}` | [`updatePackage`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L138) (line 138) | MERCHANT_CONFIGURATION | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +16 |
| GET | `/api/v1/private/shipping/packages` | [`listPackages`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingConfigurationApi.java#L94) (line 94) |  | LANGUAGE, MERCHANT_CONFIGURATION, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, LanguageService +14 |

## ShippingExpeditionApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java`
shipping expedition settings and ship-to countries.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/shipping/expedition` | [`expedition`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java#L49) (line 49) |  | LANGUAGE, MERCHANT_CONFIGURATION, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, ShippingService +14 |
| POST | `/api/v1/private/shipping/expedition` | [`saveExpedition`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java#L74) (line 74) | MERCHANT_CONFIGURATION | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS |  | AuthorizationUtils, ShippingFacade, ShippingFacadeImpl, UserFacade, UserFacadeImpl, ShippingService +16 |
| GET | `/api/v1/shipping/country` | [`getCountry`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shipping/ShippingExpeditionApi.java#L65) (line 65) |  | COUNTRY, MERCHANT_CONFIGURATION |  | ShippingFacade, ShippingFacadeImpl, ShippingService, ShippingServiceImpl, MerchantConfigurationService, MerchantConfigurationServiceImpl +6 |

## ShopErrorController
`sm-shop/src/main/java/com/salesmanager/shop/store/controller/error/ShopErrorController.java`
catch-all `/error` handler.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/error` | [`handleCatchAllException`](../../sm-shop/src/main/java/com/salesmanager/shop/store/controller/error/ShopErrorController.java#L78) (line 78) |  |  |  |  |

## ShoppingCartApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java`
cart create, read, modify, item delete and promo codes.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/auth/customer/cart` | [`getByCustomer`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L251) (line 251) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | CUSTOMER, MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE | KieServices | CustomerFacade, CustomerFacadeImpl, ShoppingCartFacade, ShoppingCartFacadeImpl, CustomerService, CustomerServiceImpl +30 |
| GET | `/api/v1/auth/customer/{id}/cart` | [`getByCustomer`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L218) (line 218) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | CUSTOMER, MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE | KieServices | CustomerService, CustomerServiceImpl, CustomerFacade, CustomerFacadeImpl, ShoppingCartFacade, ShoppingCartFacadeImpl +30 |
| POST | `/api/v1/cart` | [`addToCart`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L75) (line 75) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE | KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ShoppingCartCalculationService, ShoppingCartCalculationServiceImpl +25 |
| GET | `/api/v1/cart/{code}` | [`getByCode`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L175) (line 175) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE | KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ReadableShoppingCartMapper, ShoppingCartRepository +27 |
| PUT | `/api/v1/cart/{code}` | [`modifyCart`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L87) (line 87) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE | KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ShoppingCartCalculationService, ShoppingCartCalculationServiceImpl +26 |
| POST | `/api/v1/cart/{code}/multi` | [`modifyCart`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L149) (line 149) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE | KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ShoppingCartCalculationService, ShoppingCartCalculationServiceImpl +26 |
| DELETE | `/api/v1/cart/{code}/product/{sku}` | [`deleteCartItem`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L286) (line 286) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE | KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, ShoppingCartItemRepository, ShoppingCartAttributeRepository +24 |
| POST | `/api/v1/cart/{code}/promo/{promo}` | [`modifyCart`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L118) (line 118) | SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM | MERCHANT_CONFIGURATION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, TAX_CLASS, TAX_RATE | KieServices | ShoppingCartFacade, ShoppingCartFacadeImpl, ShoppingCartService, ShoppingCartServiceImpl, SalesManagerEntityServiceImpl, ReadableShoppingCartMapper +27 |
| POST | `/api/v1/customers/{id}/cart` | [`addToCart`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/shoppingCart/ShoppingCartApi.java#L204) (line 204) |  |  |  |  |

## StoreContactRESTController
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java` — Rest services for sending contact
legacy v0 store read (returns null) and contact email.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/services/public/{store}` | [`store`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java#L61) (line 61) |  | LANGUAGE, MERCHANT_STORE |  | MerchantStoreService, MerchantStoreServiceImpl, LanguageService, LanguageServiceImpl, MerchantRepository, CacheUtils +1 |
| POST | `/services/public/{store}/contact` | [`contact`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/store/StoreContactRESTController.java#L107) (line 107) |  | LANGUAGE, MERCHANT_CONFIGURATION, MERCHANT_STORE | AmazonSimpleEmailService, Configuration, JavaMailSender | MerchantStoreService, MerchantStoreServiceImpl, LanguageService, LanguageServiceImpl, LocaleUtils, EmailTemplatesUtils +21 |

## SystemRESTController
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java` — Rest services for the system configuration
legacy v0 integration module import; optin endpoints do nothing.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/services/private/system/module` | [`createOrUpdateModule`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java#L58) (line 58) | MODULE_CONFIGURATION |  |  | ModuleConfigurationService, ModuleConfigurationServiceImpl, IntegrationModulesLoader, SalesManagerEntityServiceImpl, ModuleConfigurationRepository |
| POST | `/services/private/system/optin` | [`createOptin`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java#L87) (line 87) |  |  |  |  |
| DELETE | `/services/private/system/optin/{code}` | [`deleteOptin`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java#L110) (line 110) |  |  |  |  |
| POST | `/services/private/system/optin/{code}/customer` | [`createOptinCustomer`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v0/system/SystemRESTController.java#L133) (line 133) |  |  |  |  |

## TaxClassApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java` — Tax class management
tax classes.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| GET | `/api/v1/private/tax/class` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L91) (line 91) |  | TAX_CLASS |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, TaxClassRepository, ReadableTaxClassMapper |
| POST | `/api/v1/private/tax/class` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L57) (line 57) | TAX_CLASS |  |  | TaxFacade, TaxFacadeImpl, PersistableTaxClassMapper, TaxClassService, TaxClassServiceImpl, SalesManagerEntityServiceImpl +1 |
| GET | `/api/v1/private/tax/class/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L67) (line 67) |  | TAX_CLASS |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, TaxClassRepository |
| GET | `/api/v1/private/tax/class/{code}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L103) (line 103) |  | TAX_CLASS |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, ReadableTaxClassMapper, TaxClassRepository |
| DELETE | `/api/v1/private/tax/class/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L112) (line 112) | TAX_CLASS |  |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, TaxClassRepository, SalesManagerEntityServiceImpl |
| PUT | `/api/v1/private/tax/class/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxClassApi.java#L80) (line 80) | TAX_CLASS |  |  | TaxFacade, TaxFacadeImpl, TaxClassService, TaxClassServiceImpl, PersistableTaxClassMapper, TaxClassRepository +1 |

## TaxRatesApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java` — Tax class management
tax rates.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/tax/rate` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L57) (line 57) | TAX_RATE, TAX_RATE_DESCRIPTION | COUNTRY, LANGUAGE, TAX_CLASS, ZONE |  | TaxFacade, TaxFacadeImpl, TaxRateService, TaxRateServiceImpl, PersistableTaxRateMapper, TaxRateRepository +12 |
| GET | `/api/v1/private/tax/rate/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L67) (line 67) |  | TAX_RATE |  | TaxFacade, TaxFacadeImpl, TaxRateService, TaxRateServiceImpl, TaxRateRepository |
| DELETE | `/api/v1/private/tax/rate/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L112) (line 112) | TAX_RATE, TAX_RATE_DESCRIPTION |  |  | TaxFacade, TaxFacadeImpl, TaxRateService, TaxRateServiceImpl, TaxRateRepository |
| GET | `/api/v1/private/tax/rate/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L103) (line 103) |  | TAX_RATE |  | TaxFacade, TaxFacadeImpl, ReadableTaxRateMapper, TaxRateService, TaxRateServiceImpl, TaxRateRepository |
| PUT | `/api/v1/private/tax/rate/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L80) (line 80) | TAX_RATE, TAX_RATE_DESCRIPTION | COUNTRY, LANGUAGE, TAX_CLASS, ZONE |  | TaxFacade, TaxFacadeImpl, PersistableTaxRateMapper, TaxRateService, TaxRateServiceImpl, CountryService +13 |
| GET | `/api/v1/private/tax/rates` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/tax/TaxRatesApi.java#L91) (line 91) |  | TAX_RATE |  | TaxFacade, TaxFacadeImpl, TaxRateService, TaxRateServiceImpl, ReadableTaxRateMapper, TaxRateRepository |

## UserApi
`sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java` — Api for managing admin users
admin user management, enabling and password change.

| verb | path | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| POST | `/api/v1/private/user` | [`create`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L106) (line 106) | USERS | LANGUAGE, MERCHANT_STORE, PERMISSION, SM_GROUP |  | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +18 |
| GET | `/api/v1/private/user/profile` | [`getAuthUser`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L270) (line 270) |  | PERMISSION, USERS |  | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, ReadableUserPopulator, UserRepository +3 |
| POST | `/api/v1/private/user/unique` | [`exists`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L245) (line 245) |  | PERMISSION, USERS |  | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, ReadableUserPopulator, UserRepository +3 |
| DELETE | `/api/v1/private/user/{id}` | [`delete`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L222) (line 222) | USERS | LANGUAGE, MERCHANT_STORE, PERMISSION |  | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +10 |
| PUT | `/api/v1/private/user/{id}` | [`update`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L134) (line 134) | USERS | LANGUAGE, MERCHANT_STORE, PERMISSION, SM_GROUP |  | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, LanguageService, LanguageServiceImpl +16 |
| PATCH | `/api/v1/private/user/{id}/enabled` | [`updateEnabled`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L202) (line 202) | USERS | LANGUAGE, MERCHANT_STORE, PERMISSION |  | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +10 |
| PATCH | `/api/v1/private/user/{id}/password` | [`password`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L154) (line 154) | USERS |  |  | UserFacade, UserFacadeImpl, UserService, UserServiceImpl, SecurityFacade, SecurityFacadeImpl +2 |
| GET | `/api/v1/private/users` | [`list`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L166) (line 166) |  | LANGUAGE, MERCHANT_STORE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +12 |
| GET | `/api/v1/private/users/{id}` | [`get`](../../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/user/UserApi.java#L77) (line 77) |  | LANGUAGE, PERMISSION, USERS |  | UserFacade, UserFacadeImpl, LanguageService, LanguageServiceImpl, UserService, UserServiceImpl +8 |

## Other entry points (messages, schedules, startup)
| kind | detail | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| event | value=ApplicationReadyEvent.class | [`ShopApplicationConfiguration.applicationReadyCode`](../../sm-shop/src/main/java/com/salesmanager/shop/application/config/ShopApplicationConfiguration.java#L48) (sm-shop/src/main/java/com/salesmanager/shop/application/config/ShopApplicationConfiguration.java) |  |  |  |  |
| main |  | [`ShopApplication.main`](../../sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java#L11) (sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java) |  |  |  |  |
