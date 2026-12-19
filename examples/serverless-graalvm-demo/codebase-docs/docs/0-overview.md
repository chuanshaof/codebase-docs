# serverless-graalvm-demo
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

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
- Bundling runs `mvn clean install -P native-image` in `products`. It copies `target/function.zip` (not found in code) out as the Lambda asset.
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

## Facts from the code
- Analysed: commit 8146742a52f9 on main (2024-09-27). Versions: Java 17.
- 17 source files (Java and Kotlin), 1120 lines, 12 types (tests excluded).
- 5 entry points (4 lambda, 1 main); no HTTP endpoints declared in the code: see [api](5-api.md).
- 0 entities (JPA and DynamoDB), 1 tables with no entity class (item structure inferred from writes): see [data-model](2-data-model.md).
- Modules: `infrastructure` 0.1 (infrastructure/pom.xml); `serverless-graalvm-demo` 1.0 (pom.xml); `products` 1.0 (software/products/pom.xml)
- Main dependencies: assertj-core, aws-cdk-lib, aws-crt-client, aws-lambda-java-core, aws-lambda-java-events, aws-lambda-java-runtime-interface-client, aws-xray-recorder-sdk-apache-http, aws-xray-recorder-sdk-aws-sdk, aws-xray-recorder-sdk-aws-sdk-instrumentor, aws-xray-recorder-sdk-aws-sdk-v2, aws-xray-recorder-sdk-core, constructs, dynamodb, jsonassert, junit-jupiter, mockito-core, nativeimage, slf4j-simple
- Config files: none found
