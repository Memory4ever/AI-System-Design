# 2023-07-02 北京日窗：两项公开制品修订

用于 [2023-07-03 Daily](../../03/README.md)。作者对官方确版的走读，不代替独立复核；未运行模型、训练或性能测试。

## CAB：FlashAttention 对照的有限增量

**日期与身份。** GitHub [官方活动 API](https://api.github.com/repos/Shark-NLP/CAB/activity?per_page=100)返回 7 次 `push` 的 `ref=refs/heads/main`，首条仓内时点为 `2023-07-02T11:13:10Z`，最后为 `11:23:47Z`；首条之前是 `6aab7f8`，最后的 `after` 为 `0e496969545d5cb7c76b87de56d9d8b7600d0ba4`。[该小时存档的 GitHub 公开事件](https://data.gharchive.org/2023-07-02-11.json.gz)可复算：过滤 `repo.name=Shark-NLP/CAB`、`type=PushEvent`、`public=true`；最后事件 `30142168899`，`created_at=2023-07-02T11:23:48Z`，北京 19:23:48，head 为同一 SHA。服务器活动时间、公共事件刻度和提交 SHA 分列，不由当前 README 的榜单标题倒填日期。

同家族[作者 v1](https://arxiv.org/abs/2210.07661v1)的 [DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2210.07661)为 `2022-10-17T00:58:23.000Z`，本次不是 CAB 论文首发，也不主张 FlashAttention 分数首次公开于本次 push。[PMLR 确版](https://proceedings.mlr.press/v202/zhang23r/zhang23r.pdf) §3.2、附录 C 给 CI 尺度，表 3 亦列同样的 FlashAttention 原始指标。下述只评价这天公开的**仓内结果与实现差额**。

**差额与评价边界。** [完整差异](https://api.github.com/repos/Shark-NLP/CAB/compare/6aab7f81229c94dfdc869247f9b44bff78edb779...0e496969545d5cb7c76b87de56d9d8b7600d0ba4)列 7 个文件：根 README、LM/MLM/SR/Sum/TTS 的文档，以及一个 attention 模块。论文已有四种模式的评价设计；这次新增的是把 FlashAttention 放进其中两种 self-attention 的公开结果，并提供一份调用既有 kernel 库的薄适配器，不新增 cross-attention 结果或 FlashAttention 速度/显存交点。

| 原始证据位置 | 作者观察与边界 |
| --- | --- |
| [精确 LM 任务卡](https://github.com/Shark-NLP/CAB/blob/0e496969545d5cb7c76b87de56d9d8b7600d0ba4/tasks/LM/README.md)及论文表 3(b) | causal self、PG-19/GPT-2、文档 context 8,192，PPL 为 16.02，LongShort 为 15.52。vanilla 无该 LM 项，不能断言与同条件的原始 attention 质量等价或不等价。 |
| [精确 MLM](https://github.com/Shark-NLP/CAB/blob/0e496969545d5cb7c76b87de56d9d8b7600d0ba4/tasks/MLM/README.md)与[精确 SR](https://github.com/Shark-NLP/CAB/blob/0e496969545d5cb7c76b87de56d9d8b7600d0ba4/tasks/SR/README.md)，论文表 3(a) | noncausal self：MLM 在 context 2,048 按 PPL 计 3.26（LongShort 3.38），而 SR 按另一评价量表得 PSNR 21.82、SSIM 0.583。CI 是对任务内指标处理方向并归一后汇总，既不是相对质量百分比，也不是吞吐。 |
| [根 README](https://github.com/Shark-NLP/CAB/blob/0e496969545d5cb7c76b87de56d9d8b7600d0ba4/README.md)与论文 §4.1、附录 D | 论文给通用任务与超参背景，根 README 的旧 efficiency-length 表在该差异中未增 FlashAttention 行。制品未绑定这批新增结果的 kernel 安装版本、实际跑分配置、硬件/精度、batch、seed、训练运行日志或时延/SLO。评价是离线任务指标，输出请求长度、并发和生产 SLO 对此表不适用。 |

**关键反证：公开适配器不能给表格签复现。** [末版适配文件](https://github.com/Shark-NLP/CAB/blob/0e496969545d5cb7c76b87de56d9d8b7600d0ba4/efficient-attention/efficient_attention/modules/flash_attn.py)从 query 生成打包 QKV、调用上游 `FlashSelfAttention`，可设置 causal；不是 FlashAttention kernel 本身。以下是静态可核的问题，不代表作者实际跑分必然使用了这个文件：

- 构造函数建立单个 `Wqkv`，初始化却引用未由该类或[其直接基类](https://github.com/Shark-NLP/CAB/blob/0e496969545d5cb7c76b87de56d9d8b7600d0ba4/efficient-attention/efficient_attention/modules/abstract_attention.py)创建的拆分投影。只按该类源码构造不具备所需属性。
- 约定输出为 `[B,S,E]`，输出投影前却交换 `S`、`E`，使 Linear 的输入末轴变成序列长；若两轴大小不同就不满足该层的 input feature 维度。输入签名上的 padding/独立 K/V 不代表被消费；实现调用只读 query 的打包内容。
- [包初始化](https://github.com/Shark-NLP/CAB/blob/0e496969545d5cb7c76b87de56d9d8b7600d0ba4/efficient-attention/efficient_attention/__init__.py)未导入该新类，新类未用 registry 注册；七文件差异也没有给出替代加载器或运行入口。需要真实跑分 SHA、运行脚本、log 及等价对照，才能连起表格与实现。

**Books 处置：仅报告。** 有意义的是新对照的公布以及对现有评价做静态核验后的具体反证，不采“某结构优于 exact dense”、纯 kernel 导致质量差、或端到端性能结论。原来为何使用近似 attention、exact attention 如何节省 IO 仍用各自条件解释；Ch22/Ch66 不新增基于这些结果的设计判断。

## ChatGLM2：SSE 修订

**日期与身份。** [PR #150 原页](https://github.com/THUDM/ChatGLM2-6B/pull/150)页面元数据给 `2023-07-02T14:10:24Z`、合并 SHA `b519f9a092b06afa1b1b16371abfa69c4540a8c0`。[该小时的公共事件](https://data.gharchive.org/2023-07-02-14.json.gz)过滤旧名 `THUDM/ChatGLM2-6B`：`30143367041` 是 PR #150 的 merged/closed 事件，`30143367071` 是主分支同一 head 的公开 push；两事件 `created_at=2023-07-02T14:10:26Z`，北京 22:10:26。流式修订本体是 [`fcd2d7f4bba1d0138c76440b86b38490d02fdd46`](https://github.com/zai-org/ChatGLM2-6B/commit/fcd2d7f4bba1d0138c76440b86b38490d02fdd46)；`04:38:44Z` 是该提交 Git 时间，与 merge 分开。该条目不是前窗模型仓 `c57e892` 的 prefix 评测修订。

**原问题 → 差额 → 可证明边界。** 维护者报告接口生成完成后客户端才收到整段文本，两份确版的 [旧 `openai_api.py`](https://github.com/zai-org/ChatGLM2-6B/blob/53f0106/openai_api.py) 与 [新 `openai_api.py`](https://github.com/zai-org/ChatGLM2-6B/blob/fcd2d7f4bba1d0138c76440b86b38490d02fdd46/openai_api.py) 证明原来已经对 `model.stream_chat` 做增量迭代，不能解释为新增了模型级 streaming。原路径由应用自己拼 `data` 行和空行，经通用 streaming response 输出；修订让 `EventSourceResponse` 对裸事件负载做封帧、保留增量与 `finish_reason=stop` 帧，并追加 `[DONE]`。非流式 `model.chat`、累积文本的增量提取及模型生成路径不在这次差异内。确版 diff 同时新增无版本约束的 `sse-starlette` 依赖，不能借当前上游版本的默认行为回填 2023 实际运行。

差异验证的是 response/framing 与正常结束约定改变，不独立证明原来在哪一层缓冲，也不证明前后真实 flush 时点、异常 disconnect 行为、客户端兼容性、网关部署或 TTFT/TPOT 改善。手工封帧在其他传输环境可以正常流出，不能从这次修订推断通用框架必然缓冲；模型 yield、ASGI 写出、代理转发、客户端可见应分开观测。本次未运行该历史依赖栈，PR 未提供配对 traces；没有 workload、生成长度、硬件、精度、batch、并发或 SLO 数字可引用。

**Books 处置：已有覆盖。** `PLATFORM-GATEWAY` [Ch62 的观测与容量反馈](../../../../../books/part-06-ai-infrastructure/62-gateway.md#观测与容量反馈)已有从 Gateway 写出到客户端可见的边界，也把最后 token 之后的协议收尾单列。这项 sample 佐证接口局部正确性，不新增调度、模型或性能结论；不改共享正文。
