# 2025-05-27 Daily：来源与筛选记录

窗口：2025-05-26 00:00～24:00 `Asia/Shanghai`；对应 UTC `2025-05-25T16:00:00Z`（含）至 `2025-05-26T16:00:00Z`（不含）。检查：2026-11-23 14:24～15:00 +08:00；本档案独立启动，无旧周报、日报候选或处置输入。

## arXiv：直接公告恢复

- [2025-01-06 的官方排程及发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)给出 Thu 14:00～Fri 14:00 美东的普通公告时段为 Sun 20:00；换算到本窗为 05-26 08:00 北京时间。使用 [Wayback 回存的 arXiv 官方 cs/new](https://web.archive.org/web/20250526085937id_/https://arxiv.org/list/cs/new)：捕获 UTC 2025-05-26 08:59:37，源 HTML 标头 `Showing new listings for Monday, 26 May 2025`。完整页内 New 707/707、Cross 69/69、Replacement 399/399（标号从 777），页脚总数 1175，已闭合到末页；解压响应 SHA-256 `69b778a1ba865c2fe64bd76196b14476ae4a6112ca7d767af10b8974c7fee65d`。这是原站列表记录，Wayback 捕获时刻只证明页面已存在，不是论文公开时刻。
- [后相邻 cs/new 快照](https://web.archive.org/web/20250527090000id_/https://arxiv.org/list/cs/new)显示 `Tuesday, 27 May 2025`，与 Monday 列表分开。从 [arXiv 博客五月末检索](https://blog.arxiv.org/wp-json/wp/v2/posts?after=2025-05-19T00:00:00&before=2025-05-30T00:00:00&per_page=30)未恢复设定该 Sunday 公告延期的通知；不拿“假日”推断本窗零命中。后相邻列表大且只读标头，不作为该日覆盖或假日原因证明。
- 最初尝试 arXiv `/list/cs.CL/2025-05-26` 返回 400，`recent?date=2025-05-26` 实为当前列表，CDX 精确 cs.CL 在 05-25～27 无回存；cs.CL 快照跳到 05-22，cs.LG 跳到 05-30。最终由总 cs 原始公告恢复，cs.AI 对应快照交叉检查三篇早投稿。没有把失败入口当日内无命中。
- [五月路由聚合](../may-2025-arxiv-announcement-recovery.json.gz)及 [DataCite 五月原始页](../datacite-arxiv-202505-created/)仅用于主题索引查漏，`owner_report_date`、旧标题、`created` 等不是公告证据。定点向 DataCite 精确 DOI `/dois/10.48550/arxiv.<ID>` 重新请求时所得身份和唯一 v1 Submitted，可与 v1 abstract history 互校；`arxiv.content` / `findable` / `registered` 为公告最晚界，不是发表时间。举例 `2505.17694` Fri 2025-05-23T10:03:28Z / 2025-05-26T01:58:06.000Z、`2505.18091` Fri 16:46:24Z / 2025-05-26T02:07:22.000Z、`2505.18102` Fri 16:57:34Z / 2025-05-26T02:07:38.000Z，均由本窗上下界夹定，且在公告原文出现。早投稿 `2505.17052`、`17060`、`17074`、`17083`、`17122` 的普通排程下界跨日，靠公告直接恢复，不以注册时间单独定日。
- 当日公告与现在 exact-v1 页面并非一定同字：用 arXiv ID 捆绑身份、日期与版本，但引用正文用当前可取的精确 `/html/<ID>v1` 和 `/abs/<ID>v1`。其中 `2505.17694` 旧路由 CoDec / exact-v1 FlashForge，`2505.18102` 旧路由 CapBencher / exact-v1 How Can I Publish…（正文名 PhishBencher），`2505.17639` 则 exact-v1 是 PEP+TAER，不从路由文本借用后续方案。

## 主题、停止点与反样

公告日期先定，再浏览主线题目，交叉分类按 arXiv ID 合并。主刊切片：`cs.CL/LG` 为 decoder 架构、長上下文/权重、数据配比/容量、预训练/RL、模型评价，`cs.AI` 为工具与任务规划/记忆、RAG、实际执行失效；`cs.DC/AR/PL/OS/PF` 为大模型并行、通信、运行时、KV、GPU kernel/量化、调度，补检 `cs.CV/RO` 的视觉/语音生成、codec、世界模型/VLA 和 `cs.IR/MA` 的检索、协作与证据汇总。字符串搜索定位相关段，按完整题摘判断，检查相关标题及时注意不含通用名词的 H2、ECHO-LLaMA、L-MTP、WonderPlay。全页 1175 条不是研究队列，也不归纳为 1175 项贡献或已逐篇初筛。

首批准入核查：FlashForge／Data Mixing／PhishBencher，另以 [DO-RAG](https://arxiv.org/abs/2505.17058v1) 作区别样本：数据库/电气 QA 的图谱抽取、向量检索和生成后 refinement，未在题摘呈现可单独验证的新检索条件或接口语义，未因多域指标或 Agent 名称入选。其它代表反样：

- `2505.17039` 是啤酒菜谱分类，非模型系统贡献；`2505.17934` 是 AMD EPYC L3 对 CFD 性能的研究，不外推到 LLM GPU cache；`2505.18013` 的不聚焦模型 serving 的分离内存一致性缓存可作邻接线索，不当 KV-cache 管理工作。
- `2505.18105` ManuSearch 的三 Agent 按规划、搜索、网页抽证据分工及基准是可复现的应用组合；如经完整题摘仍不能区分分工机制、搜索预算和外部证据增益，不直接建立互联 Agent 设计结论。
- 与用户限制相交的入口、命题仅记录排除类别，不转查同身份，不从攻击细节取证。
- 独立复核从已缓存的主线题摘发现遗漏，不重扫 1175 条。官方 New 位置与补入结果：17260 #162（定向更新／随机控制）、17312 #189（输入条件下选择配置）、17612 #379（教师轨迹与学生结果分开）、17616 #383（早退与任务状态）、17673 #424（技能流程组件消融）、17967 #592（投影基维护）、17974 #597（加权压缩保相关性）、18065 #655（有限预算下奖励排序与搜索）。仅报告其受测机制边界。
- New #387 的 17623 评估对象限矩阵/ReLU 及线性网络的验证，没有新增对当前模型推理行为的证据；保作相邻领域线索。Replacement #1020 CodeCrash v2 在早期已对照的结论上增加重复测量统计，定点核 Appendix B 表 8–9 未见改变结论或新验证契约，不重计家族。

### Replacement 与排除样本

在 399 条的非全量主题切片中检查实际差异：position IDs 与视觉压缩扩展；OT 与 FP4 的部署成本；CopySpec 的组合 baseline；KV 分配；并发 KV；LoRA invocation。入选的 7 份当日版本都由官方列表的 Replacement 或同家族对应精确提交历史定位，不把它们计作首次公开。

- [MMInference v2](https://arxiv.org/html/2504.16083v2)：对照 v1，§3.3/附录 C.5 的校准任务、每模型搜索与预算未变；“accepted”不形成新的稀疏布局机制或公平成本。
- [UWM v3](https://arxiv.org/html/2504.02792v3)：对照 v2，未来观测与重建的同一必要消融从正文移至 A-A.2，原 v2 IV-D.5 已有；不是本日产生的新 action/liability 结论。
- [Capacity-Aware Inference v3](https://arxiv.org/html/2503.05066v3)：与 v2 的主要小节及方法结论一致，不能从同日版本链推得新 router 行为；[Stop Summation v2](https://arxiv.org/html/2504.15275v2) 方法、主结果与消融结构保留，本次对照未发现新增 credit assignment 机制。
- [LaViDa v2](https://arxiv.org/html/2505.16839v2)：目录/许可证与复现章节重排，抽查 speed-quality 评估和机制未发现新增控制边界；[Fundamental Limitations v2](https://arxiv.org/html/2410.04271v2) 增补复杂性背景和构造附录，主结论仍限 SETH/任务假设，不扩大为实测算法通用下界。
- [FBQuant v2](https://arxiv.org/html/2501.16385v2)：正文的量化误差反馈、layer-wise branch detach、融合执行在早版已有；v2 把 zero-shot 子表和 ill-posed 背景补齐，不凭新页数判断新的量化或部署表现。

不因热门关键词入选：Agent 流程样本 ManuSearch（分工和开源复现,未显示新执行语义）、Deep Video Discovery（用已有工具循环做长视频定位，未提供独立可移植的执行新条件）、TransBench 的对照反例是只换基准任务的 CHART-6（目标为人类图表理解标注，不将新题数本身当 LLM 基础设施证据）；跨领域范围反样 `2505.17116` 的地理任务 SFT/prompt 比较、`2505.17934` CFD L3。补检 cs.AR 中 `2505.17626` 是随机深度 CNN 边缘执行，不以设备功耗结果替大模型推理结论。安全研究只保留防御性结论，明确隔离会帮助复现冒险动作或构造规避材料的内容；不等于对这些外围话题进行全量筛选。

## 平台与固定机构入口：查询记录

机构先查表列官方入口，再按 `2025-05-26` / `May 26, 2025`、邻近 2025-05-25～27 与对应研究主题定点补检；动态目录没有返回目标年段，不记为无结果覆盖。GitHub 官方 API 限定 `since=2025-05-25T16:00:00Z&until=2025-05-26T23:59:59Z&per_page=100`，需按北京截止重新切；提交只发现机制入口，不自动代表入选事件。变更的发布日期、合并公开日期和 commit 日期分别标记。

- LM Evaluation Harness：`#3011` [PR](https://github.com/EleutherAI/lm-evaluation-harness/pull/3011) 合并 `2025-05-26T12:45:16Z`，vLLM V1 multiprocessing DP 路径进入复现检查；另一项为新增 Arab Culture 任务，不据此宣称评估方法变化。
- TensorRT-LLM：`#4615` [PR](https://github.com/NVIDIA/TensorRT-LLM/pull/4615) 合并 `10:25:11Z` 导入静态 expert assignment/load balancer；`#4621` [PR](https://github.com/NVIDIA/TensorRT-LLM/pull/4621) 合并 `09:10:55Z` 修正 LoRA task 排序前保持 context 状态分组。不是 release 时间。其它普通日志、测试和重构不单建队列。
- llama.cpp：`#13800` [PR](https://github.com/ggml-org/llama.cpp/pull/13800) 合并 `13:56:49Z`，streamed tool-call delta 的 id 层级、type/name 增量合约；`#13786` [PR](https://github.com/ggml-org/llama.cpp/pull/13786) 合并 `15:03:57Z`，无工具请求不走工具解析的崩溃修复。两项同属先前 streaming-tool 变更的边界，按不同事件保留，不称全面兼容。
- JAX/Mosaic GPU 有 `2025-05-26T10:07:57Z` remote async copies / collective matmul 提交；[JAX v0.6.1 官方 Release API](https://api.github.com/repos/jax-ml/jax/releases/tags/jax-v0.6.1) 发布在 `2025-05-21T18:30:19Z`，不把开发提交算当日发布。Kueue `#5309` [PR](https://github.com/kubernetes-sigs/kueue/pull/5309) 合并 `12:00:20Z`；`pkg/cache/tas_cache.go` 根据两个资源到达顺序构造缓存，controller 新增更新路径；是实际正确性触发。例行依赖升级不单列。
- Web 归档记录只支持可见范围。OpenAI 06-02 Research 确认 05-23 o3 Operator 为顶部近邻，Anthropic 06-02 News 夹住 05-28 董事与 05-22 模型事件；DeepMind 05-28 Blog、Meta 05-28 Blog、Qwen 05-29 Blog、Seed 06-06 Research、Moonshot 06-17 平台和 Baidu 06-30 Blog 按日报 §2 的实际停止点。Google Research 和 FAIR 辅目录、Z.ai、MiniMax 的历史切片缺口隔离，不由标题搜索无命中消掉。
- 对窗口触发信号做定点核验，未开启週级来源扫描。[ICML 2025 日期](https://icml.cc/Conferences/2025/Dates)与 [Author Instructions](https://icml.cc/Conferences/2025/AuthorInstructions)的录用与 camera-ready 不等于本窗新公开批次，个别 arXiv correction 按 Replacement 处理；MLSys 再检了 [2025 Proceedings](https://proceedings.mlsys.org/paper/2025) 的年份入口而未发现本窗新批次信号，不开整会题目队列。
