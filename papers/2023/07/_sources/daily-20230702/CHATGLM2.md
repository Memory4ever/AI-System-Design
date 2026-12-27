# ChatGLM2-6B：prefix evaluation 修订的确版差额和日界

归档：[2023-07-02 Daily §5](../../02/README.md#5-缺口与下一步)。这是原作者公开模型仓的代码修订，不是论文、不另算材料家族，也不是 07-04 微调脚本发布。技术差额可以复核，公开日尚未判定，因此不入本日候选，不评分或采用到 Books。

## 身份与直接差额

- 作者仓：`zai-org/chatglm2-6b`（历史 URL 为 `THUDM/chatglm2-6b`）。[精确修订 `c57e892806dfe383cd5caf09719628788fe96379`](https://huggingface.co/zai-org/chatglm2-6b/commit/c57e892806dfe383cd5caf09719628788fe96379)，父版本 [`fc442f7e7cf3ac073433cef0f301b4744c25edb6`](https://huggingface.co/zai-org/chatglm2-6b/commit/fc442f7e7cf3ac073433cef0f301b4744c25edb6)。两份确版原文件直接对读，仅 `modeling_chatglm.py` 的 `ChatGLMModel.forward` 中 prefix 初始化与 mask 构造顺序有差额；父提交之前的 `use_cache` 修改不是本次新增。
- [父版本 `ChatGLMModel.forward`](https://huggingface.co/zai-org/chatglm2-6b/blob/fc442f7e7cf3ac073433cef0f301b4744c25edb6/modeling_chatglm.py#L803) 先决定是否生成 `full_attention_mask`，再把 learned prefix 物化为逐层历史 K/V。若没有现成的 `past_key_values`、当前是多 token 且需显式 padding mask，旧版 `get_masks` 只知道当前 token 数，看不到之后拼进 key 轴的 prefix 列。若没有 padding 且没传完整 mask，旧版可能根本不构造 mask；[确版 `CoreAttention`](https://huggingface.co/zai-org/chatglm2-6b/blob/c57e892806dfe383cd5caf09719628788fe96379/modeling_chatglm.py#L218) 只在无显式 mask 且 query、key 长度相等时走隐式 causal 分支，不能把此分支套到接入 prefix 后的不等长 prefill。
- [子版本 `forward`](https://huggingface.co/zai-org/chatglm2-6b/blob/c57e892806dfe383cd5caf09719628788fe96379/modeling_chatglm.py#L803) 在配置 `pre_seq_len` 时，先在无历史状态的调用构造 prefix K/V，再只对传入的二维 `attention_mask` 前补可见列，之后才按实际 past length 构造完整 mask。[构造器 `get_masks`](https://huggingface.co/zai-org/chatglm2-6b/blob/c57e892806dfe383cd5caf09719628788fe96379/modeling_chatglm.py#L674) 把可读的历史列接到当前 token 的三角可见域左侧，并施加 padding；[`SelfAttention`](https://huggingface.co/zai-org/chatglm2-6b/blob/c57e892806dfe383cd5caf09719628788fe96379/modeling_chatglm.py#L409) 也在真实 K/V 的序列轴前拼同一份历史。已有 `past_key_values` 时不会重新生成 prefix K/V；调用方已经传入的 `full_attention_mask` 不由此分支重建。
- 静态示例：prefix 长度 2、当前 token 数 3，在新路径由源码推得 key 列为 `[p0,p1,x0,x1,x2]`，不考虑 padding 时，三个 query 的允许列分别是前 3、4、5 列。旧版若对三枚当前 token 提前建 mask，只有 3 个 key 列，随后实际 attention 读取 5 列；旧版若跳过建 mask，又不能依赖等长分支兜底。结论限已启用 prefix 的这份实现及所列调用条件；这只是确版源码的形状与可见性推导，未运行模型，也没有发布前后评测或吞吐数据。不能据此断言所有评测作废、权重更新、现行版本存在该问题或这是一种新的 PEFT 方法。

## 公开日界

| 可取得的原始记录 | 原值与北京时间 | 能证明什么 |
| --- | --- | --- |
| [作者模型仓主线历史 JSON](https://huggingface.co/api/models/zai-org/chatglm2-6b/commits/main)及[文件历史](https://huggingface.co/zai-org/chatglm2-6b/commits/main/modeling_chatglm.py) | 精确 SHA 的 `date=2023-07-01T13:03:32.000Z`，换算北京 07-01 21:03:32。父提交原值为 `2023-06-29T11:59:20.000Z`。 | 现在可查到的 Git 修订身份、排序和历史提交日期；不是另一个独立的上传或主分支可见时间字段。 |
| [旧作者主页前置回放](https://web.archive.org/web/20230630010829id_/https://huggingface.co/THUDM/chatglm2-6b) | 捕获 `2023-06-30T01:08:29Z`＝北京 06-30 09:08:29。页面数据 `lastModified=2023-06-29T11:59:20.000Z`，与 `fc442f7` 的 API 历史匹配。 | 仓当时已公开，回放仍显示父版本对应的时间；不能限定子版本具体上线日期。 |
| [旧作者主页后置回放](https://web.archive.org/web/20230705071028id_/https://huggingface.co/THUDM/chatglm2-6b) | 捕获 `2023-07-05T07:10:28Z`＝北京 07-05 15:10:28。页面数据 `lastModified=2023-07-04T06:22:23.000Z`，与 API 的后继 `31d45da` 一致。 | 07-05 时已有后继对应的可见仓状态，仍无法把 `c57e892` 的上线约束到 07-01 24:00 前。 |

[旧 THUDM 路径 CDX](https://web.archive.org/cdx/search/cdx?url=huggingface.co%2FTHUDM%2Fchatglm2-6b%2A&from=20230630&to=20230705&output=json&filter=statuscode:200) 的近窗有效快照只见上述前后两个主页，未发现同日文件或提交回放。官方 [ChatGLM2-6B README](https://github.com/zai-org/ChatGLM2-6B#更新信息) 仅能独立定位 07-04 的 P-Tuning v2 和全参数微调脚本，不证明这项 mask 修订的公开日。接受的补证是带此 SHA 的同日公开分支/文件回放、有明确时区的公开部署或推送记录、或可核验且同时发布该精确版本的作者公告。仅同日提及整个模型、Git 时间或后继发布日期不够。

## Books 判断与复核范围

若日界成立且独立复核同意准入，按纠错信号深入审阅。先对照 `MODEL-KV-CACHE` [Ch19 的 Prefill 与 Decode](../../../../../books/part-02-model/19-kv-cache.md#prefill-与-decode-怎样写-cache)（已有普通 token 写入与读取域），以及 `TRAIN-LORA` [Ch30 的虚拟 K/V](../../../../../books/part-04-training-system/30-lora.md#prompt像素输入与虚拟-kv)（已有 prefix 作为适配状态、运行时读取与资产约束）。本例潜在差额是显式 mask 的列布局必须与包含虚拟 K/V 的真实 key 轴对齐，并非重新归属 prefix tuning 原理。是否补一个实现反例由主会话在证据与归属通过后决定。本文件不请求写书，也不代独立复核签字。
