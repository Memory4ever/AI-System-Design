# Weekly Research — 2024-W01

**规范：** V3
**窗口：** 2023-12-31 ～ 2024-01-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:12:15+08:00

## 1. 结论

2024-01-07（周日）汇编。七份 Daily 的真实北京时间窗口连续覆盖本周，已按 §2–6、触发和具名独立回执复用；不重列已处理事件。跨日证据分别限定了训练的可行配置对照、推理后端接口的实际消费、以及修订后不可沿用的评价结论。

本轮新增 1 个通过独立准入校准的家族：vLLM v0.2.7。启动时按最小 worker KV 预算验证模型长度，与每轮张量的发送路径是两条独立约束。仅前者整合进 Ch50，独立写前／写后均通过；其余为历史实例或已有覆盖。周频公共切片已归并，有界覆盖与外部保留分别见 §2、§5。

## 2. 来源覆盖

[逐日窗口和回执矩阵](./_sources/FIRST_PASS.md#逐日窗口和回执)列出各 Daily 的 §2–6 和实际触发。[共用状态投影](../_sources/DAILY_REUSE.md#2024-w01)已与七份实际日稿对照。下表「已检查」只指所列切片。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 日稿四日 RSS／Research 切片；另三日原址/邻档见矩阵 | 受阻 | 01-02～04 Research 逐日原档，RSS 不代目录 |
| SRC-ANTHROPIC | 12-31 日稿实际可见；余日只见邻档或具名公告 | 受阻 | 01-01～06 同期 Research/News 切片 |
| SRC-GOOGLE-AI | 七日复用博客/精选，含 01-04 AutoRT 技术公告；普通目录快照 15 卡无逐条公开日期 | 受阻 | 普通 Publications 同期可定日目录；AutoRT 早稿单列 |
| SRC-META-AI | 七日报复用 FAIR 根/精选、部分 Publications 与 Blog 日期界 | 受阻 | 当期 FAIR 普通 Publications 分页及逐条公布日 |
| SRC-QWEN | 七日 Blog 分页与实际查询仓库 | 已检查 | 限可见列表和各日具名仓/分支 |
| SRC-DEEPSEEK | 日稿 01-01、01-03 的有界切片已查；其余五天复用仓库或报告身份检查 | 受阻 | 同期机构 Research 目录，仓库窗口不替机构发布 |
| SRC-MOONSHOT | 七日复用 Kimi 日志、早期页面和档案止点 | 受阻 | 早期同期技术目录或具名正文 |
| SRC-TENCENT-HUNYUAN | 七日均未访问，个别日稿标签不改变暂停事实 | 受阻 | 明确恢复授权前不重开，也不替查 |
| SRC-ZAI | 01-01 查到 ChatGLM3 #677 并排除；其余复用各日目录与主仓止点 | 受阻 | 余六日同期 Research 目录 |
| SRC-BYTEDANCE-SEED | 复用 2024 列表实际 47 项与声明 52 项差、博客止点，及 01-02 方舟具名发布 | 受阻 | 缺未返回实体和当期正文；不从数字补零 |
| SRC-BAIDU-ERNIE | 日级产品表/Paddle 仓范围；复用 01-04 千帆创建训练运行接口 | 受阻 | 同期技术博客/原稿；产品接口不反向补齐 |
| SRC-XIAOMI-MIMO | 七日报复用首个开源推理模型在 2025-04 的官方披露 | 不适用 | 只限 MiMo 项目身份 |
| SRC-MINIMAX | 七日复用中英文列表可见止点，中文分页最早到 2024-10-23 | 受阻 | 同期官方技术目录或可定日正文 |
| SRC-ARXIV | 复用五份同日 CS 榜至主题止点、两端旧榜对照与具名快照/登记字段；12 类不扩展成整学科队列 | 已检查 | 非例行公告、异宿主早稿与实质修订按各日日报 §5；未用 Catchup |
| SRC-MISTRAL | [公共机构原件](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)：News 旧切片含 12-11／02-26 夹界；发布说明读到底 01-11 | 已检查 | 所见目录无 W01 新增；不代所有权重/接口 |
| SRC-AI2 | 公共 Papers 2024 年页 1–10 及 topic 子查询；Research 81→90→99→108 至 2023-12-31；本窗无可采具名差额 | 已检查 | 卡片和收录年不证明逐日首公开；仅同稿可定日公告重开 |
| SRC-BLACK-FOREST-LABS | 公共 sitemap 追到 08-01 官版公开启动、首个公开模型套件 | 不适用 | 限该公开研究发布线，不推公司精确注册日 |
| SRC-PHYSICAL-INTELLIGENCE | Research 末项 10-31 π₀，读到年后相邻 | 受阻 | 缺 10-31 前机构档及 W01 具名同期公告 |
| SRC-WORLD-LABS | Research 最旧为 12-02，News 可见 09-20；05-16 是个人演讲 | 受阻 | 缺 W01 当期机构研究档，不从个人履历回推 |
| SRC-SSI | Updates 可见 09-04/2025-07-03；官网使命无日期化历史起点 | 受阻 | 缺同期启动页或技术目录 |
| SRC-REFLECTION-AI | Blog 可见 HTML 到 2025-08-09，News 卡在 2026 | 受阻 | 缺 2024 同期官方目录或版本；不由投资方旁证推 W01 未存在 |
| SRC-AMI-LABS | Updates 到官方 2026-03-10 launch | 不适用 | 仅该公开研究线，不代查前身 |
| SRC-THINKING-MACHINES | Connectionism 和 News 分别读底到 2025-09-10、10-01 | 受阻 | 缺当期可定日机构公开起点/目录，不据现档判不存在 |
| SRC-PRIME-INTELLECT | Blog 2024 最早可见 04-23，读到年后邻档 | 受阻 | W01 缺同期官档 |
| SRC-SAKANA-AI | Blog 实夹 2023-07-07 About 与 2024-01-16，含英日镜像去重 | 已检查 | 可见切片无 W01 主线稿；不重扫整个 GitHub 组织 |
| SRC-RECURSIVE | 公开站与早期官稿核 2026 才离开 stealth | 不适用 | 仅该公开发布线 |
| SRC-MIND-LAB | 现机构 Publications/Updates；首个公开介绍 2025-12-01 | 不适用 | 仅该公开研究线 |
| SRC-SAND-AI | Research 底部三卡均 2025-04-21；GitHub 巡检限两个具名项目 | 受阻 | 仅同期官方研究、确版发布或公开提交重开 |
| SRC-EVERMIND | Blogs 实见最早 2025-11-18 及近邻 | 受阻 | 缺同期 EverMind 可定日研究/发布，不把同名填入 |
| SRC-METR | Research 的普通评价切片夹 2023-07-31 与 2024-02-29 | 已检查 | 可见目录无 W01 具名主线差额；不采用风险题目 |
| SRC-PYTORCH | [公共 Release A](../_sources/RELEASES_A.md#1-月先行核查) p1 无 next，v2.1.2（12-15）／v2.2.0（01-31）夹界 | 已检查 | 限 Release 对象，非全 tag/普通 PR |
| SRC-MEGATRON-LM | p1 末页，core_v0.4.0（12-15）／core_v0.5.0（03-23）夹界 | 已检查 | 限公开 Release 切片，不代主支全历史 |
| SRC-DEEPSPEED | p1/2 实读；12-21 v0.12.6／01-20 v0.13.0 | 已检查 | W01 无该列表发行对象 |
| SRC-VERL | p1 到底为 11-01 v0.1rc | 已检查 | 无更早 Release 对象，不推仓库历史 |
| SRC-VLLM | p1/2 实读，12-18 v0.2.6／01-04 v0.2.7／01-31 v0.3.0；确版、PR 和 [PyPI](../_sources/PYPI.md#2024-w01) 见 §4 | 已检查 | 仅 W01 一件 Release 家族 |
| SRC-SGLANG | p1 触底于 01-18 v0.1.5；W01 公共包索引无分发 | 已检查 | 不推更早裸 tag/主线活动 |
| SRC-TRITON-LANGUAGE | p1 末项为 2025 v3.4.0；v2.1.0 ref 无可用发布时钟，v2.2.0 ref 未取到 | 受阻 | W01 无现成同窗官方发行对象；旧裸 tag 的同期事件时钟不能由无对象排除 |
| SRC-FLASHINFER | [公共 Release B](../_sources/RELEASES_B.md#1-月交接) p1–4 触底，v0.0.1 公告北京 02-01；旧 01-03 URL 重定向到 02-02 正文 | 受阻 | W01 的具名旧地址缺同期可读正文，不当 W01 事件 |
| SRC-NCCL | 公共 p1 到底最早对象为 2025；旧版 NVIDIA 档可定位 2.19.3，但精确 API 403 后停 | 受阻 | 只在同期厂商旧版公告、正式对象时钟或可定日分发原件到达后重开；vLLM 调用不代 NCCL 发行 |
| SRC-HF-TRANSFORMERS | p1–3 实读，12-19 v4.36.2／01-22 v4.37.0 夹界 | 已检查 | W01 无该列表发布对象 |
| SRC-KSERVE | p1 到底，12-25 v0.12.0-rc0／01-27 rc1 | 已检查 | W01 无该列表发行；不倒推 stable |
| SRC-RAY | p1/2 实读，12-21 ray-2.9.0／01-19 ray-2.9.1 | 已检查 | W01 无该列表发行；vLLM 依赖不触发 Ray 新发行 |
| SRC-MCP | 协议、Python/TS SDK 全部读到末页；最早所见 TS SDK 10-23 | 已检查 | 本窗无所查正式对象，不推更早普通软件 |
| SRC-OPENREVIEW | 复用实触发：01-01 SPLiCe，01-04 AutoRT 及已记的具名早稿，01-05 CALM；01-02 日稿另在 §5 锁定 DiffusionNAG、SAS-Det 同稿 | 受阻 | 只缺下列具体固定早稿、版本和可见性；不重试验证页或扩大为会议扫榜 |
| SRC-LLAMA-CPP | 复用 01-04～06 三段已验日级主线；上游仅作具名关联 | 已检查 | 静态合入，不代构建、设备运行和其余分支 |
| 表外：[MMDetection v3.3.0](https://github.com/open-mmlab/mmdetection/releases/tag/v3.3.0) | 复用 01-05 发行和旧实现比对 | 已检查 | 同窗制品不成为旧机制的独立候选 |
| 表外：[OpenChat](https://github.com/imoneoi/openchat#-news) | 复用 01-06 版本公告和 01-07 首权重仓事件的区分 | 已检查 | 仅实际版本事实，不推训练机制 |
| 表外：[Mixtral GGUF 制品固定树](https://huggingface.co/api/models/ikawrakow/mixtral-8x7b-quantized-gguf/tree/60c825d236aa33d6c221b56abea4eb31e114b02a) | 复用 01-06 提交与窗外讨论分离 | 受阻 | 未定公众可见性，不作当窗制品或性能证据 |
| 补检：[PyPI](https://pypi.org/) | [公共 W01 切片](../_sources/PYPI.md#2024-w01)14 项包索引仅命中 vllm 0.2.7 首件 | 已检查 | 仅分发，不代官方发行覆盖或机制 |

其余按需源未发现实际触发，不启动全站扫描。现有会议出版链接只在具名家族依据中复用，不当独立会议批次。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.2.7](https://github.com/vllm-project/vllm/releases/tag/v0.2.7) | 2024-01-04 | 按最小 worker KV 池拒绝不可兑现的配置最长序列；每步发送采用对象/张量分路但保留 Ray 派发；3+2+2=7 | 深入完成 | 整合：`INFER-VLLM` [Ch50 启动定容](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面)窄段独立 POST 通过；其余仅报告或已有覆盖 |

## 4. 证据与知识整合

### [vLLM v0.2.7](https://github.com/vllm-project/vllm/releases/tag/v0.2.7)

**启动拒绝与运行时准入不同。** [#2163 精确补丁](https://github.com/vllm-project/vllm/commit/8041b7305e93a8626d85cb23b3fcb995882867c1.patch)在已有的最少 worker 预算后加拒绝，不是发明该取最小的机制。[v0.2.7 worker L83–113](https://github.com/vllm-project/vllm/blob/v0.2.7/vllm/worker/worker.py#L83-L113)做假输入 profile，按目标利用率扣占用再折为整数 block；[引擎 L259–298](https://github.com/vllm-project/vllm/blob/v0.2.7/vllm/engine/llm_engine.py#L259-L298)在分配和暖机之前取各 worker 的最少 GPU block，拒绝无 GPU 块或 `max_model_len > block_size × num_gpu_blocks`；CPU swap 容量不加进这个阈值。等号不过这一拒绝条件，但仍要实际分配和暖机，不等于该长度实测可用，也不提供质量、并发、SLO 或 OOM 保证。

**搬的是每步输入，不是整个执行系统。** [#2221](https://github.com/vllm-project/vllm/pull/2221)将一个 GPU worker 移入 driver；[确版 worker L164–189](https://github.com/vllm-project/vllm/blob/v0.2.7/vllm/worker/worker.py#L164-L189)仍用 `broadcast_object_list` 发送序列组数及 KV 操作对象，[runner L348–419](https://github.com/vllm-project/vllm/blob/v0.2.7/vllm/worker/model_runner.py#L348-L419)先传形状/标量，再把 token、位置及可选表等以 tensor broadcast 发送；[引擎 L783–802](https://github.com/vllm-project/vllm/blob/v0.2.7/vllm/engine/llm_engine.py#L783-L802)仍 Ray RPC 派发、等待其余 worker，并本地调用 driver。不是移除 Ray，不是零序列化或异步重叠。作者的 LLaMA-70B/8×A100-40GB 结果分别为 ShareGPT 3.01→5.08 req/s、固定 batch 512 与输入/输出 1,031/317 时 2.48→3.48 req/s，设置不能互换；精度、实际并发、SLO、重复次数和完整延迟分布未披露，且 driver placement 与传输一起变化，不拆成单一因果，也不采用通用 70%。

**同版边界。** [#2318 精确补丁](https://github.com/vllm-project/vllm/commit/6ef00b03a2b6679d494530e9a98932c5a6cc8418.patch)改变具名 GPTQ/SqueezeLLM kernel 的 launch stream 并撤掉两种量化的强制 eager gate；[runner L190–197](https://github.com/vllm-project/vllm/blob/v0.2.7/vllm/worker/model_runner.py#L190-L197)仍检查 eager、可捕获 batch 和上下文上限。不另立家族，不推 AWQ、任意 kernel 或性能；release tracker 的 MoE TP 新实现被延期，与 release 中较早合入的 Mixtral TP 权重加载修复不是同一事项。

**Books 处置。** `INFER-GPU-MEMORY` [Ch54「从逻辑字节到准入边界」](../../../../books/part-05-inference-system/54-gpu-memory.md#从逻辑字节到准入边界)已有物理页、共时工作集和 reserve 预算；`INFER-VLLM` [Ch50 架构边界](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界)已有调度所有权与 worker 执行的分离，Ray/NCCL 仅报告。主协调独立 PRE 核准、作者写入后，非作者回读了确版原件、Ch50 实际新增及两侧，独立 POST 通过。仅采用本版启动拒绝条件，未改相邻新版定容段或他人 hunks。见 [PRE／POST 记录](./_sources/FIRST_PASS.md#books-pre-拟议)。

### 跨日机制小结（复用，不入 §3）

1. **训练重配置的单位不同，净收益都不能读成一个倍率。** [01-02 Unicron](../../01/03/README.md#unicron-v1)把健康作业受重配的停顿计入跨作业机会成本，保留只恢复受影响作业的选择；[01-05 BPipe 复核](../../01/06/README.md#bpipe-复核-v1)切换到同为 FA2 后，GPT-3 96B 的 52.0%→51.7% 仍是两个可行微批的比较，不是固定微批中迁移的纯效应。各自只沿 [Ch36 POST](../../01/_sources/daily-20240103/INDEPENDENT_BOOKS_POST.md) 与 [Ch38 POST](../../01/_sources/daily-20240106/INDEPENDENT_BOOKS_POST.md)复用；不把前者的故障切换当成后者的激活暂存。
2. **运行时接口必须找到实际消费者。** [01-04 llama.cpp #4754](../../01/05/README.md#llamacpp-4754)引入预编译资源构建/登记；[01-06 同项目](../../01/07/README.md#llamacppmetal-资源命名与消费修订)把构建输出和加载名称对齐，仅无路径才用源码后备；[同日 graph_compute 接入](../../01/07/README.md#llamacppgraph_compute-错误状态接入)则能报告 Metal 后端失败，但主推理调用未消费返回值。资源、错误状态和请求终态不能彼此代签；不续写运行成功，也不重报上游 PR。
3. **评价修订先撤掉失效的归因。** [01-01 DB-GPT v1](../../01/02/README.md#db-gpt-v1)与 [01-04 v2](../../01/05/README.md#db-gpt-v2)属同一家族的两个事件：后者更改后端、硬件与部分读数，不据此认定重跑或框架获得固定倍率；[同日窗早侧的 PixArt-α v3](../../01/02/README.md#pixart-α-v3)更正的是 FID、训练规模和排除口径。不拼接版间结果，不搬日。

## 5. 缺口与下一步

**本窗终态保留项，不用于正面证据、Books 或无遗漏断言。** [具名日级恢复表](./_sources/FIRST_PASS.md#具名外部保留与重开)逐件列所缺早稿、勘误或制品可见性。按 §2 各机构原日期目录或具名原件、FlashInfer 01-03 同期固定正文、Triton 可定日旧 tag 公告、NCCL 同版时期的厂商公告/Release 时钟分别定点重开；对已有限流按公共回执止点执行。混元依授权暂停。

窗外 [Mixtral #4800](https://github.com/ggml-org/llama.cpp/discussions/4800) 北京 01-07，不回推对象公开时间，不列入本周。

## 6. 复核

复核者：主协调者（非周报及 Ch50 新段作者）

结论：通过

实核七份 Daily 的窗口与 §6、44 条来源与触发记录及机构边界；复核唯一 vLLM v0.2.7 家族的两个主要技术差额和具名量化适用条件。确认 #2163 的启动保护，#2221 仍调用 Ray，且 ShareGPT 与固定 512/1,031/317 的两组吞吐不能合并；Ch50 的 [实际 POST](./_sources/FIRST_PASS.md#books-pre-拟议)通过，旧段与其他 hunks 保持。

分层查 PyTorch 窗外与 verl 无该窗正式发行、BFL 晚出、FlashInfer 旧址重定向、NCCL 旧档及 403、Mixtral GGUF 时间未定、MMDetection 同机制，以及 SPLiCe/CALM 具名早稿保留；不重审其余 Daily 全文，不把外部隔离当覆盖完成。首批及证据位置见[原记录](./_sources/FIRST_PASS.md#首批准入与代表排除)。V3 格式与一致性校验通过，不代替语义复核。
