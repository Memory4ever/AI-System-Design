# Daily Research — 2024-10-13

**规范：** V3
**窗口：** 2024-10-12 ～ 2024-10-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:36:00+08:00

## 1. 结论

10-12 北京时间的完整窗口跨纽约周五中午至周六中午，正常公告时刻没有落入。arXiv 的当窗 DOI 登记为零，前一个登记日 1034 条，周末后 839 条。本日未见普通公告，原站回放缺档在 §5 保留。

当日选取三项。OpenAI Swarm 的公开教育版体现了同一进程内的角色与调用状态如何交接。CogVideoX #411 从固定融合切换到按名称激活 LoRA，实作与参数帮助的比例相反。GLM-4 #585 的示例只把当前一条图文输入交给 vLLM。三个都留在报告，候选判定经独立终审通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[历史回放](https://web.archive.org/web/20241012200000id_/https://openai.com/news/research/)、[RSS](https://openai.com/news/rss.xml)、[API 日志](https://developers.openai.com/api/docs/changelog)、[Swarm 主支](https://github.com/openai/swarm/commits/main/?since=2024-10-10&until=2024-10-14)。 | 受阻 | 精确 Swarm 本日公开事件已得。研究回放实际跳 10-09，缺本日研究日级目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[窗侧 News](https://web.archive.org/web/20241008204154id_/https://www.anthropic.com/news)、[API 记录](https://platform.claude.com/docs/en/release-notes/overview)和 SDK 工件。 | 受阻 | 当期相邻 Message Batches 已归前窗。10-12 完整研究档未恢复。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[Vertex 日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)和 [Agent Builder](https://docs.cloud.google.com/generative-ai-app-builder/docs/release-notes)。 | 受阻 | 相邻可核目录和服务发布无本日独立项。缺日级档，既有挑战身份保持停止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[AI News p10](https://ai.meta.com/blog/?page=10)、[工程月档](https://engineering.fb.com/2024/10/)和 Llama Models/Stack 日期记录。 | 受阻 | Stack 当日两条是 pre-commit 流程。FAIR 无可读本日完整目录。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/)→[p6](https://qwenlm.github.io/page/6/)、[VL 72B 工件](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)、两个旧项目映射后主支限日。 | 已检查 | 本窗可查段无独立模型或工程事件。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[旧日志](https://api-docs.deepseek.com/updates/)、[V2.5 工件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)及 V2 主支限日。 | 已检查 | 本窗可查段无独立变化。 |
| SRC-MOONSHOT | [Kimi 平台历史](https://platform.kimi.com/blog/posts/changelog)09-30→11-04、[项目组织](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 本窗可定位的技术材料未有独立新工件。 |
| SRC-TENCENT-HUNYUAN | 整源及已识别同身份按用户停止。 | 受阻 | 只在用户解除相关停止且原始材料可读取时定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[p2](https://www.zhipuai.cn/zh/research?page=2)、[发布说明](https://docs.z.ai/release-notes/new-released)和日期化两仓。[CogVideoX #411](https://github.com/zai-org/CogVideo/pull/411)、[GLM-4 #585](https://github.com/zai-org/GLM-4/pull/585)。 | 受阻 | 两件公开 PR 的精确代码和日期已恢复，缺完整旧研究档。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)、[2024 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)及[组织](https://github.com/ByteDance-Seed)。 | 受阻 | 论文回 19/18/10/0 对报总 52，博客 2/0/0/0 对 31。已返条目无本日独立技术正文，缺未返段。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[平台十月日期日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[release](https://github.com/PaddlePaddle/ERNIE/releases)和[主支日期](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-10-11&until=2024-10-13)。 | 受阻 | 日期页段无当窗新基座技术细节，主支实际为空。历史日级博客缺。 |
| SRC-XIAOMI-MIMO | [项目站](https://mimo.xiaomi.com/)和 [首稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 当期 MiMo 尚未出现。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)、[英](https://www.minimax.io/blog)、[技术博客](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)，双语 News p8→p10。 | 受阻 | 中文回至 10-23，英文列表回到 2025-02，缺本日原始目录。 |
| SRC-ARXIV | [当期公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、[cs/new CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20241008&to=20241020&output=json&filter=statuscode%3A200)及 [DataCite 窗口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-11T16%3A00%3A00Z+TO+2024-10-12T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10&sort=name)。 | 受阻 | 周末无普通公告有联合依据。原站 10-11～19 历史精确回放分段缺，留校验限制。 |

[原始日期、版本差分、明确保留与抽查记录](../_sources/daily-20241013/SOURCE_EVIDENCE.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Swarm：进程内会话与角色交接](https://github.com/openai/swarm/tree/01360150e61e6ae0364d51ade549a84bef59f73c) | 2024-10-12 | 用显式工具返回值交接当前角色，将局部消息和变量交还调用方继续持有。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 教育性工件，保现有流程与角色生命周期的分工 |
| [CogVideoX #411：LoRA 加载脚本的激活与比例](https://github.com/zai-org/CogVideo/pull/411) | 2024-10-12 | 用有名称的 adapter 激活替换固定系数的融合，公开脚本的执行比例与参数帮助冲突。重要修订，不重复评分 | 深入完成 | 仅报告 · 局部工具接口和配置纠错 |
| [GLM-4 #585：GLM-4V 的 vLLM 图文 CLI](https://github.com/zai-org/GLM-4/pull/585) | 2024-10-12 | 作者示例将当前图与文本交给异步引擎，已有历史列表不随请求传给该引擎。1 + 2 + 1 = 4 | 已关闭 | 仅报告 · 静态示例兼容性说明，无实测后端证据 |

## 4. 证据与知识整合

### [OpenAI Swarm：进程内会话与角色交接](https://github.com/openai/swarm/tree/01360150e61e6ae0364d51ade549a84bef59f73c)

[原始公开事件](https://data.gharchive.org/2024-10-12-0.json.gz)中 00:06:52Z 是被确认的 main push，00:10:12Z 为实际 public 事件。前夜已观察到的公开星标也是北京时间本日。它们定点支持拿到具体教育工件的日期，初始 Git 时间不代替公开事件，几个事件顺序本身不证明首分钟。

[core.py 的 `handle_tool_calls` 与 `run`](https://github.com/openai/swarm/blob/01360150e61e6ae0364d51ade549a84bef59f73c/swarm/core.py)每次调用深拷贝传入消息和 context，工具返回 agent 会更新后续调用所用的 active agent。一个批的函数按该批开始时角色的工具表处理，遇到多个返回角色以最后一个非空值留下。返回的是本次新增消息、当前角色和更新后的 context，跨调用保存或写入后台系统由调用方选择。实现以消息增加数检查 `max_turns`，同一轮可能加入多条消息，参数不能当严格请求/工具计次上限。`execute_tools` 开关控制该次循环是否执行工具，授权和外部操作的隔离调度没有交给它。原 [mock 测试](https://github.com/openai/swarm/blob/01360150e61e6ae0364d51ade549a84bef59f73c/tests/test_core.py)覆盖普通回应、调用普通函数及关闭工具的分支。

本窗的 [#37 diff](https://github.com/openai/swarm/commit/2571f38a7981e74daea024f2315158a61b1819b0.patch)只去掉交互 REPL 入口的默认字典，调用时以空值分支生成新字典。原 core 本来已做调用内深拷贝，不能据此推断真实多租户隔离故障被修。书中已有流程持久状态与普通角色接力的边界，本次只保该教育仓的实现条件。 [Ch82](../../../../books/part-07-agent/82-multi-agent.md)。

### [CogVideoX #411：LoRA 加载脚本的激活与比例](https://github.com/zai-org/CogVideo/pull/411)

[本窗 public opening](https://data.gharchive.org/2024-10-12-4.json.gz)绑定 04:29:26Z 的提交头 `24b205359`。[精确 patch](https://github.com/zai-org/CogVideo/pull/411.patch)原有路径加载 adapter 并显式用 `1/128` fuse，新路径加载命名 adapter，向 `set_adapters` 传 `lora_alpha / lora_r`，从外部取 prompt。帮助中写成 `r / alpha`，以源码方向为准。默认 CLI 参数 `r=128, alpha=1` 的数字和旧系数一样，调用机制不同。依赖文件允许 Diffusers 0.30.3 及以后，未锁定一个执行版本。保本脚本单一 adapter、BF16 和固定 49 帧示例，既不据静态 API 断言张量逐位等价，也不宣称训练或生成加速。合并实际是 10-14，本日只认 PR 公开补丁。

### [GLM-4 #585：GLM-4V 的 vLLM 图文 CLI](https://github.com/zai-org/GLM-4/pull/585)

[公开 opening](https://data.gharchive.org/2024-10-12-14.json.gz)14:34:40Z 绑定 head `f25bba83`，早于 10-15 main 合并。[五个精确补丁](https://github.com/zai-org/GLM-4/pull/585.patch)可见首次英文 README 的 09/12 在任务公开前已改为 10/12，末提交仅重命名示例。引擎收到普通 prompt 与 `multi_modal_data.image`，但 `vllm_gen` 只消费构造的 `messages[-1]`。外围虽然维护字符串历史，调用没有把它一起交给模型。这个样例静态配置 BF16、单卡 TP=1，旧 vLLM 依赖配套的运行范围没实测，因此只能确立作者仓的调用形态，不能确定后端的最早支持版本、生产并发或多轮准确性。

## 5. 缺口与下一步

**本窗终态保留项。** arXiv 常规公告由同期规则及登记两侧正控关闭，留本日原始回放不可见这一限制。若有本日官方公告快照、邮件或具名公告/纠错，才定点重开该公告角色和材料。OpenAI/Anthropic 当日日级原始 Research、Google Research、Meta FAIR、智谱、Seed 未返行、ERNIE 与 MiniMax 的实际缺段按 §2 隔离。只接受同期原始目录、文章或具名可确日工件作为重开材料。保留项不用于正面证据、Books 或无遗漏断言。已停混元及已识别验证挑战保持停止。

**窗外移交。** [CogVideoX #411](https://github.com/zai-org/CogVideo/pull/411) 10-14 合并路由 10-15 日报。[GLM-4 #585](https://github.com/zai-org/GLM-4/pull/585) 10-15 合并路由 10-16 日报。二者后到渠道保真实角色，只有新语义增量才重新审阅。

## 6. 复核

复核者：/root（非作者）。

结论：通过

独立核对窗口、14 个固定来源的实际查询及停点、arXiv 两侧正控和期次档案缺口。Swarm、CogVideo、GLM-4 三项均回到当期公共事件中精确 SHA、完整相关代码差分及局部影响；抽核后窗实际 merge、Llama Stack 流程更改、Seed 分页与旧新闻边界。未把主支文件的 Git 日期当首次公开。早于目标窗题录和未来合并保持原归属；历史档案、挑战与未返回实体隔离。无 Books 写入，V3、内部 Markdown 链接以及 Git 两侧空白检查通过。
