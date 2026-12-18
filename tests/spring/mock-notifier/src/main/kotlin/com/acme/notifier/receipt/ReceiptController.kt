package com.acme.notifier.receipt

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.PathVariable
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

/** Shows a receipt in the browser. */
@RestController
@RequestMapping("/api/receipts")
class ReceiptController(private val receipts: ReceiptService) {

    @GetMapping("/{orderId}")
    fun show(@PathVariable orderId: String, @RequestParam cents: Long): Receipt =
        receipts.render(orderId, cents)
}
