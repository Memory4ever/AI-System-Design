# 2025-08-09 Daily：标准证据

窗口 2025-08-08 BJT。以下为作者对首批六个[独立准入通过项](CALIBRATION.md#独立准入回执)的实际 v1 原件审阅；它不是独立证据验收。arXiv 日期采用 [08-08 CS 公告](https://web.archive.org/web/20250808130441id_/https://arxiv.org/list/cs/new)的 New 项，不将论文 PDF 标签或 submission history 当公开日期。只查必要段，未运行或下载复现包；无 Books 写入。

## 04853 OPTQ/Qronos · 6

[v1 §1.3、§3.1–3.2、§4.1–4.2、§5](https://arxiv.org/html/2508.04853v1)。问题是给一层一个输出通道的量化重构界：固定校准矩阵的行是样本/Token，列是输入特征；目标不是端到端困惑度。定理 3 在均匀无限格、确定性舍入且正阻尼下，同时界定校准输出偏差和阻尼加权的权重偏差。Remark 4 在列一般位置下用尾部最小奇异值解释特征列按范数从大到小的启发式，不证明任意矩阵最优顺序；Corollary 5/Remarks 6–7 给小阻尼可改善相对独立舍入的最坏界、大阻尼退回近似独立舍入的边界，不据此选通用固定值。§4 的逐坐标概率界另用无偏随机舍入，不能写成生产 GPTQ 确定性位宽保证。对 Qronos，Proposition 21 与相邻比较的可用结论仅为：显式用原激活目标、已量化前缀产生的激活做拟合，初始不匹配项由原始残差换成两次正交投影后的残差；不能比较实际舍入结果的逐例优劣，也不采用展开式中的精确系数作实施规则。处置建议：仅报告理论边界；不把数值界写成 Ch49 的部署保证。

## 05078 Align-LoRA · 5

[v1 §4.1 表 2/3、§5.1–5.2 表 4/5、附录 E.2/E.3 与 F](https://arxiv.org/html/2508.05078v1)。实验 2 用 Flanv2 十类任务训练、BBH 测域外，单 adapter 升 rank 匹配的是可训参数量而非相同名义 rank，例如 Qwen2.5 表 3 的 rank 10 单 LoRA 对 HydraLoRA/R-LoRA 的 rank 4 均为 0.25%；7B 指标 49.51 对 49.12/49.51，M-LoRA 49.74、0.22%，不能写成简单项全面胜。实验 3 另外用五任务→BBH 和八任务域内测试，把训练时 KL/MK-MMD 加在下投影的表示上，不在推理中加入路由模块。附录 F 的对齐组 dropout 0.1、其余 0.2，实验也不统一适配投影位置（表 2 只 q/v，其他实验按附录的组件设置）；正文不足以把全部收益归因于对齐损失，或推出长期互斥任务不需隔离。建议仅报告；复用决策是先对齐参数/任务预算，单 adapter 作为基线，不能替代 Ch30 的任务冲突和隔离选择。

## 05298 GhostShell · 6

[v1 §3.1、§4.1、§4.2.3、§5](https://arxiv.org/html/2508.05298v1)限非操作架构、比较口径、权限与局限。[v1](https://arxiv.org/abs/2508.05298v1)与[v2](https://arxiv.org/abs/2508.05298v2)题名、作者族及 comments 相符；v1/v2 history 分别标 08-07 11:55:46Z 和 08-08 04:36:40Z，两者都是收稿记录；没有找到这份报告号对应的公告前独立公开原件，不用报告号的 8/7 回填首公开，也不判断两版字节相同。[独立读回](REVIEW_20261123.md)后定点复核表 3：随文定义为模型响应到首动作启动，顺序 80 / 5,290 ms、并行 90 / 3,570 ms；条件终止 320 ms / 无原生时延，事件终止两侧无时延，后两项原生未完成。正文 40×/66×的顺序归属和表行反向，不重算或采用倍率。流式表示能与执行重叠；比较也改变 schema，未配对权限门、确认、幂等、回滚及成本。只保首动作口径与权限缺证，不引用控制说明、危险动作或实现包，不作为 Ch78/Ch26 的生产安全证据。

## 05387 Echo · 6

[v1 §2.2、§3.1–3.2，Fig. 2](https://arxiv.org/html/2508.05387v1)。把 rollout 与训练放到不同资源池，同步由调用方携带策略版本并在刷新后提供采样；异步回放用带版本轨迹和阈值触发同步，触发阈值不是每条缓冲轨迹在消费时的硬时效证明。三个收敛实验同用 GRPO 和同任务 hyperparameters，但采样内容不是配对同一轨迹，比较的是曲线按训练/actor step 的接近，且 Echo 只跑每步同步的 Sequential。Verl 是 8×A100；Echo 是 4×A100 训练、3×5090+3×M4 Pro 推理，不能读成等硬件资源或已经测净吞吐/成本。表 1–3 的部分端点是 Echo 后训练模型与不同基础模型对比，不是跨框架隔离收益。建议仅报告：验证的是同步拆池在所测任务里的可行性，异步 lag、吞吐与收敛需要分别实测，不能由曲线替代。

## 05545 PRvL · 5

[v1 §IV–VI，尤其 §V-A/§V-C、§VI-C/VI-D/VI-H](https://arxiv.org/html/2508.05545v1)仅防护评价。AI4Privacy 系列主要是合成语境和标注，另有语言/领域留出；Span-Correct 与 Label-Exact 分开，报告错标签与插入/删除；SPriV 是残留标注敏感 token 除以**输出总 token**，不是漏实体率或零泄漏承诺。过遮盖的 BERT-NER 在转移实验仍可有偏低 SPriV，故必须同时看 span precision/recall、标签与结构保真；ROUGE/BLEU 不替代实体错误。训练 GPU 时间使用两块 48GB RTX 6000，推理曲线是产生 150 token 的平均时延，不是对固定文档负载的完整服务成本，RAG 开销不得自动算在同口径；不同适配策略的名次也不等于跨场景选择。建议仅报告合成基准的可复核门限组合，不建立生产放行保证。

## 04753 InfoQ · 5

[v1 §3–5、附录 A/B](https://arxiv.org/html/2508.04753v1)。搜索前固定 8-bit 参照；每个可量化层×位宽（分权重/激活设置）单独扰动后前向收集下游 observer 的绝对 SMI 变化。SMI 是随机一维投影的代理，正文说明可用 KSG；输入侧用预训练 DINOv2 的有损图像表征，标签侧依赖分类标签。observer 用低位扰动对最终 top-1 下降的相关性选；不是直接估全维 MI，也不替未入候选的算子或位宽评分。Eq. 4 以 8-bit 观察总量归一化并含低位惩罚；Eq. 5 在 size/BitOps 预算加总逐层权重/激活代理分数，忽略同时扰动交互，优化的是代理而非全局真实损失。附录 B 验证去掉 SMI 的原始位宽惩罚基线更差；§5 的直接 PTQ 对照是 ImageNet ResNet，与后续 QAT 分开，搜索要逐对前向而非一次。可迁移的是测试“局部误差评分是否把预算用错”的选择；若 observer/标签代理不可靠或多层耦合改变排序，应退回原局部敏感度并在相同预算上验证。未建立 LLM 或实际后端效益证据，仅报告。

首批段落各自保留原证据建议；续跑后的现有 Books 正文对读与有效处置以[正式报告 §4](../../09/README.md#4-证据与知识整合)为准。不是仅报告授权。

## Qwen3 2507 四卡 1M 部署更新 · 6

[News](https://github.com/QwenLM/Qwen3#news)列四个既有 235B/30B Instruct/Thinking 模型，版本卡的同日提交和精确 SHA 见[来源表](SOURCE.md#机构定点gpt-5-与-qwen)。作者在本次续跑实际 GET 四张固定 raw 卡；独立复核端实读其中 235B Instruct 与两个 30B，235B Thinking 的 raw 在该端未读通。作者重开 [235B Thinking 固定原卡](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/raw/ddee1c5fb2c5406e8315f8a6d47214c74349e15b/README.md)的两种 backend、Long-Context Performance 及[同 SHA 的 config_1m](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/raw/ddee1c5fb2c5406e8315f8a6d47214c74349e15b/config_1m.json)：存在 `dual_chunk_attention_config`，该文件的 `max_position_embeddings` 仍为 262144。四卡同样区分原生 262,144 和显式 DCA 扩展，参考 vLLM/SGLang 路径的 1,010,000 是配置上限，不是每个引擎或每种部署的自动支持。

作者 RULER Full/Sparse 两列均启 DCA，差异是稀疏化对照，非有无外推机制。235B Thinking 每长度 260 个样本/13 个子任务；文本合成检索/受控长度不能证明真实长文全任务一致。235B 约 1000 GB、30B 约 240 GB 是厂商总体容量估计，含权重、KV 与 activation，不代表单节点、固定并发、实测 p99 或净速度。不下载权重、不启动引擎、不把兼容更新定作新算法。Books owner 和处置见正式报告。

## MiMo-VL 2508 发布说明 · 5

[c796336](https://github.com/XiaomiMiMo/MiMo-VL/commit/c7963363006766f941115a457d9bdee807918e0d)只增 README 84 行，提交为 08-08 12:12:21Z；以该公开发布说明为事件。作者实开 [SFT 固定卡](https://huggingface.co/XiaomiMiMo/MiMo-VL-7B-SFT-2508/raw/78ec6fab8af079cb2e962a550665cb95f0d876c0/README.md)与 [RL 固定卡](https://huggingface.co/XiaomiMiMo/MiMo-VL-7B-RL-2508/raw/519302b4b9c456e9ca6295de22d1077699d814c6/README.md)的 Thinking Control 段，实际以查询末尾附加 `/no_think` 为输入约定；独立复核另确认后面不能放媒体，不能读成服务 API 的 `no_think` 字段或硬停止内部推理。卡和公告声称 100%/99.84%，未给本命题可用的成功率分母、失败切片、固定模型模式反事实或端到端时延；只采用厂商公开输入行为，不采用成功率、质量因果或服务可靠性。

官方晚些时候指向两张模型卡，与 08-07 UTC 早期 repo 上传同时存在；上传戳不证明当时权重已公开，不把公告与权重事件强行同日。未读控制实现、不执行。Books owner 和处置见正式报告。

## ERNIE #1098 checkpoint 转换变更 · 5

[PR](https://github.com/PaddlePaddle/ERNIE/pull/1098)与其[原始补丁](https://github.com/PaddlePaddle/ERNIE/pull/1098.patch)区分创建和合入；前次实读 API、这次独立复核均定位 `2025-08-08T01:36:11Z`、`develop`、`convert_ckpt.py` 单文件 119 增/50 删。续跑实读补丁中的三道输入守卫：`mp_degree==1`、`moe_sharding_degree==1`、`ep_degree==sharding_degree`。消费是 pre-training checkpoint 转换脚本，不是 serving loader：按 `pp_degree` 选择带 PP 的文件名/元数据或非 PP 的 shard 与 `tp00_pp00`，从实际 `pdopt` 的 `master_weights` 取得目标 tensor，映射原/当前结构名，按 shard 解释 expert identity，形状越过片段时依赖 `param_meta`。基于 shard 的专家编号公式在旧代码已存在；差额是它在新文件/结构名映射中的作用和拒绝边界，不是发明新 GP/EP 编号或支持任意源拓扑。没有运行、续训对照、稳定发布或推理服务证据。Books owner 和处置见正式报告。
