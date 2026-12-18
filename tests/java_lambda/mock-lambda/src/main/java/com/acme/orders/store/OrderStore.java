package com.acme.orders.store;

import java.util.List;
import software.amazon.awssdk.enhanced.dynamodb.DynamoDbEnhancedClient;
import software.amazon.awssdk.enhanced.dynamodb.DynamoDbTable;
import software.amazon.awssdk.enhanced.dynamodb.TableSchema;

public class OrderStore {
    private final DynamoDbTable<OrderRecord> table =
            DynamoDbEnhancedClient.create().table("orders", TableSchema.fromBean(OrderRecord.class));

    public void save(OrderRecord order) {
        table.putItem(order);
    }

    public List<OrderRecord> openOrders() {
        return table.scan().items().stream().filter(o -> "OPEN".equals(o.getStatus())).toList();
    }
}
