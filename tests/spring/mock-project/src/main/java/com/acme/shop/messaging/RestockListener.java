package com.acme.shop.messaging;

import com.acme.shop.service.InventoryService;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;

/** Consumes warehouse restock events. Payload format: "SKU:QTY". */
@Component
public class RestockListener {
    private final InventoryService inventoryService;

    public RestockListener(InventoryService inventoryService) { this.inventoryService = inventoryService; }

    @KafkaListener(topics = "warehouse.restock", groupId = "shop-orders")
    public void onRestock(String payload) {
        String[] parts = payload.split(":");
        if (parts.length != 2) throw new IllegalArgumentException("Update stock failed, bad payload values from warehouse: " + payload);
        inventoryService.applyRestock(parts[0], Integer.parseInt(parts[1]));
    }
}
