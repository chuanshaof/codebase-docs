package com.acme.shop.web;

import com.acme.shop.service.PaymentService;
import org.springframework.web.bind.annotation.*;

/** Receives asynchronous payment results from the payment gateway. */
@RestController
public class PaymentWebhookController {
    private final PaymentService paymentService;

    public PaymentWebhookController(PaymentService paymentService) {
        this.paymentService = paymentService;
    }

    @RequestMapping(path = "/webhooks/payment", method = RequestMethod.POST)
    public void onPaymentResult(@RequestBody PaymentResult result) {
        if (result.success()) {
            paymentService.markPaid(result.orderId());
        } else {
            paymentService.markFailed(result.orderId(), result.reason());
        }
    }

    public record PaymentResult(Long orderId, boolean success, String reason) {}
}
