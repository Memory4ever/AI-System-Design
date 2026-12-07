# 2025-03-28：DeepSeek-V3-0324 路由修订作者证据

## 事件与去重

[官方提交](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/commit/e9b33add76883f293d6bf61f6bd89b497e80e335) `e9b33add76883f293d6bf61f6bd89b497e80e335`，父提交 `500c51d54664c2d53011337cb84b5b353855bced`。实读[官方历史 API](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3-0324/commits/main?p=0) 第 0 页缓存，首条的 `date=2025-03-27T04:01:53.000Z` 即北京时间 **03-27 12:01:53**，下一条父提交题为 `Release DeepSeek-V3-0324`，UTC 03-25 06:58:36。03-24 的 API 模型切换和已有 [03-26 日报的 03-25 部署兼容公告](../../26/README.md#deepseek-v3-0324-部署兼容性公告) 均不重计、不改归属；本次只记自托管参考实现的正确性修订，不重评 V3/V3-0324 家族。

已读完整[作者 `.diff`](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/commit/e9b33add76883f293d6bf61f6bd89b497e80e335.diff)（4,301 B；SHA-256 `50cb98933a33d976745caa4b0e37057d5555cf17ba83d95aedeeb2ef347d19c2`），以及同 SHA [固定路由源码](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/blob/e9b33add76883f293d6bf61f6bd89b497e80e335/modeling_deepseek.py#L420) / [固定配置](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/blob/e9b33add76883f293d6bf61f6bd89b497e80e335/config.json)。只做静态核读。

## 差额、反侧与 Books

- `modeling_deepseek.py` 的 `MoEGate.forward` 在推理 `noaux_tc` 先算 sigmoid，加入 `e_score_correction_bias` 得选择分；各组按组内最高两项选择分之和排名，选出组后才做专家 Top-k。补丁只把组外候选填充值从 `0.0` 改为 `-inf`。旧零值能排在组内负修正分前，也会与零分打平；sigmoid 非负不代表加偏置后仍非负。新值在至少有 `k` 个有限的组内选择分时排除组外专家，未定义组内不够或非有限分数的通用兜底。固定配置 256 个 routed experts 均分 8 组，保留 4 组共 128 席，`k=8`；这是容量可行性，不是实测分数分布。
- 最终按新选出的专家 ID 从**未加修正的 sigmoid 分数** `gather` 混合权重，继续沿原归一与缩放公式；若集合变了，实际参与混合的值也可能变。另有 `aux_loss_alpha`、`seq_aux`、`pretraining_tp` 的配置与相应引用清理；整个 diff 只有 `config.json`、`configuration_deepseek.py` 和 `modeling_deepseek.py`，无权重文件变化。它不支持对已发布权重的重训、实际误路由频率、质量、吞吐、托管 API 或其他 serving 后端的判断；未运行模型或 benchmark。
- **Books：仅报告，独立原件及处置通过，待回读日报投影。** [分项回执](INDEPENDENT.md#medha-修后与两处机构原件)确认该反例不引入新策略或发布合同。`MODEL-MOE` [Ch21 负载偏置段](../../../../../books/part-02-model/21-moe.md#global-balance局部负载与训练动态分别观测) 已说明偏置改变支持集、未加偏置分数负责混合；[Ch21 执行准入段](../../../../../books/part-02-model/21-moe.md#前向准入与反向保留改变的是不同贡献) 讲 Top-k **之后**的容量准入，不等于这里的组外候选在 Top-k **之前**的排除。当前差额是给该分责一条固定版本的数值反例，不说现文已经讲了 `0/-inf`。`TRAIN-CHECKPOINT` [Ch35 部署交接](../../../../../books/part-04-training-system/35-checkpoint.md#deployment-artifact-的完整交接契约) 已明确权重、模块语义、runtime 及路由所有权共同绑定，并要求固定输入数值/质量回归/request smoke；这条 diff 不改变发布合同，也不支持通信 owner 的新结论。不申请 Books 写位。
