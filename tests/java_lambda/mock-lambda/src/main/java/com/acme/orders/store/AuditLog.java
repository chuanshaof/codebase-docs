package com.acme.orders.store;

import java.util.HashMap;
import java.util.Map;
import software.amazon.awssdk.services.dynamodb.DynamoDbClient;
import software.amazon.awssdk.services.dynamodb.model.AttributeValue;
import software.amazon.awssdk.services.dynamodb.model.GetItemRequest;
import software.amazon.awssdk.services.dynamodb.model.PutItemRequest;

/** Low-level DynamoDB client; table names come from a deploy-time environment variable and a constant. */
public class AuditLog {
    private static final String TABLE = System.getenv("AUDIT_TABLE");
    private static final String LIMITS_TABLE = "order_limits";
    private static final String ORDER_ID = "orderId";
    private final DynamoDbClient client = DynamoDbClient.create();

    public void record(String orderId) {
        PutItemRequest request = PutItemRequest.builder().tableName(TABLE).item(toItem(orderId)).build();
        client.putItem(request);
    }

    static Map<String, AttributeValue> toItem(String orderId) {
        Map<String, AttributeValue> item = new HashMap<>();
        item.put(ORDER_ID, AttributeValue.builder().s(orderId).build());
        item.put("at", AttributeValue.fromN(String.valueOf(System.currentTimeMillis())));
        item.put("TTL", AttributeValue.fromN(String.valueOf(System.currentTimeMillis() / 1000 + 86400)));
        return item;
    }

    public void forget(String orderId) {
        client.deleteItem(b -> b.tableName(TABLE).key(Map.of("orderId", AttributeValue.builder().s(orderId).build())));
    }

    public boolean overLimit(String customerId) {
        return client.getItem(GetItemRequest.builder().tableName(LIMITS_TABLE)
                .key(Map.of("customerId", AttributeValue.builder().s(customerId).build())).build()).hasItem();
    }
}
