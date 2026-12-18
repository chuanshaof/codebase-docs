package com.acme.shop.service.base;

import com.acme.shop.domain.Order;
import com.acme.shop.repo.OrderRepository;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

/** Another subclass of the same base: its create also writes an audit row. */
@Service
public class AuditedOrderServiceImpl extends EntityServiceBase<Order, Long> {
    private final JdbcTemplate jdbc;

    public AuditedOrderServiceImpl(OrderRepository repository, JdbcTemplate jdbc) {
        super(repository);
        this.jdbc = jdbc;
    }

    @Override
    public Order create(Order order) {
        jdbc.update("INSERT INTO order_audit (event) VALUES ('created')");
        return super.create(order);
    }
}
