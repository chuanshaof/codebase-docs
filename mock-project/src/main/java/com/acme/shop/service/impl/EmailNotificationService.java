package com.acme.shop.service.impl;

import com.acme.shop.domain.Order;
import com.acme.shop.service.NotificationService;
import org.springframework.mail.SimpleMailMessage;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.stereotype.Component;

@Component
public class EmailNotificationService implements NotificationService {
    private final JavaMailSender mailSender;

    public EmailNotificationService(JavaMailSender mailSender) { this.mailSender = mailSender; }

    @Override
    public void orderConfirmed(Order order) {
        send(order, "Your order is confirmed");
    }

    @Override
    public void orderCancelled(Order order) {
        send(order, "Your order was cancelled");
    }

    private void send(Order order, String subject) {
        SimpleMailMessage msg = new SimpleMailMessage();
        msg.setSubject(subject);
        mailSender.send(msg);
    }
}
