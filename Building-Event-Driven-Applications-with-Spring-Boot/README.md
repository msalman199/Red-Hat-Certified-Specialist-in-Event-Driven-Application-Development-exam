<div align="center">

# 🍃 Event-Driven Architecture with Spring Boot & Apache Kafka

### Typed Events, Manual Acknowledgment & Event Chaining

![Spring Boot](https://img.shields.io/badge/Spring%20Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![Bean Validation](https://img.shields.io/badge/Bean-Validation-6DB33F?style=for-the-badge)
![Event-Driven](https://img.shields.io/badge/Event--Driven-Architecture-FF6F00?style=for-the-badge)

**Level:** Intermediate &nbsp;|&nbsp; **Track:** Event-Driven Application Development

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🏆 Key Accomplishments](#-key-accomplishments)
- [🧠 Key Concepts](#-key-concepts)
- [📐 API Design Improvement](#-api-design-improvement)
- [💡 Why This Matters](#-why-this-matters)
- [🚀 Next Steps](#-next-steps)
- [✅ Conclusion](#-conclusion)

---

## 📖 Overview

In this lab you built a **Spring Boot application** that implements **event-driven architecture using Apache Kafka**, covering both **event production and consumption within a single service**.

---

## 🏆 Key Accomplishments

| # | 🎯 Accomplishment | 📝 Description |
|:-:|:------------------|:---------------|
| 1️⃣ | **Built a Spring Boot Kafka Application** | Implemented event production and consumption within a single service |
| 2️⃣ | **Defined Strongly-Typed Event Models** | Applied Bean Validation constraints to the event models |
| 3️⃣ | **Configured Kafka Factories** | Set up producer and consumer factories with manual acknowledgment |
| 4️⃣ | **Implemented an Event-Chaining Listener** | Created a listener that reacts to one event type by publishing a second, related event type |
| 5️⃣ | **Replaced an Ambiguous API Design** | Swapped default-filled synthetic values for an explicit request DTO |

---

## 🧠 Key Concepts

| 📚 Concept | 📝 Description |
|:-----------|:---------------|
| **Spring Boot** | Framework used to build the event-driven application |
| **Apache Kafka** | Event platform used for both producing and consuming events |
| **Strongly-Typed Event Models** | Event classes with defined structure |
| **Bean Validation** | Constraints applied to event models to enforce valid data |
| **Producer and Consumer Factories** | Kafka configuration components for sending and receiving events |
| **Manual Acknowledgment** | Consumer configuration where message acknowledgment is handled explicitly |
| **Event Chaining** | Listener reacts to one event type by publishing a second, related event type |
| **Request DTO** | Explicit request object that defines the API contract |

---

## 📐 API Design Improvement

| ❌ Before | ✅ After |
|:----------|:---------|
| Ambiguous API design relying on default-filled synthetic values | Explicit request DTO |

This reinforces why **well-defined contracts matter for predictable, testable event-driven systems**.

---

## 💡 Why This Matters

Well-defined contracts, from validated event models to explicit request DTOs, make event-driven systems **predictable and testable**.

---

## 🚀 Next Steps

From here, you can extend this foundation by:

1. 👥 Exploring **Kafka consumer groups** and **partitioning strategies** in more depth
2. 🧯 Adding **dead-letter topic handling** for failed message processing
3. 📚 Consulting the official **Spring for Apache Kafka** reference documentation

---

## ✅ Conclusion

You built a Spring Boot application that produces and consumes Kafka events with typed, validated models, manual acknowledgment, and event chaining, and you replaced an ambiguous API design with an explicit request DTO.

---

<div align="center">

![Al Nafi](https://img.shields.io/badge/Al%20Nafi-Cybersecurity%20Education-0A66C2?style=for-the-badge)

**Event-Driven Architecture with Spring Boot & Apache Kafka** — Event-Driven Application Development Series

</div>
