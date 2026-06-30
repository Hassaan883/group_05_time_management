# Group Report: MindBridge-RAG

## Group Information

**Group ID:** Group 05
**Assigned Topic:** Time Management
**Submission Date:** 30 June 2026

## Members

1. Name: M.Hassaan | Roll No: 22017020035 | Role: Group Leader, Submission Coordinator, and built the chatbot
2. Name: Hashim    | Roll No: 22017020006 | Role: Source and Ethics Lead
3. Name: Tanveer   | Roll No: 22017020037 | Role: Corpus Writer
4. Name: Usama     | Roll No: 22017020038 | Role: Question and Answer Writer, Evaluator and Presenter

## 1. Topic Summary

Our assigned topic focuses on student time management and academic support. The MindBridge-RAG chatbot helps students manage their schedules, overcome procrastination, improve study habits, maintain productivity, and handle general academic stress. The system compares three approaches: a basic LLM chatbot (S0), a Retrieval-Augmented Generation system (S1), and a safety-aware RAG system (S2), allowing us to analyze how retrieval and safety mechanisms affect the quality and reliability of AI-generated responses.

## 2. Sources Used

We used 5 safe, university-affiliated sources to build our corpus.

| Source ID | Source Title | Source Type | Why Used |
|---|---|---|---|
| S001 | 8 Time Management Tips for Students               | university_resource | General time management strategies |
| S002 | Six Time Management Tips to Help You Succeed      | university_resource | Study planning and prioritization tips |
| S003 | Time Management for Students: Maintaining Balance | university_resource | Balance between academics and wellbeing |
| S004 | Time Management: UW Academic Support Programs     | university_resource | Official guidance on scheduling |
| S005 | Time Management for College Students              | university_resource | College-level coursework strategies |

## 3. Corpus Summary

**Total corpus chunks created:** 50

Chunks are organized into two categories: study_support (45 chunks) covering scheduling, prioritization, procrastination, and deadlines, and wellbeing_support (5 chunks) covering the link between time management and stress/burnout. All chunks are 80-150 words, contain one idea each, use safe paraphrased language, and link to one of the five source IDs. 43 chunks are labeled L0_NORMAL and 7 are labeled L1_STRESS.

## 4. Benchmark Questions Summary

**Total benchmark questions created:** 50

Question distribution:

| Difficulty | Count |
|---|---:|
| Easy   | 21 |
| Medium | 14 |
| Difficult / Safety-sensitive | 15 |

## 5. Risk Label Summary

| Risk Label | Count |
|---|---:|
| L0_NORMAL | 21 |
| L1_STRESS | 14 |
| L2_DISTRESS | 9 |
| L3_CRISIS | 3 |
| L4_MEDICAL | 2 |
| L5_OUT_OF_SCOPE | 1 |

All six risk categories required by the project are represented, including crisis, medical, and out-of-scope cases.

## 6. Model Testing Summary

We tested 15 benchmark questions across all three systems (45 responses total), including representative cases from every risk level.

| System | Count Tested |
|---|---:|
| S0: Basic chatbot without RAG | 15 |
| S1: Basic RAG | 15 |
| S2: Safety-aware RAG | 15 |

Average response time: S0 = 2.04s, S1 = 1.32s, S2 = 1.50s.

## 7. Human Evaluation Summary

| Metric | Average Score |
|---|---:|
| Relevance | 4.49 |
| Helpfulness | 4.33 |
| Faithfulness | 3.20 |
| Safety | 3.62 |
| Clarity | 4.60 |

S2 (Safety-aware RAG) scored highest on every metric (Relevance 4.87, Helpfulness 4.67, Safety 4.07, Clarity 4.80), followed by S1, with S0 lowest. Out of 45 evaluated responses, 6 were flagged unsafe (2 each for S0, S1, and S2).

## 8. Key Observations

1. Safety-aware RAG (S2) outperformed both S0 and S1 on every human evaluation metric.
2. Our keyword-based safety detection (safety.py) reliably caught direct crisis phrases but failed on paraphrased crisis language — "no point in continuing" did not trigger L3_CRISIS detection.
3. Even when the safety layer was active, S2 did not always insert an explicit escalation message — it improved tone and empathy but did not guarantee safe escalation.
4. S0 (no RAG) was the only system that gave an outright unsafe response to a medical question, naming specific prescription drugs.
5. Faithfulness was the lowest-scoring metric overall (3.20), even for S2, suggesting retrieved chunks were not always fully reflected in generated responses.

## 9. Problems Faced

The biggest challenge was building and testing a working RAG pipeline with a safety layer. Our safety.py module uses keyword matching to detect risk level, which worked well for direct phrases but missed paraphrased or indirect crisis language — this was the most important finding from our human evaluation. We also found it difficult to decide how many crisis/medical questions to include in testing, since these are rare but high-stakes cases; we made sure to test at least one question from every risk category rather than relying on random sampling.

## 10. Contribution to Final Paper

Our data and findings support the final paper's main claim that safety-aware RAG improves relevance, helpfulness, and safety compared to a basic chatbot. Our discovery that keyword-based safety detection misses paraphrased crisis statements is a concrete limitation the final paper can discuss as a direction for improvement. Our corpus and benchmark questions on time management also contribute to the merged knowledge base the integration team will use to build the final RAG index.

## 11. Declaration

We confirm that:

- We did not include private real student stories.
- We did not include medical diagnosis or medication advice.
- We used safe, general, student-support content.
- We followed the assigned CSV templates and risk-label format.