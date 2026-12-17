# 2023-12-21 Daily：Instruction Curation、VistaLLM、FLAP 独立评估

主对话，非报告作者。仅核 2023-12-20 BJT 的 [三条待执行](SCREENING.md#小批送审与有证处置)及相应 v1；当前不改其他候选日期，不代来源和整日报道。

- **#22 Instruction Curation，准入 `2+2+2=6`，仅报告。** [§4.4/T3–4](https://arxiv.org/html/2312.11508v1#S4.SS4)在先扩再压时把多样性选择和质量选择做不同环节；Code T3 四阶段 `20k→60k→12k→10k`、HumanEval `.4091→.5342→.5412→.5503` 和 NLU T4 `25k→100k→20k→15k` 的任务/底座不混写。另有同大小随机样本对照，只支持受测选择的作用，不将阶段变化中的来源、长度和训练曝光全归某个筛选器。数据扩展、筛选和后续微调都付费；现 Ch27/29 已分数据质量与训练预算，不新增固定准备顺序。
- **#408 VistaLLM，准入 `2+2+2=6`，仅报告。** [§3](https://arxiv.org/html/2312.12423v1#S3)的指令引导视觉 tokenizer 是输入预算，轮廓采样是输出几何表达；[§5.4/T9、Fig.4](https://arxiv.org/html/2312.12423v1#S5.SS4)无 tokenizer 的 iCoSeg `.J=89.7` vs 全法 `95.1`，无 tokenizer pretraining `94.8` 是独立反侧；同 32 点原标注重建的 mIoU 上限 97.26 vs 94.70，不能写成已经部署模型预测。训练集引入多个任务、总体任务和 GPT-4V 反侧不作单变量贡献。保有限视觉输入/输出边界，Ch23 不重复机制段。
- **#248 FLAP，准入当窗评估事件，`2+2+2=6`，仅报告。** 原 `2023-12-19 11:38:44Z` 的公共推送早于本窗，重取[确版 README](https://raw.githubusercontent.com/CASIA-LMC-Lab/FLAP/8a3dc8e1388dd14eac4ab3c651939cb3cdf07679/README.md)与[树](https://api.github.com/repos/CASIA-LMC-Lab/FLAP/git/trees/8a3dc8e1388dd14eac4ab3c651939cb3cdf07679?recursive=1)：WIFV 和裁剪方案已披露，实际只有四文件，未见同期评测表或脚本，不能称机制/代码首发。当窗 [v1 T4](https://arxiv.org/html/2312.11983v1#S4.T4)给 LLaMA-7B A100-40G 原 25.84、20% 档 33.90、50% 档 42.88 token/s，对应约 31%/66%； §Inference Speed 正文把两档对调，不采。T1 WikiText2 PPL 12.62→14.62/31.80，T2 七项均值 63.25→62.08/50.37，有明显质量反侧；不把跨表条件拼同 SLO、固定精度或同生产负载，不从无重训推无校准或万能裁剪。不重计旧原型，Ch52 不扩。

本回执已覆盖这三项拟纳入的核心方法、比较与判断；作者并入再核整日报及代表排除。
