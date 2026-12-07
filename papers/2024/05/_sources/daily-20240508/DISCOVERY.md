# 2024-05-08 Daily 来源与筛选

北京时间 2024-05-07 的 UTC 半开区间为 `[2024-05-06T16:00:00Z, 2024-05-07T16:00:00Z)`。[回日报](../../08/README.md)

- [当时公告规则](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)的周一 20:00 EDT 为北京时间周二 08:00。窗内 [02:47:38Z](https://web.archive.org/web/20240507024738id_/https://arxiv.org/list/cs/new)及[15:03:21Z](https://web.archive.org/web/20240507150321id_/https://arxiv.org/list/cs/new)同期原榜页头均写 Tue, 7 May 24，栏目序号 680 New、63 Cross、452 Replacement 及 1–1195 单页。前后解压 SHA 分别为 `e932e668647f0fb1e2f4f3a3a62798fbe282737131773e2de42b680108b301a4` 与 `e4c8a07b73a220964e3cc307b5eebbf186c73b6057a79470ad4bb773f793fb33`。逐栏实际项目位置核验以原榜为准。
- [DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-05-06T16%3A00%3A00Z%20TO%202024-05-07T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10) `arxiv.content` 的当窗取首 10 与总量 1,403 条元数据，用来交叉核对身份和日期。OAI `arXivRaw` 的 05-07 UTC `cs` 日期片仅作身份提示。项目分类交集为 New 492、Cross 41、Replacement 342，分类内再按主题收窄，宽源不直接进入逐项审阅。
- 主题查询聚焦 attention、KV、MoE/adapter、数值与稀疏、训练和分布式、检索/索引、Agent、视觉生成和时序。相关标题浏览补查，命中但范围不清时读完整题摘。N659 医疗专域、N660 风险机制、N603 综述先关闭，无可采用机制记录。独立校准看 N145/N225/N257/N309/N354/N414/N480/N634 与上述代表排除。
- [OpenAI SDK 1.26.0 exact patch](https://github.com/openai/openai-python/compare/v1.25.2...v1.26.0.patch)与 [PyPI](https://pypi.org/pypi/openai/json) 的 first wheel 固定其日期。仅流式事件消费，不把这里首包当作服务端计费部署证据。
- New 的题目补查到 #680，重点含 #55、#69、#133、#221–246、#250–269、#318、#365、#387–440、#460、#467、#480、#486、#588、#634；#456 的边界仅保留为安全研究筛选，未纳入操作性攻击内容。Cross #681–743 中相关标题按原始版本去重，看更早版本提交与公开角色，不把跨列重挂另计首次公开。
- Replacement 按同一主题及纠错信号锁定 #754、851、854、896、901、914、918、925、940、942、949、954、992、1008、1043、1044、1051、1052、1075、1076、1096、1107、1115、1116，逐项核榜上版本，因终态信号或重要差异定点回看上一版。#1043 数量幻觉、#1075 语义重构及 #1107 Self-Explore 的主要正文内容保持；#1115 BLINK 比较 v2/v3，差异在附录图注编号和来源说明，未新增主张。#901 鲁棒 RAG 核到 ColBERT、Google 检索与两类对照均已有，#942 v1 已有 R-Tuning-U 熵与额外变体。#1116 [作者版本史](https://arxiv.org/abs/2404.12678) v2 同周期标记撤回及实验问题，仅留排除，不用其测量。

- 非作者复核提出 New #47/#183/#209/#282/#336/#391/#392/#412/#461/#525/#618/#650/#658，核原榜并以精确正文补入，均仅采用 §4 的有限技术命题。#282 IceFormer 在 [05-07T01:51:31Z 作者页](https://web.archive.org/web/20240507015131id_/https://yuzhenmao.github.io/IceFormer/)同窗原件内可证。较早初始仓说明只有项目身份，ICLR camera-ready 与本窗 arXiv 方法和 CPU 对照同家族，只记一次。R851/R992/R1076 的真实增量以 v2/v3、v1/v2 的必要段定点订正。

## 机构与工程停止位置

- OpenAI [数据说明](https://openai.com/index/approach-to-data-and-ai/)为数据合作口径，无可采用训练机制。最早可见回放索引 UTC 05-07 16:47:33，窗外索引不能断言当日首发。图像来源一项有窗内文章原件，详见报告。Anthropic 同看 SDK 公共包和 API 变更，没有本日分发。
- Google 读实际五月博客档、DeepMind 论文分页与 Gemini/Vertex 记录，保留缺日档；未访问暂停的具体身份。Qwen1.5 迁移后的 ID `752925682`、旧 GLM/CogVLM、DeepSeek Coder/MoE、Kimi Cookbook 的窗口是 UTC 05-06 16:00 到 05-07 15:59:59。此前率限后按响应恢复时钟复查，8 个定点工程切片全返 HTTP 200。六条为空，Llama3 一条 tokenizer 注释，Llama Cookbook 四条变更。#482 为早公开模板 guard，#485 为教程，#486 的 README/config 支持为早公开补丁；与 #488 主支的实际评估消费 API 变化分开。
- DeepSeek-V2 [前版 PDF](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V2/e23eeb51/deepseek-v2-tech-report.pdf)及 [本窗 PDF](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V2/8db5218e29442294b5ab5b64c3f466bfa07418fe/deepseek-v2-tech-report.pdf)核 1,286,412 和 1,286,453 字节。[公开事件原分片](https://data.gharchive.org/2024-05-07-15.json.gz)记录 PushEvent `38168050215` 在 `2024-05-07T15:39:35Z` 更新 `refs/heads/main` 至 `8db5218e29442294b5ab5b64c3f466bfa07418fe`。两版 Fig.1 都有 activated parameters 横轴及原厂 42.5% 降成本比较，抽取顺序在重排后改变。§2 的 MLA/专家路由和 §4 的 GRPO 对照保有原有机制，未从图与表重排新增同家族采用。技术稿首公开仍归北京 05-06。
- 百度五一后服务日志明确 05-07 支持已有 ERNIE-3.5/4.0-8K-0329 与 ERNIE-Character-8K 的对话/续写，另有既有 `bce-reranker-base_v1` 的 SDK 入口。服务列表变化未带新模型或重排序机制，05-09 的服务升级另属后日。Seed 分页差额按 §5 保留。当日仅用实际触发的工程入口，无额外周频来源。

## 恢复位置

作者证据、来源和 Books 判断已落。整份报告已通过非作者独立终审，详见正本 §6。腾讯混元及已停身份未访问。其它窗口仅在确切原件核对同族首公开或版本时交叉使用。
