# 05-30 来源补检与小批准入

作者 Russell。只在 UTC `[2023-05-28T16:00Z,2023-05-29T16:00Z)` 定点恢复，来源窗北京时间 05-29。既有条目不重定日期，主协调可独核本页的边界和追加准入请求。

## 原实体和停点

- **OpenAI Research**：精确 CDX 命中 [05-28 18:25:30Z](https://web.archive.org/web/20230528182530id_/https://openai.com/research/) 与 [05-29 05:21:26Z](https://web.archive.org/web/20230529052126id_/https://openai.com/research/)；实际 Memento 头匹配、各 161,573 字节且同 SHA-256 `be27cd649773499b3137b79be327307b1dcc613a7b65dac23f61483c6d6ed8e6`。首页 Research Papers 的最晚可见 05-09，随后 03-17；不打开风险标题，也不以首页的旧日期或 News RSS 零否定其他渠道。
- **Meta / FAIR**：新读实际 [5-28 20:32:55Z](https://web.archive.org/web/20230528203255id_/https://research.facebook.com/) 和 [05-29 05:09:58Z](https://web.archive.org/web/20230529050958id_/https://research.facebook.com/) Memento，均为 Meta Research：首页可见相同六条论文链接和三个新闻日期（最新 05-17）。[Publications](https://research.facebook.com/publications/)、[Blog](https://research.facebook.com/blog/)及 [旧 FAIR](https://ai.facebook.com/research/publications/) 的同窗精确 CDX 均 200 空，首页不代目录，Newsroom 窗外项不进入。本窗 #43 的实际论文可见 Meta/FAIR 署名，只证该具名研究。
- **其他替代入口**：`matchType=exact`、`from=20230528160000`、`to=20230529155959`、`statuscode:200`，Anthropic News、旧 DeepMind Publications 和现 Research、阿里云英文 press room、DeepSeek bare host、MoonshotAI GitHub、MiniMax 中文及旧入口、Z.ai Research、ERNIE Blog 均返回 HTTP 200 `[]`。原入口与双档限定仍在 §2／Discovery，记录是指定 URL 的缺档，不能推到站点或单篇为零。Hunyuan 未打开。实际原件与返回缓存在 `/tmp/asd-0530-russell`。
- **arXiv**：双原榜已复核。仅为漏项补 New/Cross 的架构、训练（含 PEFT）、Agent/检索、GPU/运行、图文及扩散的同义标题；安全过滤后词面初池 58/1/41（New/Cross/Replace），不是阅读量或严格召回。Cross 命中为化学应用，且原先已独核的 #440 按任务范围不采。DataCite 仅据同窗 923 登记、原榜 471 相交的原件，不从交集外早期/异类词面重定单篇。

## 需非作者校准的具名增量

均为原榜 New 完整原题摘及下列确版的有限原件读数，不是已录候选或已验收。优先普通领域测试，不扩至有副作用或生物/医疗意见。

| New | 建议准入的最小命题 |
| --- | --- |
| #118 [Agentic Transformer v1 §§3–4/Figs.1、3](https://arxiv.org/pdf/2305.16554v1) | 吸收多次普通模拟轨迹，训练时重标记并排序回报；推理可用再次试验历史。D4RL/ExoRL 的基线口径及额外 rollouts 要分账，不当任意工具的自主执行或在线自训。 |
| #120 [LANISTR v1 §§3–5/Table 2](https://arxiv.org/pdf/2305.16556v1#page=8) | 原生表格编码与缺模态学习不是通用转文本；仅核非医疗的 Amazon Beauty/Fashion，native 67.84/68.08、Tab2Txt 58.86/46.68、无预训 63.22/64.68。单侧比较保预训变化、源 Office Products 与抽样，不能都归融合目标。 |
| #135 [GoT v1 §§3–5/Tables 2–4](https://arxiv.org/pdf/2305.16582v1#page=8) | 这里 GoT 指额外图 encoder 与 gated fusion，不是把采样步骤画成图；ScienceQA 233M 91.54 对随机连接 90.85；等规模加宽参照与随机边对照各问不同问题，图不证明真实思维。只核普通教育任务。 |
| #219 [PaFi/HiWi v1 §§3–4/Tables 1–4](https://arxiv.org/pdf/2305.16742v1#page=6) | 任务间共享基于幅值的参数 mask 与把适配器放权重上是不同机制。En-Ro 的 HiWi bias/weight 均训 4.7%，存 0.02%／4.7%，BLEU 28.0／36.9；权重可物化不表示任意服务实测相同 latency。 |
| #251 [Negative-prompt inversion v1 §4/Table 1](https://arxiv.org/pdf/2305.16807v1#page=6) | 普通图像重建，由无优化前向替代每图耗时优化。相对 null-text 原表 129.768→4.627s，但 PSNR 26.11→23.38，LPIPS 0.0745→0.1603；只保受测图像大小与采样设置，不喊等质，不用在安全绕过。 |
| #351 [TranSFormer v1 §§3–5/Tables 1、8](https://arxiv.org/pdf/2305.16982v1#page=6) | 慢子词主路配更窄快字符路，同译码目标但不同输入粒度；WMT En-De base 的单路／双路 27.40／28.56（括号为另一分词评分口径），1.1G／1.4G FLOPs，质量改善不等吞吐。 |
| #352 [Inverse Dynamics Pretraining v1 §§3–5/Fig.3](https://arxiv.org/pdf/2305.16985v1#page=6) | 普通模拟中从前后观测学动作表示，与模仿预训练在少经验和大量数据区间比较。合成任务与有限操纵 data 规模拆开，不能把跨种子均值写成任意实体机器人成功。 |

**代表性不采用。** #8 OlaGPT 是记忆/模板/评判的复合比较，题摘不分等预算差；#17 AFIE 的财报抽取限定领域，未把数值提升当新通用长上下文方法；#108 是特定文本分类预训练与标签评价，对书稿的既有监督分账没有必改条件；#128 词线索受控诊断保作相关有限反例，不移动已完成的核心 ICL 机制候选；#324 按小规模视觉架构搜索的候选池计费，不推基础模型训练，#353/#408 不把普通室内 R2R 的单一实现新原型当通用导航/判断改进。#11 的受测外部工作集案例不将游戏奖励和检索内存当人类工作记忆证据；若存在匹配记忆容量、数据与任务条件的独特对照，可定点重开。范围边界项止于标题。
