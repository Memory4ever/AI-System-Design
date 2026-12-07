# 08-26 · 作者来源与具名尾批

窗口：2025-08-25 BJT，UTC `[2025-08-24 16:00, 2025-08-25 16:00)`。主会话的[作者初筛](CALIBRATION.md)保持原样；[Avicenna 实际准入](INDEPENDENT_ENTRY_20261123.md)签了 11 个具名候选和三条代表排除。沿该一日推进，不查混元、不用 Catchup、不进行未授权的书稿写入。

## 当天实际入口和停止范围

本地官方 [CS 原榜回放](https://web.archive.org/web/20250825121029id_/https://arxiv.org/list/cs/new) 独立复算为 2,035,638 bytes、SHA-256 `2a0d8384a7d816636323fc19032a5dc0000972dd5104f7b6d9b19de9911302d7`，391 New / 46 Cross / 244 Replacement，681 个唯一 ID。末条 #681 `2508.13313`。扫描的只是合同 12 类，并以服务、KV、TP、蒸馏、Agent、词表和评测等主题及官方注记补路由。标题、栏位与注记不代标准审阅，也不将整榜当队列。

| 来源 | 实际切片及处置 |
| --- | --- |
| OpenAI | 实取 [Research Index 08-31 历史帧](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/) HTTP 200，首屏 9 张有日期卡，从 08-28 到 08-05；在 08-27 与 08-22 之间没有 08-25 卡，不能把捕获日、首屏和全集混同。定点实读 [08-25 印度 Learning Accelerator](https://openai.com/global-affairs/learning-accelerator/) 属研究合作与教育实施，暂无主线新技术正文。[Business 发布说明](https://help.openai.com/en/articles/11391654-chatgpt-team-release-notes) 同日连接器条目只支持功能可用性，未披露通用检索或授权机制差额。 |
| Anthropic | 实取 [Research 08-25 历史帧](https://web.archive.org/web/20250825031629id_/https://www.anthropic.com/research) HTTP 200；当时可见日期字段到 08-21，帧仅到 BJT 11:16:29，不当全日。定点恢复 [Piloting Claude in Chrome](https://www.anthropic.com/news/claude-for-chrome)，官方页显示 Aug 25，公开 HTML 的 `datePublished` 与 `article:published_time` 均为 `2025-08-25`（日期级、无时区或时刻）。具名提议只取受控试点的人口与权限/用户控制评估，当前正文另有后追加的正式可用性，无权反填首版；若没有可独立分离的良性误拒、效用或权限边界就仅记产品试点，不读攻击构造、案例或轨迹。待独立准入，不计入 11。 |
| Google | [Google Research 八月 Blog](https://research.google/blog/2025/08/) 实际列表 08-26/08-21 夹窗、无 08-25。 [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/) 的选编附近是 09-03、08-08、08-01；不代完整出版流。[Google Pubs 08-29 历史帧](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/) HTTP 200，提供目录和过滤界面，当前切片未恢复目标日题目/日期配对。 [Gemini 2.5 Flash Image 正式发布](https://developers.googleblog.com/en/introducing-gemini-2-5-flash-image/) 标 08-26，不用先前榜单身份归本窗。 |
| Meta | 实取 [Research 08-25 历史帧](https://web.archive.org/web/20250825021619id_/https://ai.meta.com/research/) HTTP 200，标题 Research - AI at Meta，实有 DINOv3 项目位和 Research/FAIR 栏目，未见当日正式 Publications 的日期切片；不能将展示位视为当日发布或零命中。 |
| Qwen | [Qwen-Image-Edit 作者 Blog](https://qwenlm.github.io/blog/qwen-image-edit/) 标 08-19；[08-25 制品提交](https://huggingface.co/Qwen/Qwen-Image-Edit/commit/d74a782e4d5fae8d0ccbab7f352a10f407cf3e8d) 实读 diff 只在 `README.md` 增加招聘段（+4/−1），不变权重、配置或机制。不由该更新重收家族；该具名控制不代表全组织无制品。 |
| DeepSeek / Moonshot | [DeepSeek API changelog](https://api-docs.deepseek.com/updates/) 邻 09-22 / 08-21；[Moonshot 官方 Blog](https://platform.kimi.com/blog) 邻 09-05 / 08-22。窗口固定的 GitHub default-branch commits：`DeepSeek-V3`、`DeepSeek-R1`、`Kimi-K2` 均 HTTP 200 空数组；不外推 tags、未扫分支或推理上线。 |
| 智谱 | [官方 Research](https://www.zhipuai.cn/zh/research) 当前正文可达，目标日定位最近历史帧仍为 2026-06-28。`zai-org/GLM-4.5` 默认分支窗内只有 [55698559](https://github.com/zai-org/GLM-4.5/commit/55698559d132c095e1d85b821cc11fe8062fdd98)，提交字段 08-25 06:55Z；不以 `update req` 标题判断机制，差分角色另记。 |
| Seed | 官方 [论文切片](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0) 加 `x-tt-locale: US` 可读返回 18 条，近窗 09-01 Robix / 08-13 多模态记忆；[Blog 切片](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0) 15 条，09-09 Seedream / 08-21 Seed-OSS 夹窗。两组明确尚有更旧 `next_page_token=20`，已跨到 07 月，不为证明无遗漏翻全目录；不把 `PublishDate` 的整点解释为精确上线。 |
| ERNIE / MiMo | [ERNIE 可见 Research](https://ernie.baidu.com/research/) 09-12 / 08-14 夹窗；`PaddlePaddle/ERNIE` 默认分支窗口有 9 项 HTTP 200，含 [011f7998 恢复](https://github.com/PaddlePaddle/ERNIE/commit/011f799875788b0a854c29e742dc3b2b58aafad0)、[8aa7bf86 保存/装载](https://github.com/PaddlePaddle/ERNIE/commit/8aa7bf86525f03449d271bbd5b3362d420e53166)、[aaa95ccd 重计算](https://github.com/PaddlePaddle/ERNIE/commit/aaa95ccde08917fd383179b6168652aded5088c5)，须判断是否改变 checkpoint/执行合同，不能记作当天无发现。[MiMo Papers](https://mimo.xiaomi.com/) 09-19 / 06-04 夹窗、`XiaomiMiMo/MiMo` 窗内 HTTP 200 空数组；不代表所有仓库或分支。 |
| MiniMax | [技术 Blog](https://www.minimax.io/blog) 当前首屏仅近年；[Agent Blog 历史定位](https://archive.org/wayback/available?url=https%3A%2F%2Fagent.minimax.io%2Fdocs%2Ftechblog&timestamp=20250825120000) 最近是 2026-07-27；`MiniMax-AI/MiniMax-M1` 窗内默认分支 HTTP 200 空数组。不把 `space.minimax.io` 的个人网页、后期标题或当前首页当 MiniMax 作者研究。中文历史技术流仍单列。 |

上述默认分支查询使用 `since=2025-08-24T16:00:00Z` / `until=2025-08-25T15:59:59Z`，`per_page=30`。对命中只以 commit 提供制品时间线证据，不以文件时间独立证明整个模型首次公开。

## 有界尾批的可执行点

- 在本地三栏回放按 serving、speculative、TP、KV、MoE 关键词定向补检，新的系统高信号是 New #92 [HyperFlexis v1](https://arxiv.org/html/2508.15919v1)。[版本页](https://arxiv.org/abs/2508.15919v1)提交 UTC 08-21 18:40，不取代 08-25 New 公告归属；仓内定点查该 ID，未找到既有归属。SLO 调度和显存源 D2D 启动是两个承诺；Qwen32B 装载 2.05/19.41/28.84 s 和另一个模型上的 19.39× 不混。现已[独立准入 6](INDEPENDENT_TAIL_ENTRY_20261123.md)，实际 §4/Books 已写，待实际复核。
- Cross #432 [参数无关排序蒸馏 v1](https://arxiv.org/abs/2508.16544v1) 实读摘要：标签重排错误 teacher 的 logit，对照只涵盖 CIFAR-100/ImageNet 分类；没有 LLM 分布或主线基础模型条件，不收作 LLM 蒸馏。Cross #398 题名/主类是超新星参数推断、排除暂缓域。
- Cross #395 [RFSQ v1](https://arxiv.org/html/2508.15860v1) 与 EESS New #2 同一项，按[下文主类公告](#rfsq-主类公告定点)只计一次。[独立尾批](INDEPENDENT_TAIL_ENTRY_20261123.md)已签日期及 5 分准入，只取同台架、同为四级的 Scale 对 None。Table 1 的单级 12-bit 标题不足以证明不同级数的实际总码率配平；Eq. 8–10 未交代反归一化所需原统计在解码端的来源，不采用该分支。
- Replacement #681 按公告注记是作者脚注和图重排，且主要是领域数据同化，不当主线机制。
- 其余未处理是正常待办，不作为终态外缺；上述专题先于进一步宽表。混元零请求。

### 四条具名版本先验的实际差分

| 原栏 | 相邻精确版本所见 | 当前处置 |
| --- | --- | --- |
| Replacement #573 DRP | [v2](https://arxiv.org/html/2505.13975v2) / [v3](https://arxiv.org/html/2505.13975v3) Table 1 的主结果及 Table 2 旧三臂已在 v2。v3 §6.1 Table 2 新增 `No decomposing`。7B 下 GSM8K 为 91.0%/434 token，旧 Default 92.7%/350，DRP 94.1%/328；AIME24 新臂 13/30、6201 token，旧 Default 14/30、4678，DRP 15/30、4966。保留 Default 在 AIME24 更短，以及离线修订和训练不在生成 token 读数内。 | [已独立准入一个新增对照事件](INDEPENDENT_TAIL_ENTRY_20261123.md)，不重收、不重评分；实际 §4/Books 已写待复核。 |
| Replacement #579 SpecExtend | [v1](https://arxiv.org/html/2505.20776v1) / [v2](https://arxiv.org/html/2505.20776v2) 两版都有 Cross-model Retrieval；Table 1 needle accuracy 四臂仍为 0.081/0.166/0.823/0.976；Table 2 的末个启用读数仍为接受长 1.83、34.65 token/s、相对朴素 AR 2.84×。 | [原日报](../../../05/29/README.md) 的精确 v1 归属不动，已读机制/主要实验未发现当窗可收差额。 |
| Replacement #614 Parity-Aware BPE | [v1](https://arxiv.org/html/2508.04796v1) / [v2](https://arxiv.org/html/2508.04796v2) §3 目录、§5 的实验设定、Tables 1–2 所抽对照都一致：128k/不均衡 30 语言时 Classical/Parity-aware Gini 0.064/0.011；Bengali 下游 Classical 24.95、hybrid 23.54 的反侧亦已在 v1。 | 不由体量判新；已读算法条目和主要对照不提供新事件。 |
| Replacement #650 Hydra | [v1](https://arxiv.org/html/2508.15099v1) / [v2](https://arxiv.org/html/2508.15099v2) 的架构段三路径及约 1.61B 的预算规格不变，结论仍是分析规格和示例原型；[公告版本注](https://arxiv.org/abs/2508.15099v2)写 typo。 | 不收，没有发现新机制/实测；不将后来的 v3 倒填。 |

AgentFly #203 的实际停止：v1 Table 5 和聚合说明能分辨基础参照与有关 CBR 的对照，但即使 SimpleQA 是良性题，名为 Offline Executor 的行也不等于有/无 CBR 共用同一非执行条件的留出比较。已将 §3 改为受阻／暂缓、§4/5 隔离，不使用分数。未看工具实现、配置或轨迹；没有具名可分离的良性离线原件不再延伸，待非作者核隔离处置。

## 当日代码差分实读

- **ERNIE 已准入接口纠错：** [aaa95ccd](https://github.com/PaddlePaddle/ERNIE/commit/aaa95ccde08917fd383179b6168652aded5088c5) 同步调整 `ernie/modeling_moe_vl.py` 和 `ernie/modeling_moe_vl_pp.py`，让 sparse-head/loss 与 recompute 采用相同的张量与 loss 消费分支；原有的 PP LMHead gather 分工扩到 sparse-only，不是从零引入。可证的是路由与张量消费的改动，不证旧版本实际重复聚合、并行/量化兼容性、运行数值或收益。公开合入证据见[下文](#ernie-公开合入定点)。
- **ERNIE checkpoint 另记：** [011f7998](https://github.com/PaddlePaddle/ERNIE/commit/011f799875788b0a854c29e742dc3b2b58aafad0) 只改进度条导入、去跳过 batch 时的计时启动，RNG 恢复调用未改，不提为恢复语义创新。[8aa7bf86](https://github.com/PaddlePaddle/ERNIE/commit/8aa7bf86525f03449d271bbd5b3362d420e53166) 则去掉该 VL trainer 上强制 `use_async_save` 同时依赖分片保存和分片装载的本地前置合取，还改了视频输入默认与配置。此 diff 只证去掉这一层门，不证父级异步保存能力、格式兼容、RNG 精确恢复或性能；若需正面 adoption，先比父级保存/装载与配置调用范围。其它 function-call、LoRA 等本窗口提交不是按名称自动收录。
- **智谱制品：** [55698559](https://github.com/zai-org/GLM-4.5/commit/55698559d132c095e1d85b821cc11fe8062fdd98) 实际只改 `requirements.txt`：`transformers` 4.54.0→4.55.3、`accelerate` 1.9.0→1.10.0、`sglang` 0.4.10.post1→0.5.1，vLLM 从 Git 主仓改为 `vllm>=0.10.1.1`。这是当时默认制品的依赖声明，不是模型/实现新机制，也不证明运行兼容。具名排除该修订，不用它填正式 Research 历史索引。

## 第二轮来源定点

- **Meta。** 官方 [Publications 第 7 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=7) 实读 09-22、09-15、09-08、09-02、08-22、08-14 等日期组，在 09-02 与 08-22 之间无目标日。第 6 页抽到 09-23/24 主体组，不把目录里插入的旧推荐当时间邻居。[Deep Think with Confidence](https://ai.meta.com/research/publications/deep-think-with-confidence/) 官方页标 08-22；[2508.15260v1](https://arxiv.org/abs/2508.15260v1) 已在仓内 [08-23](../../23/README.md) 精确版，未另发现本次定点目录中的当窗新事件。DINOv3 列为 08-14，不把当窗 Research 展示位当成首发。关闭本次正式目录的具名日期问题，不称覆盖 Meta 所有流。
- **Anthropic。** 在已存原页只读试点人口字段：1,000 是计划招募的 Max 用户，不是已完成样本或误拒统计；页面日期与后续更新身份不合并。此轮作为具名试点说明，未找到可单独采用的良性误拒/效用或新增通用权限合同，不记候选；不读操作或构造，待独立抽查该排除。
- **Google / MiniMax。** Google 原生 [NLP Publications](https://research.google/pubs/?category=natural-language-processing) 实得 Year 与 Research Area 过滤，但可读 2025 计数是全年字段，本窗日级题—日配对未恢复；保已有 Blog 与 DeepMind 选编的窄净结果。MiniMax [中文 Blog](https://www.minimaxi.com/blog) 实际重定向到 `minimax.cn/blog`，没有目标日切片；[08-11 官方挑战说明](https://www.minimax.io/news/minimax-150000-ai-agent-challenge) 的 08-25 是截止日、不是机制发布。重开条件分别为目标日有效 Pubs/完整题名日标，以及官方中英或 Agent 同期技术卡/原稿；可见范围不能供应正面证据。
- **Qwen / DeepSeek / 智谱。** [Qwen 旧 Blog 首屏](https://qwenlm.github.io/blog/) 实有 09-23 与 08-19 夹窗，结合 08-25 的已读制品 diff；不外推新官网其它流。[DeepSeek V3.1 原发布](https://www.deepseek.com/news/deepseek-v3-1/) 为 08-21；官方 [V3.1 主历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1/commits/main) 和 [Base 主历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1-Base/commits/main) 实得 9/8 条，两个命中流均由 UTC 08-22 跳到 08-26，端点各自全在本 BJT 窗外；08-26 的 UE8M0 配置不是本窗触发。智谱 [官方发布说明](https://docs.z.ai/release-notes/new-released) 可读最旧标签到 2025-09-30，不能补当窗 Research 主目录；保制品依赖声明正控。
- **ERNIE。** 实取 [父版 VL](https://raw.githubusercontent.com/PaddlePaddle/ERNIE/08fbf8c3e046701b6c1b8b564452b5690eac772f/ernie/modeling_moe_vl.py) 和 [新 VL](https://raw.githubusercontent.com/PaddlePaddle/ERNIE/aaa95ccde08917fd383179b6168652aded5088c5/ernie/modeling_moe_vl.py)，另实取同两 SHA 的 [父版 PP](https://raw.githubusercontent.com/PaddlePaddle/ERNIE/08fbf8c3e046701b6c1b8b564452b5690eac772f/ernie/modeling_moe_vl_pp.py) / [新 PP](https://raw.githubusercontent.com/PaddlePaddle/ERNIE/aaa95ccde08917fd383179b6168652aded5088c5/ernie/modeling_moe_vl_pp.py)。VL 的三处生产点及三个消费点从仅判 recompute 改为同时接纳 sparse；PP 174–188 与 766 同改。PP 的 gather 分工在父版已有，变化是 sparse 配置现在也进入该分支，不是新造 gather 机制。只采受影响的制品正确性，不授端到端验证。

## 原榜主题补检和代表排除

本地原榜按 Subjects 字段重算 12 类出现数，含主类/交叉标签，列顺序 New/Cross/Replacement，不可跨类相加：CL 110/1/54，LG 109/21/79，DC 5/1/7，AI 134/9/81，CV 66/12/50，RO 16/1/10，AR 5/0/0，PL 6/0/1，OS 1/0/1，PF 2/0/4，IR 18/0/8，MA 9/0/3。该表是原榜内的日期切片，不等每类目录全量读过。补检词组含 LLM / foundation model / tokenizer / reasoning / distill / RL、world model / VLA / diffusion transformer、memory / RAG / Agent evaluation，以及 Replacement 的 withdrawal / error / major / correction / added 变体；精确版入口限定如下，不形成 681 项宽队列。

| 条目 | 处理 |
| --- | --- |
| New #84 [Jet-Nemotron](https://arxiv.org/html/2508.15884v1) | 已独立准入，作者成稿。单 H100、各模型独立调 batch，64K 吞吐不与 256K 峰值混用。发现[作者仓 README](https://github.com/NVlabs/Jet-Nemotron)回顾写 08-22，但指的是同一 arXiv 技术报告，未给更早独立正文；[08-22 官方 CS 原榜](https://web.archive.org/web/20250822115302id_/https://arxiv.org/list/cs/new)实取 HTTP 200，New 395 项且整页无该 ID；本窗原榜明确 New。保留该口径差异供独核，不凭 README 把公告移日。正式 NeurIPS 稿不重列。 |
| New #237 [FoCa](https://arxiv.org/html/2508.16211v1) / #238 [OmniCache](https://arxiv.org/html/2508.16212v1) | 已独立准入，作者成稿，分别采用 FLUX 特征预测/校准与 CogVideoX 轨迹择步/步内噪声校正。不请求停查源、不用其读数；区分时延、FLOPs 与质量反侧。 |
| New #331 [OPERA](https://arxiv.org/abs/2508.16438v1) / #367 [FLAMES](https://arxiv.org/html/2508.16514v1) | 已独立准入，作者成稿；只采静态多跳 QA 中固定架构训练臂及单独模块消融、固定合成输入下的严格答案筛选与题目保留。 |
| New #77 [Spatial Policy](https://arxiv.org/abs/2508.15874v1)、#276 [IVA](https://arxiv.org/abs/2508.16292v1)、#391 [MV-RAG](https://arxiv.org/abs/2508.16577v1) | 已独立准入，作者成稿：仿真反馈接口、真假前提任务分别评价、检索条件与域外/域内证据。机器人不采物理操作细节。 |
| Replacement #447 [矩阵感知](https://arxiv.org/html/2309.01796v2) | 已独立准入为重要修订，作者成稿。v2 §2.2/Theorem 2.9 比 [v1](https://arxiv.org/pdf/2309.01796v1) 新增 mini-batch SGD 界；不将每步独立重采的 Gaussian 测量类比成固定训练集上的 LLM SGD。 |
| Replacement #497 [2412.16761v3](https://arxiv.org/abs/2412.16761v3) | 当前精确事件是撤回：官方历史明确 v3 withdrawn，说明涉及前一 v2 的 Assumption 1 与 Fig. 3b。无已采纳来源证据，不收、不评分、不为旧版寻求替代。 |
| New #7 [InteChar](https://arxiv.org/abs/2508.15791v1)、#148 [ERA](https://arxiv.org/abs/2508.16050v1)、#259 [FedLLM](https://arxiv.org/html/2508.16261v1)、#303 [MizanQA](https://arxiv.org/abs/2508.16357v1) | 分层普通排除：古文字字表/数据；普通视觉分类检测蒸馏而无基础模型边界；综述/访问分类图；法律地区题集且未识别独立的通用评价缺口。特指这些题摘，不作全榜同类否决。 |

## RFSQ 主类公告定点

本轮只定位 `2508.15860`。精确 v1 主类为 `eess.IV`；Wayback available 查该分类 `/new` 的 08-21、08-22、08-25 12:00Z 三个请求均回最近 08-09，CDX 同期该精确入口回空数组。转到包含并标注该主类的官方 EESS 聚合公告，按日取 10:00–15:59Z 的首个去重回放：

- [08-21 官方 EESS 公告](https://web.archive.org/web/20250821101532id_/https://arxiv.org/list/eess/new)和 [08-22 官方 EESS 公告](https://web.archive.org/web/20250822101847id_/https://arxiv.org/list/eess/new)均实取 HTTP 200，页头对应日期，New 43/38 项，整页无该 ID。
- [08-25 官方 EESS 公告](https://web.archive.org/web/20250825100122id_/https://arxiv.org/list/eess/new) HTTP 200，页头 Monday, 25 August 2025。New 第 2 项、25 项全显；ID `2508.15860`、精确 HTML `2508.15860v1`、primary-subject `eess.IV` 三者同条。本地原件 `/private/tmp/asd-0826-eess-20250825100122.html`，SHA-256 `58413c2eed5f2c1c243570e9e9a7864bbf88719df5f0e3320c64bee09b4ac45e`。这是以主类身份进 New 的公告，不是从 CS Cross 推首发。
- [官方 v1](https://arxiv.org/abs/2508.15860v1)提交 UTC 08-20 15:18:59；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2508.15860) `arxiv.content`、`findable`、`registered=2025-08-25T01:21:17.000Z`。按公告日程最早界为 BJT 08-21，最晚界 BJT 08-25，单靠组合不能确定日；`Updated` 不重命名为公开时间。[独立复取的 12:00Z 回放](https://web.archive.org/web/20250825120035id_/https://arxiv.org/list/eess/new)给出相同指纹与榜位，直接公告判为 08-25，日期待办关闭。

## 本轮作者来源收尾

- **Google。** [Pubs 原帧](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/)的筛选维度只有 year/team/research area；页面卡片的 2025 字段有年份和会议标签，未恢复到日。当前 Pubs 的 year=2025 和按正式机构域名检索目标日标题只作定位，不替代原始题目日期配对。[Google Labs 08-25 公告](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebook-lm-audio-video-overviews-more-languages-longer-content/)实读只新增 NotebookLM 视频摘要语言范围和音频长版，未披露可分离的模型、训练、检索或系统变化；[Gemini 模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Model-Card.pdf)的 08-25 是排行榜观察日，不改变 08-26 正式发布。
- **智谱。** [当前 Research「全部」](https://www.zhipuai.cn/zh/research)首批卡片最旧到 2025-12-09；按页面「查看更多」使用的 `page` 参数实取[第 2 页](https://www.zhipuai.cn/zh/research?page=2)，最旧日标 2025-12-07、服务端数据 `hasMore=false`，[第 3 页](https://www.zhipuai.cn/zh/research?page=3)仍同日期切片，到此停止。[08-25 公示原文](https://www.zhipuai.cn/zh/news/97)列会议决议与联盟治理，无技术报告、制品或方法差额；不把公示或既有依赖差分当 Research 原目录。
- **MiniMax。** [英语 Speech 2.5](https://www.minimax.io/news/minimax-speech-25)与[中文同发布](https://www.minimax.cn/news/minimax-speech-25)均标 08-07；海螺首尾帧[英文页](https://www.minimax.io/news/minimax-hailuo-02-start-end-frames-feature-is-now-live)标 08-28、[中文页](https://www.minimax.cn/news/%25E5%25AE%259A%25E4%25B9%2589%25E6%2596%25B0%25E4%25B8%2580%25E4%25BB%25A3%25E9%25A6%2596%25E5%25B0%25BE%25E5%25B8%25A7%25E6%25B5%25B7%25E8%259E%25BA%25E9%25A6%2596%25E5%25B0%25BE%25E5%25B8%25A7%25E4%25B8%258A%25E7%25BA%25BF%25E6%259C%2580%25E5%25BC%25BA%25E5%25A4%258D%25E6%259D%2582%25E6%258C%2587%25E4%25BB%25A4%25E9%2581%25B5%25E5%25BE%25AA%25E6%259E%2581%25E9%2599%2590%25E7%2589%25A9%25E7%2590%2586%25E5%258A%25A8%25E6%2580%2581)标 08-29，两个页面日期均窗外，不仲裁时区或移动旧归属。[08-11 官方 Agent 挑战](https://www.minimax.io/news/minimax-150000-ai-agent-challenge)写的是活动截止。现 [Agent 技术入口](https://agent.minimax.io/docs/techblog)重定向到现行 Code Research，正文没有 2025 标签。只收具名负例，不把日期夹窗当全目录。
- **ERNIE。** [中文技术 Blog 第 2 页](https://ernie.baidu.com/blog/zh/page/2/)直接显示 09-12 / 08-14 相邻技术帖。默认分支查询实得 9 条；按实际 patch 折叠两条合并：`d1a22a71` 合并 `88e64fd2`，只将 function-call 示例数据改回独立 processor，`72ac7dc8` 合并 `011f7998`（上文的进度条/计时修复）。`cf6cbb2b` 只改示例输出目录。[08fbf8c3](https://github.com/PaddlePaddle/ERNIE/commit/08fbf8c3e046701b6c1b8b564452b5690eac772f)将 full recompute 的范围从外层包装移到 resampler，并增加四个视觉/时间线性层的 LoRA 匹配项；证明目标参数及重算包围范围变化，不证明训练收益。[f7c8d1d2](https://github.com/PaddlePaddle/ERNIE/commit/f7c8d1d292a903c1c29a5f6edc90daa8b64055d7)的 auto-PP 示例改框架入口、stage payload 和按 rank 放置层，且同时改 MoE 算子和配置；对照仅支持调用方迁移，不能把混合配置解释为独立调度机制或训练正确性验证。

## ERNIE 公开合入定点

对三条公开 GitHub Pull 页面均用 `curl --compressed` 实取 HTTP 200，读嵌入 JSON 的 `mergedTime`、`mergeCommitSha`、`baseBranch`。时间为合入事件，不是 PR 创建日、提交日或整个版本的首发。页面当前 `defaultBranch=release/v1.5` 不是 2025 年默认分支的证据。

| 事件 | 公开合入字段 | 处置 |
| --- | --- | --- |
| [#1160](https://github.com/PaddlePaddle/ERNIE/pull/1160) | `develop`；`2025-08-25T07:20:57Z`；`aaa95ccde08917fd383179b6168652aded5088c5` | 独立准入 6，接口纠错只深入受影响路径；[成稿](../../26/README.md#4-证据与知识整合)只证静态接口 |
| [#1168](https://github.com/PaddlePaddle/ERNIE/pull/1168) | `develop`；`2025-08-25T07:20:32Z`；`08fbf8c3e046701b6c1b8b564452b5690eac772f` | 独立准入 5，标准审阅，只取 LoRA 目标与视觉重算范围的两个差额 |
| [#1182](https://github.com/PaddlePaddle/ERNIE/pull/1182) | `release/v1.1`；`2025-08-25T12:29:05Z`；`74ebdee675a6dd56ff5ddf7112bb2c5326b7951c` | [独立准入 5](INDEPENDENT_TAIL_ENTRY_20261123.md#成稿读回与机构准入)，以发布分支事件计一次；只深入 async-save 入口约束，[成稿和仅报告已签](INDEPENDENT_TAIL_ENTRY_20261123.md#2026-11-24-独立日级验收) |

`8aa7bf86` 的 [GitHub 提交页](https://github.com/PaddlePaddle/ERNIE/commit/8aa7bf86525f03449d271bbd5b3362d420e53166)只见 author/commit 时间同为 08-25 20:22:42 +08:00、`pushedDate=null`，不能用它定公开日。定点流读 [08-25 UTC 12 时 GitHub 公共事件原样归档](https://data.gharchive.org/2025-08-25-12.json.gz)，repo 限为 `PaddlePaddle/ERNIE`。事件 `53792380790` 为 `public=true` 的 `PushEvent`，字段 `created_at=2025-08-25T12:29:06Z`、`ref=refs/heads/release/v1.1`、`head=74ebdee675a6dd56ff5ddf7112bb2c5326b7951c`，commits 含 `e771fca5b1793c048f9b96e082bf2ce64415371e`。从该 head 回到 #1182 公开 PR，且[正式合入提交](https://github.com/PaddlePaddle/ERNIE/commit/74ebdee675a6dd56ff5ddf7112bb2c5326b7951c)确实以该 `e771fca5` 为第二父节点。用两份[原提交 patch](https://github.com/PaddlePaddle/ERNIE/commit/8aa7bf86525f03449d271bbd5b3362d420e53166.patch)／[发布分支 patch](https://github.com/PaddlePaddle/ERNIE/commit/e771fca5b1793c048f9b96e082bf2ce64415371e.patch)复算 `git patch-id --stable` 同为 `b4477dc08e611e712d8ab1c27568c421c37464f8`。此为官方发布分支的等价公开合入，不推断 `8aa7bf86` 本身在当时默认分支的入链时间，不搬移既有日期。

同一补丁中，两类差额分开保留：

- [发布分支父版](https://raw.githubusercontent.com/PaddlePaddle/ERNIE/fb7132a8d59df13c787b267208107ed4900a5258/erniekit/train/vl_sft/pretraining_trainer.py#L714)／[合入版](https://raw.githubusercontent.com/PaddlePaddle/ERNIE/74ebdee675a6dd56ff5ddf7112bb2c5326b7951c/erniekit/train/vl_sft/pretraining_trainer.py#L714)显示，`pretraining_trainer.py` 在交给 `paddleformers.trainer.Trainer` 前删除 `use_async_save = use_async_save and save_sharded_model and load_sharded_model`，`use_async_save` 本身仍默认 `False`。示例 YAML 同时去掉显式分片开关。只证 VL trainer 不再提前覆盖请求，不证父类支持任意组合、格式兼容、精确恢复或异步缩短停顿。
- `preprocess_args.py` 将默认 `video_fps`、最小帧数、最大帧数从各自的 `-1` 改为 `2`、`16`、`480`。这是另一个输入默认值，不是异步保存或恢复能力的依据。

## 日级收尾抽样

- **作者读回。** 从已存官方 CS 原榜读三栏标题及 #7、#259、Cross #432 的完整题摘：依次是历史文字字表及语料、联邦调优综述、只有图像分类台架的排序蒸馏，未得本项目的可分离新命题。EESS 只断言官方 New #2、`eess.IV` 与 RFSQ 精确 v1 同条，不重新扫描 EESS。Seed 两份原 JSON 分别实数 18／15，`next_page_token=20`，复算北京时间日标分别在 09-01／08-13、09-09／08-21 跳过目标日且切片已覆盖到更早月份。智谱 Research 第 2 页原件的 `hasMore=false`、最旧 12-07，不能补八月历史。以上为作者收尾抽样。
- **已签的独立抽样。** [首批回执](INDEPENDENT_ENTRY_20261123.md)的普通代表排除为 #47、#54、#169；[尾批回执](INDEPENDENT_TAIL_ENTRY_20261123.md#成稿读回与机构准入)另核 #148、#303 以及 #497 的精确撤回和 #579/#614/#650 的有限版差，实查 Qwen、Kimi、ERNIE 日期夹窗并读回 Google、智谱、MiniMax 的停止边界。未检查普通排除的其余人口和无触发的站点全史，不将样本扩大为 681 项逐项检查；混元零请求。
