# W40 论文和公开角色差额

七份现行 Daily 的 366 表行对应 365 材料身份。旧稿 `2040758` 有 66 个可定位 arXiv ID，47 个未直接与当前 Daily 候选表对齐。以旧稿定位补核差额，因范围或持续停止不请求原件 7 项，其余 40 项精确 v1 摘要、同 identity DOI/元数据与实际重要命题见 [逐项索引](./EXACT_SOURCE_INDEX.json)、[原始 DOI](./EXACT_DATACITE.json.gz) 和 [原件 URL、HTTP 与哈希](./ORIGINAL_REQUESTS.json)。

## 确定日期的独立依据

- 当前重用 [2025 年 arXiv 原公告和分配 ID 规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 与 `arxiv.content` 同 DOI 注册，按北京自然日单日包线填表。可用原日 New 匹配时优先采用直接公告。09-29/30 的 W39 保存仅 availability/历史请求未返回列表，不作为 0 命中，现可定日身份按同 DOI 精确联合界。
- 实际读到四份官方公告历史整页。标题 10-01 New/Cross/Replacement 783/71/459，10-02 为 577/82/390，10-03 为 573/68/368，窗外邻接 10-06 为 457/51/293。保存日期、HTML 头与 page grouping 同时核。出现 Cross、Replacement 或抓取日期并不能自动替换此前 New 归属。具体缓存 URL 在 [原件索引](./ORIGINAL_REQUESTS.json)。
- RLP `2510.01265v1` 10-03 New #60，[09-30 NVIDIA 原文](https://research.nvidia.com/labs/adlr/RLP/) 同题技术内容可定日，采用同族的作者技术发布和 arXiv 两个角色。09-26 是提交信号，2026-04 NVIDIA ICLR 页是发表。Ovi `2510.01284v1` 10-03 New #74；后续 Ovi 1.1 的 10 秒实验另日，W40 只采用 v1。
- [Self-Forcing++](https://arxiv.org/abs/2510.02283v1) 原旧稿说 18.3 MB 档解码受阻；当前 [10-04 Daily 的 v1 证据与独核](../../../10/04/README.md#self-forcing-towards-minute-scale-high-quality-video-generation) 已把应属 10-03 的研究证据纳入，包括真实自生长历史分布与短 teacher 反馈。现有命题按原限制复用，周稿不另列候选。09-29 [DeepSeek-V3.2-Exp/DSA](../../../09/30/README.md#deepseek-v32-exp) 及 09-30 实操 SparseServe 各沿原 Daily；`2512.02556v1` 的同名正式 DeepSeek-V3.2 主报告联合界在 12 月，与本次 DSA 首发分开。

## 范围、去重和纸证处置

- [MinerU2.5 作者 changelog](https://opendatalab.github.io/MinerU/zh/reference/changelog/) 明示 09-19 发布 2.5 模型，09-26 2.5.4 发布技术报告，[09-17 的明确预发行权重 README](https://huggingface.co/opendatalab/MinerU2.5-2509-1.2B/commit/d4420e19a31cd59bb6149443ef94747ca786c9a8) 担任前置工件。09-29 `2509.22186v1` 题摘和必要 §2/5 的低分辨率定布局、高分辨率按区域解析和 Bench 对照可定身份，但缺 09-26 原正文之外的同周新机制/结果，不作为首次或重要修订，归 [W39 的 09-26 技术报告](../../2025-W39/README.md#mineru25-技术报告)。
- [MCPMark 09-20 v1.2.0](https://github.com/eval-sys/mcpmark/releases/tag/v1.2.0) 是已发布的 benchmark 工件；09-30 `2509.24002v1` 给出任务分类、四次模型评测统计及操作环境说明，仅考虑良性评测。v1 §3/4 的本地与远端结果同时换工具与任务人口，单一 pass@1 排序不独立改变工具权限/运行假设，未能和早工件隔离出本次采用的新测量合同。可接受的新版本、冻结评测 population 或不同受控约束到达才按个案重开。
- [Interactive Training v1](https://arxiv.org/html/2510.02297v1) §2.2–3 的 callback 控制、量尺记录和 checkpoint 分枝真实存在。其 GUI 操作演示及少任务设置未给独立可复用的控制策略、有效状态修复或迁移证据，关为已有训练状态与版本编排组合，保持该局部结果。
- 保持七个旧稿具名来源的任务范围停止 `2509.22067`、`2509.22830`、`2509.23426`、`2509.23951`、`2509.24285`、`2509.25175`、`2509.26603`。按用户停止、安全和当前项目阶段不请求原件或通过替代入口继续。此处的身份只为避免重复请求，不授结果或覆盖。
- §4 的技术采用限精确 v1。研究角色如 GRPO-MA 的两个 advantage 共用同一种 reward，不引入独立 judge；SANA-Video、d²Cache、SLA、SparseD、Sequential Diffusion 与 dParallel 的不同状态和回退单独记定。普通工具与数学按每项原证范围截取，不用攻击、危险自动工作流或未验证权限。

剩余原旧台账里已有 Daily 处理的身份按具体日证复用。原时间窗是周一至周日和 UTC，W40 当前是北京时间周日至周六；09-29 arXiv 导航不能自动回移为 09-28，旧界中的晚刊或 10-05 日不归本周。


- TRM 作者[当前页面](https://alexiajm.github.io/2025/09/29/tiny_recursive_models.html)元数据标 09-29，已介绍 y/z 递归并给舍入结果，但当期页面内容、公开时点与后加 arXiv 链接未能回溯。按具名早披露线索保留，精确训练图、停止监督和消融由 [W41 的 10-07 New v1](../../2025-W41/README.md#tiny-recursion-model-技术报告)支持，不重复使用作者页给 W40 评分或 Books。
