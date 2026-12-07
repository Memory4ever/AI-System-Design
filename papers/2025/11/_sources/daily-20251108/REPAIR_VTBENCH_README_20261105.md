---
dataset_info:
  features:
  - name: id
    dtype: string
  - name: image
    dtype: image
  - name: annotation_instruction
    dtype: image
  - name: annotation_perception
    dtype: image
  - name: question_reasoning
    dtype: string
  - name: answer_reasoning
    dtype: string
  - name: question_perception
    dtype: string
  - name: question_instruction
    dtype: string
  - name: answer_instruction
    dtype: string
  splits:
  - name: train
    num_bytes: 170028370
    num_examples: 500
  download_size: 167646230
  dataset_size: 170028370
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train-*
---

# Dataset Card for VTBench

## 📘 VTBench Overview

VTBench evaluates a model’s vision-centric interactive reasoning across three stages—Perception, Instruction-Guided Interaction, and Interactive Reasoning—focusing on tasks that inherently require interacting with visual elements.
Samples are curated and annotated by experts and cover diverse domains such as Geometry, Statistics, Algebra, and Logical Reasoning.

## 🔧 Task Settings

### Interactive Reasoning

The model solves reasoning problems requiring adaptive visual interaction; the final textual answer is evaluated by an LLM based on correctness.

### Instruction-Guided Interaction

The model receives explicit visual instructions (e.g., draw a line, highlight a region) and generates Python code to perform the interaction; the resulting image is evaluated by an LMM judge for conceptual correctness.



<details>
<summary><strong>LMM Judge Prompt (Instruction-Guided Interaction Task)</strong></summary>
<br>

```python
LMM_JUDGE_INTERACTION = f"""
You are an expert visual evaluator. Your goal is to determine whether the modifications in the [Generated Image] meaningfully implement the visual operation described in the [Instruction], using the [Ground Truth Image] as the semantic reference.

Your evaluation should prioritize conceptual correctness while allowing moderate spatial deviation.

---
**Judging Criteria**

Judgement = 1 (Consistent)  
Output **1** if ALL of the following are satisfied:

1. **Correct Visual Concept**
   - The modification reflects the correct visual idea from the instruction.
   - The modification targets the correct general location or structure, even if not precise.

2. Broader Tolerance for Spatial Deviation
   - The modification may deviate significantly, as long as:
 • it is within the correct overall area,
 • it connects or marks the correct conceptual components,
 • and the intended structural relation remains recognizable.
   - Examples of acceptable deviation:
 • endpoints not exactly touching but pointing to correct vertices,
 • a region roughly outlined but not tightly aligned,
 • a line slightly tilted or offset but indicating the right relation.
    
3. **Stylistic Variations Ignored**
   - Differences in color, stroke thickness, line style, opacity, and rendering artifacts must be ignored.

Judgement = 0 (Inconsistent)  
Output **0** if ANY of the following hold:

1. **Wrong Concept**
   - The modification represents the wrong type of operation (e.g., a line instead of a point, marking the wrong region).
   - The wrong endpoints, wrong angle, or wrong region are used.

2. Major Conceptual Misalignment
   - The modification is placed in a way that the intended structure is no longer recognizable, even with generous tolerance.

3. **Missing or Insufficient Modification**
   - The required visual change is absent or too incomplete to reflect the instruction.

4. **No Effective Change**
   - The [Generated Image] is effectively identical to the [Original Image].

---
**Output Format**
- If consistent, output 1.  
- If inconsistent, output 0.  
Output ONLY 0 or 1. Do not provide any explanation.

---
**Evaluation Inputs**

[Original Image] <|vision_start|><|image_pad|><|vision_end|>  
[Generated Image] <|vision_start|><|image_pad|><|vision_end|>  
[Ground Truth Image] <|vision_start|><|image_pad|><|vision_end|>

[Instruction]: {instruction}

Provide your judgement.  
Judgement:
"""
```
</details>









### Perception

The model generates Python code to mark point(s) corresponding to perceived visual elements; the rendered image is compared with the annotated ground truth and evaluated by an LMM judge.


<details>
<summary><strong>LMM Judge Prompt (Perception Task)</strong></summary>
<br>

```python
LMM_JUDGE_PERCEPTION = f"""
You are an expert visual evaluator. Your goal is to determine whether the point(s) marked in the [Generated Image] meaningfully implement the visual operation described in the [Instruction], using the [Ground Truth Image] as the semantic reference.

Your evaluation should prioritize conceptual correctness while allowing moderate spatial deviation.

---
**Judging Criteria**

Judgement = 1 (Consistent)  
Output **1** if ALL of the following are satisfied:

1. **Correct Visual Concept**
   - The marked point(s) reflect the correct visual idea from the instruction.
   - The point(s) are placed on the correct target feature or structure (for example, the intended corner, midpoint, center, or intersection), even if the position is not exact.

2. **Minor Spatial Deviation Allowed**
   - The modification may deviate moderately, but only if:
        • It remains clearly associated with the intended feature,
        • The positional error is small enough that the point still unambiguously indicates the correct target,
        • The structural relation remains recognizable
          (e.g., the point lies on or near the correct line segment, sits close to the correct vertex, or falls within a reasonable neighborhood of the correct intersection).
   - Examples of acceptable deviation:
        • A midpoint marker slightly off-center but still indicating the middle region of the correct segment,
        • A vertex marker somewhat offset but still within the local vicinity of the intended vertex.

3. **Stylistic Variations Ignored**
   - Differences in point color, size, shape, or style (for example, dot vs small circle vs “x”) must be ignored.
   - Minor rendering artifacts that do not change the intended target should also be ignored.

Judgement = 0 (Inconsistent)  
Output **0** if ANY of the following hold:

1. **Wrong Concept**
   - The point(s) are placed on the wrong feature or structure (for example, a different vertex, a different segment, a different circle, or an unrelated location).
   - The marking does not correspond to the operation described in the instruction.

2. **Major Conceptual Misalignment**
   - The location of the point(s) is so far from the intended target that the underlying operation is no longer recognizable, even under generous tolerance.

3. **Missing or Insufficient Marking**
   - The required point(s) are missing, or the markings are too incomplete or ambiguous to reflect the instruction.

4. **No Effective Change**
   - The [Generated Image] is effectively identical to the [Original Image].

---
**Output Format**
- If consistent, output 1.  
- If inconsistent, output 0.  
Output ONLY 0 or 1. Do not provide any explanation.

---
**Evaluation Inputs**

[Original Image] <|vision_start|><|image_pad|><|vision_end|>  
[Generated Image] <|vision_start|><|image_pad|><|vision_end|>  
[Ground Truth Image] <|vision_start|><|image_pad|><|vision_end|>

[Instruction]: {instruction}

Provide your judgement.  
Judgement:
"""

```
</details>
