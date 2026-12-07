# Daily Research — 2024-06-21

**规范：** V3
**窗口：** 2024-06-20 ～ 2024-06-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:39:46+08:00

## 1. 结论

- Claude 3.5 Sonnet 的作者原报、模型卡附录和 Python 工件均在本窗公开可核。受测质量、200K 产品上限、延迟声明和 Artifacts 预览各有不同条件；本窗未取得模型内部训练与推理实现。合作方自己的上线时钟另行判断。
- OpenAI 1.35.0 增加可请求与可观测的服务档位。两家 SDK 的同类异步 I/O 修正把阻塞平台探测移到工作线程。GLM-4 示例和 Redco 的版本差分分别涉及训练运行时责任、输入协议兼容与 checkpoint 的恢复布局。
- 四个候选家族均完成深审，按历史发布及实际实现差额保留于报告。Juneteenth 后的窗口实见前期 arXiv 公告，下一份正式原榜在后窗。独立复核通过，外部材料保留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API 发布历史](https://developers.openai.com/api/docs/changelog)、[1.35.0](https://pypi.org/pypi/openai/1.35.0/json)与[1.35.1](https://pypi.org/pypi/openai/1.35.1/json)两实际 wheel。 | 受阻 | 两个 SDK 增量已核；旧完整研究日切片未恢复。原包字段限其客户端协议。 |
| SRC-ANTHROPIC | [同期 14:03:57Z 原公告](https://web.archive.org/web/20240620140357id_/https://www.anthropic.com/news/claude-3-5-sonnet)、[同期模型卡附录](https://web.archive.org/web/20240620142135id_/https://cdn.sanity.io/files/4zrzovbb/website/fed9cc193a14b84131812372d8d5857f8f304c52.pdf)、[Research](https://www.anthropic.com/research)及 [0.29.0](https://pypi.org/pypi/anthropic/0.29.0/json)。 | 受阻 | 模型、产品预览和新 SDK 角色明确；动态 Research 首页不能覆盖其余当日专题。 |
| SRC-GOOGLE-AI | [六月 Blog](https://research.google/blog/2024/06/)、[DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)及博客 p9–11、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)与[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_20_2024)。 | 受阻 | 近邻实读的技术入口和 partner 日志保自身角色；未得完整同期研究日切。Gemini context cache 已在前窗，暂停的具名 OpenReview 身份不访问。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[六月 Engineering](https://engineering.fb.com/2024/06/)、Meta AI Blog CDX 和两个固定 Llama 主支历史。 | 受阻 | 本日主线无新增技术对象。HSDP [#402](https://github.com/meta-llama/llama-cookbook/pull/402) 3 月已公开，合入在下一北京时间日。同期 FAIR 日切片缺。 |
| SRC-QWEN | [官方 Blog p7](https://qwenlm.github.io/page/7/)邻页及 Qwen 历史 main、Qwen-VL master。 | 已检查 | 指定分支没有本窗新结果；Qwen 的下一工作流对象在后日。 |
| SRC-DEEPSEEK | [机构首页](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、V2/LLM/Coder V2 main 和现可见权重记录。 | 受阻 | Coder 技术稿和后来仓 README、模型版本文件分开。指定分支本窗无新具名技术项；完整旧研究目录没有恢复。 |
| SRC-MOONSHOT | [Kimi 变更日志](https://platform.kimi.com/blog/posts/changelog)、旧研究入口与具名 Cookbook 历史。 | 受阻 | 日志 05-29–06-28 之间无目标日更新。可读主分支日期页空；旧研究日目录未取回。 |
| SRC-TENCENT-HUNYUAN | 整个源与已知同身份按用户决定停止。 | 受阻 | 未访问。明确恢复范围或获准原件后方可定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[Release](https://docs.z.ai/release-notes/new-released)、ChatGLM3/GLM-4/CogVLM(2)/CogVideo 历史分支与实际推送。 | 受阻 | GLM-4 当窗工程差分已证，ChatGLM3 #1274 仅文档；本窗同期 Research 缺。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)2024 两组分页及[火山目录](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 47/52 篇论文与 2/31 技术页；SD-Eval 目录标前日，正文仍另窗。现有响应无法填补残页。 |
| SRC-BAIDU-ERNIE | [千帆历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)、[文心](https://ernie.baidu.com/blog/zh/)、ERNIE develop/release/v1.5、qianfan 与 erniebot。 | 受阻 | 厂商 06-20 项为计费包配额，普通接口版本与固定分支无当窗新技术。未获整日历史研究博客。 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)与[精确首代论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 正式公开晚于此窗口。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/api/news?page=9&locale=en)、[中文](https://www.minimax.io/api/news?page=9&locale=zh)实际末页、p10 停点及[Agent Tech](https://agent.minimax.io/docs/techblog)。 | 受阻 | 较早可见中文 2024-10-23、英文 2025-02-09，缺目标日切片。 |
| SRC-ARXIV | [窗口首部](https://web.archive.org/web/20240619161743id_/https://arxiv.org/list/cs/new)、[窗口末部](https://web.archive.org/web/20240620155444id_/https://arxiv.org/list/cs/new)、[后一批](https://web.archive.org/web/20240621040057id_/https://arxiv.org/list/cs/new)、同期节日规则，OAI 与 DOI 查询。 | 已检查 | 两真原榜同 Wednesday 536/58/363，后一批 Friday 794/113/505。OAI 四条日级元数据并非四篇新公开，Datacite 本窗注册为 0。 |
| 表外：[RedCoast PyPI](https://pypi.org/pypi/redco/0.4.17/json) | 已具名工具的 0.4.16→0.4.17 精确 wheels，回查模型并行与恢复模块。 | 已检查 | 当期实际版本和静态实现差异可复查；未执行硬件恢复测试。 |

[原始来源、时间及逐项停点](../_sources/daily-20240621/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude 3.5 Sonnet 与 API 工件](https://web.archive.org/web/20240620140357id_/https://www.anthropic.com/news/claude-3-5-sonnet) | 2024-06-20 | 同一模型在服务、代码评价和产品 UI 的变化按各自明确的范围验收。 2+3+2=7 | 深入完成 | 仅报告 |
| [OpenAI Python 1.35.0 与 1.35.1](https://github.com/openai/openai-python/releases/tag/v1.35.0) | 2024-06-20 | 客户端需要区分请求档位和实际服务反馈，并检查异步调用关键路径。重要修订，不重复评分。 | 深入完成 | 仅报告 |
| [GLM-4 的训练示例和普通无工具请求](https://github.com/zai-org/GLM-4/commit/081f0fb96c4cfa6390797c2e214282e1533c9738.patch) | 2024-06-20 | 反传、窗口累计报告与输入形状分工；可选工具缺失时接受普通请求。重要修订，不重复评分。 | 深入完成 | 仅报告 |
| [Redco 0.4.17 恢复显式分片放置和子状态](https://pypi.org/pypi/redco/0.4.17/json) | 2024-06-20 | checkpoint 读取以持久树和运行目标布局共同决定各子状态，模型与优化器状态须分验。重要修订，不重复评分。 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Claude 3.5 Sonnet 与 API 工件](https://web.archive.org/web/20240620140357id_/https://www.anthropic.com/news/claude-3-5-sonnet)

UTC 14:03:57Z 公告原本已见 API、Claude.ai/iOS 和 Artifacts 预览。页面显示日期 Jun 21，与实际原回放时钟不同，内层 `_updatedAt` 是 UTC 13:58:28Z 的更新字段。同期 [模型卡附录](https://web.archive.org/web/20240620142135id_/https://cdn.sanity.io/files/4zrzovbb/website/fed9cc193a14b84131812372d8d5857f8f304c52.pdf) §§2–2.1、Table 5 将输入上限、特定针检索、厂商基准与使用者偏好分开。200K 是产品上下文上限，测过针检索不能替代预期文档工作负载。作者内部正常维护代码评估用指定工具报 64% 对 38%，依作者题组和判定。厂商声称约两倍速度，但未同时披露硬件、precision、长度、并发与 SLO，跨厂商数字也未锁同一评测协议。记录模型代际产品变化，未披露架构不进入 Books。

[Anthropic Python 0.29.0](https://pypi.org/pypi/anthropic/0.29.0/json) 首 wheel 在 13:56:18.622539Z，[比较差分](https://github.com/anthropics/anthropic-sdk-python/compare/v0.28.1...v0.29.0.patch)加入 Messages 类型的 `claude-3-5-sonnet-20240620` 与通用客户端 async 平台探测修正。新类型只证明包可表达该模型 ID；公共工件本身未验证每地区服务。Artifacts 是提供编辑窗口的产品预览，与 API 或端到端运行能力分别看。只取常规技术评价及用户界面事实。

### [OpenAI Python 1.35.0 与 1.35.1](https://github.com/openai/openai-python/releases/tag/v1.35.0)

同窗 [1.35.0 wheel](https://pypi.org/pypi/openai/1.35.0/json)与[1.35.1 wheel](https://pypi.org/pypi/openai/1.35.1/json)分别在 UTC 06-19T16:49:15.532097Z、20:19:29.844239Z 首发。精确 [1.34.0→1.35.0](https://github.com/openai/openai-python/compare/v1.34.0...v1.35.0.patch)给 Chat Completions 加 `service_tier`，请求字段取 `auto`/`default`，完整响应和流分块的可选反馈类型取 `scale`/`default`。说明以 Scale Tier 资格、额度和共享路径为条件，API 字段不能独立给请求期限或后台实现。

[1.35.0→1.35.1](https://github.com/openai/openai-python/compare/v1.35.0...v1.35.1.patch)的 async 请求路径在平台值尚未缓存时用线程执行可能阻塞的探测，按 AnyIO callable 签名保新旧取消参数。两家包修正的是同一类客户端机制，未重复当作系统实证；相同工作负载的 tail、并发初始化次数和取消结果仍须验证。仅报告。

### [GLM-4 的训练示例和普通无工具请求](https://github.com/zai-org/GLM-4/commit/081f0fb96c4cfa6390797c2e214282e1533c9738.patch)

[同期 public Push](https://data.gharchive.org/2024-06-19-17.json.gz) `39444820052` 在 UTC 06-19 17:24:04Z，属于北京时间 06-20。父对象 `b475ebe8…` 至 `081f0fb9…` 将 `compute_loss` 置于框架 loss context，交给 `accelerator.backward` 负责反传；累计步数的显式除法作用到已 detach 的报告值。原对话模板接口按嵌套返回切片，补丁期望扁平 token 序列，在训练及验证两入口分别更新切片。证据支持目标示例的静态差额，ZeRO-3、混合精度与数据历史兼容能力需要真实运行验收。

[当期另一个 public Push](https://data.gharchive.org/2024-06-20-3.json.gz) `39454557394` 于 03:33:33Z 推 [1de40b05](https://github.com/zai-org/GLM-4/commit/1de40b055f229d50cbbebf6b47f772f080322754.patch)。除了引用已发表家族技术稿，将缺失可选工具输入的分支落到空容器，普通输出不必迭代不存在的列表。这是旧服务示例的边界修正，保后续调用的权限与兼容条件。两个工程事件归同一项目家族，不重复评分。仅报告。

### [Redco 0.4.17 恢复显式分片放置和子状态](https://pypi.org/pypi/redco/0.4.17/json)

UTC 06-20 04:26:23.942972Z 的 first wheel 与 [0.4.16](https://pypi.org/pypi/redco/0.4.16/json) 并读。原 `redco/deployers/ckpt_utils.py` 用 host 聚集与序列化的路径，新版本按 `params`/`opt_state` 调 Orbax checkpoint reader，由目标的 item 和 restore args 共同给出数组预期 shape 与 sharding；无 mesh 用单设备 sharding，再在 pmap 路径复制。`deployer.py` 给参数和优化器各自的 spec 接口，predictor/trainer 依 mesh 和是否已分片对实际输入分别处理。无证据说明新 reader 自动恢复旧格式、任意拓扑或跨主机的数值一致。只记录这项实际版本兼容性，通用训练状态仍按既有章节的恢复约束验收。

## 5. 缺口与下一步

- 本窗终态保留项。§2 所列历史 Research 的日切片、Seed 剩余页和 MiniMax 旧目录尚未复原。可核同期作者目录、公开对象或精确发布给到时，按来源逐项重开。缺失材料不用于正面证据、Books 或无遗漏断言。继续遵守腾讯混元整源与明确停止身份的访问范围。
- Anthropic 主方正文可见，但 AWS 的自己的发布页明确 UTC 06-20T16:26:13Z，属于下一北京时间日，交后窗判断具体分发差额。Google Vertex 当前六月日志可识别产品角色、没有在此处猜测每地区开通时分。
- 尚无 GLM 训练实际运行、Redco 跨拓扑与旧格式 restore 或两家 SDK 无阻塞 SLO 的证据。以上静态修订已处置；匹配配置的原始试验、精确工件或故障证据到达后再重开相关采用范围。

## 6. 复核

复核者：/root/weekly_projects（独立于报告作者）
结论：通过

- 对照节假日规则、101 条同摘要的 CDX 记录与两份实际公告正文，确认窗口内沿用 Wednesday 榜，Friday 榜属于后窗；复算注册接口零命中并核 OAI 四个元数据记录，含前榜已列的 DigiRL。全部四个候选逐项核实际日期、证据和 Books 决定：同模型原公告与两份同哈希模型卡、两种 SDK 的实际轮子及字段、GLM 公共推送与静态差分、Redco 精确前后包和 Orbax 的恢复入口。性能和运行验证边界支持四项仅报告。

- 额外核明 Cookbook #402 的三月公开和后窗主线合入；查对 GLM 文档或引文变更及 OAI 的非入围例。机构历史目录按 §2 实际停点核查，未恢复的旧切片和已停源依 §5 隔离。V3、Markdown、本地链接和工作树、暂存区空白检查通过。
