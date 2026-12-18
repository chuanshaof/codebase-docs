package com.acme.shop.repo;

import com.acme.shop.domain.Order;
import com.acme.shop.domain.OrderStatus;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import java.time.Instant;
import java.util.List;

public interface OrderRepository extends JpaRepository<Order, Long> {
    @Query("select o from Order o left join fetch o.items i where o.id = :id")
    Order findWithItems(Long id);

    List<Order> findByStatusAndCreatedAtBefore(OrderStatus status, Instant cutoff);
}
