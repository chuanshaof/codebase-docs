package com.acme.accounts.admin;

import com.acme.accounts.service.AccountService;
import org.springframework.context.annotation.Profile;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@Profile("internal")
@RequestMapping("/admin/accounts")
public class AdminController {
    private final AccountService service;

    public AdminController(AccountService service) {
        this.service = service;
    }

    @PostMapping("/{id}/freeze")
    public void freeze(@PathVariable String id) {
        service.freeze(id);
    }
}
