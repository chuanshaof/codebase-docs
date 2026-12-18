package com.acme.shop.service.base;

import com.acme.shop.domain.OrderItem;
import com.acme.shop.repo.OrderItemRepository;
import org.springframework.stereotype.Service;

@Service
public class OrderItemServiceImpl extends EntityServiceBase<OrderItem, Long> implements OrderItemService {
    public OrderItemServiceImpl(OrderItemRepository repository) {
        super(repository);
    }
}
