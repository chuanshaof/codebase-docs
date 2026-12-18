package com.acme.shop.repo;

import org.springframework.jdbc.core.JdbcTemplate;
import java.util.List;

public class OrderItemRepositoryImpl implements OrderItemRepositoryCustom {
    private final JdbcTemplate jdbc;

    public OrderItemRepositoryImpl(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    @Override
    public List<String> findArchivedSkus() {
        return jdbc.queryForList("SELECT sku FROM item_archive", String.class);
    }
}
