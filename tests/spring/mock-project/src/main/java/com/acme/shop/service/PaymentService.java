package com.acme.shop.service;

import com.acme.shop.client.PaymentGatewayClient;
import com.acme.shop.domain.Order;
import com.acme.shop.domain.OrderStatus;
import com.acme.shop.messaging.OrderEventPublisher;
import com.acme.shop.repo.OrderRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import java.math.BigDecimal;

@Service
@RequiredArgsConstructor
public class PaymentService {
    private final PaymentGatewayClient gateway;
    private final OrderRepository orderRepository;
    private final NotificationService notificationService;
    private final OrderEventPublisher events;

    public void startPayment(Long orderId, BigDecimal amount) {
        gateway.createCharge(orderId, amount);
    }

    public void markPaid(Long orderId) {
        Order order = orderRepository.findById(orderId).orElseThrow();
        order.setStatus(OrderStatus.PAID);
        orderRepository.save(order);
        notificationService.orderConfirmed(order);
        events.publishOrderPaid(order);
    }

    public void markFailed(Long orderId, String reason) {
        Order order = orderRepository.findById(orderId).orElseThrow();
        order.setStatus(OrderStatus.CANCELLED);
        orderRepository.save(order);
    }
}
