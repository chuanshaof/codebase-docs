=== README.md ===
# serverless-graalvm-demo

A small product catalogue API on AWS Lambda, compiled to a GraalVM native image.
Four Lambda functions do create/update, read, list and delete on one DynamoDB table.
A CDK app deploys the table, functions, HTTP API and a CloudWatch performance dashboard.

## What it is for

- It stores products (id, name, price) and serves them over an HTTP API (`InfrastructureStack` routes).
- The stack is named `GraalVMPerfTestStack` and the dashboard shows p50/p90 duration, error rate and concurrency (`InfrastructureApp.main`, `DashboardStack`).
- So its likely purpose is a performance demo of native-image Lambdas, not a production service (inferred from names).
- Callers: any HTTP client of `ProductsApi`. No authorizer is configured in `InfrastructureStack` (see risks).

## Main capabilities

- Create or replace a product: `PUT /{id}` (`ApiGatewayPutProductRequestHandler`).
- Get one product: `GET /{id}` (`ApiGatewayGetProductRequestHandler`).
- List all products: `GET /` (`ApiGatewayGetAllProductRequestHandler`).
- Delete a product: `DELETE /{id}` (`ApiGatewayDeleteProductRequestHandler`).
- Deploy everything plus a dashboard: `InfrastructureApp.main` (CDK).

## Tech stack

- Java 17, Maven. Lambda handlers use `aws-lambda-java-core` and `aws-lambda-java-events`.
- `aws-lambda-java-runtime-interface-client` and runtime `PROVIDED_AL2023`: the functions run as a custom runtime binary.
- GraalVM native image, built by the Maven profile `native-image` (`InfrastructureStack` bundling command).
- AWS SDK v2 `DynamoDbAsyncClient`, Jackson `ObjectMapper`, X-Ray SDKs, `slf4j-simple`.
- Infrastructure: AWS CDK (`aws-cdk-lib`, `constructs`) in Java.
- Tests use JUnit Jupiter, Mockito, AssertJ and JSONAssert (dependencies only; tests not in the digest).

## How it is built and run

- Three Maven modules: `infrastructure` (CDK app), `serverless-graalvm-demo` (parent, inferred), and `products` (the Lambda code).
- `cdk deploy` (inferred) runs `InfrastructureApp.main`, which synthesises two stacks.
- During synth, CDK builds the code in Docker from a local Dockerfile in `infrastructure` (`DockerImage.fromBuild(".")`).
- The container runs `mvn clean install -P native-image` in `products` and copies `target/function.zip` out.
- It mounts the host `~/.m2/` into the container, so Docker must be running locally.
- Configuration: env var `PRODUCT_TABLE_NAME` for the functions; `CDK_DEFAULT_ACCOUNT` and `CDK_DEFAULT_REGION` for the CDK app.
- No other config files are shown in the digest.

## Start here

1. `infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureStack.java` - every resource, route and permission.
2. `software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java` - the richest handler, with all validation.
3. `software/products/src/main/java/software/amazonaws/example/product/store/ProductStore.java` - the storage port.
4. `software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/DynamoDbProductStore.java` - DynamoDB calls and error swallowing.
5. `software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/ProductMapper.java` - item layout.
6. `software/products/src/main/java/software/amazonaws/example/product/model/Product.java` - the only domain type.
7. `infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureApp.java` and `DashboardStack.java` - stack wiring and metrics.

=== architecture.md ===
# Architecture

Two parts: a CDK app that defines the AWS resources, and a Lambda code module with three thin layers.
Each HTTP route has its own Lambda handler class; all share one `ProductStore` backed by DynamoDB.
Cross-cutting concerns are minimal: no auth, no transactions, no caching, hand-written validation in handlers.

## Modules and packages

- **infrastructure** (`software.amazonaws.example.infrastructure`): CDK code only, never deployed as runtime code.
  - `InfrastructureApp.main`: creates `InfrastructureStack` ("GraalVMPerfTestStack") and `DashboardStack` ("GraalVMDashboard"), then `app.synth()`.
  - `InfrastructureStack`: DynamoDB table `Products`, four Lambda functions, IAM grants, HTTP API `ProductsApi`, output `ApiUrl`.
  - `DashboardStack`: CloudWatch dashboard `ProductsDashboard` built from the function list passed in.
- **products** (`software.amazonaws.example.product`): the Lambda code.
  - `entrypoints`: four `RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>` classes, one per route.
  - `model`: `Product` (id, name, price as `BigDecimal`) and `Products` (a list wrapper used for JSON output).
  - `store`: `ProductStore` interface with `getProduct`, `putProduct`, `deleteProduct`, `getAllProduct`.
  - `store.dynamodb`: `DynamoDbProductStore` (implementation) and `ProductMapper` (static item conversion).

## Deployment shape

- All four functions use the same asset `../software/` and the same bundling options (`InfrastructureStack` constructor).
- Only the `handler` string differs, so one native binary serves four functions (inferred).
- Each function: 256 MB, `PROVIDED_AL2023`, X-Ray `Tracing.ACTIVE`, one-week log retention, env `PRODUCT_TABLE_NAME`.
- ARM64 is commented out, so functions run on the default architecture (x86_64, inferred).
- IAM follows the route: read-only grants for get/get-all, write-only grants for put/delete.

## Request path

1. API Gateway HTTP API (`ProductsApi`) matches the route and invokes the function via `HttpLambdaIntegration`.
2. The handler's no-arg constructor creates `new DynamoDbProductStore()` (e.g. `ApiGatewayGetProductRequestHandler()`).
3. `handleRequest` reads the path parameter `id` and, for PUT, the JSON body via `ObjectMapper.readValue`.
4. The handler calls `ProductStore`; `DynamoDbProductStore` calls `DynamoDbAsyncClient` and blocks with `.get()`.
5. `ProductMapper` converts between `Product` and the DynamoDB item map (`PK`, name, price).
6. The handler builds an `APIGatewayV2HTTPResponse` with a status code and a hand-written JSON message.

- Dependency injection is manual: each handler has a second constructor taking a `ProductStore`.
- That constructor is the test seam (inferred, Mockito is a dependency).

## Cross-cutting concerns

- **Security**: no authorizer, API key or CORS setup appears in `InfrastructureStack`. Anyone with the URL can write and delete (inferred).
- **Transactions**: none. Each operation is a single DynamoDB item call; no conditional writes are shown.
- **Error handling**: handlers wrap store calls in `try/catch (Exception)` and return 500. But `DynamoDbProductStore.putProduct` and `deleteProduct` catch and only log SDK failures.
- **Validation**: hand-written in handlers. Missing `id` gives 400; PUT also checks empty body, parse errors and path/body id mismatch.
- Name and price are not validated. A missing price fails later inside `ProductMapper.productToDynamoDb` (inferred NPE, caught as 500).
- **Caching**: none in code. Handler instances, and their store, live as long as the Lambda container (inferred).
- **Events**: none. No queues, streams or topics are defined.
- **Observability**: X-Ray active tracing plus X-Ray SDK dependencies; SLF4J logging; `DashboardStack` metrics.

## Where the code breaks its own pattern

- **Error contract is inconsistent.** The handlers expect store exceptions, but `DynamoDbProductStore.putProduct`/`deleteProduct` swallow `ExecutionException`. A failed write still returns 201 or 200.
- **Get-one does not guard the store.** `ApiGatewayGetProductRequestHandler.handleRequest` calls `productStore.getProduct(id)` without a try/catch, unlike the other three handlers.
- **Headers vary.** Some 400/404/500 responses omit the `Content-Type` header (Put validation errors, Get 404, serialisation 500s).
- **Status semantics.** PUT always answers 201 "Product created", even when it replaces an existing item.
- **Logging style varies.** Put uses string concatenation (`"Event body: " + ...`), others use `{}` placeholders.
- **Flow digest gap.** The digest's call tree for get-all shows no store call, yet the excerpt calls `productStore.getAllProduct()`. `<data_access>` lists it as a read (scan).
- `DashboardStack` lambdas (`f.getFunctionName`, `f.metricDuration`) are the digest's only unresolved calls; they affect only the dashboard.

=== flows.md ===
## Create or replace a product (PUT /{id})

- Trigger: HTTP API `PUT /{id}` invokes `PutProductFunction`.

1. `ApiGatewayPutProductRequestHandler.handleRequest` logs the raw body and reads path parameter `id`.
2. Returns 400 if `id` is null, or if the body is null or empty.
3. `ObjectMapper.readValue(body, Product.class)` parses the body; an `IOException` gives 400.
4. Returns 400 if path `id` differs from `product.getId()`.
5. `DynamoDbProductStore.putProduct` builds the item with `ProductMapper.productToDynamoDb`.
6. `DynamoDbAsyncClient.putItem` writes to `${PRODUCT_TABLE_NAME}`; the store blocks on `.get()`.
7. Returns 201 `{"message": "Product created"}`.

- Data: writes one item (`PK`, name, price) to `${PRODUCT_TABLE_NAME}`; no reads.
- Outside calls: DynamoDB `PutItem`.
- Failure: `InterruptedException`/`ExecutionException` from DynamoDB is logged in `putProduct` and swallowed. The caller still gets 201.
- Other exceptions (e.g. null price in `ProductMapper`, inferred) reach the handler's catch and return 500 with no body.
- An existing item with the same `PK` is overwritten (inferred: plain `PutItem`, no condition shown).

## Delete a product (DELETE /{id})

- Trigger: HTTP API `DELETE /{id}` invokes `DeleteProductFunction`.

1. `ApiGatewayDeleteProductRequestHandler.handleRequest` reads `id`; null gives 400.
2. `DynamoDbProductStore.deleteProduct` calls `DynamoDbAsyncClient.deleteItem` with key `PK = id` and blocks on `.get()`.
3. Returns 200 `{"message": "Product deleted"}`.

- Data: writes (deletes) one item in `${PRODUCT_TABLE_NAME}`; no reads.
- Outside calls: DynamoDB `DeleteItem`.
- Failure: SDK failures are logged and swallowed in `deleteProduct`, so the caller still gets 200.
- Only other runtime exceptions give 500 `{"message": "Failed to delete product"}`.
- Deleting a missing id also returns 200 (inferred: no existence check or condition shown).

## Get one product (GET /{id})

- Trigger: HTTP API `GET /{id}` invokes `GetProductFunction`.

1. `ApiGatewayGetProductRequestHandler.handleRequest` reads `id`; null gives 400.
2. `DynamoDbProductStore.getProduct` calls `DynamoDbAsyncClient.getItem` with key `PK` (body not excerpted).
3. `ProductMapper.productFromDynamoDB` builds a `Product` from `PK`, name and price.
4. Empty `Optional` gives 404 `{"message": "Product not found"}`.
5. `ObjectMapper.writeValueAsString` serialises the product; returns 200.

- Data: reads `${PRODUCT_TABLE_NAME}` only.
- Outside calls: DynamoDB `GetItem`.
- Failure: `getProduct` is not wrapped in try/catch. Any exception it throws becomes a Lambda error (API Gateway 500, inferred).
- A JSON error gives 500 with no body.
- An item missing name or price would throw in `productFromDynamoDB` (inferred NPE).

## List all products (GET /)

- Trigger: HTTP API `GET /` invokes `GetAllProductFunction`.

1. `ApiGatewayGetAllProductRequestHandler.handleRequest` calls `DynamoDbProductStore.getAllProduct`.
2. The store calls `DynamoDbAsyncClient.scan` on `${PRODUCT_TABLE_NAME}` (from data section; method body not excerpted).
3. Items are mapped to `Product` (inferred via `ProductMapper.productFromDynamoDB`, which has two callers) and wrapped in `Products`.
4. `ObjectMapper.writeValueAsString(products)` builds the body; returns 200.

- Data: reads `${PRODUCT_TABLE_NAME}` only (full scan).
- Outside calls: DynamoDB `Scan`.
- Failure: any store exception gives 500 `{"message": "Failed to get products"}`. A JSON error gives 500 with no body.
- Whether the scan follows pagination is unknown: `getAllProduct` is not excerpted.

## Deploy the application (CDK synth)

- Trigger: `InfrastructureApp.main`, run by the CDK CLI (inferred).

1. `InfrastructureApp.main` creates `App` and reads `CDK_DEFAULT_ACCOUNT`/`CDK_DEFAULT_REGION`.
2. `InfrastructureStack` constructor creates table `Products` (partition key `PK`, string, pay-per-request).
3. It defines bundling: Docker image from the local Dockerfile, `mvn clean install -P native-image`, copy `function.zip`.
4. It creates four functions with handler class names, 256 MB, X-Ray, one-week logs, env `PRODUCT_TABLE_NAME`.
5. It grants read to the two GET functions and write to PUT/DELETE.
6. It creates `ProductsApi` with four routes, and output `ApiUrl` (export name `ApiUrl`).
7. `InfrastructureApp.main` passes `getFunctions()` to `DashboardStack`, then calls `app.synth()`.

- Data: none at runtime; creates the table.
- Outside calls: Docker build, Maven, AWS CloudFormation (inferred).
- Failure: a failed native build fails synth; nothing deploys (inferred).

## Build the performance dashboard

- Trigger: `DashboardStack` constructor, called from `InfrastructureApp.main`.

1. For each function, `metricDuration` with statistic p50, then p90, period one minute.
2. For each function `i`, a `MathExpression` `(errors i / invocations i) * 100` labelled "<name> Error Rate".
3. For each function, metric `ConcurrentExecutions`, statistic Average, period one minute.
4. Four `GraphWidget`s (P90, P50, Error Rates, ConcurrentExecutions) in one row of dashboard `ProductsDashboard`.

- Data: none.
- Outside calls: CloudWatch (via CloudFormation, inferred).
- Failure: the error-rate expression has no guard for zero invocations (inferred: CloudWatch shows no value).
- The digest could not resolve calls on `f` here; this affects only the dashboard.

=== risks.md ===
# Risks

The biggest risks: an unauthenticated API that anyone can write to, and DynamoDB write failures reported as success.
Next come unguarded reads, unbounded scans, and missing validation.
Most impact is on data integrity and on trusting what the API returns.

1. **No authentication on the API.** `InfrastructureStack` constructor creates `ProductsApi` routes with no authorizer. Anyone with `ApiUrl` can create, overwrite and delete products (inferred from absence).
2. **Failed writes return success.** `DynamoDbProductStore.putProduct` and `deleteProduct` catch `InterruptedException | ExecutionException` and only log. `ApiGatewayPutProductRequestHandler.handleRequest` then returns 201, Delete returns 200. Clients and dashboards never see the failure.
3. **Error rate on the dashboard is understated.** Because of risk 2, swallowed DynamoDB errors are not Lambda errors. `DashboardStack` error-rate graphs miss them (inferred).
4. **Interrupt flag lost.** The same catches in `DynamoDbProductStore` swallow `InterruptedException` without restoring the interrupt status. Low impact in Lambda, but it hides shutdowns (inferred).
5. **Unguarded get-one.** `ApiGatewayGetProductRequestHandler.handleRequest` calls `productStore.getProduct` outside try/catch. A DynamoDB error becomes an unhandled Lambda error, not a clean 500 (inferred).
6. **Full-table scan on list.** `DynamoDbProductStore.getAllProduct` uses `scan`. Cost and latency grow with the table; pagination handling is unknown because the method is not excerpted.
7. **Silent overwrite and misleading status.** `ApiGatewayPutProductRequestHandler.handleRequest` uses plain `putItem` and always says "Product created" (201). Concurrent writers overwrite each other; no optimistic locking.
8. **No field validation.** PUT checks only id and body presence. A null price fails in `ProductMapper.productToDynamoDb` (500, inferred). A null name may store a null attribute (inferred).
9. **Fragile read mapping.** `ProductMapper.productFromDynamoDB` assumes `name` and `price` exist. Any item written outside this code without them breaks get and list (inferred NPE).
10. **Logs carry full request bodies.** `ApiGatewayPutProductRequestHandler.handleRequest` logs `event.getBody()` and the parsed product at info. Fine for demo data; a problem if products ever hold sensitive fields.

Also worth knowing:

- Table name is fixed to `Products` in `InfrastructureStack`. Two deployments in one account and region will collide (inferred).
- Builds need local Docker and mount `~/.m2/`, running as `root` (`InfrastructureStack` bundling options).
- Several error responses lack `Content-Type` or a body, so clients must handle empty 500s.

## Questions for the previous team

1. Is this a performance demo only, or is something real calling `ProductsApi`?
2. Was the API left without auth on purpose? Is there an authorizer or WAF outside this code?
3. Why do `putProduct` and `deleteProduct` swallow DynamoDB errors? Is that intended for the benchmark?
4. Does `getAllProduct` follow scan pagination, and how large is the table expected to grow?
5. Should PUT distinguish create (201) from update (200), or reject overwrites?
6. Is ARM64 commented out because of a native-image build issue, or by choice?
7. Where is the Dockerfile for the GraalVM build, and which GraalVM version does it pin?
8. Are there native-image reflection configs for Jackson and the AWS SDK, and how are they kept in sync?

=== controllers ===
(none found)

=== entities ===
(none found)
