package com.acme.shop.domain;

import jakarta.persistence.*;
import java.math.BigDecimal;

@Entity
@Table(name = "order_items")
public class OrderItem {
    @Id @GeneratedValue
    private Long id;
    @ManyToOne
    private Order order;
    private String sku;
    private int quantity;
    private BigDecimal unitPrice;

    public String getSku() { return sku; }
    public int getQuantity() { return quantity; }

    public BigDecimal lineTotal() {
        return unitPrice.multiply(BigDecimal.valueOf(quantity));
    }
}
