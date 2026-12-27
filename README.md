# AI-Assisted Android Application Security Analysis — Research Work in Progress

This academic research project explores whether large language models can complement static application security testing (SAST) to make Android vulnerability findings clearer and easier to validate.

## Current repository status

The current checkout is a **benchmark artifact collection**, not a completed automated scanner or AI agent. It contains four intentionally vulnerable Android benchmark applications and their extracted artifacts:

| Benchmark | Repository folder |
| --- | --- |
| AndroGoat | `AndroGoat/` |
| DIVA | `DIVA/` |
| InjuredAndroid | `InjuredAndroid/` |
| InsecureBankv2 | `InsecureBankv2/` |

Each folder contains an APK, Android manifest, archived decompiled Java and archived Smali artifacts. The APKs and original application artifacts belong to the respective upstream benchmark projects. No independent claim is made to their authorship or copyright; review the upstream license terms before redistributing or modifying artifacts.

## Proposed methodology

1. **Benchmark preparation:** record the source/version and expected vulnerability categories for each intentionally vulnerable app.
2. **Automated SAST:** run Mobile Security Framework (MobSF) inside an isolated authorized lab and export structured reports.
3. **AI-assisted analysis:** provide sanitized findings and relevant code context to an LLM to explain potential weaknesses and suggested remediation.
4. **Evaluation:** compare scanner findings and AI interpretations against human-validated benchmark ground truth, tracking false positives, false negatives, coverage and explainability.

```text
Authorized benchmark APKs
       ↓
Extracted artifacts + proposed SAST reports
       ↓
Proposed AI-assisted analysis and classification
       ↓
Human validation and comparative evaluation
```

## Planned technology

MobSF, Android SDK, JADX, Apktool, Python, REST APIs, LLM-assisted reasoning and OWASP Mobile Top 10.

## What remains to be implemented and validated

- Reproducible SAST automation and exported reports.
- Structured ground-truth labels with benchmark versions and provenance.
- AI agent code, prompt/evaluation design and result validation.
- Comparative metrics and a reproducible experiment protocol.

No automated scanning pipeline, evaluation results or performance improvements are claimed from the current files. Treat the APKs as intentionally vulnerable lab artifacts and do not install them on a personal or production device. Use only authorized, isolated environments and never include real user data or credentials in research artifacts.
