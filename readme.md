<div align="center">

---

## Project map

> **Weeks 01–02** live here. **From Week 03**, each project gets its own repository.
> Each project below includes its technology stack and deliverables.

| Weeks | Project                                                    | Status      |
| :----: | :--------------------------------------------------------- | :---------- |
|   01   | [Product Recommendation Engine][recommendation]            | 🟢 Complete |
|   02   | [Retail Customer Segmentation][segmentation]               | 🟢 Complete |
| 03–06 | [Retention Risk Service](#retention-risk-service)           | 🟣 Next up  |
| 07–11 | [Support Knowledge Assistant](#support-knowledge-assistant) | ⚪ Planned  |
| 12–17 | [IT Service Desk Agent](#it-service-desk-agent)             | ⚪ Planned  |
|   18   | [Portfolio handoff](#portfolio-handoff)                     | ⚪ Planned  |

## ✅ Completed here

|                    | **01 · Recommendations**             | **02 · Segmentation**         |
| :----------------- | :------------------------------------------ | :----------------------------------- |
| **Question** | Which products make good substitutes?       | Which customers shop alike?          |
| **Built**    | Top-k product ranking                       | Customer profiles from order history |
| **Methods**  | Cosine similarity, scaling, feature weights | RFM, K-Means, PCA                    |
| **Checked**  | Similarity vs. popularity                   | Cluster sizes and spending patterns  |
| **Explore**  | [Open notebook ↗][recommendation]          | [Open notebook ↗][segmentation]     |

**Shared tools** &nbsp; `Python` `NumPy` `pandas` `SQLite` `Jupyter`
**Clustering & visualization** &nbsp; `scikit-learn` `Matplotlib`

---

## Retention Risk Service

![Machine learning](https://img.shields.io/badge/03–06-Machine_learning-0F766E?style=flat-square&labelColor=172554) &nbsp; `retention-risk-service`

> **The team can call 20% of customers. Who should it contact first?**

**Planned stack** &nbsp; `Python` `pandas` `scikit-learn` `MLflow` `FastAPI` `Pydantic` `PostgreSQL` `Streamlit` `pytest` `Docker` `GitHub Actions`

<details open>
<summary><strong>Weeks 03–06 · From churn data to a deployed service</strong></summary>

|     Week     | Deliverable                 | Engineering focus                                                          |
| :----------: | :-------------------------- | :------------------------------------------------------------------------- |
| **03** | Churn baseline & call list  | Leakage, stratified splits, logistic regression, gradients, decision trees |
| **04** | Model pipeline & model card | Feature engineering, random forests, cross-validation, MLflow              |
| **05** | Prediction API & logs       | Request validation, SQL, API contracts, testing                            |
| **06** | Live dashboard & monitoring | Docker Compose, CI, deployment, drift detection                            |

**Release evidence**

- [ ] Precision and recall at the 20% contact limit
- [ ] Baseline comparison and error analysis
- [ ] Sample prediction request and deployment guide

</details>

## Support Knowledge Assistant

![Retrieval](https://img.shields.io/badge/07–11-Retrieval_%26_LLMs-2563EB?style=flat-square&labelColor=172554) &nbsp; `support-knowledge-assistant`

> **A customer asks about returns. Can the assistant tell when a warranty page is the wrong evidence?**

**Planned stack** &nbsp; `Python` `LangChain` `Ollama` `Sentence Transformers` `BM25` `pgvector` `FastAPI` `DeepEval` `LangSmith` `Guardrails AI` `Presidio` `Streamlit`

<details>
<summary><strong>Weeks 07–11 · From technical manuals to cited answers</strong></summary>

|     Week     | Deliverable                     | Engineering focus                                            |
| :----------: | :------------------------------ | :----------------------------------------------------------- |
| **07** | Hosted and local model adapter  | Tokens, self-attention, structured output, async requests    |
| **08** | Document index & search API     | Chunking, embeddings, keyword search, rank fusion            |
| **09** | Answers with citations          | RAG, reranking, context selection, caching, abstention       |
| **10** | 24 evaluation cases, 8 held out | Retrieval metrics, human review, LLM judges, tracing         |
| **11** | Deployed assistant              | Prompt injection defenses, privacy, access control, failover |

**Release evidence**

- [ ] Keyword vs. vector vs. hybrid search results
- [ ] Cited answer and an example of insufficient evidence
- [ ] Held-out scores, latency and cost per answer

</details>

## IT Service Desk Agent

![Agents](https://img.shields.io/badge/12–17-Agent_workflows-7C3AED?style=flat-square&labelColor=172554) &nbsp; `it-service-desk-agent`

> **“Is my ticket closed?”** needs a lookup. **“Please close my ticket”** needs approval.

**Planned stack** &nbsp; `Python` `LangGraph` `MCP` `FastAPI` `PostgreSQL` `LangSmith` `scikit-learn` `PyTorch` `Transformers` `PEFT` `Docker`

<details>
<summary><strong>Weeks 12–17 · From ticket lookup to approved actions</strong></summary>

|     Week     | Deliverable                           | Engineering focus                                                     |
| :----------: | :------------------------------------ | :-------------------------------------------------------------------- |
| **12** | Ticket lookup & update proposals      | Tool calling, routing, argument checks, execution limits              |
| **13** | Resumable approval workflow           | LangGraph state, checkpoints, transactions, safe retries              |
| **14** | MCP client & server                   | Tool discovery, permissions, knowledge API integration                |
| **15** | 18 agent scenarios, 6 held out        | Tool accuracy, authorization tests, tracing, cost control             |
| **16** | Review dashboard & live agent         | Job APIs, integration tests, containers, rollback                     |
| **17** | Routing model on 90 synthetic tickets | TF-IDF, neural networks, backpropagation, LoRA, confidence thresholds |

**Release evidence**

- [ ] Policy lookup through the Support Knowledge Assistant
- [ ] Approval, rejection and restart recovery traces
- [ ] Duplicate-write tests and classifier macro-F1 comparison

</details>

---

## Portfolio handoff

**Week 18** &nbsp; / &nbsp; Three repositories, one release checklist

- [ ] Reproduce each project in a clean environment
- [ ] Trace one prediction, one cited answer and one approved ticket update
- [ ] Demonstrate failure recovery for each service
- [ ] Publish architecture diagrams, measured results, limitations and tagged releases

<div align="center">

[recommendation]: https://github.com/hassan-635/AI-Projects-Beginner-level-skills-To-Advanced/blob/45b6c1c7f182087545c1135ba2486fbb0016c5e4/Applied_Linear_Algebra/Product%20Recommendation%20Engine/recommendation.ipynb
[segmentation]: https://github.com/hassan-635/AI-Projects-Beginner-level-skills-To-Advanced/blob/main/3_Unsupervised_Learning/week_project/Retail_Segmentation_Handoff.ipynb
