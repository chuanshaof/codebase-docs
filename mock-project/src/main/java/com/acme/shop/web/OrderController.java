package com.acme.shop.web;

import com.acme.shop.domain.Order;
import com.acme.shop.service.OrderService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

/** Public REST API for placing and querying orders. */
@RestController
@RequestMapping("/api/orders")
@RequiredArgsConstructor
public class OrderController {
    private final OrderService orderService;

    @PostMapping
    public Order create(@RequestBody CreateOrderRequest request) {
        return orderService.placeOrder(request);
    }

    @GetMapping("/{id}")
    public Order get(@PathVariable Long id) {
        return orderService.findOrder(id);
    }

    @GetMapping("/rounding")
    public double rounding(@RequestParam double amount) {
        return com.acme.shop.util.Money.round(amount);
    }

    @PostMapping(value = "/{id}/cancel")
    public void cancel(@PathVariable Long id) {
        orderService.cancel(id);
    }
}
