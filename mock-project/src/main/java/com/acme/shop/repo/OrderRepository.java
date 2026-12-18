package com.acme.shop.repo;

import com.acme.shop.domain.Order;
import com.acme.shop.domain.OrderStatus;
import org.springframework.data.jpa.repository.JpaRepository;
import java.time.Instant;
import java.util.List;

public interface OrderRepository extends JpaRepository<Order, Long> {
    List<Order> findByStatusAndCreatedAtBefore(OrderStatus status, Instant cutoff);
}
