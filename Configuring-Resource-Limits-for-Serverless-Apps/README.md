<div align="center">

# 📏 Resource Management for Knative Serverless Applications

### Limits, Requests, Quotas, Limit Ranges, and Network Policies on OpenShift

![OpenShift](https://img.shields.io/badge/OpenShift-EE0000?style=for-the-badge&logo=redhatopenshift&logoColor=white)
![Knative](https://img.shields.io/badge/Knative%20Serving-0865AD?style=for-the-badge&logo=knative&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Resource%20Quotas-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Network Policy](https://img.shields.io/badge/Network%20Policies-2E7D32?style=for-the-badge)

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🏆 Key Accomplishments](#-key-accomplishments)
- [🧠 Key Concepts](#-key-concepts)
- [💡 Why This Matters](#-why-this-matters)
- [🎓 Certification Relevance](#-certification-relevance)
- [🏁 Conclusion](#-conclusion)

---

## 📖 Overview

In this lab, you applied **resource management** to **Knative serverless services** on OpenShift. You configured resource limits and requests, project-level quotas, and limit ranges, created network policies, tested quota enforcement, and monitored resource usage to confirm everything works as expected.

---

## 🏆 Key Accomplishments

- ✅ Configured **resource limits and requests** for Knative services to ensure proper resource allocation and prevent resource starvation
- ✅ Implemented **resource quotas** at the project level to control overall resource consumption and prevent runaway applications
- ✅ Set up **limit ranges** to provide default resource constraints and enforce minimum/maximum resource boundaries
- ✅ Created **network policies** to control traffic flow and enhance security in serverless environments
- ✅ Tested **quota enforcement** to understand how OpenShift prevents resource over-allocation
- ✅ Monitored **resource usage** to validate that limits and quotas are working as expected

---

## 🧠 Key Concepts

| Concept | Description |
|---------|-------------|
| 📉 **Resource Requests** | Resources a Knative service is guaranteed so it performs consistently |
| 📈 **Resource Limits** | Upper bounds on a service's resource usage |
| 🧮 **Resource Quota** | Project-level cap on overall resource consumption |
| 📐 **Limit Range** | Default resource constraints plus minimum/maximum boundaries |
| 🌐 **Network Policy** | Controls traffic flow to enhance security in serverless environments |
| 🚫 **Quota Enforcement** | How OpenShift prevents resource over-allocation |
| 🍽️ **Resource Starvation** | Problem prevented by proper requests and limits |
| 🏃 **Runaway Applications** | Applications whose consumption is contained by quotas |
| 📊 **Resource Usage Monitoring** | Validating that limits and quotas work as expected |

---

## 💡 Why This Matters

Resource management is critical in serverless environments because:

| Benefit | Description |
|---------|-------------|
| 💰 **Cost Control** | Proper resource limits prevent unexpected costs from runaway applications |
| 🎯 **Performance Predictability** | Resource requests ensure applications have the resources they need to perform consistently |
| 🏢 **Multi-tenancy** | Quotas enable safe sharing of cluster resources among multiple teams and applications |
| 📈 **Scalability** | Well-configured limits allow applications to scale efficiently without impacting other workloads |
| 📜 **Compliance** | Resource governance helps meet organizational policies and regulatory requirements |

---

## 🎓 Certification Relevance

These skills are essential for the **Red Hat Certified Specialist in Event-Driven Application Development** exam and for managing production serverless applications in enterprise environments.

---

## 🏁 Conclusion

Understanding resource management ensures your serverless applications are **reliable, cost-effective, and secure**.

---

<div align="center">

![Al Nafi](https://img.shields.io/badge/Al%20Nafi-Cybersecurity%20Education-0A66C2?style=for-the-badge)

</div>
