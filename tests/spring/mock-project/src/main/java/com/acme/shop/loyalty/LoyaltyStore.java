package com.acme.shop.loyalty;

import com.amazonaws.services.dynamodbv2.datamodeling.DynamoDBMapper;
import org.springframework.stereotype.Repository;
import software.amazon.awssdk.enhanced.dynamodb.DynamoDbEnhancedClient;
import software.amazon.awssdk.enhanced.dynamodb.DynamoDbTable;
import software.amazon.awssdk.enhanced.dynamodb.Key;
import software.amazon.awssdk.enhanced.dynamodb.TableSchema;

/** Reads and writes loyalty data in DynamoDB. */
@Repository
public class LoyaltyStore {
    private final DynamoDbTable<LoyaltyAccount> accounts;
    private final DynamoDBMapper mapper;

    public LoyaltyStore(DynamoDbEnhancedClient client, DynamoDBMapper mapper) {
        this.accounts = client.table("loyalty_accounts", TableSchema.fromBean(LoyaltyAccount.class));
        this.mapper = mapper;
    }

    public LoyaltyAccount find(String customerId, String program) {
        return accounts.getItem(Key.builder().partitionValue(customerId).sortValue(program).build());
    }

    public void addPoints(LoyaltyAccount account, long delta) {
        account.setPoints(account.getPoints() + delta);
        accounts.putItem(account);
        mapper.save(new LoyaltyAudit(account.getCustomerId(), System.currentTimeMillis(), delta));
    }
}
