package com.acme.shop.loyalty;

import software.amazon.awssdk.enhanced.dynamodb.mapper.annotations.DynamoDbBean;
import software.amazon.awssdk.enhanced.dynamodb.mapper.annotations.DynamoDbPartitionKey;
import software.amazon.awssdk.enhanced.dynamodb.mapper.annotations.DynamoDbSortKey;

/** Loyalty points per customer and program, stored in DynamoDB (SDK v2 enhanced client). */
@DynamoDbBean
public class LoyaltyAccount {
    private String customerId;
    private String program;
    private long points;

    @DynamoDbPartitionKey
    public String getCustomerId() { return customerId; }
    public void setCustomerId(String customerId) { this.customerId = customerId; }

    @DynamoDbSortKey
    public String getProgram() { return program; }
    public void setProgram(String program) { this.program = program; }

    public long getPoints() { return points; }
    public void setPoints(long points) { this.points = points; }
}
