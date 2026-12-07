# 2025-03-24 Daily：独立复核

复核者：主协调 Codex（非作者）；窗口仅北京 2025-03-23，UTC `[03-22 16:00,03-23 16:00)`。不复用相邻日报判定、不调整既有候选日期。

## 准入和正式证据

- 独立读取 [TensorRT-LLM PR #2978](https://github.com/NVIDIA/TensorRT-LLM/pull/2978) [保存的原始结构数据](raw/tensorrt-2978.html)：`state=MERGED`、`mergedTime=2025-03-23T08:39:35Z`、`mergeCommitSha=2631f21089f2a30e2f1e1bf8cee8eac70e2296cd`。合入北京 16:39:35，与较早的子功能/preview 或后来的研发流程公告不是一个事件。评分 `2+2+1=5`，正文标准审阅，经具名兼容约束定点检查。
- 实读 [合入树 guided decoder](raw/trt-2978-guided-decoder.txt) L14–35、63–154 与 [执行引擎](raw/trt-2978-model-engine.txt) L1587–1600：request id 的 slot、KV prefill 起点、host matcher 更新、异步 H2D 及执行 stream 的 wait、最后 context chunk 的 mask 条件均可核。新增接线不等新 grammar 或新 CUDA kernel；在 [创建器](raw/trt-2978-executor-creator.txt) L216–223 明确拒绝此次路径的 speculative 配置，运行步骤不为多 beam 维护不同状态。只核版本内路径和反侧，不推其他前端或现在的框架。
- [目标单测](raw/trt-2978-test-logits-bitmask.txt) 的随机 CUDA logits 和布尔 `masked_fill_(-inf)` 是局部功能参考，枚举 dtype、批/词表形状和隔行对照；未运行 GPU 或基准，不证明整条 grammar、时延或调度成本。Ch44 既有 parser/logits/参考等价，Ch51 既有逐请求状态生命周期与 mixed batch；仅报告本合入与组合限制，无 Books 差额。不是将源码中存在的用例写成实跑结果。

## 来源和排除

- 独立复算三个 [CS 原件](DISCOVERY.md#2-代表排除与时钟反证)：窗内与窗外首份均 2,453,945 bytes、SHA-256 `f8fed9a7428dfb874e4a9c73d38b6c10ccc77f4cc3578de6d1cfb8159916abdc`，皆为 Friday, 21 March 2025；窗外下一份 2,569,909 bytes、SHA-256 `9f26bce09fe8943d7701c1936208bc52f2b531259cdd8c676dff28cfa7d8ccda`，页头变 Monday, 24 March。固定历史公告规则上本窗是 EDT 周六 12:00 至周日 12:00，不含下个周日 20:00 批次。不用两个旧榜逐条复筛。
- 日期排除抽检 [Qwen 官方原页](https://qwenlm.github.io/blog/qwen2.5-vl-32b/)及原 HTML 显式时间 03-24 00:00:04+08:00；DORA / SeedVR 是两侧目录入库，不是本窗新的技术稿，原数组可重新算。Gensors 和 DeepSeek V3-0324 只核身份和窗口，未将资产创建时间充作全球首发。不把「周末」当作机构不会发布的规则；#2978 是本窗可证的实际反例。
- §2 的 14 条每日及真实触发 TRT 均能对上 [分源记录](SOURCES.md)；分层抽查公告、时区跨界、目录挂旧稿与代码接线。其余机构按实际入口和停止位置验，不称全站全量。Anthropic、Google、FAIR、智谱、百度、MiniMax 的旧目录缺口及混元停查不能作正面证据或无遗漏结论，新的可定日原件或用户恢复授权才定点重开。整日没有仍可独立执行而未处理的本窗事项。

结论：通过。
