package com.acme.notifier.receipt

/** A rendered receipt for one order. */
data class Receipt(val orderId: String, val body: String)

/** Formats a money amount for receipts. */
fun formatAmount(cents: Long): String = "%d.%02d".format(cents / 100, cents % 100)
