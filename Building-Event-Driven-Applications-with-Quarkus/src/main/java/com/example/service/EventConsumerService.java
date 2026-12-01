package com.example.service;

import io.smallrye.reactive.messaging.kafka.Record;
import org.eclipse.microprofile.reactive.messaging.Incoming;
import org.jboss.logging.Logger;

import javax.enterprise.context.ApplicationScoped;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionStage;

@ApplicationScoped
public class EventConsumerService {

    private static final Logger LOG = Logger.getLogger(EventConsumerService.class);

    @Incoming("events-in")
    public CompletionStage<Void> consumeUserEvent(Record<String, String> record) {
        String key = record.key();
        String value = record.value();

        LOG.infof("Received event: key=%s, value=%s", key, value);

        return processEvent(key, value)
                .whenComplete((result, throwable) -> {
                    if (throwable != null) {
                        LOG.errorf("Error processing event for user %s: %s", key, throwable.getMessage());
                    } else {
                        LOG.infof("Successfully processed event for user: %s", key);
                    }
                });
    }

    private CompletionStage<Void> processEvent(String userId, String eventData) {
        return CompletableFuture.runAsync(() -> {
            LOG.infof("Processing event for user %s: %s", userId, eventData);
            // In a production system this is where you would update a database,
            // call a downstream service, or trigger a workflow.
        });
    }
}
