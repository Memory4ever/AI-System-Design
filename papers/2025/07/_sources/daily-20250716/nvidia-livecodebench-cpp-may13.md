---
license: cc-by-4.0
tags:
- code
- code generation
pretty_name: LiveCodeBench-CPP
size_categories:
- n<1K
---

# LiveCodeBench-CPP: An Extension of LiveCodeBench for Contamination Free Evaluation in C++

## Overview

**LiveCodeBench-CPP** includes 279 problems from the `release_v5` of LiveCodeBench, covering the period from October 2024 to January 2025. These problems are sourced from AtCoder (175 problems) and LeetCode (104 problems).

- **AtCoder Problems:** These require generated solutions to read inputs from standard input (`stdin`) and write outputs to standard output (`stdout`). For unit testing, the generated C++ solutions are compiled and executed using test cases provided via `stdin`.
- **LeetCode Problems:** These require solutions to be written using a predefined function signature provided in a starter code. For unit testing, the generated C++ solutions are compiled and the target function is invoked with input parameters directly, then the returned values are compared against the expected outputs.

To learn about LiveCodeBench, see details at https://huggingface.co/datasets/livecodebench/code_generation_lite.

This dataset is ready for commercial/non-commercial use.

## Data Distribution

The problems are sourced from https://huggingface.co/datasets/livecodebench/code_generation_lite.

| Source       | # Sample |
|:-------------|:---------|
| AtCoder      | 175      |
| LeetCode     | 104      |
| Total        | 279      |


## Data Fields
|Field|Type|Description|
|:---|:---|:---|
|question_title|string|A title for the programming question|
|question_content|string|The content of the programming question|
|platform|string|Indicates either AtCoder or LeetCode|
|question_id|string|A unique id for each question|
|contest_id|string|A unique id for the contest|
|contest_date|string|Contest date|
|starter_code|string|A starter code for the given question|
|difficulty|string|A label indicate difficulty (easy, medium, or hard)|
|public_test_cases|string|A JSON string for the public test cases|
|private_test_cases|string|A JSON string for the private test cases|
|meta_data|string|A dict object (either empty or include "func_name")|


## How to Use It

```python
from datasets import load_dataset
lcb_codegen = load_dataset("nvidia/LiveCodeBench-CPP")
```

## Dataset Quantification

- Record Count - 279 samples.
- Download Size - 1.8GB

## Dataset Owner(s)
NVIDIA Corporation

## Dataset Creation Date
April 2025 - May 2025


## Dataset Characterization

** Data Collection Method<br>
* [Hybrid: Automated, Synthetic] <br>

** Labeling Method<be>
* [Hybrid: Automated, Synthetic] <br>

## License/Terms of Use

GOVERNING TERMS: This dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0) available at https://creativecommons.org/licenses/by/4.0/legalcode.

**Data Developer:** NVIDIA

### Use Case: <br>
Developers training Large Language Models (LLMs) to specialize LLMs in code generation and code critique. <br>

### Release Date:  <br>
05/11/2025 <br>

## Data Version
1.0 (05/11/2025)

## Intended Usage

The LiveCodeBench-CPP Dataset is intended to be used by the community to continue to improve open models. The data may be freely used to evaluate models. **However, the user is responsible for checking if the dataset license is fit for the intended purpose**.

## Ethical Considerations:

NVIDIA believes Trustworthy AI is a shared responsibility and we have established policies and practices to enable development for a wide array of AI applications.  When downloaded or used in accordance with our terms of service, developers should work with their internal model team to ensure this model meets requirements for the relevant industry and use case and addresses unforeseen product misuse. 

Please report security vulnerabilities or NVIDIA AI Concerns [here](https://www.nvidia.com/en-us/support/submit-security-vulnerability/).


