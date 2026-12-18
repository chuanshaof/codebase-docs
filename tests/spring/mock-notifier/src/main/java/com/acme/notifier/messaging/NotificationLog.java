package com.acme.notifier.messaging;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Repository;

/** Stores every notification sent, so support can resend it. */
@Repository
public class NotificationLog {
    private final JdbcTemplate jdbc;

    public NotificationLog(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    public void record(String orderId, String channel) {
        jdbc.update("INSERT INTO notifications (order_id, channel) VALUES (?, ?)", orderId, channel);
    }
}
