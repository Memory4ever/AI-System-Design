# 2023-12-13 Daily：Vista、LLM360 与 VerilogEval 独立证据

非作者：Goodall。来源窗为 BJT 2023-12-12（UTC `[2023-12-11 16:00, 2023-12-12 16:00)`）。只复核以下三条，未签 §6；R1125 的撤回与 Books 影响另行独核，撤回版不作正面证据。

## Vista-LLaMA：恢复原件，但本窗不计新贡献

- [12-12 03Z GH Archive](https://data.gharchive.org/2023-12-12-3.json.gz) 实取 `JINXXIAN/Vista-LLaMA` 的公共 `PushEvent` `34090829153`：`2023-12-12T03:16:45Z`（BJT 11:16:45），`refs/heads/master`，head `9fefe7a7dc7e093633291eee0a2e88f12b199db3`。[确切 HTML](https://raw.githubusercontent.com/JINXXIAN/Vista-LLaMA/9fefe7a7dc7e093633291eee0a2e88f12b199db3/index.html) 17,950 字节，SHA-256 `93590a63763796c1ddb5fa1e433eee306514920d4b938cea622901f69fbb401f`。实际和 `before=b345141dc1e6a28b77ae532aea04178d5cb55004` 的 HTML 比较，本次提交只将标题的 Teller 改为 Narrator。
- **窗口外正面先例。** 独立实取 [12-08 15Z GH Archive](https://data.gharchive.org/2023-12-08-15.json.gz)，查到同一 repo、同一分支的公共 `PushEvent` `34018187802`，`2023-12-08T15:31:35Z`（BJT 12-08 23:31:35），head `4063d438e314e883ed2cb2f4eeb7f7f9a8ef5ab9`。[对应早期 HTML](https://raw.githubusercontent.com/JINXXIAN/Vista-LLaMA/4063d438e314e883ed2cb2f4eeb7f7f9a8ef5ab9/index.html) SHA-256 `96d5a1c11478f8f5f990e62976254144fc74db67b7082f3ba2142c7492e5b8bd`。早版到本窗版的整页文本 diff 只有标题一词、20→30px 间距及 75%→65% 宽度；两项技术说明和整张表完全一样。该时钟确认开源仓库中的项目页原件至迟已公开，不主张同一时刻 GitHub Pages 首次部署，也不把 Git 作者时间当公开时钟。
- 两份项目页都说明：视频与文本 token 间的注意力分数不加相对位置旋转，文本之间仍用 RoPE；因果掩码保留。逐帧 projector 用前帧辅助映射当前帧，训练的是 projector，视觉编码器和 LLM 冻结。同表 NExT-QA `Accuracy` 为 Vista 60.7、Video ChatGPT 54.6、MovieChat 49.9，另有 Video Chat 56.2；`MSVD-QA` 是另一列。48.3 对 51.5 是第四组 **ActivityNet-QA Accuracy**（Vista 对 MovieChat），其对应 `Score` 反而 3.3 对 3.1；两种口径不能混用。整页表不隔离单一模块，也不证实无限窗口或端到端成本。[12-15 的 arXiv v1](https://arxiv.org/abs/2312.08870v1) 日期及后来独有的确版证据维持原边界，不能借到项目页。
- 终处分：本窗查到确实原件，不再列「项目页不可得」；Seed 标签及当日推送只是同族重复，**不评分、不入 §3/4、不写 Books，也不向窗外自动派发或移动候选**。Seed 目录其他缺实体照原条件隔离。

## LLM360 v1：Amber 故障差额通过，标准 6，仅报告
+- 右缘[原榜](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new#item608) 实页 New N608。只采 [v1 §4.1.5](https://arxiv.org/html/2312.06550v1#S4.SS1.SSS5) 和 [§5](https://arxiv.org/html/2312.06550v1#S5)：Amber 360 个训练块中有四块遇到 NaN，跳过后将这些块移到训练末段仍遇到 NaN；最终用最初四块的内容完成学习率日程。不是四次独立复验，也不是数据质量单因素消融。此跑未能保存 optimizer state、每次续跑重置 AdamW；早期实际 FP32 权重被以 BF16 checkpoint 保存，后续改正。§4.1.5 的实跑限定优先于 Table 1 和结论对项目制品的概括，不能推广到 CrystalCoder 或后来版本。
- 移块对照降低「原时段独自决定失稳」的可信度，不排除精度、数据、随机状态或优化器等混杂。项目[博客](https://www.llm360.ai/news/introducing-llm360-fully-transparent-open-source-llms.html)已描述权重和数据序列，不含以上故障对照；现存站点 PDF 与 v1 大部相同不证明当时同版早公开。日报把「早有」明确为「博客已描述」即可，不靠日期标签断定精确先后；仅再遇具名带公开时钟的同一早期故障原件才重开。
- 2+2+2=6，按本窗确版论文的训练诊断差额，仅报告。[Ch35](../../../../../books/part-04-training-system/35-checkpoint.md) 已覆盖权重加载与精确续跑的区别、优化器/RNG/数据状态及精度，不需要新 Books 段。

## R986 VerilogEval：确版勘误通过，仅报告

- 独立定位[右缘原榜](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new#item986) R986，原作者注确指 Table II 的 GPT-4 数值有误。[v1 Table II，PDF 第 6 页](https://arxiv.org/pdf/2309.07544v1#page=6) 对 [v2 Table II 与脚注](https://arxiv.org/html/2309.07544v2)：machine pass@1/5/10 为 `47.9/67.8/72.9 → 60.0/70.6/73.5`，human 为 `27.0/45.8/52.0 → 43.5/55.8/58.9`，列方向和两组分母无串行。GPT-3.5 与 `verilog-sft` 的各六格不变；v2 相应把近持平陈述收窄至 GPT-3.5。不反过来宣称 GPT-4 六格都优于 SFT（machine pass@10 为 73.5 对 73.7）。
- 两版 §III-B 都标 0613 API/默认 4K，每题采 20 个候选用于 pass@k；是固定两组描述和 testbench 下的修正，不是 API 升级、训练或协议改善。仅报告、不再评分；[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已有版本与 harness 分账，不写 Books。
