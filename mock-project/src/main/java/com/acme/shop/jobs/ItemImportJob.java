package com.acme.shop.jobs;

import com.acme.shop.domain.OrderItem;
import com.acme.shop.service.base.OrderItemService;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

/** Imports order lines from the night batch. */
@Component
public class ItemImportJob {
    private final OrderItemService items;

    public ItemImportJob(OrderItemService items) {
        this.items = items;
    }

    @Scheduled(cron = "0 0 2 * * *")
    public void run() {
        items.create(new OrderItem());
    }
}
