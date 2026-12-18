package com.acme.shop.client;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestTemplate;
import java.math.BigDecimal;
import java.util.Map;

/** HTTP client for the external payment gateway. */
@Component
public class PaymentGatewayClient {
    private final RestTemplate rest = new RestTemplate();

    @Value("${payment.gateway.base-url}")
    private String baseUrl;

    public void createCharge(Long orderId, BigDecimal amount) {
        rest.postForObject(baseUrl + "/charges", Map.of("orderId", orderId, "amount", amount), Void.class);
    }
}
