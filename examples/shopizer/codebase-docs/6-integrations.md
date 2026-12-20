# Integrations and configuration
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [Outside calls](#outside-calls): the outside systems the code talks to, and which classes call them
2. [Messaging, schedules, startup](#messaging-schedules-startup): code that runs without an HTTP request
3. [Configuration keys by file](#configuration-keys-by-file): which settings each config file sets, grouped by their first word
4. [Classes that read config](#classes-that-read-config): which class uses which setting
5. [Classes that run only under a profile or setting](#classes-that-run-only-under-a-profile-or-setting): classes that are on or off depending on the profile or a setting
6. [Build](#build): modules, versions and libraries

Outside systems the code calls, found from library calls on fields. Config values are never read, only key names.

## Outside calls
| library class | package | methods | called from |
|---|---|---|---|
| `AmazonS3` | com.amazonaws.services.s3 | createBucket, deleteObject, doesBucketExistV2, getObject, listBuckets, listObjectsV2, putObject | S3ProductContentFileManager, S3StaticContentAssetsManagerImpl |
| `AmazonS3Exception` | com.amazonaws.services.s3.model | getErrorMessage | S3ProductContentFileManager, S3StaticContentAssetsManagerImpl |
| `AmazonSimpleEmailService` | com.amazonaws.services.simpleemail | sendEmail | SESEmailSenderImpl |
| `Configuration` | freemarker.template | getTemplate, setClassForTemplateLoading | DefaultEmailSenderImpl, SESEmailSenderImpl |
| `DatabaseReader` | com.maxmind.geoip2 | city | GeoLocationImpl |
| `JavaMailSender` | org.springframework.mail.javamail | send | DefaultEmailSenderImpl |
| `JpaRepository` | org.springframework.data.jpa.repository | count, delete, findAll, flush, getOne, saveAll, saveAndFlush | SalesManagerEntityServiceImpl |
| `KieServices` | org.kie.api | getRepository, newKieBuilder, newKieContainer, newKieFileSystem | DroolsBeanFactory |
| `SearchModule` | modules.commons.search | configure, delete, getDocument, index, searchKeywords, searchProducts | SearchServiceImpl |

Not listed, because they run inside the application (framework and JDK): `ThreadLocal`, `Cache`, `ApplicationContext`, `ApplicationEventPublisher`, `Environment`, `ResourcePatternResolver`, `AuthenticationManager`, `UserDetailsService`, `PasswordEncoder`, `RedirectStrategy`, `RequestCache`.

## Messaging, schedules, startup
| kind | detail | handler |
|---|---|---|
| event | value=ApplicationReadyEvent.class | `ShopApplicationConfiguration.applicationReadyCode` |
| main |  | `ShopApplication.main` |

## Configuration keys by file

### `sm-shop/src/main/resources/application.properties`

| group | keys |
|---|---|
| `-` | `application-description`, `application-version` |
| `build` | `timestamp` |
| `logging` | `level.org.hibernate.SQL`, `level.com.zaxxer.hikari.HikariConfig`, `level.org.hibernate.type.descriptor.sql.BasicBinder`, `level.org.springframework`, `level.com.shopizer`, `level.org.hibernate`, `level.org.apache.http` |
| `management` | `endpoints.web.exposure.include`, `endpoint.health.show-details`, `endpoint.health.show-components`, `health.elasticsearch.enabled`, `health.mail.enabled`, `health.ping.enabled` |
| `server` | `port`, `error.whitelabel.enabled` |
| `spring` | `jpa.properties.hibernate.default_schema`, `servlet.multipart.max-file-size`, `servlet.multipart.max-request-size`, `jpa.hibernate.use-new-id-generator-mappings`, `main.allow-bean-definition-overriding` |

### `sm-core/src/test/resources/application.properties` (tests only)

| group | keys |
|---|---|
| `logging` | `level.org.springframework.web`, `level.org.springframework.security`, `level.com.shopizer`, `level.org.hibernate`, `level.org.apache.http.headers`, `level.org.apache.http.client`, `level.org.apache.http.impl`, `level.org.apache.http.wire`, `level.com.salesmanager` |
| `shopizer` | `test` |
| `spring` | `jpa.hibernate.use-new-id-generator-mappings`, `main.allow-bean-definition-overriding`, `jpa.properties.hibernate.default_schema` |

### `sm-shop/src/test/resources/application-test.properties` (tests only)

| group | keys |
|---|---|
| `logging` | `level.org.hibernate.SQL`, `level.com.zaxxer.hikari.HikariConfig`, `level.org.hibernate.type.descriptor.sql.BasicBinder`, `level.org.springframework`, `level.com.shopizer`, `level.org.hibernate`, `level.org.apache.http` |
| `management` | `endpoints.enabled-by-default`, `endpoint.info.enabled`, `endpoint.health.enabled`, `endpoint.health.sensitive`, `endpoint.health.show-details`, `health.probes.enabled`, `endpoint.health.group.global.include`, `security.enabled` |
| `server` | `port`, `error.whitelabel.enabled` |
| `spring` | `jpa.properties.hibernate.default_schema`, `servlet.multipart.max-file-size`, `servlet.multipart.max-request-size`, `main.allow-bean-definition-overriding` |

## Classes that read config
| class | keys |
|---|---|
| `ApplicationSearchConfiguration` | `search.*` |
| `AuthenticateCustomerApi` | `authToken.header` |
| `AuthenticateUserApi` | `authToken.header` |
| `AuthenticationTokenFilter` | `authToken.header` |
| `CaptchaRequestUtils` | `config.recaptcha.secretKey` |
| `CustomAuthenticationManager` | `authToken.header` |
| `DataConfiguration` | `db.driverClass`, `db.jdbcUrl`, `db.user`, `db.password`, `hibernate.hbm2ddl.auto`, `hibernate.dialect`, `db.show.sql`, `db.preferredTestQuery`, `db.schema`, `db.minPoolSize`, `db.maxPoolSize` |
| `DroolsBeanFactory` | `config.shipping.rule.priceByDistance`, `config.shipping.rule.shippingModuleDecision` |
| `EmailComponent` | `config.emailSender` |
| `GCPCacheManagerImpl` | `config.cms.gcp.bucket` |
| `IndexProductEventListener` | `search.noindex` |
| `InitializationLoader` | `db.init.data` |
| `JWTTokenUtil` | `jwt.secret`, `jwt.expiration` |
| `LocationImageConfig` | `config.cms.contentUrl`, `config.cms.method`, `config.cms.static.path` |
| `MerchantConfigurationFacadeImpl` | `config.displayShipping` |
| `SESEmailSenderImpl` | `config.emailSender.region` |
| `SearchServiceImpl` | `search.noindex` |
| `ShippingDistancePreProcessorImpl` | `config.shippingDistancePreProcessor.apiKey`, `config.shippingDistancePreProcessor.acceptedZones` |

## Classes that run only under a profile or setting
| class | condition |
|---|---|
| `ProductDefinitionFacadeImpl` | `@Profile({ "default", "cloud", "gcp", "aws", "mysql", "local" })` |
| `ProductFacadeImpl` | `@Profile({ "default", "cloud", "gcp", "aws", "mysql" , "local" })` |
| `ProductFacadeV2Impl` | `@Profile({ "default", "cloud", "gcp", "aws", "mysql" , "local" })` |
| `ProductInventoryFacadeImpl` | `@Profile({ "default", "cloud", "gcp", "aws", "mysql", "local" })` |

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
