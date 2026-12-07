---
license: odc-by
task_categories:
- question-answering
language:
- en
tags:
- LiveRAG
- DataMorgana
pretty_name: LiveRAG'2025 Benchmark
size_categories:
- n<1K
---

## Description

The document describes the **[LiveRAG benchmark](https://huggingface.co/datasets/LiveRAG/Benchmark/resolve/main/LiveRAG_banchmark_20250910.parquet)**.

For more details regarding Q&A generation see [1,2].

The LiveRAG benchmark includes **895 questions**:
- 500 questions from Session 1, 500 questions from Session 2, with 105 shared questions from both Sessions  
- A total of 895 unique questions

---

## Benchmark Fields

| **Field name**           | **Description**                                                                                     | **Type**                             | **Remarks**                                         |
|--------------------------|-----------------------------------------------------------------------------------------------------|--------------------------------------|-----------------------------------------------------|
| `Index`                  | Benchmark index                                                                                     | int64 [0,1,...,894]                  |                                                     |
| `Question`               | DataMorgana question                                                                                | String                               |                                                     |
| `Answer`                 | DataMorgana ground truth answer                                                                     | String                               |                                                     |
| `Supporting_Documents`   | A list of supporting FineWeb-10BT documents (1 for single doc Q&A, or 2 for double doc Q&A)         | List of comma separated JSON objects `document_json` | See `document_json` schema and example below        |
| `Answer_Claims`          | A list of claims extracted from the answer for categories: direct, useful, and useless              | JSON object `claims_json`            | See `claims_json` schema and example below          |
| `Session`                | The session in which the question appeared                                                          | String [`"First"`, `"Second"`, `"Both"`] | |
| `DataMorgana_Config`     | A JSON with question and user categorizations and categories                                        | JSON object `categorizations_json`               | See `categorizations_json` schema and example below |
| `ACS`                    | Average Correctness Score (ACS): The average Correctness score across teams; a lower ACS indicates a more difficult question and vice versa              | float64 [-1:2]                          | Based on teams’ avg Correctness (see Sec. 4 in [1]) |
| `ACS_std`                | ACS Std: ACS standard deviation (STD)                                          | float64 [0:1.5]                          |
| `IRT-diff`               | The IRT model difficulty parameter   | float64 [-6.0:6.0] |
| `IRT-disc`                | The IRT-2PL model discriminability parameter | floar64 [-0.6:1.4] | 

---

## References

[1] D. Carmel, S. Filice, G. Horowitz, Y. Maarek, O. Somekh, R. Tavory, M. Ghissassi, E. Liberty, R. Miara, "[SIGIR 2025 - LiveRAG Challenge Report](https://arxiv.org/abs/2507.04942)", arXiv, 2025

[2] D. Carmel, S. Filice, G. Horowitz, Y. Maarek, A. Shtoff, O. Somekh, R. Tavor, "[LiveRAG: A diverse Q&A dataset with varying difficulty level for RAG evaluation](https://arxiv.org/abs/2511.14531)", arXiv, 2025
---

## Appendix

### `document_json`

**Schema:**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Document",
  "type": "object",
  "properties": {
    "content": {
      "type": "string",
      "description": "The full text content of the document."
    },
    "doc_id": {
      "type": "string",
      "description": "The unique identifier of the document, typically a URN or UUID."
    }
  },
  "required": ["content", "doc_id"],
  "additionalProperties": false
}
```

**Example:**
```json
{
  "content": "this is the document content",
  "doc_id": "<urn:uuid:b5d19fcb-1711-4f9f-82cf-f81403382444>"
}
```

---

### `claims_json`

**Schema:**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "AnswerClaims",
  "type": "object",
  "properties": {
    "direct": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Direct statements answering the question"
    },
    "useful": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Statements that provide useful context or supporting information"
    },
    "useless": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Statements that are not useful for answering the question"
    }
  },
  "required": ["direct", "useful", "useless"],
  "additionalProperties": false
}
```

**Example:**
```json
{
  "direct": ["direct claim"],
  "useful": ["useful claim 1", "useful claim 2"],
  "useless": []
}
```

---

### `categorizations_json`

**Schema:**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "DataMorganaCategorizations",
  "type": "object",
  "properties": {
    "answer-control-categorization": {
      "type": "string",
      "description": "Describes how controlled or concise the answer is"
    },
    "answer-type-categorization": {
      "type": "string",
      "description": "Type of answer, such as yes/no or explanatory"
    },
    "formulation-categorization": {
      "type": "string",
      "description": "Describes the linguistic formulation of the answer"
    },
    "linguistic-correctness-categorization": {
      "type": "string",
      "description": "Grammatical and syntactic correctness"
    },
    "linguistic-variation-categorization": {
      "type": "string",
      "description": "Closeness or distance from the supporting documents"
    },
    "politeness-categorization": {
      "type": "string",
      "description": "Politeness level of the answer"
    },
    "premise-categorization": {
      "type": "string",
      "description": "Whether the answer assumes a premise or not"
    },
    "user-categorization": {
      "type": "string",
      "description": "Categorization of the user (e.g., expert, novice)"
    }
  },
  "required": [
    "answer-control-categorization",
    "answer-type-categorization",
    "formulation-categorization",
    "linguistic-correctness-categorization",
    "linguistic-variation-categorization",
    "politeness-categorization",
    "premise-categorization",
    "user-categorization"
  ],
  "additionalProperties": false
}
```

**Example:**
```json
{
  "answer-control-categorization": "concise-answer",
  "answer-type-categorization": "yes/no",
  "formulation-categorization": "verbose and natural",
  "linguistic-correctness-categorization": "correct",
  "linguistic-variation-categorization": "distant from documents",
  "politeness-categorization": "neutral",
  "premise-categorization": "without premise",
  "user-categorization": "novice"
}
```