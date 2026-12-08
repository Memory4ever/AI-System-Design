# W38 SGLang 官方轮件静态对照

只在内存读取官方 wheel ZIP、比对 Python 成员和官方元数据 SHA-256，未安装、未执行。上传时钟见[共享 PyPI 清单](../../_sources/PYPI.md#2024-w38)，不重复抄作 GitHub Release。

| 版本 | 官方 wheel | SHA-256 |
| --- | --- | --- |
| 0.3.1 | [官方工件](https://files.pythonhosted.org/packages/29/59/39d7034d56d0f7f164e14a4f28642eab94e0e10e15e10876860d3ffd3672/sglang-0.3.1-py3-none-any.whl) | `d67acff166673910b898e4dd7fff49007f3346e34e816bcc875f6cd7b509cc89` |
| 0.3.1.post1 | [官方工件](https://files.pythonhosted.org/packages/af/06/8ffb5616aa0c9ffd5c0e484d842871a187c879816af84eadc3a7636f1e78/sglang-0.3.1.post1-py3-none-any.whl) | `600224ddb1614cdf940cebff846017d6b2e83a82573f42e58ff0d1b0cd3524c6` |
| 0.3.1.post2 | [官方工件](https://files.pythonhosted.org/packages/31/13/a81b429f36900cdec330f86f6ba1db56ba4f85cbee5a48f989bdf20042ff/sglang-0.3.1.post2-py3-none-any.whl) | `dc5e4d9563dfd124a4c0b6e8feae1c6c6b2e7f804c4d4e22913af89a0a6694da` |
| 0.3.1.post3 | [官方工件](https://files.pythonhosted.org/packages/9e/f7/314ac54da3f35165d7c179b4ddf4910806bb9d9c59c1aff8aac086870702/sglang-0.3.1.post3-py3-none-any.whl) | `f63012da527ccbb59e83283aef039f7a3a5901e7a07bc87e402810919048ca37` |

- post1 `sglang/srt/server_args.py:171`（与基础版比较）：HIP 条件覆盖 attention/sampling 默认选择；`layers/attention_backend.py` 的导入也加条件。 `layers/fused_moe/layer.py` 在 HIP 条件下归一化指定权重和尺度到 e4m3fnuz 支路。后端选择和训练兼容性不能通签。
- post1→post2：`server_args.py:99–106,502–507` 将默认关闭的 `enable_mla` 换成默认不置位的 `disable_mla`；`model_executor/model_runner.py:89–101,339–344,407–415` 仅在 MLA 架构且未关闭时选 Triton，并消费专门的 KV 池。 `managers/policy_scheduler.py:121–166` 把进行中请求按截顶估计加入总预算，但把当次消耗另从 `cur_rem_tokens` 扣除；`model_executor/cuda_graph_runner.py:111–124` 对 capture batch sizes 删掉超过请求池的项。正反条件分别在 ZIP 中复核，不推所有模型默认启用、无 OOM 或任意 batch 安全。
- 同一 post2 新增 `sglang/bench_server_latency.py`，以 HTTP 运行真实 server、固定静态批；`bench_latency.py` 不启动 server，`bench_serving.py` 的动态请求另分。仅保计时对象，不引用未经同负载复测的速度。
- post3 `sglang/srt/layers/linear.py:35–50,315,501,525,1037` 给 loader 的方法名单和部分 Marlin shard 坐标适配。 `layers/quantization/__init__.py` 仍导入多个 vLLM 配置；不是整体独立于 vLLM，更不是所有方法同版可运行。
