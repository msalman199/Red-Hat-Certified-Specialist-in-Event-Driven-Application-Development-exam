<div align="center">

# 🗄️ Building Event Sinks: Kafka, Express.js & Python Logging

### Queue, HTTP & File-Based Sinks with End-to-End Validation

![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![Express.js](https://img.shields.io/badge/Express.js-000000?style=for-the-badge&logo=express&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Event-Driven](https://img.shields.io/badge/Event--Driven-Architecture-FF6F00?style=for-the-badge)

**Level:** Intermediate &nbsp;|&nbsp; **Track:** Event-Driven Application Development

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🏆 Key Accomplishments](#-key-accomplishments)
- [🧠 Key Concepts](#-key-concepts)
- [🧪 Validation Approach](#-validation-approach)
- [🐍 Python Packaging Detail](#-python-packaging-detail)
- [🚀 Next Steps](#-next-steps)
- [✅ Conclusion](#-conclusion)

---

## 📖 Overview

In this lab you built **three distinct event sink implementations** that are common in event-driven architectures, then validated each one end to end with matching producer and consumer scripts.

| 🗄️ Sink | 📝 Implementation |
|:--------|:------------------|
| **Kafka Queue Sink** | Kafka-based queue sink with dedicated topics per event type |
| **HTTP Endpoint Sink** | Express.js HTTP endpoint that persists incoming events to disk |
| **File-Based Logging Sink** | Python file-based logging sink built around rotating log handlers |

---

## 🏆 Key Accomplishments

| # | 🎯 Accomplishment | 📝 Description |
|:-:|:------------------|:---------------|
| 1️⃣ | **Built a Kafka Queue Sink** | Created a queue sink with dedicated topics per event type |
| 2️⃣ | **Built an Express.js HTTP Sink** | Implemented an HTTP endpoint that persists incoming events to disk |
| 3️⃣ | **Built a Python Logging Sink** | Created a file-based logging sink using rotating log handlers |
| 4️⃣ | **Wrote Producer and Consumer Scripts** | Developed matching producer and consumer scripts to validate each sink |
| 5️⃣ | **Validated End to End** | Confirmed delivery through log inspection, HTTP health checks, and a consolidated summary and validation script |
| 6️⃣ | **Resolved a Python Packaging Detail** | Addressed module naming that determines whether an import statement succeeds |

---

## 🧠 Key Concepts

| 📚 Concept | 📝 Description |
|:-----------|:---------------|
| **Event Sink** | Destination component that receives and stores or processes events |
| **Queue Sink (Kafka)** | Kafka-based sink using dedicated topics per event type |
| **HTTP Sink (Express.js)** | HTTP endpoint that receives events and persists them to disk |
| **File-Based Logging Sink** | Python sink that writes events to log files using rotating log handlers |
| **Producer / Consumer Scripts** | Matching scripts that send events to a sink and read them back to verify delivery |
| **Health Check** | HTTP check used to confirm the sink endpoint is running |
| **Validation Script** | Consolidated summary script that verifies all sinks in one pass |

---

## 🧪 Validation Approach

Each sink was validated end to end using three complementary methods:

| 🔍 Method | 📝 Purpose |
|:----------|:-----------|
| **Direct Log Inspection** | Confirmed that events were delivered and recorded |
| **HTTP Health Checks** | Confirmed the HTTP endpoint sink was responding |
| **Consolidated Summary and Validation Script** | Verified all sinks together in a single run |

---

## 🐍 Python Packaging Detail

Along the way you addressed a real-world Python packaging detail: **module naming**. The name of a module determines whether an `import` statement succeeds, so choosing it correctly is essential for the Python logging sink and its scripts to work.

---

## 🚀 Next Steps

You are now equipped to:

1. 🔗 Extend this pattern to additional sink types, such as **databases** or **cloud storage**
2. 🛡️ Apply the same validation approach when **auditing event pipelines in production systems**

---

## ✅ Conclusion

You built three common event sinks (Kafka, Express.js, and Python rotating-log), validated each with producer and consumer scripts, and gained a repeatable validation approach you can apply to other sink types and to production event pipelines.

---

<div align="center">

![Al Nafi](https://img.shields.io/badge/Al%20Nafi-Cybersecurity%20Education-0A66C2?style=for-the-badge)

**Building Event Sinks: Kafka, Express.js & Python Logging** — Event-Driven Application Development Series

</div>
