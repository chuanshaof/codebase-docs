package com.acme.shop.service.impl;

import com.acme.shop.domain.Order;
import com.acme.shop.service.NotificationService;
import org.springframework.context.annotation.Profile;
import org.springframework.stereotype.Component;

/** SMS variant, only active in the "sms" profile. */
@Component
@Profile("sms")
public class SmsNotificationService implements NotificationService {
    private final SmsGateway sms;

    public SmsNotificationService(SmsGateway sms) { this.sms = sms; }

    @Override
    public void orderConfirmed(Order order) { this.sms.text(order.getCustomerId(), "Order confirmed"); }

    @Override
    public void orderCancelled(Order order) { this.sms.text(order.getCustomerId(), "Order cancelled"); }

    /** Thin wrapper around a vendor SMS SDK. */
    @Component
    public static class SmsGateway {
        public void text(Long customerId, String body) { /* vendor call */ }
    }
}
