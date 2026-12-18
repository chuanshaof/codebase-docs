package com.acme.shop.web;

import com.acme.shop.client.NotifierClient;
import org.springframework.web.bind.annotation.*;

/** Support tools for staff. */
@RestController
@RequestMapping("/api/support")
public class SupportController {
    private final NotifierClient notifier;

    public SupportController(NotifierClient notifier) {
        this.notifier = notifier;
    }

    @PostMapping("/orders/{id}/resend-receipt")
    public void resendReceipt(@PathVariable Long id) {
        notifier.resend(id);
    }
}
