<div align="center">

# 🛡️ Secure Event-Driven System on OpenShift

### Least-Privilege Service Accounts, RBAC, API Gateway, and Security Monitoring

![OpenShift](https://img.shields.io/badge/OpenShift-EE0000?style=for-the-badge&logo=redhatopenshift&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Service%20Accounts-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![RBAC](https://img.shields.io/badge/RBAC-Least%20Privilege-2E7D32?style=for-the-badge)
![Security](https://img.shields.io/badge/Security-Monitoring-C62828?style=for-the-badge)

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🏆 Key Accomplishments](#-key-accomplishments)
- [🧠 Key Concepts](#-key-concepts)
- [🔍 Authorization Verification](#-authorization-verification)
- [💡 Why This Matters](#-why-this-matters)
- [🚀 Next Steps](#-next-steps)
- [🏁 Conclusion](#-conclusion)

---

## 📖 Overview

In this lab, you built a small but complete **secure event-driven system on OpenShift**. You created dedicated **service accounts** for a **producer**, **consumer**, and **monitor** component, bound each to a **least-privilege Role** through **RBAC**, routed traffic through an **API gateway**, and implemented a **security monitor** that independently audits pod security context settings and RBAC permission boundaries.

---

## 🏆 Key Accomplishments

- ✅ Created **dedicated service accounts** for a producer, consumer, and monitor component
- ✅ Bound each service account to a **least-privilege Role** through RBAC
- ✅ Deployed applications that authenticate to the Kubernetes API using their **own mounted service account tokens** rather than shared credentials
- ✅ Routed traffic between services through an **API gateway** using **internal cluster networking**
- ✅ Implemented a **security monitor** that independently audits **pod security context settings** and **RBAC permission boundaries**
- ✅ Verified authorization decisions directly with **`oc auth can-i`**, confirming each component could do only what it was designed to do

---

## 🧠 Key Concepts

| Concept | Description |
|---------|-------------|
| 🪪 **Service Account** | Identity given to each component (producer, consumer, monitor) |
| 🔑 **Mounted Service Account Token** | Credential each application uses to authenticate to the Kubernetes API instead of shared credentials |
| 🛡️ **RBAC** | Role-Based Access Control used to bind permissions to each service account |
| 🔐 **Least-Privilege Role** | Role granting a component only what it was designed to do |
| 🚪 **API Gateway** | Routes traffic between services using internal cluster networking |
| 🕵️ **Security Monitor** | Component that independently audits pod security context settings and RBAC permission boundaries |
| ✅ **`oc auth can-i`** | Command used to verify authorization decisions directly |

---

## 🔍 Authorization Verification

Authorization decisions were verified directly with `oc auth can-i`, confirming that each component could do only what it was designed to do.

---

## 💡 Why This Matters

| Area | Value |
|------|-------|
| 🔒 **No shared credentials** | Each component authenticates with its own service account token |
| 🎯 **Least privilege** | Every component is limited to what it was designed to do |
| 🔎 **Independent auditing** | A separate monitor checks pod security contexts and RBAC boundaries |

---

## 🚀 Next Steps

- 📜 Integrate OpenShift's **audit logging** for deeper forensic visibility
- 🌐 Apply **NetworkPolicies** to restrict which pods can reach each service at the network layer
- ⏳ Explore **short-lived, automatically rotated service account tokens** using the **TokenRequest API** instead of long-lived credentials

---

## 🏁 Conclusion

You built a secure event-driven system on OpenShift in which a producer, consumer, and monitor each run under their own service account with a least-privilege Role, authenticate with their own mounted tokens, communicate through an API gateway, and are audited by an independent security monitor, with every authorization decision confirmed using `oc auth can-i`.

---

<div align="center">

![Al Nafi](https://img.shields.io/badge/Al%20Nafi-Cybersecurity%20Education-0A66C2?style=for-the-badge)

</div>
