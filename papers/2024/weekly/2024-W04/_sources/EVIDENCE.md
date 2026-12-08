# 2024-W04：新增证据与复用边界

窗口为北京时间 2024-01-21～01-27。[七份 Daily 及逐源汇总](../../_sources/DAILY_REUSE.md#2024-w04)。检查 [A 的 1 月发布](../../_sources/RELEASES_A.md#1-月先行核查)、[B 的 1 月发布](../../_sources/RELEASES_B.md#2024-01)、[包的本窗时刻](../../_sources/PYPI.md#2024-w04) 和 [官方机构档及边界](../../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)。只据实际相邻记录、原件和本窗有效条目下判断，不把包时钟当 Release 时钟。

## 四个具名发布家族

| Release 对象 | 发布 UTC／北京时间日期 | PyPI 首件 UTC／北京时间日期 |
| --- | --- | --- |
| [SGLang v0.1.6](https://github.com/sgl-project/sglang/releases/tag/v0.1.6) | 2024-01-21T10:09:46Z / 01-21 | 2024-01-21T09:46:55.802774Z / 01-21 |
| [Transformers v4.37.0](https://github.com/huggingface/transformers/releases/tag/v4.37.0) | 2024-01-22T11:20:12Z / 01-22 | 2024-01-22T11:13:41.587765Z / 01-22 |
| [DeepSpeed v0.13.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.1) | 2024-01-23T23:01:37Z / 01-24 | 2024-01-23T23:02:47.965429Z / 01-24 |
| [KServe v0.12.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.12.0-rc1) | 2024-01-27T14:10:34Z / 01-27 | 2024-01-27T14:10:59.612122Z / 01-27 |

### SGLang

[#36 确切补丁](https://github.com/sgl-project/sglang/pull/36.diff) 在 Decode forward 前，让可用 slot 和必要的驱逐先接受容量检查，仍不足时 retract 部分请求并回队列，释放其对资源的占用。此处证据是显存不足时的运行时回路，不是已有 KV token 的容量公式，也不是请求成功的保证。与上一周 #32 估算未来 token 不同，这是当步实际资源不足的处理。确切 [#63](https://github.com/sgl-project/sglang/pull/63.diff) 加了可持久化的 FSM 编译缓存，把正则与 tokenizer 的词表作为构建输入；与请求内 FSM 的当前位置不同，不能用编译缓存恢复解码进度。OpenAI 兼容入口不作为完整兼容性证据。

PyPI 的 0.1.6、0.1.7、0.1.9 官方 wheels 实际各读出 52、52、54 个 `sglang/` 的 Python 文件，按路径和原始文件摘要比较，未执行包。按 [本窗首件](../../_sources/PYPI.md#2024-w04)，0.1.7 为 01-21，同日 0.1.6 的显存/约束路径没有文件变化；差分只有版本、可选 OpenAI import 异常返回、interpreter 线程数估算；不另作机制候选。0.1.9 为 01-24（包钟），有可核同族差额：`srt/layers/logits_processor.py` 的 Extend 分支把逐位置目标 token 的 logprob 和归一化摘要都传出；`srt/managers/router/model_rpc.py` 经已存在的缓存截取逻辑保留指定后缀的重新计算。非作者复查把采用范围限于重算片段的 `prompt_logprob` 与归一化结果，不推完整 prompt 或全部生成 token。指定位置、返回格式和额外工作应区别，不能从同包 OpenAI 兼容名推所有路由、所有 API 的 logprobs 语义。另一具名差分是图像动态网格和 `image_size` 跨输入管理器和模型 padding；复用上游 LLaVA 的处理，不把整合或 Qwen 注册认作新视觉架构。

- [0.1.6 wheel](https://files.pythonhosted.org/packages/e4/fe/80e11a19695d7a4c0f6f2cae18caebfa04f719d4ca1faf2c8fd0193899f4/sglang-0.1.6-py3-none-any.whl) SHA-256 `c81fa0d276688a40b9eeb370861cee17d985c02873c9a43984c37e207db5172b`。
- [0.1.7 wheel](https://files.pythonhosted.org/packages/bc/f5/fa697f040fe431471b4d9a17b1d7e8d5d9a82c6dfc9d8cc589cd6142fbce/sglang-0.1.7-py3-none-any.whl) SHA-256 `bc926008375e372136cf6f9d6a92a7518a9bdbff94d75c00061b1fd0f583bf1f`。
- [0.1.9 wheel](https://files.pythonhosted.org/packages/87/17/0d464cee3699ffa32a7bd4c303f0101ebd689a6acb8280ee4c639a2e99b6/sglang-0.1.9-py3-none-any.whl) SHA-256 `6e16689a9ec1961c8d47361e4a35efa6b7c55cfeb757b3c10a80add4639862d4`。

### Transformers

[#26037](https://github.com/huggingface/transformers/pull/26037) 与 [v4.37.0 loader](https://github.com/huggingface/transformers/blob/v4.37.0/src/transformers/modeling_utils.py#L809-L824) 一起说明 4-bit 参数加载时按名称配套读取 FP4/NF4 量化状态以及旁路张量。[确版组装](https://github.com/huggingface/transformers/blob/v4.37.0/src/transformers/integrations/bitsandbytes.py#L61-L117) 区分已有状态与即时量化，会检查权重 dtype 与依赖版本；保存入口另有可序列化条件。该路径只证明生产侧状态和消费侧 ABI 必须一起匹配，不推出旧格式能够无损迁移、跨后端自动加载或数值回归通过。v4.37.1 在同窗，[#28681](https://github.com/huggingface/transformers/pull/28681) 恢复生成类型的导入兼容性，不是新解码算法；Release 中模型注册不改模型对外首发。

[#27751](https://github.com/huggingface/transformers/pull/27751) 抽出候选生成接口，[#27775](https://github.com/huggingface/transformers/pull/27775) 才加入 prompt lookup。确版 [generation 路径](https://github.com/huggingface/transformers/blob/v4.37.0/src/transformers/generation/utils.py#L4374-L4405) 区分两种验证：prompt lookup 返回的候选 logits 为 `None`，由目标模型选词后匹配候选前缀，不走需要候选 logits 的采样校正。不能因接入同一接口就断言每个方案获得相同加速。与原日报的 BiTA 是技术对照，不另立一个 Transformers 家族。

### DeepSpeed

确切版本 [v0.13.0 归约 helper](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.0/deepspeed/runtime/zero/stage_1_and_2.py#L1462-L1480) 在 `divide` 为真时再按所用组和 sequence-parallel 系数缩放；[v0.13.1 的 bucket 入口](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.1/deepspeed/runtime/zero/stage_1_and_2.py#L1034-L1123) 已分普通 DP 与 expert DP 按所属进程组缩放，普通桶则在完整 buffer 上缩放。含 MoE 参数的混合桶走下层 helper 时才触发历史错误：归约仍可完成，但是梯度重复除以 participant 因子。修复 [#4957](https://github.com/deepspeedai/DeepSpeed/pull/4957.patch) 关闭两个调用点的重复除法，保留 collective 路径，不改变 token 路由、ZeRO-3、单卡 loss 本身或优化器公式。只总结此 ZeRO-1/2 实现差分，不能推广无条件训练质量或性能收益。

### KServe

[确切 #3199](https://github.com/kserve/kserve/pull/3199.diff) 新增 InferenceGraph 路由器的 RawDeployment 路径，协调 Deployment 和 Service；仍可用 Knative 路径。确版 [raw_ig.go L169–L184](https://github.com/kserve/kserve/blob/v0.12.0-rc1/pkg/controller/v1alpha1/inferencegraph/raw_ig.go#L169-L184) 只检查 `DeploymentAvailable` 的条件类型，没核其值就可传播 URL 与 `Ready=True`。静态反例说明声明图、对象真就绪和端到端图推理是不同层。同版本有 direct PVC 默认值变化 [#3371](https://github.com/kserve/kserve/pull/3371.diff)，它是装载路径，不修改图节点语义。RC 为有日期可核的该版工件，不用后续正式版给当前复核追加功能或稳定承诺。

## 日报具体复用与限定

- 01-22/23/25 的 llama.cpp 仅继承实际的具名 converter、校准、主线提交和构建范围，不扫描整个仓；[01-22 #5050](../../../01/22/README.md#4-证据与知识整合) 将校准统计收集与 perplexity 评估分离，配合本窗 Transformers 的序列化/装载区分，说明权重格式、生成参数和评价输入不能混成一个“模型已交付”信号。#5060 于 01-22 日稿留下 PR 公开时间缺口；01-23 日稿另以确切合入事件纳入原时间窗。只复用合入时钟，未将其倒填为前一天的 PR 首公开。[01-25](../../../01/25/README.md#2-来源覆盖)止于三项实际进窗的主线差分及 #5100 具名合入。
- OpenReview 只复用 [01-23](../../../01/23/README.md#2-来源覆盖) Zero Bubble/CivRealm、[01-24](../../../01/24/README.md#2-来源覆盖) EMO/MathVista、[01-25](../../../01/25/README.md#2-来源覆盖) 四项具名回放、[01-26](../../../01/26/README.md#2-来源覆盖) LRR 个案排除及 [01-27](../../../01/27/README.md#2-来源覆盖) DSnoT 同稿。前三日保精确同期原件和公开时钟缺口，不扩大到会议扫榜、不重试验证；后两日只闭当时实际触发。
- [01-24 TetriInfer/CaraServe](../../../01/24/README.md#4-证据与知识整合) 分别用 Token/时间预算、Adapter 状态与位置解释可用资源。与 SGLang 当步 KV 检查可对照，但不拼接不同论文的性能数据。
- [01-26 GPU Remoting](../../../01/26/README.md#4-证据与知识整合) 和 [01-27 LocMoE/ServerlessLLM](../../../01/27/README.md#4-证据与知识整合) 按原件保留网络或放置依赖，不能从服务配置或梯度名义规模推出通信成本。
