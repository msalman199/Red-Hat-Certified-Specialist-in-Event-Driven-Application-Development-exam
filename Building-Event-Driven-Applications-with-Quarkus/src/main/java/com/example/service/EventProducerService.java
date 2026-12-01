package com.example.service;

import com.example.model.UserEvent;
import com.fasterxml.jackson.databind.ObjectMapper;
import io.smallrye.reactive.messaging.kafka.Record;
import org.eclipse.microprofile.reactive.messaging.Channel;
import org.eclipse.microprofile.reactive.messaging.Emitter;
import org.jboss.logging.Logger;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import java.util.UUID;
import java.util.concurrent.CompletionStage;

@ApplicationScoped
public class EventProducerService {

    private static final Logger LOG = Logger.getLogger(EventProducerService.class);
    private static final ObjectMapper MAPPER = new ObjectMapper();

    @Inject
    @Channel("events-out")
    Emitter<Record<String, String>> eventEmitter;

    public CompletionStage<Void> publishUserEvent(UserEvent userEvent) {
        String eventKey = userEvent.getUserId();
        String eventValue;
        try {
            eventValue = MAPPER.writeValueAsString(userEvent);
        } catch (Exception e) {
            LOG.errorf("Failed to serialize event: %s", e.getMessage());
            CompletionStage<Void> failed = new java.util.concurrent.CompletableFuture<>();
            ((java.util.concurrent.CompletableFuture<Void>) failed).completeExceptionally(e);
            return failed;
        }

        LOG.infof("Publishing event: key=%s, value=%s", eventKey, eventValue);

        return eventEmitter.send(Record.of(eventKey, eventValue))
                .thenRun(() -> LOG.infof("Successfully published event for user: %s", userEvent.getUserId()));
    }

    public CompletionStage<Void> publishSimpleEvent(String userId, String eventType, String data) {
        UserEvent event = new UserEvent(
                UUID.randomUUID().toString(),
                userId,
                eventType,
                data
        );
        return publishUserEvent(event);
    }
}
