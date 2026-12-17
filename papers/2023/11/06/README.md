# Daily Research — 2023-11-06

**规范：** V3
**窗口：** 2023-11-05 ～ 2023-11-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:13:00+08:00

## 1. 结论

本窗可保留三家族的窄证据。Grok 发布时补做了作者所称数据收集期之后公布的一份数学试卷，能缓和对旧公开榜单的疑虑，不能证明不存在污染。ChatGLM3 的流式序列化提案消除一个具体依赖断点，但本窗尚未合并。DeepSeek-Coder 的两处依赖文件变更处理清单语法和版本下限，不是模型改进。

三家族分别做标准审阅、纠错深入审阅和局部处置；没有 Books 改动。arXiv 常规公告按历史日程和实际榜页核实无本窗新榜。Seed 恢复 11/12 条记录，逐条日期均不落窗；未取得的一条单独保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,457 个 `pubDate` 按北京时间筛窗为零，DevDay 公告为 11-06 | 已检查 | 只代表可解析 RSS 切片 |
| SRC-ANTHROPIC | [官方 Research](https://www.anthropic.com/research)与[本窗政策综述](https://www.anthropic.com/news/policy-recap-q4-2023)；后者无新增技术实验 | 受阻 | 缺可确认同期目录开止范围的 Research 归档，已处理具名综述 |
| SRC-GOOGLE-AI | [Research 11 月 Blog](https://research.google/blog/2023/11/)到 11-01 页尾，11-03 和 11-07 之间无条目；[DeepMind Publications](https://deepmind.google/research/publications/)与日期/模型主题定点补检 | 受阻 | 当前和搜索不能证明当时两个 Publications 的日级覆盖 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、领域及本窗日期补检；[同期 CDX](https://web.archive.org/cdx/search/cdx?url=ai.meta.com/research/&from=20231104&to=20231106&output=json&filter=statuscode:200)此查询唯一捕获在目标窗后 | 受阻 | 缺本窗 Research 原目录或带日期具名内容 |
| SRC-QWEN | [Qwen 主仓近窗](https://github.com/QwenLM/Qwen/commits/main/?since=2023-11-04&until=2023-11-06)两条均是 11-06 的 Int8 链接和合并；[Qwen Blog](https://qwenlm.github.io/blog/)及[官方 2.0 发布](https://www.alibabagroup.com/zh-HK/document-1656794610027986944)的相邻线索 | 受阻 | 单仓切片已核；缺历史 Blog 可核的本窗目录 |
| SRC-DEEPSEEK | [Coder 主干近窗](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-04&until=2023-11-06)，转北京时间 9 条（7 README、2 依赖记录）均看差分，按家族一条 | 已检查 | 确版 Coder 相关主干与依赖修订，不外推历史站点全集或权重首发 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)止于 2024-05-29，定点补查本窗的长上下文与模型发布 | 受阻 | 2023 技术归档不可用，不能按零处理 |
| SRC-TENCENT-HUNYUAN | 用户授权继续暂停 | 受阻 | 未检索；仅在用户授权后恢复 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research)与 [ChatGLM3 当窗主干切片](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-11-04&until=2023-11-06)；从 2 条目标日 Git 时钟回到 PR 确认 #167 是提案，另一条只加演示 | 受阻 | 具体制品已审；缺智谱 Research 同期全量可分页目录 |
| SRC-BYTEDANCE-SEED | [2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)用 `x-tt-locale: US` 返回 11/12 条实体，均按北京时间筛为窗外；`CN` 仅计数 | 受阻 | `has_more=false` 但差一实体，需具体标题与日期而非另无实体计数 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)及[具名旧发布](https://developer.baidu.com/article/detail.html?id=2143694)，本次 ERNIE 4.0 原发布为 10-17；定点补查 11-05 语言模型主题 | 受阻 | 不用当前目录回推旧站全覆盖 |
| SRC-XIAOMI-MIMO | [MiMo 系列官方仓](https://github.com/XiaomiMiMo/MiMo)首批公开记录属 2025 | 不适用 | 不外推到小米的其他研究 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)现行可见文章尾到 2025-10，并补检 2023 本窗模型、生成和训练源 | 受阻 | 无所需 2023 归档或具名官方原件 |
| SRC-ARXIV | [2023 适用日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)与[窗首](https://web.archive.org/web/20231104161447id_/https://arxiv.org/list/cs/new)、[窗尾](https://web.archive.org/web/20231105155750id_/https://arxiv.org/list/cs/new)完整原榜均显示 11-03 旧公告；美东切换 EST 后周日名义公告落北京 11-06 | 已检查 | 当前只约束常规 CS 公告；605 条是旧榜合计，不是本窗候选 |
| 表外：[xAI](https://x.ai/news/grok) | [发布帖](https://x.com/elonmusk/status/1721027243571380324)和[同期 x.ai 原站正文](https://web.archive.org/web/20231105051542id_/https://x.ai/)，评测、工程、early access 均已读 | 已检查 | 本窗具名正式发布，不主张可确定技术全文全球首现或所有用户普遍可用 |
| 表外：[01.AI](https://github.com/01-ai/Yi) | 官方发布回顾写 11-05，但 HF、ModelScope、GitHub #28 的两款 200K 权重/仓库事件联合证据均指向北京 11-06 | 受阻 | 回顾未明确时区；缺北京 11-05 的同权重或可验证的公开原件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [xAI：Announcing Grok](https://web.archive.org/web/20231105051542id_/https://x.ai/) | 2023-11-05 | 正式发布用较晚公布试卷补充常用榜单对比，部分控制评价提示与采样；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [训练污染证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [ChatGLM3 PR #167：fix openai_api pydantic error](https://github.com/zai-org/ChatGLM3/pull/167) | 2023-11-05 | 纠错提案：缩小流式 JSON 序列化对旧 Pydantic 参数的隐含依赖；2 + 2 + 1 = 5 | 深入完成 | 仅报告：修复特定调用路径，并非 API 协议或模型机制变化 |
| [DeepSeek-Coder：主仓清单修订](https://github.com/deepseek-ai/DeepSeek-Coder/commit/7ea6c3d87f12519d9f92ccf5011eedee3a1c9b7c) | 2023-11-05 | 修正不能解析的安装清单，并另调 demo 的依赖范围；2 + 1 + 1 = 4 | 已关闭 | 仅报告：依赖声明和局部安装边界，不证明生产兼容或性能 |

## 4. 证据与知识整合

### [xAI：Announcing Grok](https://web.archive.org/web/20231105051542id_/https://x.ai/)

首次明确发布帖的 `created_at=2023-11-05T04:50:44Z`（北京 12:50），随后 `05:15:42Z` 的 x.ai 回放含实际发布与 early access 正文。不是用今天迁移页的标签取得日期；不承诺权重开放或所有用户都可用。「The journey to Grok-1」说明公共基准难排除训练污染，于是用作者所称数据收集之后发布的一份匈牙利高中数学试卷补评，使用相同提示和温度 0.1，表中为 1-shot，人工评分为 Grok-1 59%、Claude 2 55%、GPT-4 68%。没有独立核验语料、重复运行或评分员一致性，不能用一份试卷的差距说明稳定排序，也不能证明其他模型训练截止或工具环境一致。[Ch66 的证据边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据)已将数据血缘、行为探针和运行时证据分开；发布日期只是辅助控制。

常规基准的配置并非每模型一致（MMLU 表含额外 CoT），工程段只证厂商自述的 Kubernetes/JAX/Rust 及故障处理方向；无可比训练 FLOP/墙钟、失败统计或真实 X 检索接口的受控评估。没有把成本宣传、来源即时性或安全承诺纳入 Books。

### [ChatGLM3 PR #167：fix openai_api pydantic error](https://github.com/zai-org/ChatGLM3/pull/167)

PR 公共创建 `2023-11-04T17:06:43Z`，合并 `2023-11-06T02:21:38Z`，这里只审北京 11-05 的修订提案。[确版差分](https://patch-diff.githubusercontent.com/raw/zai-org/ChatGLM3/pull/167.diff)在首帧、循环帧和结束帧统一去掉 `.json()` 的 `ensure_ascii=False`；不改 `[DONE]`、协议事件或模型推理。[Pydantic v1.10.13](https://github.com/pydantic/pydantic/blob/v1.10.13/pydantic/main.py#L461-L505)允许一般 JSON dump 参数，[v2.4.2](https://github.com/pydantic/pydantic/blob/v2.4.2/pydantic/main.py#L975-L1002)的旧入口则拒绝非空 `dumps_kwargs`。这解释具体报错如何截断推流；V1 转用默认转义可能改变 JSON 文本的字节形式，不意味着解码字符语义改变。旧入口弃用仍未消失，未运行完整 FastAPI/Pydantic 联合环境、客户端或模型；不是全面迁移和发布成功的证明。

### [DeepSeek-Coder：主仓清单修订](https://github.com/deepseek-ai/DeepSeek-Coder/commit/7ea6c3d87f12519d9f92ccf5011eedee3a1c9b7c)

主仓把 `transformers>=4..35.0` 改成 `transformers>=4.35.0`，另一个 [demo 清单](https://github.com/deepseek-ai/DeepSeek-Coder/commit/4f1e96627421c25d3320af826da2efdd7f5c652c)将 `==4.34.0` 改成 `>=4.35.0`。本地标准 requirement 解析器对旧主仓表达式抛 `InvalidRequirement`、对新表达式和旧 demo 表达式均可解析。GitHub 公开 PushEvent 和上游时间见[发现记录](../_sources/daily-20231106/DISCOVERY.md#确版追加与终核指针)。只能确认消除一个解析断点、声明了新的 demo 版本下限；不承诺更高版本都有效。未安装依赖、运行模型、验证安全性或复测 benchmark。

## 5. 缺口与下一步

- **终态保留项，Yi 200K：** 需要北京时间 11-05 可见的同版权重、带时区的发布原件或作者明确解释日期口径，才能和 [HF 34B](https://huggingface.co/api/models/01-ai/Yi-34B-200K/commits/main?limit=200)、[HF 6B](https://huggingface.co/api/models/01-ai/Yi-6B-200K/commits/main?limit=200) 与 ModelScope 的北京 11-06 时钟区分。取得时定点重开；当前不收入 §3 或 Books，不由配置上限证明有效上下文。
- **终态保留项，其他来源：** Seed 只在恢复第 12 条实体和公开日期时定点重开，不能以空对象代替；Anthropic、Google Publications、Meta、Qwen、Moonshot、智谱 Research、百度、MiniMax 只在得到相应同期目录可分页原件或有据的具名发布时重开受影响项。均不用于正面证据、Books 或无遗漏断言；混元仅在用户另行恢复后推进。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

独立取 xAI 窗内首页并核原表、人工评分和同提示口径，明确不是私有语料独立审计；对读 Ch66 真实论点，未动 Books。独立核 #167 原公开创建、次日合并和三处差分，依据 Pydantic 精确版本区分该序列化断点与端到端兼容；两份 requirements 精确变更与独立解析复算仅支持声明边界。抽核同窗智谱演示图、Anthropic 原政策综述、Yi 双 HF 时间、Seed 实体及 arXiv 窗末实际返回的旧榜头与 DST；独立重取 arXiv 曾中断，不冒充第二份完整尾段，完整性另据[发现记录](../_sources/daily-20231106/DISCOVERY.md)作者原件。未把其他机构限制计为无命中。
