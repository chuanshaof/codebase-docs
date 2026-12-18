package com.acme.shop.service.base;

/** Shared create/delete for every entity service. */
public interface EntityService<E, K> {
    E create(E entity);

    void delete(E entity);
}
