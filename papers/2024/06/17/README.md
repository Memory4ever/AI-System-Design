# Daily Research — 2024-06-17

**规范：** V3
**窗口：** 2024-06-16 ～ 2024-06-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:16:03+08:00

## 1. 结论

- Neurocache 把定容历史状态、一次近邻搜索和取回后的邻域扩展分开。Ch22 补上淘汰、候选扩展和多文档问答退步的边界。HybridBERT 的受控对照显示部分层采用加性注意力有早期训练优势，原 BERT 的分数在训练时间拉长时接近。
- ChatGLM3 的本地工具注册示例修正已公开接口字段。此次没有增加模型能力或验证工具执行。星期日两侧的真实 arXiv 公告分别属于周五与后一北京时间日。
- 六个候选家族，五个深入、一个标准。一项整合 Books，五项仅报告。五项论文取同期出版原件的技术证据，较早作者工件或后到 arXiv 版各自处理。整日已完成独立验收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News 两份同期回放](https://web.archive.org/web/20240616010434id_/https://openai.com/news/)、[Research](https://web.archive.org/web/20240616004946id_/https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)、[Python 包](https://pypi.org/pypi/openai/json)。 | 受阻 | News 同字节及 Research landing 为当时可见范围，独立研究目录全日未恢复。Python 1.34.0 与 1.35.0 跨窗，无本日新首文件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News 前档](https://web.archive.org/web/20240615035045id_/https://www.anthropic.com/news)、[API 发布说明](https://platform.claude.com/docs/en/release-notes/overview)和[包历史](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 前档最新技术卡片标 Jun 12，同日 News CDX 未返回可读项目，0.28.1 初包在前日。需同期研究原件。 |
| SRC-GOOGLE-AI | [Research 六月](https://research.google/blog/2024/06/)、[当时 Publications](https://web.archive.org/web/20240615180758id_/https://research.google/pubs/)、[DeepMind p9](https://deepmind.google/blog/page/9/)至 p11 相邻博客与[论文 p4](https://deepmind.google/research/publications/page/4/)、Gemini/Vertex 历史。 | 受阻 | Publications 原页可读但没有完整日过滤。月页邻近 06-14 与 06-18，06-14 两篇按实际早稿去重。已停止的具名 OpenReview 身份未访问。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[同期前一日 Blog](https://web.archive.org/web/20240615081026id_/https://ai.meta.com/blog/)、[Engineering 六月](https://engineering.fb.com/2024/06/)及 Llama3、Cookbook 固定分支。 | 受阻 | 原回放与可见月档无当窗口具名技术增量。两 main 当窗无新，FAIR 原日切片仍缺。 |
| SRC-QWEN | [官方 p7](https://qwenlm.github.io/page/7/)至 p8、Qwen main 与 Qwen-VL master 分支过滤。 | 已检查 | 06-07 至 08-08 的博客边界及两个分支的结果没有当窗新成果；范围限这些入口。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、V2／LLM／Coder V2 指定 main 范围以及 V2 官方模型记录。 | 受阻 | 06-14 托管别名在前窗；Coder V2 作者仓上传对象在下一自然日。完整旧 Research 本日切片缺。 |
| SRC-MOONSHOT | [研究博客入口](https://platform.kimi.com/blog)、[变更日志](https://platform.kimi.com/blog/posts/changelog)与历史 Cookbook 入口。 | 受阻 | 可见日志 05-29→06-28 未列本日。旧目录无可用当日回放，旧仓地址无法恢复有效分支视图。 |
| SRC-TENCENT-HUNYUAN | 全源和同一材料身份按用户授权维持停止。 | 受阻 | 未访问。仅由用户明确恢复范围或提供获准原件重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布日志](https://docs.z.ai/release-notes/new-released)、GLM-4、ChatGLM3、CogVideo、CogVLM2 固定主线与 [ChatGLM3 #1269](https://github.com/zai-org/ChatGLM3/pull/1269)。 | 受阻 | #1269 有确切窗内开放和合入，GLM-4 README 对象在后窗；机构旧研究日切片未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)的 2024 API offsets 0/20/40/60、[火山 2024](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 实取 47/52 论文、2/31 技术页，取得条目无本日目录日标。缺页不给零值。 |
| SRC-BAIDU-ERNIE | [2024 年六月厂商日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)、[文心博客](https://ernie.baidu.com/blog/zh/)、ERNIE develop／release/v1.5 与[千帆首文件](https://pypi.org/pypi/qianfan/json)。 | 受阻 | 厂商日志由 06-14 到 06-17；包与固定主线无差额，历史技术博客原日切片缺。 |
| SRC-XIAOMI-MIMO | [MiMo 官方站](https://mimo.xiaomi.com/)与[初代原稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 截点早于该研究项目公开。 |
| SRC-MINIMAX | [中文末页](https://www.minimaxi.com/api/news?page=9&locale=zh)、[英文末页](https://www.minimax.io/api/news?page=9&locale=en)和 p10 停点、[Agent Tech](https://agent.minimax.io/docs/techblog)。 | 受阻 | 确认为中文 2024-10-23 与英文 2025-02-09，未到目标日。 |
| SRC-ARXIV | [窗口首部](https://web.archive.org/web/20240615160342id_/https://arxiv.org/list/cs/new)、[中段](https://web.archive.org/web/20240616035850id_/https://arxiv.org/list/cs/new)、[尾部](https://web.archive.org/web/20240616154715id_/https://arxiv.org/list/cs/new)、[后控](https://web.archive.org/web/20240617041600id_/https://arxiv.org/list/cs/new)与 DataCite/OAI。 | 已检查 | 三份窗内原榜同一 Friday，440/60/285 为先前公告。Monday 属后窗。定点元数据查询均未见本窗记录。 |
| 表外：[ACL Anthology NAACL 2024](https://web.archive.org/web/20240616104612id_/https://aclanthology.org/events/naacl-2024/) | 原目录六卷共 921 个题录链接（915 篇文章及 6 个卷首）、出版方 [#3388 合入](https://github.com/acl-org/acl-anthology/pull/3388)，定点筛长历史压缩、训练注意力及并行配方，及前窗同身份验证。 | 已检查 | 只核实际关联的技术项；目录与对象不作全会议、各论文最早公开日期的证明。 |

[原始来源、时间与停点](../_sources/daily-20240617/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM3 #1269：修正本地工具注册字段](https://github.com/zai-org/ChatGLM3/pull/1269) | 2024-06-16 | 本地示例的注册声明需符合自身读取路径。重要修订，不重复评分。 | 深入完成 | 仅报告 |
| [Neurocache：定容历史状态和检索后的邻域](https://aclanthology.org/2024.naacl-long.50.pdf) | 2024-06-16 | 每 token 的压缩状态定容保存，从一次近邻查找扩展实际读取域，分别验淘汰、查询和相关性。 3 + 3 + 2 = 8 | 深入完成 | 整合 `MODEL-LONG-CONTEXT` [Ch22 选择器摊销](../../../../books/part-02-model/22-long-context.md#选择器的成本如何摊薄刷新复用与地址状态) |
| [HybridBERT：受控条件下混合加性与自注意力](https://aclanthology.org/2024.naacl-srw.30.pdf) | 2024-06-16 | 比较替换层的位置和训练阶段，而非将不同注意力的质量差异按固定训练时间合并。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LSI 用固定谱方向吸收量化误差](https://aclanthology.org/2024.findings-naacl.173.pdf) | 2024-06-16 | 量化重构可只训练固定奇异方向上的增量，需比较位宽、分组与过拟合。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [SLiM 先近似筛选多头候选再构造验证树](https://aclanthology.org/2024.findings-naacl.63.pdf) | 2024-06-16 | 把多步候选的生成、验证树大小和接受判定分别计费。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [COMEM 分离持久权重编辑与按请求取回的示例](https://aclanthology.org/2024.findings-naacl.151.pdf) | 2024-06-16 | 模型中已写入的更新与当前请求检索来的示例，需分别验改目标和原邻近事实。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [ChatGLM3 #1269：修正本地工具注册字段](https://github.com/zai-org/ChatGLM3/pull/1269)

[官方 PR 元数据](https://api.github.com/repos/zai-org/ChatGLM3/pulls/1269)为 06-15T16:12:29Z 创建、16:12:38Z 合入，均在北京时间 06-16。[精确补丁](https://github.com/zai-org/ChatGLM3/commit/3ed9c3a9b0d78a0dde19f34a20b42a74322abadd.patch)改 `tools_using_demo/tool_register.py` 的本地注册声明，`parameters` 更正为 `params`。同时代 README 的消息示例仍有 `parameters`，注册内部描述与外部调用示例不可混用。它修正静态本地接口，运行中兼容性及执行结果未实测。仅报告。

### [Neurocache：定容历史状态和检索后的邻域](https://aclanthology.org/2024.naacl-long.50.pdf)

作者在 §§3.1–3.4/Fig. 2 与 Table 1 用一个中层投影得到每 token 压缩状态，存于固定大小的历史缓存。每 token 只做一次近邻查找，既可扩展已命中位置附近的状态，也可在后续 token 的注意力中使用邻近前序 token 的已取结果。多个缓存注意层分别从共享检索结果投影自己的 K/V。作者的距离实现仍扫描 `m` 个压缩条目；近邻调用数下降与真实延迟、缓存全费和淘汰漏读分开。

§§4.2–4.3/Table 2 的 PG-19/LongPile 对照区分从头训练和给冻结主干加新参数。§5/Table 3 在 Llama2-7B、Mistral-7B 上呈现单文档及 few-shot 增益，同时 Mistral 的 HotpotQA 和 MuSiQue 低于文字检索。追加投影、注意块、LoRA 训练和真实访问范围需一并计费。Ch22 补入定容淘汰和两种近邻扩展的代价，原作者旧代码对象与七月 arXiv 版分别登记。

### [HybridBERT：受控条件下混合加性与自注意力](https://aclanthology.org/2024.naacl-srw.30.pdf)

§3.2 与 §4.2–4.4、Figure 3、Tables 1–3 比较 12 层的隔层交替、端部保留自注意力而中段使用加性注意力、全加性与原始 BERT。单 RTX A6000、最大长度 512 的 MLM 训练中，混合方案前 1–2 天领先，常规 BERT 在 5 天时接近，全加性模型仍有明显训练差距。Table 2 在 4 核 CPU 上测一个含 211 个词级 token 的输入，两种混合排布分别为 742/701 ms，原 BERT 为 713 ms。两种排布方向不同，混合结构附带归一化与参数差异，短程结果不能归于注意力替换单因。仅报告该精确对照。

### [LSI 用固定谱方向吸收量化误差](https://aclanthology.org/2024.findings-naacl.173.pdf)

§§3.2–3.3 Eqs. 5–6 与 §4.4/Tables 4–7。固定 SVD 的 U/V，仅由逐层激活重构目标训练奇异值增量。部分 grouped 配置允许领先块参数取更丰富的形式，校准用特征、平滑及 clipping 分别记。W3/W4 部分受测配置有效，在规模更大的受测模型和逐组定标下，收益可能减弱或出现过拟合；作者在所用 LLaMA 的 W6A6 未能完成 LSI 训练。精确实验读出不能授全局最优或部署 kernel 加速。仅报告。

### [SLiM 先近似筛选多头候选再构造验证树](https://aclanthology.org/2024.findings-naacl.63.pdf)

§§3.2–3.3、Eqs. 2–3、Alg. 1/Fig. 4 与 §§4.1–4.4。边缘预测头给候选池，以固定 bigram 权重作近似排序后只验证部分共享前缀。前缀共用压去重复验证，生成与筛选自身要记时，近似排序也可能漏掉更好的路径。原文 §3.1 Eq. 1 与 Alg. 1 验证目标模型的 argmax，沿候选树接受与目标贪心选择一致的最长前缀。该贪心等价条件不能移作保任意采样分布的证明，CPU/RTX4090/A100、量化与否各按原具名台架。仅报告。

### [COMEM 分离持久权重编辑与按请求取回的示例](https://aclanthology.org/2024.findings-naacl.151.pdf)

§§4.1–4.2/Fig. 2 和 §§5–6/Tables 1–6 比较 MEMIT 权重更新、按请求检索更新示例、改述和相邻三元组，以及两者联合。对固定 GPT-J/GPT-NeoX 的 zsRE/CounterFact，万量级更新时目标事实、同义问题、编辑邻近的既有事实分别核；权重更新和命中同类示例的行为不能混成永久修复。检索预算、污染、示例过时和原事实误改影响独立评价；不据此认证在有写入冲突的知识库或线上系统正确。仅报告。

## 5. 缺口与下一步

- 本窗终态保留项。§2 所列各机构完整历史 Research/News、Seed 的缺页和 MiniMax 旧目录只认已恢复范围，缺口不用于正面证据、Books 或无遗漏断言。取得有明确公开日期的同期原件或原目录时，仅定点重开。停止的腾讯混元源及指定 OpenReview 身份继续遵循用户授权。
- 窗外交接。DeepSeek Coder V2 作者仓当前首个含 README/论文的对象时间为北京时间 06-17 20:12:50。公开 Push 时钟和 HF 工件另由后一窗口核。本窗不使用提交对象推测当日可下载。Neurocache 后到的 `2407.02486v1` 与 LSI 后到的 `2406.16299v1` 只在出现实际技术增量时组成另一事件。会务方存放的精确稿本对象含 4 月文件时间，目前缺带日期的公开可读索引、存档或作者正文事件；仅取得该类证据才重开初次公开角色。

## 6. 复核

复核者：/root/week_acceptance（非作者，独立单日上下文）。

结论：通过

- 独立复算源窗首、中、尾三份 Friday 榜相同，各 2,326,542 B、440/60/285，邻日 Monday 榜 382/38/261；本窗 DataCite 为 0、OAI 为 noRecordsMatch。核定固定来源日期边界、两份 OpenAI News 回放、Anthropic 邻档、Seed 47/52 与 2/31 的实得范围、两止于旧日期的 MiniMax 列表及四个相关包的首工件。停止的来源及同身份保持原授权边界。
- 复核出版方 #3388 的公开合入与原回放六卷的 921 条题录，逐 ID 点查当期五论文和工程 PR 的六行配对。Neurocache 的 m 项距离、两类扩展与多文档反侧，HybridBERT 的早期 MLM 和具名 CPU 对照，LSI 的 grouped/大模型边界，SLiM 的目标贪心条件，COMEM 的权重/按请求示例及主要控制均回到精确表与方法。ChatGLM3 原补丁和对应调用文档的字段角色不同，未给运行结论。
- 早稿对照采用会务原件目录与四篇 exact 稿，另查定点同类稿以及作者 HybridBERT 05-03 README。JHU 目录与父页及五个单篇路径在 04-01～06-15 的 CDX 均 200 空列，当前相关件 Last-Modified 在 04-03 只是对象时钟；保本窗出版角色，初次作者稿公开日保留为 §5 定点。抽查这些方向的更早同族 WID、OFA、PEMA、DTM、DIoR，不再次评分。[会务精确目录](https://www.cs.jhu.edu/~kevinduh/t/naacl24/final_pdf/)
- Ch22 写前与实际写后均通过，新增段保持旧 MemOnce 与后文。实盘 `303b8828d5dfabd681a560426d06ace5689c2dbd2755216ce055cb2bfae280bd`、原索引 `15e61393dc98196100c5dfc07550db8afa29e8c8`。V3、六个表列/证据配对、三本地链接、42 条窗口测试及两侧 Git 空白均通过。本日无进一步可执行项，§5 只保外部材料边界。
