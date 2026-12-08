# Weekly Research — 2024-W38

**规范：** V3
**窗口：** 2024-09-15 ～ 2024-09-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:11:12+08:00

## 1. 结论

三个作者审阅家族：SGLang post 的后端选择和量化加载适配、Ray placement group 的持久预备状态、NCCL 不提交通信的成本估计。SGLang 09-19 两个正式对象是独立事件时钟，不用它们重报早已公开的 0.3 机制。仅报告或沿用实际 owner，未写书。

## 2. 来源覆盖

[09-16 至 09-22 七份 Daily](../_sources/DAILY_REUSE.md#2024-w38)的实际前日窗口连续覆盖 09-15 至 09-21，7/7 完成及同日独立 §6 已查；[具名触发](../_sources/DAILY_TRIGGERS.md)和外部缺口沿用原记录。周频复用[机构](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[正式 A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[正式 B](../_sources/RELEASES_B.md#全年-github-release-时钟索引)、[PyPI](../_sources/PYPI.md#2024-w38)。只针对窗口条目核确版；不重扫日报。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 2/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-ANTHROPIC | 2/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-GOOGLE-AI | 0/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-META-AI | 0/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-QWEN | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-DEEPSEEK | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-MOONSHOT | 2/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-TENCENT-HUNYUAN | 七日暂停，不访问 | 受阻 | 仅明确用户授权 |
| SRC-ZAI | 0/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-BYTEDANCE-SEED | 0/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-BAIDU-ERNIE | 0/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-MINIMAX | 0/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-ARXIV | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-XIAOMI-MIMO | 指定公开研究线晚于本窗 | 不适用 | 限该项目 |
| SRC-MISTRAL | 官方 Pixtral 09-17 原件与当日服务已由 [09-18 Daily](../../09/18/README.md#4-证据与知识整合)履责 | 已检查 | 不重列同家族较早权重，也不撤销原归属 |
| SRC-AI2 | Research 页到 2023 年底及 Papers 主题截面 | 已检查 | 年度归档／索引不替确日 |
| SRC-BLACK-FOREST-LABS | 具名官网 08-01 与 10-02 夹界；本周无明示的同线新发布 | 已检查 | 只限可见机构目录 |
| SRC-PHYSICAL-INTELLIGENCE | 可见 Research 最早 10-31 | 受阻 | 同期官方目录或当周具名原件 |
| SRC-WORLD-LABS | 最早可见机构技术原型 12-02 | 受阻 | 更早同期机构原件 |
| SRC-SSI | 官网使命和 09-04 条目，未取早期技术档 | 受阻 | 具名同窗技术原件，限安全范围 |
| SRC-REFLECTION-AI | 可见 Blog 最早到 2025-08-09 | 受阻 | 同期官方档 |
| SRC-AMI-LABS | 官方公开启动 2026-03-10 | 不适用 | 限此项目 |
| SRC-THINKING-MACHINES | Connectionism 与 News 最早为 2025 | 受阻 | 同窗官方公开材料 |
| SRC-PRIME-INTELLECT | 07-11 与 10-11 两具名官博夹界 | 已检查 | 不代更晚实验 |
| SRC-SAKANA-AI | 官博 08 月至 12 月切片，08-02 具名内容已在前窗 | 已检查 | 不打开范围外技术 |
| SRC-RECURSIVE | 正式公开线始于 2026 | 不适用 | 不以前身替代 |
| SRC-MIND-LAB | 该研究线原始介绍为 2025-12-01 | 不适用 | 不查母机构历史 |
| SRC-SAND-AI | 官方 Research 可见始于 2025-04-21 | 受阻 | 同期可定日官方研究原件 |
| SRC-EVERMIND | 博客可见最早到 2025-11-18 | 受阻 | 同机构同期研究原件 |
| SRC-METR | 已查目录 02-29 前后夹界及后续 2024 普通评估原件 | 已检查 | 只采普通评估；范围外材料不打开 |
| SRC-PYTORCH | A 本窗无正式对象、PyPI 无本周首件 | 已检查 | 限实际目录和分发 |
| SRC-MEGATRON-LM | A 本窗无正式对象、PyPI 无本周首件 | 已检查 | 限实际目录和分发 |
| SRC-DEEPSPEED | A 本窗无正式对象、PyPI 无本周首件 | 已检查 | 限实际目录和分发 |
| SRC-VERL | A 触底 11-01 RC，PyPI 无本周首件 | 已检查 | 不代更早研发 |
| SRC-VLLM | A 本窗无正式对象、PyPI 无本周首件 | 已检查 | 不代主线 |
| SRC-SGLANG | A 09-19 两个旧 series tag 转正式对象；PyPI 本窗 0.3.1 与三个 post | 已检查 | 不能把正式对象日期当全部功能首次可用 |
| SRC-TRITON-LANGUAGE | A 历史正式目录不及 2024，所查 PyPI 无本周首件 | 受阻 | 仍待同期正式对象 |
| SRC-FLASHINFER | B 正式索引无本窗新对象 | 已检查 | 不倒填此前 append 或后版 planning |
| SRC-NCCL | 09-16 厂商技术稿，2.22.3-1 tag 确认模拟接口，旧正式对象 404 | 受阻 | 同期正式 Release 时钟未获，不影响公告及确版 |
| SRC-HF-TRANSFORMERS | B 本窗无正式对象，PyPI 无首件 | 已检查 | 限正式对象和已查包 |
| SRC-KSERVE | B 检查正式分页无本窗正式对象 | 已检查 | 不推主线调查完 |
| SRC-RAY | B 09-18 正式 2.36.0，PyPI 09-17 | 已检查 | 两时钟接近但分日，不以发布时间倒推全部补丁 |
| SRC-MCP | 本周早于官方可证公开协议与 SDK | 不适用 | 限指定公开线 |
| SRC-OPENREVIEW | [09-22 Daily](../../09/22/README.md#2-来源覆盖)具名受阻，前两次未触发记录沿原账 | 受阻 | 只接原报告指定的可访问原件，不重试 |
| 表外：[LMSYS](https://lmsys.org/blog/2024-09-04-sglang-v0-3/) | SGLang 0.3 旧公告定日 09-04，只为区分 09-19 Release | 已检查 | 不重抓旧周 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.3.1.post1](https://pypi.org/project/sglang/0.3.1.post1/#files) | 2024-09-17 | 按运行平台分流 attention 与 sampling，在同家族内另核量化装载修订；2+2+2=6 | 标准完成 | 仅报告：Ch51 执行后端适配、Ch49 类型支持不变 |
| [Ray 2.36.0](https://github.com/ray-project/ray/releases/tag/ray-2.36.0) | 2024-09-18 | 将 placement group 在提交前的节点／bundle 关系持久化供恢复继续；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) 的候选资源、保留与实际绑定 |
| [NCCL 2.22 技术公告](https://developer.nvidia.com/blog/?p=87077) | 2024-09-16 | 成本估计与通信提交分离，延迟建连与估算是不同开关；2+2+2=6 | 深入完成 | 仅报告：Ch36 既有通信耗时模型及真实重叠校准，API 单次最后操作的限制只按确版记录 |

## 4. 证据与知识整合

### [SGLang 0.3.1.post1](https://pypi.org/project/sglang/0.3.1.post1/#files)

[工件对照](_sources/SGLANG_WHEELS.md)直接解四个官方 wheel，没有安装或 import。与 09-15 的 0.3.1 相比，09-17 post1 的 server args 用 PyTorch HIP 构建标志选 Triton attention 和 PyTorch sampling，并避免在相应分支导入 FlashInfer；只意味着这两处有具体替代，不宣布所有组件有 ROCm backend。确版另在 fused MoE 的 FP8 加载中区分 ROCm 的 e4m3fnuz 及既有 e4m3fn，保存权重和配套尺度的处理路径；不能从 dtype 名或静态代码推出跨架构等价、模型质量或速度。

09-19 post2 从显式 `enable_mla` 改为适用 MLA 架构且未 `disable_mla` 时选 Triton；关闭或非 MLA 模型不从这个分支强制选后端，不将 W32 已有物理 latent 布局当本周发明。prefill add 把本轮可用量与含已运行请求预测输出的总预算分开，也以请求池容量给 graph capture batch 设上界；这不是更大的容量承诺或未来输出 oracle。新 HTTP 单静态批脚本不是旧底层 batch 脚本或动态到达的 serving benchmark，不将三种分母混用。09-21 post3 把 linear 和量化判别放入 SGLang 局部实现并保部分 vLLM 量化器依赖；例如启用 v2 loader 要按 quant-method class allowlist，Marlin shard offset/size 有额外映射，不因此支持所有参数组合。三次 post 不另加家族。

09-19 两项 A 正式对象为 v0.2.13 `10:08:50Z`、v0.3.0 `10:09:00Z`。后者正文直接回链 [09-04 作者公告](https://lmsys.org/blog/2024-09-04-sglang-v0-3/)；前者的 MLA、窗口注意力和 chunked prefill 不能由 GitHub 同日正式发布推出早先版本无实现。[#1013](https://github.com/sgl-project/sglang/pull/1013.diff)和[确版 worker](https://github.com/sgl-project/sglang/blob/v0.3.0/python/sglang/srt/managers/tp_worker.py#L488-L508)把混合 mode 另设 gate，不能把普通 chunked prefill 默认开读成 prefill/decode 必然混批。这些是同家族定点复用／时钟差，不另评分。

### [Ray 2.36.0](https://github.com/ray-project/ray/releases/tag/ray-2.36.0)

正式 UTC `09-17T18:30:24Z` 是北京 09-18；包首件 UTC `09-16T19:58:14.595488Z` 是北京 09-17，两者分记。[#46858](https://github.com/ray-project/ray/pull/46858.diff)在预备所有 bundle 后把 PREPARED 和分配关系持久写到 GCS，成功后才推进 commit。恢复时对 PREPARED 保留其分配关系、把 bundle 交给继续 commit 的路径，而把已经创建组按已提交的关系重新登记；删除分支仍可归还，不由中间状态证明所有租约已可执行、更没有保证 GCS 与节点故障组合下任意恢复活性。和 [W26 取消待处理 lease 后再归还](../2024-W26/README.md#4-证据与知识整合)是不同边界，不为同一修复重记。Ch63 已区分控制面可见计划、资源保留、实际交付与撤销；确版恢复路径留历史报告。

同版 [#47002](https://github.com/ray-project/ray/pull/47002.diff)将 worker 上的 proxy readiness 与它是否曾收到至少一个运行副本集合关联；head 有 cold start 例外，已填过的状态不能读作本时刻所有部署有空闲副本。只保两类 readiness 的职责，不能以健康端点排除各路由的失败或确保到达副本。实现未运行。

同版 [#47393](https://github.com/ray-project/ray/pull/47393.diff)只移除由进度条刷新阈值触发的固定派发 break，在循环内按该间隔刷新；每次派发后仍更新资源量并重新选可执行算子，选不到就退出本轮。不是移除资源限额、反压或增长上限，不推公平性或净吞吐。Ch27 的数据流水线控制与消费边界不改。

### [NCCL 2.22 技术公告](https://developer.nvidia.com/blog/?p=87077)

09-16 是 NVIDIA 技术文章官签，先期 [CUDA 12 的 2.22.3 PyPI 分发](https://pypi.org/pypi/nvidia-nccl-cu12/2.22.3/json)UTC `2024-06-19T03:24:33.785882Z` 已为北京 06-19，不重报为当周制品。[旧版说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2223/release-notes/rel_2-22-3.html)区分延迟建连、初始化与成本估计。[确版 group.cc](https://github.com/NVIDIA/nccl/blob/v2.22.3-1/src/group.cc#L389-L457)模拟分支仍经任务准备，但跳过正常 `doLaunches`，单独输出估计对象；不当作传输测试或完全不做 host 侧工作。官文明确此版只报组内最后操作估计，两种 collective 串组得到的不是时间之和，也不是重叠后的完工时钟。真实建连另在首次需要相关算法时触发；可减省不会用到的连接及 buffer，同时把一部分成本移到首次使用。原文 Ring/特定 DGX-H100 的内存对照不作任意机型或训练速度保证。Ch36 已分清 communication model、实际 contention 和全步 profile，本项只报告历史 API，不另写。

**代表排除：** [09-18 Daily](../../09/18/README.md#4-证据与知识整合)已分开 Pixtral 早期工件与 09-17 服务／作者证据，不能在周报重新列模型；[09-20 Daily](../../09/20/README.md#4-证据与知识整合)已处理 Qwen2-VL 72B 工件，不能将预置当公开或随本周再打分。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** NCCL/Triton 旧正式 Release 对象、机构档与触发原件停点见 §2，只接受原版本、同期、可定日的合法原件定点重开；暂停混元仅随明确授权。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 09-16～09-22 七份 Daily、09-22 OpenReview、Pixtral 和 Qwen 已验事件。对照 GitHub 与 PyPI：Ray 公开页晚于首包；NCCL 官文、六月制品和具名旧对象各一钟；SGLang 晚到两个正式对象不重报早出的实现。实读 Ray #46858/#47002/#47393，保恢复、首次副本可见与资源选择各自职责；重取 4 个 SGLang wheel 验 SHA，核 HIP 默认、MLA 正反 gate、两类 token 预算和 post3 Marlin allowlist。复核 NCCL 模拟不发正常 launch、当前版最后操作估值与首次建连成本；现有 Ch27/36/49/51/63 已覆盖，未改书。V3 校验通过；未运行历史环境。
