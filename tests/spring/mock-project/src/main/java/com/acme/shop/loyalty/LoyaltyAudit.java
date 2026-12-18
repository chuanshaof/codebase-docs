package com.acme.shop.loyalty;

import com.amazonaws.services.dynamodbv2.datamodeling.DynamoDBHashKey;
import com.amazonaws.services.dynamodbv2.datamodeling.DynamoDBRangeKey;
import com.amazonaws.services.dynamodbv2.datamodeling.DynamoDBTable;

/** Append-only audit of point changes (SDK v1 mapper). */
@DynamoDBTable(tableName = "loyalty_audit")
public class LoyaltyAudit {
    @DynamoDBHashKey
    private String customerId;
    @DynamoDBRangeKey
    private long timestamp;
    private long delta;

    public LoyaltyAudit(String customerId, long timestamp, long delta) {
        this.customerId = customerId;
        this.timestamp = timestamp;
        this.delta = delta;
    }
}
