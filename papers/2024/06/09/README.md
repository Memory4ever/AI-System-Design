# Daily Research — 2024-06-09

**规范：** V3
**窗口：** 2024-06-08 ～ 2024-06-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:14:16+08:00

## 1. 结论

- OpenAI Python 两个公开版本分别收窄附件的 file_search 类型，以及把已支持的文件分块策略传到上传、创建和轮询的组合函数。按同一检索客户端家族的兼容性修订保存，服务端配置和行为仍须独立验证。
- 周六窗口没有新 arXiv 公告。两份日内原榜、窗前控制和次窗外邻档仍是 6 月 7 日批，日内 DOI 注册为零，下一次正式原榜为 6 月 10 日。工程上另有 CogVLM2 第一次 TGI 包装和 GLM-4 演示的角色及响应差额。RAFT 官仓还公开了题答生成客户端的分支修订。现 4 家族、4 项深入，均为重要修订，不重评分。未新增 Books，整日独立复核通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)、News [后邻回放](https://web.archive.org/web/20240608213257id_/https://openai.com/news/)、[开发者日志](https://developers.openai.com/api/docs/changelog)、[Python 首件](https://pypi.org/pypi/openai/json)，两个 release tag 与实际 PR | 受阻 | SDK 当日正证明确；旧 News 整日原目录未恢复，Voice Engine 归既有途径的有限材料。 |
| SRC-ANTHROPIC | [06-01 原 News](https://web.archive.org/web/20240601091800id_/https://www.anthropic.com/news)、[06-15 原 News](https://web.archive.org/web/20240615035045id_/https://www.anthropic.com/news)、[官方 API](https://platform.claude.com/docs/en/release-notes/overview) 与 Python 首件 | 受阻 | 前后正文可读，06-08 日 CDX 空，API 日志 05-30→06-20。 |
| SRC-GOOGLE-AI | [Google Research 6 月](https://research.google/blog/2024/06/)、[DeepMind 博客 p9](https://deepmind.google/blog/page/9/)与[论文 p4](https://deepmind.google/research/publications/page/4/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)和[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 已检查 | 两通道可见日期区间无本日项，SDK 首文件无本日项；限当前实际段。 |
| SRC-META-AI | [News 前邻原档](https://web.archive.org/web/20240607042108id_/https://ai.meta.com/blog/)、[Research](https://ai.meta.com/research/)、[工程月档](https://engineering.fb.com/2024/06/)，具名 Llama3 / Cookbook | 受阻 | 本日旧目录未留可核原档。Llama3 main 无命中，Cookbook 主历史 1 个 RAFT 对象，已由同日实际公开 raft 分支绑定。后续 #569 独立。 |
| SRC-QWEN | [博客 p7](https://qwenlm.github.io/page/7/)与 p8、已见 06-06/07 代际，旧 Qwen 与 Qwen-VL 具名入口 | 受阻 | 可见公告不重复选。Qwen1.5 main 和 Qwen-VL master 无命中，限指定分支。 |
| SRC-DEEPSEEK | [产品 API 历史](https://api-docs.deepseek.com/updates/)划 05-17→06-14，V2/Coder/MoE 具名分支 | 受阻 | 日志没有 06-08 独立条目。DeepSeek-V2 main 1 个 README 差分只改 badge，Coder/MoE main 无命中。 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/blog/posts/changelog) 05-29→06-28，历史博客与官方仓 | 受阻 | 产品日志保可见段。Cookbook 与历史站 master 均无命中，旧博客本日档未见。 |
| SRC-TENCENT-HUNYUAN | 用户已停止整个来源 | 受阻 | 未访问，收到用户明确恢复授权或获准原件后定点重开。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[News p4](https://www.zhipuai.cn/zh/news?page=4)、[正式日志](https://docs.z.ai/release-notes/new-released)、GLM3/4、CogVideo、CogVLM2 具名分支 | 受阻 | 旧 Research 日目录无法恢复。具名 Git 主历史中 GLM-4 共 6、CogVLM2 共 1、GLM3/CogVideo 各 0。GLM-4 与 TGI 包具名重要修订入表。 |
| SRC-BYTEDANCE-SEED | [官方论文分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) offsets 0/20/40/60、博客同偏移 | 受阻 | 论文 47/52、博客 2/31，现可读范围无本日新增。decoupleQ main 无命中。 |
| SRC-BAIDU-ERNIE | [正式模型/API 记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[博客](https://ernie.baidu.com/blog/zh/)、[qianfan 包](https://pypi.org/pypi/qianfan/json)和 ERNIE release/v1.5 | 受阻 | 06-07 接口及 06-09 系统记忆/权重字段属两个相邻窗。日志无本日项，ERNIE 指定分支无命中。 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)公开历史始于 2025 | 不适用 | 当日无适用入口。 |
| SRC-MINIMAX | [中文 p9](https://www.minimaxi.com/api/news?page=9&locale=zh)、[英文 p9](https://www.minimax.io/api/news?page=9&locale=en)，各读 p8～10 | 受阻 | 中文最早 2024-10，英文 2025-02，旧历史不可用。 |
| SRC-ARXIV | [日内最早原榜](https://web.archive.org/web/20240607161606id_/https://arxiv.org/list/cs/new)、[日内后档](https://web.archive.org/web/20240608082554id_/https://arxiv.org/list/cs/new)、UTC DataCite、官方 OAI 和本期日程 | 已检查 | 同一 Friday 394N/54C/398R，846 ID，无本窗新公告批；部分专分区回放限 TLS，未用于补充阴性。 |
| SRC-OPENREVIEW | 按需具名范围 | 未触发 | 用户已停止的 Google 同一原件不访问。 |

[原始来源、日期和停止位置](../_sources/daily-20240609/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Python 1.32.1 / 1.33.0：附件类型与分块策略传递](https://github.com/openai/openai-python/releases/tag/v1.33.0) | 2024-06-08 | 同一附件与索引家族发布两个客户端兼容差额。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CogVLM2 TGI 工件：权重索引与加载路径](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B-tgi/tree/1f6d03bccd9eb0a993f5fa0c3ebeab9b61118cc9) | 2024-06-08 | 同家族新增 TGI 专用权重索引、视觉分片及配置，改变可验证的加载兼容性。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GLM-4 demo：系统消息和工具响应流的两处兼容修订](https://github.com/zai-org/GLM-4/pull/91) | 2024-06-08 | 将界面提示和模型角色分开，并把识别到的函数调用元数据保留在返回流的相应字段。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Llama Cookbook RAFT：生成客户端与题答批次](https://github.com/meta-llama/llama-cookbook/commit/cd5ae9ec63132ffa7cf46e62a50fb089cbaebc03.patch) | 2024-06-08 | 生成题目和生成答案改用共享的显式端点与两次批调用，训练数据配对和评估独立性仍需校验。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [OpenAI Python 1.32.1 / 1.33.0：附件类型与分块策略传递](https://github.com/openai/openai-python/releases/tag/v1.33.0)

[1.32.1 发布](https://github.com/openai/openai-python/releases/tag/v1.32.1) 19:56:26Z 与主包 19:57:58.814563Z 同为 BJT 6 月 8 日。[#1476 的精确比较](https://github.com/openai/openai-python/compare/v1.32.0...v1.32.1.patch) 对线程、消息和运行追加消息的 attachment，用只带类型的 file_search 形状；完整工具配置和附件所属资源仍分别使用各自类型。部分 Chat、Runs 和 Threads 文档链接更新不作为新的功能执行或并发路径。评估客户端在静态请求与读回中的可接受形状，不能据此确认服务端权限或释放计划。

[1.33.0 release](https://github.com/openai/openai-python/releases/tag/v1.33.0) 21:52:34Z / 第一包 21:53:16.873593Z 同为 BJT 6 月 8 日。[#1478 的精确比较](https://github.com/openai/openai-python/compare/v1.32.1...v1.33.0.patch) 在同步／异步文件批创建轮询、单文件创建轮询、上传轮询转交可选 `chunking_strategy` 到实际 `create`。早期已有底层创建选择，本版才在这些组合入口接受并保留调用者设置。分别检查上传工件、分块策略是否到达创建端，以及处理完成的轮询状态，避免只见成功上传就认定索引可查。原 diff 只证明客户端参数接通，没有服务端召回、兼容所有调用或吞吐验证。按既有检索 owner 仅报版本差额。 [首包 1.32.1](https://pypi.org/pypi/openai/1.32.1/json) · [首包 1.33.0](https://pypi.org/pypi/openai/1.33.0/json)

### [CogVLM2 TGI 工件：权重索引与加载路径](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B-tgi/tree/1f6d03bccd9eb0a993f5fa0c3ebeab9b61118cc9)

[原项目公告差分](https://github.com/zai-org/CogVLM2/commit/d424c1ca632431bf2e69d22fa70c6150cdb7b658.patch) 标注 06-08，关联 [HF 工件历史](https://huggingface.co/api/models/zai-org/cogvlm2-llama3-chat-19B-tgi/commits/main) 中 11:51:37Z 的定版，09:30:57Z 是预置提交。新版 [索引](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B-tgi/resolve/1f6d03bccd9eb0a993f5fa0c3ebeab9b61118cc9/pytorch_model.bin.index.json) 有 1,633 个键映射进 33 个编号 Safetensors 分片和 1 个视觉分片。旧 [Transformers 原索引](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B/resolve/2bf7de6892877eb50142395af14847519ba95998/model.safetensors.index.json) 有 1,221 个键落入 8 个普通分片。同一视觉投影的索引名称与位置也不同。新 [配置](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B-tgi/blob/1f6d03bccd9eb0a993f5fa0c3ebeab9b61118cc9/config.json) 写 model_type=cogvlm2，旧配置则通过自定义 AutoModel 映射加载。验证部署时分开检查服务端是否识别类型、能否按索引读权重，以及是否能接收模型卡所示图文请求。

[固定模型卡](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B-tgi/blob/1f6d03bccd9eb0a993f5fa0c3ebeab9b61118cc9/README.md) 称 TGI 格式，元数据 inference: false。候选只支持这个新制品与相关接口差分。已在本库记录的原图像版和 INT4 版机制各自保留，本次没有运行 TGI、核实旧服务版本移植或比较模型质量和性能。仅报告。

### [GLM-4 demo：系统消息和工具响应流的两处兼容修订](https://github.com/zai-org/GLM-4/pull/91)

[#91](https://github.com/zai-org/GLM-4/pull/91) 06-06T12:00:02Z 首次提出 UI 输入，原补丁把提示放在聊天历史第一个展示行。06-08 [后两次精确差分](https://github.com/zai-org/GLM-4/pull/91.patch) 增独立的 system 消息，再在传入提示时跳过界面首条历史行，清空时同时清提示字段和历史。正式合入 06-08T12:18:57Z。只有展示行与已设置的提示确实一致时，跳过首条才保持正常历史。补丁不足以证明任意历史形状或服务端权限语义。

[#123 当前主线合并](https://github.com/zai-org/GLM-4/commit/7c94294acc5f05f74956326dbab4f6b355527bfe) 06-08T05:29:13Z 的第一父系已经含 [20a9f26 代码差分](https://github.com/zai-org/GLM-4/commit/20a9f26ec6c5e48b8d9d0fdbb753dddddb15f1e7.patch)。有关函数的分支删除拼接空工具结果再请求生成的行为，在该流中把已解析的 function_call 随原文本交给返回阶段。普通文本分支用独立生成器，示例的函数路径仍注明仅非流受到支持。前一日核的是非流 tool_calls 与训练标注，本期只保当前演示的静态角色、返回字段和示例的支持限制。没有实际工具执行、服务兼容或权限边界的运行结论。仅报告。

### [Llama Cookbook RAFT：生成客户端与题答批次](https://github.com/meta-llama/llama-cookbook/commit/cd5ae9ec63132ffa7cf46e62a50fb089cbaebc03.patch)

公开 [GitHub 原事件](https://data.gharchive.org/2024-06-07-21.json.gz) 39109327608 在 06-07T21:26:44Z（北京时间 06-08）更新官方旧名仓的 raft 分支，head cd5ae9e，父对象 d5b67ab4。后续 [#569](https://github.com/meta-llama/llama-cookbook/pull/569) 06-21 初开与 07-25 合入。

精确差分中，旧的专用服务适配和异步单请求换成显式模型及端点，经 LangChain VLLMOpenAI 分两批生成问题和对应答案。问题按行解析，产物按批次位置配对，没有独立答案或输出 schema 校验。切换端点时分别核返回条数、顺序和样本文档来源。教程的 FAQ 同时进入训练来源和预期评估，不能从该教学示例推断隔离题库的检索增益。只保现有 RAFT 家族的生成工件和评价限制，未运行示例。

## 5. 缺口与下一步

- 普通 Git API 在原限额复位后恢复 15 个具名分支，均无下一页。目录缺失、Seed 尾部和历史手册空档为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。
- Voice Engine 公开条目只保小规模知情同意、听者披露、水印监控和产品阶段之前后的关系，防守证据已在三月原件，技术治理没有新增量化验证。用户已停腾讯混元和指定 OpenReview，未发请求。
- 取得当期带公开时间的原目录、精确作者工件或用户明确恢复来源后，只定点重开相关条目。百度 06-09 具名资料交到对应独立日报，尚未回填本日。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

- 独立复算两个日内回放及前后控制同一 `43f94a40b8bf…`，Friday 三栏 394/54/398，下一 Monday `590f7838f17c…` 明确换批。查周六目标的 DataCite 零登记和 OAI 角色，确认只关闭常规新公告范围。固定来源的历史日档、停止范围和恢复材料按 §5。
- 原两版 Python 发布和首次工件时间相互佐证，检查 attachment 的 type-only 与创建分块策略只在对应 helper 传播。独立解析 CogVLM2 固定工件两个权重索引，实得 1,633 键／34 个 Safetensors 和普通版 1,221 键／8 分片，对照配置路由和实际模型卡而无服务运行推断。对读 GLM-4 两处实际 PR，明示合并父对象不把原文档 PR 当代码改动证据。
- 直接解压原 GH Archive 连续前段取得公网 PushEvent `39109327608`，经 repo ID、ref、`before`、`head` 和时间绑定 RAFT 严格版本。对读原精确批题答 patch，保配置、输出顺序与教程训练/测评重叠的代价。核四个家族均按重要修订、不重新评分，Books 有范围判断且无正文写入。V3、本地链接与 Git 工作树和暂存区空白检查通过。
