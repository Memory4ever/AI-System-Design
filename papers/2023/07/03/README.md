# Daily Research — 2023-07-03

**规范：** V3
**窗口：** 2023-07-02 ～ 2023-07-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T14:30:35+08:00

## 1. 结论

北京时间 07-02 没有新的常规 arXiv 公告。六份窗内回放均为 06-30 版的 475 条，随后恢复的 07-03 版是 423 条，属下一公开日。**两项真正落窗的增量来自作者公开代码仓**：CAB 为长序列 benchmark 补 FlashAttention 结果与适配文件，ChatGLM2-6B 合入 OpenAI 兼容端点的流式响应修复。两项分别核到公开 push 或 merge，不以 Git 作者时间作归属。

2 个确定落窗的制品修订均按原件完成审阅与独立复核。CAB 的适配文件不能独立复现作者榜单，仅报告确版事件；ChatGLM2 的结论限协议封帧与结束事件，客户端可见时序已由 Ch62 承载。未改 Books。Conformer LLMs 的作者正文标 Jul 02 上传，但时区/公开字段不明，隔离在 §5，不计候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 项按北京时间过滤，07-02 为 0；[06-29 Insights](https://openai.com/index/insights-from-global-conversations/) 至 [07-06 Frontier AI Regulation](https://openai.com/index/frontier-ai-regulation/) 是 RSS 邻接项。[旧 Research](https://web.archive.org/web/20230714043541id_/https://openai.com/research)交叉检查。 | 已检查 | 限公开 RSS/研究索引。 |
| SRC-ANTHROPIC | [当期 News 数据](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news)的 [GlobalOpinionQA 06-29](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models) 与 [Claude 2 07-11](https://www.anthropic.com/news/claude-2) 邻接；按 `publishedOn` 换算北京日期。 | 已检查 | 恢复索引无 07-02 条目。 |
| SRC-GOOGLE-AI | [Google Research 单窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-07-01T16:00:00Z&published-max=2023-07-02T16:00:00Z&max-results=50) 实返 0、无 next；[DeepMind News 近窗页](https://deepmind.google/blog/page/11/)及作者原稿补检。07-02 媒体报道指向 [Google 原帖](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/)，原 `published` 在北京 06-30。 | 已检查 | 不把旧稿转载或年度卡片计为首公开。 |
| SRC-META-AI | [07-01 FAIR Blog](https://web.archive.org/web/20230701081945id_/https://ai.facebook.com/blog/)与[07-06](https://web.archive.org/web/20230706190537id_/https://research.facebook.com/publications/)、[07-13](https://web.archive.org/web/20230713100311id_/https://research.facebook.com/publications/)论文卡片跨过本窗；同家族原稿查重。 | 已检查 | 两次日期相邻检查仅覆盖恢复列表；未来出版卡不能证明上线时刻。 |
| SRC-QWEN | 对照 [04-11 通义千问原公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support)、[07-04 旧站](https://web.archive.org/web/20230704190429id_/https://tongyi.aliyun.com/)和 [08-03 开源稿](https://qwenlm.github.io/blog/qwen/)。 | 受阻 | 回放未提供同期学术/技术目录数据，不能由首个开放权重倒推无其他公告。 |
| SRC-DEEPSEEK | [官方公开仓按创建排序](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=10)首仓现为 10-20 创建的 DeepSeek-Coder；[政府回顾](https://www.szlh.gov.cn/zmhd/wdzsk/content/post_12009943.html)仅给成立月份。 | 受阻 | 缺 07-02 同期索引或明确的研究来源启用时间，不认定不适用。 |
| SRC-MOONSHOT | [Kimi 平台](https://platform.kimi.com/blog)与[公开研究目录](https://www.kimi.com/blog/)，复查[站点仓截止日窗](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?until=2023-07-02T16:00:00Z&per_page=100)返回空，组织仓历史最早是 03-28 档案页。 | 受阻 | 缺当期可枚举的技术列表或带日期的论文实体。 |
| SRC-TENCENT-HUNYUAN | 按用户指令继续暂停，未访问入口或替代源。 | 受阻 | 只在用户授权恢复后定点补本窗。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[ChatGLM2 GitHub 当窗](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?since=2023-07-01T16:00:00Z&until=2023-07-02T16:00:00Z&per_page=100) 3 项含提交与合并关系；[PR #150](https://github.com/THUDM/ChatGLM2-6B/pull/150) 合并为 1 个实质修订。[模型文件历史](https://huggingface.co/zai-org/chatglm2-6b/commits/main/modeling_chatglm.py)没有 07-02 独立确版更新。 | 受阻 | 已审 ChatGLM2 具名修订；现代目录不能恢复全体前代 GLM 同期原件。 |
| SRC-BYTEDANCE-SEED | [2023 官方英文论文列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=0&order_desc=true) 从 token 0 走到 10，现 11/11；2023 Blog 0，无下一页。重筛 07-02，近邻为 06-13 PolyVoice 和 08-28 MagicEdit。 | 已检查 | 当前英文目录可见项已查尽；旧总数不一致不等于缺页已复原。 |
| SRC-BAIDU-ERNIE | [千帆历史版本表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 05-16 到 07-04 的近邻，及 ERNIE `develop`、`release/v1.5` 的 07-02 单窗 GitHub 列表（均空）。 | 已检查 | 仅覆盖公开模型、技术目录及列明分支，不代表所有内测活动。 |
| SRC-XIAOMI-MIMO | [官方 MiMo 仓](https://github.com/XiaomiMiMo/MiMo)与[小米一季报第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)把该研究来源首款开源推理模型放在 2025-04。 | 不适用 | 仅对 MiMo 来源成立。 |
| SRC-MINIMAX | [官方研究博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)与[公司发行文件第 202 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)对照 05 月 abab5.5、06 月 Talkie、11 月语音模型。 | 受阻 | 缺当期日级技术公告目录；Talkie 产品月节点不是 07-02 技术事件。 |
| SRC-ARXIV | [2023 公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L41)及[实际回放对照](../_sources/daily-20230703/DISCOVERY.md#arxiv-周末日界)：窗口内六份旧版全量身份对齐；07-03 回放证实随后换版。另核 07-02 UTC OAI、日期分开的 DOI 登记及具名误标。 | 已检查 | 不覆盖作者独立发布；Conformer 作者上传日界另列。 |
| 表外：[CAB 作者仓](https://github.com/Shark-NLP/CAB) | 查主线公开活动、此前 HEAD 到当窗最后 HEAD 的 7 个 push 及确版差异，发现 1 个家族的 FlashAttention benchmark artifact 增量。只调阅同家族论文，不做会议/每周源扫描。 | 已检查 | 积分表与新增代码之间缺可追踪运行闭环。 |
| 表外：[ChatLaw 作者仓](https://github.com/PKU-YuanGroup/ChatLaw) | 核 4 个窗内 push（含 Gradio demo），与 [原稿 v1](https://arxiv.org/html/2306.16092v1)及公开登记对读。 | 已检查 | demo 和 README 差额不把此前论文重新归成当日贡献。 |
| 表外：[Conformer LLMs 作者上传全文](https://www.researchgate.net/publication/371983870_CONFORMER_LLMS_-CONVOLUTION_AUGMENTED_LARGE_LANGUAGE_MODELS) | 匹配 [arXiv v1](https://arxiv.org/html/2307.00461v1) 的作者、结构、实验表与 DOI。 | 受阻 | 公共详情展示的是日期级上传字段，无法独立限定北京时间公开日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CAB：FlashAttention 结果与适配器](https://github.com/Shark-NLP/CAB/compare/6aab7f81229c94dfdc869247f9b44bff78edb779...0e496969545d5cb7c76b87de56d9d8b7600d0ba4) | 2023-07-02 | 在以结构近似为主的长序列比较中补 IO 优化的 exact-dense 对照，不过两个 self-attention 模式的结果尚不能支撑同配置归因；2 + 1 + 2 = 5 | 深入完成 | 仅报告 |
| [ChatGLM2-6B：OpenAI 兼容端点的 SSE 修订](https://github.com/THUDM/ChatGLM2-6B/pull/150) | 2023-07-02 | 模型逐段 yield 不等于客户端收到有效事件；修订把分帧交给 SSE responder 并加终止 sentinel，要求独立验收 wire/客户端时序；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`PLATFORM-GATEWAY` [Ch62：观测与容量反馈](../../../../books/part-06-ai-infrastructure/62-gateway.md#观测与容量反馈) |

## 4. 证据与知识整合

### [CAB：FlashAttention 结果与适配器](https://github.com/Shark-NLP/CAB/compare/6aab7f81229c94dfdc869247f9b44bff78edb779...0e496969545d5cb7c76b87de56d9d8b7600d0ba4)

7 次同窗公开 push 合并为一个 artifact 事件。结果横跨 causal/noncausal self-attention，不覆盖两种 cross-attention。CAB 的 causal LM（GPT-2）表给 FlashAttention PPL 16.02，但 vanilla 同栏空缺；noncausal 的 MLM PPL 3.26 与 SR 的 PSNR 21.82/SSIM 0.583 也反映不同任务结果，不能直接读成 kernel 提升或退化。关键反证是确版适配器的初始化/shape/注册链和成绩表不闭合，且新增 delta 没有给运行记录或新的 FlashAttention efficiency-length 交点。源码支持的是发布了代码和表格，不证明表格由末版代码生成。已有 [Ch22 的 dense IO/成对计算区分](../../../../books/part-02-model/22-long-context.md#prefill-的-attention-成对成本) 与 [Ch66 的执行对象绑定](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) 不需要靠这批不可归因的分数改写。详见[确版证据](../_sources/daily-20230703/EVIDENCE.md#cabflashattention-对照的有限增量)。

### [ChatGLM2-6B：OpenAI 兼容端点的 SSE 修订](https://github.com/THUDM/ChatGLM2-6B/pull/150)

PR 的公开 merge/主线更新在北京 22:10。模型生成迭代器未改；HTTP demo 从手拼 SSE 数据行的通用 streaming response 换成 SSE responder，模型输出增量仍在迭代器中形成，结束时另行发送协议 sentinel。提交报告原路径常把内容积到末尾才被客户端看到；差额本身不能证明缓冲的具体层，也不证明部署后 TTFT、TPOT 或并发改善。[Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md#观测与容量反馈) 已直接区分写流时间、客户端可见时刻和协议收尾，仅给作者代码提供一个局部反例，不改共享书稿。详见[证据和边界](../_sources/daily-20230703/EVIDENCE.md#chatglm2sse-修订)。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、Books 或无遗漏断言：**

- [Conformer LLMs](../_sources/daily-20230703/DISCOVERY.md#主题线索与确版排除)：arXiv v1 的公告可限定在北京 07-04，作者公开全文另显示 Jul 02 上传，但缺时区和公开时间原字段。找到带时区的公开上传/发布记录或窗内可访问此正文的当期快照才判断 07-02 候选与本家族日期；之后也只核小模型的 causal convolution 对照，不预认普适效果。
- CAB 的跑分归因只在取得当期确版训练入口、版本/配置、seed、日志及 baseline 对照时重开。现有适配文件不能认证表格是本版本跑出的，只保留公开仓库差异。
- Qwen、DeepSeek、Moonshot、早期 GLM 其余研究、MiniMax：取得同期官方技术目录、具名确版或能界定来源启用日的原件，才逐源重开，不以检索空页证明无遗漏。腾讯混元只在用户解除授权暂停后重开。Seed 的旧总数差异仅在恢复缺失具名实体时定点比对。

## 6. 复核

复核者：主协调会话（非本日报和底稿作者）
结论：通过

按原始回放独立解析六份同窗各 475 个唯一 ID 及顺序，与 06-30 旧版相同；复核后界仍旧榜与随后 423 个 07-03 项，不把抓取钟当公告钟。抽查 Google Atom、本月官方稿及具名日期排除，复点 PatternGPT/MissDiff 的精确 arXiv DOI 登记和 Conformer 的确版/作者上传字段；ChatLaw 的窗内 UI/文档变更不是新论文机制。独立过滤 GitHub 两个小时的公开事件，确认 CAB 的 push `30142168899`、ChatGLM2 的 merge/push `30143367041` 与 `30143367071`；对读两项精确差异、CAB 论文表格、Ch62 客户端可见时序段。确认适配器不为榜单背书，SSE 修订不证明性能变化或缓冲原因。没有要落入 Books 的改动；抽核不扩为全部未恢复的机构档案。
