# 🛡️ NetGuard AI: Incident Summarizer v2
_(Note: Netguard V2 is currently in active development.)_

NetGuard AI V2 is an intelligent, automated Incident Response (IR) pipeline built on Google Cloud's Vertex AI. Moving beyond standard log summarization, V2 acts as an autonomous Tier-1 SOC analyst. It correlates multi-modal telemetry (SIEM, EDR, Firewall logs), cross-references internal security playbooks via Retrieval-Augmented Generation (RAG), and outputs verified Root Cause Analysis (RCA) with actionable remediation steps.

### ✨ Key Features
* **Active Telemetry Correlation:** Correlates disparate log events across multiple securirty tools to build comprehensive timeline (Kill Chain) rahter than just summarizing isolated logs.
* **LLM Cascading Architecture:**  Utilizes a dual-model routing system to balance speed,
cost, and accuracy:
    * **The Worker (Gemini 1.5 Flash)**: High-speed, low-cost baseline summarization and
triage.
    * **The Judge (Gemini 1.5 Pro)**: Triggered for complex threats or low-confidence
outputs to perform deep reasoning and RAG context retrieval.
* **Zero-Secret Identity (Entra ID)**: Eliminates hardcoded API keys. Uses Microsoft Entra ID for Workforce Identity Federation (analyst logins) and Workload Identity Federation (backend API access).
* **Enterprise Data Privacy**: All logs pass through Google Cloud Sensitive Data Protection
(DLP) for dynamic PII masking before reaching the AI.
* **Structured Output**: Generates machine-readable JSON reports containing an Executive
Summary, Technical Timeline, and MITRE ATT&CK mapping.

## 🏗 Architecture & Data Flow
* **Log Intelligence:** Automatically identifies attack signatures and network anomalies from raw text logs.
* **Deep Reasoning:** Utilizes Gemini 3.1's "Deep Think" mode to correlate multi-stage attacks.
* **Multi-Audience Reporting:** Generates tailored summaries for C-Suite Executives, IT Managers, or Technical Teams.
* **Vibe-Coded Architecture:** Developed through natural language collaboration with AI, prioritizing rapid iteration and clean code.

## 🔒 Security & Compliance
Security is not an afterthought in NetGuard AI; it is the foundation of the pipeline.

  * **Data Sovereignty**: Protected by **VPC Service Controls**. Customer data remains entirely within the private cloud perimeter.
  * **No Base-Model Training**: Data sent to Vertex AI is strictly opted-out of Google's
foundation model training.
  * **Prompt Injection Defense**: Secured by **Model Armor** to detect and block malicious
strings hidden within ingested logs.
  * **IAM**: Granular, least-privilege access enforced via Entra ID attribute mapping.


 ## Prerequisites
* Google Cloud Platform (GCP) Account
* Vertex AI API Enabled
* Microsoft Entra ID Tenant (for Identity Federation)
* Google Cloud Sensitive Data Protection (DLP) API Enabled
  
 ### 🗺 Roadmap
* [x] **Phase 1**: Setup GCP environment, configure Entra ID Federation, and establish the DLP data sanitization pipeline.
* [ ] **Phase 2**: Implement the Gemini 1.5 Flash baseline summarizer and benchmark against V1.
* [ ] **Phase 3**: Build the LLM Cascade logic and integrate the Vector DB for RAG-based
playbook retrieval.
* [ ] **Phase 4**: UI Dashboard integration and load testing using Vertex AI Batch processing.
