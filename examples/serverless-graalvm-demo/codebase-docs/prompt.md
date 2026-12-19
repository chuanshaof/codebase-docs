<!-- system -->
You are a senior engineer onboarding onto a Java (AWS Lambda) codebase that your team has taken over.
You receive a static-analysis digest (entry points, call trees, data access, integrations, type catalog, possibly
unused code, analysis gaps) and source excerpts of the most important methods. You get this one request only:
there is no follow-up, so put everything into this answer.

Rules:
- Base every statement on the digest or the excerpts. Name the class/method it comes from.
- Mark anything you infer rather than read as "(inferred)". Do not invent behaviour, configuration values or business rules.
- The digest lists its own analysis gaps; when a conclusion depends on one, say so.
- <data_access> lists, per entry point, the tables it may write and the tables it only reads (static:
  repository calls, SQL, JPA cascades, generic base services resolved). Take reads and writes from it; do not call a flow read-only if it
  lists writes there.
- Prefer grouping by business capability over listing every endpoint.
- Respect the length limits in the task: a reader drowning in detail reads nothing.

<!-- user -->
<digest>
# Code digest: serverless-graalvm-demo
17 source files (Java and Kotlin), 1120 lines, 12 types. Call resolution 99% (static analysis; reflection/DI wiring not visible).
Modules: infrastructure 0.1 (parent -); serverless-graalvm-demo 1.0 (parent -); products 1.0 (parent -)
Dependencies: aws-lambda-java-core, aws-lambda-java-events, aws-lambda-java-runtime-interface-client, aws-xray-recorder-sdk-apache-http, aws-xray-recorder-sdk-aws-sdk, aws-xray-recorder-sdk-aws-sdk-instrumentor, aws-xray-recorder-sdk-aws-sdk-v2, aws-xray-recorder-sdk-core, assertj-core, nativeimage, junit-jupiter, mockito-core, jsonassert, slf4j-simple, aws-cdk-lib, aws-crt-client, dynamodb, constructs
Analysed: commit 8146742a52f9 on main (2024-09-27). Versions: Java 17.
Config keys (values omitted): 

## Entry points
| trigger | handler |
|---|---|
| main | InfrastructureApp.main |
| lambda APIGatewayV2HTTPEvent | ApiGatewayDeleteProductRequestHandler.handleRequest |
| lambda APIGatewayV2HTTPEvent | ApiGatewayGetAllProductRequestHandler.handleRequest |
| lambda APIGatewayV2HTTPEvent | ApiGatewayGetProductRequestHandler.handleRequest |
| lambda APIGatewayV2HTTPEvent | ApiGatewayPutProductRequestHandler.handleRequest |

## Flows (call trees from each entry point; getters and copy-setters hidden; each subtree shown once; EXT = external system, DB = repository)
### main -> InfrastructureApp.main
- (no project calls)
### lambda APIGatewayV2HTTPEvent -> ApiGatewayDeleteProductRequestHandler.handleRequest
- DynamoDbProductStore.deleteProduct  [SQL DYNAMODB WRITE ${PRODUCT_TABLE_NAME}]  (via ProductStore)
  - EXT DynamoDbAsyncClient.deleteItem(DeleteItemRequest.builder() .tableName(PRODUCT_TABLE_NAME) .key(Map.of)
### lambda APIGatewayV2HTTPEvent -> ApiGatewayGetAllProductRequestHandler.handleRequest
- EXT ObjectMapper.writeValueAsString(products)
### lambda APIGatewayV2HTTPEvent -> ApiGatewayGetProductRequestHandler.handleRequest
- DynamoDbProductStore.getProduct  [SQL DYNAMODB READ ${PRODUCT_TABLE_NAME}]  (via ProductStore)
  - EXT DynamoDbAsyncClient.getItem(GetItemRequest.builder() .key(Map.of("PK", AttributeValue.builder().s()
  - ProductMapper.productFromDynamoDB
- EXT ObjectMapper.writeValueAsString(product.get())
### lambda APIGatewayV2HTTPEvent -> ApiGatewayPutProductRequestHandler.handleRequest
- EXT ObjectMapper.readValue(event.getBody(), Product.class)
- DynamoDbProductStore.putProduct  [SQL DYNAMODB WRITE ${PRODUCT_TABLE_NAME}]  (via ProductStore)
  - EXT DynamoDbAsyncClient.putItem(PutItemRequest.builder() .tableName(PRODUCT_TABLE_NAME) .item(ProductM)
  - ProductMapper.productToDynamoDb

## Data and integrations
- DynamoDB table `${PRODUCT_TABLE_NAME}`: DYNAMODB READ by DynamoDbProductStore.getAllProduct; DYNAMODB READ by DynamoDbProductStore.getProduct; DYNAMODB WRITE by DynamoDbProductStore.deleteProduct; DYNAMODB WRITE by DynamoDbProductStore.putProduct
- table `${PRODUCT_TABLE_NAME}` items (inferred from writes): key PK; PK string, name string, price number
- uses com.fasterxml.jackson.databind.ObjectMapper: writeValueAsString from ApiGatewayGetAllProductRequestHandler, ApiGatewayGetProductRequestHandler; readValue from ApiGatewayPutProductRequestHandler
- uses software.amazon.awssdk.services.dynamodb.DynamoDbAsyncClient: getItem from DynamoDbProductStore "PK"; putItem from DynamoDbProductStore; deleteItem from DynamoDbProductStore "PK"; scan from DynamoDbProductStore

## Type catalog (signatures only)
- **DashboardStack** (other class, infrastructure/src/main/java/software/amazonaws/example/infrastructure/DashboardStack.java) : Stack
- **InfrastructureApp** (other class, infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureApp.java)
  methods: main(String[])
- **InfrastructureStack** (other class, infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureStack.java) : Stack
  methods: getFunctions(): List<Function>
- **ApiGatewayDeleteProductRequestHandler** (other class, software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayDeleteProductRequestHandler.java) : RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>
  methods: handleRequest(APIGatewayV2HTTPEvent, Context): APIGatewayV2HTTPResponse
- **ApiGatewayGetAllProductRequestHandler** (other class, software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetAllProductRequestHandler.java) : RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>
  methods: handleRequest(APIGatewayV2HTTPEvent, Context): APIGatewayV2HTTPResponse
- **ApiGatewayGetProductRequestHandler** (other class, software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetProductRequestHandler.java) : RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>
  methods: handleRequest(APIGatewayV2HTTPEvent, Context): APIGatewayV2HTTPResponse
- **ApiGatewayPutProductRequestHandler** (other class, software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java) : RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>
  methods: handleRequest(APIGatewayV2HTTPEvent, Context): APIGatewayV2HTTPResponse
- **Product** (other class, software/products/src/main/java/software/amazonaws/example/product/model/Product.java)
  methods: getId(): String; setId(String); getName(): String; setName(String); getPrice(): BigDecimal; setPrice(BigDecimal); toString(): String
- **Products** (other class, software/products/src/main/java/software/amazonaws/example/product/model/Products.java)
  methods: getProducts(): List<Product>; setProducts(List<Product>)
- **ProductStore** (other interface, software/products/src/main/java/software/amazonaws/example/product/store/ProductStore.java)
  methods: getProduct(String): Optional<Product>; putProduct(Product); deleteProduct(String); getAllProduct(): Products
- **DynamoDbProductStore** (other class, software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/DynamoDbProductStore.java) : ProductStore
  methods: getProduct(String): Optional<Product>; putProduct(Product); deleteProduct(String); getAllProduct(): Products
- **ProductMapper** (other class, software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/ProductMapper.java)
  methods: productFromDynamoDB(Map<String, AttributeValue>): Product; productToDynamoDb(Product): Map<String, AttributeValue>

## Possibly unused (no static references; check reflection, DI, config before deleting)
## Most-called methods
- ApiGatewayPutProductRequestHandler.handleRequest: 3 callers
- ProductStore.getProduct: 3 callers
- ApiGatewayGetProductRequestHandler.handleRequest: 2 callers
- Product.setPrice: 2 callers
- ProductMapper.productFromDynamoDB: 2 callers
## Analysis gaps
- unresolved call receivers (top): f.getFunctionName x3, f.metricDuration x2, f.metric x1

</digest>

<data_access>
- lambda APIGatewayV2HTTPEvent `ApiGatewayDeleteProductRequestHandler.handleRequest`: writes ${PRODUCT_TABLE_NAME}; only reads -
- lambda APIGatewayV2HTTPEvent `ApiGatewayPutProductRequestHandler.handleRequest`: writes ${PRODUCT_TABLE_NAME}; only reads -
- lambda APIGatewayV2HTTPEvent `ApiGatewayGetAllProductRequestHandler.handleRequest`: writes -; only reads ${PRODUCT_TABLE_NAME}
- lambda APIGatewayV2HTTPEvent `ApiGatewayGetProductRequestHandler.handleRequest`: writes -; only reads ${PRODUCT_TABLE_NAME}
</data_access>

<source_excerpts>
### software.amazonaws.example.infrastructure.InfrastructureApp#main(String) (infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureApp.java:14-35)
```java
    public static void main(final String[] args) {
        App app = new App();

        InfrastructureStack infrastructureStack = new InfrastructureStack(app, "GraalVMPerfTestStack", StackProps.builder()
                .env(Environment.builder()
                        .account(System.getenv("CDK_DEFAULT_ACCOUNT"))
                        .region(System.getenv("CDK_DEFAULT_REGION"))
                        .build())
                .build());

        List<Function> functions = infrastructureStack.getFunctions();

        new DashboardStack(app, "GraalVMDashboard", StackProps.builder()
                .env(Environment.builder()
                        .account(System.getenv("CDK_DEFAULT_ACCOUNT"))
                        .region(System.getenv("CDK_DEFAULT_REGION"))
                        .build())
                .build(),
                functions);

        app.synth();
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayDeleteProductRequestHandler#handleRequest(APIGatewayV2HTTPEvent,Context) (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayDeleteProductRequestHandler.java:24-52)
```java
    @Override
    public APIGatewayV2HTTPResponse handleRequest(APIGatewayV2HTTPEvent event, Context context) {
        String id = event.getPathParameters().get("id");
        if (id == null) {
            logger.warn("Missing 'id' parameter in path");
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(400)
                    .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                    .withBody("{ \"message\": \"Missing 'id' parameter in path\" }")
                    .build();
        }

        try {
            productStore.deleteProduct(id);
        } catch (Exception e) {
            logger.error(e.getMessage());
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(500)
                    .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                    .withBody("{\"message\": \"Failed to delete product\"}")
                    .build();
        }

        return APIGatewayV2HTTPResponse.builder()
                .withStatusCode(200)
                .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                .withBody("{\"message\": \"Product deleted\"}")
                .build();
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayGetAllProductRequestHandler#handleRequest(APIGatewayV2HTTPEvent,Context) (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetAllProductRequestHandler.java:36-62)
```java
    @Override
    public APIGatewayV2HTTPResponse handleRequest(APIGatewayV2HTTPEvent event, Context context) {
        Products products;
        try {
            products = productStore.getAllProduct();
        } catch (Exception e) {
            logger.error(e.getMessage(), e);
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(500)
                    .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                    .withBody("{\"message\": \"Failed to get products\"}")
                    .build();
        }

        try {
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(200)
                    .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                    .withBody(objectMapper.writeValueAsString(products))
                    .build();
        } catch (JsonProcessingException e) {
            logger.error(e.getMessage(), e);
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(500)
                    .build();
        }
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayGetProductRequestHandler#handleRequest(APIGatewayV2HTTPEvent,Context) (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetProductRequestHandler.java:37-73)
```java
    @Override
    public APIGatewayV2HTTPResponse handleRequest(APIGatewayV2HTTPEvent event, Context context) {
        String id = event.getPathParameters().get("id");
        if (id == null) {
            logger.warn("Missing 'id' parameter in path");
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(400)
                    .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                    .withBody("{ \"message\": \"Missing 'id' parameter in path\" }")
                    .build();
        }

        logger.info("Fetching product {}", id);

        Optional<Product> product = productStore.getProduct(id);
        if (product.isEmpty()) {
            logger.warn("No product with id: {}", id);
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(404)
                    .withBody("{\"message\": \"Product not found\"}")
                    .build();
        }

        logger.info(product.toString());

        try {
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(200)
                    .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                    .withBody(objectMapper.writeValueAsString(product.get()))
                    .build();
        } catch (JsonProcessingException e) {
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(500)
                    .build();
        }
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayPutProductRequestHandler#handleRequest(APIGatewayV2HTTPEvent,Context) (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java:36-92)
```java
    @Override
    public APIGatewayV2HTTPResponse handleRequest(APIGatewayV2HTTPEvent event, Context context) {
        logger.info("Event body: " + event.getBody());

        String id = event.getPathParameters().get("id");
        if (id == null) {
            logger.warn("Missing 'id' parameter in path");
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(400)
                    .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                    .withBody("{ \"message\": \"Missing 'id' parameter in path\" }")
                    .build();
        }

        if (event.getBody() == null || event.getBody().isEmpty()) {
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(400)
                    .withBody("{\"message\": \"Empty request body\"}")
                    .build();
        }

        Product product;
        try {
            product = objectMapper.readValue(event.getBody(), Product.class);
        } catch (IOException e) {
            logger.error(e.getMessage());
            return APIGatewayV2HTTPResponse.builder()
                    .withBody("{\"message\": \"Failed to parse product from request body\"}")
                    .withStatusCode(400)
                    .build();
        }

        if (!id.equals(product.getId())) {
            logger.error("Product ID in path ({}) does not match product ID in body ({})", id, product.getId());
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(400)
                    .withBody("{\"message\": \"Product ID in path does not match product ID in body\"}")
                    .build();
        }

        logger.info("Parsed: " + product);

        try {
            productStore.putProduct(product);
        } catch (Exception e) {
            logger.error(e.getMessage());
            return APIGatewayV2HTTPResponse.builder()
                    .withStatusCode(500)
                    .build();
        }

        return APIGatewayV2HTTPResponse.builder()
                .withStatusCode(201)
                .withHeaders(Map.of(CONTENT_TYPE, "application/json"))
                .withBody("{\"message\": \"Product created\"}")
                .build();
    }
```

### software.amazonaws.example.product.store.dynamodb.DynamoDbProductStore#deleteProduct(String) (software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/DynamoDbProductStore.java:78-88)
```java
    @Override
    public void deleteProduct(String id) {
        try {
            dynamoDbClient.deleteItem(DeleteItemRequest.builder()
                    .tableName(PRODUCT_TABLE_NAME)
                    .key(Map.of("PK", AttributeValue.builder().s(id).build()))
                    .build()).get();
        } catch (InterruptedException | ExecutionException e) {
            logger.error("Deleting item with Id {} failed with message {}", id, e.getMessage());
        }
    }
```

### software.amazonaws.example.product.store.dynamodb.DynamoDbProductStore#putProduct(Product) (software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/DynamoDbProductStore.java:66-76)
```java
    @Override
    public void putProduct(Product product) {
        try {
            dynamoDbClient.putItem(PutItemRequest.builder()
                    .tableName(PRODUCT_TABLE_NAME)
                    .item(ProductMapper.productToDynamoDb(product))
                    .build()).get();
        } catch (InterruptedException | ExecutionException e) {
            logger.error("putItem failed with stacktrace", e);
        }
    }
```

### software.amazonaws.example.product.store.dynamodb.ProductMapper#productFromDynamoDB(Map) (software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/ProductMapper.java:19-26)
```java
    public static Product productFromDynamoDB(Map<String, AttributeValue> items) {
        Product product = new Product();
        product.setId(items.get(PK).s());
        product.setName(items.get(NAME).s());
        product.setPrice(new BigDecimal(items.get(PRICE).n()));

        return product;
    }
```

### software.amazonaws.example.product.store.dynamodb.ProductMapper#productToDynamoDb(Product) (software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/ProductMapper.java:28-35)
```java
    public static Map<String, AttributeValue> productToDynamoDb(Product product) {
        Map<String, AttributeValue> item = new HashMap<>();
        item.put(PK, AttributeValue.builder().s(product.getId()).build());
        item.put(NAME, AttributeValue.builder().s(product.getName()).build());
        item.put(PRICE, AttributeValue.builder().n(product.getPrice().toString()).build());

        return item;
    }
```

### software.amazonaws.example.infrastructure.DashboardStack#<init>(Construct,String,List) (infrastructure/src/main/java/software/amazonaws/example/infrastructure/DashboardStack.java:27-29)
```java
    public DashboardStack(final Construct parent, final String id, List<Function> functions) {
        this(parent, id, null, functions);
    }
```

### software.amazonaws.example.infrastructure.DashboardStack#<init>(Construct,String,StackProps,List) (infrastructure/src/main/java/software/amazonaws/example/infrastructure/DashboardStack.java:31-99)
```java
    public DashboardStack(final Construct parent, final String id, final StackProps props, final List<Function> functions) {
        super(parent, id, props);

        List<IMetric> p50DurationMetrics = functions.stream()
                .map(f -> f.metricDuration(MetricOptions.builder()
                        .label(f.getFunctionName())
                        .period(Duration.minutes(1))
                        .statistic("p50")
                        .build()))
                .collect(Collectors.toList());

        IWidget p50DurationGraph = GraphWidget.Builder.create()
                .title("P50 Duration")
                .left(p50DurationMetrics)
                .view(GraphWidgetView.TIME_SERIES)
                .build();

        List<IMetric> p90DurationMetrics = functions.stream()
                .map(f -> f.metricDuration(MetricOptions.builder()
                        .label(f.getFunctionName())
                        .period(Duration.minutes(1))
                        .statistic("p90")
                        .build()))
                .collect(Collectors.toList());

        IWidget p90DurationGraph = GraphWidget.Builder.create()
                .title("P90 Duration")
                .left(p90DurationMetrics)
                .view(GraphWidgetView.TIME_SERIES)
                .build();

        Function function;
        List<IMetric> errorRates = new ArrayList<>();
        for (int i = 0; i < functions.size(); i++) {
            function = functions.get(i);
            errorRates.add(MathExpression.Builder.create()
                    .expression(String.format("(errors%s / invocations%s) * 100", i, i))
                    .usingMetrics(Map.of("errors" + i, function.metricErrors(),
                            "invocations" + i, function.metricInvocations()))
                    .label(function.getFunctionName() + " Error Rate")
                    .build());
        }

        IWidget errorRateGraph = GraphWidget.Builder.create()
                .title("Error Rates")
                .left(errorRates)
                .view(GraphWidgetView.TIME_SERIES)
                .build();

        List<IMetric> concurrentExecutionsMetrics = functions.stream()
                .map(f -> f.metric("ConcurrentExecutions", MetricOptions.builder()
                        .label(f.getFunctionName())
                        .period(Duration.minutes(1))
                        .statistic("Average")
                        .build()))
                .collect(Collectors.toList());

        IWidget concurrentExecutionsGraph = GraphWidget.Builder.create()
                .title("ConcurrentExecutions")
                .left(concurrentExecutionsMetrics)
                .view(GraphWidgetView.TIME_SERIES)
                .build();

        List<IWidget> widgets = List.of(p90DurationGraph, p50DurationGraph, errorRateGraph, concurrentExecutionsGraph);
        Dashboard dashboard = Dashboard.Builder.create(this, "ProductsDashboard")
                .dashboardName("ProductsDashboard")
                .widgets(Collections.singletonList(widgets))
                .build();
    }
```

### software.amazonaws.example.infrastructure.InfrastructureStack#<init>(Construct,String) (infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureStack.java:33-35)
```java
    public InfrastructureStack(final Construct parent, final String id) {
        this(parent, id, null);
    }
```

### software.amazonaws.example.infrastructure.InfrastructureStack#<init>(Construct,String,StackProps) (infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureStack.java:37-167)
```java
    public InfrastructureStack(final Construct parent, final String id, final StackProps props) {
        super(parent, id, props);

        Table productsTable = Table.Builder.create(this, "Products")
                .tableName("Products")
                .partitionKey(Attribute.builder()
                        .type(AttributeType.STRING)
                        .name("PK")
                        .build())
                .billingMode(BillingMode.PAY_PER_REQUEST)
                .build();

        List<String> functionOnePackagingInstructions = Arrays.asList(
                "-c",
                "cd products " +
                        "&& mvn clean install -P native-image "
                        + "&& cp /asset-input/products/target/function.zip /asset-output/"
        );

        BundlingOptions builderOptions = BundlingOptions.builder()
                .command(functionOnePackagingInstructions)
                //Use local Dockerfile in infrastructure folder with GraalVM build tools
                .image(DockerImage.fromBuild("."))
                .volumes(singletonList(
                        DockerVolume.builder()
                                .hostPath(System.getProperty("user.home") + "/.m2/")
                                .containerPath("/root/.m2/")
                                .build()
                ))
                .user("root")
                .outputType(ARCHIVED)
                .build();

        Map<String, String> environmentVariables = new HashMap<>();
        environmentVariables.put("PRODUCT_TABLE_NAME", productsTable.getTableName());

        Function getProductFunction = Function.Builder.create(this, "GetProductFunction")
                .runtime(Runtime.PROVIDED_AL2023)
                .code(Code.fromAsset("../software/", AssetOptions.builder()
                        .bundling(builderOptions)
                        .build()))
                .handler("software.amazonaws.example.product.entrypoints.ApiGatewayGetProductRequestHandler")
                .memorySize(256)
                .environment(environmentVariables)
                .logRetention(RetentionDays.ONE_WEEK)
                .tracing(Tracing.ACTIVE)
//                .architecture(Architecture.ARM_64)
                .build();

        Function getAllProductFunction = Function.Builder.create(this, "GetAllProductFunction")
                .runtime(Runtime.PROVIDED_AL2023)
                .code(Code.fromAsset("../software/", AssetOptions.builder()
                        .bundling(builderOptions)
                        .build()))
                .handler("software.amazonaws.example.product.entrypoints.ApiGatewayGetAllProductRequestHandler")
                .memorySize(256)
                .environment(environmentVariables)
                .logRetention(RetentionDays.ONE_WEEK)
                .tracing(Tracing.ACTIVE)
//                .architecture(Architecture.ARM_64)
                .build();

        Function putProductFunction = Function.Builder.create(this, "PutProductFunction")
                .runtime(Runtime.PROVIDED_AL2023)
                .code(Code.fromAsset("../software/", AssetOptions.builder()
                        .bundling(builderOptions)
                        .build()))
                .handler("software.amazonaws.example.product.entrypoints.ApiGatewayPutProductRequestHandler")
                .memorySize(256)
                .environment(environmentVariables)
                .logRetention(RetentionDays.ONE_WEEK)
                .tracing(Tracing.ACTIVE)
//                .architecture(Architecture.ARM_64)
                .build();

        Function deleteProductFunction = Function.Builder.create(this, "DeleteProductFunction")
                .runtime(Runtime.PROVIDED_AL2023)
                .code(Code.fromAsset("../software/", AssetOptions.builder()
                        .bundling(builderOptions)
                        .build()))
                .handler("software.amazonaws.example.product.entrypoints.ApiGatewayDeleteProductRequestHandler")
                .memorySize(256)
                .environment(environmentVariables)
                .logRetention(RetentionDays.ONE_WEEK)
                .tracing(Tracing.ACTIVE)
//                .architecture(Architecture.ARM_64)
                .build();

        productsTable.grantReadData(getProductFunction);
        productsTable.grantReadData(getAllProductFunction);
        productsTable.grantWriteData(putProductFunction);
        productsTable.grantWriteData(deleteProductFunction);

        HttpApi httpApi = HttpApi.Builder.create(this, "ProductsApi")
                .apiName("ProductsApi")
                .build();

        httpApi.addRoutes(AddRoutesOptions.builder()
                .path("/{id}")
                .methods(singletonList(HttpMethod.GET))
                .integration(new HttpLambdaIntegration("HttpApiGatewayGetProductFunction", getProductFunction))
                .build());

        httpApi.addRoutes(AddRoutesOptions.builder()
                .path("/")
                .methods(singletonList(HttpMethod.GET))
                .integration(new HttpLambdaIntegration("HttpApiGatewayGetAllProductsFunction", getAllProductFunction))
                .build());

        httpApi.addRoutes(AddRoutesOptions.builder()
                .path("/{id}")
                .methods(singletonList(HttpMethod.PUT))
                .integration(new HttpLambdaIntegration("HttpApiGatewayPutProductFunction", putProductFunction))
                .build());

        httpApi.addRoutes(AddRoutesOptions.builder()
                .path("/{id}")
                .methods(singletonList(HttpMethod.DELETE))
                .integration(new HttpLambdaIntegration("HttpApiGatewayDeleteProductFunction", deleteProductFunction))
                .build());

        functions.add(getAllProductFunction);
        functions.add(getProductFunction);
        functions.add(putProductFunction);
        functions.add(deleteProductFunction);

        CfnOutput apiUrl = CfnOutput.Builder.create(this, "ApiUrl")
                .exportName("ApiUrl")
                .value(httpApi.getApiEndpoint())
                .build();
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayGetAllProductRequestHandler#<init>() (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetAllProductRequestHandler.java:28-30)
```java
    public ApiGatewayGetAllProductRequestHandler() {
        this(new DynamoDbProductStore());
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayGetAllProductRequestHandler#<init>(ProductStore) (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetAllProductRequestHandler.java:32-34)
```java
    public ApiGatewayGetAllProductRequestHandler(ProductStore productStore) {
        this.productStore = productStore;
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayGetProductRequestHandler#<init>() (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetProductRequestHandler.java:29-31)
```java
    public ApiGatewayGetProductRequestHandler() {
        this(new DynamoDbProductStore());
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayGetProductRequestHandler#<init>(ProductStore) (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetProductRequestHandler.java:33-35)
```java
    public ApiGatewayGetProductRequestHandler(ProductStore productStore) {
        this.productStore = productStore;
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayPutProductRequestHandler#<init>() (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java:28-30)
```java
    public ApiGatewayPutProductRequestHandler() {
        this(new DynamoDbProductStore());
    }
```

### software.amazonaws.example.product.entrypoints.ApiGatewayPutProductRequestHandler#<init>(ProductStore) (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java:32-34)
```java
    public ApiGatewayPutProductRequestHandler(ProductStore productStore) {
        this.productStore = productStore;
    }
```

### software.amazonaws.example.product.model.Product#<init>() (software/products/src/main/java/software/amazonaws/example/product/model/Product.java:15-16)
```java
    public Product() {
    }
```

### software.amazonaws.example.product.model.Product#<init>(String,String,BigDecimal) (software/products/src/main/java/software/amazonaws/example/product/model/Product.java:18-22)
```java
    public Product(String id, String name, BigDecimal price) {
        this.id = id;
        this.name = name;
        setPrice(this.price = price);
    }
```

### software.amazonaws.example.product.model.Product#toString() (software/products/src/main/java/software/amazonaws/example/product/model/Product.java:48-55)
```java
    @Override
    public String toString() {
        return "Product{" +
                "id='" + id + '\'' +
                ", name='" + name + '\'' +
                ", price=" + price +
                '}';
    }
```

### software.amazonaws.example.product.model.Products#<init>() (software/products/src/main/java/software/amazonaws/example/product/model/Products.java:12-13)
```java
    public Products() {
    }
```

### software.amazonaws.example.product.model.Products#<init>(List) (software/products/src/main/java/software/amazonaws/example/product/model/Products.java:15-17)
```java
    public Products(List<Product> products) {
        this.products = products;
    }
```
</source_excerpts>

Write onboarding docs for a developer who just took over this codebase. They read the way a developer
reads a new Java Lambda project: what is it and how is it built, how is it organized, what comes in (controllers,
listeners, jobs), what it stores, how the main things work, what it talks to, what to worry about.

Tables of endpoints, entities, fields, config keys and unused code are generated separately from the analysis:
do NOT repeat them. Write the explanations a table cannot give. Open every part with a 2-3 line summary, then
detail, so a reader can stop at any depth. Bullets and short paragraphs; at most 25 words per sentence.

Reply with exactly these parts, each starting with its marker line, nothing before the first marker:

=== README.md ===
300-500 words. What the system is for and for whom, main capabilities, tech stack, how it is built and run
(modules, profiles, config files: only what the digest shows), and a "Start here" list of 5-8 files in reading order.

=== architecture.md ===
500-900 words. Modules and packages and their roles, the request path through the layers, and the cross-cutting
parts: security, transactions, error handling, caching, validation, events. Point out where the code breaks its own pattern.

=== flows.md ===
The 6-10 most important flows, write paths first, 100-200 words each. Per flow: a "## name" heading, the trigger,
numbered steps as class.method, data read and written, outside calls, and what happens on failure.

=== risks.md ===
Top 10 risks ranked by impact (what, where as class.method, why it matters), then "## Questions for the previous team"
(at most 8). Unused code is listed separately: mention it only when it matters for a risk.

=== controllers ===
One line per controller, exactly: "- Name: what it is for, in at most 15 words". Controllers: (none found)

=== entities ===
One line per entity, exactly: "- Name: what it represents, in at most 15 words". Entities: (none found)
