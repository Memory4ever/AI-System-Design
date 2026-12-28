# 2023-01-19｜arXiv 选材

[官方 CS 公告快照](https://web.archive.org/web/20230119103247id_/https://arxiv.org/list/cs/new)，按公告标题日期，不以抓取时间、提交日归档。执行时间见[日报](../../20/README.md)。

在 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类和交叉分类中，按 ID 合并，以题名、所附摘要和 comments 查 language model、GPT、BERT、prompt、in-context、Transformer、attention、MoE、pretrain/fine-tune、optimizer、gradient descent、GPU、distributed training、parallel、accelerator、compiler、quantization、CLIP、vision-language、multimodal、text-to-image/video、diffusion、world model、withdraw、erratum、major revision 等表达，再浏览相关标题补新名。替稿按说明与当前原页查实质变化。宽表只查漏，下列为与判断有关的定点记录，非逐条关闭清单。

Thu, 19 Jan 23：新 188、交 33、替 120，1–341/341。11 个保留项见日报。另查 07236、07295、07492 的期刊先行记录，依次为 2023-01-18、2022-11-23、2023-01-17，均早于窗口，见[日报](../../20/README.md) §5。07492 v1 图 7–8 的分区持久日志与批次依赖放宽仅用于身份核对，不拿跨批次松序推断通用一致性。

机构：[Google 年度博文](https://blog.research.google/2023/01/google-research-2022-beyond-language.html) published 为 2023-01-18T11:01:00.028-08:00，落在北京时间 19 日。开篇明确回顾上年，语言视觉部分归纳 PaLI 的多语言多任务统一，生成段对比 [Imagen](https://arxiv.org/abs/2205.11487) 的文本编码与扩散、[Parti](https://arxiv.org/abs/2206.10789) 的离散自回归及音频分层表示，结尾讨论风险和后续方向，没有新增可核对照或安全协议。HC3 仓库列 1 月 11 日演示、18 日模型与数据，不当成本日论文正文。

题摘排除：07150 在探索时择优生成描述，未改变语言条件行动；07189 2021 机器人编程初探；07266 注意力中心与 BN 统计纠偏只核 CNN，未建立基础模型低比特校准的同一条件；07464 用整图辅助裁剪文字识别，未显示对普通多模态任务的保持；07486 异构存内编译未给基础模型算子或执行依赖；07502 既有文档分类侧支组合；07557 目标类样本生成未证明恢复具体训练实例，不能推出数据泄漏程度。题名排除如 07178 皮肤识别、07382 医学成像、07526 保险欺诈、07175 药物、07331 天文、07528 地球科学、07628 口令专用任务。

替换：2211.07533 因果估计权重定理及算法纠错，1912.02143 广义线性模型技术假设澄清，均无本项目相关采用链。2112.06126 量化综述、2206.14389 GAN 删数、2209.03299 图多模态、2301.00774 SparseGPT 无实质修订说明。06052、06267、07069 对照同家族前窗公告，项目网站或版本记录非再次首发。

## 题名与事件页

- [2301.07236](https://arxiv.org/abs/2301.07236) Effective End-to-End Vision Language Pretraining with Semantic Visual Loss
- [2301.07295](https://arxiv.org/abs/2301.07295) Adapting Multilingual Speech Representation Model for a New, Underresourced Language through Multilingual Fine-tuning and Continued Pretraining
- [2301.07492](https://arxiv.org/abs/2301.07492) Failure Tolerant Training with Persistent Memory Disaggregation over CXL
- [2301.07150](https://arxiv.org/abs/2301.07150) Embodied Agents for Efficient Exploration and Smart Scene Description
- [2301.07189](https://arxiv.org/abs/2301.07189) Multimodal Robot Programming by Demonstration: A Preliminary Exploration
- [2301.07266](https://arxiv.org/abs/2301.07266) ACQ: Improving Generative Data-free Quantization Via Attention Correction
- [2301.07464](https://arxiv.org/abs/2301.07464) CLIPTER: Looking at the Bigger Picture in Scene Text Recognition
- [2301.07486](https://arxiv.org/abs/2301.07486) CINM (Cinnamon): A Compilation Infrastructure for Heterogeneous Compute In-Memory and Compute Near-Memory Paradigms
- [2301.07502](https://arxiv.org/abs/2301.07502) Multimodal Side-Tuning for Document Classification
- [2301.07557](https://arxiv.org/abs/2301.07557) Targeted Image Reconstruction by Sampling Pre-trained Diffusion Model
- [2301.07178](https://arxiv.org/abs/2301.07178) Using Large Text-to-Image Models with Structured Prompts for Skin Disease Identification: A Case Study
- [2301.07382](https://arxiv.org/abs/2301.07382) ViT-AE++: Improving Vision Transformer Autoencoder for Self-supervised Medical Image Representations
- [2301.07526](https://arxiv.org/abs/2301.07526) AutoFraudNet: A Multimodal Network to Detect Fraud in the Auto Insurance Industry
- [2301.07175](https://arxiv.org/abs/2301.07175) Scaffold-Based Multi-Objective Drug Candidate Optimization
- [2301.07331](https://arxiv.org/abs/2301.07331) HLC2: a highly efficient cross-matching framework for large astronomical catalogues on heterogeneous computing environments
- [2301.07528](https://arxiv.org/abs/2301.07528) Quantum-inspired tensor network for Earth science
- [2301.07628](https://arxiv.org/abs/2301.07628) Universal Neural-Cracking-Machines: Self-Configurable Password Models from Auxiliary Data
- [2211.07533](https://arxiv.org/abs/2211.07533) Generalized Balancing Weights via Deep Neural Networks
- [2112.06126](https://arxiv.org/abs/2112.06126) Neural Network Quantization for Efficient Inference: A Survey
- [2206.14389](https://arxiv.org/abs/2206.14389) Data Redaction from Pre-trained GANs
- [2209.03299](https://arxiv.org/abs/2209.03299) Multimodal learning with graphs
- [2301.00774](https://arxiv.org/abs/2301.00774) SparseGPT: Massive Language Models Can Be Accurately Pruned in One-Shot
- [2301.06052](https://arxiv.org/abs/2301.06052) T2M-GPT: Generating Human Motion from Textual Descriptions with Discrete Representations
- [2301.06267](https://arxiv.org/abs/2301.06267) Multimodality Helps Unimodality: Cross-Modal Few-Shot Learning with Multimodal Models
- [2301.07069](https://arxiv.org/abs/2301.07069) Prompting Large Language Model for Machine Translation: A Case Study
