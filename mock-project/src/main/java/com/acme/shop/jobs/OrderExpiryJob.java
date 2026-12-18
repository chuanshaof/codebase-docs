package com.acme.shop.jobs;

import com.acme.shop.service.OrderService;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

@Component
public class OrderExpiryJob {
    private final OrderService orderService;

    public OrderExpiryJob(OrderService orderService) { this.orderService = orderService; }

    @Scheduled(cron = "0 */5 * * * *")
    public void run() {
        int n = orderService.expireStaleOrders();
        System.out.println("Expired orders: " + n);
    }
}
