package com.acme.orders.store;

import com.acme.orders.handler.*;
import java.util.*;

/** Timing helper. */
public class Stats {
    private final List<String> recent = new ArrayList<>();

    public void timed(String orderId, long start) {
        recent.add(orderId);
        System.out.println("read " + orderId + " from the database in ms " + (System.currentTimeMillis() - start));
    }
}
