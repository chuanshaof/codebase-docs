# Data model reference (every detail)
Read in order: [0-overview](../0-overview.md) > [1-architecture](../1-architecture.md) > [2-data-model](../2-data-model.md) > [3-flows](../3-flows.md) > [4-risks](../4-risks.md) | Look up: [5-api](../5-api.md) · [6-integrations](../6-integrations.md) | Readable summary of this page: one folder up.

92 entities (JPA). Relations are fields whose type names another entity.

| entity | table | repository | meaning |
|---|---|---|---|
| [AbstractUserConnection](#abstractuserconnection) | - (no @Table) | - | base class for a link to an outside login account (inferred) |
| [AbstractUserConnectionWithCompositeKey](#abstractuserconnectionwithcompositekey) | `USERCONNECTION` | - | outside login link identified by a combined key |
| [AuditSection](#auditsection) | - (no @Table) | - | creation and change details embedded in many records |
| [Billing](#billing) | - (no @Table) | - | billing name and address stored inside a customer or order |
| [catalog.Catalog](#catalog) | `CATALOG` | CatalogRepository, PageableCatalogRepository | a named selection of categories in a store |
| [CatalogCategoryEntry](#catalogcategoryentry) | `CATALOG_ENTRY` | CatalogEntryRepository, PageableCatalogEntryRepository | places one category in one catalog |
| [category.Category](#category) | `CATEGORY` | CategoryRepository, PageableCategoryRepository, PageableProductAttributeRepository | a node in a store's product category tree |
| [category.CategoryDescription](#categorydescription) | `CATEGORY_DESCRIPTION` | CategoryDescriptionRepository | translated name, URL and search text of a category |
| [content.Content](#content) | `CONTENT` | ContentRepository | a page or content box of a store |
| [content.ContentDescription](#contentdescription) | `CONTENT_DESCRIPTION` | - | translated text and URL of a page or box |
| [Country](#country) | `COUNTRY` | CountryRepository | a country, with its zones |
| [CountryDescription](#countrydescription) | `COUNTRY_DESCRIPTION` | - | translated name of a country |
| [CredentialsReset](#credentialsreset) | - (no @Table) | - | password reset request data stored with a customer or user |
| [CreditCard](#creditcard) | - (no @Table) | - | card details embedded in an order |
| [Currency](#currency) | `CURRENCY` | CurrencyRepository | a currency that stores can use |
| [customer.Customer](#customer) | `CUSTOMER` | CustomerRepository | a shopper of one store, with login and addresses |
| [attribute.CustomerAttribute](#customerattribute) | `CUSTOMER_ATTRIBUTE` | CustomerAttributeRepository | a customer's answer to a custom question |
| [optin.CustomerOptin](#customeroptin) | `CUSTOMER_OPTIN` | CustomerOptinRepository | one person's sign-up, for example to a newsletter |
| [attribute.CustomerOption](#customeroption) | `CUSTOMER_OPTION` | CustomerOptionRepository | a custom question that a store asks its customers |
| [attribute.CustomerOptionDescription](#customeroptiondescription) | `CUSTOMER_OPTION_DESC` | - | translated text of a customer question |
| [CustomerOptionSet](#customeroptionset) | `CUSTOMER_OPTION_SET` | CustomerOptionSetRepository | links a customer question to a possible answer |
| [attribute.CustomerOptionValue](#customeroptionvalue) | `CUSTOMER_OPTION_VALUE` | CustomerOptionValueRepository | a possible answer to a customer question |
| [attribute.CustomerOptionValueDescription](#customeroptionvaluedescription) | `CUSTOMER_OPT_VAL_DESCRIPTION` | - | translated text of a possible answer |
| [CustomerReview](#customerreview) | `CUSTOMER_REVIEW` | CustomerReviewRepository | a rating that one customer gives another |
| [CustomerReviewDescription](#customerreviewdescription) | `CUSTOMER_REVIEW_DESCRIPTION` | - | translated text of a customer review |
| [Delivery](#delivery) | - (no @Table) | - | delivery name and address stored inside other records |
| [DigitalProduct](#digitalproduct) | `PRODUCT_DIGITAL` | DigitalProductRepository | the downloadable file that belongs to a product |
| [FileHistory](#filehistory) | `FILE_HISTORY` | - | size, dates and download count of a store's file |
| [GeoZone](#geozone) | `GEOZONE` | - | a group of countries |
| [GeoZoneDescription](#geozonedescription) | `GEOZONE_DESCRIPTION` | - | translated name of a group of countries |
| [Group](#group) | `SM_GROUP` | GroupRepository | a group of users with the same permissions |
| [IntegrationModule](#integrationmodule) | `MODULE_CONFIGURATION` | ModuleConfigurationRepository | an available payment or shipping module and its settings template |
| [Language](#language) | `LANGUAGE` | LanguageRepository | a language that stores can use |
| [manufacturer.Manufacturer](#manufacturer) | `MANUFACTURER` | ManufacturerRepository, PageableManufacturerRepository | a brand or maker of products |
| [manufacturer.ManufacturerDescription](#manufacturerdescription) | `MANUFACTURER_DESCRIPTION` | - | translated name and link of a manufacturer |
| [MerchantConfiguration](#merchantconfiguration) | `MERCHANT_CONFIGURATION` | MerchantConfigurationRepository | one setting of a store, stored as key and value |
| [MerchantLog](#merchantlog) | `MERCHANT_LOG` | MerchantLogRepository | a log message about a store and module |
| [MerchantStore](#merchantstore) | `MERCHANT_STORE` | PageContentRepository, MerchantRepository, PageableMerchantRepository | a shop; almost all other data belongs to one |
| [optin.Optin](#optin) | `OPTIN` | OptinRepository | a type of sign-up that a store offers |
| [Optionable](#optionable) | - (no @Table) | - | marks things that carry an option and value (inferred) |
| [order.Order](#order) | `ORDERS` | OrderRepository | a completed purchase, with copied addresses and totals |
| [OrderAccount](#orderaccount) | `ORDER_ACCOUNT` | OrderAccountRepository | recurring billing account linked to an order (inferred) |
| [OrderAccountProduct](#orderaccountproduct) | `ORDER_ACCOUNT_PRODUCT` | - | one product billed through an order account |
| [attributes.OrderAttribute](#orderattribute) | `ORDER_ATTRIBUTE` | - | an extra key and value stored with an order |
| [orderproduct.OrderProduct](#orderproduct) | `ORDER_PRODUCT` | OrderProductRepository | one order line, with copied product name and SKU |
| [OrderProductAttribute](#orderproductattribute) | `ORDER_PRODUCT_ATTRIBUTE` | - | an option chosen for an order line, copied at purchase |
| [OrderProductDownload](#orderproductdownload) | `ORDER_PRODUCT_DOWNLOAD` | OrderProductDownloadRepository | a file the buyer can download, with limits |
| [OrderProductPrice](#orderproductprice) | `ORDER_PRODUCT_PRICE` | - | the price copied to an order line |
| [orderstatus.OrderStatusHistory](#orderstatushistory) | `ORDER_STATUS_HISTORY` | OrderStatusHistoryRepository | one status change of an order, with a comment |
| [order.OrderTotal](#ordertotal) | `ORDER_TOTAL` | OrderTotalRepository | one line of an order's total, such as tax |
| [Permission](#permission) | `PERMISSION` | PermissionRepository | a single right that groups can have |
| [product.Product](#product) | `PRODUCT` | ProductRepository | an item that a store sells |
| [attribute.ProductAttribute](#productattribute) | `PRODUCT_ATTRIBUTE` | ProductAttributeRepository | one option value attached to a product, with extra price |
| [ProductAvailability](#productavailability) | `PRODUCT_AVAILABILITY` | PageableProductAvailabilityRepository, ProductAvailabilityRepository | stock of a product or variant, with its prices |
| [description.ProductDescription](#productdescription) | `PRODUCT_DESCRIPTION` | - | translated name, text and URL of a product |
| [ProductDimensions](#productdimensions) | - (no @Table) | - | size and weight embedded in a stock record |
| [ProductImage](#productimage) | `PRODUCT_IMAGE` | ProductImageRepository | an image or video link of a product |
| [ProductImageDescription](#productimagedescription) | `PRODUCT_IMAGE_DESCRIPTION` | - | translated alternative text of a product image |
| [ProductOption](#productoption) | `PRODUCT_OPTION` | PageableProductOptionRepository, ProductOptionRepository | a reusable choice, such as size or colour |
| [attribute.ProductOptionDescription](#productoptiondescription) | `PRODUCT_OPTION_DESC` | - | translated name of a product option |
| [ProductOptionSet](#productoptionset) | `PRODUCT_OPTION_SET` | ProductOptionSetRepository | an option and its values, offered for product types |
| [attribute.ProductOptionValue](#productoptionvalue) | `PRODUCT_OPTION_VALUE` | PageableProductOptionValueRepository, ProductOptionValueRepository | one value of an option, such as red |
| [attribute.ProductOptionValueDescription](#productoptionvaluedescription) | `PRODUCT_OPTION_VALUE_DESCRIPTION` | - | translated name of an option value |
| [price.ProductPrice](#productprice) | `PRODUCT_PRICE` | ProductPriceRepository | a price of a stock record, with optional special price |
| [price.ProductPriceDescription](#productpricedescription) | `PRODUCT_PRICE_DESCRIPTION` | - | translated text shown with a price |
| [ProductRelationship](#productrelationship) | `PRODUCT_RELATIONSHIP` | ProductRelationshipRepository | links related products, or puts products in a named group |
| [ProductReview](#productreview) | `PRODUCT_REVIEW` | ProductReviewRepository | a customer's rating of a product |
| [ProductReviewDescription](#productreviewdescription) | `PRODUCT_REVIEW_DESCRIPTION` | - | translated text of a product review |
| [ProductType](#producttype) | `PRODUCT_TYPE` | PageableProductTypeRepository, ProductTypeRepository | a kind of product, such as general or service |
| [type.ProductTypeDescription](#producttypedescription) | `PRODUCT_TYPE_DESCRIPTION` | - | translated name of a product type |
| [variant.ProductVariant](#productvariant) | `PRODUCT_VARIANT` | PageableProductVariantRepositoty, ProductVariantRepository | a sellable version of a product, with its own SKU |
| [variant.ProductVariantGroup](#productvariantgroup) | `PRODUCT_VARIANT_GROUP` | PageableProductVariantGroupRepository, ProductVariantGroupRepository | variants of a product that share images |
| [ProductVariantImage](#productvariantimage) | `PRODUCT_VAR_IMAGE` | ProductVariantImageRepository | an image shared by a group of variants |
| [ProductVariantImageDescription](#productvariantimagedescription) | `PRODUCT_VAR_IMAGE_DESCRIPTION` | - | translated alternative text of a variant image |
| [ProductVariation](#productvariation) | `PRODUCT_VARIATION` | PageableProductVariationRepository, ProductVariationRepository | a reusable pair of one option and one value |
| [Quote](#quote) | `SHIPPING_QUOTE` | ShippingQuoteRepository | a shipping price offered for a cart or order |
| [RemoteUser](#remoteuser) | - (no @Table) | - | a user known from an outside login service (inferred) |
| [ShippingOrigin](#shippingorigin) | `SHIPING_ORIGIN` | ShippingOriginRepository | the address a store ships from |
| [shoppingcart.ShoppingCart](#shoppingcart) | `SHOPPING_CART` | ShoppingCartRepository | a shopper's open cart, found by its code |
| [ShoppingCartAttributeItem](#shoppingcartattributeitem) | `SHOPPING_CART_ATTR_ITEM` | ShoppingCartAttributeRepository | an option chosen for a cart item |
| [shoppingcart.ShoppingCartItem](#shoppingcartitem) | `SHOPPING_CART_ITEM` | ShoppingCartItemRepository | one product and its quantity in a cart |
| [SystemConfiguration](#systemconfiguration) | `SYSTEM_CONFIGURATION` | SystemConfigurationRepository | one setting of the whole system |
| [SystemNotification](#systemnotification) | `SYSTEM_NOTIFICATION` | SystemNotificationRepository | a dated message for a store or user |
| [TaxClass](#taxclass) | `TAX_CLASS` | TaxClassRepository | a tax category given to products |
| [TaxRate](#taxrate) | `TAX_RATE` | TaxRateRepository | a tax percentage for a class and place |
| [taxrate.TaxRateDescription](#taxratedescription) | `TAX_RATE_DESCRIPTION` | - | translated name of a tax rate |
| [Transaction](#transaction) | `SM_TRANSACTION` | TransactionRepository | one payment step, such as authorize, capture or refund |
| [user.User](#user) | `USERS` | PageableUserRepository, UserRepository | a staff member who manages a store |
| [UserConnection](#userconnection) | `UserConnection` | - | a customer's link to an outside login account (inferred) |
| [UserConnectionPK](#userconnectionpk) | - (no @Table) | - | the combined key of an outside login link |
| [Zone](#zone) | `ZONE` | ZoneRepository | a state or province of a country |
| [ZoneDescription](#zonedescription) | `ZONE_DESCRIPTION` | - | translated name of a zone |

## AbstractUserConnection
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/AbstractUserConnection.java`
base class for a link to an outside login account (inferred)
- fields: accessToken: String, displayName: String, expireTime: Long, imageUrl: String, profileUrl: String, userRank: int, refreshToken: String, secret: String

## AbstractUserConnectionWithCompositeKey
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/AbstractUserConnectionWithCompositeKey.java`, table `USERCONNECTION`
outside login link identified by a combined key
- fields: primaryKey: UserConnectionPK
- relations: primaryKey -> UserConnectionPK

## AuditSection
`sm-core-model/src/main/java/com/salesmanager/core/model/common/audit/AuditSection.java`
creation and change details embedded in many records
- fields: dateCreated: Date, dateModified: Date, modifiedBy: String

## Billing
`sm-core-model/src/main/java/com/salesmanager/core/model/common/Billing.java`
billing name and address stored inside a customer or order
- fields: lastName: String, firstName: String, company: String, address: String, city: String, postalCode: String, telephone: String, state: String, longitude: String, latitude: String, country: Country, zone: Zone
- relations: country -> Country, zone -> Zone

## Catalog
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/catalog/Catalog.java`, table `CATALOG` — Allows grouping products and category Catalog - category 1 - category 2 - product 1 - product 2 - product 3 - product 4
a named selection of categories in a store
- fields: id: Long, auditSection: AuditSection, entry: Set<CatalogCategoryEntry>, merchantStore: MerchantStore, visible: boolean, defaultCatalog: boolean, code: String, sortOrder: Integer
- relations: auditSection -> AuditSection, entry -> CatalogCategoryEntry, merchantStore -> MerchantStore
- CatalogRepository queries: `existsByCode`, `findByCode`, `findById`
- PageableCatalogRepository queries: `listByStore`

## CatalogCategoryEntry
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/catalog/CatalogCategoryEntry.java`, table `CATALOG_ENTRY`
places one category in one catalog
- fields: auditSection: AuditSection, id: Long, category: Category, catalog: Catalog, visible: boolean
- relations: auditSection -> AuditSection, category -> Category, catalog -> Catalog
- PageableCatalogEntryRepository queries: `listByCatalog`

## Category
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/category/Category.java`, table `CATEGORY`
a node in a store's product category tree
- fields: id: Long, auditSection: AuditSection, descriptions: Set<CategoryDescription>, merchantStore: MerchantStore, parent: Category, categories: List<Category>, categoryImage: String, sortOrder: Integer, categoryStatus: boolean, visible: boolean, depth: Integer, lineage: String, featured: boolean, code: String
- relations: auditSection -> AuditSection, descriptions -> CategoryDescription, merchantStore -> MerchantStore
- CategoryRepository queries: `count`, `find`, `findByCode`, `findByCode`, `findByCodes`, `findByDepth`, `findByDepth`, `findByDepthFilterByFeatured`, `findByFriendlyUrl`, `findById`, `findById`, `findById`, `findByIdAndLanguage`, `findByIdAndStore`, `findByIds`, `findByLineage`, `findByLineage`, `findByName`, `findByParent`, `findByStore`, `findByStore`, `findOne`, `listByFriendlyUrl`
- PageableCategoryRepository queries: `listByStore`
- PageableProductAttributeRepository queries: `findByProductId`, `findByProductId`

## CategoryDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/category/CategoryDescription.java`, table `CATEGORY_DESCRIPTION`
translated name, URL and search text of a category
- fields: category: Category, seUrl: String, categoryHighlight: String, metatagTitle: String, metatagKeywords: String, metatagDescription: String
- relations: category -> Category
- CategoryDescriptionRepository queries: `listByCategoryId`

## Content
`sm-core-model/src/main/java/com/salesmanager/core/model/content/Content.java`, table `CONTENT`
a page or content box of a store
- fields: id: Long, auditSection: AuditSection, descriptions: List<ContentDescription>, merchantStore: MerchantStore, code: String, visible: boolean, linkToMenu: boolean, contentPosition: ContentPosition, contentType: ContentType, sortOrder: Integer, productGroup: String
- relations: auditSection -> AuditSection, descriptions -> ContentDescription, merchantStore -> MerchantStore
- contentPosition values: LEFT, RIGHT
- contentType values: BOX, PAGE, SECTION
- ContentRepository queries: `findByCode`, `findByCode`, `findByCodeAndType`, `findByCodeLike`, `findByIdAndLanguage`, `findByType`, `findByType`, `findByTypes`, `findByTypes`, `findOne`

## ContentDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/content/ContentDescription.java`, table `CONTENT_DESCRIPTION`
translated text and URL of a page or box
- fields: content: Content, seUrl: String, metatagKeywords: String, metatagTitle: String, metatagDescription: String
- relations: content -> Content

## Country
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/country/Country.java`, table `COUNTRY`
a country, with its zones
- fields: id: Integer, descriptions: Set<CountryDescription>, zones: Set<Zone>, geoZone: GeoZone, supported: boolean, isoCode: String, name: String (not stored)
- relations: descriptions -> CountryDescription, zones -> Zone, geoZone -> GeoZone
- CountryRepository queries: `findByIsoCode`, `listByLanguage`, `listCountryZonesByLanguage`

## CountryDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/country/CountryDescription.java`, table `COUNTRY_DESCRIPTION`
translated name of a country
- fields: country: Country
- relations: country -> Country

## CredentialsReset
`sm-core-model/src/main/java/com/salesmanager/core/model/common/CredentialsReset.java`
password reset request data stored with a customer or user
- fields: credentialsRequest: String, credentialsRequestExpiry: Date

## CreditCard
`sm-core-model/src/main/java/com/salesmanager/core/model/order/payment/CreditCard.java`
card details embedded in an order
- fields: cardType: CreditCardType, ccOwner: String, ccNumber: String, ccExpires: String, ccCvv: String
- cardType values: AMEX, VISA, MASTERCARD, DINERS, DISCOVERY

## Currency
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/currency/Currency.java`, table `CURRENCY`
a currency that stores can use
- fields: id: Long, currency: java.util.Currency, supported: Boolean, code: String, name: String
- CurrencyRepository queries: `getByCode`

## Customer
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/Customer.java`, table `CUSTOMER`
a shopper of one store, with login and addresses
- fields: id: Long, auditSection: AuditSection, attributes: Set<CustomerAttribute>, gender: CustomerGender, dateOfBirth: Date, emailAddress: String, nick: String, company: String, password: String, anonymous: boolean, customerReviewAvg: BigDecimal, customerReviewCount: Integer, provider: String, defaultLanguage: Language, reviews: List<ProductReview>, merchantStore: MerchantStore, delivery: Delivery, billing: Billing, groups: List<Group>, showCustomerStateList: String (not stored), showBillingStateList: String (not stored), showDeliveryStateList: String (not stored), credentialsResetRequest: CredentialsReset
- relations: auditSection -> AuditSection, attributes -> CustomerAttribute, defaultLanguage -> Language, reviews -> ProductReview, merchantStore -> MerchantStore, delivery -> Delivery, billing -> Billing, groups -> Group, credentialsResetRequest -> CredentialsReset
- gender values: M, F
- CustomerRepository queries: `findByName`, `findByNick`, `findByNick`, `findByNick`, `findByResetPasswordToken`, `findByStore`, `findOne`

## CustomerAttribute
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerAttribute.java`, table `CUSTOMER_ATTRIBUTE`
a customer's answer to a custom question
- fields: id: Long, customerOption: CustomerOption, customerOptionValue: CustomerOptionValue, textValue: String, customer: Customer
- relations: customerOption -> CustomerOption, customerOptionValue -> CustomerOptionValue, customer -> Customer
- CustomerAttributeRepository queries: `findByCustomerId`, `findByOptionId`, `findByOptionId`, `findByOptionValueId`, `findOne`

## CustomerOptin
`sm-core-model/src/main/java/com/salesmanager/core/model/system/optin/CustomerOptin.java`, table `CUSTOMER_OPTIN` — Optin defines optin campaigns for the system.
one person's sign-up, for example to a newsletter
- fields: id: Long, optinDate: Date, optin: Optin, merchantStore: MerchantStore, firstName: String, lastName: String, email: String, value: String
- relations: optin -> Optin, merchantStore -> MerchantStore
- CustomerOptinRepository queries: `findByCode`, `findByMerchantAndCodeAndEmail`

## CustomerOption
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOption.java`, table `CUSTOMER_OPTION`
a custom question that a store asks its customers
- fields: id: Long, sortOrder: Integer, customerOptionType: String, code: String, active: boolean, publicOption: boolean, descriptions: Set<CustomerOptionDescription>, descriptionsList: List<CustomerOptionDescription> (not stored), merchantStore: MerchantStore
- relations: descriptions -> CustomerOptionDescription, merchantStore -> MerchantStore
- CustomerOptionRepository queries: `findByCode`, `findByStore`, `findOne`

## CustomerOptionDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionDescription.java`, table `CUSTOMER_OPTION_DESC`
translated text of a customer question
- fields: customerOption: CustomerOption, customerOptionComment: String
- relations: customerOption -> CustomerOption

## CustomerOptionSet
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionSet.java`, table `CUSTOMER_OPTION_SET`
links a customer question to a possible answer
- fields: id: Long, customerOption: CustomerOption, customerOptionValue: CustomerOptionValue, sortOrder: Integer
- relations: customerOption -> CustomerOption, customerOptionValue -> CustomerOptionValue
- CustomerOptionSetRepository queries: `findByOptionId`, `findByOptionValueId`, `findByStore`, `findOne`

## CustomerOptionValue
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionValue.java`, table `CUSTOMER_OPTION_VALUE`
a possible answer to a customer question
- fields: id: Long, sortOrder: Integer, customerOptionValueImage: String, code: String, descriptions: Set<CustomerOptionValueDescription>, descriptionsList: List<CustomerOptionValueDescription> (not stored), merchantStore: MerchantStore
- relations: descriptions -> CustomerOptionValueDescription, merchantStore -> MerchantStore
- CustomerOptionValueRepository queries: `findByCode`, `findByStore`, `findOne`

## CustomerOptionValueDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionValueDescription.java`, table `CUSTOMER_OPT_VAL_DESCRIPTION`
translated text of a possible answer
- fields: customerOptionValue: CustomerOptionValue
- relations: customerOptionValue -> CustomerOptionValue

## CustomerReview
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/review/CustomerReview.java`, table `CUSTOMER_REVIEW`
a rating that one customer gives another
- fields: id: Long, audit: AuditSection, reviewRating: Double, reviewRead: Long, reviewDate: Date, status: Integer, customer: Customer, reviewedCustomer: Customer, descriptions: Set<CustomerReviewDescription>
- relations: audit -> AuditSection, customer -> Customer, reviewedCustomer -> Customer, descriptions -> CustomerReviewDescription
- CustomerReviewRepository queries: `findByRevieweAndReviewed`, `findByReviewed`, `findByReviewer`, `findOne`

## CustomerReviewDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/review/CustomerReviewDescription.java`, table `CUSTOMER_REVIEW_DESCRIPTION`
translated text of a customer review
- fields: customerReview: CustomerReview
- relations: customerReview -> CustomerReview

## Delivery
`sm-core-model/src/main/java/com/salesmanager/core/model/common/Delivery.java`
delivery name and address stored inside other records
- fields: lastName: String, firstName: String, company: String, address: String, city: String, postalCode: String, state: String, telephone: String, country: Country, zone: Zone, latitude: String (not stored), longitude: String (not stored)
- relations: country -> Country, zone -> Zone

## DigitalProduct
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/file/DigitalProduct.java`, table `PRODUCT_DIGITAL` — Representation of a digital product
the downloadable file that belongs to a product
- fields: id: Long, product: Product, productFileName: String
- relations: product -> Product
- DigitalProductRepository queries: `findByProduct`, `findOne`

## FileHistory
`sm-core-model/src/main/java/com/salesmanager/core/model/order/filehistory/FileHistory.java`, table `FILE_HISTORY`
size, dates and download count of a store's file
- fields: id: Long, store: MerchantStore, fileId: Long, filesize: Integer, dateAdded: Date, dateDeleted: Date, accountedDate: Date, downloadCount: Integer
- relations: store -> MerchantStore

## GeoZone
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/geozone/GeoZone.java`, table `GEOZONE`
a group of countries
- fields: id: Long, descriptions: List<GeoZoneDescription>, countries: List<Country>, name: String, code: String
- relations: descriptions -> GeoZoneDescription, countries -> Country

## GeoZoneDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/geozone/GeoZoneDescription.java`, table `GEOZONE_DESCRIPTION`
translated name of a group of countries
- fields: geoZone: GeoZone
- relations: geoZone -> GeoZone

## Group
`sm-core-model/src/main/java/com/salesmanager/core/model/user/Group.java`, table `SM_GROUP`
a group of users with the same permissions
- fields: id: Integer, groupType: GroupType, groupName: String, permissions: Set<Permission>, auditSection: AuditSection
- relations: permissions -> Permission, auditSection -> AuditSection
- groupType values: ADMIN, CUSTOMER
- GroupRepository queries: `findAll`, `findByGroupName`, `findById`, `findByIds`, `findByNames`, `findByPermissions`, `findByType`

## IntegrationModule
`sm-core-model/src/main/java/com/salesmanager/core/model/system/IntegrationModule.java`, table `MODULE_CONFIGURATION`
an available payment or shipping module and its settings template
- fields: id: Long, module: String, code: String, regions: String, configuration: String, configDetails: String, type: String, image: String, customModule: boolean, regionsSet: Set<String> (not stored), binaryImage: String (not stored), moduleConfigs: Map<String, ModuleConfig> (not stored), details: Map<String, String> (not stored), configurable: String (not stored), auditSection: AuditSection
- relations: auditSection -> AuditSection
- ModuleConfigurationRepository queries: `findByCode`, `findByModule`

## Language
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/language/Language.java`, table `LANGUAGE`
a language that stores can use
- fields: id: Integer, auditSection: AuditSection, code: String, sortOrder: Integer, storesDefaultLanguage: List<MerchantStore>, stores: List<MerchantStore>
- relations: auditSection -> AuditSection, storesDefaultLanguage -> MerchantStore, stores -> MerchantStore
- LanguageRepository queries: `findByCode`

## Manufacturer
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/manufacturer/Manufacturer.java`, table `MANUFACTURER`
a brand or maker of products
- fields: id: Long, auditSection: AuditSection, descriptions: Set<ManufacturerDescription>, image: String, order: Integer, merchantStore: MerchantStore, code: String
- relations: auditSection -> AuditSection, descriptions -> ManufacturerDescription, merchantStore -> MerchantStore
- ManufacturerRepository queries: `count`, `countByProduct`, `findByCategoriesAndLanguage`, `findByCodeAndMerchandStore`, `findByProductInCategoryId`, `findByStore`, `findByStore`, `findByStoreAndLanguage`, `findOne`
- PageableManufacturerRepository queries: `findByStore`, `findByStore`

## ManufacturerDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/manufacturer/ManufacturerDescription.java`, table `MANUFACTURER_DESCRIPTION`
translated name and link of a manufacturer
- fields: manufacturer: Manufacturer, url: String, urlClicked: Integer, dateLastClick: Date
- relations: manufacturer -> Manufacturer

## MerchantConfiguration
`sm-core-model/src/main/java/com/salesmanager/core/model/system/MerchantConfiguration.java`, table `MERCHANT_CONFIGURATION` — Merchant configuration information
one setting of a store, stored as key and value
- fields: id: Long, merchantStore: MerchantStore, auditSection: AuditSection, key: String, active: Boolean, value: String, merchantConfigurationType: MerchantConfigurationType
- relations: merchantStore -> MerchantStore, auditSection -> AuditSection
- merchantConfigurationType values: INTEGRATION, SHOP, CONFIG, SOCIAL
- MerchantConfigurationRepository queries: `findByMerchantStore`, `findByMerchantStoreAndKey`, `findByMerchantStoreAndType`

## MerchantLog
`sm-core-model/src/main/java/com/salesmanager/core/model/system/MerchantLog.java`, table `MERCHANT_LOG`
a log message about a store and module
- fields: id: Long, store: MerchantStore, module: String, log: String
- relations: store -> MerchantStore
- MerchantLogRepository queries: `findByStore`

## MerchantStore
`sm-core-model/src/main/java/com/salesmanager/core/model/merchant/MerchantStore.java`, table `MERCHANT_STORE`
a shop; almost all other data belongs to one
- fields: id: Integer, auditSection: AuditSection, parent: MerchantStore, stores: Set<MerchantStore>, retailer: Boolean, storename: String, code: String, lineage: String, storephone: String, storeaddress: String, storecity: String, storepostalcode: String, country: Country, zone: Zone, storestateprovince: String, weightunitcode: String, seizeunitcode: String, inBusinessSince: Date, dateBusinessSince: String (not stored), defaultLanguage: Language, languages: List<Language>, useCache: boolean, storeTemplate: String, invoiceTemplate: String, domainName: String, continueshoppingurl: String, storeEmailAddress: String, storeLogo: String, currency: Currency, currencyFormatNational: boolean
- relations: auditSection -> AuditSection, country -> Country, zone -> Zone, defaultLanguage -> Language, languages -> Language, currency -> Currency
- PageContentRepository queries: `findByContentType`, `findByContentType`
- MerchantRepository queries: `existsByCode`, `findAllStoreCodeNameEmail`, `findAllStoreNames`, `findAllStoreNames`, `findAllStoreNames`, `findByCode`, `getById`, `getByParent`, `listByGroup`
- PageableMerchantRepository queries: `listAll`, `listAllRetailers`, `listByGroup`, `listByStore`, `listChilds`

## Optin
`sm-core-model/src/main/java/com/salesmanager/core/model/system/optin/Optin.java`, table `OPTIN` — Optin defines optin campaigns for the system.
a type of sign-up that a store offers
- fields: id: Long, startDate: Date, endDate: Date, optinType: OptinType, merchant: MerchantStore, code: String, description: String
- relations: merchant -> MerchantStore
- optinType values: NEWSLETTER, PROMOTIONS
- OptinRepository queries: `findByMerchant`, `findByMerchantAndCode`, `findByMerchantAndType`

## Optionable
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/Optionable.java`
marks things that carry an option and value (inferred)
- fields: 

## Order
`sm-core-model/src/main/java/com/salesmanager/core/model/order/Order.java`, table `ORDERS`
a completed purchase, with copied addresses and totals
- fields: id: Long, status: OrderStatus, lastModified: Date, customerId: Long, datePurchased: Date, orderDateFinished: Date, currencyValue: BigDecimal, total: BigDecimal, ipAddress: String, shoppingCartCode: String, channel: OrderChannel, orderType: OrderType, paymentType: PaymentType, paymentModuleCode: String, shippingModuleCode: String, customerAgreement: Boolean, confirmedAddress: Boolean, delivery: Delivery, billing: Billing, creditCard: CreditCard, currency: Currency, locale: Locale, merchant: MerchantStore, orderProducts: Set<OrderProduct>, orderTotal: Set<OrderTotal>, orderHistory: Set<OrderStatusHistory>, orderAttributes: Set<OrderAttribute>, customerEmailAddress: String
- relations: delivery -> Delivery, billing -> Billing, creditCard -> CreditCard, currency -> Currency, merchant -> MerchantStore, orderProducts -> OrderProduct, orderTotal -> OrderTotal, orderHistory -> OrderStatusHistory, orderAttributes -> OrderAttribute
- status values: ORDERED, PROCESSED, DELIVERED, REFUNDED, CANCELED
- channel values: ONLINE, API
- orderType values: ORDER, BOOKING
- paymentType values: CREDITCARD, FREE, COD, MONEYORDER, PAYPAL, INVOICE, DIRECTBANK, PAYMENTPLAN, ACCOUNTCREDIT
- OrderRepository queries: `findOne`

## OrderAccount
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderaccount/OrderAccount.java`, table `ORDER_ACCOUNT`
recurring billing account linked to an order (inferred)
- fields: id: Long, order: Order, orderAccountStartDate: Date, orderAccountEndDate: Date, orderAccountBillDay: Integer, orderAccountProducts: Set<OrderAccountProduct>
- relations: order -> Order, orderAccountProducts -> OrderAccountProduct

## OrderAccountProduct
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderaccount/OrderAccountProduct.java`, table `ORDER_ACCOUNT_PRODUCT`
one product billed through an order account
- fields: orderAccountProductId: Long, orderAccount: OrderAccount, orderProduct: OrderProduct, orderAccountProductStartDate: Date, orderAccountProductEndDate: Date, orderAccountProductEot: Date, orderAccountProductAccountedDate: Date, orderAccountProductLastStatusDate: Date, orderAccountProductLastTransactionStatus: Integer, orderAccountProductPaymentFrequencyType: Integer, orderAccountProductStatus: Integer
- relations: orderAccount -> OrderAccount, orderProduct -> OrderProduct

## OrderAttribute
`sm-core-model/src/main/java/com/salesmanager/core/model/order/attributes/OrderAttribute.java`, table `ORDER_ATTRIBUTE` — Entity used for storing various attributes related to an Order
an extra key and value stored with an order
- fields: id: Long, key: String, value: String, order: Order
- relations: order -> Order

## OrderProduct
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProduct.java`, table `ORDER_PRODUCT`
one order line, with copied product name and SKU
- fields: id: Long, sku: String, productName: String, productQuantity: int, oneTimeCharge: BigDecimal, order: Order, orderAttributes: Set<OrderProductAttribute>, prices: Set<OrderProductPrice>, downloads: Set<OrderProductDownload>
- relations: order -> Order, orderAttributes -> OrderProductAttribute, prices -> OrderProductPrice, downloads -> OrderProductDownload

## OrderProductAttribute
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductAttribute.java`, table `ORDER_PRODUCT_ATTRIBUTE`
an option chosen for an order line, copied at purchase
- fields: id: Long, productAttributePrice: BigDecimal, productAttributeIsFree: boolean, productAttributeWeight: java.math.BigDecimal, orderProduct: OrderProduct, productOptionId: Long, productOptionValueId: Long, productAttributeName: String, productAttributeValueName: String
- relations: orderProduct -> OrderProduct

## OrderProductDownload
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductDownload.java`, table `ORDER_PRODUCT_DOWNLOAD`
a file the buyer can download, with limits
- fields: id: Long, orderProduct: OrderProduct, orderProductFilename: String, maxdays: Integer, downloadCount: Integer
- relations: orderProduct -> OrderProduct
- OrderProductDownloadRepository queries: `findByOrderId`, `findOne`

## OrderProductPrice
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductPrice.java`, table `ORDER_PRODUCT_PRICE`
the price copied to an order line
- fields: id: Long, orderProduct: OrderProduct, productPriceCode: String, productPrice: BigDecimal, productPriceSpecial: BigDecimal, productPriceSpecialStartDate: Date, productPriceSpecialEndDate: Date, defaultPrice: Boolean, productPriceName: String
- relations: orderProduct -> OrderProduct

## OrderStatusHistory
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderstatus/OrderStatusHistory.java`, table `ORDER_STATUS_HISTORY`
one status change of an order, with a comment
- fields: id: Long, order: Order, status: OrderStatus, dateAdded: Date, customerNotified: java.lang.Integer, comments: String
- relations: order -> Order
- status values: ORDERED, PROCESSED, DELIVERED, REFUNDED, CANCELED
- OrderStatusHistoryRepository queries: `findByOrderId`

## OrderTotal
`sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderTotal.java`, table `ORDER_TOTAL` — Order line items related to an order.
one line of an order's total, such as tax
- fields: id: Long, orderTotalCode: String, title: String, text: String, value: BigDecimal, module: String, orderValueType: OrderValueType, orderTotalType: OrderTotalType, sortOrder: int, order: Order
- relations: order -> Order
- orderValueType values: ONE_TIME, MONTHLY
- orderTotalType values: SHIPPING, HANDLING, TAX, PRODUCT, SUBTOTAL, TOTAL, CREDIT, REFUND

## Permission
`sm-core-model/src/main/java/com/salesmanager/core/model/user/Permission.java`, table `PERMISSION`
a single right that groups can have
- fields: id: Integer, permissionName: String, groups: List<Group>, auditSection: AuditSection
- relations: groups -> Group, auditSection -> AuditSection
- PermissionRepository queries: `findAll`, `findByGroups`, `findOne`

## Product
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/Product.java`, table `PRODUCT`
an item that a store sells
- fields: id: Long, auditSection: AuditSection, descriptions: Set<ProductDescription>, availabilities: Set<ProductAvailability>, attributes: Set<ProductAttribute>, images: Set<ProductImage>, relationships: Set<ProductRelationship>, merchantStore: MerchantStore, categories: Set<Category>, variants: Set<ProductVariant>, dateAvailable: Date, available: boolean, preOrder: boolean, manufacturer: Manufacturer, type: ProductType, taxClass: TaxClass, productVirtual: boolean, productShipeable: boolean, productIsFree: boolean, productLength: BigDecimal, productWidth: BigDecimal, productHeight: BigDecimal, productWeight: BigDecimal, productReviewAvg: BigDecimal, productReviewCount: Integer, productOrdered: Integer, sortOrder: Integer, sku: String, refSku: String, condition: ProductCondition, rentalStatus: RentalStatus, rentalDuration: Integer, rentalPeriod: Integer, owner: Customer
- relations: auditSection -> AuditSection, descriptions -> ProductDescription, availabilities -> ProductAvailability, attributes -> ProductAttribute, images -> ProductImage, relationships -> ProductRelationship, merchantStore -> MerchantStore, categories -> Category, variants -> ProductVariant, manufacturer -> Manufacturer, type -> ProductType, taxClass -> TaxClass, owner -> Customer
- condition values: NEW, USED
- rentalStatus values: RENTED, AVAILABLE
- ProductRepository queries: `existsBySku`, `findBySku`

## ProductAttribute
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductAttribute.java`, table `PRODUCT_ATTRIBUTE`
one option value attached to a product, with extra price
- fields: id: Long, productAttributePrice: BigDecimal, productOptionSortOrder: Integer, productAttributeIsFree: boolean, productAttributeWeight: BigDecimal, attributeDefault: boolean, attributeRequired: boolean, attributeDisplayOnly: boolean, attributeDiscounted: boolean, productOption: ProductOption, productOptionValue: ProductOptionValue, attributePrice: String (not stored), attributeSortOrder: String (not stored), attributeAdditionalWeight: String (not stored), product: Product
- relations: productOption -> ProductOption, productOptionValue -> ProductOptionValue, product -> Product
- ProductAttributeRepository queries: `findByAttributeIds`, `findByOptionId`, `findByOptionValueId`, `findByProductId`, `findOne`, `findOptionsByCategoryLineage`

## ProductAvailability
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/availability/ProductAvailability.java`, table `PRODUCT_AVAILABILITY`
stock of a product or variant, with its prices
- fields: auditSection: AuditSection, id: Long, product: Product, merchantStore: MerchantStore, productVariant: ProductVariant, sku: String, dimensions: ProductDimensions, productQuantity: Integer, productDateAvailable: Date, region: String, regionVariant: String, owner: String, productStatus: boolean, productIsAlwaysFreeShipping: boolean, available: Boolean, productQuantityOrderMin: Integer, productQuantityOrderMax: Integer, prices: Set<ProductPrice>
- relations: auditSection -> AuditSection, product -> Product, merchantStore -> MerchantStore, productVariant -> ProductVariant, dimensions -> ProductDimensions, prices -> ProductPrice
- PageableProductAvailabilityRepository queries: `getByProductId`, `getBySku`, `getBySku`, `listByStore`, `listByStore`
- ProductAvailabilityRepository queries: `getById`, `getById`, `getBySku`, `getBySku`

## ProductDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/description/ProductDescription.java`, table `PRODUCT_DESCRIPTION`
translated name, text and URL of a product
- fields: product: Product, productHighlight: String, productExternalDl: String, seUrl: String, metatagTitle: String, metatagKeywords: String, metatagDescription: String
- relations: product -> Product

## ProductDimensions
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/ProductDimensions.java`
size and weight embedded in a stock record
- fields: length: BigDecimal, width: BigDecimal, height: BigDecimal, weight: BigDecimal

## ProductImage
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/image/ProductImage.java`, table `PRODUCT_IMAGE`
an image or video link of a product
- fields: id: Long, descriptions: List<ProductImageDescription>, productImage: String, defaultImage: boolean, imageType: int, productImageUrl: String, imageCrop: boolean, product: Product, sortOrder: Integer, image: InputStream (not stored)
- relations: descriptions -> ProductImageDescription, product -> Product
- ProductImageRepository queries: `finById`, `findOne`

## ProductImageDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/image/ProductImageDescription.java`, table `PRODUCT_IMAGE_DESCRIPTION`
translated alternative text of a product image
- fields: productImage: ProductImage, altTag: String
- relations: productImage -> ProductImage

## ProductOption
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOption.java`, table `PRODUCT_OPTION`
a reusable choice, such as size or colour
- fields: id: Long, productOptionSortOrder: Integer, productOptionType: String, descriptions: Set<ProductOptionDescription>, descriptionsList: List<ProductOptionDescription> (not stored), merchantStore: MerchantStore, readOnly: boolean, code: String
- relations: descriptions -> ProductOptionDescription, merchantStore -> MerchantStore
- PageableProductOptionRepository queries: `listOptions`
- ProductOptionRepository queries: `findByCode`, `findByName`, `findByReadOnly`, `findByStoreId`, `findOne`, `findOne`

## ProductOptionDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionDescription.java`, table `PRODUCT_OPTION_DESC`
translated name of a product option
- fields: productOption: ProductOption, productOptionComment: String
- relations: productOption -> ProductOption

## ProductOptionSet
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionSet.java`, table `PRODUCT_OPTION_SET` — Create a list of option and option value in order to accelerate and prepare product attribute creation
an option and its values, offered for product types
- fields: id: Long, code: String, option: ProductOption, values: List<ProductOptionValue>, productTypes: Set<ProductType>, store: MerchantStore, optionDisplayOnly: boolean
- relations: option -> ProductOption, values -> ProductOptionValue, productTypes -> ProductType, store -> MerchantStore
- ProductOptionSetRepository queries: `findByCode`, `findByProductType`, `findByStore`, `findOne`

## ProductOptionValue
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionValue.java`, table `PRODUCT_OPTION_VALUE`
one value of an option, such as red
- fields: id: Long, productOptionValueSortOrder: Integer, productOptionValueImage: String, productOptionDisplayOnly: boolean, code: String, descriptions: Set<ProductOptionValueDescription>, image: MultipartFile (not stored), descriptionsList: List<ProductOptionValueDescription> (not stored), merchantStore: MerchantStore
- relations: descriptions -> ProductOptionValueDescription, merchantStore -> MerchantStore
- PageableProductOptionValueRepository queries: `listOptionValues`
- ProductOptionValueRepository queries: `findByCode`, `findByName`, `findByReadOnly`, `findByStoreId`, `findOne`, `findOne`

## ProductOptionValueDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionValueDescription.java`, table `PRODUCT_OPTION_VALUE_DESCRIPTION`
translated name of an option value
- fields: productOptionValue: ProductOptionValue
- relations: productOptionValue -> ProductOptionValue

## ProductPrice
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/price/ProductPrice.java`, table `PRODUCT_PRICE`
a price of a stock record, with optional special price
- fields: id: Long, descriptions: Set<ProductPriceDescription>, code: String, productPriceAmount: BigDecimal, productPriceType: ProductPriceType, defaultPrice: boolean, productPriceSpecialStartDate: Date, productPriceSpecialEndDate: Date, productPriceSpecialAmount: BigDecimal, productAvailability: ProductAvailability, productIdentifierId: Long
- relations: descriptions -> ProductPriceDescription, productAvailability -> ProductAvailability
- productPriceType values: ONE_TIME, MONTHLY
- ProductPriceRepository queries: `findByProduct`, `findByProduct`, `findByProductInventoty`, `findOne`

## ProductPriceDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/price/ProductPriceDescription.java`, table `PRODUCT_PRICE_DESCRIPTION`
translated text shown with a price
- fields: productPrice: ProductPrice, priceAppender: String
- relations: productPrice -> ProductPrice

## ProductRelationship
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/relationship/ProductRelationship.java`, table `PRODUCT_RELATIONSHIP`
links related products, or puts products in a named group
- fields: id: Long, store: MerchantStore, product: Product, relatedProduct: Product, code: String, active: boolean
- relations: store -> MerchantStore, product -> Product, relatedProduct -> Product

## ProductReview
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/review/ProductReview.java`, table `PRODUCT_REVIEW`
a customer's rating of a product
- fields: id: Long, audit: AuditSection, reviewRating: Double, reviewRead: Long, reviewDate: Date, status: Integer, customer: Customer, product: Product, descriptions: Set<ProductReviewDescription>
- relations: audit -> AuditSection, customer -> Customer, product -> Product, descriptions -> ProductReviewDescription
- ProductReviewRepository queries: `findByCustomer`, `findByProduct`, `findByProduct`, `findByProductAndCustomer`, `findByProductNoCustomers`, `findOne`

## ProductReviewDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/review/ProductReviewDescription.java`, table `PRODUCT_REVIEW_DESCRIPTION`
translated text of a product review
- fields: productReview: ProductReview
- relations: productReview -> ProductReview

## ProductType
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/type/ProductType.java`, table `PRODUCT_TYPE`
a kind of product, such as general or service
- fields: id: Long, auditSection: AuditSection, descriptions: Set<ProductTypeDescription>, code: String, allowAddToCart: Boolean, visible: Boolean, merchantStore: MerchantStore
- relations: auditSection -> AuditSection, descriptions -> ProductTypeDescription, merchantStore -> MerchantStore
- PageableProductTypeRepository queries: `listByStore`
- ProductTypeRepository queries: `findByCode`, `findByCode`, `findById`, `findById`, `findByIds`

## ProductTypeDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/type/ProductTypeDescription.java`, table `PRODUCT_TYPE_DESCRIPTION`
translated name of a product type
- fields: productType: ProductType
- relations: productType -> ProductType

## ProductVariant
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariant.java`, table `PRODUCT_VARIANT`
a sellable version of a product, with its own SKU
- fields: id: Long, auditSection: AuditSection, dateAvailable: Date, available: boolean, defaultSelection: boolean, variation: ProductVariation, product: Product, code: String, sortOrder: Integer, variationValue: ProductVariation, sku: String, productVariantGroup: ProductVariantGroup, availabilities: Set<ProductAvailability>
- relations: auditSection -> AuditSection, variation -> ProductVariation, product -> Product, variationValue -> ProductVariation, productVariantGroup -> ProductVariantGroup, availabilities -> ProductAvailability
- PageableProductVariantRepositoty queries: `findByProductId`
- ProductVariantRepository queries: `existsBySkuAndProduct`, `findById`, `findByIds`, `findByProductId`, `findBySku`, `findOne`

## ProductVariantGroup
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantGroup.java`, table `PRODUCT_VARIANT_GROUP` — Extra properties on a group of variants
variants of a product that share images
- fields: id: Long, images: List<ProductVariantImage>, productVariants: Set<ProductVariant>, merchantStore: MerchantStore
- relations: images -> ProductVariantImage, productVariants -> ProductVariant, merchantStore -> MerchantStore
- PageableProductVariantGroupRepository queries: `findByProductId`
- ProductVariantGroupRepository queries: `finByProduct`, `finByProductVariant`, `findOne`

## ProductVariantImage
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantImage.java`, table `PRODUCT_VAR_IMAGE`
an image shared by a group of variants
- fields: id: Long, productImage: String, defaultImage: boolean, productVariantGroup: ProductVariantGroup, descriptions: Set<ProductVariantImageDescription>
- relations: productVariantGroup -> ProductVariantGroup, descriptions -> ProductVariantImageDescription
- ProductVariantImageRepository queries: `finByProduct`, `finByProductVariant`, `finByProductVariantGroup`, `findOne`

## ProductVariantImageDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantImageDescription.java`, table `PRODUCT_VAR_IMAGE_DESCRIPTION`
translated alternative text of a variant image
- fields: productVariantImage: ProductVariantImage, product: Product, altTag: String
- relations: productVariantImage -> ProductVariantImage, product -> Product

## ProductVariation
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variation/ProductVariation.java`, table `PRODUCT_VARIATION` — Product configuration pre 3.0 Contains possible product variations color - red size - small
a reusable pair of one option and one value
- fields: auditSection: AuditSection, id: Long, merchantStore: MerchantStore, productOption: ProductOption, productOptionValue: ProductOptionValue, code: String, sortOrder: Integer, variantDefault: boolean
- relations: auditSection -> AuditSection, merchantStore -> MerchantStore, productOption -> ProductOption, productOptionValue -> ProductOptionValue
- PageableProductVariationRepository queries: `list`
- ProductVariationRepository queries: `findByCode`, `findByIds`, `findOne`, `findOne`

## Quote
`sm-core-model/src/main/java/com/salesmanager/core/model/shipping/Quote.java`, table `SHIPPING_QUOTE` — Shipping quote received from external shipping quote module or calculated internally
a shipping price offered for a cart or order
- fields: id: Long, orderId: Long, customerId: Long, cartId: Long, module: String, optionName: String, optionCode: String, optionDeliveryDate: Date, optionShippingDate: Date, quoteDate: Date, estimatedNumberOfDays: Integer, price: BigDecimal, handling: BigDecimal, freeShipping: boolean, ipAddress: String, delivery: Delivery
- relations: delivery -> Delivery
- ShippingQuoteRepository queries: `findByOrder`

## RemoteUser
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/RemoteUser.java`
a user known from an outside login service (inferred)
- fields: 

## ShippingOrigin
`sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingOrigin.java`, table `SHIPING_ORIGIN`
the address a store ships from
- fields: id: Long, active: boolean, merchantStore: MerchantStore, address: String, city: String, postalCode: String, state: String, country: Country, zone: Zone
- relations: merchantStore -> MerchantStore, country -> Country, zone -> Zone
- ShippingOriginRepository queries: `findByStore`

## ShoppingCart
`sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCart.java`, table `SHOPPING_CART` — <p>Shopping cart is responsible for storing and carrying shopping cart information.Shopping Cart consists of {@link ShoppingCartItem} which represents individual lines items associated with the shopping cart</p>
a shopper's open cart, found by its code
- fields: auditSection: AuditSection, id: Long, shoppingCartCode: String, lineItems: Set<ShoppingCartItem>, merchantStore: MerchantStore, customerId: Long, orderId: Long, ipAddress: String, promoCode: String, promoAdded: Date, obsolete: boolean (not stored)
- relations: auditSection -> AuditSection, lineItems -> ShoppingCartItem, merchantStore -> MerchantStore
- ShoppingCartRepository queries: `findByCode`, `findByCode`, `findByCustomer`, `findById`, `findOne`

## ShoppingCartAttributeItem
`sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCartAttributeItem.java`, table `SHOPPING_CART_ATTR_ITEM`
an option chosen for a cart item
- fields: id: Long, auditSection: AuditSection, productAttributeId: Long, productAttribute: ProductAttribute (not stored), shoppingCartItem: ShoppingCartItem
- relations: auditSection -> AuditSection, shoppingCartItem -> ShoppingCartItem

## ShoppingCartItem
`sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCartItem.java`, table `SHOPPING_CART_ITEM`
one product and its quantity in a cart
- fields: id: Long, shoppingCart: ShoppingCart, quantity: Integer, auditSection: AuditSection, productId: Long, sku: String, productVirtual: boolean (not stored), attributes: Set<ShoppingCartAttributeItem>, variant: Long, itemPrice: BigDecimal (not stored), subTotal: BigDecimal (not stored), finalPrice: FinalPrice (not stored), product: Product (not stored), obsolete: boolean (not stored)
- relations: shoppingCart -> ShoppingCart, auditSection -> AuditSection, attributes -> ShoppingCartAttributeItem
- ShoppingCartItemRepository queries: `deleteById`, `findOne`

## SystemConfiguration
`sm-core-model/src/main/java/com/salesmanager/core/model/system/SystemConfiguration.java`, table `SYSTEM_CONFIGURATION` — Global system configuration information
one setting of the whole system
- fields: id: Long, key: String, value: String, auditSection: AuditSection
- relations: auditSection -> AuditSection
- SystemConfigurationRepository queries: `findByKey`

## SystemNotification
`sm-core-model/src/main/java/com/salesmanager/core/model/system/SystemNotification.java`, table `SYSTEM_NOTIFICATION`
a dated message for a store or user
- fields: id: Long, key: String, value: String, merchantStore: MerchantStore, user: User, startDate: Date, endDate: Date, auditSection: AuditSection
- relations: merchantStore -> MerchantStore, user -> User, auditSection -> AuditSection

## TaxClass
`sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxclass/TaxClass.java`, table `TAX_CLASS`
a tax category given to products
- fields: id: Long, code: String, title: String, products: List<Product>, merchantStore: MerchantStore, taxRates: List<TaxRate>
- relations: products -> Product, merchantStore -> MerchantStore, taxRates -> TaxRate
- TaxClassRepository queries: `findByCode`, `findByStore`, `findByStoreAndCode`

## TaxRate
`sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxrate/TaxRate.java`, table `TAX_RATE`
a tax percentage for a class and place
- fields: id: Long, auditSection: AuditSection, taxPriority: Integer, taxRate: BigDecimal, code: String, piggyback: boolean, taxClass: TaxClass, merchantStore: MerchantStore, descriptions: List<TaxRateDescription>, country: Country, zone: Zone, stateProvince: String, parent: TaxRate, taxRates: List<TaxRate>, rateText: String (not stored)
- relations: auditSection -> AuditSection, taxClass -> TaxClass, merchantStore -> MerchantStore, descriptions -> TaxRateDescription, country -> Country, zone -> Zone
- TaxRateRepository queries: `findByMerchantAndProvinceAndCountryAndLanguage`, `findByMerchantAndZoneAndCountryAndLanguage`, `findByStore`, `findByStoreAndCode`, `findByStoreAndId`, `findByStoreAndLanguage`, `findOne`

## TaxRateDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxrate/TaxRateDescription.java`, table `TAX_RATE_DESCRIPTION`
translated name of a tax rate
- fields: taxRate: TaxRate
- relations: taxRate -> TaxRate

## Transaction
`sm-core-model/src/main/java/com/salesmanager/core/model/payments/Transaction.java`, table `SM_TRANSACTION`
one payment step, such as authorize, capture or refund
- fields: id: Long, auditSection: AuditSection, order: Order, amount: BigDecimal, transactionDate: Date, transactionType: TransactionType, paymentType: PaymentType, details: String, transactionDetails: Map<String,String> (not stored)
- relations: auditSection -> AuditSection, order -> Order
- transactionType values: INIT, AUTHORIZE, CAPTURE, AUTHORIZECAPTURE, REFUND, OK
- paymentType values: CREDITCARD, FREE, COD, MONEYORDER, PAYPAL, INVOICE, DIRECTBANK, PAYMENTPLAN, ACCOUNTCREDIT
- TransactionRepository queries: `findByDates`, `findByOrder`

## User
`sm-core-model/src/main/java/com/salesmanager/core/model/user/User.java`, table `USERS` — User management
a staff member who manages a store
- fields: id: Long, adminName: String, groups: List<Group>, adminEmail: String, adminPassword: String, merchantStore: MerchantStore, firstName: String, active: boolean, lastName: String, defaultLanguage: Language, question1: String, question2: String, question3: String, answer1: String, answer2: String, answer3: String, auditSection: AuditSection, lastAccess: Date, loginTime: Date, credentialsResetRequest: CredentialsReset
- relations: groups -> Group, merchantStore -> MerchantStore, defaultLanguage -> Language, auditSection -> AuditSection, credentialsResetRequest -> CredentialsReset
- PageableUserRepository queries: `listAll`, `listByStore`, `listByStoreIds`
- UserRepository queries: `findAll`, `findByResetPasswordToken`, `findByStore`, `findByUserAndStore`, `findByUserId`, `findByUserName`, `findByUserName`, `findOne`

## UserConnection
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnection.java`, table `UserConnection`
a customer's link to an outside login account (inferred)
- fields: 

## UserConnectionPK
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnectionPK.java` — Identity key for storing spring social objects
the combined key of an outside login link
- fields: userId: String, providerId: String, providerUserId: String

## Zone
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/zone/Zone.java`, table `ZONE`
a state or province of a country
- fields: id: Long, descriptions: List<ZoneDescription>, country: Country, name: String (not stored), code: String
- relations: descriptions -> ZoneDescription, country -> Country
- ZoneRepository queries: `findByCode`, `listByLanguage`, `listByLanguageAndCountry`

## ZoneDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/zone/ZoneDescription.java`, table `ZONE_DESCRIPTION`
translated name of a zone
- fields: zone: Zone
- relations: zone -> Zone

## Tables used from SQL, JPQL and DynamoDB calls
| table | used by |
|---|---|
| `CATALOG` | SELECT in `CatalogRepository.existsByCode`; SELECT in `CatalogRepository.findByCode`; SELECT in `CatalogRepository.findById`; SELECT in `PageableCatalogRepository.listByStore` |
| `CATALOG_ENTRY` | SELECT in `PageableCatalogEntryRepository.listByCatalog` |
| `CATEGORY` | SELECT in `CategoryRepository.count`; SELECT in `CategoryRepository.findByCode`; SELECT in `CategoryRepository.findByCodes`; SELECT in `CategoryRepository.findByDepthFilterByFeatured`; SELECT in `CategoryRepository.findByDepth`; SELECT in `CategoryRepository.findByFriendlyUrl`; SELECT in `CategoryRepository.findByIdAndLanguage`; SELECT in `CategoryRepository.findByIdAndStore`; SELECT in `CategoryRepository.findById`; SELECT in `CategoryRepository.findByIds`; SELECT in `CategoryRepository.findByLineage`; SELECT in `CategoryRepository.findByName`; SELECT in `CategoryRepository.findByParent`; SELECT in `CategoryRepository.findByStore`; SELECT in `CategoryRepository.findOne`; SELECT in `CategoryRepository.find`; SELECT in `CategoryRepository.listByFriendlyUrl`; SELECT in `CategoryRepositoryImpl.listByStoreAndParent`; SELECT in `ManufacturerRepository.findByProductInCategoryId`; SELECT in `PageableCategoryRepository.listByStore`; SELECT in `ProductAttributeRepository.findOptionsByCategoryLineage` |
| `CATEGORY_DESCRIPTION` | SELECT in `CategoryDescriptionRepository.listByCategoryId` |
| `CONTENT` | SELECT in `ContentRepository.findByCodeAndType`; SELECT in `ContentRepository.findByCodeLike`; SELECT in `ContentRepository.findByCode`; SELECT in `ContentRepository.findByIdAndLanguage`; SELECT in `ContentRepository.findByType`; SELECT in `ContentRepository.findByTypes`; SELECT in `ContentRepository.findOne`; SELECT in `ContentRepositoryImpl.getBySeUrl`; SELECT in `ContentRepositoryImpl.listNameByType`; SELECT in `PageContentRepository.findByContentType` |
| `COUNTRY` | SELECT in `CountryRepository.findByIsoCode`; SELECT in `CountryRepository.listByLanguage`; SELECT in `CountryRepository.listCountryZonesByLanguage` |
| `CUSTOMER` | SELECT in `CustomerRepository.findByName`; SELECT in `CustomerRepository.findByNick`; SELECT in `CustomerRepository.findByResetPasswordToken`; SELECT in `CustomerRepository.findByStore`; SELECT in `CustomerRepository.findOne`; SELECT in `CustomerRepositoryImpl.listByStore` |
| `CUSTOMER_ATTRIBUTE` | SELECT in `CustomerAttributeRepository.findByCustomerId`; SELECT in `CustomerAttributeRepository.findByOptionId`; SELECT in `CustomerAttributeRepository.findByOptionValueId`; SELECT in `CustomerAttributeRepository.findOne` |
| `CUSTOMER_OPTIN` | SELECT in `CustomerOptinRepository.findByCode`; SELECT in `CustomerOptinRepository.findByMerchantAndCodeAndEmail` |
| `CUSTOMER_OPTION` | SELECT in `CustomerOptionRepository.findByCode`; SELECT in `CustomerOptionRepository.findByStore`; SELECT in `CustomerOptionRepository.findOne` |
| `CUSTOMER_OPTION_SET` | SELECT in `CustomerOptionSetRepository.findByOptionId`; SELECT in `CustomerOptionSetRepository.findByOptionValueId`; SELECT in `CustomerOptionSetRepository.findByStore`; SELECT in `CustomerOptionSetRepository.findOne` |
| `CUSTOMER_OPTION_VALUE` | SELECT in `CustomerOptionValueRepository.findByCode`; SELECT in `CustomerOptionValueRepository.findByStore`; SELECT in `CustomerOptionValueRepository.findOne` |
| `CUSTOMER_REVIEW` | SELECT in `CustomerReviewRepository.findByReviewed`; SELECT in `CustomerReviewRepository.findByReviewer`; SELECT in `CustomerReviewRepository.findOne` |
| `MANUFACTURER` | SELECT in `ManufacturerRepository.count`; SELECT in `ManufacturerRepository.findByCodeAndMerchandStore`; SELECT in `ManufacturerRepository.findByStoreAndLanguage`; SELECT in `ManufacturerRepository.findByStore`; SELECT in `ManufacturerRepository.findOne`; SELECT in `PageableManufacturerRepository.findByStore` |
| `MERCHANT_CONFIGURATION` | SELECT in `MerchantConfigurationRepository.findByMerchantStoreAndKey`; SELECT in `MerchantConfigurationRepository.findByMerchantStoreAndType`; SELECT in `MerchantConfigurationRepository.findByMerchantStore` |
| `MERCHANT_STORE` | SELECT in `MerchantRepository.existsByCode`; SELECT in `MerchantRepository.findAllStoreCodeNameEmail`; SELECT in `MerchantRepository.findAllStoreNames`; SELECT in `MerchantRepository.findByCode`; SELECT in `MerchantRepository.getById`; SELECT in `MerchantRepository.getByParent`; SELECT in `MerchantRepositoryImpl.listByCriteria`; SELECT in `PageableMerchantRepository.listAllRetailers`; SELECT in `PageableMerchantRepository.listAll`; SELECT in `PageableMerchantRepository.listByGroup`; SELECT in `PageableMerchantRepository.listByStore`; SELECT in `PageableMerchantRepository.listChilds`; SELECT in `ProductRepository.existsBySku` |
| `OPTIN` | SELECT in `OptinRepository.findByMerchantAndCode`; SELECT in `OptinRepository.findByMerchantAndType`; SELECT in `OptinRepository.findByMerchant` |
| `ORDERS` | SELECT in `OrderRepository.findOne`; SELECT in `OrderRepositoryImpl.listByStore`; SELECT in `OrderRepositoryImpl.listOrders` |
| `ORDER_PRODUCT_DOWNLOAD` | SELECT in `OrderProductDownloadRepository.findByOrderId`; SELECT in `OrderProductDownloadRepository.findOne` |
| `ORDER_STATUS_HISTORY` | SELECT in `OrderStatusHistoryRepository.findByOrderId` |
| `PERMISSION` | SELECT in `PermissionRepository.findAll`; SELECT in `PermissionRepository.findByGroups`; SELECT in `PermissionRepository.findOne`; SELECT in `PermissionRepositoryImpl.listByCriteria` |
| `PRODUCT` | SELECT in `CategoryRepositoryImpl.countProductsByCategories`; SELECT in `CategoryRepositoryImpl.listByProduct`; SELECT in `ManufacturerRepository.countByProduct`; SELECT in `ManufacturerRepository.findByCategoriesAndLanguage`; SELECT in `ManufacturerRepository.findByProductInCategoryId`; SELECT in `ProductQueryBuilder.buildProductQuery`; SELECT in `ProductRepositoryImpl.getByCode`; SELECT in `ProductRepositoryImpl.getByFriendlyUrl`; SELECT in `ProductRepositoryImpl.getById`; SELECT in `ProductRepositoryImpl.getProductForLocale`; SELECT in `ProductRepositoryImpl.getProductWithOnlyMerchantStoreById`; SELECT in `ProductRepositoryImpl.getProductsListByCategories`; SELECT in `ProductRepositoryImpl.getProductsListForLocale`; SELECT in `ProductRepositoryImpl.listByStore`; SELECT in `ProductRepositoryImpl.listByTaxClass`; SELECT in `ProductRepositoryImpl.productQueryV1`; SELECT in `ProductRepositoryImpl.productQueryV2` |
| `PRODUCT_ATTRIBUTE` | SELECT in `PageableProductAttributeRepository.findByProductId`; SELECT in `ProductAttributeRepository.findByAttributeIds`; SELECT in `ProductAttributeRepository.findByOptionId`; SELECT in `ProductAttributeRepository.findByOptionValueId`; SELECT in `ProductAttributeRepository.findByProductId`; SELECT in `ProductAttributeRepository.findOne`; SELECT in `ProductAttributeRepository.findOptionsByCategoryLineage` |
| `PRODUCT_AVAILABILITY` | SELECT in `PageableProductAvailabilityRepository.getByProductId`; SELECT in `PageableProductAvailabilityRepository.getBySku`; SELECT in `PageableProductAvailabilityRepository.listByStore`; SELECT in `ProductAvailabilityRepository.getById`; SELECT in `ProductAvailabilityRepository.getBySku` |
| `PRODUCT_DIGITAL` | SELECT in `DigitalProductRepository.findByProduct`; SELECT in `DigitalProductRepository.findOne` |
| `PRODUCT_IMAGE` | SELECT in `ProductImageRepository.finById`; SELECT in `ProductImageRepository.findOne` |
| `PRODUCT_OPTION` | SELECT in `PageableProductOptionRepository.listOptions`; SELECT in `ProductOptionRepository.findByCode`; SELECT in `ProductOptionRepository.findByName`; SELECT in `ProductOptionRepository.findByReadOnly`; SELECT in `ProductOptionRepository.findByStoreId`; SELECT in `ProductOptionRepository.findOne` |
| `PRODUCT_OPTION_SET` | SELECT in `ProductOptionSetRepository.findByCode`; SELECT in `ProductOptionSetRepository.findByProductType`; SELECT in `ProductOptionSetRepository.findByStore`; SELECT in `ProductOptionSetRepository.findOne` |
| `PRODUCT_OPTION_VALUE` | SELECT in `PageableProductOptionValueRepository.listOptionValues`; SELECT in `ProductOptionValueRepository.findByCode`; SELECT in `ProductOptionValueRepository.findByName`; SELECT in `ProductOptionValueRepository.findByReadOnly`; SELECT in `ProductOptionValueRepository.findByStoreId`; SELECT in `ProductOptionValueRepository.findOne` |
| `PRODUCT_PRICE` | SELECT in `ProductPriceRepository.findByProductInventoty`; SELECT in `ProductPriceRepository.findByProduct`; SELECT in `ProductPriceRepository.findOne` |
| `PRODUCT_REVIEW` | SELECT in `ProductReviewRepository.findByCustomer`; SELECT in `ProductReviewRepository.findByProductAndCustomer`; SELECT in `ProductReviewRepository.findByProductNoCustomers`; SELECT in `ProductReviewRepository.findByProduct`; SELECT in `ProductReviewRepository.findOne` |
| `PRODUCT_TYPE` | SELECT in `PageableProductTypeRepository.listByStore`; SELECT in `ProductTypeRepository.findByCode`; SELECT in `ProductTypeRepository.findById`; SELECT in `ProductTypeRepository.findByIds` |
| `PRODUCT_VARIANT` | SELECT in `PageableProductVariantRepositoty.findByProductId`; SELECT in `ProductRepository.existsBySku`; SELECT in `ProductVariantRepository.existsBySkuAndProduct`; SELECT in `ProductVariantRepository.findById`; SELECT in `ProductVariantRepository.findByIds`; SELECT in `ProductVariantRepository.findByProductId`; SELECT in `ProductVariantRepository.findBySku`; SELECT in `ProductVariantRepository.findOne` |
| `PRODUCT_VARIANT_GROUP` | SELECT in `PageableProductVariantGroupRepository.findByProductId`; SELECT in `ProductVariantGroupRepository.finByProductVariant`; SELECT in `ProductVariantGroupRepository.finByProduct`; SELECT in `ProductVariantGroupRepository.findOne` |
| `PRODUCT_VARIATION` | SELECT in `PageableProductVariationRepository.list`; SELECT in `ProductVariationRepository.findByCode`; SELECT in `ProductVariationRepository.findByIds`; SELECT in `ProductVariationRepository.findOne` |
| `PRODUCT_VAR_IMAGE` | SELECT in `ProductVariantImageRepository.finByProductVariantGroup`; SELECT in `ProductVariantImageRepository.finByProductVariant`; SELECT in `ProductVariantImageRepository.finByProduct`; SELECT in `ProductVariantImageRepository.findOne` |
| `SHIPING_ORIGIN` | SELECT in `ShippingOriginRepository.findByStore` |
| `SHIPPING_QUOTE` | SELECT in `ShippingQuoteRepository.findByOrder` |
| `SHOPPING_CART` | SELECT in `ShoppingCartRepository.findByCode`; SELECT in `ShoppingCartRepository.findByCustomer`; SELECT in `ShoppingCartRepository.findById`; SELECT in `ShoppingCartRepository.findOne` |
| `SHOPPING_CART_ITEM` | DELETE in `ShoppingCartItemRepository.deleteById`; SELECT in `ShoppingCartItemRepository.findOne` |
| `SM_GROUP` | SELECT in `GroupRepository.findAll`; SELECT in `GroupRepository.findByGroupName`; SELECT in `GroupRepository.findByIds`; SELECT in `GroupRepository.findByNames`; SELECT in `GroupRepository.findByPermissions`; SELECT in `GroupRepository.findByType` |
| `SM_TRANSACTION` | SELECT in `TransactionRepository.findByDates`; SELECT in `TransactionRepository.findByOrder` |
| `TAX_CLASS` | SELECT in `TaxClassRepository.findByCode`; SELECT in `TaxClassRepository.findByStoreAndCode`; SELECT in `TaxClassRepository.findByStore` |
| `TAX_RATE` | SELECT in `TaxRateRepository.findByMerchantAndProvinceAndCountryAndLanguage`; SELECT in `TaxRateRepository.findByMerchantAndZoneAndCountryAndLanguage`; SELECT in `TaxRateRepository.findByStoreAndCode`; SELECT in `TaxRateRepository.findByStoreAndId`; SELECT in `TaxRateRepository.findByStoreAndLanguage`; SELECT in `TaxRateRepository.findByStore`; SELECT in `TaxRateRepository.findOne` |
| `USERS` | SELECT in `PageableUserRepository.listAll`; SELECT in `PageableUserRepository.listByStoreIds`; SELECT in `PageableUserRepository.listByStore`; SELECT in `UserRepository.findAll`; SELECT in `UserRepository.findByResetPasswordToken`; SELECT in `UserRepository.findByStore`; SELECT in `UserRepository.findByUserAndStore`; SELECT in `UserRepository.findByUserId`; SELECT in `UserRepository.findByUserName`; SELECT in `UserRepository.findOne`; SELECT in `UserRepositoryImpl.listByCriteria` |
| `ZONE` | SELECT in `ZoneRepository.listByLanguageAndCountry`; SELECT in `ZoneRepository.listByLanguage` |
