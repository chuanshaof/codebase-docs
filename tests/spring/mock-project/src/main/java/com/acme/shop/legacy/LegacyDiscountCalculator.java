package com.acme.shop.legacy;

import java.math.BigDecimal;

/** Old discount rules from v1. Nothing seems to call this any more. */
public class LegacyDiscountCalculator {
    public BigDecimal discountFor(BigDecimal total) {
        if (total.compareTo(new BigDecimal("100")) > 0) {
            return total.multiply(new BigDecimal("0.05"));
        }
        return BigDecimal.ZERO;
    }
}
