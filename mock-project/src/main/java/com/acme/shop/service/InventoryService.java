package com.acme.shop.service;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

/** Stock reservations, stored in the legacy stock table via plain JDBC. */
@Service
public class InventoryService {
    private final JdbcTemplate jdbc;

    public InventoryService(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    public void reserve(String sku, int qty) {
        int updated = jdbc.update("UPDATE stock SET reserved = reserved + ? WHERE sku = ? AND available >= ?", qty, sku, qty);
        if (updated == 0) throw new IllegalStateException("Out of stock: " + sku);
    }

    public void release(String sku, int qty) {
        jdbc.update("UPDATE stock SET reserved = reserved - ? WHERE sku = ?", qty, sku);
    }

    public void applyRestock(String sku, int qty) {
        jdbc.update("UPDATE stock SET available = available + ? WHERE sku = ?", qty, sku);
    }
}
