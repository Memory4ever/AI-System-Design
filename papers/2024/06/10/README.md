# Daily Research — 2024-06-10

**规范：** V3
**窗口：** 2024-06-09 ～ 2024-06-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:42:50+08:00

## 1. 结论

智谱 GLM-4 的本地 OpenAI 风格示例修订明确区分输入历史中的工具回写、模型侧 observation 和流式响应的增量字段，属于同族真实兼容性变化。千帆的多轮 SFT 数据接口可指定部分回答跳过直接训练损失。Lumina-Next 的同期技术正文补足保持完整查询网格、按去噪阶段压缩视觉 K/V 的方法证据，已纳入 Ch24。共审阅 3 个家族，2 项重要修订深入、1 项标准；Books 1 项整合、2 项仅报告。三份星期日原回放仍为同一份 Friday arXiv 榜，常规新公告为零。此前两项的整日独立终审已签，本次只重开 Lumina-Next 及其依赖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API Changelog](https://developers.openai.com/api/docs/changelog)和 [Python 发行](https://pypi.org/pypi/openai/json)，日期均按本日。 | 受阻 | 现可见的技术/版本口零首文件，缺涵盖本日的同期 Research 日目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API 更新](https://platform.claude.com/docs/en/release-notes/overview)与 [Python 发行](https://pypi.org/pypi/anthropic/json)。 | 受阻 | June 9 无已证 SDK 或业务更新，当前历史日目录为空档。 |
| SRC-GOOGLE-AI | [Research 六月](https://research.google/blog/2024/06/)、[论文 2024](https://research.google/pubs/?category=2024)、[DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)和[博客 p9](https://deepmind.google/blog/page/9/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)及 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 可见目录和服务日志未确定当窗事件；月/年索引无法补回原始日线。既有指定 Google OpenReview 保持停止。 |
| SRC-META-AI | [Research 前档](https://web.archive.org/web/20240607042203id_/https://ai.meta.com/research/)和[后档](https://web.archive.org/web/20240610131109id_/https://ai.meta.com/research/)、[Engineering 06 月](https://engineering.fb.com/2024/06/)与 Llama3/Cookbook 公开主线。 | 受阻 | 两档实得，目标日索引没有同窗捕获。指定 Git 主线本窗无对象；所查列表无法认证其他漏档。 |
| SRC-QWEN | [官方博客 p7](https://qwenlm.github.io/page/7/)、[Qwen](https://github.com/QwenLM/Qwen)和 [Qwen2-VL](https://github.com/QwenLM/Qwen2-VL)指定历史主线，[#623](https://github.com/QwenLM/Qwen/pull/623) 精确检查。 | 已检查 | 公共韩文文档 PR 当窗关闭，未合入、无新代码；新代际的此前正文归对应日。 |
| SRC-DEEPSEEK | [平台日志](https://api-docs.deepseek.com/updates/)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)作者主线与 [HF](https://huggingface.co/deepseek-ai/DeepSeek-V2/commits/main)，以及 [Coder](https://github.com/deepseek-ai/DeepSeek-Coder)主线。 | 已检查 | 本日没有可核技术版本。检索口多带出一天，V2 README 链接对象经绝对钟确认属于 06-08，且只改徽标。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[Changelog](https://platform.kimi.com/blog/posts/changelog)和 [Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook)指定主线。 | 受阻 | 具名日志和已查主线在本窗无新增，完整同期技术目录未恢复。 |
| SRC-TENCENT-HUNYUAN | 全源及可识别同身份延续用户停止。 | 受阻 | 未访问，恢复须用户明确授权或提供可处理原件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)，[GLM-4](https://github.com/zai-org/GLM-4)、[ChatGLM3](https://github.com/zai-org/ChatGLM3)、[CogVLM2](https://github.com/zai-org/CogVLM2)、[CogVLM](https://github.com/zai-org/CogVLM)及当窗原事件。 | 受阻 | GLM-4 精确公共 push 和 patch 准入，ChatGLM3 #1260 双语介绍关闭；CogVLM2 TGI 首方权重对象在 06-08。历史 Research 整日目录未恢复。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[研究](https://seed.bytedance.com/en/research)、[2024 分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true)与[火山同期归档](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 论文可见 47/52，博客 2/31；当窗可见条目未找到符合条件的新增，缺失页不证明零。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[千帆发行说明](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[Paddle ERNIE](https://github.com/PaddlePaddle/ERNIE)主线、[erniebot](https://pypi.org/pypi/erniebot/json)及 [qianfan](https://pypi.org/pypi/qianfan/json)。 | 受阻 | 指定主线与两包无本窗首件。2024 六月历史日志有两条具日记录、三个事项，SFT weight 准入；系统记忆和第三方导入仅存可核角色。旧技术博客日目录未恢复。 |
| SRC-XIAOMI-MIMO | [官方项目](https://mimo.xiaomi.com/)及 [精确报告](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 本窗早于 MiMo 公开研究项目。 |
| SRC-MINIMAX | [中文尾页](https://www.minimaxi.com/api/news?page=9&locale=zh)与 [英文尾页](https://www.minimax.io/api/news?page=9&locale=en)各查至 p10 空、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)。 | 受阻 | 这些当前入口未覆盖本日的历史档。 |
| SRC-ARXIV | [窗首](https://web.archive.org/web/20240608205040id_/https://arxiv.org/list/cs/new)、[窗中](https://web.archive.org/web/20240609100427id_/https://arxiv.org/list/cs/new)、[窗尾](https://web.archive.org/web/20240609153352id_/https://arxiv.org/list/cs/new)原榜及前后控制。 | 已检查 | 三次实得仍为 Friday 7 June 的 394/54/398，周日当窗无常规新榜；OAI 唯一旧身份不是新发表，详见旁证。 |
| 表外：[GHArchive](https://www.gharchive.org/) | 指定发布仓与当窗 UTC 事件，重点核 [08Z 小时文件](https://data.gharchive.org/2024-06-09-8.json.gz) 的 GLM-4 具名 push。 | 已检查 | 截断小时中的单件完整事件有时间、public、分支、before、head 和 commit 列表，仅用于该阳性，不给未取尾部零记录结论。 |
| 表外：[Lumina-T2X](https://github.com/Alpha-VLLM/Lumina-T2X) | 对 [06-09T14Z 原公网事件](https://data.gharchive.org/2024-06-09-14.json.gz)和固定 PDF 定点恢复，核 05-12 角色、前一对象及 06-10 后继。 | 已检查 | 证实本窗公开同族技报。五月 checkpoint、六月底 arXiv 各自保留原公开角色。 |
| 表外：[PyPI](https://pypi.org/) | OpenAI、Anthropic、erniebot、qianfan 首文件上传 UTC。 | 已检查 | 指定四包无首件在该北京时间自然日。 |

[原始来源和旁证](../_sources/daily-20240610/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GLM-4 示例：回写工具结果与分段响应](https://github.com/zai-org/GLM-4/commit/a9fe1aba0231fc32587b25fe00cf2ecc0ab08799) | 2024-06-09 | 更新已公开本地示例的消息历史转换和流式字段，影响现有客户端消费。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [千帆多轮 SFT 的逐轮 weight](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月) | 2024-06-09 | 数据接口可对指定模型回答关闭直接损失，保其余轮次的监督。1 + 2 + 2 = 5 | 标准完成 | 仅报告 |
| [Lumina-Next 在原查询网格上分时压缩视觉 K/V](https://raw.githubusercontent.com/Alpha-VLLM/Lumina-T2X/1b0ee839a1bae13cfef015466e97c9147314e638/assets/lumina-next.pdf) | 2024-06-09 | 已公开模型系列补完整方法和受限时延对照。重要修订，不重复评分 | 深入完成 | 整合 · MULTIMODAL-GENERATIVE-PARADIGMS · [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#监督粒度执行网格与状态支持要分别匹配) |

## 4. 证据与知识整合

### [GLM-4 示例：回写工具结果与分段响应](https://github.com/zai-org/GLM-4/commit/a9fe1aba0231fc32587b25fe00cf2ecc0ab08799)

[公网 PushEvent 39127281485](https://data.gharchive.org/2024-06-09-8.json.gz)于 08:11:30Z 更新官方 `refs/heads/main`，在同一 public payload 里绑定 `a9fe1aba…` 与 head `adeeb0e…`。读取[实际 main 前后差分](https://github.com/zai-org/GLM-4/compare/56426f2186fc481e59b02b27453f250348e3f09f...adeeb0e8e0a461ed6882fc4743b0d5948890e8f2.diff)。[问题 #130](https://github.com/zai-org/GLM-4/issues/130)和 [#124](https://github.com/zai-org/GLM-4/issues/124)分别给已出现的结果回写、断行或信息不完整现象，判断限该本地示例。

`basic_demo/openai_api_server.py` 将收到的工具响应转换为带 function 标志的模型 observation，把先前 assistant 调用拆为函数名 metadata 和参数；输出侧检测到符合示例预期的函数形状后，逐字符发出参数片段，普通文本的首次发送由另一分支处理。旧路径已经有函数解析与文本流入口。此次只是确切改变请求和响应的适配边界，未验首包、结束原因、分片组合与完整 OpenAI 协议兼容，更不授予应用工具执行权限。[Ch62 入口状态的归属与协议兼容](../../../../books/part-06-ai-infrastructure/62-gateway.md#入口状态的归属与协议兼容)已分开参数缓冲、流结束和执行职责。补丁未增加值得改写该论点的长期证据，局部示例归报告。

### [千帆多轮 SFT 的逐轮 weight](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)

中文千帆官方变更的 2024 年 6 月表在 6 月 9 日写明，多轮数据新增配置 `weight`，所选模型回答可以跳过 loss。它改变的是该轮回答的监督责任，不把该轮历史从后续条件中删除，也不据屏蔽行为推断吞吐或模型质量。当前[平台导入规格](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/yliu6bqzw)的首方页面正文资源带 2025-05-15 文档日期，给出默认 1、`weight=0` 跳过本轮损失及支持模型；具体默认值和现行支持清单只佐证字段语义，不回填为 2024 发布全范围。[Ch29 的监督边界](../../../../books/part-04-training-system/29-sft.md)已有条件输入与 loss 掩码的分工，当前变更只用于该接入判断。

### [Lumina-Next 在原查询网格上分时压缩视觉 K/V](https://raw.githubusercontent.com/Alpha-VLLM/Lumina-T2X/1b0ee839a1bae13cfef015466e97c9147314e638/assets/lumina-next.pdf)

5 月 12 日的[同期项目快照](https://web.archive.org/web/20240512101014id_/https://github.com/Alpha-VLLM/Lumina-T2X)已宣布 2B Next-DiT、Gemma-2B 文本编码器和模型工件，旧 Lumina-T2X 的五月技报另有身份。现项目时间线的 05-29 索引条记录 2K 与 Time-Aware Scaled RoPE；05-12 行后来加上的 PDF 链不能回填当时正文。这里采用 6 月 9 日 14:57:25Z 的[公网主分支事件](https://data.gharchive.org/2024-06-09-14.json.gz)及其作者提交所固定的技报，新纳入的是同族方法及实验，早期模型公开不重复评分。

原稿 §2.2 的时间相关 RoPE 处理位置外推。§2.3 的 Flow ODE timestep 分配调整求解的时间网格，Context Drop 调整每次求值读取的视觉上下文。它保留完整网格的 Q，只在空间上平均池化视觉 K/V，从高噪声起点各层压缩逐渐恢复到低噪声末端全读。Fig.9a 是 2K、作者标作 75% downsampling 的定性样图。Fig.9b 单独按 50 步 Euler 比较：2048×2048 时 FlashAttention 为 74.1 秒，加入 Context Drop 后为 50.3 秒，两条没有 FlashAttention 的配置均 OOM。这个对照不提供独立画质指标、单项方法在 2K 下的无条件倍率或线上时延。也不能由末段恢复推早段失真可逆。已整合 [Ch24 的执行网格与状态支持](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#监督粒度执行网格与状态支持要分别匹配)，只加固定 Q 与分阶段压缩 K/V 的分工；不把联合 RoPE/Next-DiT 的画质变化归给该分支。

## 5. 缺口与下一步

- 本窗终态保留项。OpenAI、Anthropic、Google、Meta、Moonshot、Z.ai、Baidu 和 MiniMax 的现代目录、近档或指定发布日志未恢复完整同期日线。Seed 的官方历史分页差 5 篇论文与 29 个博客条目。取得目标日可读原始目录、明确首次公开日的具名原正文或可比精确工件后，只重开相应一行。这些缺口不用于正面证据、Books 或无遗漏断言。
- 腾讯混元全源和可识别同身份维持用户的停止。已停止的指定 Google OpenReview 同身份亦未访问。仅在各项停止条件解除后定点处理。
- 窗外只记交接。CogVLM2 的 TGI 官方 HF 工件对象时间和 README 明示的发布日期皆在北京时间 06-08，工件可用性、后到用户讨论与其日期分开。arXiv Monday 10 June 阳性原榜不纳入本窗。GLM-4 原代际、基础权重和当前业务端点未重评分。

## 6. 复核

既有 2 项的独立复核者：/root（非本日作者）。既有范围结论：通过。

- 独立读取窗首、中、尾的回放实际字节，三份 SHA256 同为 `43f94a40b8bf…`，都保留 Friday 394/54/398。窗前与紧接窗后的控制相同，后续 Monday 370/48/313 的 `590f7838f17c…` 确认回放能区分新榜。复核 DataCite 零与唯一 OAI 旧论文的角色，周日结论限常规新公告。核固定每日来源及 §5 的受阻范围和重开条件。
- 读取完整公网事件 `39127281485` 及实际前后 patch，事件从 `56426f…` 到 `adeeb0…` 并列 `a9fe1a…`，公开时钟落窗，消息入站转换和出站分片出自同一局部示例，保前版功能及未做完整协议运行验证的边界。对照官方六月原日志两条 6 月 9 日记录及现行文档内日期，排除既有上传教程和晚到系统记忆细节，只采用逐轮 loss 选择性屏蔽。Ch62/Ch29 相关分工已可定位，两项仅报告，书稿无写入。
- 逐项核候选配对、日期、关键差分、代表性排除和外部终态。V3、本地链接、Git 工作树及索引空白检查通过。

本次定点重开只涉及 Lumina-Next。/root 对 Ch24 完成独立 PRE 和实际 POST，写前 `30518abf7a76…`，实盘 `1f2fd02a5642…`，索引 `253632229bdf…` 一致。实际只在既有动态 patch 段与双分辨率状态段之间增加一段及唯一 `SF-2024-ARXIV-2406-18583`，固定原 PDF 回读与双空白检查通过。

复核者：/root（独立于原日报及本次增量作者）

结论：通过

- 对照同期五月项目快照、六月九日完整公开事件 `39131402839`、前一对象和固定技术稿。公开事件为北京时间 06-09 22:57:25，支持将实质新增方法放入本窗。五月模型工件与六月底 arXiv 公告各保留原有角色。
- 核读原稿 §2.3 与 Fig.9 两个面板，确认保留 Q、按阶段空间池化视觉 K/V，以及 2K、50 步 Euler 下仅 FlashAttention 条件内的时延对照。按现有 Ch24 论证核对新增段与前后关系，实际整合通过。原两项独立判断与 §5 定点重开条件继续有效。
