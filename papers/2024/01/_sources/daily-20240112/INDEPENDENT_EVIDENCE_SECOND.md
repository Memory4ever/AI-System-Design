# 2024-01-12 Daily：独立复核三项修订及五项公开工程证据

复核者：本对话主协调者，非作者。北京 2024-01-11。复用[独立归窗](INDEPENDENT_SECOND_ADMISSION.md)，本次对照正式 §3–4 与确版表格、API 历史及实现差分。早发母机制不重复计，未运行代码或测试服务。

| 正式对象 | 核对结果 |
| --- | --- |
| R281 [LaMP v3](https://arxiv.org/html/2304.11406v3) | v2 LaMP-2 新闻类别和 v3 电影标签不直接纵比。电影 U 的 .642/.556 与标题 U 的 .431/.450、引用 T 的 .698/.714 确实有不同方向；FiD 与拼入资料的 IPA 算费不相同。只报道版次和检索对照，不重复写画像时序或权限。 |
| R368 [KwaiAgents v3](https://arxiv.org/html/2312.04889v3#S4.T3) | 实读两版 Table 3；三项 overall 数值、v3 文中差值相对 GPT-3.5 与相对各自 base 的区别正确。Table 4 非同指标人口；不声称重跑或性能归因。仅报告。 |
| R400 [ChartAssistant v2](https://arxiv.org/html/2401.02384v2#S5.T4) | Ours-D 的两项 BLEU 下降、Ours-S 的 ChartQA 数字上调均核实。v2 的方法与 v1 相同，未引用后来 v3 推断这次改分原因，不混不同评测及训练。仅报告。 |
| [DeepSeekMoE 16B](https://github.com/deepseek-ai/DeepSeek-MoE) | 当天 Base/Chat 固定配置的 `(层数, 开头 dense 层, 路由专家, 每 token top-k, 共享专家)` 同为 `(28,1,64,6,2)`。配置不是训练及性能证明；后到论文内容不搬回。Ch21 的稀疏与共享开销规则已覆盖这份实例，未新改书。 |
| [千帆 01-11 控制面](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88) | 当日公告原行对得上三种评分方式、优化任务和详情、模型评估的人工/自动区分。另有 01-24 SDK 条，不倒填；次日 `tool_choice` 另日。只应用历史接口分责，不从名称推训练方案、权限或后台实现。 |
| [Qwen 兼容差分](https://github.com/QwenLM/Qwen/commit/ab109ced9fe05781f5bbd2c3b41500bc58c17eba) | 确版 `top_k` 进入生成参数而低于 0.01 的 temperature 走 greedy 覆写，当前 system 穿过续写处理，stream 的函数及自定 stop 仍有拒绝分支；不据单字段推出全路径行为。Ch20 的采样顺序不改。 |
| [llama.cpp #4860](https://github.com/ggml-org/llama.cpp/pull/4860) | 确版 handler 读原状态并区分 503/200/500；先 listener 后加载，加载出错存在设 ERROR 后直接返回。没有证据据此给生产持续报 500、可立即接流或容量承诺。Ch61 已分 readiness 和准入；#679 只举迁移，未重复计。 |
| [ggml #693](https://github.com/ggml-org/ggml/pull/693) | 确版移除两个 API 声明；普通 cpy 仍有目的张量视图，cont 的原非 view 路径保留；grad 触发条件与显存/ABI 不等。上下游同一变化只计一个事件，未建议改 Books。 |

八项及 Books 判断通过；尚不包含后续 7 New、1 Cross 和日级来源验收。
