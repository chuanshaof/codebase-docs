# serverless-graalvm-demo
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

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
- The container runs `mvn clean install -P native-image` in `products` and copies `target/function.zip` (not found in code) out.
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

## Facts from the code
- Analysed: commit 8146742a52f9 on HEAD (2024-09-27). Versions: Java 17.
- 17 source files (Java and Kotlin), 1120 lines, 12 types (tests excluded).
- 5 entry points (4 lambda, 1 main); no HTTP endpoints declared in the code: see [api](5-api.md).
- 0 entities (JPA and DynamoDB), 1 tables with no entity class (item structure inferred from writes): see [data-model](2-data-model.md).
- Modules: `infrastructure` 0.1 (infrastructure/pom.xml); `serverless-graalvm-demo` 1.0 (pom.xml); `products` 1.0 (software/products/pom.xml)
- Main dependencies: assertj-core, aws-cdk-lib, aws-crt-client, aws-lambda-java-core, aws-lambda-java-events, aws-lambda-java-runtime-interface-client, aws-xray-recorder-sdk-apache-http, aws-xray-recorder-sdk-aws-sdk, aws-xray-recorder-sdk-aws-sdk-instrumentor, aws-xray-recorder-sdk-aws-sdk-v2, aws-xray-recorder-sdk-core, constructs, dynamodb, jsonassert, junit-jupiter, mockito-core, nativeimage, slf4j-simple
- Config files: none found
