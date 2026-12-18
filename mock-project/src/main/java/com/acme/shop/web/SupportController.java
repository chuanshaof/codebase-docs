package com.acme.shop.web;

import com.acme.shop.client.NotifierClient;
import com.acme.shop.domain.Order;
import com.acme.shop.repo.OrderRepository;
import org.springframework.web.bind.annotation.*;

/** Support tools for staff. */
@RestController
@RequestMapping("/api/support")
public class SupportController {
    private final NotifierClient notifier;
    private final OrderRepository orders;

    public SupportController(NotifierClient notifier, OrderRepository orders) {
        this.notifier = notifier;
        this.orders = orders;
    }

    /** Runs before every handler here: the order must exist. */
    @ModelAttribute("order")
    public Order loadOrder(@PathVariable Long id) {
        return orders.findById(id).orElseThrow();
    }

    @PostMapping("/orders/{id}/resend-receipt")
    public void resendReceipt(@PathVariable Long id) {
        notifier.resend(id);
    }
}
