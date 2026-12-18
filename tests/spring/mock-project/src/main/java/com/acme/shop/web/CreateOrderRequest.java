package com.acme.shop.web;

import java.util.List;

public record CreateOrderRequest(Long customerId, List<Line> lines) {
    public record Line(String sku, int quantity) {}
}
