package com.acme.shop.jobs;

import com.acme.shop.repo.OrderItemRepository;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

/** Logs how many SKUs are archived. */
@Component
public class ArchiveReportJob {
    private final OrderItemRepository itemRepository;

    public ArchiveReportJob(OrderItemRepository itemRepository) {
        this.itemRepository = itemRepository;
    }

    @Scheduled(cron = "0 0 3 * * *")
    public int run() {
        return itemRepository.findArchivedSkus().size();
    }
}
