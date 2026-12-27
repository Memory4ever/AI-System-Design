# Daily Research — 2023-05-16

**规范：** V3
**窗口：** 2023-05-15 ～ 2023-05-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:38:47+08:00

## 1. 结论

MEGABYTE 把昂贵的全局上下文更新移到固定 byte patch 时钟，保留局部逐字节因果生成；原文的百万级长度是图像字节，不是百万语言 token。NevIR 则说明只靠通常的语义相似排序可能丢掉“否定”这一查询约束。ChatGLM-6B 的 05-15 官方发布有权重标签和分片元数据旁证，但不是语言混杂率、兼容性或确切首次下载时刻的测量。

13 个家族均经独立验收，4 项深入（含一个 checkpoint 发布、两个重要修订），9 项标准审阅。Books 处置为已有覆盖或仅报告，本日无 Books 写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 条按时区的 `pubDate` 筛本窗无条。 | 已检查 | 不当作完整 Research 历史。 |
| SRC-ANTHROPIC | [Alignment Science](https://alignment.anthropic.com/) 当前档位未恢复当日；[100K](https://www.anthropic.com/news/100k-context-windows) 是前窗近邻，未重收。 | 受阻 | 同期 News/Research 原件未恢复。 |
| SRC-GOOGLE-AI | [当窗 Research Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-14T16%3A00%3A00Z&published-max=2023-05-15T16%3A00%3A00Z&max-results=50) 零条、无续页。[月档](https://research.google/blog/2023/05/)标 May 15 的 ICL 与 MST-E 两条，Atom 的 `13:59:00.001-07:00` 与 `10:16:00.004-07:00` 均属次日 BJT。 | 受阻 | 博客已查，不能代替 [Publications](https://research.google/pubs/) 或 [DeepMind Research](https://deepmind.google/research/) 的本日独立目录。 |
| SRC-META-AI | [官方 Research](https://ai.meta.com/research/) 当前入口未取得本窗日期顺序快照。 | 受阻 | 同期受限日期表或本窗可证具名正文。 |
| SRC-QWEN | [04-11 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 证明该期已公开。 | 受阻 | 待本窗训练或推理技术材料。 |
| SRC-DEEPSEEK | [官方 GitHub 组织](https://api.github.com/orgs/deepseek-ai) 的创建字段只界定这处托管入口，不证明 05-15 BJT 没有其他首方公开。 | 受阻 | 本窗的模型、训练或推理原件需日期可裁证据。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 今日入口未恢复同期记录。 | 受阻 | 待当窗长上下文/Agent 技术原文或同期归档。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不恢复或走备选入口。 | 受阻 | 恢复需用户授权。 |
| SRC-ZAI | [ChatGLM-6B 作者日志](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 标 05-15；[精确 HF 卡](https://huggingface.co/zai-org/chatglm-6b/raw/a10da4c68b5d616030d3531fc37a13bb44ea814d/README.md)与两版本工件目录相符。 | 受阻 | 已裁此公告；目录证据不覆盖同期研究全站，也不能定权重初次公开秒点。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客 × US/CN 为 11/0/0/0，无续页，本窗无。 | 已检查 | 限现存年档。 |
| SRC-BAIDU-ERNIE | [官方默认支当窗提交 API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-14T16:00:00Z&until=2023-05-15T15:59:59Z&per_page=100) HTTP 200、空数组。 | 受阻 | 不覆盖当年博客或其它版本发布。 |
| SRC-XIAOMI-MIMO | [小米 2025Q1 原披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)的[港交所同稿](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记载首个开源推理模型 Xiaomi MiMo 于 2025-04 推出，晚于本窗。 | 不适用 | 只判断 MiMo 产品线，不推小米全部研究。 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog) 现入口无法提供该日正文。 | 受阻 | 同期模型技术公告或日期索引。 |
| SRC-ARXIV | [当窗合并原榜](https://web.archive.org/web/20230515014357id_/https://arxiv.org/list/cs/new) 的 New 262 / Cross 32 / Replace 137 均标 `Mon, 15 May 23`、止 item431；[当窗登记](../_sources/daily-20230516/AUTHOR.md#原始日期范围与停止点) 625 项 / 3 页仅辅助。[相关替换确版](../_sources/daily-20230516/AUTHOR.md#cross--replace-定点差异)保留两项。 | 已检查 | 按约定主题划界，不读无关条目；DataCite 不覆盖 Replace。 |

## 3. 候选与判断

代表性排除：SUR-adapter v2 加代码链接，不改原 v1 机制与对照，仓库旧说明未公开 SURD 或训练 checkpoint；不把同一研究改作本窗新材料或把实现入口当复现成功。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MEGABYTE: Predicting Million-byte Sequences with Multiscale Transformers](https://arxiv.org/abs/2305.07185v1) | 2023-05-15 | 全局按固定等长 patch 预测、局部逐 byte 生成；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`MODEL-DECODER-ONLY` [Ch18 内部与外部预测粒度](../../../../books/part-02-model/18-decoder-only.md#内部预测粒度可以不同于输出粒度)。 |
| [NevIR: Negation in Neural Information Retrieval](https://arxiv.org/abs/2305.07614v1) | 2023-05-15 | 查询语义只差否定时，以两种排序均正确计分；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 否定 paired 评估及局限](../../../../books/part-07-agent/76-rag.md#让反馈留在训练侧也必须绑定线上检索消费者)。 |
| [Generative and Pseudo-Relevant Feedback for Sparse, Dense and Learned Sparse Retrieval](https://arxiv.org/abs/2305.07477v1) | 2023-05-15 | 平行比较由语料和生成扩展的候选融合；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Hybrid Fusion](../../../../books/part-07-agent/76-rag.md#hybrid-fusion-先定义分数接口再检查逐-query-伤害)。 |
| [Knowledge Refinement via Interaction Between Search Engines and Large Language Models](https://arxiv.org/abs/2305.07402v1) | 2023-05-15 | 生成与检索交替更新查询材料，迭代不单调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定试验语料和迭代成本，不把生成材料当事实。 |
| [Continual Vision-Language Representaion Learning with Off-Diagonal Information](https://arxiv.org/abs/2305.07437v1) | 2023-05-15 | 以旧检查点的非对角关系约束新数据适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部持续检索对照不确立普遍几何不遗忘。 |
| [Towards Versatile and Efficient Visual Knowledge Injection into Pre-trained Language Models with Cross-Modal Adapters](https://arxiv.org/abs/2305.07358v1) | 2023-05-15 | 冻结底座，在视觉与文本专家间选择可学习适配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：颜色推断与 NLU 的有限数据域结果。 |
| [ZARA: Improving Few-Shot Self-Rationalization for Small Language Models](https://arxiv.org/abs/2305.07355v1) | 2023-05-15 | 用 NLI 近似标签筛解释与答案的伪样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：解释 plausibility 不等答案正确或实际推理。 |
| [Surfacing Biases in Large Language Models using Contrastive Input Decoding](https://arxiv.org/abs/2305.07378v1) | 2023-05-15 | 对比输入并放大续写差异作探针；2 + 1 + 2 = 5 | 标准完成 | 仅报告：探针和实际人群公平分开。 |
| [Is ChatGPT a Good Causal Reasoner? A Comprehensive Evaluation](https://arxiv.org/abs/2305.07375v1) | 2023-05-15 | 将文本事件因果识别、发现题及解释生成分测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是结构因果可识别性的证明。 |
| [Prompt Learning to Mitigate Catastrophic Forgetting in Cross-lingual Transfer for Open-domain Dialogue Generation](https://arxiv.org/abs/2305.07393v1) | 2023-05-15 | 用语言和任务条件显式固定训练接口，分查目标适配与原能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：共享检查点的有限跨语任务，不作通用防遗忘策略。 |
| [ChatGLM-6B v1.1 checkpoint 公告](https://huggingface.co/zai-org/chatglm-6b/raw/a10da4c68b5d616030d3531fc37a13bb44ea814d/README.md) | 2023-05-15 | 实际权重制品变更与作者陈述的制品行为回归；2 + 2 + 1 = 5，发版变更深审 | 深入完成 | 仅报告：固定具体制品身份，缺可比行为及跨版本兼容证据。 |
| [SimLM: Pre-training with Representation Bottleneck for Dense Passage Retrieval](https://arxiv.org/abs/2207.02578v2) | 2023-05-15 | 重要修订：v2 明确该预训练不能直接作零样本稠密检索，高质量需标注微调；不重复评分。 | 深入完成 | 仅报告：新增说明限定此模型的采用条件，不重新采用旧索引比较，也不推出稠密检索的普遍限制。 |
| [Grounding Large Language Models in Interactive Environments with Online Reinforcement Learning](https://arxiv.org/abs/2302.02662v2) | 2023-05-15 | 重要修订 v2 拆分仿真任务成功和干扰条件，暴露总体指标的盲区；不重复评分 | 深入完成 | 仅报告：玩具环境的可迁移性边界，不推广到真实执行。 |

## 4. 证据与知识整合

完整对照及反证见[确版证据记录](../_sources/daily-20230516/AUTHOR.md#确版证据及-owner)。

### [MEGABYTE: Predicting Million-byte Sequences with Multiscale Transformers](https://arxiv.org/abs/2305.07185v1)

v1 §2–3/图 1–2：全局只读已完 patch，局部逐 byte 保因果；不仅改变注意力长度，也把更多 FFN 容量移到低频路径。同训练算力和数据的 PG-19 观察是 1.000 vs byte Transformer 1.057 bpb，模型大小和上下文各不同；1,228,800 来自表 5 的 ImageNet640，而非语言推理。Ch18 已明确 coarse/fine 因果职责，本窗不重复写。

### [NevIR: Negation in Neural Information Retrieval](https://arxiv.org/abs/2305.07614v1)

v1 §3–5/表 2，随机 25%、ColBERTv1 19.7%、MonoT5-base 34.9%、3B 50.6%，分母为同对的两条查询均正确。不可由架构排行外推大库召回或真实排除能力，训练域及参数亦不对齐。

### [Generative and Pseudo-Relevant Feedback for Sparse, Dense and Learned Sparse Retrieval](https://arxiv.org/abs/2305.07477v1)

v1 表 2：加权融合的 R@1000 在 18 个受测组合中的 14 个最高，不代表每个单查询、MAP 或相同服务预算提升。分开读取库相关性反馈和生成提示，不能让合成词语自证来自目标库。

### [Knowledge Refinement via Interaction Between Search Engines and Large Language Models](https://arxiv.org/abs/2305.07402v1)

v1 表 2：TREC DL20 的 nDCG@10（×100）在 0/1/2/3 次迭代为 48.0/61.0/63.5/59.3。说明停止轮数必须核相关性和上下文，但各轮成本不同，不能先定两轮为普适最优。

### [Continual Vision-Language Representaion Learning with Off-Diagonal Information](https://arxiv.org/abs/2305.07437v1)

v1 图 7/表 2：COCO 双向 R@1，无缓冲 Mod-X 为 14.5/10.1，5k replay 后 15.3/11.0，联合训练 16.1/11.7。关系保持可以与有限回放组合，不等得到同预算联合训练或消除所有漂移。

### [Towards Versatile and Efficient Visual Knowledge Injection into Pre-trained Language Models with Cross-Modal Adapters](https://arxiv.org/abs/2305.07358v1)

v1 表 5 固定 V-expert 看 COCO/Wiki 的颜色推断为 62.08 vs 32.72，平均 NLU 数值为 81.90 vs 82.04；数据域和目标的收益不能一起宣称专家路由保证注入知识。

### [ZARA: Improving Few-Shot Self-Rationalization for Small Language Models](https://arxiv.org/abs/2305.07355v1)

v1 表 3/图 5 在相同追加样本数对比基于 NLI 的 plausibility 筛选与随机/低分选择。它控制部分选择因素但只测有限判断协议；解释可似真而答案仍错，不拿筛选器作为教师真实性证书。

### [Surfacing Biases in Large Language Models using Contrastive Input Decoding](https://arxiv.org/abs/2305.07378v1)

v1 §3–4/图 2 对同模型同模板改变输入并放大分布差异，`lambda=0` 恢复普通解码；由放大后续写获得的诊断不是未改解码的发生率，不外推真实公平或因果结果。

### [Is ChatGPT a Good Causal Reasoner? A Comprehensive Evaluation](https://arxiv.org/abs/2305.07375v1)

v1 表 1–3/5 的文本因果题中，提示从选择变为逐对判断可使同模型负例成绩退步；对照没有建立现实干预或将行为变化唯一归因 RLHF。仅将任务和输入定义的影响作证据。

### [Prompt Learning to Mitigate Catastrophic Forgetting in Cross-lingual Transfer for Open-domain Dialogue Generation](https://arxiv.org/abs/2305.07393v1)

v1 §3–4/表 3/表 5 的固定提示是文本训练输入而非可学习 soft prompt；六语言上不同量尺不合并，附例仍有错语种输出。它支持同时检查适配后语言控制和目标任务，而非不遗忘保证。

### [ChatGLM-6B v1.1 checkpoint 公告](https://huggingface.co/zai-org/chatglm-6b/raw/a10da4c68b5d616030d3531fc37a13bb44ea814d/README.md)

官方更新日与权重提交记录分开。[旧树](https://huggingface.co/api/models/zai-org/chatglm-6b/tree/v0.1.0)对[更新树](https://huggingface.co/api/models/zai-org/chatglm-6b/tree/v1.1.0)八个 LFS 分片 ID 均变，两项配置的 blob ID 相同；没有加载、复现或证明兼容。作者称增加英文指令并给出改前后示例，未给同采样条件的语言质量统计。仅建议固定标签、做语言回归，不据此设长期数据配比。

### [SimLM: Pre-training with Representation Bottleneck for Dense Passage Retrieval](https://arxiv.org/abs/2207.02578v2)

同期 Replace #330；[v1 §4 表 4](https://arxiv.org/pdf/2207.02578v1#page=6)已给未压缩的 SimLM 27 GB / ColBERTv2 150 GB 和单阶段/两阶段。v2 表 3 只把后者写成大于 150 GB，不能当作新规模结果。v2 新增的 Limitations 明确原预训练没有对比目标，不能把预训练 checkpoint 直接作为零样本稠密检索器，要获得高质量需标注微调。v1 已报告微调后体系，v2 不是新增微调方法或零样本对照；重要之处是明确否定从无标注预训练推出无标注可部署的判断。旧索引数字也没有 matched recall、压缩后索引或部署计时条件，不外推总费。

### [Grounding Large Language Models in Interactive Environments with Online Reinforcement Learning](https://arxiv.org/abs/2302.02662v2)

同期 Replace #363；v2 Appendix B.1 图 6 在作者 1000 条已测评估轨迹中拆开各任务，4 seeds、150 万训练步，简单导航和抓取可有效学习，但较难的多阶段任务仍缺可靠策略。B.5 的干扰项实验另限一任务与两 seeds，不能与主混合结果合成同条件，也不外推真实环境安全。现有 PPO 与外部环境反馈是旧稿内容。

## 5. 缺口与下一步

- 本窗终态保留：§2 包括 DeepSeek 在内的缺同期原件来源，仅在取得具名当窗官方版本、同期真实列表或必要历史记录时定点重开，不用于正面证据、Books 或无遗漏断言。Hunyuan 保持暂停，只经用户重新授权恢复。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日报独立回执](../_sources/daily-20230516/FINAL_INDEPENDENT.md)核对同期 arXiv 三栏原榜、13 个家族与代表性排除、ChatGLM v1.1 公告和权重指针，以及两项重要修订。SimLM v2 的增量是新增的采用限制，不是旧版已有的索引体积或检索阶段对照；SUR-adapter 的旧 README 未提供训练 checkpoint 或全量 SURD，v2 仅加代码链接，不重收。V3 格式与一致性校验通过，不代语义验收。
