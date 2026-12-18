package com.acme.shop.util;

import java.math.BigDecimal;
import java.math.RoundingMode;

public final class Money {
    private Money() {}
    public static double round(double v) { return Math.round(v * 100) / 100.0; }
    public static BigDecimal round(BigDecimal v) { return v.setScale(2, RoundingMode.HALF_UP); }
}
