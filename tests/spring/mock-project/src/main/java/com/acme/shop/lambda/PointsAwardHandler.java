package com.acme.shop.lambda;

import com.acme.shop.loyalty.LoyaltyAccount;
import com.acme.shop.loyalty.LoyaltyStore;
import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;
import com.amazonaws.services.lambda.runtime.events.SQSEvent;

/** AWS Lambda: awards loyalty points for each paid-order message on the queue. */
public class PointsAwardHandler implements RequestHandler<SQSEvent, Void> {
    private final LoyaltyStore store;

    public PointsAwardHandler(LoyaltyStore store) {
        this.store = store;
    }

    @Override
    public Void handleRequest(SQSEvent event, Context context) {
        for (SQSEvent.SQSMessage msg : event.getRecords()) {
            String[] parts = msg.getBody().split(":");
            LoyaltyAccount account = store.find(parts[0], "default");
            store.addPoints(account, Long.parseLong(parts[1]));
        }
        return null;
    }
}
