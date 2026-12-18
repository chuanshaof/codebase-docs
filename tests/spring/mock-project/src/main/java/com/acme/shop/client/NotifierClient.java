package com.acme.shop.client;

import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;

/** Feign client for the notifier service. */
@FeignClient(name = "notifier", path = "/api/notifications")
public interface NotifierClient {
    @PostMapping("/{id}/resend")
    void resend(@PathVariable("id") Long id);
}
