# AI-Driven Android Application Security Analysis using Large Language Models and Automated Static Analysis

## Abstract

Android applications continue to be one of the most targeted platforms for security attacks due to insecure coding practices, exposed application components, weak cryptographic implementations, improper access control, and insecure data storage. Although Static Application Security Testing (SAST) tools such as MobSF provide detailed vulnerability reports, they often require manual interpretation and expert knowledge to understand security risks and remediation strategies.

This research proposes an intelligent Android application security analysis framework that combines automated static analysis with Large Language Models (LLMs) to perform explainable vulnerability assessment. The framework integrates benchmark vulnerable Android applications, automated MobSF analysis, reverse-engineered application artifacts, and AI-assisted reasoning to identify, interpret, classify, and document security vulnerabilities according to the OWASP Mobile Top 10 standard.

The proposed system aims to reduce manual analysis effort while improving the quality, consistency, and explainability of Android application security assessments.

---

# Research Objectives

The primary objectives of this research are:

- Develop a benchmark dataset consisting of intentionally vulnerable Android applications.
- Automate Android Static Application Security Testing (SAST).
- Extract application artifacts required for security analysis.
- Design an AI Security Agent capable of understanding Android application structure and source code.
- Map detected vulnerabilities to the OWASP Mobile Top 10.
- Generate structured and explainable security assessment reports using Large Language Models.
- Evaluate AI-assisted vulnerability analysis against conventional static analysis tools.

---

# Research Methodology

The proposed framework follows a multi-stage security analysis pipeline.

### Phase 1 – Benchmark Dataset Preparation

Benchmark applications containing intentionally vulnerable implementations are collected and prepared for experimentation. For each application, the following security artifacts are extracted:

- Android Application Package (APK)
- AndroidManifest.xml
- Decompiled Java Source Code
- Decompiled Smali Bytecode
- Static Analysis Report

These artifacts provide both structural and semantic information required for automated and AI-assisted vulnerability analysis.

---

### Phase 2 – Automated Static Analysis

The framework employs **MobSF (Mobile Security Framework)** as the primary Static Application Security Testing (SAST) engine.

The automation pipeline performs:

- APK ingestion
- Static code analysis
- Manifest inspection
- Permission analysis
- Component exposure analysis
- Certificate validation
- Cryptographic inspection
- API misuse detection
- Security report generation

The pipeline communicates with MobSF through REST APIs, enabling fully automated security scanning without manual intervention.

---

### Phase 3 – AI Security Agent

The extracted Android artifacts are provided as contextual input to a Large Language Model.

The AI Security Agent performs:

- Vulnerability reasoning
- Source code interpretation
- Manifest analysis
- Security pattern recognition
- OWASP Mobile Top 10 classification
- Explainable vulnerability reporting
- Security remediation recommendation

Unlike traditional scanners, the AI agent focuses on contextual understanding instead of purely rule-based detection.

---

### Phase 4 – Comparative Security Evaluation

The framework compares:

- Automated MobSF findings
- AI-generated vulnerability analysis
- Ground-truth vulnerabilities present in benchmark applications

The comparison evaluates:

- Detection capability
- False positives
- False negatives
- Vulnerability coverage
- Explainability
- Practical usefulness of AI-assisted security assessment

---

# System Architecture

```
                    Vulnerable Android Applications
                                   │
                                   ▼
                    Benchmark Dataset Preparation
                                   │
        ┌────────────────────────────────────────────────┐
        │ APK │ Manifest │ Java │ Smali │ MobSF Reports │
        └────────────────────────────────────────────────┘
                                   │
                                   ▼
                 Automated Static Analysis Pipeline
                           (MobSF + REST API)
                                   │
                                   ▼
                     Structured Security Artifacts
                                   │
                                   ▼
                     AI Security Agent (LLM-Based)
                                   │
                                   ▼
              OWASP Mobile Top 10 Classification
                                   │
                                   ▼
             AI-Assisted Security Assessment Report
                                   │
                                   ▼
                  Result Validation and Evaluation
```

---

# Repository Structure

```
AI_Android_Security_Project/

├── Dataset/
│   ├── InsecureBankv2/
│   ├── DIVA/
│   ├── InjuredAndroid/
│   └── AndroGoat/
│
├── MobSF_Reports/
│
├── AI_Input/
│
├── Automation/
│
├── AI_Agent/
│
├── Results/
│
└── Documentation/
```

---

# Benchmark Applications

The evaluation dataset consists of widely recognized vulnerable Android applications frequently used in Android security research.

| Application | Purpose |
|------------|---------|
| InsecureBankv2 | Banking security vulnerabilities |
| DIVA | General Android vulnerability benchmark |
| InjuredAndroid | Capture-the-Flag Android security challenges |
| AndroGoat | Modern Android vulnerability benchmark |

Each benchmark application includes:

- APK
- AndroidManifest.xml
- Decompiled Java Source
- Decompiled Smali Bytecode
- MobSF Security Report

---

# Technologies

- Python
- Java
- Android SDK
- Docker
- MobSF
- JADX
- Apktool
- REST API
- Large Language Models (LLMs)
- OWASP Mobile Top 10

---

# Research Contributions

This research contributes:

- A reproducible benchmark dataset for Android application security research.
- An automated static analysis pipeline for Android applications.
- An AI-assisted framework capable of contextual vulnerability reasoning.
- Automated mapping of detected vulnerabilities to OWASP Mobile Top 10.
- Explainable AI-generated security assessment reports.
- A comparative evaluation between conventional SAST tools and LLM-assisted security analysis.

---

# Expected Impact

The proposed framework demonstrates how Large Language Models can complement traditional Static Application Security Testing by improving contextual understanding, vulnerability explanation, and automated security documentation. The framework provides a scalable foundation for future intelligent mobile application security analysis systems.

---

# Disclaimer

This repository is intended exclusively for academic research and educational purposes. The benchmark applications included in this repository are intentionally vulnerable and are used solely for controlled security experimentation.

---

# License

This project is released for academic and research purposes.
