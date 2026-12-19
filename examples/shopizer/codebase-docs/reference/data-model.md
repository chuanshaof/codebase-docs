# Data model reference (every detail)
Read in order: [0-overview](../0-overview.md) > [1-architecture](../1-architecture.md) > [2-data-model](../2-data-model.md) > [3-flows](../3-flows.md) > [4-risks](../4-risks.md) | Look up: [5-api](../5-api.md) · [6-integrations](../6-integrations.md) | Readable summary of this page: one folder up.

92 entities (JPA and DynamoDB). Relations are fields whose type names another entity.

| entity | table | repository | meaning |
|---|---|---|---|
| [AbstractUserConnection](#abstractuserconnection) | - (no @Table) | - | (inferred) base for social login connection records. |
| [AbstractUserConnectionWithCompositeKey](#abstractuserconnectionwithcompositekey) | `USERCONNECTION` | - | (inferred) social connection base with composite key, table USERCONNECTION. |
| [AuditSection](#auditsection) | - (no @Table) | - | (inferred) embedded creation and modification dates and user. |
| [Billing](#billing) | - (no @Table) | - | billing address embedded in customers and orders. |
| [catalog.Catalog](#catalog) | `CATALOG` | CatalogRepository, PageableCatalogRepository | named product catalog of a store (table CATALOG). |
| [CatalogCategoryEntry](#catalogcategoryentry) | `CATALOG_ENTRY` | CatalogEntryRepository, PageableCatalogEntryRepository | link between a catalog and a category (CATALOG_ENTRY). |
| [category.Category](#category) | `CATEGORY` | CategoryRepository, PageableCategoryRepository, PageableProductAttributeRepository | node in the category tree, with parent and lineage. |
| [category.CategoryDescription](#categorydescription) | `CATEGORY_DESCRIPTION` | CategoryDescriptionRepository | per-language category name and URL. |
| [content.Content](#content) | `CONTENT` | ContentRepository | page or box of store content. |
| [content.ContentDescription](#contentdescription) | `CONTENT_DESCRIPTION` | - | per-language content text and title. |
| [Country](#country) | `COUNTRY` | CountryRepository | country reference record. |
| [CountryDescription](#countrydescription) | `COUNTRY_DESCRIPTION` | - | per-language country name. |
| [CredentialsReset](#credentialsreset) | - (no @Table) | - | (inferred) password reset token and expiry on a customer. |
| [CreditCard](#creditcard) | - (no @Table) | - | (inferred) card details carried with an order. |
| [Currency](#currency) | `CURRENCY` | CurrencyRepository | currency reference record. |
| [customer.Customer](#customer) | `CUSTOMER` | CustomerRepository | shopper account with addresses, groups and reviews. |
| [attribute.CustomerAttribute](#customerattribute) | `CUSTOMER_ATTRIBUTE` | CustomerAttributeRepository | value of a custom customer option. |
| [optin.CustomerOptin](#customeroptin) | `CUSTOMER_OPTIN` | CustomerOptinRepository | customer's newsletter or opt-in subscription. |
| [attribute.CustomerOption](#customeroption) | `CUSTOMER_OPTION` | CustomerOptionRepository | definition of a custom customer field. |
| [attribute.CustomerOptionDescription](#customeroptiondescription) | `CUSTOMER_OPTION_DESC` | - | per-language name of a customer option. |
| [CustomerOptionSet](#customeroptionset) | `CUSTOMER_OPTION_SET` | CustomerOptionSetRepository | links customer options to option values. |
| [attribute.CustomerOptionValue](#customeroptionvalue) | `CUSTOMER_OPTION_VALUE` | CustomerOptionValueRepository | allowed value of a customer option. |
| [attribute.CustomerOptionValueDescription](#customeroptionvaluedescription) | `CUSTOMER_OPT_VAL_DESCRIPTION` | - | per-language name of a customer option value. |
| [CustomerReview](#customerreview) | `CUSTOMER_REVIEW` | CustomerReviewRepository | review given by one customer about another. |
| [CustomerReviewDescription](#customerreviewdescription) | `CUSTOMER_REVIEW_DESCRIPTION` | - | per-language review text. |
| [Delivery](#delivery) | - (no @Table) | - | shipping address embedded in customers and orders. |
| [DigitalProduct](#digitalproduct) | `PRODUCT_DIGITAL` | DigitalProductRepository | downloadable file attached to a product. |
| [FileHistory](#filehistory) | `FILE_HISTORY` | - | (inferred) record of uploaded file events. |
| [GeoZone](#geozone) | `GEOZONE` | - | geographic zone group. |
| [GeoZoneDescription](#geozonedescription) | `GEOZONE_DESCRIPTION` | - | per-language geo zone name. |
| [Group](#group) | `SM_GROUP` | GroupRepository | security group; assigned to users and customers. |
| [IntegrationModule](#integrationmodule) | `MODULE_CONFIGURATION` | ModuleConfigurationRepository | available payment or shipping module definition (MODULE_CONFIGURATION). |
| [Language](#language) | `LANGUAGE` | LanguageRepository | supported language of the platform. |
| [manufacturer.Manufacturer](#manufacturer) | `MANUFACTURER` | ManufacturerRepository, PageableManufacturerRepository | product brand or maker. |
| [manufacturer.ManufacturerDescription](#manufacturerdescription) | `MANUFACTURER_DESCRIPTION` | - | per-language manufacturer name and text. |
| [MerchantConfiguration](#merchantconfiguration) | `MERCHANT_CONFIGURATION` | MerchantConfigurationRepository | per-store setting or module configuration, stored as key and value. |
| [MerchantLog](#merchantlog) | `MERCHANT_LOG` | MerchantLogRepository | per-store log entries, written during shipping quotes. |
| [MerchantStore](#merchantstore) | `MERCHANT_STORE` | PageContentRepository, MerchantRepository, PageableMerchantRepository | a store, possibly with parent and child stores. |
| [optin.Optin](#optin) | `OPTIN` | OptinRepository | opt-in campaign definition of a store. |
| [Optionable](#optionable) | - (no @Table) | - | (inferred) shared base for product and customer option types. |
| [order.Order](#order) | `ORDERS` | OrderRepository | purchase with totals, addresses, status and payment info. |
| [OrderAccount](#orderaccount) | `ORDER_ACCOUNT` | OrderAccountRepository | (inferred) account record linked to an order. |
| [OrderAccountProduct](#orderaccountproduct) | `ORDER_ACCOUNT_PRODUCT` | - | (inferred) product line linked to an order account. |
| [attributes.OrderAttribute](#orderattribute) | `ORDER_ATTRIBUTE` | - | extra key and value on an order. |
| [orderproduct.OrderProduct](#orderproduct) | `ORDER_PRODUCT` | OrderProductRepository | product line copied into an order. |
| [OrderProductAttribute](#orderproductattribute) | `ORDER_PRODUCT_ATTRIBUTE` | - | option chosen for an order line. |
| [OrderProductDownload](#orderproductdownload) | `ORDER_PRODUCT_DOWNLOAD` | OrderProductDownloadRepository | download link for a digital order line. |
| [OrderProductPrice](#orderproductprice) | `ORDER_PRODUCT_PRICE` | - | price breakdown of an order line. |
| [orderstatus.OrderStatusHistory](#orderstatushistory) | `ORDER_STATUS_HISTORY` | OrderStatusHistoryRepository | dated status change on an order. |
| [order.OrderTotal](#ordertotal) | `ORDER_TOTAL` | OrderTotalRepository | subtotal, tax, shipping or other total line. |
| [Permission](#permission) | `PERMISSION` | PermissionRepository | named right granted to groups. |
| [product.Product](#product) | `PRODUCT` | ProductRepository | sellable item with prices, images, categories, variants and attributes. |
| [attribute.ProductAttribute](#productattribute) | `PRODUCT_ATTRIBUTE` | ProductAttributeRepository | option value assigned to a product. |
| [ProductAvailability](#productavailability) | `PRODUCT_AVAILABILITY` | PageableProductAvailabilityRepository, ProductAvailabilityRepository | stock, dates and prices per product, variant or store. |
| [description.ProductDescription](#productdescription) | `PRODUCT_DESCRIPTION` | - | per-language product name and text. |
| [ProductDimensions](#productdimensions) | - (no @Table) | - | (inferred) embedded length, width, height and weight. |
| [ProductImage](#productimage) | `PRODUCT_IMAGE` | ProductImageRepository | image or video attached to a product. |
| [ProductImageDescription](#productimagedescription) | `PRODUCT_IMAGE_DESCRIPTION` | - | per-language image text. |
| [ProductOption](#productoption) | `PRODUCT_OPTION` | PageableProductOptionRepository, ProductOptionRepository | selectable option or property name, such as size. |
| [attribute.ProductOptionDescription](#productoptiondescription) | `PRODUCT_OPTION_DESC` | - | per-language option name. |
| [ProductOptionSet](#productoptionset) | `PRODUCT_OPTION_SET` | ProductOptionSetRepository | set of options and values for a product type. |
| [attribute.ProductOptionValue](#productoptionvalue) | `PRODUCT_OPTION_VALUE` | PageableProductOptionValueRepository, ProductOptionValueRepository | possible value of an option, such as large. |
| [attribute.ProductOptionValueDescription](#productoptionvaluedescription) | `PRODUCT_OPTION_VALUE_DESCRIPTION` | - | per-language option value name. |
| [price.ProductPrice](#productprice) | `PRODUCT_PRICE` | ProductPriceRepository | price of a product in an availability record. |
| [price.ProductPriceDescription](#productpricedescription) | `PRODUCT_PRICE_DESCRIPTION` | - | per-language price label. |
| [ProductRelationship](#productrelationship) | `PRODUCT_RELATIONSHIP` | ProductRelationshipRepository | link between products, such as a group or related item. |
| [ProductReview](#productreview) | `PRODUCT_REVIEW` | ProductReviewRepository | customer review of a product. |
| [ProductReviewDescription](#productreviewdescription) | `PRODUCT_REVIEW_DESCRIPTION` | - | per-language review text. |
| [ProductType](#producttype) | `PRODUCT_TYPE` | PageableProductTypeRepository, ProductTypeRepository | category of product with its own option sets. |
| [type.ProductTypeDescription](#producttypedescription) | `PRODUCT_TYPE_DESCRIPTION` | - | per-language product type name. |
| [variant.ProductVariant](#productvariant) | `PRODUCT_VARIANT` | PageableProductVariantRepositoty, ProductVariantRepository | sellable combination of variations with its own SKU. |
| [variant.ProductVariantGroup](#productvariantgroup) | `PRODUCT_VARIANT_GROUP` | PageableProductVariantGroupRepository, ProductVariantGroupRepository | group of variants sharing images. |
| [ProductVariantImage](#productvariantimage) | `PRODUCT_VAR_IMAGE` | ProductVariantImageRepository | image tied to a variant group. |
| [ProductVariantImageDescription](#productvariantimagedescription) | `PRODUCT_VAR_IMAGE_DESCRIPTION` | - | per-language variant image text. |
| [ProductVariation](#productvariation) | `PRODUCT_VARIATION` | PageableProductVariationRepository, ProductVariationRepository | option and value pair used to build variants. |
| [Quote](#quote) | `SHIPPING_QUOTE` | ShippingQuoteRepository | saved shipping quote for an order (SHIPPING_QUOTE). |
| [RemoteUser](#remoteuser) | - (no @Table) | - | (inferred) external-provider user identity for social login. |
| [ShippingOrigin](#shippingorigin) | `SHIPING_ORIGIN` | ShippingOriginRepository | store address that parcels ship from. |
| [shoppingcart.ShoppingCart](#shoppingcart) | `SHOPPING_CART` | ShoppingCartRepository | open cart identified by a code. |
| [ShoppingCartAttributeItem](#shoppingcartattributeitem) | `SHOPPING_CART_ATTR_ITEM` | ShoppingCartAttributeRepository | option chosen for a cart item. |
| [shoppingcart.ShoppingCartItem](#shoppingcartitem) | `SHOPPING_CART_ITEM` | ShoppingCartItemRepository | product line inside a cart. |
| [SystemConfiguration](#systemconfiguration) | `SYSTEM_CONFIGURATION` | SystemConfigurationRepository | platform-wide setting. |
| [SystemNotification](#systemnotification) | `SYSTEM_NOTIFICATION` | SystemNotificationRepository | platform notice record. |
| [TaxClass](#taxclass) | `TAX_CLASS` | TaxClassRepository | tax category assigned to products. |
| [TaxRate](#taxrate) | `TAX_RATE` | TaxRateRepository | tax percentage by zone, country and class. |
| [taxrate.TaxRateDescription](#taxratedescription) | `TAX_RATE_DESCRIPTION` | - | per-language tax rate name. |
| [Transaction](#transaction) | `SM_TRANSACTION` | TransactionRepository | payment transaction tied to an order (SM_TRANSACTION). |
| [user.User](#user) | `USERS` | PageableUserRepository, UserRepository | admin user of a store with groups. |
| [UserConnection](#userconnection) | `UserConnection` | - | (inferred) social login link between a user and a provider. |
| [UserConnectionPK](#userconnectionpk) | - (no @Table) | - | (inferred) composite key of a social connection. |
| [Zone](#zone) | `ZONE` | ZoneRepository | state or province within a country. |
| [ZoneDescription](#zonedescription) | `ZONE_DESCRIPTION` | - | per-language zone name. |

## AbstractUserConnection
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/AbstractUserConnection.java`
(inferred) base for social login connection records.
- fields: accessToken: String, displayName: String, expireTime: Long, imageUrl: String, profileUrl: String, userRank: int, refreshToken: String, secret: String

## AbstractUserConnectionWithCompositeKey
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/AbstractUserConnectionWithCompositeKey.java`, table `USERCONNECTION`
(inferred) social connection base with composite key, table USERCONNECTION.
- fields: primaryKey: UserConnectionPK
- relations: primaryKey -> UserConnectionPK

## AuditSection
`sm-core-model/src/main/java/com/salesmanager/core/model/common/audit/AuditSection.java`
(inferred) embedded creation and modification dates and user.
- fields: dateCreated: Date, dateModified: Date, modifiedBy: String

## Billing
`sm-core-model/src/main/java/com/salesmanager/core/model/common/Billing.java`
billing address embedded in customers and orders.
- fields: lastName: String, firstName: String, company: String, address: String, city: String, postalCode: String, telephone: String, state: String, longitude: String, latitude: String, country: Country, zone: Zone
- relations: country -> Country, zone -> Zone

## Catalog
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/catalog/Catalog.java`, table `CATALOG` — Allows grouping products and category Catalog - category 1 - category 2 - product 1 - product 2 - product 3 - product 4
named product catalog of a store (table CATALOG).
- fields: id: Long, auditSection: AuditSection, entry: Set<CatalogCategoryEntry>, merchantStore: MerchantStore, visible: boolean, defaultCatalog: boolean, code: String, sortOrder: Integer
- relations: auditSection -> AuditSection, entry -> CatalogCategoryEntry, merchantStore -> MerchantStore
- CatalogRepository queries: `existsByCode`, `findByCode`, `findById`
- PageableCatalogRepository queries: `listByStore`

## CatalogCategoryEntry
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/catalog/CatalogCategoryEntry.java`, table `CATALOG_ENTRY`
link between a catalog and a category (CATALOG_ENTRY).
- fields: auditSection: AuditSection, id: Long, category: Category, catalog: Catalog, visible: boolean
- relations: auditSection -> AuditSection, category -> Category, catalog -> Catalog
- PageableCatalogEntryRepository queries: `listByCatalog`

## Category
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/category/Category.java`, table `CATEGORY`
node in the category tree, with parent and lineage.
- fields: id: Long, auditSection: AuditSection, descriptions: Set<CategoryDescription>, merchantStore: MerchantStore, parent: Category, categories: List<Category>, categoryImage: String, sortOrder: Integer, categoryStatus: boolean, visible: boolean, depth: Integer, lineage: String, featured: boolean, code: String
- relations: auditSection -> AuditSection, descriptions -> CategoryDescription, merchantStore -> MerchantStore
- CategoryRepository queries: `count`, `find`, `findByCode`, `findByCode`, `findByCodes`, `findByDepth`, `findByDepth`, `findByDepthFilterByFeatured`, `findByFriendlyUrl`, `findById`, `findById`, `findById`, `findByIdAndLanguage`, `findByIdAndStore`, `findByIds`, `findByLineage`, `findByLineage`, `findByName`, `findByParent`, `findByStore`, `findByStore`, `findOne`, `listByFriendlyUrl`
- PageableCategoryRepository queries: `listByStore`
- PageableProductAttributeRepository queries: `findByProductId`, `findByProductId`

## CategoryDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/category/CategoryDescription.java`, table `CATEGORY_DESCRIPTION`
per-language category name and URL.
- fields: category: Category, seUrl: String, categoryHighlight: String, metatagTitle: String, metatagKeywords: String, metatagDescription: String
- relations: category -> Category
- CategoryDescriptionRepository queries: `listByCategoryId`

## Content
`sm-core-model/src/main/java/com/salesmanager/core/model/content/Content.java`, table `CONTENT`
page or box of store content.
- fields: id: Long, auditSection: AuditSection, descriptions: List<ContentDescription>, merchantStore: MerchantStore, code: String, visible: boolean, linkToMenu: boolean, contentPosition: ContentPosition, contentType: ContentType, sortOrder: Integer, productGroup: String
- relations: auditSection -> AuditSection, descriptions -> ContentDescription, merchantStore -> MerchantStore
- contentPosition values: LEFT, RIGHT
- contentType values: BOX, PAGE, SECTION
- ContentRepository queries: `findByCode`, `findByCode`, `findByCodeAndType`, `findByCodeLike`, `findByIdAndLanguage`, `findByType`, `findByType`, `findByTypes`, `findByTypes`, `findOne`

## ContentDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/content/ContentDescription.java`, table `CONTENT_DESCRIPTION`
per-language content text and title.
- fields: content: Content, seUrl: String, metatagKeywords: String, metatagTitle: String, metatagDescription: String
- relations: content -> Content

## Country
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/country/Country.java`, table `COUNTRY`
country reference record.
- fields: id: Integer, descriptions: Set<CountryDescription>, zones: Set<Zone>, geoZone: GeoZone, supported: boolean, isoCode: String, name: String
- relations: descriptions -> CountryDescription, zones -> Zone, geoZone -> GeoZone
- CountryRepository queries: `findByIsoCode`, `listByLanguage`, `listCountryZonesByLanguage`

## CountryDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/country/CountryDescription.java`, table `COUNTRY_DESCRIPTION`
per-language country name.
- fields: country: Country
- relations: country -> Country

## CredentialsReset
`sm-core-model/src/main/java/com/salesmanager/core/model/common/CredentialsReset.java`
(inferred) password reset token and expiry on a customer.
- fields: credentialsRequest: String, credentialsRequestExpiry: Date

## CreditCard
`sm-core-model/src/main/java/com/salesmanager/core/model/order/payment/CreditCard.java`
(inferred) card details carried with an order.
- fields: cardType: CreditCardType, ccOwner: String, ccNumber: String, ccExpires: String, ccCvv: String
- cardType values: AMEX, VISA, MASTERCARD, DINERS, DISCOVERY

## Currency
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/currency/Currency.java`, table `CURRENCY`
currency reference record.
- fields: id: Long, currency: java.util.Currency, supported: Boolean, code: String, name: String
- CurrencyRepository queries: `getByCode`

## Customer
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/Customer.java`, table `CUSTOMER`
shopper account with addresses, groups and reviews.
- fields: id: Long, auditSection: AuditSection, attributes: Set<CustomerAttribute>, gender: CustomerGender, dateOfBirth: Date, emailAddress: String, nick: String, company: String, password: String, anonymous: boolean, customerReviewAvg: BigDecimal, customerReviewCount: Integer, provider: String, defaultLanguage: Language, reviews: List<ProductReview>, merchantStore: MerchantStore, delivery: Delivery, billing: Billing, groups: List<Group>, showCustomerStateList: String, showBillingStateList: String, showDeliveryStateList: String, credentialsResetRequest: CredentialsReset
- relations: auditSection -> AuditSection, attributes -> CustomerAttribute, defaultLanguage -> Language, reviews -> ProductReview, merchantStore -> MerchantStore, delivery -> Delivery, billing -> Billing, groups -> Group, credentialsResetRequest -> CredentialsReset
- gender values: M, F
- CustomerRepository queries: `findByName`, `findByNick`, `findByNick`, `findByNick`, `findByResetPasswordToken`, `findByStore`, `findOne`

## CustomerAttribute
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerAttribute.java`, table `CUSTOMER_ATTRIBUTE`
value of a custom customer option.
- fields: id: Long, customerOption: CustomerOption, customerOptionValue: CustomerOptionValue, textValue: String, customer: Customer
- relations: customerOption -> CustomerOption, customerOptionValue -> CustomerOptionValue, customer -> Customer
- CustomerAttributeRepository queries: `findByCustomerId`, `findByOptionId`, `findByOptionId`, `findByOptionValueId`, `findOne`

## CustomerOptin
`sm-core-model/src/main/java/com/salesmanager/core/model/system/optin/CustomerOptin.java`, table `CUSTOMER_OPTIN` — Optin defines optin campaigns for the system.
customer's newsletter or opt-in subscription.
- fields: id: Long, optinDate: Date, optin: Optin, merchantStore: MerchantStore, firstName: String, lastName: String, email: String, value: String
- relations: optin -> Optin, merchantStore -> MerchantStore
- CustomerOptinRepository queries: `findByCode`, `findByMerchantAndCodeAndEmail`

## CustomerOption
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOption.java`, table `CUSTOMER_OPTION`
definition of a custom customer field.
- fields: id: Long, sortOrder: Integer, customerOptionType: String, code: String, active: boolean, publicOption: boolean, descriptions: Set<CustomerOptionDescription>, descriptionsList: List<CustomerOptionDescription>, merchantStore: MerchantStore
- relations: descriptions -> CustomerOptionDescription, descriptionsList -> CustomerOptionDescription, merchantStore -> MerchantStore
- CustomerOptionRepository queries: `findByCode`, `findByStore`, `findOne`

## CustomerOptionDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionDescription.java`, table `CUSTOMER_OPTION_DESC`
per-language name of a customer option.
- fields: customerOption: CustomerOption, customerOptionComment: String
- relations: customerOption -> CustomerOption

## CustomerOptionSet
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionSet.java`, table `CUSTOMER_OPTION_SET`
links customer options to option values.
- fields: id: Long, customerOption: CustomerOption, customerOptionValue: CustomerOptionValue, sortOrder: Integer
- relations: customerOption -> CustomerOption, customerOptionValue -> CustomerOptionValue
- CustomerOptionSetRepository queries: `findByOptionId`, `findByOptionValueId`, `findByStore`, `findOne`

## CustomerOptionValue
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionValue.java`, table `CUSTOMER_OPTION_VALUE`
allowed value of a customer option.
- fields: id: Long, sortOrder: Integer, customerOptionValueImage: String, code: String, descriptions: Set<CustomerOptionValueDescription>, descriptionsList: List<CustomerOptionValueDescription>, merchantStore: MerchantStore
- relations: descriptions -> CustomerOptionValueDescription, descriptionsList -> CustomerOptionValueDescription, merchantStore -> MerchantStore
- CustomerOptionValueRepository queries: `findByCode`, `findByStore`, `findOne`

## CustomerOptionValueDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionValueDescription.java`, table `CUSTOMER_OPT_VAL_DESCRIPTION`
per-language name of a customer option value.
- fields: customerOptionValue: CustomerOptionValue
- relations: customerOptionValue -> CustomerOptionValue

## CustomerReview
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/review/CustomerReview.java`, table `CUSTOMER_REVIEW`
review given by one customer about another.
- fields: id: Long, audit: AuditSection, reviewRating: Double, reviewRead: Long, reviewDate: Date, status: Integer, customer: Customer, reviewedCustomer: Customer, descriptions: Set<CustomerReviewDescription>
- relations: audit -> AuditSection, customer -> Customer, reviewedCustomer -> Customer, descriptions -> CustomerReviewDescription
- CustomerReviewRepository queries: `findByRevieweAndReviewed`, `findByReviewed`, `findByReviewer`, `findOne`

## CustomerReviewDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/review/CustomerReviewDescription.java`, table `CUSTOMER_REVIEW_DESCRIPTION`
per-language review text.
- fields: customerReview: CustomerReview
- relations: customerReview -> CustomerReview

## Delivery
`sm-core-model/src/main/java/com/salesmanager/core/model/common/Delivery.java`
shipping address embedded in customers and orders.
- fields: lastName: String, firstName: String, company: String, address: String, city: String, postalCode: String, state: String, telephone: String, country: Country, zone: Zone, latitude: String, longitude: String
- relations: country -> Country, zone -> Zone

## DigitalProduct
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/file/DigitalProduct.java`, table `PRODUCT_DIGITAL` — Representation of a digital product
downloadable file attached to a product.
- fields: id: Long, product: Product, productFileName: String
- relations: product -> Product
- DigitalProductRepository queries: `findByProduct`, `findOne`

## FileHistory
`sm-core-model/src/main/java/com/salesmanager/core/model/order/filehistory/FileHistory.java`, table `FILE_HISTORY`
(inferred) record of uploaded file events.
- fields: id: Long, store: MerchantStore, fileId: Long, filesize: Integer, dateAdded: Date, dateDeleted: Date, accountedDate: Date, downloadCount: Integer
- relations: store -> MerchantStore

## GeoZone
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/geozone/GeoZone.java`, table `GEOZONE`
geographic zone group.
- fields: id: Long, descriptions: List<GeoZoneDescription>, countries: List<Country>, name: String, code: String
- relations: descriptions -> GeoZoneDescription, countries -> Country

## GeoZoneDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/geozone/GeoZoneDescription.java`, table `GEOZONE_DESCRIPTION`
per-language geo zone name.
- fields: geoZone: GeoZone
- relations: geoZone -> GeoZone

## Group
`sm-core-model/src/main/java/com/salesmanager/core/model/user/Group.java`, table `SM_GROUP`
security group; assigned to users and customers.
- fields: id: Integer, groupType: GroupType, groupName: String, permissions: Set<Permission>, auditSection: AuditSection
- relations: permissions -> Permission, auditSection -> AuditSection
- groupType values: ADMIN, CUSTOMER
- GroupRepository queries: `findAll`, `findByGroupName`, `findById`, `findByIds`, `findByNames`, `findByPermissions`, `findByType`

## IntegrationModule
`sm-core-model/src/main/java/com/salesmanager/core/model/system/IntegrationModule.java`, table `MODULE_CONFIGURATION`
available payment or shipping module definition (MODULE_CONFIGURATION).
- fields: id: Long, module: String, code: String, regions: String, configuration: String, configDetails: String, type: String, image: String, customModule: boolean, regionsSet: Set<String>, binaryImage: String, moduleConfigs: Map<String, ModuleConfig>, details: Map<String, String>, configurable: String, auditSection: AuditSection
- relations: auditSection -> AuditSection
- ModuleConfigurationRepository queries: `findByCode`, `findByModule`

## Language
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/language/Language.java`, table `LANGUAGE`
supported language of the platform.
- fields: id: Integer, auditSection: AuditSection, code: String, sortOrder: Integer, storesDefaultLanguage: List<MerchantStore>, stores: List<MerchantStore>
- relations: auditSection -> AuditSection, storesDefaultLanguage -> MerchantStore, stores -> MerchantStore
- LanguageRepository queries: `findByCode`

## Manufacturer
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/manufacturer/Manufacturer.java`, table `MANUFACTURER`
product brand or maker.
- fields: id: Long, auditSection: AuditSection, descriptions: Set<ManufacturerDescription>, image: String, order: Integer, merchantStore: MerchantStore, code: String
- relations: auditSection -> AuditSection, descriptions -> ManufacturerDescription, merchantStore -> MerchantStore
- ManufacturerRepository queries: `count`, `countByProduct`, `findByCategoriesAndLanguage`, `findByCodeAndMerchandStore`, `findByProductInCategoryId`, `findByStore`, `findByStore`, `findByStoreAndLanguage`, `findOne`
- PageableManufacturerRepository queries: `findByStore`, `findByStore`

## ManufacturerDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/manufacturer/ManufacturerDescription.java`, table `MANUFACTURER_DESCRIPTION`
per-language manufacturer name and text.
- fields: manufacturer: Manufacturer, url: String, urlClicked: Integer, dateLastClick: Date
- relations: manufacturer -> Manufacturer

## MerchantConfiguration
`sm-core-model/src/main/java/com/salesmanager/core/model/system/MerchantConfiguration.java`, table `MERCHANT_CONFIGURATION` — Merchant configuration information
per-store setting or module configuration, stored as key and value.
- fields: id: Long, merchantStore: MerchantStore, auditSection: AuditSection, key: String, active: Boolean, value: String, merchantConfigurationType: MerchantConfigurationType
- relations: merchantStore -> MerchantStore, auditSection -> AuditSection
- merchantConfigurationType values: INTEGRATION, SHOP, CONFIG, SOCIAL
- MerchantConfigurationRepository queries: `findByMerchantStore`, `findByMerchantStoreAndKey`, `findByMerchantStoreAndType`

## MerchantLog
`sm-core-model/src/main/java/com/salesmanager/core/model/system/MerchantLog.java`, table `MERCHANT_LOG`
per-store log entries, written during shipping quotes.
- fields: id: Long, store: MerchantStore, module: String, log: String
- relations: store -> MerchantStore
- MerchantLogRepository queries: `findByStore`

## MerchantStore
`sm-core-model/src/main/java/com/salesmanager/core/model/merchant/MerchantStore.java`, table `MERCHANT_STORE`
a store, possibly with parent and child stores.
- fields: id: Integer, auditSection: AuditSection, parent: MerchantStore, stores: Set<MerchantStore>, retailer: Boolean, storename: String, code: String, lineage: String, storephone: String, storeaddress: String, storecity: String, storepostalcode: String, country: Country, zone: Zone, storestateprovince: String, weightunitcode: String, seizeunitcode: String, inBusinessSince: Date, dateBusinessSince: String, defaultLanguage: Language, languages: List<Language>, useCache: boolean, storeTemplate: String, invoiceTemplate: String, domainName: String, continueshoppingurl: String, storeEmailAddress: String, storeLogo: String, currency: Currency, currencyFormatNational: boolean
- relations: auditSection -> AuditSection, country -> Country, zone -> Zone, defaultLanguage -> Language, languages -> Language, currency -> Currency
- PageContentRepository queries: `findByContentType`, `findByContentType`
- MerchantRepository queries: `existsByCode`, `findAllStoreCodeNameEmail`, `findAllStoreNames`, `findAllStoreNames`, `findAllStoreNames`, `findByCode`, `getById`, `getByParent`, `listByGroup`
- PageableMerchantRepository queries: `listAll`, `listAllRetailers`, `listByGroup`, `listByStore`, `listChilds`

## Optin
`sm-core-model/src/main/java/com/salesmanager/core/model/system/optin/Optin.java`, table `OPTIN` — Optin defines optin campaigns for the system.
opt-in campaign definition of a store.
- fields: id: Long, startDate: Date, endDate: Date, optinType: OptinType, merchant: MerchantStore, code: String, description: String
- relations: merchant -> MerchantStore
- optinType values: NEWSLETTER, PROMOTIONS
- OptinRepository queries: `findByMerchant`, `findByMerchantAndCode`, `findByMerchantAndType`

## Optionable
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/Optionable.java`
(inferred) shared base for product and customer option types.
- fields: 

## Order
`sm-core-model/src/main/java/com/salesmanager/core/model/order/Order.java`, table `ORDERS`
purchase with totals, addresses, status and payment info.
- fields: id: Long, status: OrderStatus, lastModified: Date, customerId: Long, datePurchased: Date, orderDateFinished: Date, currencyValue: BigDecimal, total: BigDecimal, ipAddress: String, shoppingCartCode: String, channel: OrderChannel, orderType: OrderType, paymentType: PaymentType, paymentModuleCode: String, shippingModuleCode: String, customerAgreement: Boolean, confirmedAddress: Boolean, delivery: Delivery, billing: Billing, creditCard: CreditCard, currency: Currency, locale: Locale, merchant: MerchantStore, orderProducts: Set<OrderProduct>, orderTotal: Set<OrderTotal>, orderHistory: Set<OrderStatusHistory>, orderAttributes: Set<OrderAttribute>, customerEmailAddress: String
- relations: delivery -> Delivery, billing -> Billing, creditCard -> CreditCard, currency -> Currency, merchant -> MerchantStore, orderProducts -> OrderProduct, orderTotal -> OrderTotal, orderHistory -> OrderStatusHistory, orderAttributes -> OrderAttribute
- status values: ORDERED, PROCESSED, DELIVERED, REFUNDED, CANCELED
- channel values: ONLINE, API
- orderType values: ORDER, BOOKING
- paymentType values: CREDITCARD, FREE, COD, MONEYORDER, PAYPAL, INVOICE, DIRECTBANK, PAYMENTPLAN, ACCOUNTCREDIT
- OrderRepository queries: `findOne`

## OrderAccount
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderaccount/OrderAccount.java`, table `ORDER_ACCOUNT`
(inferred) account record linked to an order.
- fields: id: Long, order: Order, orderAccountStartDate: Date, orderAccountEndDate: Date, orderAccountBillDay: Integer, orderAccountProducts: Set<OrderAccountProduct>
- relations: order -> Order, orderAccountProducts -> OrderAccountProduct

## OrderAccountProduct
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderaccount/OrderAccountProduct.java`, table `ORDER_ACCOUNT_PRODUCT`
(inferred) product line linked to an order account.
- fields: orderAccountProductId: Long, orderAccount: OrderAccount, orderProduct: OrderProduct, orderAccountProductStartDate: Date, orderAccountProductEndDate: Date, orderAccountProductEot: Date, orderAccountProductAccountedDate: Date, orderAccountProductLastStatusDate: Date, orderAccountProductLastTransactionStatus: Integer, orderAccountProductPaymentFrequencyType: Integer, orderAccountProductStatus: Integer
- relations: orderAccount -> OrderAccount, orderProduct -> OrderProduct

## OrderAttribute
`sm-core-model/src/main/java/com/salesmanager/core/model/order/attributes/OrderAttribute.java`, table `ORDER_ATTRIBUTE` — Entity used for storing various attributes related to an Order
extra key and value on an order.
- fields: id: Long, key: String, value: String, order: Order
- relations: order -> Order

## OrderProduct
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProduct.java`, table `ORDER_PRODUCT`
product line copied into an order.
- fields: id: Long, sku: String, productName: String, productQuantity: int, oneTimeCharge: BigDecimal, order: Order, orderAttributes: Set<OrderProductAttribute>, prices: Set<OrderProductPrice>, downloads: Set<OrderProductDownload>
- relations: order -> Order, orderAttributes -> OrderProductAttribute, prices -> OrderProductPrice, downloads -> OrderProductDownload

## OrderProductAttribute
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductAttribute.java`, table `ORDER_PRODUCT_ATTRIBUTE`
option chosen for an order line.
- fields: id: Long, productAttributePrice: BigDecimal, productAttributeIsFree: boolean, productAttributeWeight: java.math.BigDecimal, orderProduct: OrderProduct, productOptionId: Long, productOptionValueId: Long, productAttributeName: String, productAttributeValueName: String
- relations: orderProduct -> OrderProduct

## OrderProductDownload
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductDownload.java`, table `ORDER_PRODUCT_DOWNLOAD`
download link for a digital order line.
- fields: id: Long, orderProduct: OrderProduct, orderProductFilename: String, maxdays: Integer, downloadCount: Integer
- relations: orderProduct -> OrderProduct
- OrderProductDownloadRepository queries: `findByOrderId`, `findOne`

## OrderProductPrice
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderproduct/OrderProductPrice.java`, table `ORDER_PRODUCT_PRICE`
price breakdown of an order line.
- fields: id: Long, orderProduct: OrderProduct, productPriceCode: String, productPrice: BigDecimal, productPriceSpecial: BigDecimal, productPriceSpecialStartDate: Date, productPriceSpecialEndDate: Date, defaultPrice: Boolean, productPriceName: String
- relations: orderProduct -> OrderProduct

## OrderStatusHistory
`sm-core-model/src/main/java/com/salesmanager/core/model/order/orderstatus/OrderStatusHistory.java`, table `ORDER_STATUS_HISTORY`
dated status change on an order.
- fields: id: Long, order: Order, status: OrderStatus, dateAdded: Date, customerNotified: java.lang.Integer, comments: String
- relations: order -> Order
- status values: ORDERED, PROCESSED, DELIVERED, REFUNDED, CANCELED
- OrderStatusHistoryRepository queries: `findByOrderId`

## OrderTotal
`sm-core-model/src/main/java/com/salesmanager/core/model/order/OrderTotal.java`, table `ORDER_TOTAL` — Order line items related to an order.
subtotal, tax, shipping or other total line.
- fields: id: Long, orderTotalCode: String, title: String, text: String, value: BigDecimal, module: String, orderValueType: OrderValueType, orderTotalType: OrderTotalType, sortOrder: int, order: Order
- relations: order -> Order
- orderValueType values: ONE_TIME, MONTHLY
- orderTotalType values: SHIPPING, HANDLING, TAX, PRODUCT, SUBTOTAL, TOTAL, CREDIT, REFUND

## Permission
`sm-core-model/src/main/java/com/salesmanager/core/model/user/Permission.java`, table `PERMISSION`
named right granted to groups.
- fields: id: Integer, permissionName: String, groups: List<Group>, auditSection: AuditSection
- relations: groups -> Group, auditSection -> AuditSection
- PermissionRepository queries: `findAll`, `findByGroups`, `findOne`

## Product
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/Product.java`, table `PRODUCT`
sellable item with prices, images, categories, variants and attributes.
- fields: id: Long, auditSection: AuditSection, descriptions: Set<ProductDescription>, availabilities: Set<ProductAvailability>, attributes: Set<ProductAttribute>, images: Set<ProductImage>, relationships: Set<ProductRelationship>, merchantStore: MerchantStore, categories: Set<Category>, variants: Set<ProductVariant>, dateAvailable: Date, available: boolean, preOrder: boolean, manufacturer: Manufacturer, type: ProductType, taxClass: TaxClass, productVirtual: boolean, productShipeable: boolean, productIsFree: boolean, productLength: BigDecimal, productWidth: BigDecimal, productHeight: BigDecimal, productWeight: BigDecimal, productReviewAvg: BigDecimal, productReviewCount: Integer, productOrdered: Integer, sortOrder: Integer, sku: String, refSku: String, condition: ProductCondition, rentalStatus: RentalStatus, rentalDuration: Integer, rentalPeriod: Integer, owner: Customer
- relations: auditSection -> AuditSection, descriptions -> ProductDescription, availabilities -> ProductAvailability, attributes -> ProductAttribute, images -> ProductImage, relationships -> ProductRelationship, merchantStore -> MerchantStore, categories -> Category, variants -> ProductVariant, manufacturer -> Manufacturer, type -> ProductType, taxClass -> TaxClass, owner -> Customer
- condition values: NEW, USED
- rentalStatus values: RENTED, AVAILABLE
- ProductRepository queries: `existsBySku`, `findBySku`

## ProductAttribute
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductAttribute.java`, table `PRODUCT_ATTRIBUTE`
option value assigned to a product.
- fields: id: Long, productAttributePrice: BigDecimal, productOptionSortOrder: Integer, productAttributeIsFree: boolean, productAttributeWeight: BigDecimal, attributeDefault: boolean, attributeRequired: boolean, attributeDisplayOnly: boolean, attributeDiscounted: boolean, productOption: ProductOption, productOptionValue: ProductOptionValue, attributePrice: String, attributeSortOrder: String, attributeAdditionalWeight: String, product: Product
- relations: productOption -> ProductOption, productOptionValue -> ProductOptionValue, product -> Product
- ProductAttributeRepository queries: `findByAttributeIds`, `findByOptionId`, `findByOptionValueId`, `findByProductId`, `findOne`, `findOptionsByCategoryLineage`

## ProductAvailability
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/availability/ProductAvailability.java`, table `PRODUCT_AVAILABILITY`
stock, dates and prices per product, variant or store.
- fields: auditSection: AuditSection, id: Long, product: Product, merchantStore: MerchantStore, productVariant: ProductVariant, sku: String, dimensions: ProductDimensions, productQuantity: Integer, productDateAvailable: Date, region: String, regionVariant: String, owner: String, productStatus: boolean, productIsAlwaysFreeShipping: boolean, available: Boolean, productQuantityOrderMin: Integer, productQuantityOrderMax: Integer, prices: Set<ProductPrice>
- relations: auditSection -> AuditSection, product -> Product, merchantStore -> MerchantStore, productVariant -> ProductVariant, dimensions -> ProductDimensions, prices -> ProductPrice
- PageableProductAvailabilityRepository queries: `getByProductId`, `getBySku`, `getBySku`, `listByStore`, `listByStore`
- ProductAvailabilityRepository queries: `getById`, `getById`, `getBySku`, `getBySku`

## ProductDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/description/ProductDescription.java`, table `PRODUCT_DESCRIPTION`
per-language product name and text.
- fields: product: Product, productHighlight: String, productExternalDl: String, seUrl: String, metatagTitle: String, metatagKeywords: String, metatagDescription: String
- relations: product -> Product

## ProductDimensions
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/ProductDimensions.java`
(inferred) embedded length, width, height and weight.
- fields: length: BigDecimal, width: BigDecimal, height: BigDecimal, weight: BigDecimal

## ProductImage
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/image/ProductImage.java`, table `PRODUCT_IMAGE`
image or video attached to a product.
- fields: id: Long, descriptions: List<ProductImageDescription>, productImage: String, defaultImage: boolean, imageType: int, productImageUrl: String, imageCrop: boolean, product: Product, sortOrder: Integer, image: InputStream
- relations: descriptions -> ProductImageDescription, product -> Product
- ProductImageRepository queries: `finById`, `findOne`

## ProductImageDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/image/ProductImageDescription.java`, table `PRODUCT_IMAGE_DESCRIPTION`
per-language image text.
- fields: productImage: ProductImage, altTag: String
- relations: productImage -> ProductImage

## ProductOption
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOption.java`, table `PRODUCT_OPTION`
selectable option or property name, such as size.
- fields: id: Long, productOptionSortOrder: Integer, productOptionType: String, descriptions: Set<ProductOptionDescription>, descriptionsList: List<ProductOptionDescription>, merchantStore: MerchantStore, readOnly: boolean, code: String
- relations: descriptions -> ProductOptionDescription, descriptionsList -> ProductOptionDescription, merchantStore -> MerchantStore
- PageableProductOptionRepository queries: `listOptions`
- ProductOptionRepository queries: `findByCode`, `findByName`, `findByReadOnly`, `findByStoreId`, `findOne`, `findOne`

## ProductOptionDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionDescription.java`, table `PRODUCT_OPTION_DESC`
per-language option name.
- fields: productOption: ProductOption, productOptionComment: String
- relations: productOption -> ProductOption

## ProductOptionSet
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionSet.java`, table `PRODUCT_OPTION_SET` — Create a list of option and option value in order to accelerate and prepare product attribute creation
set of options and values for a product type.
- fields: id: Long, code: String, option: ProductOption, values: List<ProductOptionValue>, productTypes: Set<ProductType>, store: MerchantStore, optionDisplayOnly: boolean
- relations: option -> ProductOption, values -> ProductOptionValue, productTypes -> ProductType, store -> MerchantStore
- ProductOptionSetRepository queries: `findByCode`, `findByProductType`, `findByStore`, `findOne`

## ProductOptionValue
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionValue.java`, table `PRODUCT_OPTION_VALUE`
possible value of an option, such as large.
- fields: id: Long, productOptionValueSortOrder: Integer, productOptionValueImage: String, productOptionDisplayOnly: boolean, code: String, descriptions: Set<ProductOptionValueDescription>, image: MultipartFile, descriptionsList: List<ProductOptionValueDescription>, merchantStore: MerchantStore
- relations: descriptions -> ProductOptionValueDescription, descriptionsList -> ProductOptionValueDescription, merchantStore -> MerchantStore
- PageableProductOptionValueRepository queries: `listOptionValues`
- ProductOptionValueRepository queries: `findByCode`, `findByName`, `findByReadOnly`, `findByStoreId`, `findOne`, `findOne`

## ProductOptionValueDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionValueDescription.java`, table `PRODUCT_OPTION_VALUE_DESCRIPTION`
per-language option value name.
- fields: productOptionValue: ProductOptionValue
- relations: productOptionValue -> ProductOptionValue

## ProductPrice
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/price/ProductPrice.java`, table `PRODUCT_PRICE`
price of a product in an availability record.
- fields: id: Long, descriptions: Set<ProductPriceDescription>, code: String, productPriceAmount: BigDecimal, productPriceType: ProductPriceType, defaultPrice: boolean, productPriceSpecialStartDate: Date, productPriceSpecialEndDate: Date, productPriceSpecialAmount: BigDecimal, productAvailability: ProductAvailability, productIdentifierId: Long
- relations: descriptions -> ProductPriceDescription, productAvailability -> ProductAvailability
- productPriceType values: ONE_TIME, MONTHLY
- ProductPriceRepository queries: `findByProduct`, `findByProduct`, `findByProductInventoty`, `findOne`

## ProductPriceDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/price/ProductPriceDescription.java`, table `PRODUCT_PRICE_DESCRIPTION`
per-language price label.
- fields: productPrice: ProductPrice, priceAppender: String
- relations: productPrice -> ProductPrice

## ProductRelationship
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/relationship/ProductRelationship.java`, table `PRODUCT_RELATIONSHIP`
link between products, such as a group or related item.
- fields: id: Long, store: MerchantStore, product: Product, relatedProduct: Product, code: String, active: boolean
- relations: store -> MerchantStore, product -> Product, relatedProduct -> Product

## ProductReview
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/review/ProductReview.java`, table `PRODUCT_REVIEW`
customer review of a product.
- fields: id: Long, audit: AuditSection, reviewRating: Double, reviewRead: Long, reviewDate: Date, status: Integer, customer: Customer, product: Product, descriptions: Set<ProductReviewDescription>
- relations: audit -> AuditSection, customer -> Customer, product -> Product, descriptions -> ProductReviewDescription
- ProductReviewRepository queries: `findByCustomer`, `findByProduct`, `findByProduct`, `findByProductAndCustomer`, `findByProductNoCustomers`, `findOne`

## ProductReviewDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/review/ProductReviewDescription.java`, table `PRODUCT_REVIEW_DESCRIPTION`
per-language review text.
- fields: productReview: ProductReview
- relations: productReview -> ProductReview

## ProductType
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/type/ProductType.java`, table `PRODUCT_TYPE`
category of product with its own option sets.
- fields: id: Long, auditSection: AuditSection, descriptions: Set<ProductTypeDescription>, code: String, allowAddToCart: Boolean, visible: Boolean, merchantStore: MerchantStore
- relations: auditSection -> AuditSection, descriptions -> ProductTypeDescription, merchantStore -> MerchantStore
- PageableProductTypeRepository queries: `listByStore`
- ProductTypeRepository queries: `findByCode`, `findByCode`, `findById`, `findById`, `findByIds`

## ProductTypeDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/type/ProductTypeDescription.java`, table `PRODUCT_TYPE_DESCRIPTION`
per-language product type name.
- fields: productType: ProductType
- relations: productType -> ProductType

## ProductVariant
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariant.java`, table `PRODUCT_VARIANT`
sellable combination of variations with its own SKU.
- fields: id: Long, auditSection: AuditSection, dateAvailable: Date, available: boolean, defaultSelection: boolean, variation: ProductVariation, product: Product, code: String, sortOrder: Integer, variationValue: ProductVariation, sku: String, productVariantGroup: ProductVariantGroup, availabilities: Set<ProductAvailability>
- relations: auditSection -> AuditSection, variation -> ProductVariation, product -> Product, variationValue -> ProductVariation, productVariantGroup -> ProductVariantGroup, availabilities -> ProductAvailability
- PageableProductVariantRepositoty queries: `findByProductId`
- ProductVariantRepository queries: `existsBySkuAndProduct`, `findById`, `findByIds`, `findByProductId`, `findBySku`, `findOne`

## ProductVariantGroup
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantGroup.java`, table `PRODUCT_VARIANT_GROUP` — Extra properties on a group of variants
group of variants sharing images.
- fields: id: Long, images: List<ProductVariantImage>, productVariants: Set<ProductVariant>, merchantStore: MerchantStore
- relations: images -> ProductVariantImage, productVariants -> ProductVariant, merchantStore -> MerchantStore
- PageableProductVariantGroupRepository queries: `findByProductId`
- ProductVariantGroupRepository queries: `finByProduct`, `finByProductVariant`, `findOne`

## ProductVariantImage
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantImage.java`, table `PRODUCT_VAR_IMAGE`
image tied to a variant group.
- fields: id: Long, productImage: String, defaultImage: boolean, productVariantGroup: ProductVariantGroup, descriptions: Set<ProductVariantImageDescription>
- relations: productVariantGroup -> ProductVariantGroup, descriptions -> ProductVariantImageDescription
- ProductVariantImageRepository queries: `finByProduct`, `finByProductVariant`, `finByProductVariantGroup`, `findOne`

## ProductVariantImageDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variant/ProductVariantImageDescription.java`, table `PRODUCT_VAR_IMAGE_DESCRIPTION`
per-language variant image text.
- fields: productVariantImage: ProductVariantImage, product: Product, altTag: String
- relations: productVariantImage -> ProductVariantImage, product -> Product

## ProductVariation
`sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/variation/ProductVariation.java`, table `PRODUCT_VARIATION` — Product configuration pre 3.0 Contains possible product variations color - red size - small
option and value pair used to build variants.
- fields: auditSection: AuditSection, id: Long, merchantStore: MerchantStore, productOption: ProductOption, productOptionValue: ProductOptionValue, code: String, sortOrder: Integer, variantDefault: boolean
- relations: auditSection -> AuditSection, merchantStore -> MerchantStore, productOption -> ProductOption, productOptionValue -> ProductOptionValue
- PageableProductVariationRepository queries: `list`
- ProductVariationRepository queries: `findByCode`, `findByIds`, `findOne`, `findOne`

## Quote
`sm-core-model/src/main/java/com/salesmanager/core/model/shipping/Quote.java`, table `SHIPPING_QUOTE` — Shipping quote received from external shipping quote module or calculated internally
saved shipping quote for an order (SHIPPING_QUOTE).
- fields: id: Long, orderId: Long, customerId: Long, cartId: Long, module: String, optionName: String, optionCode: String, optionDeliveryDate: Date, optionShippingDate: Date, quoteDate: Date, estimatedNumberOfDays: Integer, price: BigDecimal, handling: BigDecimal, freeShipping: boolean, ipAddress: String, delivery: Delivery
- relations: delivery -> Delivery
- ShippingQuoteRepository queries: `findByOrder`

## RemoteUser
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/RemoteUser.java`
(inferred) external-provider user identity for social login.
- fields: 

## ShippingOrigin
`sm-core-model/src/main/java/com/salesmanager/core/model/shipping/ShippingOrigin.java`, table `SHIPING_ORIGIN`
store address that parcels ship from.
- fields: id: Long, active: boolean, merchantStore: MerchantStore, address: String, city: String, postalCode: String, state: String, country: Country, zone: Zone
- relations: merchantStore -> MerchantStore, country -> Country, zone -> Zone
- ShippingOriginRepository queries: `findByStore`

## ShoppingCart
`sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCart.java`, table `SHOPPING_CART` — <p>Shopping cart is responsible for storing and carrying shopping cart information.Shopping Cart consists of {@link ShoppingCartItem} which represents individual lines items associated with the shopping cart</p>
open cart identified by a code.
- fields: auditSection: AuditSection, id: Long, shoppingCartCode: String, lineItems: Set<ShoppingCartItem>, merchantStore: MerchantStore, customerId: Long, orderId: Long, ipAddress: String, promoCode: String, promoAdded: Date, obsolete: boolean
- relations: auditSection -> AuditSection, lineItems -> ShoppingCartItem, merchantStore -> MerchantStore
- ShoppingCartRepository queries: `findByCode`, `findByCode`, `findByCustomer`, `findById`, `findOne`

## ShoppingCartAttributeItem
`sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCartAttributeItem.java`, table `SHOPPING_CART_ATTR_ITEM`
option chosen for a cart item.
- fields: id: Long, auditSection: AuditSection, productAttributeId: Long, productAttribute: ProductAttribute, shoppingCartItem: ShoppingCartItem
- relations: auditSection -> AuditSection, productAttribute -> ProductAttribute, shoppingCartItem -> ShoppingCartItem

## ShoppingCartItem
`sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCartItem.java`, table `SHOPPING_CART_ITEM`
product line inside a cart.
- fields: id: Long, shoppingCart: ShoppingCart, quantity: Integer, auditSection: AuditSection, productId: Long, sku: String, productVirtual: boolean, attributes: Set<ShoppingCartAttributeItem>, variant: Long, itemPrice: BigDecimal, subTotal: BigDecimal, finalPrice: FinalPrice, product: Product, obsolete: boolean
- relations: shoppingCart -> ShoppingCart, auditSection -> AuditSection, attributes -> ShoppingCartAttributeItem, product -> Product
- ShoppingCartItemRepository queries: `deleteById`, `findOne`

## SystemConfiguration
`sm-core-model/src/main/java/com/salesmanager/core/model/system/SystemConfiguration.java`, table `SYSTEM_CONFIGURATION` — Global system configuration information
platform-wide setting.
- fields: id: Long, key: String, value: String, auditSection: AuditSection
- relations: auditSection -> AuditSection
- SystemConfigurationRepository queries: `findByKey`

## SystemNotification
`sm-core-model/src/main/java/com/salesmanager/core/model/system/SystemNotification.java`, table `SYSTEM_NOTIFICATION`
platform notice record.
- fields: id: Long, key: String, value: String, merchantStore: MerchantStore, user: User, startDate: Date, endDate: Date, auditSection: AuditSection
- relations: merchantStore -> MerchantStore, user -> User, auditSection -> AuditSection

## TaxClass
`sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxclass/TaxClass.java`, table `TAX_CLASS`
tax category assigned to products.
- fields: id: Long, code: String, title: String, products: List<Product>, merchantStore: MerchantStore, taxRates: List<TaxRate>
- relations: products -> Product, merchantStore -> MerchantStore, taxRates -> TaxRate
- TaxClassRepository queries: `findByCode`, `findByStore`, `findByStoreAndCode`

## TaxRate
`sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxrate/TaxRate.java`, table `TAX_RATE`
tax percentage by zone, country and class.
- fields: id: Long, auditSection: AuditSection, taxPriority: Integer, taxRate: BigDecimal, code: String, piggyback: boolean, taxClass: TaxClass, merchantStore: MerchantStore, descriptions: List<TaxRateDescription>, country: Country, zone: Zone, stateProvince: String, parent: TaxRate, taxRates: List<TaxRate>, rateText: String
- relations: auditSection -> AuditSection, taxClass -> TaxClass, merchantStore -> MerchantStore, descriptions -> TaxRateDescription, country -> Country, zone -> Zone
- TaxRateRepository queries: `findByMerchantAndProvinceAndCountryAndLanguage`, `findByMerchantAndZoneAndCountryAndLanguage`, `findByStore`, `findByStoreAndCode`, `findByStoreAndId`, `findByStoreAndLanguage`, `findOne`

## TaxRateDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/tax/taxrate/TaxRateDescription.java`, table `TAX_RATE_DESCRIPTION`
per-language tax rate name.
- fields: taxRate: TaxRate
- relations: taxRate -> TaxRate

## Transaction
`sm-core-model/src/main/java/com/salesmanager/core/model/payments/Transaction.java`, table `SM_TRANSACTION`
payment transaction tied to an order (SM_TRANSACTION).
- fields: id: Long, auditSection: AuditSection, order: Order, amount: BigDecimal, transactionDate: Date, transactionType: TransactionType, paymentType: PaymentType, details: String, transactionDetails: Map<String,String>
- relations: auditSection -> AuditSection, order -> Order
- transactionType values: INIT, AUTHORIZE, CAPTURE, AUTHORIZECAPTURE, REFUND, OK
- paymentType values: CREDITCARD, FREE, COD, MONEYORDER, PAYPAL, INVOICE, DIRECTBANK, PAYMENTPLAN, ACCOUNTCREDIT
- TransactionRepository queries: `findByDates`, `findByOrder`

## User
`sm-core-model/src/main/java/com/salesmanager/core/model/user/User.java`, table `USERS` — User management
admin user of a store with groups.
- fields: id: Long, adminName: String, groups: List<Group>, adminEmail: String, adminPassword: String, merchantStore: MerchantStore, firstName: String, active: boolean, lastName: String, defaultLanguage: Language, question1: String, question2: String, question3: String, answer1: String, answer2: String, answer3: String, auditSection: AuditSection, lastAccess: Date, loginTime: Date, credentialsResetRequest: CredentialsReset
- relations: groups -> Group, merchantStore -> MerchantStore, defaultLanguage -> Language, auditSection -> AuditSection, credentialsResetRequest -> CredentialsReset
- PageableUserRepository queries: `listAll`, `listByStore`, `listByStoreIds`
- UserRepository queries: `findAll`, `findByResetPasswordToken`, `findByStore`, `findByUserAndStore`, `findByUserId`, `findByUserName`, `findByUserName`, `findOne`

## UserConnection
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnection.java`, table `UserConnection`
(inferred) social login link between a user and a provider.
- fields: 

## UserConnectionPK
`sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnectionPK.java` — Identity key for storing spring social objects
(inferred) composite key of a social connection.
- fields: userId: String, providerId: String, providerUserId: String

## Zone
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/zone/Zone.java`, table `ZONE`
state or province within a country.
- fields: id: Long, descriptions: List<ZoneDescription>, country: Country, name: String, code: String
- relations: descriptions -> ZoneDescription, country -> Country
- ZoneRepository queries: `findByCode`, `listByLanguage`, `listByLanguageAndCountry`

## ZoneDescription
`sm-core-model/src/main/java/com/salesmanager/core/model/reference/zone/ZoneDescription.java`, table `ZONE_DESCRIPTION`
per-language zone name.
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
