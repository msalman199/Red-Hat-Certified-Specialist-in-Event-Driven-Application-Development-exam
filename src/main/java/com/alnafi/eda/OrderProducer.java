package com.alnafi.eda;

import org.apache.kafka.clients.producer.KafkaProducer;
import org.apache.kafka.clients.producer.ProducerConfig;
import org.apache.kafka.clients.producer.ProducerRecord;
import org.apache.kafka.common.serialization.StringSerializer;

import java.util.Properties;
import java.util.Scanner;

public class OrderProducer {
    private static final String TOPIC_NAME = "order-events";
    private static final String BOOTSTRAP_SERVERS = "localhost:9092";
    
    public static void main(String[] args) {
        // Configure producer properties
        Properties props = new Properties();
        props.put(ProducerConfig.BOOTSTRAP_SERVERS_CONFIG, BOOTSTRAP_SERVERS);
        props.put(ProducerConfig.KEY_SERIALIZER_CLASS_CONFIG, StringSerializer.class.getName());
        props.put(ProducerConfig.VALUE_SERIALIZER_CLASS_CONFIG, StringSerializer.class.getName());
        
        // Create producer instance
        KafkaProducer<String, String> producer = new KafkaProducer<>(props);
        
        Scanner scanner = new Scanner(System.in);
        System.out.println("Order Event Producer Started!");
        System.out.println("Enter order details (format: orderId,customerId,amount) or 'quit' to exit:");
        
        try {
            while (true) {
                String input = scanner.nextLine();
                
                if ("quit".equalsIgnoreCase(input)) {
                    break;
                }
                
                // Create event message
                String eventMessage = createOrderEvent(input);
                
                // Send event to Kafka topic
                ProducerRecord<String, String> record = new ProducerRecord<>(TOPIC_NAME, eventMessage);
                producer.send(record, (metadata, exception) -> {
                    if (exception == null) {
                        System.out.println("Event sent successfully to topic: " + metadata.topic() + 
                                         ", partition: " + metadata.partition() + 
                                         ", offset: " + metadata.offset());
                    } else {
                        System.err.println("Error sending event: " + exception.getMessage());
                    }
                });
            }
        } finally {
            producer.close();
            scanner.close();
            System.out.println("Producer closed.");
        }
    }
    
    private static String createOrderEvent(String input) {
        String[] parts = input.split(",");
        if (parts.length == 3) {
            return String.format("{\"eventType\":\"ORDER_PLACED\",\"orderId\":\"%s\",\"customerId\":\"%s\",\"amount\":\"%s\",\"timestamp\":%d}",
                    parts[0].trim(), parts[1].trim(), parts[2].trim(), System.currentTimeMillis());
        } else {
            return String.format("{\"eventType\":\"ORDER_PLACED\",\"orderId\":\"unknown\",\"data\":\"%s\",\"timestamp\":%d}",
                    input, System.currentTimeMillis());
        }
    }
}
