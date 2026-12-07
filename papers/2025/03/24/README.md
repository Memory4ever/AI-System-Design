# Daily Research — 2025-03-24

**规范：** V3
**窗口：** 2025-03-23 ～ 2025-03-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:15:00+08:00

## 1. 结论

已核范围内保留 **1 个技术候选家族**，标准审阅和独立验收均已通过。TensorRT-LLM #2978 的公共主线合入提供了一个版本实例：PyTorch 后端把约束解码的逐请求状态接入批处理，用 CPU 侧生成的许可 bitmask 在 GPU 上修改采样 logits。它不是该机制的首次出现，也不是端到端加速证据。仅报告，不写 Books。

arXiv 本窗没有例行公告批次；Qwen2.5-VL-32B 在次日第 4 秒发布。两者都有实际原件，不用周末推断机构零发布。可见目录与历史缺口分别列在下文，不能从 1 个候选推出全量无遗漏。

## 2. 来源覆盖

逐项入口、边界与原件见[来源停点](../_sources/daily-20250324/SOURCES.md)；[首批候选与排除](../_sources/daily-20250324/DISCOVERY.md)可独立复核。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 04-06 Research Index 的近窗研究卡，03-25 图像稿至 03-21 Affective Use Study；官方 News RSS 实解析 1,434 条并按北京日过滤。 | 已检查 | 仅签 Index/RSS 切片。 |
| SRC-ANTHROPIC | News 近窗为 03-20 Web Search、03-27 Economic Index／Interpretability；03-25 Research 原样回放只到概览。 | 受阻 | 缺可定日历史 Research 条目；不重试已知限流入口。 |
| SRC-GOOGLE-AI | DeepMind Publications p3 的 03-11／03-24 邻接，Google Research 03 月 Blog 的 03-21／03-31 邻接；核 Gensors 旧 v1。 | 受阻 | Google Pubs 无可用本窗带日目录，CDX 空不是零命中。 |
| SRC-META-AI | FAIR Publications p9 检到 03-17 reWordBench／03-24 Data Taggants；Meta Blog p5 近窗 03-18、03-26。 | 受阻 | 仅覆盖两个实际目录切片；未得当期 Research 归档。 |
| SRC-QWEN | Blog p3 的 03-06 QwQ 至 03-24 Qwen2.5-VL-32B；32B 原件两个发布字段均为北京 03-24 00:00:04。 | 已检查 | 仅签官方博客所列，不推官仓全历史。 |
| SRC-DEEPSEEK | 官方 API 日志 01-20 至 03-24，V3-0324 发布者资产字段亦在窗后。 | 已检查 | 资产创建不当作首发时钟，未泛扫仓库。 |
| SRC-MOONSHOT | Kimi Blog 至 03-03 Moonlight／04-07 调整；官方 changelog 至 02-17／04-07。 | 已检查 | 仅签博客与日志，官仓无同期独立目录；不扫提交史。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问官方入口或替代源。 | 受阻 | 用户解除后定点恢复。 |
| SRC-ZAI | Research 当前首屏有“查看更多”，只到 GLM-ASR-Nano 附近；GLM-4 官仓具名 04-14 发布在窗外。 | 受阻 | 无可定日当期分页。 |
| SRC-BYTEDANCE-SEED | 2025 年官方 API paper 升序 token=20 查得 03-22 ID 243／03-24 ID 246；类型 2 读 03-12／04-14 邻接；前沿博客是现行目录。 | 已检查 | 只支持两个 API 日期切片，非全站历史。 |
| SRC-BAIDU-ERNIE | 现行 Research 最早卡为 06-30，具名两侧 03-16 4.5／X1 与 04-25 Turbo。 | 受阻 | 旧技术博客未返回本窗可定日列表。 |
| SRC-XIAOMI-MIMO | 官方技术目录首个推理模型为 2025-04，发布者 MiMo-7B 资产时间在 04-30 北京。 | 不适用 | 仅注册的 MiMo 研究线当时未公开。 |
| SRC-MINIMAX | 英文 Research、中文现行博客及 Agent 入口；具名 Speech-02 确认 04-02。 | 受阻 | 缺当期 Research／Agent Tech Blog 历史列表。 |
| SRC-ARXIV | 官方日程与实际完整 CS 榜：窗内仍是 03-21，03-24 08:05 北京仍是旧榜、10:03 已切换。 | 已检查 | 例行公告本窗无批次；不把前后榜或投稿时间算入，未全榜逐项筛。 |
| SRC-TENSORRT-LLM | 官方 PR #2978 及 base/merge 精确代码；只查具名机制。 | 已检查 | diff 路由不可用，由官方不可变 Git 对象恢复目标路径；未逐读整批改动或运行 GPU。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TensorRT-LLM #2978：PyTorch 后端约束解码接入](https://github.com/NVIDIA/TensorRT-LLM/pull/2978) | 2025-03-23 | 将逐请求约束状态、异步 mask 和 GPU logits 应用接入主线 PyTorch 路径；2 + 2 + 1 = 5 | 标准完成 | 仅报告：版本实现与组合限制；稳定机制已有章节承载 |

## 4. 证据与知识整合

### [TensorRT-LLM #2978：PyTorch 后端约束解码接入](https://github.com/NVIDIA/TensorRT-LLM/pull/2978)

**身份与对照。** [PR 原件](../_sources/daily-20250324/raw/tensorrt-2978.html)嵌入字段 `mergedTime=2025-03-23T08:39:35Z`，北京时间 16:39:35 合入公共 `main`。对照合入前 `c2ac9e62698bfea03f5bdca4196427b9022ffcf6` 和合入 `2631f21089f2a30e2f1e1bf8cee8eac70e2296cd`。旧树已有 CUDA bitmask kernel 和 LLM API 示例；kernel 本身在两棵树间无改动。新增的是 PyTorch 路径的 [guided decoder](https://github.com/NVIDIA/TensorRT-LLM/blob/2631f21089f2a30e2f1e1bf8cee8eac70e2296cd/tensorrt_llm/_torch/pyexecutor/guided_decoder.py#L14-L154)、PyTorch op 与其受限对照，不是项目首次具备 grammar，也不是 preview 发布日期。

**机制。** `guided_decoder.py` L14–35、L63–154：只为带约束请求分配 slot，按 request ID 查找，结束释放 slot；考虑 KV 预填的首个 context step 建 matcher，生成阶段用已生成 token 推进。xgrammar 在 host 构造每词表 32 项打包到一个整数的 bitmask，写 pinned buffer 后由专用 stream 异步拷到 device。执行 stream 等待传输；应用时依据当前 batch 顺序找 logits 行与请求 slot，对无约束请求和非最后 context chunk 不应用 mask。[model_engine.py L1587–1600](https://github.com/NVIDIA/TensorRT-LLM/blob/2631f21089f2a30e2f1e1bf8cee8eac70e2296cd/tensorrt_llm/_torch/pyexecutor/model_engine.py#L1587-L1600) 在最后 PP rank 的 forward 后调用 build / execute，再交出修改后的 logits。

**支持与反侧。** [测试 L8–33](https://github.com/NVIDIA/TensorRT-LLM/blob/2631f21089f2a30e2f1e1bf8cee8eac70e2296cd/tests/unittest/_torch/thop/test_logits_bitmask_op.py#L8-L33) 用同一随机 CUDA logits 的布尔 `masked_fill_(-inf)` 作对照，枚举 FP32/FP16/BF16、batch 1/64、词表 128000/128001、每行或隔行应用；这是局部功能测试设计，不是本次 GPU 实跑、完整 grammar 正确性或延迟数据。[creator L216–223](https://github.com/NVIDIA/TensorRT-LLM/blob/2631f21089f2a30e2f1e1bf8cee8eac70e2296cd/tensorrt_llm/_torch/pyexecutor/py_executor_creator.py#L216-L223) 在该路径配置 speculative decoding 时抛错；matcher 更新只取 beam 0 且源码明确标注不支持 beam search，不外推所有前端都拒绝该组合。代价可见于 grammar 编译、host matcher 步进、pinned/device mask、传输、stream 等待及 GPU 后处理；异步拷贝不证明等待隐藏或服务提速。

**仅报告。** [INFER-SGLANG / Ch51「Structured Generation 也是 Runtime State」](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) 已明确每请求的 constraint state、许可 token 和采样推进、CPU 瓶颈和混合 batch、beam／回退时状态一致；[INFER-DECODE / Ch44「约束生成还要维护Parser与未来支持」](../../../../books/part-05-inference-system/44-decode.md#约束生成还要维护parser与未来支持) 已讲 host parser 与 GPU logits 分工、每步往返和对照验证。新增证据只给出这一版 TRT 的接线、资源与兼容边界，没有改变分工的设计判断或证明新的速度/适用区间。不把该实例写成 SGLang 或 TRT 的通用保证，不改 Books。

## 5. 缺口与下一步

- **本窗终态保留项**，不用于正面证据、Books 或无遗漏断言。[各源停止和恢复条件](../_sources/daily-20250324/SOURCES.md#部分可读及外部保留)列 Anthropic Research、Google Pubs、FAIR Research、Z.ai Research、旧 ERNIE 技术博客及 MiniMax Research/Agent 旧列表。仅凭可定日当期目录或具名同窗官方原件定点重开受影响源；混元仅在用户解除后定点重开。

## 6. 复核

复核者：主协调 Codex（本日非作者）。

结论：通过

[整日独立复核](../_sources/daily-20250324/INDEPENDENT.md)确认日窗、实际原榜、具名排除、一个合入家族的标准证据和 Books 处置。历史来源缺口仍明示；没有待审候选或应写未写的 Books。
