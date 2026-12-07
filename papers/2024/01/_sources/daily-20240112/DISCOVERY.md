# 2024-01-12 Daily 首批发现

北京时间来源日 2024-01-11（UTC `[2024-01-10T16:00Z, 2024-01-11T16:00Z)`），2026-12-03 13:41–13:43 +08:00 核查。作者记录待非作者校准，未使用 Catchup 或恢复混元。

执行分工：当前接力对话仅为 01-12 在途作者，主对话独立复核；共享 Books 未获定点写权，其他日报和全局状态不在写入范围。

实读 [05:03:25Z CS 同期原榜](https://web.archive.org/web/20240111050325id_/https://arxiv.org/list/cs/new) 共享原件，798143 bytes，SHA-256 `8938c74578fe98de53f48b92cdb35d71aaec4da3bddc8f429937c9ed8ac2de29`。H1 Computer Science，三栏 Thu, 11 Jan 24，New 205、Cross 28、Replace 190，423 唯一。按注册 12 分类/交叉身份筛训练 scaling、长上下文、语言接合与检索、服务 SLO、语音生成、评估、Agent 项等；标题过滤至各栏末项，人工读首批和代表排除完整题摘要，不做全学科全文审阅。

| 首批 New 线索 | 原约束 → 增量 → 待核选择 |
| --- | --- |
| [Benchmark Predictability](https://arxiv.org/abs/2401.04757v1) | 聚合平均分比单任务噪声小 → 11 架构区分总平均和任务外推误差 → 核拟合训练算力区间、数据异质性以及可用预测精度。 |
| [Translate-Distill](https://arxiv.org/abs/2401.04810v1) | 跨语言未标注相关性使双塔难训 → 让单语/跨语教师与翻译在不同位置结合 → 比固定语料和候选的语言路径，不以合成相关性当金标。 |
| [MoSECroT](https://arxiv.org/abs/2401.04821v1) | 低资源语言无足够预训练语料 → 用共同相对表示换 embedding → 记录强基线仍占优的反证，换输入层不等跨语言模型支持。 |
| [Adapting Retrieval Benchmarks](https://arxiv.org/abs/2401.04842v1) | 交互中生成与检索结果难同口径比较 → 借有判断的相关段与排名头部做代理 → 核语义相似性不等得到正确、有支持的答案。 |
| [Attendre](https://arxiv.org/abs/2401.04881v1) | FIFO 只留过去 KV，无法令已经离开的查询再获得未来信息 → 单独缓存被逐出的 query 并延迟获取 KV → 核读写时间、预测何时可以提交及 TriviaQA 有限证据。 |
| [MUCA](https://arxiv.org/abs/2401.04883v1) | 群聊不仅决定内容，还决定插话时机和接收者 → 将三项分开以模块执行、用人评及模拟 → 查参与者分布、对比流程和模拟能否外推真实协作。 |
| [Reasoning Step Length](https://arxiv.org/abs/2401.04925v1) | CoT 示范可能因写法/长度而非信息本身改变结果 → 压缩或重述中间步骤并含反侧示范 → 核 token 数与信息保持条件，不能推理越长越真。 |
| [HaltingVT](https://arxiv.org/abs/2401.04975v1) | 联合时空 attention 全 token 成本大 → 浅层 glimpser 和逐层数据自适应停留 → 核动作识别质量与实际运行，GFLOPs 不等延迟。 |
| [OTAS](https://arxiv.org/abs/2401.05031v1) | 多模型大小做弹性服务带来训练和导入开销 → 按 SLO 组织 batching 并以 prompt/裁剪调整 token 工作量 → 验 utility 含义、准确率可比、流量与稳定性。 |
| [Self-Talk for Task Dialogue](https://arxiv.org/abs/2401.05033v1) | 多轮 workflow 人工示例难制备 → 角色模拟自对话与按成功程度筛训练数据 → 核生成/筛选花销、对话成功与真人评估差异。 |
| [AUTOACT](https://arxiv.org/abs/2401.05268v1) | 专项 agent 轨迹依赖闭源教师 → 用已授权工具和有限种子合成规划轨迹及角色分工 → 核控制预算、工作流和合法任务表现，不复现自主攻击或扩大工具权限。 |
| [Theory of Mind: an Illusion?](https://arxiv.org/abs/2401.05302v1) | 平均提示分高不证明模型稳定理解人的信念 → 测行为归类并用无关扰动做反证 → 核人评与试验域，不据其替代人在控制回路。 |

代表初排：`2401.04854` 完整摘要是借新指称讨论信念/意图的诠释框架，不供可证模型或 Agent 控制机制；`2401.05010` 需核简单特征相加比复杂融合的同条件反证，暂不凭一组 few-shot 数字接收；`2401.04852` 法律查询应用未给全局检索机制，`2401.04929` 的攻击或复现不处理。Cross `2401.05314` 的配音数据集需核是否有可迁移的数据对齐/评价机制，不因数据量大收录。Replace 待核 `2304.11406`、`2310.08106`、`2312.04889`、`2401.02384`、`2401.02705` 的同日版本和实质差分。

## 机构当日具名结果

- Google [Can large language models identify and correct their mistakes?](https://research.google/blog/can-large-language-models-identify-and-correct-their-mistakes/) 明署 01-11；核心找错/给定错位后纠错、BIG-Bench Mistake 已见 [2311.08516v1](https://arxiv.org/abs/2311.08516v1)，同一 DOI [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2311.08516) `findable`、`registered=2023-11-16T02:15:30Z`。博客不改变论文首发。v2 另有 2024-01-09 UTC 提交和 01-10 UTC 更新字段，需在其实际公告日看修订，不能由 01-11 回顾重归。是否另有当日首发 dataset 版本须见带日期发布对象；不要默认再计家族。
- Meta [How Meta is advancing GenAI](https://engineering.fb.com/2024/01/11/ml-applications/meta-advancing-genai/) 正文日期 01-11，正文是 Audiobox、Emu、Purple Llama 等主题访谈入口，未披露当日新推理/训练机制或控制条件，留原名与链接作为回顾排除。这个博客条不代官方 Research 全日覆盖。

其余机构和具名触发尚待查，本日初筛不算证据审阅或验收。

## 续跑：首批位置、修订与新增交接

原件复验仍为 05:03:25Z、三栏 Thu, 11 Jan 24、205/28/190；全局位次 New 1–205、Cross 206–233、Replace 234–423，末项 `2401.04716`。首批准入见 [INDEPENDENT_FIRST](INDEPENDENT_FIRST.md)，新增 N103，13 项作者读证已在[日报 §3/4](../../12/README.md#3-候选与判断)，不重复校准。以下是续批处置，尚未并入这 13 项。

| 原榜换版 | exact 对比到哪里 | 续批判断 |
| --- | --- | --- |
| R281 LaMP [v2](https://arxiv.org/html/2304.11406v2) → [v3](https://arxiv.org/html/2304.11406v3) | §§2–4 / Tables 1–2：LaMP-2 弃新闻类别、换电影标签，补 IPA/FiD 和非个性化 Random。FiD vs IPA：U split 电影标签 Accuracy .642/.556，但 U 标题生成 ROUGE-1 .431/.450，T split 引用识别 .698/.714；选不同任务/切分，方向不完全同。 | **重要修订待复核**。旧 LaMP-2 榜分不能同新表拼；FiD 用更多检索项与独立编码，不证明同 token/时延更优。原家族日期不移。 |
| R348 GLA [v1](https://arxiv.org/html/2310.08106v1) → [v2](https://arxiv.org/html/2310.08106v2) | 定点比精确 HTML 标题、正文段、图题、表行，322 个归一化块只有摘要一处变，英文冠词 `an`→`a`；核心数表无改。 | 文字修订，排除，不重审 2023 内容。 |
| R368 KwaiAgents [v2](https://arxiv.org/html/2312.04889v2) → [v3](https://arxiv.org/html/2312.04889v3) | §4 Table 3 主表重算：GPT-3.5 overall 21.72→25.63；Qwen-MAT 34.20→39.85、Baichuan2-MAT 38.49→45.34。**正文所谓增量不能直接纵比**：v2 的 15.84/25.95 可复算为对各自基座；v3 的 14.22/19.71 则等于对 GPT-3.5 的差，而对各自基座应是 18.68/30.45。Tool-use/Reflection 列同改；lite 人工评价不是这张表。 | **重要修订待复核**。不把正文增量变化误说能力退步；具体重算规则尚未由版本声明解释，不声称新算法、线上成功或扩大权限；保原家族。 |
| R400 ChartAssistant [v1](https://arxiv.org/html/2401.02384v1) → [v2](https://arxiv.org/html/2401.02384v2) | §5 Table 4 相同 Ours-D：Pew 图表摘要 BLEU 16.2→14.1、OpenCQA BLEU 17.2→14.9；Ours-S ChartQA human 58.2→60.0。§6 Table 7 同步改数，方法仍为 chart-to-table 对齐再多任务指令微调。 | **重要评测修订待复核**，仅 v2 这一版。网页最新 v3 的纠错评论不倒灌到 v2；不能编造变数原因，也不迁移窗外 v3。 |
| R402 XUAT-Copilot [v1](https://arxiv.org/html/2401.02705v1) → [v2](https://arxiv.org/html/2401.02705v2) | v2 引言把 `Complete@1` 同 `Pass@1` 一起写入摘要性结果，但 v1 §4.1 已定义两项，19 个表行未变，主架构与受控 UAT 任务未变。 | 排除：导言澄清非新增指标或对照。不外推真实支付或执行权限；未访问腾讯混元。 |

### 当窗公开制品、控制面与触发

- **DeepSeekMoE Base/Chat 16B，拟入为公开制品，不把论文归入本窗。** [DeepSeek 官号公告](https://x.com/deepseek_ai/status/1745304852211839163)的[公开嵌入元数据](https://cdn.syndication.twimg.com/tweet-result?id=1745304852211839163&lang=en&token=3)返回同 ID、`screen_name=deepseek_ai`、`created_at=2024-01-11T04:41:17.000Z`；[官方 GitHub](https://github.com/deepseek-ai/DeepSeek-MoE)在窗内主支已有 README/权重路由，[HF Base](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base/commits/main)与[Chat](https://huggingface.co/deepseek-ai/deepseek-moe-16b-chat/commits/main)卡片 06:52:16Z/06:51:55Z 有更新，[同期公开讨论](https://github.com/deepseek-ai/DeepSeek-MoE/issues/3)08:29:34Z 已报告实际加载。HF 01-09 提交是版本记录，不作对外宣发时刻。[论文 v1](https://arxiv.org/abs/2401.06066v1) 01-11 17:31:42Z 提交已是北京时间次日，01-12 CS 原榜仅定点定位该 ID，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2401.06066) `arxiv.content/findable` 的 `registered=2024-01-12T03:08:59Z`；不补跑次日、不推本窗论文表。只拟采用已公开的细粒度路由专家与常开共享专家的配置身份及 Base/Chat 制品，不从公告认 145B 权重、公开训练或实测速度。
- **百度千帆 01-11 控制面，拟入为接口事件。** [官方一月档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88)同日本地日期列模型评估把人工/自动拆开、可创建 Prompt 优化任务并读任务详情、Prompt 评估有精确/正则/相似三个口径；另有数据和模型管理字段 `int`→`string`，但材料未给全部字段的具体兼容性迁移。建议只取可表达的控制/评价责任，不把“后台机制或语义准确”写成事实。ERNIE Speed/Mixtral 新服务、SFT/Postpretrain 模型范围和价格是同一公告中的别项，不按模型各计科研突破；次日 `tool_choice` 明明在 01-12，非本窗。
- **Qwen 兼容服务实现更新，拟入（非模型发布）。** [01-11 09:34:16Z 官方主支唯一提交](https://github.com/QwenLM/Qwen/commit/ab109ced9fe05781f5bbd2c3b41500bc58c17eba)差分不只有格式：`ChatCompletionRequest` 新增 `top_k` 并转交生成；assistant 文本续写分支接入本次 `system`，不再写死默认系统文本；流式自定 stop/函数调用不是由此宣布支持。应把采样控制、上下文保持和 API 模式边界与模型能力分开。Qwen-VL/Audio 的同 UTC 窗口官方主支查询无 commit（`?since=2024-01-10T16:00:00Z&until=2024-01-11T15:59:59Z&per_page=12`），[博客 RSS](https://qwenlm.github.io/blog/index.xml)在 01-23/25 与 02-04 才有三条所追踪公告。此结果仅覆盖上述条目。
- **Z.ai/ChatGLM3 窗内示例纠错，拟排。** [01-11 06:05:45Z 主支 #727](https://github.com/zai-org/ChatGLM3/commit/e1ee97103241c94f825dee07d088ec0a3383854f)只改工具示例客户端将 `functions` 改成 `tools`，没有后端工具语义变化或 GLM-4 公告。它是客户端兼容修复，不作为新模型/控制面机制入选。
- **实际触发 `SRC-LLAMA-CPP`：健康/就绪接口与 CUDA 地址完成各自独立。** [官方主线日期查询](https://api.github.com/repos/ggml-org/llama.cpp/commits?sha=master&per_page=50&since=2024-01-10T16:00:00Z&until=2024-01-11T15:59:59Z)一页 12 条、无后页；[#4860](https://github.com/ggml-org/llama.cpp/pull/4860) `merged_at=2024-01-10T19:56:05Z`，有精确提交 [cd108e6](https://github.com/ggml-org/llama.cpp/commit/cd108e641dbdedd8c5641c4cec1762f751f38136) 和当日[文档](https://github.com/ggml-org/llama.cpp/commit/7a9f75c38b5e62fe27b8a5a3ed823b4a3714024b)：HTTP listener 可先于模型完成，`/health` 分加载中 503、加载正常 200、加载错误 500，不认证可接入 slot/吞吐；拟入 readiness/负载交接而非模型变化。[CUDA set tensor](https://github.com/ggml-org/llama.cpp/commit/f34432ca1e0b288129390c1db8296a82aaf1e632)在 H→D copy 之后另加 device 同步，**并未移除前置同步**，拟作受限正确性修订，需另核 [上游 ggml #679](https://github.com/ggml-org/ggml/pull/679) 确切公开日及迁移身份，不先重计。代表排除：server 名称 typo、Metal 调试 group/弃用警告、重复同步汇总提交均不构成新机制；命名可编译调整不是新的量化格式。

### arXiv 相关主题补检与来源止点

沿已归档同日 CS New/Cross 的相关标题范围补 kernel/compile/cache/serving，foundation/Transformer/retrieval/reasoning，以及视听生成/多模态/Agent（标题提示分别 5/27/11 命中，可重叠，至 Cross 233；另有边界名称及初批）。具名完整题摘按下列处置，不扩成未命中全文任务，不重复开会员攻击原文：

- 拟入续核：N8 [DiffSHEG](https://arxiv.org/html/2401.04747v1)单向表情→动作和重叠扩展改变两个同步条件；核窗口交界及整链实时性，不于普通动作到真实控制作推断。N57 [ANGO](https://arxiv.org/html/2401.04898v1)一题多 keypoints 与人类难度标定/滚动抽样；需看能否改变排名或校准选择，若只是数据切片则排。N123 [xIoD](https://arxiv.org/html/2401.05072v1)在翻译前对难词做跨语解释与选择，不等普通 CoT；核困难集构造与额外 QE/模型调用。N161 [Divide and Conquer](https://arxiv.org/html/2401.05190v1)按多次输出的统计置信分流；核全人口、多次调用、选项误删及阈值泄漏。N185 [PIXART-δ](https://arxiv.org/html/2401.05252v1)分开 LCM 压步与 Transformer 条件控制，必要看同 checkpoint、精度、步数与质量，不把少步等同控制质量。N194 [Strange Dataset](https://arxiv.org/html/2401.05300v1)最小成对自指/非自指反侧，同时测验证和生成；要核分母、随机线和评分协议，不把样例数量当贡献。N199 [Print Debugging](https://arxiv.org/html/2401.05319v1)只作公开良性算法题中可执行反馈相对无状态自解释的局部候选，核相同预算与执行反馈可见性，不讨论目标程序漏洞或自动进攻。
- **C233 [ANIM-400K v1](https://arxiv.org/html/2401.05314v1) 拟入。** eess.AS 主类，原 CS Cross 233、v1 2024-01-10 18:32:38Z 提交；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2401.05314) `arxiv.content/findable`、`registered=01-11T03:12:33Z` 和最早公告界 01-11 01:00Z 均落本窗，组合只定 arXiv 公告。§2 用同画面的日/英音轨时间来对齐片段，并分单/多说话者，提出隐匿参照与固定基线供听评。它不等词级翻译对齐或听评已经验证；公开可访问不等可再分发/训练授权，版权已知边界下只评对齐、评价机制，不采用数据。
- 代表关闭：N32 T-PRIME 在无线协议识别领域复用 Transformer，不提出 LLM kernel 或通用运行机制；N46 CTNeRF 是特定重建中的时频运动聚合，未证基础生成或决策态；N73 去中心化 MARL 综述不供本次 LLM Agent 的执行/控制增量；N85 已知 shot/CLIP/聚类组合报告摘要指标，未给独立证据覆盖或读口反证，暂不把复合流程作新设计；N138 视觉加密分类的局部域适配不证明隐私或通用 PEFT 约束。N71 攻击排除保持，不读取或转述攻击细节。

确版定点已备：DiffSHEG §3.5/Table 1 的生成交界、扩展 baseline facial 分支不等同原比较；ANGO §3 和 Table 2/Fig. 7 可查同难度内的排序，而非只看整体难度单调；xIoD §4/§6.1 是困难集与组件拆分；N161 §3.2–3.4 先按选项数采样 4/5 次再分类，低置信增益不能忽略全量采样；N194 §3.4/Table 4 有非自指仍难的直接反侧；N199 定点仅 §§4.1–4.4 的良性算法题、指标与预算。以上是给续批校准定位，并非正式 §4、代码核验或复现。

### 再核：上游身份与较早公开

- [ggml #679](https://api.github.com/repos/ggml-org/ggml/pulls/679) `merged_at=2024-01-05T15:00:01Z`（北京时间 01-05 23:00:01）；上游 CUDA 同步修复在窗前。本窗是同修复到达 llama.cpp 的兼容/正确性事件，不把它冒充当日发现的新算法或全新家族；只留迁移说明待审，不独立重复评分。不要翻查或重跑窗前日报。
- [ggml #693](https://github.com/ggml-org/ggml/pull/693) `merged_at=2024-01-11T07:27:48Z`，紧接 llama.cpp [精确移植](https://github.com/ggml-org/llama.cpp/commit/f85a973aa139ae6f37e8b8e1966f1d278b5e0372)；实际移除 `ggml_cpy_inplace`、`ggml_cont_inplace` 两个公开符号，保留普通 copy/cont，cont 不再走旧 alias 分支，copy/cont 的梯度建图也不受旧的 `inplace` 参数抑制。**补作独立的 API/alias 修订候选**；不等 ABI 兼容、零成本迁移、广义 memory savings，也不与 `/health` 或 CUDA 串成一项。
- N185 PIXART-δ 的低步数 **LCM 组件已早发**：[官方 HF LCM 卡历史](https://huggingface.co/PixArt-alpha/PixArt-LCM-XL-2-1024-MS/commits/main)有 2023-11-30 权重、12-02 首卡；01-11 [ControlNet #70](https://github.com/PixArt-alpha/PixArt-alpha/pull/70) `created_at=05:04:00Z, merged_at=05:05:50Z` 当窗进公开官仓，同期 arXiv N185。只拟采用 ControlNet-Transformer 及该发布中新增的可控组合，LCM 基础能力保早发身份、不单重计；核连续控制质量和运行预算，不直接搬速度数字。

### 机构可见覆盖与恢复点

2026-12-03 20:44–20:48 +08:00 续核。官方可见页与其日期前后界是当前停点，不用未检出的全量结论取代历史缺口。

| 日常来源 | 已核入口、停止位置与处置 |
| --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)共 1441 项，时间覆盖到 2015；筛本站 01-08–12 相邻条目及官方 release notes。GPT Store/Team 的 RSS 日期同为 01-10 08:00Z，不当真实小时；[01-10 17:26:36Z 的官宣](https://twitter.com/sama/status/1745135061731803571)在北京时间 01-11 确认已上线。正文新增分发/工作区而非所查模型机制、训练或系统证据，按范围排除，非认定它们精确窗外。01-12 农业应用非范围。 |
| SRC-ANTHROPIC | [01-17 同站新闻档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)当时可见列表从 2023-12-19/12-07 向旧页，未列已经有独立官方页的 01-14 研究；因此此快照不能单独证明 01-11 的完整目录。补现站 Research 与 01-10–12 主题/日期站点查找，未见当窗原文；已知研究官宣日期 01-14，留题名/日期不取攻击细节。要证明剩余覆盖，须取当时有效 Research 完整目录或具名原件。 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2024/01/)在 Jan08→11→12，01-11 自纠错回顾；其指向的作者 [BIG-Bench-Mistake 实际仓](https://github.com/WHGTyen/BIG-Bench-Mistake/commit/90084fd567ae952cd021e465b78f0f368442230d)初始提交 2023-11-16T01:09:46Z，日窗查询前先后只有该初始条目及同日 UI screenshot，无当日新数据制品。DeepMind 新闻 [p9](https://deepmind.google/blog/page/9/)→[p10](https://deepmind.google/blog/page/10/)读完一月三件：01-17 AlphaGeometry、01-04 高级机器人、01-02 视觉鲁棒性新闻，均不在窗；后两件公开日期用原文章 `article:published_time` 核。同期论文可见范围已与原榜主题交叉，不将年度索引当精确日历。 |
| SRC-META-AI | [官方 Publications p20](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20)的主列表经过 Jan18→Jan09（受限 W4A16 Triton 工作）→Jan06；p19 末 Jan30、p21 起入十二月。加工程博客原文的 01-11 访谈排除；没有把博客替代研究列表或将日标窗外原作重归。 |
| SRC-QWEN / SRC-DEEPSEEK | 官博客/仓/制品相邻日期、窗内精确事件和负侧见上一节。新增项目仅据官方可见集；不是品牌所有下游部署的枚举。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)可见最早 2024-05-29；[API changelog](https://platform.kimi.com/docs/changelog)最早 2024-04；[团队回顾](https://platform.kimi.com/blog/posts/kimi-latest)明确 2024-01-31 开放平台公测回顾，不能投到 01-11；[临近 01-18 官网快照](https://web.archive.org/web/20240118022123id_/https://www.moonshot.cn/)只有站壳，无同期目录。范围只签到所查入口；要恢复 01-11 其它公开材料需同期技术公告/Research 档或官仓原件。 |
| SRC-ZAI | 官方 Research、release-notes 首查，现页没有可日期筛到 2024-01-11 的旧目录；[01-19 旧站快照](https://web.archive.org/web/20240119094054id_/https://www.zhipuai.cn/)里是壳。官方 ChatGLM3 主支同 UTC 段两条（提交与 merge 同 #727），已读并排；[公司时间线](https://z.ai/company)确认一月 GLM-4 的月级事件，不能当 01-11 日级原件；需历史发布归档或具名原件方可填这部分。 |
| SRC-BYTEDANCE-SEED | Research/public papers 两入口、官方组织创建 2025-03-12，Availability 对当时站未返有效快照；[方舟 2024 发布档](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)与[五月正式家族发布](https://docs.volcengine.com/docs/technical-analysis/byte-dance-doubao-foundation-model-released-volcano-engine-full-stack-ai?lang=zh)不能补成一月旧云雀目录。团队当时存在，不作不适用；需带日期旧版技术档或原发布。 |
| SRC-BAIDU-ERNIE | 中文技术博客可见最早 2026-04-15；试其 page/2 与 2024/archives 返回同批内容而非有效 2024 页，ERNIE 主支同 UTC 窗口 0 commit。千帆一月档原日有新接口，见具名材料；不能据另一产品目录替代旧 ERNIE 博客的不可见部分。 |
| SRC-XIAOMI-MIMO | [官仓元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) 2025-04-26 创建，官方命名项目晚于窗；报不适用该来源，不对小米其它团队作排除。 |
| SRC-MINIMAX | 当代中英 Blog/Agent 技术栏与 01-12 临近官网快照（只余极简壳）；[官方 04-17 回顾](https://www.minimax.cn/news/%E9%80%9A%E7%94%A8%E5%A4%A7%E6%A8%A1%E5%9E%8Babab65%E7%B3%BB%E5%88%97)说 abab6 在一月，[同期投资人公告](https://www.mingshivc.com/index/article?id=358)及公开保留的原公众号截图指向 01-16 全量，先前半个月是部分客户内测，不作 01-11 首次公开。若需覆盖其它旧技术发布，须有同期原文/有效历史索引；不是零命中证明。 |
