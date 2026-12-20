package com.acme.accounts.jobs;

public final class Audience {
    private static final String VALUE = System.getenv().getOrDefault("AUDIENCE", "public");

    private Audience() {}

    public static boolean isInternal() {
        return "internal".equals(VALUE);
    }
}
