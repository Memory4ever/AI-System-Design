# 2024-07-05 Daily：发现与判定依据

- 运行：2026-12-03，北京时间；目标为 2024-07-04 一个完整北京时间自然日。独立历史 Daily，不用 Weekly 的候选或旧摘要反向填日。
- 截面：[Internet Archive 原始 arXiv 列表](https://web.archive.org/web/20240704015357id_/https://arxiv.org/list/cs/new)，CDX `20240704015357`／`62Z2ZZR3ATSS23HZYV5N45EV2QYSFJG4`；恢复的 HTML SHA-256 `c01ca64221545403a7124dced53849ed19a77bdb606b8855d867f8d3c805f885`。实际页标题 `Thursday, 4 July 2024`，New 406/406、Cross 41/41、Replacement 269/269，读到最后一段末尾；这个归档抓取日已经是北京时间 7 月 4 日。记录只证明原公告截面，不把抓取时刻当成公告时刻。美国 7 月 4 日假期晚间的另一个公告预算与本页不同；不能把本窗当空日。条目属于共同 CS 原始列表，406/41/269 不直接相加成当日唯一论文数，也不当作必须逐篇关闭的待办队列。
- 查询范围：在 New/Cross/Replacement 的 `cs.CL/LG/DC/AI` 主线检索 `language model, Transformer, pretrain, fine-tuning, next-token, preference optimization, reasoning, tool use, uncertainty, safety moderation`；补 `cs.CV/RO` 的 `multimodal, vision-language, diffusion, world model, embodied`，`cs.AR/PL/OS/PF` 的 `GPU, parallel, memory, quantization, compiler, inference`，`cs.IR/MA` 的 `retrieval, long context, agent`。用主题线索和有界标题浏览结合，不按命中词决策。按 arXiv ID 去除跨类重复，拟入选逐项读完整题摘；公开日期据该页及家族的作者原始发布说明，非提交/收录字段。后续仅重开下列还未决的主题边界或具名项；对暂缓范围不作查漏和恢复。
- 本次明确暂停整个腾讯混元来源及不可拆材料、指定 OpenReview 项、AI for Science；未通过衍生路径补取。对安全研究只留防护或评价边界，不复写可操作的攻击或绕过内容。

## 每日来源边界

| 来源 | 实际入口、停止点和判断 |
| --- | --- |
| OpenAI | [RSS](https://openai.com/news/rss.xml) 对相邻 06-27 10:00 GMT CriticGPT 与 07-10 06:30 GMT 官方记录换算日期；跨目标日，无当窗新增条目。 |
| Anthropic | [Research](https://www.anthropic.com/research) 窄查模型、Agent、可靠性或可解释性与 `July 4, 2024`；具名结果 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024) 原文日期 07-31；搜索排序不是历史全表。 |
| Google | [Research Blog 月份页](https://research.google/blog/2024/07/) 文本日期依次至 07-09，无 07-04；以本日、Gemini/基础模型、服务推理窄查 [DeepMind](https://deepmind.google/research/)，历史论文列表当日层还未恢复。 |
| Meta | [官方论文检索](https://ai.meta.com/results/?content_types%5B0%5D=publication) 与厂商同名正文定点比对，两个排除样本见下表，历史完整当日层暂未定界。 |
| Qwen | [官方 RSS](https://qwenlm.github.io/blog/index.xml)，实际相邻 06-07 Qwen2 与 08-08 Qwen2-Math，无本日发布。 |
| DeepSeek | [API 更新](https://api-docs.deepseek.com/updates/) 06-28 后邻 07-24；[项目组织](https://github.com/deepseek-ai) 当前快照只作项目痕迹，尚不能作当日完整历史表。 |
| Moonshot | [Changelog](https://platform.kimi.com/blog/posts/changelog) 07-01 与 07-10 相邻；[作者组织](https://github.com/MoonshotAI) 当前快照不是旧发布表。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research) 当前目录未可靠暴露窗口历史段；[作者回顾](https://www.zhipuai.cn/en/news/108)识别的是 07-04 主论坛和 07-05 CodeGeeX4 发布两个事件。定点恢复停止于该边界，剩余历史档仅按第 5 节定点重开。 |
| Seed | [英文论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 使用 `x-tt-locale: US`，0/20/40 返回 19/18/10 条后 `has_more=false`；CN 同游标各无 `sub_article_list`。Blog `article_type=2` 英文 0/20（2/0），中文 0/20/40（2/0/0）后 `has_more=false`。按条目的 `PublishDate` 转北京时间未见 07-04 英文论文/英中文博客登记。服务端计数、地区响应与实际返回条数不一致，不能把全年 API 目录当成完整原始首发。 |
| Baidu ERNIE | [千帆变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 7 月 4 日模型训练、数据管理及 API 三行；KTO 作业和数据导入、ERNIE Tiny LoRA 是可用性事实，不构成新的 KTO objective、LoRA 结构或经验证的新成本曲线。[WAIC 作者回顾](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)另确认 07-05 企业开放；未恢复 ERNIE 技术博客当日档，已在报告隔离。 |
| MiMo | [官方站](https://mimo.xiaomi.com/) 及初代技术报告为 2025 年，专项入口 2024 年不适用。 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 当前日期目录与 `2024-07-04`、`WAIC 2024` 技术窄查。当前列表未恢复目标窗；会议展示不自动成为技术发布或论文。 |

## 准入校准与代表性排除

独立首批：协调者核 CoCoNTs、aTLAS、工具学习稳定性、提示变体的具体设计差异及 4 类排除；Hanoi 只保架构仿真的有界结果，Tele-FLM 必须以阶段增长实际训练、首公开和缺少从零对照为边界。后续候选未经过独立最终证据复核。

| 材料 | 结论 |
| --- | --- |
| [Meta LLM Compiler](https://ai.meta.com/research/publications/meta-large-language-model-compiler-foundation-models-of-compiler-optimization/) ／ `2407.02524` | 作者机构同名、同作者、同核心摘要和论文入口标 06-27；7 月 4 日 arXiv 排期不重计原首发。它是 LLM 优化普通程序的研究，也不等于直接改了模型编译运行时。 |
| [Meta 3D Gen](https://ai.meta.com/research/publications/meta-3d-gen/) ／ `2407.02599` | Meta 07-02 发布同名正文及下载入口；本窗不重算同核心初版。 |
| `2407.02885` CogErgLLM | 读完整题摘：立场与原则，没有用于选择具体系统设计的机制对照或新可验证边界；不要求精确历史公开证明。 |
| `2407.02917` Towards Negotiative Dialogue for the Talkamatic Dialogue Manager | 读完整题摘：已有对话管理器增加协商对话功能，未提出对 LLM/Agent 系统的新增运行机制。 |
| `2407.02370` Sports Frame Interpolation | 读完整题摘：事件相机数据集与既有 TimeLens 的体育插帧适配，局部运动场景无生成基础模型选择增量；且为替换条目，不作首发。 |
| [千帆 7 月 4 日更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) | 窗内官方服务变更，未披露算法机制、兼容性破坏或能因果归属的训练性能，留为排除依据。 |
| [ProSparse v4](https://arxiv.org/html/2402.13516v4) | `2024-07-03 05:56:49 UTC` 提交、本窗 Replacement。相对 [v3](https://arxiv.org/html/2402.13516v3)，§1 原有 `SparseLLM/ProSparse-MiniCPM-1B-sft` 工件链接改为 `openbmb/MiniCPM-S-1B-sft`，不是首次提供 MiniCPM 模型入口。已有 MiniCPM-1B、质量/稀疏及加速数字不是本次新增，不入重要修订。链接变化不证明资产在此窗已完成公开 release；07-05 作者发行事件由对应日报定点核。 |

## 日期处置与继续位置

- `2407.02687v1` ICG/TSG、`2407.03168v1` LivePortrait 题摘与原稿证据已入正文 §3–4，LivePortrait 代码与模型为同日作者发行，不重复计数。
- [InternLM-XComposer-2.5 v1](https://arxiv.org/html/2407.03320v1)：07-03 模型已有[作者项目发行](https://github.com/InternLM/InternLM-XComposer)，[前日复核](../daily-20240704/DISCOVERY.md#表外定点internlm-公开工件)锁定 `853a0b4d25788700dcc208bd3a7cd7f2ab1c88f3`，不是只有模型卡口头能力或提交日期。精确工件已具备按时间采样、标序、合成长图后复用图像编码器。07-04 arXiv §3.3–3.4 相对该 release 补先冻结 LLM 预训视觉 encoder/Partial LoRA、再联合 SFT 的配方与分块/数据规模，主架构沿用前作；§4/Table 3–4 补横向基准，但无冻结/解冻及等算力编码隔离对照，96K 声明也不新增有效访问证明。保留日期和新正文位置，不把报告填充量当作第二个设计增量，不重复评分与计数。
- `2407.02783v1` Tele-FLM: 07-03 UTC 提交；[智源社区目录](https://hub.baai.ac.cn/paper/1aedd87b-3c39-46cc-a5a5-161cfe4810c2)同样列 07-03，但链接同 arXiv 记录，未见单独更早的同版本正文。作者[个人目录](https://www.wangyequan.com/publication/arxiv2024-tele-flm-1t/)仅 7 月，原 52B 技术报告不同；直接公告归 07-04，不把 [1T 模型仓](https://huggingface.co/CofeAI/Tele-FLM-1T)当前文件回填成当日模型发行。
- 修订定点关闭：[Parm v2](https://arxiv.org/html/2407.00599v2)、[异常 Attention v2](https://arxiv.org/html/2407.01601v2)、[PWM v2](https://arxiv.org/html/2407.02466v2)、[Found in the Middle v2](https://arxiv.org/html/2406.16008v2)各从前一精确版本比较所需的机制章节、结果表和图注；模型调度、首项注意力、动作分布梯度、RAG 位置条件及对应证据没有可核实的重要变化，后两者不因摘要或会议表述变化另计。同一排期前的 PWM v1 已是前一目标窗的日期保留项，本日不重开首发。
- 已入重要修订：`2406.16851v2` Visual Needles 的拟合叙述从指数改作对数，附表数值不变；`2405.21028v2` LACIE 的人评新增分层抽样与剔除证据。见报告 §4 的受影响命题，不重评分、不采用不确定的拟合函数或显著性推断。
- 已定点关闭的修订：`2403.19887v2` Jamba §5.1 从笼统 comparable 改为 in most tasks，Table 2 数值逐行相同；只是使原同一比较的措辞贴合表值，原架构不是本日新贡献。`2406.05184v2` Synthetic Images 的 §5.1 原文已有 SDEdit 混合对照，v2 把噪声级与现有实验固定条件补在 Appendix D；不构成新运行或独立识别归因。可复现时应保留同一步位、类别提示与富描述提示不同／末端残留图像信号两个限制，不把实验错写成纯 artifact 隔离。
- 修订定点关闭：[Adam-mini v5](https://arxiv.org/html/2406.16793v5)与 [v4](https://arxiv.org/html/2406.16793v4)对照，相关工作原已区分 LAMB 不移除逐坐标二阶状态、外层再按层重缩放，而 Adam-mini 改二阶状态粒度。§A.1 规范说明和算法编号变化不改变这一约束，主要比较表数据相同。[LLMs' Classification Performance v3](https://arxiv.org/html/2406.16203v3)与 [v2](https://arxiv.org/html/2406.16203v2)的文内编号变化没改变作者称使用的 4,951→1,449→3,877 条筛选链或验证分母，关键结果表一致；不另开深审。[DistiLLM v2](https://arxiv.org/html/2402.03898v2)与 [v1](https://arxiv.org/html/2402.03898v1)对照，梯度缩放与经验散度误差分别衡量的说明已在原 Remark 1；补清基准标注并非新 off-policy 调度或该主张的反例。只记确切修订，不把旧实验整体重新评分。
- [When Benchmarks are Targets v2](https://arxiv.org/html/2402.01781v2)重要修订核对：Appendix A.1–A.16 的原实验主要目的不变，但 A.16 的准确率差值应与原 Cloze（A.2）比较，稳定性描述另与 A.15 的 Symbols 比较。保留不同 scorer 下低离散度和高准确率并不等同，以及主张修正；A.29/A.30 是 MMLU 学科统计，不是新增比较模型。未采用风险段作为实验。另找回 `2407.02960` 与 `2407.03203`，其新增受信运算部署边界与形式训练闭环的证据见报告 §4。
- `2407.03203v1` TheoremLlama：作者 [07-03 晚的 README](https://github.com/RickySkywalker/TheoremLlama/blob/7da2acb641ec0d167c5495b0c3c97db97d2fb812/README.md)提交工件只有 README 介绍，未有本工作采用的训练方法、形式验证反馈或评价，早期 HF 模型、数据创建日期也不证明正文已公开。[07-04 README](https://github.com/RickySkywalker/TheoremLlama/blob/c87602f96789b1bce57f9315262264eb0af65fad/README.md)才含确切 arXiv 正文链接。按当日 New 版次归档技术正文，不给同链接下的模型或数据倒造公开日。
- 后续题摘和正文检查在报告 §3–4 逐项记录。未做整个 CS 列表逐篇审阅；包含安全/隐私信号的项只核一般防护局限，不读或传播可能促进实操进攻的内容。
