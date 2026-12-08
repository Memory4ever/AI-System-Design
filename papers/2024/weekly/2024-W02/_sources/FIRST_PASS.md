# 2024-W02 窗口核对与首批准入

本对话只负责 `2024-W02/` 作者稿。北京时间周窗为 **2024-01-07～01-13**，即 UTC `[2024-01-06T16:00:00Z, 2024-01-13T16:00:00Z)`；周日汇编日为 01-14（ISO 2024-W02），不是把 ISO 周一至周日当来源窗。待独立校准，不是周验收。未写 Books、索引、Learning State 或其他周。

## 七份日报的复用依据

逐个按磁盘路径、标题、实际单日窗口、完成状态和 §6 `结论：通过` 核对。以下是读取 §2～6 的具体复用途径及主张举例，不把日报行数当周候选数，不重拉机构、原榜或七份日报全组。

| Daily | 实际北京窗 | 实际来源、证据、Books 和独立复核复用 |
| --- | --- | --- |
| [01-08](../../../01/08/README.md) | 01-07 | [发现](../../../01/_sources/daily-20240108/DISCOVERY.md)与[独立](../../../01/_sources/daily-20240108/INDEPENDENT.md)：周日旧 01-05 榜；llama.cpp 输出计数/GQA/派发和 Mixtral 量化对照已处理。采样接受不等用户送达，两个已有覆盖；权重首发未定不当同一工程对照。 |
| [01-09](../../../01/09/README.md) | 01-08 | [原榜及工程](../../../01/_sources/daily-20240109/DISCOVERY.md)、[证据复核](../../../01/_sources/daily-20240109/INDEPENDENT_EVIDENCE.md)、[Books 实际 POST](../../../01/_sources/daily-20240109/INDEPENDENT_BOOKS_POST.md)：Ch45 活跃 KV 原地消费与归并、Ch23 视觉密集读出前去噪均已写后通过；DeepSeek 与早权重、报文分事件。 |
| [01-10](../../../01/10/README.md) | 01-09 | [限范围复核](../../../01/_sources/daily-20240110/INDEPENDENT_TOPIC_FINAL.md)、[具名日期保留](../../../01/_sources/daily-20240110/AUTHOR_FOLLOWUP.md)：llama.cpp #4742 等已处置；Tiramisu 论坛确版、TensorRT-LLM #846 公开时钟、FAIR W4A16 当日完整附件仍有独立恢复条件，LM Eval Harness 仅继承当日主线切片。 |
| [01-11](../../../01/11/README.md) | 01-10 | [发现](../../../01/_sources/daily-20240111/DISCOVERY.md)、[最终独立](../../../01/_sources/daily-20240111/INDEPENDENT_FINAL_CHECK.md)：Ch14 联合谱、Ch72 隐私会计（只复用防御结论）、Ch30 RoSA 三处写后；OpenReview/CIKM/MERA 只继承具名边界。 |
| [01-12](../../../01/12/README.md) | 01-11 | [发现](../../../01/_sources/daily-20240112/DISCOVERY.md)、[Attendre 实际 Ch22 POST](../../../01/_sources/daily-20240112/INDEPENDENT_EVIDENCE_FIRST.md#attendre-实际写后)、[末批独立](../../../01/_sources/daily-20240112/INDEPENDENT_EVIDENCE_FINAL.md)：`/health` 与 ggml #693 已处理；§1 的旧“待独立”措辞不代替现有 §6 和实收 29 项的分批回执。 |
| [01-13](../../../01/13/README.md) | 01-12 | [原榜和范围](../../../01/_sources/daily-20240113/DISCOVERY.md)、[续查 C323](../../../01/_sources/daily-20240113/INDEPENDENT_C323.md)、[Books 实际 POST](../../../01/_sources/daily-20240113/INDEPENDENT_BOOKS_POST.md)：Ch24 的区域更新预算、Ch27 的污染实际暴露与同素材标签替换已写后；Cognitive Maps/TDB 确版仍按此日报记录，不迁移。 |
| [01-14](../../../01/14/README.md) | 01-13 | [发现](../../../01/_sources/daily-20240114/DISCOVERY.md)与[独立](../../../01/_sources/daily-20240114/INDEPENDENT.md)：周六仍为 01-12 旧榜，没有另立候选；只证明已查入口可见面，不证明无其他发布。 |

## 拟准入：Triton 2.2.0

初始范围及 `2+2+2=6` 已经主线独立校准：只证 exact wheel 的 CPU 解释，不以固定 branch 代替，不证明首次公开、硬件等价或服务收益。作者后续取得 **2.1.0 同 ABI 确版 wheel**，确认它已内置 CUDA/Torch proxy debugger；因此下述“v2.1 没有同名文件”仅是路径差异，不是没有解释器。主线续确认此收窄不改变准入，修正后的命题及两轮静态原件见 [标准审阅](EVIDENCE.md#triton-220两个确版-wheel)，仍不是证据或终验签字。

- **时钟**：[年度 PyPI 原回执的 W02 条](../../_sources/PYPI.md#2024-w02)记 `2024-01-10T03:11:56.576448Z`，北京 01-10；复用其项目 JSON 结果，没有重复查询年度包索引。[官方项目发布史](https://github.com/triton-lang/Triton-to-tile-IR/blob/main/RELEASE.md#release-history)也以 01-10 记录 PyPI，明确 branch cut 是 2023 年 12 月。未取得单列 `v2.2.0` GitHub Release；原 repo 当前 [release/2.2.x 固定头](https://github.com/triton-lang/triton/tree/0e7b97bd47fc4beb21ae960a516cd9a7ae9bc060)仅作代码定位，不用现在的 branch 时间替分发日或断言构建自该提交。七份日报实际候选及对应具名回执未见此分发事件；01-09 FAIR 的 W4A16 Triton 应用论文是不同家族，不借其证明此包能力。
- **确版可检查**：[PyPI 版本与官方 cp311 wheel](https://pypi.org/project/triton/2.2.0/#triton-2.2.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl)，实取一个 Linux x86-64 wheel，SHA-256 `da58a152bddb62cafa9a857dd2bc1f886dbf9f9c90a2b5da82157cd2b34392b0` 与分发页相同。ZIP 中 `triton/runtime/jit.py` L693–700 在装饰时由 `TRITON_INTERPRET=1` 返回 `InterpretedFunction` 而非 `JITFunction`；`triton/runtime/interpreter.py` L485–515 将 tensor 参数复制到 CPU、替换 Python 语言操作并按网格依次求值、回拷副作用；L424–447 存在无 NumPy 对应的明确 `NotImplementedError`。对照 [v2.1.0 确版 jit.py](https://github.com/triton-lang/triton/blob/v2.1.0/python/triton/runtime/jit.py) 无这条装饰器分流，v2.1 路径没有同名 interpreter 文件；只称 2.1→2.2 分发差，不声称首次公开实现时点。未安装、构建或运行该包。
- **评分与采用面**：`2+2+2=6`，标准。此前已可用 CUDA/Torch proxy 调试，所查新包把选择从源码装饰参数转为环境变量，并将解释路径换成 host/NumPy 顺序 program 求值。这改变源级调试的设备与执行前提，但解释结果不是 GPU oracle，也不证明顺序路径能发现所有竞态。已完成 [Ch49 对照](EVIDENCE.md#books-判断)，既有章节覆盖判断原则，版本差额仅留报告。

## 代表排除与具名保留

- **窗口外**：年度 PyPI 同一回执中 vLLM 0.2.7 为北京 01-04；SGLang 0.1.3/.4/.5、Ray 2.9.1、DeepSpeed 0.13.0 分别在 01-16～20。SGLang [LMSYS 原博客](https://www.lmsys.org/blog/2024-01-17-sglang/)自身为 01-17，独立于 wheel；以上均不搬入 W02，也不在此给其他周定准入。
- **日级复用而非新增**：llama.cpp `/health` 与 ggml #693 在 [01-12 Daily](../../../01/12/README.md#3-候选与判断)按不同语义处理且有独立回执；不重报、不把 readiness 当单次请求可得。Cognitive Maps/TDB 在 [01-13 Daily](../../../01/13/README.md#tdb从离散预测状态到外部规划)已有确版；01-11 官方卡只作来源状态，不迁候选日期。
- **贡献不足**：[01-14 日报独立样本](../../../01/_sources/daily-20240114/INDEPENDENT.md)中的 ChatGLM3 文档补丁仅示例参数和拼写，没有改变运行时；[01-12 日报 §2](../../../01/12/README.md#2-来源覆盖)的 GPT Store / Team 是分发与工作区公告，不是模型或基础设施机制的证据。均复用既有排除，不重新查厂商档。
- **具名外部保留，不当排除或 0**：TensorRT-LLM [#846](https://github.com/NVIDIA/TensorRT-LLM/commit/d879430b) 仅有作者/提交时刻与代码；直接公开 PR 网页检查未取得原件，未重试日报的 403 API；须能绑定 SHA 的公开合入/当时可访问记录。[FAIR W4A16](../../../01/_sources/daily-20240110/AUTHOR_FOLLOWUP.md#meta-具名摘要及附件)、[Tiramisu](../../../01/10/README.md#5-缺口与下一步)和 [Chain-of-Table / MAGNeT](../../../01/11/README.md#5-缺口与下一步)各继承本日精确版本/公开正文恢复条件，当前不使用后到稿或扩大论坛范围。混元保持授权暂停，不用 arXiv Catchup。

## 周频补件准入

同源账已读取，当前实际范围见 [README §2](../README.md#2-来源覆盖)。只点读与本周相关的两个 Mistral 日期事件及所指确版；对七份日报的正文与具名记录查 `2401.04088`、strict-validation 和 `safe_prompt` 未见当事件已审。其余历史时段按共享账停止范围，不再次拉机构目录或年度包索引。

1. **Mistral 严格 API 参数校验（01-11 官签；拟 2+2+2=6，按兼容性差额定点深入）。** [官档末段](https://docs.mistral.ai/resources/release-notes) 01-16→01-11→页尾。 [确条](https://docs.mistral.ai/resources/release-note/2024-01-11-strict-api-parameter-validation)明确此前陌生参数会静默忽略，变更后拒绝不支持项，返回 `Extra inputs are not permitted`；这是服务边界与 wrapper 兼容性的变化，不是换 schema 语言、保证运行期授权或证明安全机制。同日[纠错官档](https://docs.mistral.ai/resources/release-note/2024-01-11-guardrailing-safe-prompt-documentation-fix)把误记 `safe_mode` 改为 `safe_prompt`，仅作旧调用可能从静默无效转成失败的具体对照，不另评分，不打开安全任务或推导防护有效性。准入后比较 Ch62 入参不可降级与拒绝语义；不补造服务内部、确切 HTTP code、用户可用时刻或 SDK 事实。
2. **Mixtral of Experts `2401.04088v1`（北京 01-09；拟 2+2+2=6，局部反证深入）。** [提交史](https://arxiv.org/abs/2401.04088v1)只有 v1：UTC `2024-01-08T18:47:34Z`，即美东 13:47，早于 14:00 界；按适用常规批次最早 `2024-01-09T01:00:00Z`，不是实测公告时点。 [同一 DOI](https://api.datacite.org/dois/10.48550/arXiv.2401.04088)实取登记方 `arxiv.content`、版本 1、`state=findable`、`registered=2024-01-09T03:58:46.000Z`；上下界均在北京 01-09。 [12-11 官方 Blog](https://mistral.ai/news/mixtral-of-experts/)已经公开 8 专家/Top-2、激活与总参数及权重；只审[技报 §5 / 表 5](https://arxiv.org/html/2401.04088v1#S5)的新证据：层 0 近朴素随机、层 15/31 的相邻重合在所测语料较高，不能用弱 topic 边际差证明没局部性，反之也不能从重合证明明确主题专家或因果语义。真正要比较的是层、不同 Top 指标、基线假设与已有 [offload 旧实证](https://arxiv.org/abs/2312.17238v1)的范围；不重报缓存机制、模型、权重、量化性能或 EP 净速。若已有早期报告入同族，不重复评分；本周只评价新增的论文证据。对照 Ch21 路由连续性/Ch54 放置责任，不向书写入未经授权的新例。

主线已独立准入这两项，作者完成定点证据及 Books 对照：[Mistral](EVIDENCE.md#mistral-01-11-严格-api-参数校验)、[Mixtral](EVIDENCE.md#mixtral-v1-路由分析)。Mixtral 另定点核 01-09 原榜 New #443；本文件仅记准入，不签 §6。
