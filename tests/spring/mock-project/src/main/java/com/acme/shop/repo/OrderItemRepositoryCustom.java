package com.acme.shop.repo;

import java.util.List;

/** Spring Data custom fragment: implemented by OrderItemRepositoryImpl, not by the repository interface. */
public interface OrderItemRepositoryCustom {
    List<String> findArchivedSkus();
}
