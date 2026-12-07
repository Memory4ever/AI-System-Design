# Weekly Research — 2025-W43

**规范：** V3
**窗口：** 2025-10-19 ～ 2025-10-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:28:20+08:00

## 1. 结论

在同一片上 KV 里，刷新频率可同时依 token 使用价值与位段决定。字符级收敛也可以和任务授权分开验收。两项设计均已写入 Ch54 与 Ch82。KServe、Kueue 和 TensorRT-LLM 的版本进一步表明，上游控制记录、执行状态和资源释放必须分别核对。

七份 Daily 共复用 350 条原表身份与其独立审阅。对 41 个已知待确认日期的事件全部拿到实际公告，另查周级机构及工程来源。本周共 36 家族完成作者证据审阅，18 标准、18 深入，其中 6 为既有家族重要修订。Books 两处实际写入均有独立 PRE 和 POST。全周已通过独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 受阻 | 原日报 §5 的历史段与终态保留项仍按具体身份生效。 |
| SRC-ANTHROPIC | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 已检查 | 只按原日报的可见范围。 |
| SRC-GOOGLE-AI | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 受阻 | 原日报 §5 的历史段与终态保留项仍按具体身份生效。 |
| SRC-META-AI | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 受阻 | 原日报 §5 的历史段与终态保留项仍按具体身份生效。 |
| SRC-QWEN | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 受阻 | 原日报 §5 的历史段与终态保留项仍按具体身份生效。 |
| SRC-DEEPSEEK | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 已检查 | 只按原日报的可见范围。 |
| SRC-MOONSHOT | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 受阻 | 原日报 §5 的历史段与终态保留项仍按具体身份生效。 |
| SRC-TENCENT-HUNYUAN | 用户明确停止。沿原日报记录保持停止，未抓取。 | 不适用 | 本次排除整个具名来源。 |
| SRC-ZAI | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 受阻 | 原日报 §5 的历史段与终态保留项仍按具体身份生效。 |
| SRC-BYTEDANCE-SEED | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 已检查 | 只按原日报的可见范围。 |
| SRC-BAIDU-ERNIE | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 已检查 | 只按原日报的可见范围。 |
| SRC-XIAOMI-MIMO | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 受阻 | 原日报 §5 的历史段与终态保留项仍按具体身份生效。 |
| SRC-MINIMAX | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 | 受阻 | 原日报 §5 的历史段与终态保留项仍按具体身份生效。 |
| SRC-ARXIV | [七份日级原结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)，本窗只补有实际日证差额。 41 具名差额实际日期与范围处置见 [公告回放](./_sources/PAPER_DELTA.md)。 | 受阻 | 已核具名归属。未见的一般历史时点和原已有未决定理不由此次覆盖。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-09 机构消息 → [10-24 AI Studio](https://mistral.ai/news/ai-studio/) → 11-19 后续条目。 | 已检查 | 首方披露 prompt/model/dataset/judge 草稿到运行版本比较、trace/eval/反馈等产品接口，当前公开材料无可核的新状态机、工程实现或净收效。关闭产品公告。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 未提供此窗日期页。[Research 第55–63条](https://allenai.org/research?o=54) 10-16 olmOCR 2 → 10-22 OlmoEarth → 11-04；[Open models impact](https://allenai.org/open-models-impact) 的 October 页定点查案例。 | 受阻 | 历史 Papers 可核日期切片仍缺，Research/Impact 不代替。10-22 OlmoEarth 为地球观测产品。10-24 解读采用实际早稿分责。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 05-29 Kontext → 11-25 FLUX.2；[Blog](https://bfl.ai/blog) 当前可见日期与首方限定补检。 | 受阻 | 主体研究目录穿窗，但 Blog 当期历史段不充分。以可读当期归档或具名材料恢复。 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) 与 [历史 Blog](https://www.pi.website/blog) 最新请求及期内机器人/VLA 限题补检。 | 受阻 | 没有能核 10-19～25 连续范围的历史入口。已证 Apr22 π0.5 与 May28 knowledge insulation 不代目标。 |
| SRC-WORLD-LABS | [Research／Insights](https://www.worldlabs.ai/blog) 10-16 RTFM → 10-28 SplatTransform → 11-10 Marble 邻页。 | 已检查 | 本窗仅目录日期边界，RTFM 复用 W42，后续作品交 W44。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 机构消息 → 2026-07-26 合作。 | 已检查 | 可读当时两侧，无本窗技术正文。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [Newsroom](https://reflection.ai/newsroom) 可查到早侧 08-09 文章和 2026 当前新闻。本周日期切片的模型/API 限定搜索。 | 受阻 | 2026-10-22 status 不能回填 2025，需有日期的历史官网或原技术版本。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 2026-03-10 才正式启动。 | 不适用 | 早于可证对外入口。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 09-29 LoRA → 10-27 Tinker，[News](https://thinkingmachines.ai/news/) 10-01 → 10-29。 | 已检查 | 早期服务和技术文分开，10-27 交 W44。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) Aug27 Environments Hub → Oct27 Environments Program，按官网列表截止。 | 已检查 | 10-27 转 W44，无本窗具名技术事件。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 10-16 日本当地日 ShinkaEvolve 续篇 → 10-30。首方引文日期已与 W42 绝对时区核对。 | 已检查 | 10-15 BJT 后续复用 W42，10-30 所见归 W44。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 首发 2026-05。 | 不适用 | 早于可证对外入口。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早见 2025-12-01，[Publications](https://www.mindlab.im/publications) 后于该日。 | 不适用 | 当时无已证发布入口。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 的 MAGI-1、[项目 release](https://github.com/SandAI-org/MAGI-1/releases) 无 tagged Release，[MagiAttention 第2页](https://github.com/SandAI-org/MagiAttention/releases?page=2) v1.0.4 10-13 → v1.0.5 11-19。 | 已检查 | 既有 MagiAttention 1.0.4 消费 W42，不由 README 后改日期倒投。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 从 09-30 LoCoMo 到 11-18/24/26 的博客日期。 | 已检查 | 只覆盖当前可见技术目录，两侧相关事件分别不进本周。 |
| SRC-METR | [Research](https://metr.org/research/) 10-14 MALT → 11-19，[Updates](https://metr.org/blog/) 10-23 gpt-oss review → 10-28，[Notes](https://metr.org/notes/) 10-06 → 11-04。 | 已检查 | 10-23 保留审阅独立性与评价先纠错再重测的审计边界。危险能力增强内容停止。 |
| SRC-PYTORCH | [1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条。[v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16 → [v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) 11-13。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.9.0 10-15 → 2.9.1 11-12。 | 已检查 | 2.9 原 release 与首包同属 W42。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条。[core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) 10-08 → [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.14.0 10-08 → 0.16.0rc0.dev104455 10-30。 | 已检查 | 正式 release 与首包分别止于 0.14.0、0.16.0rc0.dev 邻接。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。[v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0) 10-08 → [v0.18.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.1) 10-24 → [v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2) 11-06。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.18.0 10-08 → 0.18.1 10-24 → 0.18.2 11-06。 | 已检查 | 0.18.1 精确 12，配置允许异步 engine，归当窗。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。[v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15 → [v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) 11-14。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.6.0 10-16 → 0.6.1 11-14。 | 已检查 | 0.6.0 已由 W42 完成适配/采样契约。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条。[v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03 → [v0.11.1](https://github.com/vllm-project/vllm/releases/tag/v0.11.1) 11-19。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.11.0 10-04 → 0.11.1 11-19。 | 已检查 | 正式版本无当窗增量。日期内 RFC 查询止唯一页 0。DeepSeek-OCR 定点主线查询 2，见正本。 |
| SRC-SGLANG | [3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条、[4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条。[v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3) 10-07 → [v0.5.4](https://github.com/sgl-project/sglang/releases/tag/v0.5.4) 10-26。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.3.post3 10-17 → 0.5.4 10-24 → 0.5.4.post1 10-27。 | 已检查 | 0.5.4 首 wheel 与后 GitHub notes 按角色归属。两版本选档精确核对。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21 → [v3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1) 11-13。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.5.0 10-14 → 3.5.1 11-12。 | 已检查 | 10-14 先包归 W42，10-21 官方 release notes 是后续公开角色。加入日志可核条件，不重分同版算法。 |
| SRC-FLASHINFER | [32 页](https://github.com/flashinfer-ai/flashinfer/releases?page=32) 10 条、[33 页](https://github.com/flashinfer-ai/flashinfer/releases?page=33) 10 条。[nightly-v0.4.1-20251018](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251018) 10-18 → [nightly-v0.4.1-20251019](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251019) 10-19 → [nightly-v0.4.1-20251020](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251020) 10-20 → [nightly-v0.4.1-20251021](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251021) 10-21 → [nightly-v0.4.1-20251022](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251022) 10-22 → [nightly-v0.4.1-20251023](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251023) 10-23 → [nightly-v0.4.1-20251024](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251024) 10-24 → [nightly-v0.4.1-20251025](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251025) 10-25 → [nightly-v0.4.1-20251026](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251026) 10-26。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.4.1 10-14 → 0.5.0rc1 10-30。 | 已检查 | 本窗七个 nightly 和末端 tag 差 23，0.4.1 正式轮次已处理。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。[v2.28.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.7-1) 10-18 → [v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) 11-11。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.3 09-06 → 2.28.7 10-22 → 2.28.9 11-18。 | 已检查 | 2.28.7-1 首官方 tag 在 W42，10-22 CUDA12 首包只支持分发渠道。 |
| SRC-HF-TRANSFORMERS | [6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条。[v4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1) 10-14 → [v4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3) 11-25。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.57.1 10-14 → 4.57.2 11-25。 | 已检查 | 4.57.1 当窗前，4.57.2 只见后窗 PyPI，4.57.3 后窗 release。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。[v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15 → [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1) 10-20 → [v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0) 11-03。 | 已检查 | rc1 首标签 10-20 BJT。旧 rc0 与 11-03 GA 分工。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 条。[ray-2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0) 10-11 → [ray-2.50.1](https://github.com/ray-project/ray/releases/tag/ray-2.50.1) 10-19 → [ray-2.51.0](https://github.com/ray-project/ray/releases/tag/ray-2.51.0) 10-29。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.50.1 10-18 → 2.51.0 10-29。 | 已检查 | 2.50.1 首包在 W42，10-19 release notes 在 W43，无新增 patch。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 06-19 正式 spec 到 11-15 下一可见 RC。具名 SEP 两日期合并查询止 0 结果。 |
| SRC-TENSORRT-LLM | [6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条。[v1.2.0rc0.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0.post1) 10-14 → [v1.2.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc1) 10-22 → [v1.2.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc2) 11-07。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.2.0rc0 09-30 → 1.2.0rc1 10-22 → 1.2.0rc2 11-07。 | 已检查 | rc1 首包和 release note 同日。真正差分 163，不与 1.0.x 稳定支线混合。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条。[v0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1) 10-14 → [v0.6.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.0) 10-28。 | 已检查 | W42 已审 0.5.1，10-28 0.6.0 下窗，版本交接。 |
| SRC-KUEUE | [v0.14.1](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.14.1) 10-08 → [v0.14.2](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.14.2) 10-23 → [v0.14.3](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.14.3) 10-30。KServe 队列元数据触发。 | 已检查 | 实际看自动重评、严格 merge 与 topology pod-set 限制。 |
| SRC-LLM-D | KServe 接入触发，查 [v0.3.0](https://github.com/llm-d/llm-d/releases/tag/v0.3.0) 10-11 和 [v0.3.1](https://github.com/llm-d/llm-d/releases/tag/v0.3.1) 11-06 两侧。 | 已检查 | rc1 安装／测试接入不是独立版本。 |
| SRC-OPENREVIEW | 复用 10-22、10-23、10-25 Daily 具名论坛或稿件。对应 arXiv 官方日证已恢复。 | 受阻 | 尚存非同一角色的论坛、其它旧稿日期限制。用户指定的 Google OpenReview 项保持停止。 |
| SRC-DEEPGEMM | 沿 TensorRT-LLM rc1 #8087 对 Qwen3 MoE Attention 分支限制。 | 已检查 | 仅调用者约束，未发现具体独立版本迁移证据。 |
| 表外：[Meituan LongCat](https://github.com/meituan-longcat/LongCat-Video) | 作者窗口 README、[精确作者 PDF commit](https://github.com/meituan-longcat/LongCat-Video/commit/c3b23fbb7b01ef41f30ee22a0ac1100e51160926) 与后一份 29f48a5，还有 10-28 arXiv。 | 已检查 | 保持工件交付与后續论文正文版本区别。 |
| 补检：[Wayback 日公告](https://archive.org/wayback/available) | 定点查 10-19～28 官方 cs/new。[日期表](./_sources/PAPER_DELTA.md) 有实际公告及精确席位。 | 已检查 | 仅用于已有 41 个冲突位置及 LongCat 查漏。 |
| SRC-MLCOMMONS | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-STANFORD-CRFM | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-LM-EVAL-HARNESS | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-MLSYS | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-USENIX | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-JAX | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-LLAMA-CPP | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-TORCHTITAN | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-KUBEFLOW | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-GATEWAY-INFERENCE | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-DEEPEP | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |
| SRC-A2A | 已根据本周发布、日报和候选判断。 | 未触发 | 无独立增量入口。 |

[机构定点](./_sources/WEEKLY_ORG.md) · [工程版本](./_sources/WEEKLY_PROJECTS.md) · [Daily 复用](./_sources/DAILY_REUSE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Rethinking Toxicity Evaluation](https://arxiv.org/html/2510.15007v1) | 2025-10-20 | 单标签标注会把重叠类别互斥化。改用多标签审阅和按类评价以区分错漏的来源。 2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。评价主体、任务覆盖与验收信号分开，过程和结果分别测。 |
| [The Coverage Principle](https://arxiv.org/pdf/2510.15020v1) | 2025-10-20 | 平均负对数似然无法保证参考分布里的稀有解还可采到。比较完整回答概率比的尾质量与有监督 BoN。 3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)。参考概率支持、有限预算 Pass@k 与目标策略变化分别讨论。 |
| [KServe v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1) | 2025-10-20 | 发布预览在两种工作负载类型传播获准的队列元数据，并区分 CA 注入和模型存储兼容。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-KSERVE-TOPOLOGY` [Ch53](../../../../books/part-05-inference-system/53-kserve-llm.md)。明确 LLMInferenceService 和 Deployment/LeaderWorkerSet 生命周期，排队由其 controller 拥有。 |
| [Attention to Non-Adopters](https://arxiv.org/html/2510.15951v1) | 2025-10-21 | 只用采纳者日志定义能力会漏掉另一组真实需求。访谈结果使评价人群需要显式标注。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限非采纳者样本只改变本评价人群说明。 |
| [ESCA](https://arxiv.org/html/2510.15963v1) | 2025-10-21 | 长视频转成全量文本仍难定位动作。用可提示的时空场景图，按需选证供 embodied policy。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。结构化感知输出进入动作执行前仍须独立核环境与控制。 |
| [Limits of Emergent Reasoning](https://arxiv.org/html/2510.15974v1) | 2025-10-21 | 状态记忆失败可能混淆推理崩落。给模型工具当前状态后测试是否真的消除崩落。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。评价主体、任务覆盖与验收信号分开，过程和结果分别测。 |
| [Cog-Rethinker](https://arxiv.org/html/2510.15979v1) | 2025-10-21 | 全失败组得不到常规相对奖励信号。把全失败输入重送拆解和反思路径，单计额外 rollout 成本。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)。分组采样、弱覆盖、优势和新增推理预算是不同变量。 |
| [AMiD](https://arxiv.org/html/2510.15982v1) | 2025-10-21 | 教师与小模型的 token 概率差不只由 KL 方向控制。用可调混合助手分布重配高低估位置的梯度权重。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：可调分布插值只验证于指定模型配对和评价。 |
| [Can GRPO Help LLMs Transcend Their Pretraining Origin?](https://arxiv.org/html/2510.15990v1) | 2025-10-21 | 比较 GRPO 前后不能以单一成功率判断是否创造新解。参考支持和受控 OOD 轴验证重分配的边界。 3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)。分组采样、弱覆盖、优势和新增推理预算是不同变量。 |
| [Grid-like Code Quantization](https://arxiv.org/html/2510.16039v1) | 2025-10-21 | 静态码字不能刻画动作导致的时空变化。以动作决定 attractor code transition，联合消费观测轨迹。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。预测基本单位须绑定可消费动作与历史；实验状态不等物理世界。 |
| [Kelle](https://arxiv.org/html/2510.16040v1) | 2025-10-21 | 统一刷新支付低价值 KV 的保真成本。按 token 重要性和位段双轴定刷新，并在容量约束下选择性重算。 2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#生命周期还会改变片上-memory-的保护成本)。同一类、同一层 KV 内部的分 token 及位段刷新。 |
| [PrivacyPAD](https://arxiv.org/html/2510.16054v1) | 2025-10-21 | 统一改写会伤害合法任务的消费字段。评估逐块披露与性能的权衡，仍由调用者拥有披露权限。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。消费时的披露授权、功能有效性与安全回归是独立闸门。 |
| [Early-stopping for Transformer Model Training](https://arxiv.org/html/2510.16074v1) | 2025-10-21 | 低训练损失不说明阶段已稳定。以浅层 V 权重谱的阶段变化提出停止提示。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：谱探针为本小模型和预选矩阵经验，未变更长期停止规则。 |
| [EvolveR](https://arxiv.org/html/2510.16079v1) | 2025-10-21 | 存全轨迹会把任务特定细节长期带入运行。将轨迹抽象成可检索策略，同时把参数更新单独验收。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)。记忆写入类型、检索及真正会改策略的状态分别验收。 |
| [Facts in Stats](https://arxiv.org/html/2510.16096v1) | 2025-10-21 | 只数知识 token 会误判泛化来源。在同一合成流分离 A/B 分布与不同权重模块的瓶颈。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。数据分布和学习阶段、可消费信号与质量评价分开。 |
| [CiteGuard](https://arxiv.org/html/2510.17853v1) | 2025-10-22 | 检索匹配的文章不是已证实支持具体陈述。单列声明-证据对与替代引文的资格。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)。查询和索引是派生输入，其真实快照及原文支持需重验。 |
| [Shortcutting Pre-trained Flow Matching Diffusion Models](https://arxiv.org/html/2510.17858v1) | 2025-10-22 | 从头训练短步模型成本大。复用已训速度场对不同步长做一致性蒸馏，支付学生重新拟合。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样阶段、条件的输入资格及逐步修改要各自验收。 |
| [When Correct Is Not Safe](https://arxiv.org/html/2510.17862v1) | 2025-10-22 | 功能测试通过不构成安全批准。将功能判据和独立安全审查拆开。 3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。消费时的披露授权、功能有效性与安全回归是独立闸门。 |
| [Data Unlearning Beyond Uniform Forgetting](https://arxiv.org/html/2510.17917v1) | 2025-10-22 | 全去噪阶段一概更新会混入不相关细节。按去噪阶段和频段选择有限忘却目标并分账保真。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样阶段、条件的输入资格及逐步修改要各自验收。 |
| [CLAWS](https://arxiv.org/html/2510.17921v1) | 2025-10-22 | 以总置信度判断输出创新会混合典型、非典型正确与错解。比较不同 prompt 区域的 attention 作有限诊断。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：白盒分区评分和分类任务标签只形成有限诊断。 |
| [SpecAgent](https://arxiv.org/html/2510.17925v1) | 2025-10-22 | 在线跨文件检索需在小延迟预算完成。把候选建议生成移到索引期，同时固定发布给完成功能的仓库版本。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)。查询和索引是派生输入，其真实快照及原文支持需重验。 |
| [TensorRT-LLM v1.2.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc1) | 2025-10-22 | 候选版本显式选采样策略和 KV 复用命名空间，路由记录与 cache 释放需各自验收。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。执行计划、runtime 配置和 KV 复用独立，未证明新长期 owner。 |
| [CodeCRDT](https://arxiv.org/html/2510.18893v1) | 2025-10-23 | 共享文本可确定性收敛，但语义与行动权限仍未成立。把可观察编辑、最终归并和执行提交分别验收。 3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)。共享草稿收敛与行动唯一授权之间增加局部反例。 |
| [SLIM / Lost in the Maze](https://arxiv.org/html/2510.18939v1) | 2025-10-23 | 深入搜索会积累错误文本并耗尽 tool budget。将粗检索、按需网页消费和轨迹压缩分开。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)。原始材料、执行上下文及历史压缩各有独立身份，摘要不能还原全部证据。 |
| [Kueue v0.14.2](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.14.2) | 2025-10-23 | 新集群列表需重新调度旧工作，控制器的状态写入又必须对当前对象版本安全。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md)。区分拓扑申请、排队和实际资源落地，控制器状态由其 owner 更新。 |
| [vLLM 对 DeepSeek-OCR 的主线接入](https://github.com/vllm-project/vllm/pull/27361) | 2025-10-23 | 同模型的多图字段需要在合并时保持请求归属和 schema 语义。 重要修订，不重复评分。 | 深入完成 | 仅报告：指定模型的主线请求字段兼容版本差。 |
| [DAG-Math](https://arxiv.org/html/2510.19842v1) | 2025-10-24 | 终答 pass 不认证步骤合规则。用可核对的依赖 DAG 比较不同答案轨迹的逻辑贴合。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。评价主体、任务覆盖与验收信号分开，过程和结果分别测。 |
| [CourtGuard](https://arxiv.org/html/2510.19844v1) | 2025-10-24 | 单分类器的误拒与漏报须共享阈值和工作负载对比。局部多角色分类器展现两类错误的反向变化。 2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。消费时的披露授权、功能有效性与安全回归是独立闸门。 |
| [ReDiff](https://arxiv.org/html/2510.19871v1) | 2025-10-24 | 只恢复被 mask 的位置会让首轮错写继续污染并行解码。训练显式修订已填写位置并从校对后的自样本学习。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样阶段、条件的输入资格及逐步修改要各自验收。 |
| [Stream / Sparse Tracing](https://arxiv.org/html/2510.19875v1) | 2025-10-24 | 留所有注意力权重无法为长上下文做可读的因果切片。用层次 mask 保留候选路径并量度稀疏设置下输出与检索的变化。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：解释采样的近似掩码与输出局部对比，尚不足以替换通用推理设计。 |
| [Dixit as a Playground](https://arxiv.org/html/2510.19892v1) | 2025-10-24 | 静态模型排名不足以观测同一视觉线索在交互中的歧义。固定规则游戏提供双侧选择与实证分布。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。评价主体、任务覆盖与验收信号分开，过程和结果分别测。 |
| [Learning from Supervision with Semantic and Episodic Memory](https://arxiv.org/html/2510.19897v1) | 2025-10-24 | 只存标签会丢掉为什么应改判。把批内监督归纳成策略，把个案反馈另存到 episode。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)。记忆写入类型、检索及真正会改策略的状态分别验收。 |
| [DeepSpeed v0.18.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.1) | 2025-10-24 | 给 ZeRO-3 接入选择性更新状态，同时给异步 checkpoint 明确底层是否保留共享 storage。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md)。既有 checkpoint/存储及分片状态跨边界验证。DataStates 长期原理在 Ch35。 |
| [SGLang 0.5.4 PyPI](https://pypi.org/project/sglang/0.5.4/) | 2025-10-24 | 稳定工件的 P/D EAGLE 切换到 draft 所产状态，并将 PD-Multiplexing 的通信流归当前 green context。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md)。换后端或 P/D 时，先查真实状态、缓存与调度事件的生命周期。 |
| [FlashInfer 0.4.1 nightlies](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251025) | 2025-10-25 | 预填 plan 的最大 Q 长度应由相邻 row 指针差值确定，融合 heuristic 需要独立形状条件。 重要修订，不重复评分。 | 深入完成 | 仅报告：指定 preview 内核计划及性能分支，条件不可外推。 |
| [LongCat-Video 首次实现与权重](https://github.com/meituan-longcat/LongCat-Video/blob/c3b23fbb7b01ef41f30ee22a0ac1100e51160926/README.md) | 2025-10-25 | 同模型可复用当前片段作续写条件，保持低成本生成阶段和高分辨率细化阶段各自的输入身份。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样阶段、条件的输入资格及逐步修改要各自验收。 |

## 4. 证据与知识整合

同一快照可同时提供时间、机制或实验三种不同证据。图表中提及的局部效果从精确工件读取，本文未执行原项目验证。负样本及历史范围见 [原始记录](./_sources/PAPER_DELTA.md)。

### [Rethinking Toxicity Evaluation](https://arxiv.org/html/2510.15007v1)

[2025-10-20 New #12](https://web.archive.org/web/20251020073458id_/https://arxiv.org/list/cs/new#item12)。原文 §§3–5、Table 1–3。三组材料对同一样本保留复数类别，部分学习只看一个候选阳性与由校准集估计的类别先验。表 1 的旧评分与多标签评分会给出不同错漏。比较受标注一致性、类别分布和阈值影响。§4.1 的顺序关系依定义和条件，不能推出真实风险严格排序。只采用防御性评价，不收具体危险样本。

### [The Coverage Principle](https://arxiv.org/pdf/2510.15020v1)

[2025-10-20 统计主分组 New #7](https://web.archive.org/web/20251020060033id_/https://arxiv.org/list/stat/new#item7)，同日 [CS Cross #438](https://web.archive.org/web/20251020073458id_/https://arxiv.org/list/cs/new#item438)。v1 PDF pp.2、4–8，Def.1.1、Thm.4.1、Prop. D.6/D.7。对参考 prompt/回答抽样并量度 p_ref(y|x)/p_model(y|x)≥N 的尾质量，越低表示这种欠覆盖越少。MLE 的细尺度项有 1/log N，粗尺度涵盖数及 n、δ 项仍在。结论需 i.i.d./可实现性与覆盖目标的参考数据，BoN 还需有效验收。Fig.1 的图任务受控对照有 NLL 与 Pass@N 不同向。参考比不可直接观测，不能代签所有 SGD、GRPO 或语言任务。10-23 精确 v2 同家族见附证，不重计。

### [KServe v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1)

精确 rc0→rc1 共 29 patch。#4747 仅允许指定前缀的 labels/annotations，传到顶层和 Pod templates，测试断言应传播与不应传播，明确无队列资源功能测试。#4728 处理 LLMInferenceService 的 S3 CA 注入，#4702 多个 storageUri 是 InferenceService 范围，#4694 删除旧直接 PVC flag。LeaderWorkerSet 所有权见 Ch53，RC 没有部署或 SLO 证明。首 GH 10-19T19:00Z 即 10-20 BJT。

### [Attention to Non-Adopters](https://arxiv.org/html/2510.15951v1)

[2025-10-21 New #50](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item50)。原文 §§3–5、Table 1 收纳已有、欠代表和误对齐任务，并以实际案例表明日志采样偏置。面向美国非采纳者的有限 case studies 不代表全体用户，不能据此估人口因果或产品通过率。仅报告评价人群的局部发现。

### [ESCA](https://arxiv.org/html/2510.15963v1)

[2025-10-21 New #59](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item59)。原文 §3 SGClip 的视频-文本弱标注及 scene graph 三元组，§4 环境和 transfer 设置，§§5–7 指定环境中对比原图/文本与选择性 grounding。模型先提需检索的对象和关系，漏检、自动标注和新环境动作支持仍是边界。结果和负侧只归已测任务，对闭环可靠性不作保证。

### [Limits of Emergent Reasoning](https://arxiv.org/html/2510.15974v1)

[2025-10-21 New #70](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item70)。原文 §3.2 的同一 Hanoi 环境、盘数 ≤8、基线整体生成但 agent 逐步观察。Fig.3 工具版仍出现崩落，部分更早。§4.3 策略分布观察不证明思维内部原因，两协议交互长度与重复生成成本不同。本章已有任务、隐藏状态与环境预算分责。

### [Cog-Rethinker](https://arxiv.org/html/2510.15979v1)

[2025-10-21 New #75](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item75)。原文 §§4.1–4.3 先直接采样，再用分解和既有错解作后续条件，训练端消费新增输出。Table 1/2 对照包含其他训练与缓冲组件，不能把总收益归一个 prompt。仅属受测推理模型和数题，重采轨迹分布、完整生成预算和 held-out 泛化仍需验证。

### [AMiD](https://arxiv.org/html/2510.15982v1)

[2025-10-21 New #78](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item78)。原文 §§3.2–3.3 Prop.3.5 与 T1–3。助手由两个当下概率分布沿参数 α 的插值路径形成，权重在 p≥q 与 p<q 的作用有方向区别。与现成 DistiLLM 等对比受同 tokenizer、模型配对和超参影响，ROUGE 与固定任务不能代通用质量。仅报告该损失参数化及其局部实验。

### [Can GRPO Help LLMs Transcend Their Pretraining Origin?](https://arxiv.org/html/2510.15990v1)

[2025-10-21 New #84](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item84)。原文 §§3.1–3.2 在理想奖励与约束的优化分布中分析重加权，极低基准质量时可获增益有界。§§4–5 从头训的合成 Transformer 分开深度、长度、token 表示、组合 OOD。实测提升依轴和基础偏置，不能把定理泛化为有限网络参数更新绝无新正确序列，亦不搬到其他领域。

### [Grid-like Code Quantization](https://arxiv.org/html/2510.16039v1)

[2025-10-21 New #113](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item113)。原文 §4.1 的动作映射与匹配、§4.2 的逆问题和 rollout、T1–2 比较固定与可学习码，后者反而可能退。只采用通用计算/序列表示。Street View 等有限任务及 2D attractor 的离散动作不支持脑生物结论或连续世界充分重建。

### [Kelle](https://arxiv.org/html/2510.16040v1)

[2025-10-21 New #114](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item114)。精确 v1 §§4.1–4.2、5.1、8.3.2–3。Figs.8–10 将高低优先级与 MSB/LSB 放入四组刷新时限，相同平均 retention-failure 的对照仍可能质量不同。被选的一部分 token 只保留较小输入激活用以重算，超量重算进入计算瓶颈，16K 输入及短解码利润也变。§8 RTL/功耗模型与误差注入，不代表制造实机或任意 HBM。Ch54 的新增量为同一 KV 类型内部的优先级保护。

### [PrivacyPAD](https://arxiv.org/html/2510.16054v1)

[2025-10-21 New #125](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item125)。原文 §§3–4 的 chunk 路由、§5–6 的有限数据及比较、§8 受限。训练目标把字段暴露 proxy 和输出有效性分开，达到折中也没有形式隐私界。对受控文字和去标识语料的评估不能许可真实敏感字段，模型选项不代外发授权。

### [Early-stopping for Transformer Model Training](https://arxiv.org/html/2510.16074v1)

[2025-10-21 New #141](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item141)。原文 §3.1 表 1 与 §§3.2–3.6 对诸小 encoder-decoder 的谱拟合及临界量校准；选择浅层 value 矩阵先在本实验中观察相关性，局部重尾阶段不证明达到固定下游质量。验证省掉的声明不迁为大模型 pretraining gate。仅报告这一探针与测量边界。

### [EvolveR](https://arxiv.org/html/2510.16079v1)

[2025-10-21 New #146](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item146)。原文 §§3.2–3.3 分开抽象策略的 offline distillation、在线检索与 GRPO 参数更新，T3 使用同一 policy 去经验检索的退化支持局部读路径。本次仅判断有界 QA 学习，跨域泛化、外部写权限和不回归仍分别验证。

### [Facts in Stats](https://arxiv.org/html/2510.16096v1)

[2025-10-21 New #158](https://web.archive.org/web/20251021081050id_/https://arxiv.org/list/cs/new#item158)。原文 §§3–4 的双流数据、OOD 测试及最后层 probe/替换模块对照，正文 §5 明确合成。统计结构、事实 association 和位置学习并不同步；重训 unembedding 未普遍救回原前层训练不足。保小网络、固定流与控制，不外推真实语料训练律。

### [CiteGuard](https://arxiv.org/html/2510.17853v1)

[2025-10-22 New #18](https://web.archive.org/web/20251022073140id_/https://arxiv.org/list/cs/new#item18)。原文 §§2–4、T2–3。使用受限检索资料后再针对给定声明核对，论文推荐与 citation attribution 独立评价。检索覆盖、原文本充分性和 proposed citation 的 agree 均有限，不能使引用无幻觉；只采用通用引用可追溯机制。10-27 Replacement 交 W44。

### [Shortcutting Pre-trained Flow Matching Diffusion Models](https://arxiv.org/html/2510.17858v1)

[2025-10-22 New #22](https://web.archive.org/web/20251022073140id_/https://arxiv.org/list/cs/new#item22)。原文 §4 的两个训练连接和 Algorithm 1/2，T1、Appendix D 的 restart/训练费用反侧。Flux/SD3.5 作者对照中少步采样只支持相同测试规模的推理取舍，过频重置会降低晚期效果，训练与部署硬件成本不能省略。已有生成章节拥有短步近似。

### [When Correct Is Not Safe](https://arxiv.org/html/2510.17862v1)

[2025-10-22 New #26](https://web.archive.org/web/20251022073140id_/https://arxiv.org/list/cs/new#item26)。仅采用摘要、§3 防御性结论与总计层对照。受控代码任务中功能测试与安全结果可分岔，结果受任务/模型/独立检查器影响。抽样量和有限项目不保证任意提交的安全。无攻击过程、构造或复现证据进入本报告。

### [Data Unlearning Beyond Uniform Forgetting](https://arxiv.org/html/2510.17917v1)

[2025-10-22 New #67](https://web.archive.org/web/20251022073140id_/https://arxiv.org/list/cs/new#item67)。精确 §§3.1–3.2 与 T1–2。不同扩散时间和频率分量在删除数据与保留视觉质量间作用不同，论文在给定图像与 text-to-image 模型比较。测得更弱重建/检索或保真变化不等于完全删除记忆，更不作为隐私证明。

### [CLAWS](https://arxiv.org/html/2510.17921v1)

[2025-10-22 New #70](https://web.archive.org/web/20251022073140id_/https://arxiv.org/list/cs/new#item70)。精确 §§3–4、T2–3 及限制。受控数题使用解答/参考模板和白盒分区注意力，结果依赖标签构成，原类别不平衡需另报告。只保有用的有限评价读数，不将 attention classifier 迁为内部推理忠实性或创造力定义。

### [SpecAgent](https://arxiv.org/html/2510.17925v1)

[2025-10-22 New #74](https://web.archive.org/web/20251022073140id_/https://arxiv.org/list/cs/new#item74)。原文 §§3.3、4.1、5.1–5.2、6.2–6.3/8。索引期异步预测将来可能的编辑与所需上下文，在线取候选并补当前 prefix。未来快照泄漏的反例要求 baseline 看同一可见工作树；合成跨文件 benchmark、cache miss、陈旧重建和全部离线算力仍计。原 owner 已讲索引与执行材料的版本和 budget，保特定可预取证据。

### [TensorRT-LLM v1.2.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc1)

精确 rc0.post1→rc1 163 patch。#8132 修改 greedy、temperature、top-k、top-p 选择，迁移需固定原 sampling config/wrappers。#8317 将 cache_salt 送入请求，限定同盐的复用资格，服务层仍需可信绑定流程。#8207 清理已取消请求 ID，同时保持 finish 原因与 KV 清理路径，attention DP 仍有 TODO。#7869/#8210 分别实现 HTTP disagg 集群管理和可选 etcd storage/TTL/watch。#7922 滑窗 cache 复用保范围外块 detach 与测试。PyPI 02:19Z 与 GH 06:56Z 同日。各后端、默认、服务回收与可用性没有实机验证。

### [CodeCRDT](https://arxiv.org/html/2510.18893v1)

[2025-10-23 New #9](https://web.archive.org/web/20251023073821id_/https://arxiv.org/list/cs/new#item9)。精确 §§3.2、3.5、4.3、6.2–6.4 和 Appendix A。Y.Text 保存字符级合并，Y.Map 终态只有一个 label。固定 50ms 等待后各副本验自己的临时 winner，不能由最终一致性证明并发行动启动的唯一性。60/600 手查的语义冲突样本与零字符合并失败必须分开。端到端墙钟从最快改善 21.1% 到最慢变差 39.4%，25% 较高性能类别有其他代码质量反退。原型局部结果不足以批准生产并发。

### [SLIM / Lost in the Maze](https://arxiv.org/html/2510.18939v1)

[2025-10-23 New #34](https://web.archive.org/web/20251023073821id_/https://arxiv.org/list/cs/new#item34)。原文 §§3–5、Table 3 与 §6 轨迹分类。先读轻量搜索结果决定是否完整浏览，再定期摘要。BrowseComp/HLE、各模型/不同在线预算的结果有局部收益而不同步；摘要和终止仍会遗失反证，不能只比较工具调用次数或套用开放系统成功率。

### [Kueue v0.14.2](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.14.2)

官方 v0.14.1→v0.14.2 元数据及精确 #7349/#7279/#7263。前者触发已存在 Workload 重评，strict merge patch 以 ResourceVersion 作为比较条件避免吞掉其它控制器的条件更新，另有限制两 PodSets 且同 topology 请求的验证。实质是定点修复和验证，不能推工作全生命周期原子化、跨调度器所有权或公平。Custom Job activation 是可选接口。KServe 的 label 转发是上游接线角色。

### [vLLM 对 DeepSeek-OCR 的主线接入](https://github.com/vllm-project/vllm/pull/27361)

10-20 权重／10-21 arXiv 已在 [10-22 Daily](../../10/22/README.md#4-证据与知识整合) 区分。精确主线 #27247 增加 consumer，随后 #27361 修复多图字段与 tensor schema 合并，10-23 作者 README 指向 upstream。当前窗 release/PyPI 无 v0.11.1 的正式包，不能将 main merge 当当日稳定版本。仅报告模型兼容性、未复现实机或质量。

### [DAG-Math](https://arxiv.org/html/2510.19842v1)

[2025-10-24 New #7](https://web.archive.org/web/20251024080124id_/https://arxiv.org/list/cs/new#item7)。精确 v1 §§2–5、Fig.4 和 T1。任务 DAG 由候选步骤和规则组织，logical closeness 比较输出轨迹及经格式化后可评分的依赖。最终答案相近时图路径指标不同，说明测量对象不同。DAG coverage、gold 整理及模型生成图有遗漏，有合法替代解而未建边仍会受罚，不证明内部推理忠实。

### [CourtGuard](https://arxiv.org/html/2510.19844v1)

[2025-10-24 New #8](https://web.archive.org/web/20251024080124id_/https://arxiv.org/list/cs/new#item8)。精确 §§3–5, T1–3。小规模离线防御分类，CourtGuard 假阳性低但主要整体检测指标更差。训练/测试分布、同源判分和多轮增加开销。不采用任何具体攻击样本、payload 或执行细节，且无生产可用性保证。

### [ReDiff](https://arxiv.org/html/2510.19871v1)

[2025-10-24 New #20](https://web.archive.org/web/20251024080124id_/https://arxiv.org/list/cs/new#item20)。精确 §§3.2–3.4、Fig.2 和 §4.3。先对合成错误训练，再在模型实际错草稿上学习限定 expert correction。推断保可重开位置，引入 teacher 和额外步。视觉-语言任务与训练污染分布决定外推边界，不能声称任意上下文无错。

### [Stream / Sparse Tracing](https://arxiv.org/html/2510.19875v1)

[2025-10-24 New #23](https://web.archive.org/web/20251024080124id_/https://arxiv.org/list/cs/new#item23)。精确 §3 mask 层次选择、§4.1–4.2 Fig.4–6、§6。报告 O(T log T) 的搜索和 O(T) 存储在作者保留参数下，不等完整 dense baseline 的代价完全消失。只在设定预算与所选测试维持局部 next-token 或 retrieval behavior，Fig.5 在较高裁剪下后段 needle 失效，且 §6 未计 MLP／残差、不作路径因果承诺。

### [Dixit as a Playground](https://arxiv.org/html/2510.19892v1)

[2025-10-24 New #32](https://web.archive.org/web/20251024080124id_/https://arxiv.org/list/cs/new#item32)。精确 §§3–5、T1–3、§7。五个模型的同环境排名关联及少量作者真人对局属于指定 deck、对手和评分。小样本完美相关不能代外部统计，任务规则和玩家策略决定可比性。

### [Learning from Supervision with Semantic and Episodic Memory](https://arxiv.org/html/2510.19897v1)

[2025-10-24 New #37](https://web.archive.org/web/20251024080124id_/https://arxiv.org/list/cs/new#item37)。精确 §3.1–3.3、§4.2–4.6、T1/T2；部分同模型/同样本对只用标签检索有改进，模型对事实与偏好提示反应不同，suggestibility 不等真泛化。课题分类与共享存储无权自动部署长期 memory。

### [DeepSpeed v0.18.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.1)

精确 0.18.0→0.18.1 为 12 patch。#7516 在 Stage3 落地选择性 AdamW，GPU 和 offload 支路保不同搬运、分桶和状态更新。#7166 的 DataStates optional engine commit 等待持久化，preserves_storage_sharing 返回 false 才可跳过原 torch save 的 clone。缺插件回退 torch.save。#7639 将高于 INT_MAX 的索引容量问题定到实现，未用规模推性能。原论文和相邻 0.18.0 的 W41 证据各有边界，现 owner 已覆盖异步资源与检查点语义。

### [SGLang 0.5.4 PyPI](https://pypi.org/project/sglang/0.5.4/)

同族 [W42](../2025-W42/README.md) 的 post3 已有 #10912 hybrid state。0.5.3.post3→0.5.4 对照 193 patch，两 wheel 各选六文件与各标签字节一致。#10801 旧非 EAGLE3 路径取 target logits hidden，新的 EAGLE+spec_info 路径取 draft spec states 并传 top-k 索引/概率，缺信息空。#11594 greenctx 选择当前 stream，#11540 workspace 生命周期是独立配置。仅静态实现，未保证接受率、异构 TP、任意 backend。10-26 GH 是 W44 同包后证。

### [FlashInfer 0.4.1 nightlies](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251025)

10-18→10-25 23 个实际补丁，#1930 计算 max(diff(qo_indptr_host))，修复参数语义。#1972 按 token、hidden、dtype、world size 估规模选 fusion，作者阈值经验性。#1876 是 cutlass MoE bias dtype，另有后端/工具链改动。本窗末 nightly 与七个快照证明实现区间，不重计 W42 稳定 0.4.1，不当 0.5.0 GA，更无一次生产效果。

### [LongCat-Video 首次实现与权重](https://github.com/meituan-longcat/LongCat-Video/blob/c3b23fbb7b01ef41f30ee22a0ac1100e51160926/README.md)

10-25 作者 c3b23fb 的 README、run_demo_long_video.py 与 pipeline 固定实现。低清 480p/15fps 按段以先前输出作条件，拼接时丢掉重叠条件帧。再对齐粗段与已细化条件帧、启用独立 refinement LoRA 和 BSA 做高分辨率 30fps 细化。源码允许仅空间细化与时空一起细化，且显式补齐 VAE/BSA 粒度。作者 10-24Z 的首批权重上传均是北京时间 10-25，同日 PDF 指针绑定精确 commit。后续 arXiv 的 §3.2/3.4/T2 另归 W44，不能补写初次 PDF 的样本或性能。没有验长序列色漂、生成世界状态、控制稳定性或硬件净速。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。需要对应原件时才定点重开。

- 所有原 Daily 的一般性来源缺口、伦理安全和中心理论争议沿原 §5，具名已恢复的 41 个身份保持新日证；非同一个 OpenReview 正文、日级机构历史页或评测互证的未得仍按相应日保留。用户指定腾讯混元及指定 OpenReview 入口不继续处理。
- [周级机构](./_sources/WEEKLY_ORG.md) 的 Ai2 Papers、BFL Blog、PI、Reflection 正式历史段各需其本窗有日期的原始目录或具名研究。当前原件只支持已明确出现的事项，未用别的目录背书。“公开”或局部实验都不批准性能、授权或生产可靠性。
- LongCat 10-25 精确代码及作者公告已足以支持本次运行链。早 PDF 若无全部可读字节，只作为发布角色，未采用其中表格和实验，无需以 v1 arXiv 倒推。只在 W44 对照论文修订需要判断数字或方法原版本时恢复对应固定 PDF 页。
窗外交接 W44。10-26 SGLang 0.5.4 GitHub 与本周已验 wheel 同家族后证，10-27 post1 只审实际差分。Tinker 与 Prime Open-Source Environments 10-27；10-27 LongCat 作者 PDF 修订、CiteGuard Replacement 以及 10-28 arXiv LongCat 技术报告按同族定点比较。10-28 World Labs SplatTransform、Dynamo 0.6.0 和 10-29 Ray 2.51 各以官方正文首日核；MiniMax M2 的 10-27 官方博客沿 10-26 Daily 交后窗。

## 6. 复核

复核者：`/root`，独立于正文与 Books 作者 `/root/weekly_projects`。
结论：通过

Ch54、Ch82 均完成独立 PRE 与实际 POST。复核对精确 v1、前后邻文和单段范围读取。索引对象分别为 a9db98d3bbf476a0d082ae65ba53090ae77e9291 与 8f0d6fd14aa935046549e619ec7e282ecd234820。


核七份 Daily 实际自然日与 350 个复用记录、41 个具名恢复，以及机构与版本边界。复核 36 个候选的精确源、证据范围和 Books 处置。独立复读 The Coverage Principle 的定义、采样假设与受控比较，补原统计主分组 New #7，CS 旁列只作交叉证据。Kelle 仍限纸本的位段保护和模拟，CodeCRDT 保留短等待后消息暂不可见的反例；两处实际书稿已读回。LongCat 由绑定作者快照的代码、README 和权重支持初始机制，后日 PDF 的量化实验未倒填。按日期、重复、理论边界、范围及防守性证据抽检排除项和修订，包括 ReDiFF、法院评价、DeepSeek-OCR、MiniMax M2 和后窗的 CiteGuard。V3、相对链接和工作区／索引差异检查通过。
