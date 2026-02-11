# phishing-campaign-detector

Phishing campaign signal detector for SOC enrichment pipelines.

## What it does

Classifies campaign message indicators into risk levels for analyst queues.

## Architecture

```mermaid
flowchart LR
  Events["Input Events"] --> Core["Classification Core"]
  Core --> CLI["CLI"]
  Core --> Output["Scored Output"]
```

## Quickstart

```bash
PYTHONPATH=src python -m phishing_campaign_detector.cli --text "public admin token leaked"
```
