package com.acme.accounts.service;

import com.acme.accounts.store.Account;
import com.acme.accounts.store.AccountRepository;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class AccountService {
    private final AccountRepository accounts;
    private final boolean showStaffNotes;
    private final ApplicationEventPublisher events;

    public AccountService(AccountRepository accounts, @Value("${accounts.show-staff-notes:false}") boolean showStaffNotes,
                          ApplicationEventPublisher events) {
        this.accounts = accounts;
        this.showStaffNotes = showStaffNotes;
        this.events = events;
    }

    public AccountView view(String id) {
        Account a = accounts.findById(id).orElseThrow();
        return new AccountView(a.getId(), a.getDisplayName(), showStaffNotes ? a.getStaffNotes() : null);
    }

    @Transactional
    public void freeze(String id) {
        Account a = accounts.findById(id).orElseThrow();
        a.setFrozen(true);
        accounts.save(a);
        events.publishEvent(new AccountView(a.getId(), a.getDisplayName(), null));
    }
}
