package com.acme.notifier.receipt

import com.acme.notifier.messaging.NotificationLog
import org.springframework.stereotype.Service

/** Builds receipts and records that one was shown. */
@Service
class ReceiptService(private val log: NotificationLog) {

    fun render(orderId: String, cents: Long): Receipt {
        val body = "Order $orderId: ${formatAmount(cents)}"
        log.record(orderId, CHANNEL)
        return Receipt(orderId, body)
    }

    companion object {
        const val CHANNEL = "web-receipt"
    }
}
