package com.acme.accounts.store;

import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

@Entity
@Table(name = "ACCOUNT")
public class Account {
    @Id
    private String id;
    private String displayName;
    private String staffNotes;
    private boolean frozen;

    public String getId() { return id; }
    public String getDisplayName() { return displayName; }
    public String getStaffNotes() { return staffNotes; }
    public boolean isFrozen() { return frozen; }
    public void setFrozen(boolean frozen) { this.frozen = frozen; }
}
