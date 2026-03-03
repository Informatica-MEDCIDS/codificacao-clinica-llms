# Clinical Coding using LLMs

Automatic Clinical Coding with Large Language Models using\
**Parallel Exploration** and **Probabilistic Tree Pruning** over ICD-10

------------------------------------------------------------------------

## 📌 Overview

Clinical coding consists of assigning standardized diagnostic codes
(e.g., ICD-10) to unstructured clinical narratives. This process is
essential for hospital management, epidemiological studies,
interoperability, and healthcare analytics.

The **ICD-10 ontology** is hierarchical and can be naturally represented
as a tree structure:

-   Top-level nodes represent broad disease categories.
-   Deeper nodes represent increasingly specific diagnoses.

Searching this space efficiently is challenging due to:

-   the large number of possible codes,
-   ambiguity in clinical language,
-   and the combinatorial explosion caused by exhaustive traversal.

This repository proposes a **search-oriented framework powered by Large
Language Models (LLMs)** that treats ICD-10 assignment as a **guided
exploration problem over a hierarchical tree**, rather than a flat
classification task.

------------------------------------------------------------------------

## 🎯 Main Contributions

This project introduces two main contributions for scalable and
efficient clinical coding.

------------------------------------------------------------------------

### 1️⃣ Parallel Exploration of Independent ICD-10 Branches

The ICD-10 hierarchy is composed of branches that are **structurally
independent**. Once a node is selected, each child represents an
independent diagnostic hypothesis.

Traditional approaches explore these branches sequentially, creating
unnecessary computational bottlenecks.

#### Key Idea

This project exploits branch independence by enabling **parallel
exploration of ICD-10 paths**.

Instead of sequential traversal:

    Root → Branch A → Branch B → Branch C

the system performs:

               Root
            /    |    \
          A ||   B ||   C
       (parallel exploration)

#### Advantages

-   Reduced search latency
-   Better use of multi-core or distributed environments
-   Increased hypothesis coverage
-   Natural compatibility with multi-query LLM inference

Because ICD branches do not share dependencies, parallelism accelerates
exploration without affecting semantic correctness.

------------------------------------------------------------------------

### 2️⃣ Probabilistic Pruning to Avoid Exhaustive Search

Exhaustive traversal of the ICD-10 tree is computationally infeasible.
However, aggressive deterministic pruning introduces a critical risk:

> Rejecting a high-level node prevents visiting all valid descendant
> diagnoses.

To address this trade-off, this work introduces a **depth-aware
probabilistic pruning strategy**.

------------------------------------------------------------------------

#### Core Insight

Different hierarchy levels carry different semantic information:

  Tree Level     Semantic Nature          Decision Confidence
  -------------- ------------------------ ---------------------
  Near Root      Very generic             Low confidence
  Intermediate   Moderately informative   Medium confidence
  Leaf Nodes     Highly specific          High confidence

------------------------------------------------------------------------

#### Probabilistic Rejection Model

Instead of deterministically discarding nodes, the system estimates:

    P(reject | node, depth, clinical context)

The probability of rejecting a node depends on:

-   node depth in the hierarchy,
-   semantic specificity,
-   LLM confidence,
-   agreement with clinical evidence.

------------------------------------------------------------------------

#### Exploration Strategy

**Top-level nodes** - Highly generic - Provide limited discriminative
information\
- → Low rejection probability\
- → Flexible exploration

Rejecting early nodes risks eliminating entire correct diagnostic
subtrees.

------------------------------------------------------------------------

**Bottom-level nodes** - Highly specific - Contain stronger semantic
evidence\
- → Higher rejection probability allowed\
- → Efficient pruning becomes safe

At deeper levels, sufficient information exists to confidently discard
unlikely diagnoses.

------------------------------------------------------------------------

#### Expectation

This probabilistic mechanism enables:

-   Reduced computational cost
-   Controlled exploration breadth
-   Avoidance of catastrophic early pruning
-   Efficient approximation of exhaustive search

------------------------------------------------------------------------

## 🧠 Methodology

Pipeline overview:

1.  Clinical text input
2.  Candidate ICD-10 node selection
3.  Parallel branch expansion
4.  LLM-based semantic evaluation
5.  Depth-aware probabilistic pruning
6.  Iterative exploration
7.  Final ICD-10 code selection

------------------------------------------------------------------------

## ⚙️ Architecture

    Clinical Note
          │
          ▼
    LLM Semantic Evaluation
          │
          ▼
    ICD-10 Tree Navigator
          │
     ┌───────────────┐
     │ Parallel Paths│
     └───────────────┘
          │
    Probabilistic Pruning
          │
          ▼
    Selected ICD Codes

------------------------------------------------------------------------

## 🚀 Motivation

Most existing ICD coding systems approach the problem as:

-   multi-label classification, or
-   retrieval followed by ranking.

This project instead models clinical coding as:

> **Hierarchical decision-making under uncertainty**

leveraging ontology structure, probabilistic reasoning, and scalable
parallel computation.

------------------------------------------------------------------------

## 🧪 Research Goals

-   Reduce LLM inference cost during ICD assignment
-   Improve recall of rare and deep ICD codes
-   Prevent early hierarchical misclassification
-   Enable scalable automatic clinical coding systems

------------------------------------------------------------------------

## 📂 Repository Structure

    codificacao-clinica-llms/
    │
    ├── data/                # Clinical or synthetic datasets
    ├── icd_tree/            # ICD-10 hierarchy representation
    ├── search/              # Tree exploration algorithms
    ├── pruning/             # Probabilistic pruning logic
    ├── parallel/            # Parallel execution utilities
    ├── llm/                 # LLM interaction layer
    ├── experiments/         # Evaluation scripts
    └── notebooks/           # Analysis and experimentation

------------------------------------------------------------------------

## 🔬 Future Work

-   Learning pruning probabilities directly from data
-   Reinforcement learning for adaptive exploration
-   Multi-agent cooperative traversal
-   Cost-aware LLM inference optimization
-   Clinical validation studies

------------------------------------------------------------------------

## 👥 Authors & Affiliation

Developed within:

**MEDCIDS --- Faculdade de Medicina da Universidade do Porto**\
Medical Informatics & Clinical Decision Support Research
