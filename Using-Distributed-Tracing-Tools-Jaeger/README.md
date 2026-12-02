<div align="center">

# 🔭 Distributed Tracing with Jaeger

### Instrumenting Cooperating Flask Microservices with Spans, Tags, Logs, and Baggage

![Jaeger](https://img.shields.io/badge/Jaeger-66CFE3?style=for-the-badge&logo=jaeger&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🏆 Key Accomplishments](#-key-accomplishments)
- [🧠 Key Concepts](#-key-concepts)
- [💡 Why This Matters](#-why-this-matters)
- [🏁 Conclusion](#-conclusion)

---

## 📖 Overview

In this lab, you deployed **Jaeger** as a self-contained distributed tracing backend using **Docker**, then instrumented **two cooperating Flask microservices** to emit **spans**, **tags**, **structured logs**, and **propagated baggage**.

You used the **Jaeger UI** and its **query API** to correlate a multi-service request into a single trace, distinguish successful flows from failures, and confirm that context such as a **customer identifier** travels transparently across service boundaries via **HTTP headers**.

---

## 🏆 Key Accomplishments

- ✅ Deployed **Jaeger** as a self-contained distributed tracing backend using **Docker**
- ✅ Instrumented **two cooperating Flask microservices** to emit spans, tags, structured logs, and propagated baggage
- ✅ Used the **Jaeger UI** and **query API** to correlate a multi-service request into a **single trace**
- ✅ Distinguished **successful flows from failures** in traces
- ✅ Confirmed that context, such as a **customer identifier**, travels transparently across service boundaries via **HTTP headers**

---

## 🧠 Key Concepts

| Concept | Description |
|---------|-------------|
| 🔭 **Distributed Tracing** | Following a single request across multiple services |
| 🧭 **Jaeger** | Tracing backend deployed in Docker for this lab |
| 📏 **Span** | Unit of work emitted by each instrumented service |
| 🌳 **Span Hierarchy** | Parent-child structure that correlates a multi-service request into one trace |
| 🏷️ **Tags** | Key-value attributes attached to spans |
| 📝 **Structured Logs** | Log entries attached to spans for added detail |
| 🎒 **Baggage** | Context, such as a customer identifier, propagated across service boundaries |
| 🔗 **Context Propagation** | Carrying trace context between services transparently via HTTP headers |
| 🔎 **Jaeger UI & Query API** | Interfaces used to inspect and correlate traces |

---

## 💡 Why This Matters

| Area | Value |
|------|-------|
| 🏭 **Production relevance** | Span hierarchy, context propagation, and tag/log enrichment are the core mechanisms underpinning tracing in production event-driven and microservices architectures |
| 🐞 **Debugging transfer** | The debugging skills practiced here directly transfer to diagnosing latency and failure patterns in real distributed systems |

---

## 🏁 Conclusion

You deployed Jaeger, instrumented two Flask microservices with spans, tags, structured logs, and baggage, and used the Jaeger UI and query API to correlate a multi-service request into one trace, tell successes from failures, and confirm that a customer identifier propagates across services via HTTP headers.

---

<div align="center">

![Al Nafi](https://img.shields.io/badge/Al%20Nafi-Cybersecurity%20Education-0A66C2?style=for-the-badge)

</div>
