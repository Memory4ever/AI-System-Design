# 2024-08-31 Daily 发现记录

窗口：北京时间 2024-08-30 单日。2026-12-03 05:43～05:57 +08:00 恢复和材料检查；列表时间、投稿时钟和执行时刻不混用。仅当日 Daily；未扫 Weekly，未重找 Hunyuan 及不可分离材料、用户暂停的 OpenReview 家族或 AI for Science。

## 官方原榜与初筛

[官方 arXiv CS 当日原榜的存档回放](https://web.archive.org/web/20240830021402id_/https://arxiv.org/list/cs/new)页首/页尾完整，原页声明 New 333/333、Cross 55/55、Replacement 198/198。顺序区间分别为 #1–333、#334–388、#389–586，止于 #586；无后续页。来源回放和校验见[归档恢复记录](../ARXIV_ARCHIVE_RECOVERY.md)。本次读的是 HTML 回放，SHA-256 `9fc385c9e22155aaccfb446ce244f181c9792215555c2a89be336673676cd85a`。UTC 抓取标识只说明回放来源，不把它写成每篇精确发布时刻。

先界定五组主题：① cs.CL/LG/AI 模型目标、合成、偏好、推理与稳健评价；② cs.CV/RO 视觉编码、跨模态解码、生成、持久空间状态和闭环；③ cs.DC/AR/PL/PF/OS LLM 执行、KV、量化、数据布局、编译、内存与调度；④ cs.IR/MA 检索、长上下文、反馈与 Agent；⑤ 对照安全声明只保留可分的防御边界。用主题同义词和领域分类作召回，浏览三段匹配标题及必要相邻条补查别名；本地标题正则含 model、reason、training、distill、synthes、agent、multimodal、representation、quantiz、cache、pruning、memory、optimizer 等宽信号，共给出 313 个标题提示（含不少范围外工具），不是要关闭 313 篇的池。仅对含糊和可能贡献主线者取完整列表摘要，按材料 ID 归并；通过贡献门后读取下列精确原件。已查官方 abs 现行版本说明与本窗精确稿；不把不同版本/附属项目重复计作新材料。机构作者贡献与 arXiv 同一事件只记一次。

| 原榜类别 | 保留身份及复核路由 | 当窗版本归属 |
| --- | --- | --- |
| New：训练目标、数据、评价 | #16 [EMP](https://arxiv.org/abs/2408.16031)；#89 [micro-batch clipping](https://arxiv.org/abs/2408.16204)；#139 [iGSM retry](https://arxiv.org/abs/2408.16293)；#156 [Critic-CoT](https://arxiv.org/abs/2408.16326)；#163 [nucleus 负面证据](https://arxiv.org/abs/2408.16345)；#292 [GEM](https://arxiv.org/abs/2408.16673)；#318 [compute-matched sampling](https://arxiv.org/abs/2408.16737)；#321 [偏好目标梯度](https://arxiv.org/abs/2408.16751)；#322 [last-mile RL 摘要对照](https://arxiv.org/abs/2408.16753) | 2024-08-30 v1；各材料 §4 有关键机制和反侧 |
| New：多模态、生成 | #23 [Spann3R](https://arxiv.org/abs/2408.16061)；#158 [SIMS](https://arxiv.org/abs/2408.16333)；#167 [AC score](https://arxiv.org/abs/2408.16357)；#222 [CogVLM2](https://arxiv.org/abs/2408.16500)；#241 [SALSA](https://arxiv.org/abs/2408.16542)；#314 [Mini-Omni](https://arxiv.org/abs/2408.16725)；#317 [VideoLLM-MoD](https://arxiv.org/abs/2408.16730)；#328 [score density](https://arxiv.org/abs/2408.16765) | 2024-08-30 v1；较早权重、数据/技术稿不是同一事件。SALSA 的 ISCA 会刊 [Crossref](https://api.crossref.org/works/10.21437/Interspeech.2024-2499) 为 9 月 1 日 |
| New：Agent/检索 | #38 [EPO](https://arxiv.org/abs/2408.16090)；#291 [Jina-ColBERT-v2](https://arxiv.org/abs/2408.16672) | 2024-08-30 v1；[Jina 作者模型页](https://jina.ai/en-US/models/jina-colbert-v2/)明确区分 8 月 30 日 paper 与 8 月 31 日 release |
| Cross 音频模型入口 | #376 [WavTokenizer](https://arxiv.org/abs/2408.16532)，主类 eess.AS、关联 cs.LG/MM/SD，仅定点 | 同一波的 CS Cross，2024-08-30 v1；唯一投稿为 8 月 29 日 13:43:36 UTC。独立复核的 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2408.16532) 为 `arxiv.content/findable`，`registered=2024-08-30T01:46:53Z`；结合当期公告最早 00:00Z，整段落北京 8 月 30 日，不把登记时刻当公开时刻。原榜的 text overlap 指向不同的双层 [SemantiCodec](https://arxiv.org/abs/2402.12208)，未当作同核心重复 |
| Replacement | #425 [Gradient Descent Fails](https://arxiv.org/abs/2310.12660) v2；#443 [TEncDM](https://arxiv.org/abs/2402.19097) v2；#446 [GEAR](https://arxiv.org/abs/2403.05527) v3；#474 [Erasing Concepts](https://arxiv.org/abs/2405.07288) v2；#479 [Sparse-Tuning](https://arxiv.org/abs/2405.14700) v2；#493 [Manipulate-Anything](https://arxiv.org/abs/2406.18915) v3；#552 [LRP4RAG](https://arxiv.org/abs/2408.15533) v2 | 当日原榜 + formal history 确认精确版本；只核会改变设计条件、对照或结论的新增证据，不把既有机制重计首发 |

#### 代表性排除与版本信号

| 线索 | 具体处置 |
| --- | --- |
| #1 2408.16002；#6 2408.16012；#105 2408.16238 | 现有神经网络教程概述；把已有 LM 用作词汇特征估计器；点击率推荐领域迁移。均未改变当前主线机制，不为排除逐项追日期。 |
| #9 2408.16021；#69 2408.16154；#78 2408.16176 | 网络流量检测是已有 GNN/LLM 的垂类组合，无一般模型/平台证据；RetFound 眼科样本下的小样本公平变化为应用证据，未有独立通用测试；生物性状发现按项目暂停。安全相关只记录范围判断。 |
| #42 2408.16098；#106 2408.16241；#109 2408.16246；#227 2408.16506；#289 2408.16662 | 事件结构和 Transformer 应用论文为多项已有工作汇总，未凭总结重计；近似 compute-in-memory 未给与目标 LLM 主线的验证；姿态引导为特定视频增强；Space3D-Bench 的任务集合与整体模型差距不足以单独改变系统设计。 |
| #429 [DiffiT v3](https://arxiv.org/html/2312.02139v3)；#435 [Structured Graph Reasoning v4](https://arxiv.org/html/2402.01805v4) | 与各前一版文本比较：DiffiT 改图注、措辞与附录标题，仍是原 TMSA 和原评价；Graph Reasoning 的节点打乱、任务对照与路径枚举提示在 v3 已有，不凭重排重复。 |
| #457 [Heat Death v2](https://arxiv.org/html/2404.02325v2) | 与 v1 证明相邻式比较：将已缩放的 martingale 增量移为原始居中增量并放进 `1/(k+1)`，代数等价；适用条件与定理结论不变。没有新收敛或阈值主张。 |
| #473 [Mitigating Exaggerated Safety v2](https://arxiv.org/html/2405.05418v2)；#494 [VideoMambaPro v2](https://arxiv.org/abs/2406.19006v2) | 前者核 v1→v2 改作者排序、摘要措辞；未发现当窗防御机制/评估结论改变。后者当窗 v2 版本史标明撤回，不入表、不评分、不应用后出的 v3/v4 代替。 |
| #450 [Distributed Training Communication v2](https://arxiv.org/html/2403.07585v2)；#486 [Synthetic Audio v2](https://arxiv.org/html/2406.08800v2) | 前者收缩综述表述和架构说明，不见改变现有通信机制的证据；后者核 v1→v2 的 ActivityNet 类别数和数据描述纠错，非扩音频训练机制或新增主结果。 |
| #501 [MaskMoE v4](https://arxiv.org/html/2407.09816v4)；#525 [MatMul or No MatMul v2](https://arxiv.org/html/2408.11939v2)；#529 [LlamaDuo v2](https://arxiv.org/html/2408.13467v2)；#541 [Galley v2](https://arxiv.org/html/2408.14706v2)；#542 [Inverse-Q* v2](https://arxiv.org/html/2408.14874v2) | 相邻版正文定点比较。MaskMoE 本文差异未增路由；MatMul 修标题/注意力头与投影层指代，对照数据和测量没变；LlamaDuo 的迁移流程、跨 API judge、费用表在 v1 已有；Galley 的改动在引言与解释，不增稀疏执行实验；Inverse-Q* 主要署名和开头表述。 |
| #554 [VFLIP v2](https://arxiv.org/abs/2408.15591v2)；#510、#532（攻防主题） | VFLIP 邻版正文没有新增可采用防御机制或评价；两条进攻性初筛命中不纳流程、复现或应用，未据以形成安全判断。 |
| 原榜涉及用户暂停对象的条目 | 按授权排除，不借联合署名、镜像、模型页或等价稿恢复；原榜存在性不表示进入审阅。 |

## 每日机构入口

对历史源只检查注册表主题：按官方域限制，围绕 2024-08-30 的 publication/launch/model、训练、推理、多模态、agent、evaluation 同义词以及 8 月末相邻记录定点搜索；搜索界面的排名不是发布日或全量档案。少数现行目录不覆盖 2024，停于下列可确认邻界和当日原创文献，不以今日门户空集证明无发布。表外项目用于确认身份/日期，不扩为固定扫描。

| 来源 | 实际入口及停止点 |
| --- | --- |
| OpenAI / Anthropic | [Research](https://openai.com/research/)、[Anthropic Research](https://www.anthropic.com/research)以及官网域限制 August 2024 + 29/30 + Claude/GPT、安全研究。定点到 [NIST 2024-08-29 合作公告](https://www.nist.gov/news-events/news/2024/08/us-ai-safety-institute-signs-agreements-regarding-ai-safety-research)；属制度合作、无新模型评价机制，排除。未读目录全年。 |
| Google / Meta | [DeepMind Research](https://deepmind.google/research/) 与 Google Research 2024 分类（direct replay 受限）加域内检索；作者原稿命中 #89、#318。Meta [Research](https://ai.meta.com/research/) 和 [Blog p10](https://ai.meta.com/blog/?page=10)止于 8 月 28、29 与 9 月 18 之间的可读邻界，下载量文章不入；FAIR 署名 #139 与 #376 原榜核两篇。 |
| Qwen / DeepSeek | [Qwen Blog](https://qwenlm.github.io/blog/)日期定点 [Qwen2-VL](https://qwenlm.github.io/blog/qwen2-vl/)原作者标 8 月 29，非窗口；[DeepSeek 官网](https://www.deepseek.com/)、[API Log](https://api-docs.deepseek.com/updates/)和 [9 月 5 V2.5](https://api-docs.deepseek.com/news/news0905/)检查邻界，未找到 8 月 30 日新事件。 |
| Moonshot / Z.ai | [Kimi Blog](https://platform.kimi.com/blog)、[组织 GitHub](https://github.com/MoonshotAI)与 [Mooncake version history](https://arxiv.org/abs/2407.00079)的当日相关内容；[智谱 Research](https://www.zhipuai.cn/zh/research)、[CogVLM2 作者公告](https://github.com/zai-org/CogVLM2#news)列 8 月 30 论文，6 月 5 GLM-4V 已发布，不重复计。 |
| Seed / ERNIE / MiMo | [Seed Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[组织](https://github.com/ByteDance-Seed)和 [ERNIE Blog](https://ernie.baidu.com/blog/zh/)、[ERNIE 工程仓库](https://github.com/PaddlePaddle/ERNIE)，以官方域名/组织、2024 年 8 月末和模型/推理词定位；目前目录无完整可重建旧分页，停止于实际技术稿命中与当日榜。 [MiMo 模型仓库](https://github.com/XiaomiMiMo/MiMo)历史公开起点 2025 年 4 月，窗内不适用。 |
| MiniMax | [Blog](https://www.minimax.io/blog)及[中文版](https://www.minimaxi.com/blog)、[开源项目](https://github.com/MiniMax-AI)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)按 2024 年 8 月末、视频、模型系统查，明确 [Video-01](https://www.minimax.io/news/Video-01)与[同日合作通告](https://www.minimax.io/news/3-billion-interactions) 8 月 31 日；依官方日期排在窗外。 |
| 按需门槛 | 定点辨认 [MLPerf Inference v4.1](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)是 8 月 28 日公告，不构成本窗评估批次；后来 ICLR/ACL 会刊或接受状态只用于身份，不触发当窗 OpenReview 全批扫描。SALSA ISCA/Crossref 定点见上，不为其他 Interspeech 论文扩窗。 |

首批准入经独立校准，后续同类依据在不改窗口的条件下补审；Books 对照和结果留在日报 §4，验收留给非作者。未核源码运行、图像生成复现或实际部署。
