package com.acme.shop.service;

import com.acme.shop.domain.Order;

public interface NotificationService {
    void orderConfirmed(Order order);
    void orderCancelled(Order order);
}
