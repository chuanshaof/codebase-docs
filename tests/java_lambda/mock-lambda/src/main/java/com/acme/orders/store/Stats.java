package com.acme.orders.store;

/** Timing helper. */
public class Stats {
    public void timed(String orderId, long start) {
        System.out.println("read " + orderId + " from the database in ms " + (System.currentTimeMillis() - start));
    }
}
