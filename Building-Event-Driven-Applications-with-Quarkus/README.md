<div align="center">

# 🚀 Building an Event-Driven Microservice with Quarkus & Kafka

### SmallRye Reactive Messaging, JSON Events & Container Packaging for OpenShift

![Quarkus](https://img.shields.io/badge/Quarkus-4695EB?style=for-the-badge&logo=quarkus&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![OpenShift](https://img.shields.io/badge/OpenShift-EE0000?style=for-the-badge&logo=redhatopenshift&logoColor=white)
![Knative](https://img.shields.io/badge/Knative-Eventing-0865AD?style=for-the-badge&logo=knative&logoColor=white)
![Event-Driven](https://img.shields.io/badge/Event--Driven-Architecture-FF6F00?style=for-the-badge)

**Level:** Intermediate &nbsp;|&nbsp; **Track:** Event-Driven Application Development

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🏆 Key Accomplishments](#-key-accomplishments)
- [🧠 Key Concepts](#-key-concepts)
- [🛠️ Troubleshooting Practiced](#️-troubleshooting-practiced)
- [💡 Why This Matters](#-why-this-matters)
- [🚀 Next Steps](#-next-steps)
- [✅ Conclusion](#-conclusion)

---

## 📖 Overview

In this lab you built a **complete event-driven microservice with Quarkus**, using **SmallRye Reactive Messaging** to produce and consume **JSON events** over a local **Apache Kafka** broker running in **Docker**. You then packaged the finished application as a container image suitable for deployment to **OpenShift** and integration with **Knative Eventing**.

---

## 🏆 Key Accomplishments

| # | 🎯 Accomplishment | 📝 Description |
|:-:|:------------------|:---------------|
| 1️⃣ | **Built a Quarkus Microservice** | Used SmallRye Reactive Messaging to produce and consume JSON events |
| 2️⃣ | **Ran a Local Kafka Broker** | Used Apache Kafka running in Docker as the event backbone |
| 3️⃣ | **Defined a JSON-Safe Event Model** | Modeled events so they serialize cleanly as JSON |
| 4️⃣ | **Exposed REST Endpoints** | Triggered event publication through REST endpoints |
| 5️⃣ | **Verified Message Flow** | Checked through application logs and by reading raw messages directly from Kafka |
| 6️⃣ | **Packaged a Container Image** | Prepared the application for deployment to OpenShift and Knative Eventing integration |
| 7️⃣ | **Diagnosed Common Pitfalls** | Practiced troubleshooting topic name mismatches and broker connectivity issues |

---

## 🧠 Key Concepts

| 📚 Concept | 📝 Description |
|:-----------|:---------------|
| **Quarkus** | Framework used to build the event-driven microservice |
| **SmallRye Reactive Messaging** | Library used to produce and consume JSON events |
| **Apache Kafka** | Broker (local, in Docker) carrying the events |
| **JSON-Safe Event Model** | Event definition that serializes cleanly to and from JSON |
| **REST Trigger Endpoints** | Endpoints that cause events to be published |
| **Container Image** | Packaged application ready for OpenShift deployment |
| **Knative Eventing** | Event-routing platform the application is prepared to integrate with |

---

## 🛠️ Troubleshooting Practiced

You practiced diagnosing common event-driven pitfalls, the same classes of problems you will encounter when operating these systems in production:

| ⚠️ Pitfall | 📝 Description |
|:-----------|:---------------|
| **Topic Name Mismatches** | Producer and consumer not using the same topic name |
| **Broker Connectivity Issues** | Application unable to reach the Kafka broker |

---

## 💡 Why This Matters

The pitfalls you diagnosed in this lab are the same classes of problems you will encounter when **operating event-driven systems in production**, and the container image you built is ready for deployment to OpenShift and integration with Knative Eventing.

---

## 🚀 Next Steps

Natural next steps include:

1. 🧯 Adding **structured error handling** and **dead-letter topics** for failed message processing
2. 📊 Exposing **Micrometer metrics** for producer and consumer throughput
3. ☸️ Completing the **OpenShift deployment** by installing the **Strimzi Kafka Operator** and **Knative Eventing** on a real cluster to route events through a `Broker` and `Trigger` to one or more subscriber services

---

## ✅ Conclusion

You built, verified, and packaged a Quarkus and Kafka event-driven microservice end to end, and you are ready to take it further toward a production-style deployment on OpenShift with Knative Eventing.

---

<div align="center">

![Al Nafi](https://img.shields.io/badge/Al%20Nafi-Cybersecurity%20Education-0A66C2?style=for-the-badge)

**Building an Event-Driven Microservice with Quarkus & Kafka** — Event-Driven Application Development Series

</div>
