=== README.md ===
# serverless-graalvm-demo

A small product catalogue API on AWS Lambda, compiled to GraalVM native images. It stores products in one DynamoDB table.
It also deploys a CloudWatch dashboard comparing Lambda performance, so it doubles as a performance demo (inferred from `GraalVMPerfTestStack`).

## What it is for

- Four HTTP operations on products: get one, list all, create or replace one, delete one.
- Each operation is its own Lambda function behind one API Gateway HTTP API (`InfrastructureStack` constructor).
- Audience (inferred): developers measuring cold start and latency of Java native images on Lambda. The stack is named `GraalVMPerfTestStack` and the dashboard `ProductsDashboard`.

## Main capabilities

- **Read a product** by id: `ApiGatewayGetProductRequestHandler`.
- **List all products**: `ApiGatewayGetAllProductRequestHandler`, backed by a DynamoDB `scan` in `DynamoDbProductStore.getAllProduct`.
- **Create or replace a product**: `ApiGatewayPutProductRequestHandler`, a DynamoDB `putItem`.
- **Delete a product**: `ApiGatewayDeleteProductRequestHandler`, a DynamoDB `deleteItem`.
- **Monitoring**: `DashboardStack` builds P50/P90 duration, error-rate and concurrency graphs for all four functions.

## Tech stack

- Java 17, Maven, three modules: `serverless-graalvm-demo` 1.0, `products` 1.0, `infrastructure` 0.1.
- AWS SDK v2 `DynamoDbAsyncClient`, Jackson `ObjectMapper`, AWS Lambda events and runtime interface client.
- AWS X-Ray SDK; `InfrastructureStack` sets `Tracing.ACTIVE` on every function.
- AWS CDK (`aws-cdk-lib`) for infrastructure; `Runtime.PROVIDED_AL2023` custom runtime.
- Tests: JUnit Jupiter, Mockito, AssertJ, JSONAssert.

## How it is built and run

- `InfrastructureApp.main` is the CDK app. It creates `InfrastructureStack` and `DashboardStack`, then calls `app.synth()`.
- Account and region come from `CDK_DEFAULT_ACCOUNT` and `CDK_DEFAULT_REGION` environment variables (`InfrastructureApp.main`).
- Function code is bundled in Docker. The image is built from a local Dockerfile in `infrastructure` (`DockerImage.fromBuild(".")`).
- Bundling runs `mvn clean install -P native-image` in `products`. It copies `target/function.zip` out as the Lambda asset.
- Bundling mounts the host `~/.m2/` into the container and runs as `root`.
- The only runtime setting is the `PRODUCT_TABLE_NAME` environment variable, set to the CDK table name `Products`.
- The digest lists no config files or config keys.

## Start here

1. `infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureStack.java`: table, functions, routes, permissions.
2. `software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java`: the richest handler, with all validation.
3. `software/products/src/main/java/software/amazonaws/example/product/store/ProductStore.java`: the storage interface.
4. `software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/DynamoDbProductStore.java`: DynamoDB calls and their error handling.
5. `software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/ProductMapper.java`: item layout in DynamoDB.
6. `software/products/src/main/java/software/amazonaws/example/product/model/Product.java`: the only domain type.
7. `infrastructure/src/main/java/software/amazonaws/example/infrastructure/DashboardStack.java`: the monitoring dashboard.
8. `infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureApp.java`: CDK entry point.

=== architecture.md ===
# Architecture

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

=== flows.md ===
## Create or replace a product (PUT /{id})

Trigger: API Gateway `PUT /{id}` to the `PutProductFunction` Lambda, handler `ApiGatewayPutProductRequestHandler.handleRequest`.

1. `ApiGatewayPutProductRequestHandler.handleRequest` logs the raw body, then reads `id` from path parameters.
2. Rejects missing `id` (400) and empty body (400).
3. `ObjectMapper.readValue(event.getBody(), Product.class)` parses the body; parse failure returns 400.
4. Rejects a path `id` that differs from `product.getId()` (400).
5. `DynamoDbProductStore.putProduct` calls `ProductMapper.productToDynamoDb`, then `DynamoDbAsyncClient.putItem(...).get()`.
6. Returns 201 `"Product created"`.

Data: writes one item to `${PRODUCT_TABLE_NAME}` (`Products`) with `PK`, name, price. Reads nothing.

Outside calls: DynamoDB `putItem`.

On failure:
- DynamoDB errors surface as `ExecutionException`, caught in `putProduct` and only logged. The client still gets 201.
- A null price throws `NullPointerException` in `productToDynamoDb` (inferred). The handler's `catch (Exception)` turns it into 500 with no body.
- An existing item is silently overwritten (inferred from `putItem` semantics).

## Delete a product (DELETE /{id})

Trigger: API Gateway `DELETE /{id}`, handler `ApiGatewayDeleteProductRequestHandler.handleRequest`.

1. `ApiGatewayDeleteProductRequestHandler.handleRequest` reads `id` from path parameters; missing returns 400.
2. `DynamoDbProductStore.deleteProduct` calls `DynamoDbAsyncClient.deleteItem` with key `PK = id`, blocking on `.get()`.
3. Returns 200 `"Product deleted"`.

Data: writes (deletes) one item in `${PRODUCT_TABLE_NAME}`. Reads nothing.

Outside calls: DynamoDB `deleteItem`.

On failure:
- `deleteProduct` catches `InterruptedException | ExecutionException` and logs. The handler still returns 200.
- The handler's own `catch (Exception)` returning 500 only fires for exceptions outside those two types.
- Deleting an id that does not exist also returns 200 (inferred: no condition expression and no existence check).

## Get one product (GET /{id})

Trigger: API Gateway `GET /{id}`, handler `ApiGatewayGetProductRequestHandler.handleRequest`.

1. Reads `id` from path parameters; missing returns 400.
2. `DynamoDbProductStore.getProduct` calls `DynamoDbAsyncClient.getItem` with key `PK`.
3. `ProductMapper.productFromDynamoDB` builds a `Product` from `PK`, name and price.
4. Empty `Optional` returns 404 `"Product not found"`.
5. `ObjectMapper.writeValueAsString(product.get())` returns 200 with the product JSON.

Data: reads one item from `${PRODUCT_TABLE_NAME}`. Writes nothing.

Outside calls: DynamoDB `getItem`.

On failure:
- `productStore.getProduct` is not wrapped in a try/catch. Any exception it throws escapes to the Lambda runtime (inferred: API Gateway then returns a generic error).
- An item missing name or price makes `productFromDynamoDB` throw `NullPointerException` (inferred), with the same result.
- Serialisation failure returns 500 with no body.
- How `getProduct` handles `ExecutionException` is not visible in the excerpts.

## List all products (GET /)

Trigger: API Gateway `GET /`, handler `ApiGatewayGetAllProductRequestHandler.handleRequest`.

1. `ApiGatewayGetAllProductRequestHandler.handleRequest` calls `productStore.getAllProduct()`.
2. `DynamoDbProductStore.getAllProduct` runs a DynamoDB `scan` (digest integration list) and returns `Products`.
3. `ObjectMapper.writeValueAsString(products)` returns 200 with `{ "products": [...] }` (inferred from `Products.getProducts`).

Data: reads the whole `${PRODUCT_TABLE_NAME}` table. Writes nothing.

Outside calls: DynamoDB `scan`.

On failure:
- Any exception from the store returns 500 `"Failed to get products"`; the error is logged with stack trace.
- Serialisation failure returns 500 with no body.
- Whether the scan follows pagination (`LastEvaluatedKey`) is not visible; the method body is not in the excerpts.

## Deploy the stack (CDK synth)

Trigger: `InfrastructureApp.main`, run by the CDK CLI (inferred).

1. `InfrastructureApp.main` creates `InfrastructureStack` (`GraalVMPerfTestStack`) with account and region from `CDK_DEFAULT_ACCOUNT` / `CDK_DEFAULT_REGION`.
2. `InfrastructureStack` constructor creates the `Products` table, partition key `PK`, pay-per-request.
3. It bundles the function code in Docker with `mvn clean install -P native-image`.
4. It creates four `PROVIDED_AL2023` functions, 256 MB, X-Ray active, env `PRODUCT_TABLE_NAME`.
5. It grants read or write on the table per function and adds four HTTP routes on `ProductsApi`.
6. It exports the API endpoint as `ApiUrl`.
7. `DashboardStack` (`GraalVMDashboard`) builds the `ProductsDashboard` from `InfrastructureStack.getFunctions`.
8. `app.synth()` writes the CloudFormation templates.

Data: creates the DynamoDB table; no item reads or writes.

On failure: a bundling failure (Docker, Maven, GraalVM) stops synth. The exported name `ApiUrl` must be unique per account and region (inferred from CloudFormation rules).

## Monitoring dashboard

Trigger: built during `InfrastructureApp.main` by the `DashboardStack` constructor.

1. For each function, `f.metricDuration` with statistic `p50`, 1-minute period: "P50 Duration" graph.
2. Same with `p90`: "P90 Duration" graph.
3. Per function, a `MathExpression` `(errors / invocations) * 100`: "Error Rates" graph.
4. `f.metric("ConcurrentExecutions")` average: "ConcurrentExecutions" graph.
5. Creates `ProductsDashboard` with the four widgets in one row.

Data: none. Outside calls: CloudWatch, at deploy time only.

On failure: the calls on `f` are unresolved in the digest's analysis gaps. This does not affect runtime behaviour.

=== risks.md ===
# Risks

The worst risks are silent data loss: writes and deletes report success when DynamoDB failed.
Next come unguarded reads, an unpaginated scan and a public, unauthenticated API (inferred).

1. **Write failures reported as success.** `DynamoDbProductStore.putProduct` catches `InterruptedException | ExecutionException` and only logs. `ApiGatewayPutProductRequestHandler.handleRequest` then returns 201. Clients believe data was saved when it was not.
2. **Delete failures reported as success.** `DynamoDbProductStore.deleteProduct` swallows the same exceptions. `ApiGatewayDeleteProductRequestHandler.handleRequest` returns 200. Throttling or permission errors vanish into logs.
3. **No authentication on the API (inferred).** `InfrastructureStack` adds routes to `ProductsApi` without an authorizer. Anyone with `ApiUrl` can overwrite or delete products.
4. **Full-table scan on list.** `DynamoDbProductStore.getAllProduct` uses `scan`. Cost and latency grow with the table. Pagination handling is not visible; results may be truncated at 1 MB (inferred).
5. **Unhandled exceptions on get.** `ApiGatewayGetProductRequestHandler.handleRequest` does not catch errors from `productStore.getProduct`. A DynamoDB error or a malformed item crashes the invocation instead of returning a clean 500.
6. **Malformed items break reads.** `ProductMapper.productFromDynamoDB` calls `.s()` and `.n()` on attributes without null checks. One item missing name or price can fail get and, likely, list (inferred).
7. **No field validation on put.** `ApiGatewayPutProductRequestHandler.handleRequest` checks only id. A null price throws in `ProductMapper.productToDynamoDb` (500). A null name or negative price is stored unchecked (inferred).
8. **Silent overwrites.** `putProduct` uses `putItem` with no condition. PUT replaces an existing product but answers "Product created". Concurrent writers lose updates without notice (inferred).
9. **Request bodies in logs.** `ApiGatewayPutProductRequestHandler.handleRequest` logs the full body and the parsed product at INFO. Harmless for products, but a pattern to stop before real data arrives.
10. **Build runs as root with host Maven cache.** `InfrastructureStack` bundling uses `.user("root")` and mounts `~/.m2/`. A compromised dependency can write to the host cache. Builds also depend on local machine state.

Smaller notes: missing `Content-Type` on several error responses, and 500 responses without a body (`ApiGatewayGetProductRequestHandler`, `ApiGatewayGetAllProductRequestHandler`, `ApiGatewayPutProductRequestHandler`).

## Questions for the previous team

1. Was swallowing errors in `DynamoDbProductStore.putProduct` and `deleteProduct` deliberate, or a demo shortcut?
2. Is `ProductsApi` meant to be public? Is there an authorizer or WAF configured outside this code?
3. How large is the `Products` table expected to get, and does `getAllProduct` paginate the scan?
4. Is this a production service or a GraalVM performance benchmark? Which numbers from `ProductsDashboard` matter?
5. Should PUT distinguish create (201) from replace (200), or reject replacing an existing id?
6. Why is `Architecture.ARM_64` commented out in every function definition in `InfrastructureStack`?
7. Which tests call the handlers directly, and do any run against real DynamoDB?
8. Who owns the local Dockerfile used by `DockerImage.fromBuild(".")`, and which GraalVM version does it pin?

=== controllers ===
(none found)

=== entities ===
(none found)
