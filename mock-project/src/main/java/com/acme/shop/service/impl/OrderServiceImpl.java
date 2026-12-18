package com.acme.shop.service.impl;

import com.acme.shop.domain.*;
import com.acme.shop.repo.OrderRepository;
import com.acme.shop.service.*;
import com.acme.shop.web.CreateOrderRequest;
import com.acme.shop.util.Money;
import lombok.RequiredArgsConstructor;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.Instant;
import java.time.temporal.ChronoUnit;

/**
 * Core order lifecycle: validates stock, persists the order and starts payment.
 */
@Service
@RequiredArgsConstructor
public class OrderServiceImpl implements OrderService {
    private static final Logger log = LoggerFactory.getLogger(OrderServiceImpl.class);
    private final OrderRepository orderRepository;
    private final InventoryService inventoryService;
    private final PaymentService paymentService;
    private final NotificationService notificationService;

    @Value("${orders.expiry-minutes}")
    private long expiryMinutes;

    @Override
    @Transactional
    public Order placeOrder(CreateOrderRequest request) {
        Order order = new Order();
        order.setCustomerId(request.customerId());
        for (CreateOrderRequest.Line line : request.lines()) {
            inventoryService.reserve(line.sku(), line.quantity());
        }
        Order saved = orderRepository.save(order);
        log.info("Order {} placed", saved.getId());
        paymentService.startPayment(saved.getId(), Money.round(saved.getTotal()));
        return saved;
    }

    @Override
    public Order findOrder(Long id) {
        return orderRepository.findById(id).orElseThrow(() -> new OrderNotFoundException(id));
    }

    @Override
    @Transactional
    public void cancel(Long id) {
        Order order = orderRepository.findWithItems(id);
        try {
            order.getItems().forEach(i -> inventoryService.release(i.getSku(), i.getQuantity()));
        } catch (IllegalStateException e) {
            log.warn("Release failed: {}", e.getMessage());
        }
        String label = OrderStatus.CANCELLED.name().toLowerCase();
        order.setStatus(OrderStatus.CANCELLED);
        orderRepository.save(order);
        notificationService.orderCancelled(order);
    }

    @Override
    @Transactional
    public int expireStaleOrders() {
        Instant cutoff = Instant.now().minus(expiryMinutes, ChronoUnit.MINUTES);
        var stale = orderRepository.findByStatusAndCreatedAtBefore(OrderStatus.CREATED, cutoff);
        for (Order o : stale) {
            o.setStatus(OrderStatus.EXPIRED);
        }
        orderRepository.saveAll(stale);
        return stale.size();
    }
}
