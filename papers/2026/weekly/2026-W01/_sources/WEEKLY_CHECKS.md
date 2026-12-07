# W01 · 周级原源定界与排除证据

检查窗口 2025-12-28 00:00 至 2026-01-04 00:00（右开，BJT）。窗口资格优先采用官方公开日期或可定位的发布字段；GitHub 的 `relative-time` 取该 release 正文旁的字段，不能用后传的 asset 或 tag commit；PR 取创建、合并两字段并区分意义。日期写到哪一层，覆盖就到哪一层。固定源见当前报告 §2；Daily 的完整原记录及 Stop 在[复用表](./DAILY_REUSE.md)。

## 当窗证据与需优先复核的排除

| 主题／材料 | 真实窗口与必要证据 | 判断与边界 |
| --- | --- | --- |
| SGLang [PR #16053](https://github.com/sgl-project/sglang/pull/16053)／[补丁](https://github.com/sgl-project/sglang/pull/16053.patch) | 公共页 `createdTime 2025-12-29T07:27:12Z`、`mergedTime 2025-12-30T05:06:06Z`；作者描述、连续两遍 GSM8K 的修前后记录；精确 patch `6601a55f01ad240cb93adf3c22cade3d59b5f1ea` 只改 `piecewise_cuda_graph_runner.py`，merge `9416464` | `is_mamba_track_enabled` 只允许 extra buffer + radix + 无 spec；`warmup_torch_compile`、`capture_one_batch_size` 和 `replay_prepare` 的 ForwardBatch 都带三项 tracking；后者仅在源和目标 buffer 存在时复制当前批字段。不是 cache 开关 A/B，不能推广到任何 spec、其它型号或跨租户风险结论；正文不引用缺细节的跑分。 |
| SGLang [v0.5.7](https://github.com/sgl-project/sglang/releases/tag/v0.5.7) | `2026-01-01T10:01:57Z`，`232982a`；Highlights L146–161，修复在 L1101 | 发布汇集同一个 PR，另不计。动态 PP [#11852](https://github.com/sgl-project/sglang/pull/11852) `c01b2ee` Dec12、EPD [#12263](https://github.com/sgl-project/sglang/pull/12263) `9acb21a` Dec14、SBO [#9660](https://github.com/sgl-project/sglang/pull/9660) `20aad5b` Dec03 已有公开合并源；[Gateway v0.3.0](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.3.0) Dec24 22:00Z 即 Dec25 BJT；[EAGLE3 draft bundle](https://lmsys.org/blog/2025-12-23-spec-bundle-phase-1/) 为 Dec23 已公开具名版本。不是因版本包含就变成 Jan01 首次机制。 |
| Prime Intellect [RLM 作者实验](https://www.primeintellect.ai/blog/rlm) | [Blog 日期卡](https://www.primeintellect.ai/blog) Jan01，局部机制/设置 L35–78、benign task 对照 `Timing by Environment` L309–319、`Math-Python Environment Ablations` L341–366 | Needle 无子调用，少 token 仍耗时；作者归因到 prefill／decode 构成而非经操纵单独证实。Math-Python 同一 50 个提示及 seed/data order 只改变单命令限时这一组设置；放长限时没有产生预期的宽泛子调用益处。两对照不串作统一实验。旧首发与日报 v1 则见 [Daily](../../../01/02/README.md#recursive-language-models)；不采用跨后端或未披设置的有效性、全费或安全结论。 |
| Mind Lab [MinT](https://www.mindlab.im/updates/mint-rl-infrastructure-for-experiential-intelligence) | 作者日期 Jan01，正文 L38–73：作者称 Tinker-compatible、导出权重后建立 sampling client；L82–93 的万亿级 LoRA 结果指原 [2025-12-02 作者卡](https://www.mindlab.im/updates) 不是这条发布的新对照 | 公开和迁移接口事实保留；未披实际 backend 调度、状态一致性、重试或 SLO 合同，不能从新托管服务上线推断新的训练控制机制。现行 Ch59 写明完整 revision/residency/readiness 边界并引用 May 论文；不把该论文的实现内容倒填到 Jan01。 |
| FlashInfer 自动 nightly | GitHub [p25](https://github.com/flashinfer-ai/flashinfer/releases?page=25) / [p26](https://github.com/flashinfer-ai/flashinfer/releases?page=26) 发布正文日期 UTC：Dec28 `05:27:18`、Dec29 `05:24:53`、Dec30 `05:16:42`、Dec31 `05:23:23`、Jan01 `05:28:57`、Jan02 `05:18:06`、Jan03 `05:04:53`，分别仍为同日 BJT | 七条 `nightly-v0.5.3` 逐条仅自动构建及对应日期身份，排除无新公开设计的普通 build；[PyPI history](https://pypi.org/project/flashinfer-python/#history) `0.6.0rc2` Dec20→`0.6.0` Jan08，分开登记与网站 Release；不由 nightly 日生成反推没有普通代码变更。 |

## 目录边界与外部限制

- [Ai2 Latest](https://allenai.org/research?o=45)：按官方 Next 跨 9/18/27/36/45 偏移，仅用相邻页日期找第6页（第46–54条）；Jan21 HiRO-ACE 紧接 Dec15 Bolmo。Ai2 [Papers](https://allenai.org/papers)明示精选，不给实际本周的归属日级完整切片，不作为不存在研究的证据。
- [BFL Blog](https://bfl.ai/blog) 可见页面只露新卡；官方页面序列化的 31 对 `publishedAt`/slug 样本越过窗口：`2026-01-15T15:00:00.000Z` `[klein]` → `2025-12-01T05:00:00.000Z` Series B → `2025-11-25T15:11:07.812Z` `flux-2`。官方 Research 列表相邻 Mar03→Nov25；不是用 Jan15 单文证明全站无更新。
- [EverMind Blog](https://evermind.ai/blogs) 官方 HTML 121 个 `<time datetime>`（含多栏可能重复，不称 121 个家族）；最早 2025-09-30，本窗为 0，近邻 `2026-01-05T00:00:00.000Z` / `2025-11-26T00:00:00.000Z`。Jan05 [作者正文](https://evermind.ai/blogs/everos-sota-results-across-four-memory-benchmarks-and-what-it-means-for-llm-agents)指向 `2601.02163`，暂只作 W02 链路，未重扫 arXiv。旧 `EverMemOS` Releases 重定向 [EverOS](https://github.com/EverMind-AI/EverOS/releases)，实际页 10/10/6，末 `v1.0.0` Jun06 `05:50:36Z`。
- METR 三栏：Research 日期 Jan22→Nov19 2025；Notes 页的可见日期尾为 Jan22 2026；Updates 日期 Feb17→Dec09 2025。未用站上的窗口外安全材料或内容推断，未扩扫。
- GitHub Releases REST 403 配额到达后停止；不冒用 API 回执。可读官方 HTML 仍有独立的发布日期。FlashInfer 先读第1–8页的发布元数据，再定点用第12/16/20、22–26页缩小范围，停于与本窗相交的第25、26页；未读与本窗无关的变更正文。不拿发布日期边界冒证明所有普通提交和 tag。
- Physical Intelligence 按此前平台入口访问限制停住，Hunyuan 按用户全源 Stop 停住；两者均未访问、重试、委派或改入口，仅标原本地历史证据。日报各自停止与替代状态维持原记录；未重跑 arXiv 日目录或已受验证的 OpenReview。
