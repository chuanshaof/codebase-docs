package com.acme.notifier.messaging;

import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;

/** Sends a receipt when the order service reports a paid order. */
@Component
public class OrderPaidListener {
    private final NotificationLog log;

    public OrderPaidListener(NotificationLog log) {
        this.log = log;
    }

    @KafkaListener(topics = Topics.ORDERS_PAID, groupId = "notifier")
    public void onOrderPaid(String orderId) {
        log.record(orderId, "email");
    }
}
