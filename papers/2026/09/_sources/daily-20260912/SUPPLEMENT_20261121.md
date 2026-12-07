# 2026-09-12 Daily：补窗证据及停止位置

运行于 2026-11-21 22:02～22:17（北京时间）。仅补 2026-09-11 自然日；[原始发现](DISCOVERY_20261121.md)保留入口和分组展示数，[原报告档案](baseline-before-supplement-20261121.md)逐字保存旧版本（其中相对链接按原日报位置解读），[当前报告](../../12/README.md)是判断入口。未访问周源、Live 或混元任何替代路径。

## 来源限定与停止位置

| 来源 | 原始入口、范围与停止位置 | 处置 |
| --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,421 条，按 `[2026-09-10T16:00Z, 2026-09-11T16:00Z)`筛 `pubDate`。本地日只列 Habitat 18:00 和 AI for Science 应用 00:00 | Habitat 同 URL/家族保留不计新项；后者按阶段不展开。旧 Cognition 的 UTC 16:00 为本地 09-12 00:00，仍只属于被冻结的原窗判断 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)原页日期字段 09-15 → 09-09 → 09-04，只看该窗邻界 | 公开页无 09-11 日期；不延伸到单独的 Science 或其他历史分组 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml)及[Research RSS](https://research.google/blog/rss/)各 100 条，按同一 UTC 界限；只有 Research 的 ToolGrad 命中（发现记录为本地 06:50:22） | [旧相邻日报](../../11/README.md)已把同一 [Google 博文](https://research.google/blog/toolgrad-efficient-tool-use-dataset-generation-with-textual-gradients/)按 answer-first 工具链生成与 [arXiv:2508.04086](https://arxiv.org/abs/2508.04086) 归同家族；再公开不补候选。原目录日期与 RSS 展示口径不互相替换 |
| SRC-META-AI | [正式目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)和[第 2 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=2)；第 2 页 HTML 可取到 September 24、07、06 日期卡，已跨目标日 | 未见 09-11 卡；替代的同机构官方 Publications 有内容，旧报告的首页空壳不支持本次否定，也不再是本次阻塞 |
| SRC-QWEN | 英语及简体中文的[官方研究输入](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)（简中 `language=zh-CN`）各 39 个不同 `extra.date`；最近两侧为 09-18 与 09-03；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)有一同日命名 artifact | 研究目录无本日卡。artifact 只追具名发布和一个前序稳定 tag，不扫描全版，变更范围见下 |
| SRC-DEEPSEEK | [官方更新日志](https://api-docs.deepseek.com/zh-cn/updates/)的日标题跨 10-17、09-10、08-21 | 09-10 V4.1 Flash 不是补窗事件；不重判上日旧窗归属 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)所列日级卡跨回 2025；[CLI release 列表](https://github.com/MoonshotAI/kimi-cli/releases)原页日期从 09-21 跨到 09-01；[Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)按日无工件 | 所列可读入口未见新事件；组织 API 403 限流，不能替所有 repo 核发零事件 |
| SRC-TENCENT-HUNYUAN | 动态 Research 平台停止，本轮未访问原站、API、仓库、镜像或其他替代入口 | 终态保留，不作为无更新或覆盖完成证据 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)页面原字段可见 09-10 `updatedAt`，不能当发布时间；[发布说明](https://docs.z.ai/release-notes/new-released)可定位 10-10 与 08-26 | 可读目录未定位 09-11；组织 API 403 |
| SRC-BYTEDANCE-SEED | [Blog](https://seed.bytedance.com/en/research)可见有日卡 08-05 → 07-31；[Publications](https://seed.bytedance.com/en/public_papers)跨 09-19 → 09-01 → 08-31 | 未将无日期的精选卡倒填；组织 API 403 |
| SRC-BAIDU-ERNIE | [官方研究入口](https://ernie.baidu.com/research/)及原[技术博客](https://ernie.baidu.com/blog/zh/)可见日期卡跨 11 月和 05-09，但不构成完整可排序日档 | 无具名命中；仓库 releases API 403 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/)动态目录；原窗 Paper 可验证至 06-29，本次未取得稳定补窗日期卡 | 保留 Blog 日级恢复缺口；组织 API 403 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)原页日期跨 10-19 → 08-13；[代码技术目录](https://code.minimax.io/docs/techblog.md)所列 09-22 和 09-19 后结束 | 可枚举目录无本日卡；组织 API 403 |
| SRC-ARXIV | [Catchup 日页](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-11)使用 `date=2026-09-11` 与 `subject=cs.CL/LG/AI/CV/DC/RO/AR/PL/OS/PF/IR/MA`（均加 `cs.` 前缀）；依据各组 “showing N of N” 确认读取页段 | 工作只定位模型内训练/蒸馏、Omni KV、执行数值语义、世界模型表示/控制/视觉重建和 VLA 监控等主线遗漏。题摘抽检 7 个具名身份，六首发入选、一个关闭；宽列表展示数不是去重或逐条筛选分母 |

## 公告日期与跨日报去重

[arXiv 公告规则](https://info.arxiv.org/help/availability.html)把美国东部周四晚的公告与周五邮件列表区分。下表六个 exact-v1 在官方 09-11 Catchup 的 New 分组；`2609.11768`在 cs.CL 同时为 Cross，不二计。官网的 v1 页面写 09-10 提交而非公告。作为交叉证据，精确 DOI 的 DataCite JSON 原字段 `data.relationships.client.data.id=arxiv.content`、`data.attributes.state=findable`；记录的 `registered` 是上界佐证，不是公告时刻。实际比较同日报及相邻的 09-10、09-11、09-13 候选行上的确切身份，没有同事件；不挪相邻原窗口或重跑旧列表。GPU 正常数值实现的比较不展开攻击或利用路径。

| 官方 New 分组 | 精确材料身份 | DataCite `registered` UTC |
| --- | --- | --- |
| [cs.DC](https://arxiv.org/catchup?subject=cs.DC&date=2026-09-11) | [2609.11356v1](https://arxiv.org/abs/2609.11356v1) / [登记](https://api.datacite.org/dois/10.48550/arXiv.2609.11356) | 2026-09-11T02:19:08.000Z |
| [cs.RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-09-11) | [2609.11445v1](https://arxiv.org/abs/2609.11445v1) / [登记](https://api.datacite.org/dois/10.48550/arXiv.2609.11445) | 2026-09-11T02:21:18.000Z |
| [cs.CV](https://arxiv.org/catchup?subject=cs.CV&date=2026-09-11) | [2609.11499v1](https://arxiv.org/abs/2609.11499v1) / [登记](https://api.datacite.org/dois/10.48550/arXiv.2609.11499) | 2026-09-11T02:22:39.000Z |
| cs.CV | [2609.11548v1](https://arxiv.org/abs/2609.11548v1) / [登记](https://api.datacite.org/dois/10.48550/arXiv.2609.11548) | 2026-09-11T02:23:52.000Z |
| cs.CV | [2609.11582v1](https://arxiv.org/abs/2609.11582v1) / [登记](https://api.datacite.org/dois/10.48550/arXiv.2609.11582) | 2026-09-11T02:24:42.000Z |
| [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-11) | [2609.11768v1](https://arxiv.org/abs/2609.11768v1) / [登记](https://api.datacite.org/dois/10.48550/arXiv.2609.11768) | 2026-09-11T02:29:14.000Z |

候选前代表性关闭：[2609.11225v1 HROS](https://arxiv.org/abs/2609.11225v1)读完整题摘；原型把现有导航、感知、语音、记忆和通告接入物业巡检闭环，但汇总部署指标无法区分共享上下文、版本候选门禁和具体子模块的净贡献，没有收到更新是否改善或隔离了哪一种 failure 的证据。只覆盖具名样本及原发现中的主题线索，没有把全目录读成待逐条审查队列；普通 replacement 不读完整版本史。

## Qwen Code：授权范围内的定点版本对照

- [GitHub 预发布](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.3-nightly.20260910.c46cb85cf2)页的 `relative-time@datetime=2026-09-10T22:00:09Z`（北京 09-11 06:00:09），`Pre-release`，tag 页短标识 `f68c231`；npm 同版本 `2026-09-10T22:14:01.117Z`（北京 09-11 06:14:01.117），按同一制品一次处置。不能把 tag 名日期、hash 后缀或 npm 发布时刻当 GitHub 首发布日。
- 明确的前序[稳定 v0.23.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.3)，GitHub `2026-09-10T14:56:46Z`（北京 09-10 22:56:46），其完整说明未列 #11455、#11472、#11145；预发布提供从稳定版到该 tag 的比较。只读这两份说明及其命中的三个补丁入口，不重新审查稳定版或发现其他版本。
- [#11455 官方说明](https://github.com/QwenLM/qwen-code/pull/11455)及[对应 patch](https://github.com/QwenLM/qwen-code/pull/11455.patch)中的 design doc、Session 代码/测试块：原始用户提交随显式来源声明传递，不从 host 改写、队列复送、外部展示或机器请求猜出资格。采用者须保有原始内容身份、兼容调用不伪造、续接只使用已定义的消费契约；本次仅报告该版新增，不称通用安全或跨平台保证。另核 [#11472](https://github.com/QwenLM/qwen-code/pull/11472.patch) 的有界 fail-soft channel startup 和 [#11145](https://github.com/QwenLM/qwen-code/pull/11145.patch) 的 ACP/MCP 启动次序为版本背景，不把同版普通变更另计。

## 独立校准边界

`/root`校准过七个具名题摘中的拟入项及 HROS 排除理由、ToolGrad/旧 Habitat 去重，要求只在数值语义范围使用 GPU 论文、世界模型需有明确运行边界。GPU 论文 2+2+2 不改分，因 Ch49 确有“同一数值类内重新保留 layout/autotune 自由”的缺口，只对 exact-v1 §5–7 深入，写前与实际写后均由 `/root`确认。其他 5 篇限必要章节，Qwen 限本版行为纠错；整体仍待非作者终审。
