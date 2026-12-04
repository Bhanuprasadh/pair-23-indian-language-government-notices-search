# Project Charter

## Project Identity

- Project ID: T23
- Product: IndicNotice AI
- Title: Indian-Language Government Notices Search
- Domain: Multilingual Agentic Visual RAG

## Problem Statement

Government notices published in regional Indian languages
are frequently available as scanned documents, making
conventional text search ineffective.

## Target Users

- Citizens
- Journalists

## Objective

Build a multilingual retrieval and question-answering
system that provides accurate, evidence-grounded answers
from government notices.

## Functional Scope

- Multilingual document ingestion
- OCR and layout-aware parsing
- Hybrid text retrieval
- Visual document retrieval
- Agentic query routing
- Structured data retrieval
- Evidence grading and abstention
- Sentence-level citations
- Date and number verification

## Initial Language Scope

- Telugu
- Hindi
- Kannada
- English as a reference language

## Out of Scope

- Legal advice
- Independent document authenticity certification
- Government application submission
- Unauthorized or private document retrieval

## Primary Risk

Incorrect OCR extraction from Indic scripts, particularly
dates, numbers, identifiers and monetary values.

## Risk Controls

- OCR confidence reporting
- Original document page crops
- Image-based verification of dates and numbers
- Evidence-based abstention

## Success Criteria

- Corpus: 3,000+ pages
- Index: 100,000+ chunks
- Evaluation: 200+ cases by Week 9
- Context precision: lower 95% confidence bound > 0.70
- Faithfulness: lower 95% confidence bound > 0.85
- Retrieval p99 latency: < 100 ms
- End-to-end p99 latency: < 2 seconds
- Significant NDCG@10 and MRR improvements
- Significant hallucination reduction
- Cross-script page retrieval Recall@5
- No fabricated citations
- 50+ cleared public traces

Latency targets must be evaluated at a stated workload.

## Engineering Principles

- Correctness before optimization
- Reproducible experiments
- Minimal dependencies
- Evidence-grounded generation
- Local-first development
- Privacy and security by design
