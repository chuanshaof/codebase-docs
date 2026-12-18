package com.acme.orders.handler;

import com.acme.orders.store.AuditLog;
import com.acme.orders.store.OrderRecord;
import com.acme.orders.store.OrderStore;
import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;
import com.amazonaws.services.lambda.runtime.events.SQSEvent;
import software.amazon.awssdk.core.sync.RequestBody;
import software.amazon.awssdk.services.s3.S3Client;
import software.amazon.awssdk.services.s3.model.PutObjectRequest;

/** Reads order messages from the queue, stores each order and archives the raw message in S3. */
public class IngestHandler implements RequestHandler<SQSEvent, Void> {
    private final OrderStore store = new OrderStore();
    private final AuditLog audit = new AuditLog();

    @Override
    public Void handleRequest(SQSEvent event, Context context) {
        S3Client s3 = S3Client.create();
        for (SQSEvent.SQSMessage msg : event.getRecords()) {
            OrderRecord order = OrderRecord.parse(msg.getBody());
            store.save(order);
            audit.record(order.getOrderId());
            s3.putObject(PutObjectRequest.builder().bucket(System.getenv("ARCHIVE_BUCKET")).key(order.getOrderId()).build(),
                    RequestBody.fromString(msg.getBody()));
        }
        return null;
    }
}
