package com.acme.orders.infra;

import software.amazon.awscdk.Stack;
import software.amazon.awscdk.services.dynamodb.Attribute;
import software.amazon.awscdk.services.dynamodb.AttributeType;
import software.amazon.awscdk.services.dynamodb.Table;
import software.amazon.awscdk.services.dynamodb.TableProps;

/** Deploy setup (CDK): creates the audit table; it never reads or writes items. */
public class OrdersStack extends Stack {
    public OrdersStack() {
        Table audit = new Table(this, "Audit", TableProps.builder().tableName("order_audit")
                .partitionKey(Attribute.builder().name("orderId").type(AttributeType.STRING).build()).build());
    }
}
