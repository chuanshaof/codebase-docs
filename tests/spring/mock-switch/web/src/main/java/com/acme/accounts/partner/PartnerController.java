package com.acme.accounts.partner;

import com.acme.accounts.service.AccountService;
import com.acme.accounts.service.AccountView;
import org.springframework.context.annotation.Profile;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@Profile("public")
@RequestMapping("/partners/accounts")
public class PartnerController {
    private final AccountService service;

    public PartnerController(AccountService service) {
        this.service = service;
    }

    @GetMapping("/{id}")
    public AccountView lookup(@PathVariable String id) {
        return service.view(id);
    }
}
