# 2611.18053v1 — confidence weighting in scale-wise VAR

InfiHall-Bench: A Benchmark for Hallucination Evaluation in Autoregressive Text-to-Image Generation；exact https://arxiv.org/html/2611.18053v1 / RAW_html_18053.gz，Mon16资格既有。2+1+2=5：uniform visualtoken loss可能由易预测token主导→同数据/LoRA/replay的per-scale confidence软mask重分训练权重，有三配置有限增量→训练选择与多尺度loss分母应分开，不能把低confidence认证语义错误。不是因新benchmark/微排行单独准入。

实际题摘、完整InfiHallBench构造/Method/Experiments/T3及全部Appendix文字Construction/Evaluation/Train/AdditionalResults说明；未读图像像素/代码、未复现。贡献采用有限训练接口而非411新prompt排行本身。配对image训练目标来源/清洁图像质量制备未在所读原文完整说明，不能补成可运行重训配方。

411prompts平均4.05skill，多skill不互斥，scene/action各全411；与单技能benchmark人口难度不同，不用模型排名差证明跨skill交互因果。Qwen3.7Plus0–10代理，无独立human/另judge校准/CI/seed；总体score不是allconstraints-pass率。模板质量人工检查非所有generatedimage人核，不授真实幻觉rate。未见控制组合复杂度/等长度同内容反事实，不采“scale-wise persistence”普遍不可修复，仅Fig3选例/作者观察，无全量受控翻转统计。

Method confidence是teacherforced target-bit概率均值，meanbitprob不同jointtokenprob；低confidence可因纹理/位置而非语义错误，highconfidence亦可错。softweight依θ但未说明detach/梯度流，Eq5 per-scale按retainedweight归一不保证参数梯度或optimizer位移等同uniform；正文“only relative contribution/gradient comparable”不是严格证明。TrainingDetails另说retainedtoken unitmean及β2，而Eq4未用β，保表达未闭不自行补算法。Replay每step一cleanexample、frozenbase→current KL另费，constantλ不能认证原能力不损。

Infihalltrain明确同数据/adapter/optimization/replay，仅uniformtokenweight对照，支持bundlemask+scaleallocation的有限收益，不足单独归低confidence语义定位。8Bbase65.77→uniform66.35→CMHM67.49，关键增量1.14不是全部1.72；2B/8B512增量.83/.97，无CI不称显著。Part/attribute/scene多个CMHM不及uniform；最强8BPart72.04还低base76.55，Scene95.94低96.08。不能说无退步或所有skill提升。FLUX67.08vs67.49 .41无uncertainty非已证明更强。

两RTXPRO6000Blackwell96GB但每run用单卡，不写双卡并行加速；未披LoRArank/完整步数/lr/训练样本数量/precision/全部训练费/独立数据泄漏检查，本文必要受限描述可结束，不虚构配置。Appendix称更多ablation却实际末尾只Fig4–9选例说明，无定量独立mask/scale/replay消融表，不能读成已验证。训练prompt与bench同LLM pipeline，需要独立split事实但目前未明，不授泛化净收益/heldout严证。

拟Only：保confidence-vsemanticerror/per-scale分母与受控uniform有限对照，不把缺层训练recipe写Books或作通用allscale目标。若补齐配对数据身份、detach/β/归一实式与独立消融及校准、可定点重开采用，不为找贡献全文追代码/新版本。无Books写，非现书已涵全部本实验。
