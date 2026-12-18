package com.acme.notifier.web;

import com.acme.notifier.messaging.NotificationLog;
import org.springframework.web.bind.annotation.*;

/** Lets support staff resend a receipt. */
@RestController
@RequestMapping("/api/notifications")
public class ResendController {
    private final NotificationLog log;

    public ResendController(NotificationLog log) {
        this.log = log;
    }

    @PostMapping("/{orderId}/resend")
    public void resend(@PathVariable String orderId) {
        log.record(orderId, "email-resend");
    }
}
