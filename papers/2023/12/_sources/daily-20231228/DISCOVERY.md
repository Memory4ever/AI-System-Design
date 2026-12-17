# 2023-12-28 Daily：发现与首批准入

窗口：2023-12-27 BJT，UTC `[2023-12-26 16:00, 2023-12-27 16:00)`。检查时间：2026-12-09T22:28:51+08:00。

## 公告与主题边界

- [2023-12-19 官方排期](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)：ET 12-26 周二 20:00 对应本窗 09:00 BJT 公告槽；ET 12-27 假日标记指向次一 BJT 日的名义槽，不否定本窗新榜。
- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231227&to=20231227&output=json&filter=statuscode:200) 实得 200；[05:02:28Z](https://web.archive.org/web/20231227050228id_/https://arxiv.org/list/cs/new) 和 [15:47:51Z](https://web.archive.org/web/20231227154751id_/https://arxiv.org/list/cs/new) 均 200、1,976,857 bytes、SHA-256 `edc0c1820e92fe19cb3edd7daeeb5d2572f930faa7bc651a6fe7fdbe08236d99`。三段标 Wed, 27 Dec 23：新稿 1–549、交叉列 550–615、修订 616–1023，1–1023 一页内。名单只证当日 CS 公告范围，不证明每项全球首正文。
- [DataCite 窗内登记查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-26T16%3A00%3A00Z%20TO%202023-12-27T16%3A00%3A00Z%7D&page%5Bsize%5D=1000) 两页 1,000+243 条，合计 1,243 个独立 DOI，`registered` 均落在 12-27T03 UTC 小时。未把登记作为公告时点，也不把这 1,243 条和 CS 公告计数合并。
- 12 类入口切片 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，以 model/LLM/foundation、vision-language/diffusion、GPU/quantization/kernel、Agent/retrieval/attention 等题名单元补检，并读下列完整榜载题摘。不将整榜送逐项审阅；替换稿只按具体修订关系重开。本次首批还不是最终候选清单。

## 首批拟入选

| 原始材料与新稿榜序号 | 约束、拟审增量和应比较的设计选择 |
| --- | --- |
| #20 [Unraveling the Temporal Dynamics of the Unet in Diffusion Models](https://arxiv.org/abs/2312.14965v1) | 同一 U-Net 每步付出同类算子成本；按去噪阶段移除组件比较输出，提出阶段性冗余；需在 GLIDE 的图质、步数和墙钟条件下判断是否适合稀疏执行（Ch24）。 |
| #106 [FPGA-Based Spatial Acceleration for LLM Inference](https://arxiv.org/abs/2312.15159v1) | 多层共享计算阵列有片外访问，按算子分配空间硬件与传递中间数据；比较 FPGA 资源约束、BERT/GPT-2 和 A100 的不同阶段/配置，不能把不同基线的数字归并（Ch54）。 |
| #142 [PERP](https://arxiv.org/abs/2312.15230v1) | 全量重训抵消剪枝节省，剪枝后只调很少参数作为中间方案；须比较在同稀疏度、同精度/质量约束下的恢复收益和运行时稀疏支持（Ch30）。 |
| #184 [ParalinGPT](https://arxiv.org/abs/2312.15316v1) | 纯文字丢失副语言属性，把语音表示和情绪预测串入回复生成；须验证属性预测误差是否传到回复和跨域语音任务，不能只比较整体分（Ch23）。 |
| #225 [LLMs as Automatic Dialogue Evaluators](https://arxiv.org/abs/2312.15407v1) | judge 在单轮的相关性不等于可评整体对话；对比 30 模型、12 个 meta-eval、轮次与对话级及组合；应核人评对象身份、鲁棒性和合成评估边界（Ch66）。 |
| #256 [LLaRA](https://arxiv.org/abs/2312.15503v1) | 生成目标不直接约束单向量检索判别，后接基于 embedding 的重建和下一句目标；应与普通对比适配比较预算和召回（Ch76）。 |
| #260 [A-SDM](https://arxiv.org/abs/2312.15516v1) | 单步数/精度优化保留原架构，组合块剪枝和注意力/监督改造；应以逐组件消融与 UNet/整体不同分母说明净提速（Ch24）。 |
| #263 [LLM Simulation of Human Behavior: A Causal Inference Perspective](https://arxiv.org/abs/2312.15524v1) | 变更 treatment prompt 会同时改变模型填出的未指定变量，导致虚拟实验混杂；环境固定与外生干预措辞不足以令代理等于真人，有助于修正评估推断（Ch66）。 |
| #295 [Split-and-Privatize](https://arxiv.org/abs/2312.15603v1) | MaaS 可见中间状态改变信任边界，拆分训练与隐私约束需要独立权衡；只审防御和隐私评价条件，不记录攻击实现（Ch72）。 |
| #344 [Induce-then-Contrast Decoding](https://arxiv.org/abs/2312.15710v1) | 同模型的普通对比分支不一定特指错误证据；作者专门构造低事实性对照再对比分布；需核解码成本、训练语料和判别/生成评价，不能等同事实校验（Ch20）。 |
| #371 [TF-T2V](https://arxiv.org/abs/2312.15770v1) | 视频标注昂贵，将条件内容与时序学习分责并共享权重，利用无文本视频增量；比较额外视频量、重新添加文本标签及质量变化（Ch24）。 |
| #426 [Robust Multimodal Prompting with Missing Modalities](https://arxiv.org/abs/2312.15890v1) | 按缺失组合训 prompt 的数目膨胀，改为 modality-specific tokens 并约束相互作用；检查训练未见的缺失模式和真实缺失机制（Ch23）。 |
| #480 [Representation Alignment from Human Feedback](https://arxiv.org/abs/2312.15997v1) | 参数更新不是唯一控制面，尝试用偏好数据识别表征后做受测变换；比较部署介入开销、泛化与能力保持（Ch31）。 |

## 代表排除与定点待核

- #27 [Diffusion Models: An Introduction](https://arxiv.org/abs/2312.14977v1) 教程给出既有机制、教学推导和示例；当前题摘不显示改变工程判断的机制或反证。#144 [Efficient Generative LLM Serving Survey](https://arxiv.org/abs/2312.15234v1) 同理是整理现有技术，不因主题高度相关直接入选。
- #45 [Gemini vs GPT-4V](https://arxiv.org/abs/2312.15011v1) 完整摘要支持少量质性观察，未指明能够排除版本、提示与任务差异的结果或新增系统机制。#378 [GenCast](https://arxiv.org/abs/2312.15796v1) 国内外科研发布线索仅确天气预测，暂缓 AI for Science，不能用“生成机制”名义收入本窗。
- #111 [SOLAR](https://arxiv.org/abs/2312.15166v1)：[Upstage 12-14 原公告](https://www.upstage.ai/news/solar-10-7b-emerges-as-worlds-top-pre-trained-llm) 和[早期卡片原件](https://huggingface.co/upstage/SOLAR-10.7B-v1.0/raw/7fcda3e/README.md)已披露 DUS 扩深、Mistral 7B 初始化和继续预训练。此日是 arXiv 技术报告事件，不重列同族 artifact；对报告有无新增消融/机制细节仍需定点判断。
- #415 的公开论文具有安全信号，仅保留身份 [2312.15867](https://arxiv.org/abs/2312.15867)，待核官方处置及可公开采的防御边界；不读写后门构造、复现或规避实现。修订首轮看 #764 MT-Bench、#944 GLA、#983 MAC-SQL、#1008 V* 等的精确变化，不从替换栏目推断重要修订。

## 机构定点结果

- [Seed 2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实际 HTTP 200、`total=12`、`has_more=false`，但 JSON 只含 `BaseResp/total/has_more/next_page_token`，不含文章对象。加 `language=en`、`language=zh` 仍同样无条目，本窗不能据此核标题或日期。重开需返回项目列表的官方记录、可重放同期研究目录或具名作者稿。
- [百度官方千帆 Changelog](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 的 2023-12 段从 12-28 直接转到 12-26，没有本窗 12-27 行。它只处理该 changelog 入口，不取代文心 Research。
- 日期限定搜索命中的 OpenAI [NYT 事件回应](https://openai.com/new-york-times/)是后来的回顾，12-27 指涉诉讼日期，非窗内技术发布。中英日期限定搜索无足以新增其他机构候选的原件，机构覆盖尚未关闭。

## 机构定点复取

- OpenAI [12-27T09:15:43Z 实榜](https://web.archive.org/web/20231227091543id_/https://openai.com/research/) HTTP 200、50,433 bytes，标题 Research index，实际读取页中的文章链接。它引用的 `/research/_payload.js` 重放实际定位到 [12-27T03:54:59Z](https://web.archive.org/web/20231227035459id_/https://openai.com/research/_payload.js)，HTTP 200、203,170 bytes；数据包含 12-13～15 日期记录与上述已知 12-14 条目，不含本窗技术条目。[官方 RSS](https://openai.com/news/rss.xml) 解析全部 1,450 条绝对时间，最早 2015-12-11、最晚 2026-12-08，本窗无条；它不是历史完整快照。有效同期页面不到 16:00Z 右界，故不能说全日零。
- Anthropic 当前 [Research](https://www.anthropic.com/research) 页面可读，12-24～30 exact [无尾斜线](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20231224&to=20231230&output=json&filter=statuscode:200) 和尾斜线均 HTTP 200 空。[Sycophancy](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models) 与 [Sleeper Agents](https://www.anthropic.com/research/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training) 是可定位的窗口外原页，只用作官方路径能找到具名条目的邻界，不写攻击实现，也不作当日覆盖。
- Google [Research Blog 2023 年 12 月](https://research.google/blog/2023/12) 读到 12 篇并到达月尾，首条显示 12-22，末条 12-01；12-22 年终汇总不是本窗新稿。Research Publications 的 12-24～30 exact CDX 只得 12-25 09:00:32Z；[真重放](https://web.archive.org/web/20231225090032id_/https://research.google/pubs/) 200、26,299 bytes，是 Publications 入口，但不含可复算当日切片，比本窗早。[DeepMind Publications](https://deepmind.google/research/publications/) 的可读邻段从 [AutoRT 01-04](https://deepmind.google/research/publications/48151/) 转到 [GenCast 12-25](https://deepmind.google/research/publications/68149/) 和 [Zero-Shot Metric Depth 12-20](https://deepmind.google/research/publications/63604/)；GenCast 的主任务属暂停方向。DeepMind Research exact CDX 12-24～30 为 200 空，未覆盖全量。
- Meta [Blog 第 8 页](https://ai.meta.com/blog/?page=8)和[第 9 页](https://ai.meta.com/blog/?page=9) 均实取，直读窗前官方 [Purple Llama](https://ai.meta.com/blog/purple-llama-open-trust-safety-generative-ai/) 12-07 与 [Audiobox](https://ai.meta.com/blog/audiobox-generating-audio-voice-natural-language-prompts/) 12-11 更新作为真日期。[Research exact CDX](https://web.archive.org/cdx/search/cdx?url=ai.meta.com%2Fresearch%2F&matchType=exact&from=20231224&to=20231230&output=json&filter=statuscode:200) 和 Blog exact 200 空；可读博客切片不补 Research 日档。
- Moonshot [当前平台博客](https://platform.kimi.com/blog) 的具名 [Kimi Latest](https://platform.kimi.com/blog/posts/kimi-latest) 属后来的 API 博文，不用它推断 2023。旧平台根 exact CDX 12-24～30 200 空；[公司首页重放](https://web.archive.org/web/20231228091042id_/https://www.moonshot.cn/) 200、1,088 bytes，只含 Moonshot AI 元数据和 JS 引用，且比右界迟 17 小时余。未见可读日目录，需可定时机构原发才重开。
- Seed 同一 [2023 官方端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)，`x-tt-locale: US` 与 `CN` 均 HTTP 200、各返 11 条而 `total=12`、`has_more=false`。按 `ArticleMeta.ID/PublishDate` 及对象内英/中文标题检查，最新 Vista-LLaMA（ID 52）为 12-12 BJT。用同样 US 头试 `article_type=2` 只有 `total=0` 与状态、无实体；未把未证语义/完整性的博客参数当清洁空档。缺口限剩余论文和官方同期博客。
- Baidu [现博客路径](https://ernie.baidu.com/blog/zh/) 返回当前 ERNIE 5.5 Flash 首页，无历史目录；该路径 12-24～30 exact CDX 200 空。[ERNIE develop 日切](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-12-27&until=2023-12-28) 嵌入数据 `commitGroups=[]`、`hasNextPage=false`，只对应此分支切片。上方千帆日志是独立平台口径。
- MiMo 不适用：[小米官方开源大事记](https://tech.mi.com/opensource) 明确 Xiaomi MiMo 是 2025 年 4 月首个推理大模型开源。MiniMax [中文博客](https://www.minimaxi.com/blog)实际读到 2025-01 MiniMax-01，检查[英文入口](https://www.minimax.io/blog)也非 2023 索引；中文博客 exact CDX 12-24～30 200 空。[发行人里程碑 202 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212) 将 abab6 标为 2024 年 1 月，不能证明 12-27 没有其他材料或补时钟。混元未访问。
- Qwen、DeepSeek、智谱的同人协调后实际查验见 [INSTITUTIONS_PART](INSTITUTIONS_PART.md)。Qwen #859 是同一 main 推送家族，已获[独立窄准入](CALIBRATION_RELEASES.md)；智谱 #654 是已有引擎支持的部署示例。

## 替换段精确差分

下面四对版本的 HTML 均实取 200，分别对读正文、表单元、公式与图说明。版本时点来自两份当期替换榜；arXiv abs 上的提交日期只用来定位前后确版。

- #764 MT-Bench [v3](https://arxiv.org/html/2306.05685v3) → [v4](https://arxiv.org/html/2306.05685v4)：正文抽取差异为四个标题大小写，表单元不变；不是当窗新评估协议或结果。不重计。
- #944 GLA [v2](https://arxiv.org/html/2312.06635v2) → [v3](https://arxiv.org/html/2312.06635v3)：§3 明示实验门控为 log-sigmoid 后除以 16 而非先得普通概率再除；主展示式仍有后一种写法。模型示意也补了 SwiGLU 前 LN、纠正 gate 维度/偏置符号；首段 350M 改 340M。作者 [12-12 原仓历史](https://github.com/berlino/gated_linear_attention/commits/main/?until=2023-12-28)的 [键](https://github.com/berlino/gated_linear_attention/blob/08b8bcc09bf63d00f902cac6ad26038b1cbdac7a/kernels/inter_chunk_contribution/preprocess_cumsum_gk.py#L41-L48)／[值](https://github.com/berlino/gated_linear_attention/blob/08b8bcc09bf63d00f902cac6ad26038b1cbdac7a/kernels/inter_chunk_contribution/preprocess_cumsum_gv.py#L41-L48)路径已有 log 后归一化和 clamp。只拟收可复现性纠错，不称本日首次实现、训练配置等同开源所有路径或新增测速。
- #983 MAC-SQL [v1](https://arxiv.org/html/2312.11242v1) → [v2](https://arxiv.org/html/2312.11242v2)：新 Figure 1 给错误预测对照，附录 A／Fig. 7 给八类 BIRD 已有错误分类的例子，正文回指附录；角色流程及表单元不变。图示利于理解，但未新增归因分组、判据或比较实验，不重计。
- #1008 V* [v1](https://arxiv.org/html/2312.14135v1) → [v2](https://arxiv.org/html/2312.14135v2)：目标定位段一处冠词修正、Reference 段位置变化，所比表单元不变；不以此当成视觉搜索器更新。
- #415 经独立反证关闭本窗首发：[Springer 同题同作者章节](https://link.springer.com/chapter/10.1007/978-3-031-44693-1_41) 2023-10-08 First Online，原页 524–536；不保存攻击实现。SOLAR 另列确版技术报告事件，不重计更早模型和卡片。
