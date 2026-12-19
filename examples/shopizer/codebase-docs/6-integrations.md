# Integrations and configuration
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Outside systems the code calls, found from library calls on fields. Config values are never read, only key names.

## Outside calls
| library class | methods | called from |
|---|---|---|
| `ThreadLocal` | get, remove, set | UserContext |
| `com.amazonaws.services.s3.AmazonS3` | createBucket, deleteObject, doesBucketExistV2, getObject, listBuckets, listObjectsV2, putObject | S3ProductContentFileManager, S3StaticContentAssetsManagerImpl |
| `com.amazonaws.services.s3.model.AmazonS3Exception` | getErrorMessage | S3ProductContentFileManager, S3StaticContentAssetsManagerImpl |
| `com.amazonaws.services.simpleemail.AmazonSimpleEmailService` | sendEmail | SESEmailSenderImpl |
| `com.maxmind.geoip2.DatabaseReader` | city | GeoLocationImpl |
| `freemarker.template.Configuration` | getTemplate, setClassForTemplateLoading | DefaultEmailSenderImpl, SESEmailSenderImpl |
| `modules.commons.search.SearchModule` | configure, delete, getDocument, index, searchKeywords, searchProducts | SearchServiceImpl |
| `org.kie.api.KieServices` | getRepository, newKieBuilder, newKieContainer, newKieFileSystem | DroolsBeanFactory |
| `org.springframework.cache.Cache` | evict, get, getNativeCache, put | CacheUtils |
| `org.springframework.context.ApplicationContext` | getMessage | LabelUtils |
| `org.springframework.context.ApplicationEventPublisher` | publishEvent | ProductImageServiceImpl, PublishProductAspect |
| `org.springframework.core.env.Environment` | getProperty | DbConfig, DefaultController |
| `org.springframework.core.io.support.ResourcePatternResolver` | getResources | ZonesLoader |
| `org.springframework.data.jpa.repository.JpaRepository` | count, delete, findAll, flush, getOne, saveAll, saveAndFlush | SalesManagerEntityServiceImpl |
| `org.springframework.mail.javamail.JavaMailSender` | send | DefaultEmailSenderImpl |
| `org.springframework.security.authentication.AuthenticationManager` | authenticate | AuthenticateCustomerApi, AuthenticateUserApi, facade.CustomerFacadeImpl |
| `org.springframework.security.core.userdetails.UserDetailsService` | loadUserByUsername | AuthenticateCustomerApi, AuthenticateUserApi, JWTAdminAuthenticationManager, JWTAdminAuthenticationProvider, JWTCustomerAuthenticationManager, JWTCustomerAuthenticationProvider +1 |
| `org.springframework.security.crypto.password.PasswordEncoder` | encode, matches | CustomerPopulator, JWTAdminAuthenticationProvider, JWTCustomerAuthenticationProvider, PersistableUserPopulator, SecurityFacadeImpl, UserFacadeImpl +3 |
| `org.springframework.security.web.RedirectStrategy` | sendRedirect | UserAuthenticationSuccessHandler |
| `org.springframework.security.web.savedrequest.RequestCache` | getRequest, removeRequest | ServicesAuthenticationSuccessHandler |

## Messaging, schedules, startup
| kind | detail | handler |
|---|---|---|
| event | value=ApplicationReadyEvent.class | `ShopApplicationConfiguration.applicationReadyCode` |
| main |  | `ShopApplication.main` |

## Configuration keys by file
### `sm-shop/src/test/resources/application-test.properties`
`server.port`, `spring.jpa.properties.hibernate.default_schema`, `logging.level.org.hibernate.SQL`, `logging.level.com.zaxxer.hikari.HikariConfig`, `logging.level.org.hibernate.type.descriptor.sql.BasicBinder`, `logging.level.org.springframework`, `logging.level.com.shopizer`, `logging.level.org.hibernate`, `logging.level.org.apache.http`, `server.error.whitelabel.enabled`, `spring.servlet.multipart.max-file-size`, `spring.servlet.multipart.max-request-size`, `spring.main.allow-bean-definition-overriding`, `management.endpoints.enabled-by-default`, `management.endpoint.info.enabled`, `management.endpoint.health.enabled`, `management.endpoint.health.sensitive`, `management.endpoint.health.show-details`, `management.health.probes.enabled`, `management.endpoint.health.group.global.include`, `management.security.enabled`
### `sm-shop/src/main/resources/application.properties`
`server.port`, `spring.jpa.properties.hibernate.default_schema`, `logging.level.org.hibernate.SQL`, `logging.level.com.zaxxer.hikari.HikariConfig`, `logging.level.org.hibernate.type.descriptor.sql.BasicBinder`, `logging.level.org.springframework`, `logging.level.com.shopizer`, `logging.level.org.hibernate`, `logging.level.org.apache.http`, `server.error.whitelabel.enabled`, `spring.servlet.multipart.max-file-size`, `spring.servlet.multipart.max-request-size`, `spring.jpa.hibernate.use-new-id-generator-mappings`, `spring.main.allow-bean-definition-overriding`, `application-description`, `application-version`, `build.timestamp`, `management.endpoints.web.exposure.include`, `management.endpoint.health.show-details`, `management.endpoint.health.show-components`, `management.health.elasticsearch.enabled`, `management.health.mail.enabled`, `management.health.ping.enabled`
### `sm-core/src/test/resources/application.properties`
`spring.jpa.hibernate.use-new-id-generator-mappings`, `spring.main.allow-bean-definition-overriding`, `logging.level.org.springframework.web`, `logging.level.org.springframework.security`, `logging.level.com.shopizer`, `logging.level.org.hibernate`, `logging.level.org.apache.http.headers`, `logging.level.org.apache.http.client`, `logging.level.org.apache.http.impl`, `logging.level.org.apache.http.wire`, `logging.level.com.salesmanager`, `spring.jpa.properties.hibernate.default_schema`, `shopizer.test`

## Classes that read config or switch on profiles
| class | keys | condition |
|---|---|---|
| `ApplicationSearchConfiguration` | `search.*` |  |
| `DataConfiguration` | `db.driverClass`, `db.jdbcUrl`, `db.user`, `db.password`, `hibernate.hbm2ddl.auto`, `hibernate.dialect`, `db.show.sql`, `db.preferredTestQuery`, `db.schema`, `db.preferredTestQuery`, `db.minPoolSize`, `db.maxPoolSize` |  |
| `DroolsBeanFactory` | `config.shipping.rule.priceByDistance`, `config.shipping.rule.shippingModuleDecision` |  |
| `IndexProductEventListener` | `search.noindex` |  |
| `GCPCacheManagerImpl` | `config.cms.gcp.bucket` |  |
| `EmailComponent` | `config.emailSender` |  |
| `SESEmailSenderImpl` | `config.emailSender.region` |  |
| `ShippingDistancePreProcessorImpl` | `config.shippingDistancePreProcessor.apiKey`, `config.shippingDistancePreProcessor.acceptedZones` |  |
| `SearchServiceImpl` | `search.noindex` |  |
| `LocationImageConfig` | `config.cms.contentUrl`, `config.cms.method`, `config.cms.static.path` |  |
| `InitializationLoader` | `db.init.data` |  |
| `AuthenticateCustomerApi` | `authToken.header` |  |
| `AuthenticateUserApi` | `authToken.header` |  |
| `MerchantConfigurationFacadeImpl` | `config.displayShipping` |  |
| `ProductDefinitionFacadeImpl` |  | @Profile({ "default", "cloud", "gcp", "aws", "mysql", "local" }) |
| `ProductFacadeImpl` |  | @Profile({ "default", "cloud", "gcp", "aws", "mysql" , "local" }) |
| `ProductFacadeV2Impl` |  | @Profile({ "default", "cloud", "gcp", "aws", "mysql" , "local" }) |
| `ProductInventoryFacadeImpl` |  | @Profile({ "default", "cloud", "gcp", "aws", "mysql", "local" }) |
| `AuthenticationTokenFilter` | `authToken.header` |  |
| `JWTTokenUtil` | `jwt.secret`, `jwt.expiration` |  |
| `CustomAuthenticationManager` | `authToken.header` |  |
| `CaptchaRequestUtils` | `config.recaptcha.secretKey` |  |

## Build
| module | version | file |
|---|---|---|
| `shopizer` | 3.2.5 | `pom.xml` |
| `sm-core` | (inherited) | `sm-core/pom.xml` |
| `sm-core-model` | (inherited) | `sm-core-model/pom.xml` |
| `sm-core-modules` | (inherited) | `sm-core-modules/pom.xml` |
| `sm-shop` | (inherited) | `sm-shop/pom.xml` |
| `sm-shop-model` | (inherited) | `sm-shop-model/pom.xml` |

Dependencies: antisamy, aws-java-sdk-s3, aws-java-sdk-ses, braintree-java, commons-collections, commons-collections4, commons-fileupload, commons-io, commons-lang3, commons-rng-simple, commons-validator, drools-compiler, drools-core, drools-decisiontables, ehcache, freemarker, geoip2, google-cloud-storage, google-maps-services, guava, h2, hibernate-ehcache, httpclient, infinispan-core, infinispan-tree, jackson-annotations, jackson-core, jackson-databind, javax.annotation-api, javax.inject, javax.mail-api, jjwt, json, json-simple, junit-vintage-engine, kie-ci, kie-spring, mail, mapstruct, merchantsdk, mysql-connector-java, passay, shipping-canadapost-spring-boot-starter, shopizer-commons, shopizer-search-opensearch-spring-boot-starter, sm-core, sm-core-model, sm-core-modules, sm-shop-model, spring-boot-starter-actuator, spring-boot-starter-aop, spring-boot-starter-data-jpa, spring-boot-starter-security, spring-boot-starter-test, spring-boot-starter-tomcat, spring-context-support, spring-core, spring-security-test, spring-webmvc, springfox-swagger-ui, springfox-swagger2, stripe-java, tomcat-embed-jasper, validation-api
