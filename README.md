# AI-Assisted Android Application Security Analysis

An academic research project investigating how large language models could help explain and validate findings from static Android application security testing (SAST).

## Current Progress

| Benchmark application | Artifacts |
| --- | --- |
| AndroGoat | [Folder](AndroGoat/) |
| DIVA | [Folder](DIVA/) |
| InjuredAndroid | [Folder](InjuredAndroid/) |
| InsecureBankv2 | [Folder](InsecureBankv2/) |

The repository contains benchmark APKs, manifests, archived decompiled Java and Smali artifacts, plus a SHA-256 integrity inventory.

## Research Workflow

1. Prepare authorized benchmark artifacts and ground-truth labels.
2. Run SAST in an isolated lab and export structured reports.
3. Explore AI-assisted explanation and remediation of findings.
4. Compare results with human-validated ground truth.

**Planned stack:** MobSF · JADX · Apktool · Python · LLM APIs · OWASP Mobile Top 10.

## Artifact Verification

```bash
python tooling/verify_artifacts.py
python tooling/test_verify_artifacts.py
```

All 16 artifact fingerprints and six unit tests passed. See [artifact inventory](artifact_inventory.json).

## Research Status

Artifact collection and integrity checks are implemented. Automated SAST, AI integration, ground-truth evaluation and comparative metrics remain in development. Benchmark artifacts are upstream third-party work; consult their source projects and redistribution terms before reuse. Use only authorized isolated lab environments.
