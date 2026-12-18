package com.acme.orders.infra;

import software.amazon.awscdk.CfnOutput;
import software.amazon.awscdk.Stack;
import software.amazon.awscdk.services.lambda.*;
import software.amazon.awscdk.services.dynamodb.Attribute;
import software.amazon.awscdk.services.dynamodb.AttributeType;
import software.amazon.awscdk.services.dynamodb.Table;
import software.amazon.awscdk.services.dynamodb.TableProps;

/** Deploy setup (CDK): creates the audit table; it never reads or writes items. */
public class OrdersStack extends Stack {
    public OrdersStack() {
        Table audit = new Table(this, "Audit", TableProps.builder().tableName("order_audit")
                .partitionKey(Attribute.builder().name("orderId").type(AttributeType.STRING).build()).build());
        Function ingest = Function.Builder.create(this, "IngestOrdersFunction").runtime(Runtime.JAVA_21).code(Code.fromAsset("../functions/target/function.zip"))
                .handler("com.acme.orders.handler.IngestHandler::handleRequest").build();
        new CfnOutput(this, "ApiUrl", CfnOutputProps.builder().value("/orders/{id}").build());
        new CfnOutput(this, "RootRoute", CfnOutputProps.builder().value("/").build());
    }
}
