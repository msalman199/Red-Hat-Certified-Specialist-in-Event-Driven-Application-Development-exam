package com.example;

import com.example.model.UserEvent;
import com.example.service.EventProducerService;
import org.jboss.logging.Logger;

import javax.inject.Inject;
import javax.ws.rs.Consumes;
import javax.ws.rs.GET;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.Produces;
import javax.ws.rs.QueryParam;
import javax.ws.rs.core.MediaType;
import javax.ws.rs.core.Response;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionStage;

@Path("/events")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class EventResource {

    private static final Logger LOG = Logger.getLogger(EventResource.class);

    @Inject
    EventProducerService eventProducerService;

    @GET
    @Path("/health")
    public Response health() {
        return Response.ok()
                .entity("{\"status\":\"UP\",\"service\":\"event-driven-app\"}")
                .build();
    }

    @POST
    @Path("/publish")
    public CompletionStage<Response> publishEvent(UserEvent event) {
        LOG.infof("Received request to publish event: %s", event);

        if (event.getId() == null || event.getId().isEmpty()) {
            event.setId(UUID.randomUUID().toString());
        }

        return eventProducerService.publishUserEvent(event)
                .thenApply(result -> Response.accepted()
                        .entity("{\"message\":\"Event published successfully\",\"eventId\":\"" + event.getId() + "\"}")
                        .build())
                .exceptionally(throwable -> Response.status(Response.Status.INTERNAL_SERVER_ERROR)
                        .entity("{\"error\":\"Failed to publish event: " + throwable.getMessage() + "\"}")
                        .build());
    }

    @POST
    @Path("/publish/simple")
    public CompletionStage<Response> publishSimpleEvent(
            @QueryParam("userId") String userId,
            @QueryParam("eventType") String eventType,
            @QueryParam("data") String data) {

        if (userId == null || eventType == null) {
            return CompletableFuture.completedFuture(
                    Response.status(Response.Status.BAD_REQUEST)
                            .entity("{\"error\":\"userId and eventType are required\"}")
                            .build()
            );
        }

        LOG.infof("Publishing simple event: userId=%s, eventType=%s, data=%s", userId, eventType, data);

        return eventProducerService.publishSimpleEvent(userId, eventType, data != null ? data : "")
                .thenApply(result -> Response.accepted()
                        .entity("{\"message\":\"Simple event published successfully\",\"userId\":\"" + userId + "\"}")
                        .build())
                .exceptionally(throwable -> Response.status(Response.Status.INTERNAL_SERVER_ERROR)
                        .entity("{\"error\":\"Failed to publish event: " + throwable.getMessage() + "\"}")
                        .build());
    }
}

