package com.acme.shop.service;

import com.acme.shop.domain.Order;
import com.acme.shop.web.CreateOrderRequest;

public interface OrderService {
    Order placeOrder(CreateOrderRequest request);
    Order findOrder(Long id);
    void cancel(Long id);
    int expireStaleOrders();
}
