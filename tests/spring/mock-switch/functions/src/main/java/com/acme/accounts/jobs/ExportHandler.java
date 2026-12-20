package com.acme.accounts.jobs;

import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;
import com.amazonaws.services.lambda.runtime.events.ScheduledEvent;
import software.amazon.awssdk.core.sync.RequestBody;
import software.amazon.awssdk.services.s3.S3Client;
import software.amazon.awssdk.services.s3.model.PutObjectRequest;

public class ExportHandler implements RequestHandler<ScheduledEvent, Void> {
    @Override
    public Void handleRequest(ScheduledEvent event, Context context) {
        String columns = Audience.isInternal() ? "id,displayName,staffNotes,frozen" : "id,displayName";
        S3Client.create().putObject(PutObjectRequest.builder().bucket(System.getenv("EXPORT_BUCKET")).key("accounts.csv").build(),
                RequestBody.fromString(columns));
        return null;
    }
}
