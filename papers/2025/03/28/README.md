# Daily Research — 2025-03-28

**规范：** V3
**窗口：** 2025-03-27 ～ 2025-03-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:38:57+08:00

## 1. 结论

恢复官方 03-27 CS 日榜 675 个独立 arXiv ID、CV/LG/IR 当日新榜及其他分类实际日期切片。35 个家族条目已完成独立验收：22 项标准、13 项深入，31 项仅报告、3 项已有覆盖、1 项整合。DeepSeek 路由修订不重评原家族；Anthropic Tracing 的固定提示对齐不等于扰动后仍忠实，Ch5 已有覆盖。Adrenaline 在 Ch55 的唯一整合段已通过独立 POST；来源边界见 §5 终态保留项。

## 2. 来源覆盖

过程见[实际入口与停止点](../_sources/daily-20250328/SOURCES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 近窗 Research 回放、RSS 03-25～31、Zendesk 原文、Agents SDK v0.0.7 tag/PyPI | 已检查 | SDK 当窗已收，Zendesk 贡献排除；RSS 不代表全历史页面 |
| SRC-ANTHROPIC | 近窗 Research/News/Engineering 实际回放；[News 同 slug 原 `publishedOn`](../_sources/daily-20250328/SOURCES.md#anthropic-tracing-日期恢复)折北京 03-27 17:16，作者导读明确同发方法与案例两篇；另查带时官视频、Economic Index。 | 已检查 | 只限已见入口与具名材料；视频在窗外，不替官宣定日。联合发布已获独立验收。 |
| SRC-GOOGLE-AI | DeepMind Research 与 Google pubs 回放、Gemini 2.5 和 QuestBench 时钟 | 受阻 | 两具名项在窗外；历史逐日 Google publications 分量隔离 |
| SRC-META-AI | Research 回放与官方索引 p8/p9；CO3D 同数据 2021 原件在先 | 受阻 | 不用目录卡代 release；旧 FAIR 目录隔离 |
| SRC-QWEN | 官博及原主页 03-24～28、CS #106、报告与 HF 历史 | 已检查 | Omni 官博与报告当窗；更早仓库修订的当时公开性按 §5 隔离 |
| SRC-DEEPSEEK | 官网近窗快照、API 01-20/03-24/05-28 夹窗、V3-0324 原公告及[固定路由修订](../_sources/daily-20250328/DEEPSEEK_REVISION.md) | 已检查 | 本窗只保 03-27 参考实现修订；不重报 V3，不据此签独立历史研究目录 |
| SRC-MOONSHOT | [现行 Kimi Platform Blog](https://platform.kimi.com/blog) 实读 03-03 Moonlight/Muon→04-07 价格调整的相邻卡与原文；官方仓及 Kimi-VL 固定历史 | 已检查 | 可见历史卡无 03-27 项，Kimi-VL 为 04-09；不当作当年实时目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问、不替代 | 受阻 | 仅用户改变授权重开 |
| SRC-ZAI | 历史 Research availability、现行 Release Notes、GLM-4 官方原仓 | 受阻 | 04-14 模型不纳入；本窗旧研究目录缺 |
| SRC-BYTEDANCE-SEED | [官方 2025 论文 API token 20（15 条）和博客 token 0（17 条）](../_sources/daily-20250328/SOURCES.md#seed-年度-api-与停止点)，另查 Research/Frontier Research 与具名原仓 | 已检查 | 两个实读升序切片均跨 03-27、无当窗卡；不以此证明历史全站无发布 |
| SRC-BAIDU-ERNIE | 06-30 技术博客定位、04-10 yiyan 回放、Paddle 和厂商原发 | 受阻 | 03-16 与 04-25 模型在窗外；本窗历史目录缺 |
| SRC-XIAOMI-MIMO | 官方仓、MiMo-7B-Base 固定创建时间及 v1 报告 | 不适用 | 模型登记从北京时间 04-30 起，本窗未有 MiMo 技术源 |
| SRC-MINIMAX | 旧中文 News 回放、英文与中文 Blog/Agent 入口及 Speech 02 原件 | 受阻 | Speech 02 为 05-15；旧本窗技术/Agent 列表不可见 |
| SRC-ARXIV | [03-27 CS/CV/LG/IR 新榜与四组定向](../_sources/daily-20250328/DISCOVERY.md#主线定向补检)；[DC/AR/PL/MA/OS 同日 recent 完整、RO 23/32](../_sources/daily-20250328/SOURCES.md#分类原榜与机构入口补验) | 已检查 | recent 非 Replacement；CL/AI/PF、RO 尾只用正式 CS Subjects，独立验证限上述切片和具名样本 |
| SRC-OPENREVIEW | [LogQuant 具名触发](../_sources/daily-20250328/SOURCES.md#具名触发收口)，两个 forum 定点，作者二月正文可读 | 已检查 | 论文核心及对照去重，workshop 固定具体版本仍隔离 |
| 表外：[Wayve](https://wayve.ai/thinking/gaia-2/) | [03-26 官页/Drive 与 arXiv v1](../_sources/daily-20250328/BATCH3.md) 原件对照 | 已检查 | 早已披露同架构；Fig. 13 分母差异，不采用数值 |

## 3. 候选与判断

下表 35 项均经独立验收；日期按本窗公开事件，不以投稿日代替。重要修订按原家族记录，不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [#45 Cross-Tokenizer Distillation v1](https://arxiv.org/abs/2503.20083v1) | 2025-03-27 | 近似条件似然将蒸馏和 teacher/student 共享 token 边界解耦；2+2+2=6 | 标准完成 | 仅报告：近似目标与配方边界 |
| [#91 Maya v1](https://arxiv.org/abs/2503.20191v1) | 2025-03-27 | 在训练框架与设备之间模拟设备调用，避开手写工作负载；2+2+2=6 | 标准完成 | 仅报告：模拟校准与配置搜索的局部对照 |
| [#106 Qwen2.5-Omni v1 / 官发](https://arxiv.org/pdf/2503.20215v1) | 2025-03-27 | 时间对齐的流式输入与 Thinker/Talker 文本、语音按职责分流；3+2+2=7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的块 renderer 与有界右看 |
| [#133 L4 v1](https://arxiv.org/abs/2503.20263v1) | 2025-03-27 | 跨作业、节点及迭代信号服务训练故障日志定位；2+2+2=6 | 标准完成 | 仅报告：作者平台的历史诊断条件 |
| [#188 MoLe-VLA v1](https://arxiv.org/abs/2503.20384v1) | 2025-03-27 | 机器人状态驱动选择 Transformer 层，配内部蒸馏；2+2+2=6 | 标准完成 | 仅报告：局部算力/控制质量对照 |
| [#250 Adrenaline v1](https://arxiv.org/abs/2503.20552v1) | 2025-03-27 | 利用预填充侧空闲资源卸载 decode attention，优化分离后两侧受限维度；3+2+2=7 | 深入完成 | 整合：INFER-PD-DISAGGREGATION [Ch55 阶段专用硬件与可改派余量](../../../../books/part-05-inference-system/55-pd-disaggregation.md#阶段专用硬件与可改派余量)，唯一段 POST 通过 |
| [#342 Understanding R1-Zero-Like Training v1](https://arxiv.org/abs/2503.20783v1) | 2025-03-27 | 分辨基座已有行为与 GRPO 目标偏向，重新比较推理长度与准确率；3+2+3=8 | 深入完成 | 已有覆盖：TRAIN-GRPO [Ch33 的分母与 DAPO 分账](../../../../books/part-04-training-system/33-grpo.md#dapo-之后各分支继续修改不同约束) |
| [#13 ACVUBench v1](https://arxiv.org/html/2503.19951v1) | 2025-03-27 | 用同模型缺模态对照检验只视频评价；2+2+2=6 | 标准完成 | 仅报告：特定视听协议 |
| [#97 Open Deep Search v1](https://arxiv.org/html/2503.20201v1) | 2025-03-27 | 同模型检索使单跳提高而多跳反退；2+2+2=6 | 标准完成 | 仅报告：受限检索消融 |
| [#332 MCTS-RAG v1](https://arxiv.org/html/2503.20757v1) | 2025-03-27 | 分开比较两种检索动作与 rollout 预算；2+2+2=6 | 标准完成 | 仅报告：局部搜索预算 |
| [#345 Mobile-MMLU v1](https://arxiv.org/html/2503.20786v1) | 2025-03-27 | 固定正确选项位置与随机重排暴露标签依赖；2+2+2=6 | 标准完成 | 仅报告：具体选项协议 |
| [OpenAI Agents SDK v0.0.7](https://github.com/openai/openai-agents-python/releases/tag/v0.0.7) | 2025-03-27 | MCP 目录发现与工具循环预防；2+2+2=6（纠错定点深入） | 深入完成 | 仅报告：SDK 发行行为 |
| [#472 Medha v2](https://arxiv.org/html/2409.17264v2) | 2025-03-27 | 重要修订、不重复评分：混合流量等 GPU 的 2D/3D 比较 | 深入完成 | 仅报告：具体 SPP/KVP 工作点 |
| [#585 Draft Distillation v2](https://arxiv.org/html/2503.07807v2) | 2025-03-27 | 重要修订、不重复评分：新增较大推理目标的 draft 接受率对照 | 深入完成 | 仅报告：新增推理任务端点 |
| [#635 Flow/RBF v2](https://arxiv.org/html/2503.19385v2) | 2025-03-27 | 重要修订、不重复评分：使 SMC 基线的 resampling 条件可区分 | 深入完成 | 仅报告：基线复算口径 |
| [#41 Adaptive Orchestration v1](https://arxiv.org/html/2503.20074v1) | 2025-03-27 | 成本优先池与容量 fallback 分开计量；2+2+2=6 | 标准完成 | 仅报告：异构后端的有限压测 |
| [#121 Unconditional Priors Matter v1](https://arxiv.org/html/2503.20240v1) | 2025-03-27 | 替换 CFG 无条件支路并保留微调条件路；2+2+2=6 | 标准完成 | 仅报告：局部去噪支路替换 |
| [#137 ViLBench v1](https://arxiv.org/html/2503.20271v1) | 2025-03-27 | 由固定候选池分离视觉推理器和过程判分；2+2+2=6 | 标准完成 | 仅报告：任务维度及 BoN 预算反侧 |
| [#167 Dynamic Pyramid Network v1](https://arxiv.org/html/2503.20322v1) | 2025-03-27 | 在多层视觉 token 流中按样本选择池化比例；2+2+2=6 | 标准完成 | 仅报告：训练后池化工作点 |
| [#186 UB-Mesh v1](https://arxiv.org/html/2503.20377v1) | 2025-03-27 | 按训练通信局部性共设计直连、路由与并行组；3+2+2=7 | 深入完成 | 仅报告：作者平台拓扑估算 |
| [#245 Parallel Decoding v1](https://arxiv.org/html/2503.20533v1) | 2025-03-27 | 预先标记可并行分支，在一条序列中隔离注意力后合回；2+2+2=6 | 标准完成 | 仅报告：受控分支并行 |
| [#323 RAPM v1](https://arxiv.org/html/2503.20744v1) | 2025-03-27 | 单卡 distillation 匹配教师相对和绝对轨迹位置；2+2+2=6 | 标准完成 | 仅报告：区分训练卡数和推理步数 |
| [#324 MATHGLANCE v1](https://arxiv.org/html/2503.20745v1) | 2025-03-27 | 从完整数学问答拆出几何感知与定位；2+2+2=6 | 标准完成 | 仅报告：限定的图形扰动证据 |
| [#55 HM-Diffuser v1](https://arxiv.org/html/2503.20102v1) | 2025-03-27 | 分别扩大训练轨迹支持和跨尺度规划范围；2+2+2=6 | 标准完成 | 仅报告：特定对照、预算与反侧 |
| [#67 TheoryCoder v1](https://arxiv.org/html/2503.20124v1) | 2025-03-27 | 合成可执行 transition 并交给双层规划器消费；2+2+2=6 | 标准完成 | 仅报告：特定对照、预算与反侧 |
| [#179 Self-ReS v1](https://arxiv.org/html/2503.20362v1) | 2025-03-27 | 查询相关的浅层读数跨独立反射路径选高相关视觉 token；2+2+2=6 | 标准完成 | 仅报告：特定对照、预算与反侧 |
| [#202 Latent Beam Diffusion v1](https://arxiv.org/html/2503.20429v1) | 2025-03-27 | 按历史和提示对 latent 路径排名而非独立选图；2+2+2=6 | 标准完成 | 仅报告：特定对照、预算与反侧 |
| [#221 DiffLens v1](https://arxiv.org/html/2503.20483v1) | 2025-03-27 | 用干预后的生成分布验证有限偏差审计；2+2+2=6 | 标准完成 | 仅报告：特定对照、预算与反侧 |
| [#231 MLLM-Selector v1](https://arxiv.org/html/2503.20502v1) | 2025-03-27 | 用 seed 模型评分并跨分数排名分桶抽样，而非按语义聚类；2+2+2=6 | 标准完成 | 仅报告：特定对照、预算与反侧 |
| [#278 Model Merging for Long-to-Short v1](https://arxiv.org/html/2503.20641v1) | 2025-03-27 | 以快慢 checkpoint 合并改变长度/正确率取舍；2+2+2=6 | 标准完成 | 仅报告：特定对照、预算与反侧 |
| [#460 SGDRC v3](https://arxiv.org/html/2407.13996v3) | 2025-03-27 | 共驻状态改变张量所用布局，中间读依赖实际生产布局；重要修订，不重复评分 | 深入完成 | 仅报告：有限 DNN 平台，Ch54 已区分实际布局状态和重分区 |
| [#465 MagicDec v4](https://arxiv.org/html/2408.11049v4) | 2025-03-27 | 固定与查询相关草稿 KV 选择的回本条件不同；重要修订，不重复评分 | 深入完成 | 仅报告：局部负载与分后端计时，Ch48 已按实际提交进展计费 |
| [#471 Relevance Judgments v2](https://arxiv.org/html/2409.15133v2) | 2025-03-27 | 形式化固定不完整 qrels 下的计分最优性，不假定预训练含标签；重要修订，不重复评分 | 深入完成 | 仅报告：限定 IR 评价推论，Ch66 已分 reference 资格与同源循环 |
| [DeepSeek-V3-0324 参考实现 `e9b33ad`](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/commit/e9b33add76883f293d6bf61f6bd89b497e80e335) | 2025-03-27 | 组外专家的选择分由填零改为负无穷，修复加偏置后负分可被组外候选压过；重要修订，不重复评分 | 深入完成 | 仅报告：固定版本的选组约束修复；不改变 Ch21 的选择与混合分责 |
| [Anthropic Tracing 联合发布](https://www.anthropic.com/research/tracing-thoughts-language-model) | 2025-03-27 | 用局部替代图提出可检验的计算路径，再由原模型扰动和 Haiku 案例限定因果证据；3+2+2=7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 Faithfulness Budget](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#解释模型也有自己的-faithfulness-budget) |

## 4. 证据与知识整合

### [#45 Cross-Tokenizer Distillation v1](https://arxiv.org/abs/2503.20083v1)

[v1 §3/§4/§7](https://arxiv.org/html/2503.20083v1) 把同一字符串切到对齐片段，只匹配首尾分词偏差估计都低于门槛的条件似然。§3.1 Fig. 2 以末 token 的隐含排除集合和语料 unigram 频率近似，稀疏表可预计算；低估某事件差异或阈值太严都会改变保留的蒸馏支持，不是精确分布投影。§4 Tables 1–2 的 Gemma 2/Llama 3.2 同骨干迁移与同词表 ensemble 分开；Table 3 的 OpenMath2 8B→Gemma 2 2B、GSM8K/MATH 零样本 CoT 则是跨模型，`ALM+SFT` 比 SFT 平均多 1.3 个百分点，并非纯 ALM 在所有设置最好。Byte 路径为更长 token 序列、训练全模型和额外 hidden 蒸馏，算力口径不拼。仅报告：Ch11「跨词表监督需要重新定义概率事件」已有事件身份与近似残差边界，这个有限配方不替代统一概率合同。

### [#91 Maya v1](https://arxiv.org/abs/2503.20191v1)

[v1 §4.1–4.3、§7.2/7.4](https://arxiv.org/html/2503.20191v1#S4) 的 emulator 跑原训练代码和记录张量/发射，按 communicator ID 与序号拼 collective；不在设备执行的 kernel 计时来自校准模型和离散事件模拟，不能把 emulator 的 host wall time 当训练时间。§7.2 Figures 6/7/10：GPT3 配置中 Fig. 10 的 8 V100 有约 65% 在 1% 误差内，64 H100 约 90% 在 10% 内，非普遍低于 5%；Fig. 7 的配置相对成本使用真实部署作比较，勿与模拟搜索成本合并。16K H100 是 emulation，只保 8 个 PP 代表 worker，用先验去重；不实跑训练、恢复或 16K 网络。仅报告：Ch36「并行策略的目标不能停在最短单步时间」不变，保 Maya 采样与硬件校准边界。

### [#106 Qwen2.5-Omni v1 / 官发](https://arxiv.org/pdf/2503.20215v1)

[v1 §2.2–2.4 Figures 3–4](https://arxiv.org/html/2503.20215v1#S2) 将音频与可变帧率视频按实际时间交织，TMRoPE 共用每 40ms 一个 temporal ID 的时钟，视觉保 H/W，不能当固定 FPS 偏移。Thinker 出文本；Talker 同时读取高层表征和已采样文本 token 的 embedding，输出语音码，不要求字级同步，也不是两个完全独立采样器。音频 encoder 用 2 秒块，输入 chunk、首个语音 token 和首个 waveform 不同；DiT 的四块窗口含两块左看和一块右看，接 BigVGAN，所谓 streaming 并不等零缓冲。§5.2 Tables 9–10 是以文本为主的语音 WER/SIM/NMOS（含语音优化与单说话人适配配置），不验相同服务负载下首包延迟或音视频端到端尾延迟；不能把另阶段 WER/NMOS 与输入对时当受控同一机制收益。已有覆盖：Ch24 已把旧 chunk renderer 的右看等待和后续逐帧码层/波形就绪分开（正文约 3444 行及 Qwen3-Omni 条目明确引用 v1 §2.4），40ms/2s 是本报告的版本细节。

### [#133 L4 v1](https://arxiv.org/abs/2503.20263v1)

[v1 §3/§5/§6–8](https://arxiv.org/html/2503.20263v1#S5) 在同训练平台先按跨作业过滤，再按 rank 空间差异和 stage/iteration 时间差异排可疑证据，既有确认过的故障模式可作为建议，最终根因仍由 SRE 验。428 是平台回顾的故障报告数；§6.1 有来自这些记录的 100 个已故障作业供日志评价，节点定位限其中 42 个带相关硬件标签的作业。Fig. 6 的日志 precision 0.786 / recall 0.982 与 Fig. 7 的节点 top-1 65.8%（对错误先后 47.3%、错误条数 36.7%）分母及任务不同；未测正常作业总体误报，也不能把历史标签、案例减少手工检查和反事实恢复时长混起来。依赖可解析日志与已确认历史，逻辑 bug 案例不保证定位代码。仅报告：Ch36 已区分 rank/phase 诊断、归因和是否可恢复，不从此报告改恢复合同。

### [#188 MoLe-VLA v1](https://arxiv.org/abs/2503.20384v1)

[v1 §3.2–3.5、§4、App G](https://arxiv.org/html/2503.20384v1#S3) 用 top-k 二值门为一次输入选整层，不是 token-level MoE 或固定早退。空间线索和 instruction/step 编码进 STAR，蒸馏由 learnable cognition token 定位相关 token；学习路由和蒸馏都有训练成本。§4.2 Table 5 的 CogAct 57.2% 与完整 STAR+CogKD 60.8% 是 RLBench 十任务组合（非单因素）；Table 2 的时延仅其测试迭代量，8-bit Table 3 又是另一配置。§4.3 Table 6 是三项 FR3+UMI 夹爪实机任务；App G 仍见抓取、旋转/位姿与失控反侧，不以 FLOPs 或仿真成功率证明真机稳定时限或安全。仅报告：Ch26 已把模型计算、动作节拍、真实控制/安全分开，此局部路由没有独立控制契约。

### [#250 Adrenaline v1](https://arxiv.org/abs/2503.20552v1)

[v1 §3.1–3.4](https://arxiv.org/html/2503.20552v1#S3) 是在既有 PD 两池中按请求选择卸载，不是额外固定 Attention 池，也不是动态搬走整批旧 KV：远端 executor 与 prefill 共卡、存卸载请求 KV；每层向它送本步打包 Q/K/V，再取回 attention 输出归并，远端超过本地路径要停等。TTFT 约束决定给 prefill 留多少 SM，proxy 的卸载上界同时受远端 HBM 容量/带宽与本地非 attention 算力限制。§4.1–4.3 的单机 8×A100-80GB NVLink、FP16 Llama-2 7B/13B、ShareGPT/OpenThoughts 对 vLLM PD 分开 TTFT、TPOT 各分位与饱和段输出吞吐；低负载输出吞吐近似，ShareGPT 70%→80% 时远端不能被覆盖而反退。原 §4.3 文内写 Fig. 16，按题注应定位 **Fig. 15**；Fig. 16 是 prefill HBM，文内所写 vLLM `v6.3.0` 也不擅自归一成已核官方 tag。单机结果不证明跨机链路、失效接管或生产 SLO。Ch55 的现有整请求角色改派及固定 A/F 池均不是逐层跨池 join；[唯一段按 PRE 已实际保存](../_sources/daily-20250328/BOOKS_PRE_ADRENALINE.md)，[独立 POST 已通过](../_sources/daily-20250328/INDEPENDENT.md#adrenaline-实际-ch55-post)，正式整合，写位释放。

### [#342 Understanding R1-Zero-Like Training v1](https://arxiv.org/abs/2503.20783v1)

[v1 §2.2–2.3、§3.1–3.4、App A](https://arxiv.org/html/2503.20783v1) 先看基座和模板：V3-Base 在 R1 模板对 500 道 MATH 已有反思迹象，不能把文字模式当忠实过程或全归 RL；Qwen2.5-Math 的模板初始分不同，RL 后提升也受题集覆盖。Eq. 2–4 / Fig. 5 把 response 实长分母与组 reward std 分开：前者压低长回答逐 token 权重，长错答的负信号也变弱；后者按 prompt 内离散程度相对缩放，而不是在无正负差分的组凭空造信号。§3.2 固定生成预算并去 std，App A 的中心化与 RLOO 成比例只在其估计推导中成立，不给有限批/clip/优化器通用无偏。Fig. 6 是 Qwen2.5-1.5B 同训练比较，长错答缓和但同训练步不等生成 token 或总 compute；Fig. 7/8 的模板/基座对照不和它拼因果。已有覆盖：Ch33「DAPO 之后，各分支继续修改不同约束」明确两个分母/固定预算与 DAPO 的有效 token 聚合不同，异质 reward 的反侧也已在正文。基座案例只留报告，不申请补段。

### [#13 ACVUBench v1](https://arxiv.org/html/2503.19951v1)

§4 T3–5：gemini-1.5-pro-preview、1 fps、温度 1，AV-Human 选择题同模型的音视频/仅视频/仅音频是 78.34/62.78/54.10；不能用纯视频成绩代视听，不等通道因果在各任务同强。AV-Human 与 AV-Gemini 的标注及任务构成会改变分数，较弱模型加入音频还有干扰；排序/说话人匹配和开放题判分不合并。采集、采样、两种标注及判分均计。仅报告：Ch66 已区分输入可见性、标签来源与消费端能力，样本不建立一般同步或质量保证。

### [#97 Open Deep Search v1](https://arxiv.org/html/2503.20201v1)

§3.2 T4 对 Llama3.1-70B：仅接 Search 时 500 题 SimpleQA 21.2→82.4，但 FRAMES 34.3→27.6；按作者配置加入 CoT-ReAct 后 FRAMES 37.4，再加 few-shot 49.5，并非单独增加一个检索变量的等预算结论。§3.1 T2 的 DeepSeek-R1 另一配置在 FRAMES 平均搜索由 1 到 3.39 次，不能与 T4 合并来归因。此前作者仓已有基本组合；仅采用本窗可定位的反例。仅报告：Ch76 已分检索证据、生成推理及调用预算，公开比较不授任意检索改进。

### [#332 MCTS-RAG v1](https://arxiv.org/html/2503.20757v1)

§3、§4 T2：在同 Qwen2.5-7B-Instruct 上区分检索动作 A4/A5 的禁用和另一组 rollout 数比较。CWQA 的两动作都关 55.45、全开 56.70；另组 4→8 rollouts 是 CWQA 61.38→64.35，但 FMT 68.28→68.12，不能把全开行当作 4-rollout 基线。检索错误也可能沿树放大；所有搜索、验证与模型调用付费，同 retriever 不等同 wall time。仅报告：Ch76/79 已分证据质量与搜索；不借含科学问题的基准转入领域应用。

### [#345 Mobile-MMLU v1](https://arxiv.org/html/2503.20786v1)

§6 T3–4 在 lm-eval-harness 做原始分布、固定正确位置而乱排干扰项 A/B/C/D、四次完整随机重排 R#1–4。T3 的 Qwen2.5-7B-Instruct 固定 A 为 54.82、D 为 88.72；Gemma-2-9B-it 的固定 A 90.63 而 B 70.30，方向非共同 A 偏差。重排四次接近不代表去掉次序偏差/恢复概率校准；没有真实端侧功耗证明。仅报告：Ch66 已有同题变换、选项顺序及分协议评价，保其具体取值而不新增契约。

### [OpenAI Agents SDK v0.0.7](https://github.com/openai/openai-agents-python/releases/tag/v0.0.7)

03-26 16:08:19Z 公告，wheel 16:08:46Z，均为 BJT 03-27。[固定 _run_impl.py](https://github.com/openai/openai-agents-python/blob/v0.0.7/src/agents/_run_impl.py#L319-L329) 只在 `reset_tool_choice is True` 且该次 run 的 agent 已被 tracker 记有工具时复制 settings、置 `tool_choice=None`；[run.py](https://github.com/openai/openai-agents-python/blob/v0.0.7/src/agents/run.py) 同时有两条调用路径，处理 response 后记录 `tools_used`，不以副作用成功为前置。解除持续强选并不禁止再次调用，也不是授权或保证终止。[v0.0.7 MCP 文档](https://github.com/openai/openai-agents-python/blob/v0.0.7/docs/mcp.md) 仅 stdio/HTTP over SSE；默认每次 run list，cache 只适合稳定目录，会省发现请求但可能陈旧。不借 Streamable HTTP 或产品远端 MCP 倒灌。仅报告：Ch78/83 已分发现、调用、授权、预算；本版本修正默认参数行为，不签工具安全。

### [#472 Medha v2](https://arxiv.org/html/2409.17264v2)

v1 的 SPP/KVP/TP 以及 decode-only KVP 收益在先；v2 §5.3 Figs.16–17 固定 Llama-3 70B、64 H100，SPP8+TP8 对 SPP4+KVP2+TP8，混合流量中 5% 是由 Medha-SWE 缩放至约 2M token 的长请求。低载 TTFT CDF 近重合；高载 3D 在 1.75 QPS 的 P50/P90 TPOT 改善，但作者报告最大吞吐略低，不能称全面支配。两个配置的 SPP degree 随 KVP 同时变化，v2 文字不把归因当单因素；重算 KV 读取、通信和等待，不把另节调度对比拼入。仅报告：Ch55/56 已分 prefill 与 decode 的资源限制和混合预算，保等卡局部端点。

### [#585 Draft Distillation v2](https://arxiv.org/html/2503.07807v2)

只读 v2 §4 T3 相对 v1 新增的 reasoning 分支。Data Scenario II 用 200k 多域训练 prompt，DS-R1-Distill-Qwen-32B/Qwen2.5-0.5B 的未训练平均接受率 35.0%，加入 SFT 表内增量 +5.0；DS-R1-Distill-Llama-70B/Llama3.2-1B 平均 33.6%、增量 +11.2，任务异质且两个 target/draft 同时改变，不能把差距归因模型规模。无此配置端到端时延或实际服务吞吐，采集 teacher 轨迹、训练和验证仍有成本。仅报告：Ch48 已区分 draft/verify 预算和接受率门槛；不扩读生物方向结果。

### [#635 Flow/RBF v2](https://arxiv.org/html/2503.19385v2)

只比较 v1/v2 App E（A5）。v1 说明多项式重采样；v2 显式仅在 ESS 低于阈值时才重采样并将权重重置为 1；未重采样保 identity ancestry，接下来仍进行 Eq.26 权重更新。该门槛影响何时复制粒子与比较工作量；受影响小节未给 SMC 的数值 ESS 阈值，不反推已运行版本。App A2 的同边际主式仅见编号变化，未发现主 RBF 算法/定量结果的重新测量；BoN 的 NFE 口径也不能偷算成 SMC 实际 wall time。仅报告：Ch24 既有搜索 budget 与不同 proposal 端点，这次是复现基线约束。

### [#41 Adaptive Orchestration v1](https://arxiv.org/html/2503.20074v1)

§4.1 的部署单元是 model/device/framework 三元组，不是同一个产物跨硬件无改动。§5 Tables 1–2 的 SD2.1 运行中，Inf2/Neuron 账面成本最低而 Trn1/Neuron 饱和吞吐更高；同为 A10G，Triton 与 CUDA 行也不同。Fig. 6 是人工给 L4 限容量后流量改派，Fig. 7 是 Inf2 不足时切模式；这支持当时 AWS 池有余量的 fallback，图片示例不验后端数值或总体等质量。计入编译与镜像、库存观察、重路由和相同 SLO 验收。仅报告：Ch56 的容量可实现域与成本排序已分开，保作者端点，不把不同后端归成纯硬件比较。

### [#121 Unconditional Priors Matter v1](https://arxiv.org/html/2503.20240v1)

§4 维持当前噪声层、latent 与微调的有条件预测，只将 CFG 无条件预测换回底座或相容预训练模型；双条件编辑有不同条件差分，不可照搬单条件。§5 T3 的微调 DiT-XL/2 三域比较中 SUN397 FID-5k 17.12→14.51，而 Caltech101 24.05→24.15；T4 DynamiCrafter 换无条件 VideoCrafter1 后动态程度也下降，故非无条件支路总是坏或替换必优。新模型驻留、每步推理、输入及噪声参数化对齐都得计。仅报告：Ch24 已有 CFG/条件注入与多端点取舍，此点不改一般采样契约。

### [#137 ViLBench v1](https://arxiv.org/html/2503.20271v1)

§2 T2 的 MathVerse 文本为主子集 ORM/PRM 比 greedy 都有收益，视觉为主反而都落约 2 个百分点，过程标签不是改善保证。§4.1 的 o1 候选仅 4，其余生成器 16；比较 scorer 必须固定生成器与候选池，T6 ViLPRM 的 2/4/8/16 档也非单调，不把跨采样配置均值解释为同预算训练因果。所有轨迹、树搜索标签和评分都计；只测此视觉题集。仅报告：Ch66 已分采样、评分与过程可观测性，不以 VLM 本体排行榜承替奖励模型选择。

### [#167 Dynamic Pyramid Network v1](https://arxiv.org/html/2503.20322v1)

§4 学习 routing token 对预置池化 kernel 作 top-1，进 LLM 多层压缩而非一次投影，须训练/指令微调；§5 T3 的同 8/16/24 层小档动态平均 63.29，对固定 2×2 的 62.36，大档动态则到 59.72，前移层位也反退。T4 同 LLaVA 加 routing loss，VQAT 58.4→57.93，估算 FLOPs ratio 47%→36%；只覆盖 MHA/FFN，不是完整尾延迟或路由免费。仅报告：Ch23 已分表示保留、消费者约束与压缩实际成本，不将此特定池化调参推广到任意 checkpoint。

### [#186 UB-Mesh v1](https://arxiv.org/html/2503.20377v1)

v1 §2–5 在 pod 内用层级 full-mesh 直连，把常用训练切分放到短距离域；APR 可多路径分摊，但不是取消 TP/DP 等组的拓扑放置约束。§6.1 说明为与实际 PoC 对齐的内部模拟，不把 Fig.22 的规模线性当实际集群跑分；推定 GPT-4 配置不是官方。§6.2 的 64-NPU 架构比较在内定构造，2D-FM 相比 Clos 可掉到约 7%；§6.4 TCO 依厂商价格/电费模型，§6 的备份/MTBF 是可靠性模型，均不作运行可用性承诺。计线缆、布线、故障路径与切分重配。仅报告：Ch36 已讲 collective locality/故障域与并行配套，此厂商样点不足以更换通用拓扑规则。

### [#245 Parallel Decoding v1](https://arxiv.org/html/2503.20533v1)

§3 先由模型生成可并行标题，用共享前缀、分支隔离 mask 和同一步 position IDs 并发；短枝 padding，完成后拼回继续，标题选择与合并仍付费，不保原自回归分布。Tables 1–2：Qwen2.5-14B 的 30 项检索 36.8→17.1 秒但准确度 56%→47%；7B 多文档 QA 即便 tokens/s 33.6→49.0，解码总时间 7.24→8.98 秒、评分也降低。保实际任务/解码端点，不外推全链或一般数学。仅报告：Ch44 已区分解码依赖、调度吞吐及语义约束，该方法需要人为暴露独立分支。

### [#323 RAPM v1](https://arxiv.org/html/2503.20744v1)

§3 用两种目标约束轨迹位置、以 discriminator 提供相对/绝对信号，作者在 A6000 单卡 batch 1 训练；§3.5 SD1.5 的约千条 teacher 轨迹先生成并存储，测例要计数小时，不能给大模型同样成本。§4 Tables 2–3 为 COCO2014 30K prompts；SD1.5 4 次 forward FID 13.91、2 次 14.46，转载的 8×A100 InstaFlow 1 次 13.59，不是同对照训练预算或单次推理延迟。仅报告：Ch24 已分学生目标、教师成本与步数；保有限训练资源可行性。

### [#324 MATHGLANCE v1](https://arxiv.org/html/2503.20745v1)

§2/§3 把平面、立体与图表中的类别、数量、关系和定位独立测，再以 GeoPeP 变更结构数据和指令口。T4/5 的图像噪声、视觉干扰及文字冲突不是同一扰动；例如 Qwen2.5-VL-7B 文字冲突的关系分 52→30，但无关文字 52→56。T6 只做对齐与后续带 MathV360K/GeoPeP 指令的训练不是单因素，不能把全部数学改进归感知。保标注、变换与再训付费。仅报告：Ch66 已分诊断性子任务、标签和扰动的证据角色。

### [#55 HM-Diffuser v1](https://arxiv.org/html/2503.20102v1)

§3 的 PTE 先训练拼接/可达性模块，再用扩展数据训练分层扩散 planner；加长数据和跨尺度推断是两个变量。§5 T1 Maze2D 用 200 个 planning seeds，公平比较其中同扩展数据的 Diffuser-X/HD-X/HMD-X；T2 的 XXLarge 5 rounds、1M/round 下指数扩展 53.4，低于线性 68.9，更多候选不等普遍更好。T3 Kitchen/Gym-MuJoCo 另用 15 seeds，Walker2d MedReplay HMD-X 也未赢 HD-X。拼接验证、生成/训练和 replanning 付费；§6 未验图像部署或动态测试时搜索。仅报告：Ch79 已区分长程计划、模型可信性和真实执行。

### [#67 TheoryCoder v1](https://arxiv.org/html/2503.20124v1)

§3 的环境观察用于生成可运行的低层 transition，高层 Fast-Downward/PDDL 产抽象操作，低层 BFS 调用该模型；计划在环境执行，失败轨迹才帮助修订，而非直接从 LLM 采动作最佳解。§4.4 T3 的 Sokoban L2 双层 0.40s、去抽象 149.70s，为 5 runs/500s timeout 口径；两个 VGDL 游戏机制简单，起手就可得到正确低层模型，作者明确不以该消融验样本效率。抽象、验证、模拟搜索成本仍在，观察也不唯一识别通用动力学。仅报告：Ch25/79 分世界模型、规划与执行，网格结果不扩到实机。

### [#179 Self-ReS v1](https://arxiv.org/html/2503.20362v1)

§III-A/B 先将较多帧分给多个独立反射路径，以 query 条件下的浅层 attention 读数跨路径选择 top-Nv **视觉 token**，不是选整帧。Regular 从第一层重跑，Smooth 接反射层的 hidden embeddings；不保证等价，也不是一次原生读完所有帧。§IV-E Fig.5 是 70 个 Video-MME 视频、另 30 个 warm-up、单 A100 40GB、LLaVA-Video、greedy/batch；T=128 时作者报最高 46% 的 FPS 优势与 2.2% 准确率提升。batch 显存只称相近、未列表，顺序省显存路径另计；帧解码、反射前向和合流均不能由 FPS 或较少最终 token 免账。仅报告：Ch23 已分采样、表征与读取预算。

### [#202 Latent Beam Diffusion v1](https://arxiv.org/html/2503.20429v1)

§3.2 出新图时在跨图 latent 路径上扩 beam，以跨注意力相关性评分再剪枝，回看步数与宽度分别增费用；不同于只对单图算 CLIP 选优。§4–5/T1–3 的是人评/模型选择频率而非准确率，Recipes 下人工选 BeamDiffusion 53.3%、Nucleus 33.3%，DIY 下两者差较小；人工可多选或不选，Gemini 改成两两判定且无原中立选项，不能合分。带评分的重复去噪、提示与历史编码均付费，无等墙钟和视频连续性保证。仅报告：Ch24 的路径质量、重采样与预算分账已适用。

### [#221 DiffLens v1](https://arxiv.org/html/2503.20483v1)

仅取无害模型审计：§4 把相关激活、归因和干预后生成分布分开，§5 Tables 1–3 的 P2 无条件与 SD 文图模型分别计分。P2 的一组归因消融中 FD 虽改善，FID 却可从原 33.38 到 41.68，不能用同一代理签画质；SD 中另一属性的 FD 仍落后不同基线，亦非共同支配。标签来自受限评价器及人群/提示分布；表示拟合、干预、采样和两类评价都计。仅报告：Ch66/24 已分评价代理与生成质量，局部可控不认证公平性。

### [#231 MLLM-Selector v1](https://arxiv.org/html/2503.20502v1)

§4.1–4.2/Alg.2 先随机抽 seed 并做指令微调，再用该模型对参考回答的分数代理必要性。按分数排序切成等大小组，每组抽同量，组内按分数 softmax 加权；覆盖的是分数段，不是语义或嵌入簇。seed、全池评分、排序分组和二训均计费。T1 的 6K 对 665K：ChartQA 19.72 对 18.20，TextVQA 38.04 对 48.73；到 301K 才超过该表六列。T2 延续 seed 不会令所有列都升，T3 极端 Top/Bottom 对比不证明跨分布收益。仅报告：Ch27/29 已分选择目标、覆盖与训练成本，不把某比例当通用样本效率。

### [#278 Model Merging for Long-to-Short v1](https://arxiv.org/html/2503.20641v1)

§3–5 对同基础家族的快慢 checkpoint 试 task vector、SVD 与 activation-informed 方式，生成时仍全程解码，不是运行时截断。T1 7B 的 Ties 相比长推理模型所报平均长度约减 53%、平均准确率接近，然而部分测试反退；T2 1.5B 的朴素平均 MATH500 为 12.2 对长模型 69.6，T3 14B 平均合并甚至增加 14.7% 长度。保持 prompt、校准数据与 merge 方式的限制；权重合并/activation 统计、模型存储与重跑付费，token 不等时延或忠实反思。仅报告：Ch33/44 分训练差额与解码预算，不推广至任意 checkpoint。

### [#460 SGDRC v3](https://arxiv.org/html/2407.13996v3)

v2 已有 shadow page table 分区。v3 §7.2/Fig.14 增加受限双布局：空闲与共驻切换读取布局，跨 kernel 取中间量须按实际 producer 所用的布局。Fig.16 不复用中间量时显存近翻倍；§9.2–9.3 的单机 Tesla P40 / RTX A2000 DNN 负载中，好吞吐不等于高 goodput 或低 tail。仅报告，[对照及成本](../_sources/daily-20250328/LAST_REVISIONS.md#460-sgdrc-v3)不外推到在线 LLM、MIG 或跨租户安全。

### [#465 MagicDec v4](https://arxiv.org/html/2408.11049v4)

v3 已有草稿 KV 压缩与固定选择。v4 §4.4/Fig.5 在 32K 的 Llama-3.1-8B self-spec 上，用 RULER 实测接受率预测 SnapKV 与 PQCache 的速度；单词抽取/问答与多 passkey 的回本点不同，较大 batch 的每次查询搜索会压掉收益。App A.3 是独立的 PG-19/32K 两套实测，MLC-LLM verification 计入一步 draft decode；不混理论预测和后端计时。仅报告，[差额及反侧](../_sources/daily-20250328/LAST_REVISIONS.md#465-magicdec-v4)不改变 Ch48 按真实提交进展计费。

### [#471 Relevance Judgments v2](https://arxiv.org/html/2409.15133v2)

[v1 §6](https://arxiv.org/html/2409.15133v1#S6) 已有额外人标或池化让判断者拥有被测系统没有的信息这一例外，不是 v2 增量。v2 §§5–7 新增形式化：Theorem 1 的理想排序只对固定、不完整的 qrels 和偏好将已标相关文档排在前面的指标最优；不等于 judge 自己实际运行最优，也不保证池外发现或未来系统的真实能力上界。v2 明确反对把未知预训练数据假定为含有相关性判断；无新实测。[仅报告](../_sources/daily-20250328/LAST_REVISIONS.md#471-relevance-judgments-v2)，Ch66 已分 reference 的资格与同源循环。

### [DeepSeek-V3-0324 参考实现 `e9b33ad`](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/commit/e9b33add76883f293d6bf61f6bd89b497e80e335)

作者历史记时为北京时间 03-27 12:01:53。[固定代码与配置](../_sources/daily-20250328/DEEPSEEK_REVISION.md)显示 `MoEGate` 的 `noaux_tc` 用 sigmoid 加修正偏置做选择，先选组，再在专家 Top-k 前把组外选择分从 `0` 改为 `-inf`；只在有足够有限组内分数时保证组外不入选。最终权重仍取未加修正的 sigmoid，选中集合变了就可能换掉参与混合的值。三个改动文件无权重文件；移除旧配置不证明重训。没有实际误选频率、质量或吞吐结论，也不外推托管 API 或其他后端。仅报告：`MODEL-MOE` Ch21 已分选择偏置和混合权重，并另讲 Top-k 后容量，这里补的是特定实现的 Top-k 前反例；`TRAIN-CHECKPOINT` Ch35 已要求绑定模块语义与部署验证。不改书。

### [Anthropic Tracing 联合发布](https://www.anthropic.com/research/tracing-thoughts-language-model)

[方法稿](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#00building-local-replacement)用跨层 transcoder 近似 MLP；固定提示的局部版本冻结 attention pattern 与归一化分母，并加回逐层重构误差。原提示对齐是构造结果，不解释 QK 路由。[扰动对照](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-model-faithfulness)中下一层较接近，误差随层累积，幅度尤其失真；[同一提示的剪枝例](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-pruning)缩为 55 节点时作者图完整度从 0.87 降到 0.70，非原模型的因果覆盖率。训练替代模型、收集激活、读图和原模型干预均计费。

[Haiku 押韵案例](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-poems)在第二行开始前读到候选韵脚，在指定位置干预后末词分布和整行可变；这是对选定案例及干预的局部支持，不是日常生成的规划频率，也不证整图完整或模型安全。**已有覆盖**：Ch5 已分替代模型、误差与剪枝、原模型干预及选例边界；[作者证据与比差](../_sources/daily-20250328/ANTHROPIC_TRACING.md)保留对照，不写 Books。

## 5. 缺口与下一步

无正常待办。下列为**本窗终态保留项**：不用于正面证据，不进入 Books，不支持无遗漏断言或性能／安全保证。只有出现对应原件才定点重开，不重扫原榜或重试访问限制。

- [arXiv 独立分类](../_sources/daily-20250328/SOURCES.md#分类原榜与机构入口补验)：CL/AI/PF 及 RO 尾 9 条只签 CS Subjects 投影。CL 须可读的 03-27 `skip=78` 对应块、AI 须 `skip=110` 对应块、PF 须 03-27 原分类日块、RO 须可读且覆盖剩余 9 条的 03-27 后页；若只取得明确漏出 CS 的具名原件，只重开该项。
- [机构历史目录](../_sources/daily-20250328/SOURCES.md#机构夹窗实证)：Google Research 只待能定位 03-27 的 `/pubs/` 日目录或确指本窗的研究原件，不重开已读 Blog；Meta FAIR 待可读 03-27 的历史目录或具名原报告，不把 CO3D 卡作新发布；Z.ai 待旧 Research 当日目录或固定作者报告；ERNIE 待旧技术博客当日目录或厂商原发；MiniMax 待旧技术／Agent 当日列表或带日期原技术稿。DeepSeek 按已读官网和仓库切片验收，只有另获近窗的独立研究原目录或具名原报告才补其外部范围。
- [Qwen Omni 在先公开](../_sources/daily-20250328/SOURCES.md#qwen-时间边界)：仅在得到能绑定 `4728b48` 同核心模型卡、证明仓库在窗口前可公开读取的当时快照或公开部署记录后重开；当前不移动官博和正式报告日期。
- [LogQuant／OpenReview 与 Wayve](../_sources/daily-20250328/SOURCES.md#具名触发收口)：LogQuant 已按二月作者正文去重；只有可公开核验的固定 `E26zsSXT3J` workshop 原件或对应 notes、同时能定位日期和实质差额才重开，不重试验证页。Wayve Fig. 13 的评估分母只在取得能把两个数值口径绑定到同一配置的作者勘误或原评估记录时重开。
- **混元**：用户暂停，未访问且未替代；仅用户明确恢复检查授权后重开。

## 6. 复核

复核者：[主会话 Codex（非作者）](../_sources/daily-20250328/INDEPENDENT.md#整日独立验收)，合并 [Mencius 的十一项独立回读](../_sources/daily-20250328/INDEPENDENT_BATCH3.md)。

结论：通过

验收覆盖 §3/§4 的 35 项、Ch55 唯一实际整合段、原榜与机构的有界来源切片及分层排除；#179/#231 修后与两项机构正式稿均通过。§5 是外部终态保留项，不计为覆盖。

机械校验：`python3 scripts/validate_research.py --report papers/2025/03/28/README.md` 与 `git diff --check` 通过；不替代上述独立语义验收。
