# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Two halves: a `products` Lambda module with three thin layers, and an `infrastructure` CDK module that deploys it.
Each HTTP route maps to its own Lambda handler class. Handlers talk to DynamoDB through the `ProductStore` interface.
There is no framework: no DI container, no transactions, no caching, no events.

## Modules and packages

- **`products`** (`software.amazonaws.example.product`)
  - `entrypoints`: four `RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>` classes, one per operation.
  - `model`: `Product` (id, name, price as `BigDecimal`) and `Products` (a list wrapper for the list response).
  - `store`: `ProductStore` interface with `getProduct`, `putProduct`, `deleteProduct`, `getAllProduct`.
  - `store.dynamodb`: `DynamoDbProductStore` implements `ProductStore`; `ProductMapper` converts `Product` to and from DynamoDB attribute maps.
- **`infrastructure`** (`software.amazonaws.example.infrastructure`)
  - `InfrastructureApp`: CDK `main`.
  - `InfrastructureStack`: DynamoDB table `Products`, four functions, HTTP API routes, IAM grants, `ApiUrl` output.
  - `DashboardStack`: CloudWatch dashboard `ProductsDashboard` over the functions from `InfrastructureStack.getFunctions`.
- **`serverless-graalvm-demo`**: parent module (inferred from the module list; no parent is shown for the others).

## Request path

1. API Gateway HTTP API `ProductsApi` receives the request (`InfrastructureStack`).
2. Routes: `GET /{id}`, `GET /`, `PUT /{id}`, `DELETE /{id}`, each to one function via `HttpLambdaIntegration`.
3. The handler reads `id` from `event.getPathParameters()` and, for PUT, parses the body with Jackson.
4. The handler calls `ProductStore`. The no-arg constructor wires `new DynamoDbProductStore()`.
5. `DynamoDbProductStore` calls `DynamoDbAsyncClient` and blocks with `.get()` (seen in `putProduct`, `deleteProduct`).
6. `ProductMapper` builds or reads the item: `PK` (string), name (string), price (number).
7. The handler builds an `APIGatewayV2HTTPResponse` with a status code and a JSON message.

Wiring is manual constructor injection. The second constructor `(ProductStore)` lets tests pass a mock (inferred; Mockito is a dependency).

## Data model

- One DynamoDB table, partition key `PK` of type string, on-demand billing (`InfrastructureStack`).
- No sort key and no secondary indexes are visible. Listing therefore uses `scan` (`DynamoDbProductStore.getAllProduct`).
- The item layout is fixed by `ProductMapper`, not by the table definition. DynamoDB will accept any other attributes.

## Cross-cutting parts

- **Security**: IAM grants are per function. Get and get-all get `grantReadData`; put and delete get `grantWriteData`. No API authorizer appears in `InfrastructureStack` (inferred: the API is public).
- **Transactions**: none. Each operation is a single-item write or read.
- **Error handling**: handlers wrap store calls in `try/catch (Exception)` and return 500. But `DynamoDbProductStore.putProduct` and `deleteProduct` catch `InterruptedException | ExecutionException` and only log. So DynamoDB failures never reach the handler.
- **Validation**: only in handlers. Missing `id` returns 400. PUT also rejects an empty body, unparsable JSON, and a path id that differs from the body id. Name and price are not checked.
- **Caching**: none.
- **Events/messaging**: none.
- **Observability**: SLF4J logging, X-Ray active tracing, one-week log retention, the CloudWatch dashboard.

## Where the code breaks its own pattern

- `ApiGatewayGetProductRequestHandler.handleRequest` does not wrap `productStore.getProduct` in a try/catch. The other three handlers wrap their store call.
- The 404 response in `ApiGatewayGetProductRequestHandler` and the 400/500 responses in `ApiGatewayPutProductRequestHandler` omit the `Content-Type` header. Other responses set it.
- JSON serialisation failures return 500 with no body; other errors return a JSON message.
- Put returns `201 "Product created"` even when it replaced an existing item (`putItem` overwrites; inferred from DynamoDB semantics).
- `Product(String, String, BigDecimal)` calls `setPrice(this.price = price)`, assigning the field twice. Harmless but odd.
- Store errors are swallowed in `putProduct` and `deleteProduct`, contradicting the handlers' 500 paths.

## Analysis gaps

- Unresolved receivers are all in `DashboardStack` (`f.getFunctionName`, `f.metricDuration`, `f.metric`). They are CDK calls and do not affect the request path.
- The bodies of `DynamoDbProductStore.getProduct` and `getAllProduct` are not in the excerpts. Statements about them come from the digest call trees only.
