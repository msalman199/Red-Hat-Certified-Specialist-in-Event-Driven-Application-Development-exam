<div align="center">

# 🛒 Event-Driven Order Processing with Node.js & Knative

### Three Microservices, CloudEvents & a Knative Broker on OpenShift

![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Knative](https://img.shields.io/badge/Knative-Eventing-0865AD?style=for-the-badge&logo=knative&logoColor=white)
![OpenShift](https://img.shields.io/badge/OpenShift-EE0000?style=for-the-badge&logo=redhatopenshift&logoColor=white)
![CloudEvents](https://img.shields.io/badge/CloudEvents-Spec-2C3E50?style=for-the-badge&logo=cloudevents&logoColor=white)
![Microservices](https://img.shields.io/badge/Microservices-Architecture-FF6F00?style=for-the-badge)
![Event-Driven](https://img.shields.io/badge/Event--Driven-Architecture-FF6F00?style=for-the-badge)

**Level:** Intermediate &nbsp;|&nbsp; **Platform:** OpenShift &nbsp;|&nbsp; **Track:** Event-Driven Application Development

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🏆 Key Accomplishments](#-key-accomplishments)
- [🧠 Key Concepts](#-key-concepts)
- [🔄 End-to-End Event Flow](#-end-to-end-event-flow)
- [💡 Why This Matters](#-why-this-matters)
- [🚀 Next Steps](#-next-steps)
- [✅ Conclusion](#-conclusion)

---

## 📖 Overview

In this lab, students built a small **event-driven order-processing system** composed of **three Node.js microservices** that communicate entirely through **CloudEvents** published to a **Knative Broker**, rather than through direct service-to-service calls.

---

## 🏆 Key Accomplishments

| # | 🎯 Accomplishment | 📝 Description |
|:-:|:------------------|:---------------|
| 1️⃣ | **Built Three Node.js Microservices** | Services communicate entirely through CloudEvents published to a Knative Broker |
| 2️⃣ | **Configured Knative Triggers** | Filtered and routed events by type |
| 3️⃣ | **Containerized Each Service** | Packaged every microservice as a container image |
| 4️⃣ | **Deployed to OpenShift** | Used a build script and a deploy script that verifies each rollout before wiring up the event routing |
| 5️⃣ | **Traced a Test Order** | Submitted a test order and followed its effects through the inventory and notification service logs |
| 6️⃣ | **Confirmed End-to-End Flow** | Verified the event flow worked without any service holding a direct reference to another |

---

## 🧠 Key Concepts

| 📚 Concept | 📝 Description |
|:-----------|:---------------|
| **Event-Driven Order Processing** | Order handling implemented as a chain of events across microservices |
| **CloudEvents** | Standard event format used for all service communication |
| **Knative Broker** | Central hub through which all events are published |
| **Knative Triggers** | Filter and route events by type |
| **Loose Coupling** | No service holds a direct reference to another |
| **Build Script** | Script that containerizes each service |
| **Deploy Script** | Script that verifies each rollout before wiring up the event routing |

---

## 🔄 End-to-End Event Flow

By submitting a test order and tracing its effects through the inventory and notification service logs, the following flow was confirmed:

| Step | 📌 Event Flow Stage |
|:----:|:--------------------|
| 1️⃣ | **Order created** |
| 2️⃣ | **Inventory checked and reserved** |
| 3️⃣ | **Order updated** |
| 4️⃣ | **Notifications generated** |

---

## 💡 Why This Matters

The system worked end to end **without any service holding a direct reference to another**, demonstrating how a Knative Broker and Triggers keep microservices decoupled while still coordinating a complete business process.

---

## 🚀 Next Steps

Students can extend this system by:

1. 📮 Adding a **Dead Letter Sink** to the Broker for failed event deliveries
2. 📡 Introducing a **Knative Channel with multiple subscribers** for fan-out scenarios
3. 🛡️ Adding **retry and circuit-breaker logic** to the `publishEvent` functions to make the architecture more resilient to transient broker or network failures

---

## ✅ Conclusion

You built, containerized, and deployed a three-service order-processing system that communicates purely through CloudEvents and a Knative Broker, and you verified the complete event flow end to end on OpenShift.

---

<div align="center">

![Al Nafi](https://img.shields.io/badge/Al%20Nafi-Cybersecurity%20Education-0A66C2?style=for-the-badge)

**Event-Driven Order Processing with Node.js & Knative** — Event-Driven Application Development Series

</div>
