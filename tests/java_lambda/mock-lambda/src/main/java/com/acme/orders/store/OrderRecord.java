package com.acme.orders.store;

import software.amazon.awssdk.enhanced.dynamodb.mapper.annotations.DynamoDbBean;
import software.amazon.awssdk.enhanced.dynamodb.mapper.annotations.DynamoDbPartitionKey;

@DynamoDbBean
public class OrderRecord {
    private String orderId;
    private String status;

    @DynamoDbPartitionKey
    public String getOrderId() { return orderId; }
    public void setOrderId(String orderId) { this.orderId = orderId; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }

    public static OrderRecord parse(String body) {
        OrderRecord r = new OrderRecord();
        r.setOrderId(body.split(",")[0]);
        r.setStatus("OPEN");
        return r;
    }
}
