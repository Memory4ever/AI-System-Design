# Weekly Research — 2024-W18

**规范：** V3
**窗口：** 2024-04-28 ～ 2024-05-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:14:04+08:00

## 1. 结论

2024-05-05（周日）汇编。七份实际 Daily 的窗口、V3 状态与独立签收逐份对齐。恢复后的 A 清单在本窗无正式 Release 对象；B 的两个具名对象逐件处置，保留 Ray Serve 的 handle 侧历史指标回收，所改是记录的生命周期，不是伸缩规则。FlashInfer 仅证实 FP8 helper 定义并有一处指令形状反侧，不入候选。Ch56 窄段已按独立 PRE 写入并由作者回读，独立 POST 和整周终验均通过；未执行设备或服务复现。

## 2. 来源覆盖

[日级原稿及回执](./_sources/FIRST_PASS.md#日级复用)与[公共切片](../_sources/DAILY_REUSE.md#2024-w18)对齐。日级来源只按已执行范围复用，不重抓；[A 源逐项目窗界](./_sources/FIRST_PASS.md#a-源恢复与本窗处置)使用恢复后的官方清单，不从邻版或包钟补官方发布。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 四日可核 RSS/研究切片，三日旧目录保留 | 受阻 | 限原档，不把后来回填的卡片当同期 |
| SRC-ANTHROPIC | 六日已有官方可用切片 | 受阻 | 单日旧档依 Daily §2 和 §5 |
| SRC-GOOGLE-AI | 三日目录和具名研究处理，四日缺旧日级范围 | 受阻 | 已暂停 OpenReview 身份不恢复 |
| SRC-META-AI | 两日有界切片，五日缺档，具名论文沿 Daily | 受阻 | FAIR 日级旧版 |
| SRC-QWEN | 七日官方可见博客及具名单元 | 已检查 | 限各日明示边界 |
| SRC-DEEPSEEK | 四日已查、三日缺技术目录；05-06 V2 窗外 | 受阻 | 只收可定日原稿或主仓发布 |
| SRC-MOONSHOT | 一日有界查，六日缺早期技术档；04-30 工具公告已有实际日级处置 | 受阻 | 具体接口正文明示更晚，不反推 |
| SRC-TENCENT-HUNYUAN | 保持暂停，未访问 | 受阻 | 只按用户恢复 |
| SRC-ZAI | 七日复用注册入口、已见具名项 | 受阻 | 历史 Research 日级 |
| SRC-BYTEDANCE-SEED | 日稿保留 API 页尾和论文／博客实体数量差 | 受阻 | 缺失实体或可定日原文 |
| SRC-BAIDU-ERNIE | 两日可证切片、五日旧档隔离 | 受阻 | 技术稿不由产品表代替 |
| SRC-XIAOMI-MIMO | 复用 MiMo 首次公开时点 2025-04 | 不适用 | 限该项目 |
| SRC-MINIMAX | 七日只复用可见近档和具名已证材料 | 受阻 | 同期日级技术目录 |
| SRC-ARXIV | 04-29～05-03 五份同期三栏原榜，04-28／05-04 两端旧榜和正控 | 已检查 | 非例行公告/未归日材料按各日停点，不用 Catchup |
| SRC-MISTRAL | [公共 News 与 Release Notes](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)有 04-17 及后续邻项 | 已检查 | 只限可见官方切片；04-17 不迁到本周 |
| SRC-AI2 | 同公共 Papers 2024 与 Research 81/90/99/108；04-15/17 是窗前记录 | 已检查 | 年级收录不是确切首公开，后续具名筛选只以原件 |
| SRC-BLACK-FOREST-LABS | 08-01 公开启动及首模型套件 | 不适用 | 只限该公开技术线 |
| SRC-PHYSICAL-INTELLIGENCE | 公开 Research 起见 10-31 π₀ | 受阻 | 更早同期机构档 |
| SRC-WORLD-LABS | 公共 Research 可追到 12-02，另有 09-20 News | 受阻 | 不倒推成员活动为本周公开 |
| SRC-SSI | Updates/使命页尚无本窗可定日研究 | 受阻 | 历史启动与研究档 |
| SRC-REFLECTION-AI | Blog/News 可见卡片不及本窗 | 受阻 | 2024 同期一方原件 |
| SRC-AMI-LABS | 2026-03-10 官版公开启动 | 不适用 | 不代查前身 |
| SRC-THINKING-MACHINES | Connectionism/News 均止于 2025 可见条目 | 受阻 | 本窗原件/公开起点未证 |
| SRC-PRIME-INTELLECT | 04-23→07-01 公开 Blog 真实夹窗 | 已检查 | 限可见发布线 |
| SRC-SAKANA-AI | 公共 Blog 英日重复与具名事件清单 | 已检查 | 暂缓的 AI for Science 只按范围排除，不开正文 |
| SRC-RECURSIVE | 2026 官版公开起点 | 不适用 | 只限该公开研究线 |
| SRC-MIND-LAB | 2025-12-01 Updates 对外介绍 | 不适用 | 限该公开研究线 |
| SRC-SAND-AI | Research 页到 2025-04-21 三卡；仓只限两具名发布 | 受阻 | 需要同期机构/工件原件 |
| SRC-EVERMIND | 公开 Blog 的可见卡片只达 2025-11 | 受阻 | 待同组织早期研究日期 |
| SRC-METR | 公开 Research 切片只消费普通评价，不读风险任务 | 已检查 | 暂无本窗可采用具名差额 |
| SRC-PYTORCH | 恢复的 A p1 读至末页：v2.3.0（04-25）→ v2.3.1（06-06），本窗 0 个正式对象 | 已检查 | v2.3.0 包日为 04-24，两种时钟均在窗外 |
| SRC-MEGATRON-LM | A p1 末页：core_v0.6.0（04-20）→ core_v0.7.0（06-06），本窗 0 个正式对象 | 已检查 | 限官方 Release 列表，不外推主线提交 |
| SRC-DEEPSPEED | A p1–2 读至末页：v0.14.2（04-24）→ v0.14.3（06-13），本窗 0 个正式对象 | 已检查 | 不把已有 0.14.2 包或其它渠道改归本窗 |
| SRC-VERL | 恢复的 A p1 读至末页，最早所示 v0.1rc 在 11-01，本窗 0 个正式对象 | 已检查 | 限该 Release 列表，不裁定早期开发 |
| SRC-VLLM | A p1–2 读至末页：[v0.4.1](https://github.com/vllm-project/vllm/releases/tag/v0.4.1)（04-24）→ [v0.4.2](https://github.com/vllm-project/vllm/releases/tag/v0.4.2)（05-05），本窗 0 个正式对象 | 已检查 | 05-05 是本周汇编日，不是来源窗的一部分 |
| SRC-SGLANG | A p1 读至末页：v0.1.13（03-11）→ v0.1.16（05-14），本窗 0 个正式对象 | 已检查 | 与公共包索引分别核，不推普通 tag 或提交 |
| SRC-TRITON-LANGUAGE | 恢复的 A p1 末页仍无 2024 正式 Release 对象；裸 tag 独立 | 受阻 | 仅以可定日的同期具名版本发布原件重开，不用 tag 目标 commit 日期 |
| SRC-FLASHINFER | [公用 B](../_sources/RELEASES_B.md) p1–4 末页；05-02 v0.0.4，确版 #179/#180 | 已检查 | 发布说明内的 05-01 标题不替 GitHub 正式时钟 |
| SRC-NCCL | B 原公开 API 正常恢复后，八个旧具名正式对象均为 404；厂商旧技术档仍可见 | 受阻 | 404 不等版本未发布，仅以具名同版同期公开时钟重开 |
| SRC-HF-TRANSFORMERS | B p1–3，4.40.1（04-24）／4.40.2（05-07） | 已检查 | 只限实际官方对象 |
| SRC-KSERVE | B p1，已核同一期间 RC 日期 | 已检查 | 05-07 RC 在窗外 |
| SRC-RAY | B p1/2，05-02 Ray 2.20.0，同日包时钟 | 已检查 | 选读 Serve #44877 与实际改动 |
| SRC-MCP | B 协议/两 SDK 末页，最早所见对象在 10 月 | 已检查 | 限正式对象 |
| SRC-TENSORRT-LLM | 04-28／04-29 两个具名日触发已核 | 已检查 | #1510 只是症状；教程非新机制 |
| SRC-LLAMA-CPP | 04-28 具名 #6955 原帖／回复 | 已检查 | 不重扫工单或复现 |
| SRC-MLSYS | 两个实际同族出版触发：Lancet、DiffusionPipe | 已检查 | 会议角色不重定 arXiv 日 |
| SRC-OPENREVIEW | 两处所列均未触发；已停止对象未访问 | 未触发 | 议程或会稿身份线索不授权重开 |
| 补检：[PyPI](https://pypi.org/) | [W18 公共包窗](../_sources/PYPI.md#2024-w18)只有 Ray 2.20.0 首件 | 已检查 | 分发日志非官方全覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ray 2.20.0](https://github.com/ray-project/ray/releases/tag/ray-2.20.0) | 2024-05-02 | handle 侧 autoscaling 指标存储按记录周期清过期副本 key／样本，改变状态驻留而非伸缩规则；2+2+2=6 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) 窄段独立 PRE、实际保存及作者回读完成，非作者实际 POST 通过 |

## 4. 证据与知识整合

### [Ray 2.20.0](https://github.com/ray-project/ray/releases/tag/ray-2.20.0)

[#44877](https://github.com/ray-project/ray/pull/44877.diff)限 release 指定的 `RAY_SERVE_COLLECT_AUTOSCALING_METRICS_ON_HANDLE` 分支。以前读窗口可 compact 已查询 key，却不能依赖退场副本继续有读者；新路径采样时主动按 `look_back_period_s` 扫历史 key。[确版 metrics_utils.py L139–166](https://github.com/ray-project/ray/blob/ray-2.20.0/python/ray/serve/_private/metrics_utils.py#L139-L166)删空 key 和最新点严格早于截止线的 key；剩余 key 用 `bisect_right` 截过期点，恰在截止线的样本也不保留，截成空的 key 可到下轮再删。副本退出运行列表不等于停止采样：仍有在途请求的副本可以留在计数表中，补丁的回归也保留了这类副本。记录周期和推送周期不同，不等 autoscaler 决策周期，不改伸缩规则，不给硬内存上限或 RSS 收益。回归源码已读，未运行。

### 代表排除：FlashInfer v0.0.4

确版 FP8 MMA 与行和 helper 只证实头文件定义，固定 tag 的有界检索未找到消费者。E5M2 行和字面 k16 不在同期 PTX 8.4 所列 FP8/F32 mma 语法内；这是静态反侧，不是编译失败复现。独立校准为 **2+1+1=4，不入候选、不进 Books**。不借旧 FP8 KV 或后来上线的 FP8 流程补证；只有取得确版合法消费路径或当期编译证据才定点复评分。[确版原件与停止点](./_sources/FIRST_PASS.md#首批校准与代表排除)。

### 跨日复用

1. [04-28 Candle](../../04/29/README.md#4-证据与知识整合)和[04-29 非对称 QAT](../../04/30/README.md#4-证据与知识整合)分别解释部署乘法的 dtype/转换费用、训练坐标与更新条件；均不从标称低 bit 给本周 FP8 指令的消费者或精度背书。
2. [04-30 Kangaroo](../../05/01/README.md#4-证据与知识整合)、[05-01 多 token 预测](../../05/02/README.md#4-证据与知识整合)与 [05-02 Clover](../../05/03/README.md#4-证据与知识整合)保留训练监督、草稿计算和目标验证三套边界，不把训练 head 或局部接受长度当服务正确性。
3. [05-03 DiffusionPipe](../../05/04/README.md#4-证据与知识整合)复用实写 Ch38 的依赖、重分微批与剩余同步；不把下轮提前准备等同同一步的异步提交。

## 5. 缺口与下一步

**本窗终态保留项：** 复用各 [Daily §5 和具名停点](./_sources/FIRST_PASS.md#日级复用)：取得同期索引或同身份确版时只重开受影响项。周频机构缺档只在取得所列同期研究档或带日一手稿后重开；Triton 仅缺可定日的同期具名裸 tag／发布原件；旧 NCCL 仅循 [B 的正常入口](../_sources/RELEASES_B.md#nccl-旧档与受阻)。混元及已停止的 OpenReview 身份不恢复。以上不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周和 Ch56 该段作者）

结论：通过

核对 04-29～05-05 七份日级通过回执、真实触发、A 无本窗对象及工程 B 两具名发行；FlashInfer 原定义/消费者缺口的排除不外推编译失败，Ray 同日正式对象和包不双计。独立读 2.20.0 router 的采样路径、metrics_utils 的 `prune` 与窗口查询，实际 POST 检查 Ch56 新段、前面的实例缩容和后面的慢时标决策及 Review notes。采样时回收不代伸缩策略或硬内存上限。与 05-05 发布的 vLLM 0.4.2 保持周窗边界，隔离条件见 §5。
