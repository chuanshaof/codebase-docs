# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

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
