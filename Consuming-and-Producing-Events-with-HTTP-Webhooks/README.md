<div align="center">

# 🔔 Webhook-Based Event-Driven System

### Producer, Two Independent Consumers, and HMAC-Secured Delivery

![HTTP](https://img.shields.io/badge/HTTP-Webhooks-0A66C2?style=for-the-badge)
![HMAC](https://img.shields.io/badge/HMAC-Signature%20Verification-2E7D32?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Event-Driven](https://img.shields.io/badge/Event--Driven-Architecture-FF6F00?style=for-the-badge)

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🏆 Key Accomplishments](#-key-accomplishments)
- [🧠 Key Concepts](#-key-concepts)
- [🔄 End-to-End Event Flow](#-end-to-end-event-flow)
- [💡 Why This Matters](#-why-this-matters)
- [🚀 Next Steps](#-next-steps)
- [🏁 Conclusion](#-conclusion)

---

## 📖 Overview

In this lab, you built a complete **HTTP/webhook-based event-driven system** consisting of **two independent webhook consumers** and a **producer service** that broadcasts typed events to both of them concurrently.

You secured webhook payloads with **HMAC signature verification**, built a **SQLite-backed consumer** with a **background processing queue** and **statistics endpoints**, and validated the whole pipeline with an **end-to-end integration test**.

---

## 🏆 Key Accomplishments

- ✅ Built two independent **webhook consumers**
- ✅ Built a **producer service** that broadcasts typed events to both consumers concurrently
- ✅ Implemented and tested **HMAC signature verification** to secure webhook payloads
- ✅ Built a **SQLite-backed consumer** with a **background processing queue**
- ✅ Added **statistics endpoints** to the consumer
- ✅ Validated the full pipeline with an **end-to-end integration test**
- ✅ Traced a single event from the producer's HTTP endpoint through **delivery**, **storage**, and **asynchronous processing** on the consumer side

---

## 🧠 Key Concepts

| Concept | Description |
|---------|-------------|
| 🔔 **Webhook** | HTTP callback in which the producer delivers events to a consumer's endpoint |
| 📤 **Producer Service** | Service that broadcasts typed events to multiple consumers concurrently |
| 📥 **Webhook Consumer** | Independent service that receives, stores, and processes delivered events |
| 🔏 **HMAC Signature Verification** | Payload signing so consumers can verify webhook authenticity |
| 🔁 **Retry with Backoff** | Delivery strategy that retries failed deliveries with increasing delays |
| 🎯 **Event Filtering** | Consumers handle only the event types relevant to them |
| 🗄️ **SQLite Storage** | Database backing the consumer's received events |
| ⚙️ **Background Processing Queue** | In-process queue that handles events asynchronously after receipt |
| 📊 **Statistics Endpoints** | Consumer endpoints exposing processing statistics |
| ⏳ **Eventual Consistency** | Asynchronous consumers reach their final state some time after delivery |

---

## 🔄 End-to-End Event Flow

```text
Producer HTTP endpoint
        │
        ▼
Signed delivery to both consumers (concurrent)
        │
        ▼
Consumer receives + verifies HMAC signature
        │
        ▼
Stored in SQLite
        │
        ▼
Processed asynchronously by background queue
```

The integration test traced a single event through every one of these stages.

---

## 💡 Why This Matters

| Area | Value |
|------|-------|
| 🔐 **Payload signing** | HMAC verification secures webhook payloads |
| 🔁 **Reliable delivery** | Retry-with-backoff reinforces how delivery is made dependable |
| 🎯 **Targeted handling** | Event filtering lets each consumer act on relevant events |
| ⏳ **Async behavior** | Understanding eventual consistency is core to working with asynchronous consumers |

---

## 🚀 Next Steps

- 🗃️ Add **persistent retry queues** for failed deliveries
- 📐 Introduce **event schema validation**
- 📨 Replace the in-process queue with a message broker such as **Redis** or **RabbitMQ** for greater durability

---

## 🏁 Conclusion

You built a producer and two independent webhook consumers, secured payloads with HMAC signature verification, added a SQLite-backed consumer with a background queue and statistics endpoints, and verified the pipeline end to end. The exercise reinforced the core mechanics of webhook-based event communication: payload signing, retry-with-backoff delivery, event filtering, and the eventual-consistency nature of asynchronous consumers.

---

<div align="center">

![Al Nafi](https://img.shields.io/badge/Al%20Nafi-Cybersecurity%20Education-0A66C2?style=for-the-badge)

</div>
