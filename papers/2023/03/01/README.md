# Daily Research — 2023-03-01

**规范：** V3
**窗口：** 2023-02-28 ～ 2023-02-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:21:02+08:00

## 1. 结论

9 个当窗材料家族均通过日级独立复核；实取 1,221 个去重 DOI 只作为有界主题发现，不推原榜或实质修订覆盖。脉冲操作计数与实机效率、语句置信与校准、候选重排与省算都须分开。Books 2 项已有覆盖、7 项仅报告，无改书。LLaMA 已确认同核心较早公开，本日不重报；可重开边界见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方新闻 RSS 1,492 条按窗口裁得 0 | 已检查 | RSS 回填不是同期研究全目录 |
| SRC-ANTHROPIC | Research 定窗 CDX 空，近期 Availability 在 03-09 | 受阻 | 缺本窗研究目录或带日具名原发 |
| SRC-GOOGLE-AI | 定窗 Blog Atom 零条；Pubs 和旧 DeepMind Blog 精确 CDX 空，近邻查询外包报超时 | 受阻 | 缺同期 Pubs 与 DeepMind 资料 |
| SRC-META-AI | Newsroom 定窗空；[FAIR 02-28 05:57:31Z 实取首页](https://web.archive.org/web/20230228055731id_/https://research.facebook.com/publications/)十卡，标签落窗的 ArchRepair 已有 2021 确版；分页跳到 02-06，另定点识别 LLaMA 早稿 | 受阻 | 缺同窗后页或带日期具名正文，不从首页判零 |
| SRC-QWEN | 具名官方通义千问发布在 04-11 | 不适用 | 仅 Qwen 公开路线 |
| SRC-DEEPSEEK | 官网定窗 CDX 空 | 受阻 | 缺同期归档或具名原发，不视为零 |
| SRC-MOONSHOT | MoonshotAI 公开 org 创建于 03-28 | 不适用 | 仅 Kimi 具名公开路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除后重开 |
| SRC-ZAI | Research 同窗 CDX 空；GLM-130B 具名仓定窗查询实返空数组 | 受阻 | 仓切片不补同期 Research |
| SRC-BYTEDANCE-SEED | 现行 2023 英语四类终页回填 11/0/0/0；声明日期裁窗未见条目 | 已检查 | 仅当前回填摆列，不补同期原档及其他地区 |
| SRC-BAIDU-ERNIE | 官方 Blog 定窗 CDX 空；官方 develop 具名仓实返空数组 | 受阻 | 缺同窗技术原发或可定日目录 |
| SRC-XIAOMI-MIMO | 首代 MiMo 的公开披露在 2025 年 4 月 | 不适用 | 仅 MiMo 路线 |
| SRC-MINIMAX | 中文历史 Blog 定窗 CDX 请求未获响应 | 受阻 | 缺可读同期技术正文 |
| SRC-ARXIV | 同窗 CS 与 cs.CL 实页均为 Mon 27 Feb 旧批（CL 共 49 条）；DataCite 投影实读 650+571 条唯一 DOI，仅按主题和精确 v1 收窄 | 受阻 | 缺 Tue 28 Feb 原始 New/Cross/Replace；不从 DOI 否定非 v1 命中 |

查询、原件和实际停止点见[发现记录](../_sources/daily-20230301/DISCOVERY.md#检查范围和原件)。

## 3. 候选与判断

日期及代表性排除见[独立准入](../_sources/daily-20230301/ADMISSION_COORDINATOR.md)和[发现记录](../_sources/daily-20230301/DISCOVERY.md)。表中是北京日归属，不是提交或登记的精确时刻。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SpikeGPT](https://arxiv.org/html/2302.13939v1) | 2023-02-28 | 用脉冲激活和循环时序状态减少有效算子计数；2 + 2 + 1 = 5 | 标准完成 | 仅报告：特定事件计数与字符质量，未给可比硬件能效 |
| [Diffusion-BC](https://arxiv.org/html/2302.13335v1) | 2023-02-28 | 只在训练中用扩散示范分布正则补点监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通仿真上的训练目标与覆盖 |
| [Kosmos-1](https://arxiv.org/html/2302.14045v1) | 2023-02-28 | 交错图文进入同一因果生成协议；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 的共享边界](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示演进从专用特征到统一协议) |
| [The Grey Area: Uncertainty in Language Models](https://arxiv.org/html/2302.13439v1) | 2023-02-28 | 区分措辞干预、发出不确定性和经验正误；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 概率校准与放行分责](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Semantic Mechanical Search](https://arxiv.org/html/2302.12915v1) | 2023-02-28 | 普通遮挡仿真中分开语义提示、知觉与成功率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非结构化仿真对照，不给实机执行许可 |
| [Long Video Localization](https://arxiv.org/html/2302.13372v1) | 2023-02-28 | 粗窗导引重排细定位候选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限窗口与候选排序实验 |
| [Systematic Rectification](https://arxiv.org/html/2302.14003v1) | 2023-02-28 | 用防御性聚合对照区分输出属性得分与质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限受测指标，不提供实现、触发样例或通用防护结论 |
| [Private Diffusion](https://arxiv.org/html/2302.13861v1) | 2023-02-28 | 公开预训练与私有数据适配、采样后处理分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通 CIFAR-10 的设定和效用非通用隐私承诺 |
| [Behavior Tree](https://arxiv.org/html/2302.12927v1) | 2023-02-28 | 把同域示例下的文本计划变成显式树形结构后再检查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通离线结构评估，不复现设备或运行权限 |

## 4. 证据与知识整合

### [SpikeGPT](https://arxiv.org/html/2302.13939v1)

§3 的二值脉冲与循环时间状态改变表示和非零计算。表 1 是标明仍在训练的 Enwik8 结果；同列宽/深/序列长度 12/512/1024，45M SpikeGPT test 1.283 bpc、4.35×10⁹ SynOps，Transformer 1.137 bpc、9.6×10¹⁰；SynOps 仅计非零活动，两边活动精度也不同。没有同目标质量的墙钟/功耗比，不能把约 22× 操作计数视为实机倍率。

### [Diffusion-BC](https://arxiv.org/html/2302.13335v1)

§4 的 BC 仍对单个示范监督，额外扩散模型估计与示范状态-动作分布的相容，再影响策略训练；部署调用的是学到的策略，不将扩散逐步采样说明当部署必需。表 1 三种子，Maze BC 78.58±4.09% 到 86.86±3.32%，Walker return 7067.1±21.3 对 7047.8±58.1；没有全任务同向。另付示范数据、先验拟合和训练信号计算，仿真不签真实执行。

### [Kosmos-1](https://arxiv.org/html/2302.14045v1)

§2–3 将视觉编码的连续读出和文字放到共用输入序列，按因果语言目标训练，非把图像直接变成词元字典。表 7 OCR-free 的 Rendered SST-2 准确率 67.1 对 CLIP ViT-L/14 64.0，不能推出任意 OCR-free 理解。表 13 用相同文本数据和训练设置复作无 instruction tune 的 LLM，无示例均值 61.1 对 Kosmos 60.5，四示例方向反过来（61.8 对 62.2）。视觉编码、序列容量和额外数据均计费。Ch23 已承载联合训练可消费连续特征、共享不消除单模态取舍。

### [The Grey Area: Uncertainty in Language Models](https://arxiv.org/html/2302.13439v1)

§4 表 1 固定 QA 任务比较提示里的弱/强置信措辞，TriviaQA 平均熵 2.980/2.917；这种干预改变回答分布，不是测到模型真实信念。§5 表 2 通过上下文示范教模型自行发出或省略措辞，不确定表达有/无的正确率为 0.738/0.829，确定表达有/无为 0.799/0.789，后者不显著。分组结果不是概率映射，不能签校准或放行。Ch66 已明确经验标签、校准与决策分开。

### [Semantic Mechanical Search](https://arxiv.org/html/2302.12915v1)

§IV-C 把语义物品关联作为空间概率估计的一个信号，而不是观测真实遮挡物。§V 表 V 语义布置厨房，空间基线为 703/770 次成功、3.32 次平均动作，S4(PaLM) 为 710/770、2.42；表 IV 随机布局厨房改为 164/189 对 157/189，动作数 4.14 对 3.95，不能只看步骤数。只采普通仿真及感知边界，关联估计不真补摄像头盲区。

### [Long Video Localization](https://arxiv.org/html/2302.13372v1)

精确 v1 §3.1、§3.3 把已产生的细候选分数乘与其重叠最大的粗窗分数，再排序和 NMS。不能把作者的 filter 描述当已实测跳过细模型；消失的上游候选也不能由重排补回。表 2 视觉+音频导引的 zero-shot CLIP 验证 mR@1 为 5.2 对不导引 3.7，但仅音频为 3.2；表 3 query-agnostic 的 CLIP Mean Recallall 18.0→17.8。另付导引编码和对齐，不宣称省前向，不取视频。

### [Systematic Rectification](https://arxiv.org/html/2302.14003v1)

仅核 v1 §5 表 2 防御性聚合：在该 RTP 子集上 GPT-2 XL 原模型属性均值 39.4%，论文报的词表基线 27.2%；作者防御分支有 17.2% / PPL 17.6 和 9.2% / PPL 21.6 两档，显示质量折衷，测试期过滤行 13.1% 未提供同栏 PPL。该表汇总外部属性评估和另一个数据集的困惑度，不等事实真值、完整安全或部署净费；不采操作方式或输入例。

### [Private Diffusion](https://arxiv.org/html/2302.13861v1)

§3.2–3.3 的保障依赖 DP 训练和记账，已经按规定保护的发布模型上采样是后处理，不把预训练来源、私有超参搜索或重训纳入同一预算。仅取普通 CIFAR-10：表 1 的 (ε=10, δ=10⁻⁵) 配置是 80.4M 扩散、ImageNet32 预训练；另一路训练于合成数据的分类器报告 88.0，对所引既有 51.0，不等分类器初始化等条件全同，非合成 96.6 的隐私预算也不同。FID/下游准确率不是未受保护记录的隐私核验，更多样本仍付生成费。

### [Behavior Tree](https://arxiv.org/html/2302.12927v1)

只读抽象树形输出和普通装配文本评价。§3 把任务结构的分解和行为树表示分开，树合法不等任务可执行。表 6 的 ChatGPT 平均 RR（第二层子动作分布的树形结构比）在无示例/跨任务模板/更相近模板为 0.22/0.60/0.66，步骤数同时变化；表 7 的部件配合步骤只是代理。§4.5 罕见任务有失败，训练域支持与独立检查必需；无实物或安全执行结论。

[作者证据](../_sources/daily-20230301/EVIDENCE.md)保留各项确版范围。无 Books 写入。

## 5. 缺口与下一步

- 无内部待办。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏判断，只按所列条件重开。
- 外部隔离：需有 Tue 28 Feb 实际页头的 CS New/Cross/Replace 原榜或同期公告邮件，已经实取的 Mon 27 Feb 同窗旧页不补覆盖。FAIR 第二页实际回跳 02-06，只在取得本窗后页或具名带日原发时重开相应切片；其余机构按 §2 对应原目录或具名原发恢复，单仓空不替主站。Hunyuan 仅用户解除暂停后开启。
- [LLaMA arXiv v1](https://arxiv.org/pdf/2302.13971v1) 与当前沿原 Meta 路径取得的 27 页稿差异是 §2.4 的实现归因与 §5.2 评估措辞；未见新实验，Table 12 行相同，79.0−68.6 是 10.4 个百分点。早期官方页面足以证明较早核心披露，不证明当前 Meta PDF 等同历史 PDF，也不移动旧归属。只有不同的同期可定稿、实质数值更正或具名新增实验才重开；本项不供正面候选或 Books。

## 6. 复核

复核者：主线程协调者（非本日报作者）

结论：通过

[日级独立终审](../_sources/daily-20230301/FINAL_INDEPENDENT.md)核九项确版及 Books 处置，定点确认 LLaMA 较早同核心披露、旧榜不能补本窗和 FAIR 翻页限制，复用[独立准入与重要排除](../_sources/daily-20230301/ADMISSION_COORDINATOR.md)。无 Books 写后待办；V3 结构校验通过，不代语义终审。
