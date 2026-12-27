# 2023-04-27：04-26 BJT 当日公告和首批准入

检查窗口 UTC [2023-04-25T16:00Z, 2023-04-26T16:00Z)，作者开始检查 2026-12-25T09:44+08:00。

- [CS exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230426000000&to=20230426155959&filter=statuscode%3A200&output=json)62 条；[05:32:00Z 普通重放](https://web.archive.org/web/20230426053200/https://arxiv.org/list/cs/new)实际 200、1228997 bytes，Wed, 26 Apr 23、序号 1–544 完结（290 New、52 Cross、202 Replacements）。`id_` 版本若干 TLS/超时，不计为已读。本轮题摘只做 12 类的常见模型／上下文、训练与运行时、生成与世界/动作、检索与规划主题；不全类逐项消费 544。
- [当窗 exact company DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-25T16%3A00%3A00Z%20TO%202023-04-26T16%3A00%3A00Z%5D&page%5Bsize%5D=300)三页 713 条，原窗首发只按具体 DOI；下列项的独立 DOI 原件已核 `arxiv.content`、`findable`、最早界 04-26T00:00Z，组合工具均限 BJT 04-26。依据 [同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md) Tue 20:00 EDT。尚需排除任何具名更早正文。

| 待校准的实际完整 v1 题摘 | 明确新命题／评分与 owner |
| --- | --- |
| [Stable and low-precision training](https://arxiv.org/abs/2304.13013v1) 登记 01:09:23Z | 对 CLIP ViT-Huge 的 int8 linear 分解、BF16 质量差和低精度可用路径，以及滞后几步的 AdamW 二阶矩不足与损失尖峰的受限诊断。读取 exact-v1 后区分 2023 int8 的实测硬件与 FP8 模拟；预警不是跨模型保证。3+3+2=8，`TRAIN-PRETRAINING`。 |
| [Patch Diffusion](https://arxiv.org/abs/2304.12526v1) 00:57:51Z | 由整图训练转为带位置的随机尺度 patch，在训练丢掉部分跨区显式交互，采样仍整图；需同样本、同分辨率、同目标质量对照 wall clock，确认小数据域。2+2+3=7，`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| [State Spaces Aren't Enough](https://arxiv.org/abs/2304.12776v1) 01:03:48Z | 旧递归状态压缩可省存储但不保证可按目标 token 访问源句；翻译中 S4 的长句反侧与加入注意力恢复。核 S4/RNN/Transformer、参数、方向与可读取全部源的位置，不外推所有 SSM。3+2+2=7，`MODEL-LONG-CONTEXT`。 |
| [Multi-Chain Reasoning](https://arxiv.org/abs/2304.13007v1) 01:09:14Z | 基于 CoT 的答案投票丢掉可互补的中间证据，整合多个推理候选的片段；区分真实证据核对、生成解释与相同采样预算的对照。2+2+2=6，`AGENT-PLANNING`。 |

代表排除拟供抽检：2304.13009 用现有 Visual ChatGPT 处理遥感影像，只作领域迁移与局限，不证基础视觉模型机制；2304.12562 用 ChatGPT 和已有软件需求检索指标做特定领域 zero-shot 对比，无新检索执行或评估混杂证据；2304.12561 训练时选高质量帧/文本的机制局限于吸引式短视频封面＋标题任务，不准入通用生成机制。PEFT-Ref 作为参考架构需要先验它是否有独立 adapter 复用/组合条件而不是分类综述，再定入排；AudioGPT 仅查系统拼装和评估约束，不使用任何音乐输出。另待看本日 RPTQ、DiffFit、SwiftTron 和 ICL 这几项精确修订指示。

机构发现：OpenAI RSS 1492 条 BJT 当窗为零，Research CDX 索引有 07:47:37Z，已恢复的实际重放见后节。Google [本窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-25T16%3A00%3A00Z&published-max=2023-04-26T16%3A00%3A00Z&max-results=50)一项 [LayerNAS](https://research.google/blog/layernas-neural-architecture-search-in-polynomial-complexity/)为 `2023-04-25T10:20:00.002-07:00` → 04-26 01:20 BJT，其复述的同核心 [2304.11517](https://arxiv.org/abs/2304.11517v1)已在 [04-25 同期官方 New](https://web.archive.org/web/20230425094818/https://arxiv.org/list/cs/new)核同标题/主题；本日博文传播不改变论文首公开，独立查新 release 才重开。DeepMind/Google publications、FAIR、Anthropic、Qwen、DeepSeek、Kimi、MiniMax、智谱和文心的定日 exact CDX 均 HTTP 200 空，不宣布零命中。两个 GitHub REST 首轮 403，恢复结果见后节。

## 第二批比较与 Replacements

- [PEFT-Ref exact v1 §§2–5](https://arxiv.org/html/2304.12410v1#S2.SS2)读完整题摘后核模块属性、复杂度和性能依据。框架区分插入点、输入、顺序及共享/替代属性，确实比单列参数量更好比较；其 §4 理论分解和汇总的既有结果不提供固定基座与同一任务的组合干预，§5 的组合方向不是新实现或通过正确性核验的交换协议。Ch30 已分参数、训练 activation、base 兼容、部署 rank 与来回变换费用；未见本窗足以改变具体组合/复用决策的证据，提议代表排除，不以主题相关即入选。
- [AudioGPT exact v1 §§3–6](https://arxiv.org/html/2304.12995v1#S5)读完整题摘及其普通语音/声音系统和评测说明；不取音频、声纹或音乐工件。语言模型经输入转换、意图匹配已训练专用执行器并返回载荷；§4 提出的跨轮一致性、能力和鲁棒性审查有启发，§5 主证为 12 轮案例及单类演示，未见冻结同一批工具、模型、请求人口和调用预算，证明不同编排机制导致可复用收益。作为代表性系统拼装排除，保留跨轮输出被误用的评测问题，不作新音频模型结论。
- RPTQ [v2](https://arxiv.org/html/2304.01089v2) → [v3 Appendix A.2](https://arxiv.org/html/2304.01089v3#A1.SS2)，当窗 Replacements，v3 原提交 04-25 06:29Z。新增 Table 4 的 SmoothQuant 对照与 Table 5 的同分组数 PEG 对照，测试 OPT 下 WIKI/PT/C4 与多种位宽；如 OPT-30B 的 WikiText2 W4A4，SmoothQuant 18435.66、RPTQ 11.15；切到 W4A8 则 SmoothQuant 9.96、RPTQ 10.22，优势并不跨位宽。既有重排聚类量化机制不重计，原 Tables 1–3 的若干数值也变，不能把 v2 的量级原样带到修订。仅采用确版下的 PPL 与配置敏感性，缩放/聚类/不同 kernel 的复用成本不由 PPL 决定，不授 TensorRT 支持或服务净收益。拟重要修订不重复评分；待核同位宽、group 与 calibrator 后确定现有 Ch49 或仅报告。
- ICL demo [v2](https://arxiv.org/html/2303.08119v2) → [v3 Appendix B](https://arxiv.org/html/2303.08119v3#A2)，当窗 Replacements，v3 原提交 04-24 22:28:54Z。重读 v2/v3 §4、Figs. 11–12：GSM8K/CSQA 的无 CoT 反侧在 v2 就有；两版按给定 query 和固定模型单例胜负归组，v3 改称 positive/negative。撤回“新增无 CoT 证据”的初稿判断，作为具名修订排除；仍不把依赖答案的分组当部署标签。
- SwiftTron [v1](https://arxiv.org/html/2304.03986v1) → [v2](https://arxiv.org/html/2304.03986v2)，当窗 Replacements；v2 原提交 04-25 10:29:58Z。定点对照整数数据流、MHSA 和综合结果；章节简称、引用与致谢变，受核数值未见新增、仍是工艺综合，不当硅后实测新版本。DiffFit [v2](https://arxiv.org/html/2304.06648v2) → [v3](https://arxiv.org/html/2304.06648v3)，v3 原提交 04-25 11:57:21Z，同榜 Replacements；主体、结果表数值与 Appendix 7.1 放 gamma 的机制一致，主要措辞和标注改写，不因 v3 重收精调能力。两项均作为独核抽检，比较不含全部图资源哈希。

## 机构缺口复尝

- [OpenAI Research 07:47:37Z](https://web.archive.org/web/20230426074737id_/https://openai.com/research)实际重放 200，原 HTML `/tmp/asd-0426-openai-074737.html`。首面约定范围的 20 条去重正文链接（另有 Overview），最新显示 03-17，定点读到 2022-01；与 News RSS 全窗空并列，快照仅到 15:47 BJT，不证明其他出版通道。LayerNAS Atom 重发的真实日期边界见上。
- [ChatGLM REST 当窗](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-25T16%3A00%3A00Z&until=2023-04-26T15%3A59%3A59Z&per_page=100)复尝 200、一条。实际[补丁 `286b4cb`](https://github.com/zai-org/ChatGLM-6B/commit/286b4cb8f4175865fd0736d36e032ad08ca7ad43.patch)只把社区 [ChatSQL](https://github.com/yysirs/ChatSQL) 链进 `PROJECT.md`，不是官方代码或新发布；社区项目公开的 [Releases](https://api.github.com/repos/yysirs/ChatSQL/releases?per_page=20) 与最早 Issues 查询均空，不能用这个结果证明第三方首次公开日。没有独立的当窗制品证据，不作正面采用。[ERNIE develop 日期 REST](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-25T16%3A00%3A00Z&until=2023-04-26T15%3A59%3A59Z&per_page=100)复尝 200/空，不代全产品。其他精确入口的 CDX 空不外推。

Seed [US 年目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)共享原 11/11，未标示续页；按本窗 04-26 BJT 重算无项，现有 US 博客年档为空。MiMo [小米 2025 Q1 原披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代公开于 2025-04，不适用。

**续跑：**[非作者准入](ADMISSION_INDEPENDENT.md)通过四个确版首次候选与 RPTQ 一条修订；作者证据确版缓存 `/tmp/asd-0427exact/`。ICL v3、AudioGPT、PEFT-Ref 等按具名理由排除，待整日复核。Books 窄幅提案另存，未写书。
