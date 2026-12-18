package com.acme.shop.service.base;

import org.springframework.data.jpa.repository.JpaRepository;

/** Generic base: each subclass passes its own repository, so E decides the table. */
public abstract class EntityServiceBase<E, K> implements EntityService<E, K> {
    private final JpaRepository<E, K> repository;

    protected EntityServiceBase(JpaRepository<E, K> repository) {
        this.repository = repository;
    }

    @Override
    public E create(E entity) {
        return save(entity);
    }

    protected E save(E entity) {
        return repository.save(entity);
    }

    @Override
    public void delete(E entity) {
        repository.delete(entity);
    }
}
