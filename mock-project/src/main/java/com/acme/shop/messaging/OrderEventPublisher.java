package com.acme.shop.messaging;

import com.acme.shop.domain.Order;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Component;

@Component
public class OrderEventPublisher {
    private final KafkaTemplate<String, String> kafka;

    public OrderEventPublisher(KafkaTemplate<String, String> kafka) { this.kafka = kafka; }

    public void publishOrderPaid(Order order) {
        kafka.send("orders.paid", String.valueOf(order.getId()));
    }
}
