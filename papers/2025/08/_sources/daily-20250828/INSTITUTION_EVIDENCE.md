# 08-28 · 机构具名原件及处置

窗口 2025-08-27 BJT。机构原件和来源停点见 [SOURCES](SOURCES.md)；本页区分技术事实、待独立判定、以及不能支持候选的边界。不回读别日或写共享章节。

## DeepSeek V3.1 参考实现：独立准入通过

[PR #964](https://github.com/deepseek-ai/DeepSeek-V3/pull/964) 合并 main 为 `2025-08-27T07:30:21Z`，和随后 `82f6008c`、`adecc0ef` 作为同窗参考实现兼容/纠错事件，不重计模型。用[实际窗末模型](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V3/adecc0efbe2fda18945734168fce6e0df0d804c3/inference/model.py)、[kernel](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V3/adecc0efbe2fda18945734168fce6e0df0d804c3/inference/kernel.py)、[配置](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V3/adecc0efbe2fda18945734168fce6e0df0d804c3/inference/configs/config_v3.1.json)与[默认启动入口](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V3/adecc0efbe2fda18945734168fce6e0df0d804c3/inference/generate.py)核真实消费，下沉为三个可复核边界：

1. `config_v3.1.json` 的 `dtype=fp8` 选 Linear 权重 dtype，`scale_fmt=ue8m0` 传到 `act_quant` 的只是 FP8 GEMM 分支。库全局 `gemm_impl` 默认 `bf16`；`generate.py` 只加载 ModelArgs 和 Transformer，没有覆盖它。多字节权重直接走 `F.linear`，单字节权重且 BF16 分支先反量化，不能说官方默认脚本已走新的 FP8 激活动态量化。
2. 在选中该 FP8 路径时，先对 amax 加下限，再折算 scale；仅 `ue8m0` 分支把 scale 向上舍入到 2 的幂。F8 输出是 `E4M3FN`，scale tensor 仍是 float32，不是已打包的 UE8M0 字节。RMSNorm 独立地将输入转 FP32 计算 RMS 后回原 dtype；未将该行为误记为 FP8 分支专用。
3. 只核窗前到窗末实际发布差分与消费分支；两个后续单提交 API 返回 403，未把净差分归因到每个 hunk 的单一提交，未绕过。无数值回归、校准质量、性能或 API 切换证据。

**仅报告**：Ch49 的数值执行与表示消费边界不因这次参考配置变化而改写；这次的新增是特定制品在哪条路径生效，并非新低精度执行规律。采用边界与 [Avicenna 独立准入](INDEPENDENT_ENTRY_20261123.md#具名版差)一致，新增默认分支检查待独立 Evidence。

## Codex 0.25.0：公开事件的字段，不是恢复协议

[0.25.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.25.0) 独立制品时间 `2025-08-27T08:42:26Z`。`#2752` 的 [实际 diff](https://github.com/openai/codex/pull/2752.diff)及发布 tag [protocol](https://github.com/openai/codex/blob/rust-v0.25.0/codex-rs/protocol/src/protocol.rs)、[core](https://github.com/openai/codex/blob/rust-v0.25.0/codex-rs/core/src/codex.rs)显示：`TaskStarted` 变为携带 `Option<u64>` 的事件，正常任务和 compact 均从当次 client 取配置或模型族的 context window；模型族已知时构造 per-turn client 会刷新该值。它是该 client 的配置/元数据，不是服务剩余配额、后台继续执行、IDE 与云握手，历史 TUI/人读输出也不能由此认定新增预算控制。另一个 [#2613](https://github.com/openai/codex/pull/2613.diff) 在 [发布 tag](https://github.com/openai/codex/blob/rust-v0.25.0/codex-rs/core/src/conversation_manager.rs#L113)只移除 manager map 中的会话句柄，未证中断任务、持久删除或资源已全部回收。拟保持制品窄观察，不另写书或扩大读安全改动；Ch84 的事件日志和恢复权威仍不由这个开始字段提供。

## ERNIE：实际可见树、配置消费者和无法确认的 MTP

- [#1187](https://github.com/PaddlePaddle/ERNIE/pull/1187) 合并到 develop `09:32:20Z`。固定 files 中全链是真参数：`check_download_repo` 新版委派 PaddleFormers `check_repo`、旧版按 provider 选择映射，旧未知名保持原路径；训练、评估、导出与 inference 的消费者区分新版 `download_hub` 与旧版 provider flags。README 写候选 host 不是已验证下载；这次没核跨源权重逐值一致或端到端部署。窄兼容线索，尚待独立准入。#1180 只改两例 YAML 各一行输出目录，关闭。
- [#1185 具体提交](https://github.com/PaddlePaddle/ERNIE/commit/7ef2fd56a19d3d3602407b88ab6b73060d5c2e4b) 是可核 [合并树](https://github.com/PaddlePaddle/ERNIE/commit/5ee24fb4f4134120568dc4fdac56334e3bc2968d) 的第二父（合并时间 13:49:25Z）。固定 `moe_layer_auto.py` 中 fused gate 继续选 `combining_fused_auto` 并消费框架 `moe_combine`，普通 gate 仍走 `combining`；两版中 `combining_fused_auto` 实体相同，diff 是移位不是首次新增 kernel。旧包装 `GateCombine.apply` 从所查文件调用入口去掉；仍存在的类体改成 saved tensors 但不能当活分支优化，更不能用它的局部变化声称训练数值回归。另有 BPR 输入/输出预处理挂接被移除，只有具体旧选项和可比行为需要采用才继续，不由删代码量证明迁移兼容或提速。
- 同一个合并树的 [VL SFT workflow](https://github.com/PaddlePaddle/ERNIE/blob/5ee24fb4f4134120568dc4fdac56334e3bc2968d/erniekit/train/vl_sft/workflow.py) 接收直接父 `5445e87d` 的变更：输入的 `max_seq_len <=8192` 关闭 sparse head/loss 与 recompute loss，否则打开；两值确实复制进 VLMoE config，并被该流程的 pipeline／非 pipeline 创建入口消费。不是任意模型的显存阈值，也没有独立性能或效果对照。未把 `20e7c2b1` 的 recompute 默认值标题与两个 **loss** 选择合并为一个事实；其 CID 详情正常端点 403，不绕。
- `ba10033f` 的固定 diff 确有 multi-token 辅助输出与 loss wiring，但它与当窗可定位合并树的父链未闭，合并树相同 `modeling_auto.py` 实无 `mtp_layer` 或 `multi_token_pred` 符号。现有 develop 历史只证该对象目前可达，不能据其提交戳写 08-27 已合入／上线。关联 PR 与 compare 正常端点 403；恢复要求是带可验证时序的公开合并或实际固定发布，不拿提交时间填。

## 已窄关闭的机构边界

- Kimi K2 两版 Fig. 7 已有 [实际图对读](SOURCES.md#机构重要变更的定点比较)及 [独立版差确认](INDEPENDENT_ENTRY_20261123.md#具名版差)。同报告纠正，不单立成果、不重计模型。
- OpenAI Collective alignment 的新闻稿说明下一版才发布选择出的调整，调查和模型代理排序不证真实模型采用；Anthropic 教育报告实为使用观察；治理公告只记发布身份、没把未取案例当独立防御实证；Claude Chrome 的官文、视频与社交原帖日期证据各自独立，原帖 403 后不填。Google Gemini App 的精确日期在前窗，开发者稿不继承它。以上无新的已证模型机制采用。

## ERNIE 兼容与训练差额复核入口

- **#1187 提议为窄兼容修订。** 实读[固定 PR files](https://github.com/PaddlePaddle/ERNIE/pull/1187/files) 的本地原件：`model_args.py` 与 `tools/inference/infer.py` 的入口删除三个旧 `from_*` 参数，单一 `download_hub` 默认 `None`。在旧 PaddleFormers fallback 下，已识别的官方远端模型名未给 provider 会报 `ValueError`；旧实现未指定时默认 AI Studio。要区分「对旧依赖的 provider 参数适配」和「对调用者旧参数/默认值的兼容」，后者不能成立为无缝迁移。新版委托行为保留为委托，不断言新版 `None` 与旧 fallback 相同。建议只核该公开参数及固定消费者，不重计 4.5 家族，不用远端 artifact 同名证明内容等价。
- **VL SFT 提议为窄实现修订；非全局 recompute 机制。** 复核 `5445e87d` 的 diff 仅在该流程联动两个 loss 开关。公开历史响应列出窗末 `5ee24fb4` 两个父 `5445e87d`、`7ef2fd56`，二者直接上游均是 `20e7c2b1`；这足以定位 `20e7c2b1` 在可见树祖先，但本轮普通提交页未取到详情，不由其标题确认哪些配置默认改了。`ba10033f` 虽与它同父 `0f830952`，不在这条可核父链；无合并时序或发布实物，MTP 只保信号。#1185 已核相同的 fused combine 实体及旧包装入口移除，不另冒认为性能成果。#1187、VL SFT 与 #1185 的具体判定尚需非作者检查。

## Wan-S2V 拆分论文公告模型制品和厂商新闻

[当窗 arXiv New #138](https://arxiv.org/abs/2508.18621v1) 证明 08-27 BJT 公告；[作者仓发布日志](https://github.com/Wan-Video/Wan2.2/blob/main/README.md) 和 [08-26 14:37:36Z 的固定卡](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B/blob/62849eba0db0ded5b04230f0ef26f08062bc9228/README.md) 已写 08-26 发布并链接[作者技术报告](https://humanaigc.github.io/wan-s2v-webpage/content/wan-s2v.pdf)，此制品时间换算为 08-26 22:37:36 BJT。它是具名的更早报告线索，不代表证明当时即可匿名下载该精确 PDF；[项目 PDF 提交 API](https://api.github.com/repos/HumanAIGC/wan-s2v-webpage/commits?path=content%2Fwan-s2v.pdf&per_page=30) 和作者代码日期查询返回 403，不绕过，不用当前 PDF 猜首公开时间。

[主支卡历史](https://huggingface.co/api/models/Wan-AI/Wan2.2-S2V-14B/commits/main) 实回 17 条，本窗仅 [08-27 10:57:58Z 的 README 修订](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B/commit/8a60f2dcccc69654ad2150a297e0673f55bca469)：相对上述前版主要删去其它 Wan 任务文档、把下载示例指向本 S2V 名称；前版已有同一报告链接，此变更不证新增权重或训练机制。[阿里云 08-27 杭州新闻稿](https://www.alibabacloud.com/en/press-room/alibaba-introduces-open-source-model-for-digital)只支持当日新闻声明，不把三种事件合成同一首发。

**已关闭日期缺口。** [Newton 独立来源回执](INDEPENDENT_SOURCES_20261124.md) 实取[作者完整项目 PDF 原始回放](https://web.archive.org/web/20250826140224id_/https://humanaigc.github.io/wan-s2v-webpage/content/wan-s2v.pdf)，证明至迟 **08-26 22:02:24 BJT** 已公开；这是档案捕获上界，不是精确首发。与固定 arXiv v1 的文本逐处对齐后未见机制或评价正文新增（不要求 PDF 字节或图像恒等）。保留本窗 arXiv 公告，#138 排除为重复正文；当窗 card 文档与厂商新闻不作技术新增。不改窗外报告与旧候选。

## 机构签收后的正文采用

复用 [Newton 对具名制品的检查](INDEPENDENT_SOURCES_20261124.md#机构具名制品可复用判定)。Codex 与 ERNIE 分别按家族写入日报。ERNIE #1185 除 fused combine 本体移位外，有明确的接口反侧：调用构造不再传 `moe_use_bpr` 或挂接其预/后处理，旧 align-mode 的 router-loss 专用分支退出，固定 forward 经 `calc_router_loss_and_logging`。只定点采用这段行为变化，不称具体旧负载受影响范围已运行验证。VL SFT 两个 loss flags 与通用 recompute 值分开。MTP 与另一个 recompute 提交仍照原件重开条件隔离。
