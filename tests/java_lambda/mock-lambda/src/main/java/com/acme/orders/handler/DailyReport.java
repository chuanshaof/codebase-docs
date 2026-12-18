package com.acme.orders.handler;

import com.acme.orders.store.OrderRecord;
import com.acme.orders.store.OrderStore;
import java.util.List;
import java.util.Map;
import software.amazon.awssdk.services.sns.SnsClient;

/** Plain-object handler (no Lambda interface): named in template.yaml, runs nightly. */
public class DailyReport {
    private final OrderStore store = new OrderStore();

    public String generate(Map<String, Object> input) {
        List<OrderRecord> open = store.openOrders();
        String text = open.size() + " open orders";
        notify(SnsClient.create(), text);
        return text;
    }

    void notify(SnsClient sns, String text) {
        sns.publish(b -> b.topicArn(System.getenv("REPORT_TOPIC")).message(text));
    }
}
