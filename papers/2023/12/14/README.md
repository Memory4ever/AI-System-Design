# Daily Research — 2023-12-14

**规范：** V3
**窗口：** 2023-12-13 ～ 2023-12-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T02:46:57+08:00

## 1. 结论

已恢复 12-13 的 arXiv 公告与 Gemini API 当期披露。十八项中，补入的三项分别比较离线求解器搜索预算、视觉 token 合并的质量与实测吞吐、以及固定上下文内的差分观测历史。SGLang、VILA、FreeInit 三处实际 Books 写入及整日报告已独立复核通过；同族不重计与历史档案限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research/Blog exact CDX 无窗内记录；[右壁 Research](https://web.archive.org/web/20231214005351id_/https://openai.com/research)实际读出目录，窗外 | 受阻 | 缺同期可枚举目录或具名技术正文；商业合作不作技术发布 |
| SRC-ANTHROPIC | Research/News exact CDX 200 无窗内档案 | 受阻 | 缺同期可枚举 Research 或具名技术原文 |
| SRC-GOOGLE-AI | [Gemini Pro API 公开披露](https://blog.google/innovation-and-ai/products/gemini-api-developers-cloud/)原发布时间 15:00 UTC，本窗；Imagen 2 Cloud 超本窗右界；[旧 Pubs 定点](../_sources/daily-20231214/TERMINAL_HANDOFF.md#机构与触发)未恢复 | 受阻 | 只凭可枚举同期 Pubs 或具名原件定点重开，不用现行目录证明全集 |
| SRC-META-AI | [Research 左壁](https://web.archive.org/web/20231212080457id_/https://ai.meta.com/research/)可读、窗外；[Llama Guard 的 12-07 作者页与两版](../_sources/daily-20231214/TERMINAL_HANDOFF.md#已做的定点代表处置)已核同核心 | 受阻 | 需同时期可枚举 FAIR 目录或具名技术新证；不重计当前稿，也不证明全站零 |
| SRC-QWEN | [官方代码日切](../_sources/daily-20231214/DISCOVERY.md#历史-research-与代码日切)，Qwen 唯一差分为图片更新，Qwen-VL 当页无提交 | 已检查 | 仅所核两仓入口和旧博客第 9 页 |
| SRC-DEEPSEEK | [两个主支确切日切](../_sources/daily-20231214/DISCOVERY.md#历史-research-与代码日切)实际 200、末页未见提交 | 受阻 | 同期机构目录或具名原件缺失，不当全站零 |
| SRC-MOONSHOT | Kimi Blog exact CDX 200 无记录 | 受阻 | 缺具名原件或同期可枚举目录 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问 | 受阻 | 仅经用户授权恢复 |
| SRC-ZAI | [CogVLM 实际差分与关联 PR 复取](../_sources/daily-20231214/TERMINAL_HANDOFF.md#机构与触发)给出有界兼容线索，未证公开时钟；ChatGLM3 回带是窗外文档 | 受阻 | 只凭当窗可定时 PR/发布原件或同期 Research 目录重开 |
| SRC-BYTEDANCE-SEED | [2023 US/CN 论文和博客 API 实查](../_sources/daily-20231214/DISCOVERY.md#机构日期定点补核)，US 论文实返 11/12，CN 未返实体 | 受阻 | 缺一条 US 论文实体、CN 实体与可定日的技术原件；不把缺口写零 |
| SRC-BAIDU-ERNIE | [厂商千帆月表](../_sources/daily-20231214/DISCOVERY.md#机构日期定点补核)与[旧技术博客](../_sources/daily-20231214/TERMINAL_HANDOFF.md#机构与触发)实查；§4 只收当期 flag 公告 | 受阻 | 需可枚举同期研究档；字段行为只凭同期 schema/响应例证重开 |
| SRC-XIAOMI-MIMO | [发行人披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首个 MiMo 开源推理模型为 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | 两域技术博客 exact CDX 实取 200、无该日载荷 | 受阻 | 缺可定时的同年技术正文或可枚举目录 |
| SRC-ARXIV | [三份实际原榜](../_sources/daily-20231214/DISCOVERY.md)同为 384/31/229；SGLang 的 New 榜、同期下界与 DOI 上界互证；[末轮四项 New 和六组 Replace](../_sources/daily-20231214/TERMINAL_HANDOFF.md#独立终筛反馈的四项-new)有具名处置 | 已检查 | 限声明的主题切片；不是逐篇深审或跨站无遗漏 |
| SRC-OPENREVIEW | [NeurIPS CST 窗口、两场海报与主要示例](../_sources/daily-20231214/TERMINAL_HANDOFF.md#机构与触发)已定点实查；所查具名项有明确早稿 | 已检查 | 限所查场次与原件，不用会期代发布日，不扩扫全部审稿 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v1](https://arxiv.org/html/2312.07104v1) | 2023-12-13 | 把程序的分支结构转成前缀预热与 radix 复用机会，配合缓存感知调度；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#radixattention-的直觉) 公共冷前缀的解释器与后端分工，独立写后见 §5 |
| [Gemini Pro API 正式披露](https://blog.google/innovation-and-ai/products/gemini-api-developers-cloud/) | 2023-12-13 | 供调用者区分文本、图文模型入口，以及同一模型在不同接入面的控制条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch62 已有能力和策略边界；该版额度及支持形态是历史事实 |
| [千帆 ERNIE 响应字段变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) | 2023-12-13 | 3.5/4.0 新增安全相关的响应字段，属于客户端可观察契约，而非安全效果；2 + 2 + 1 = 5 | 标准完成 | 仅报告：日志能确立发布事实，不能确立字段行为 |
| [CWM Physion v1.5 评价事件](https://arxiv.org/pdf/2312.06721v1) | 2023-12-13 | 在已有视觉反事实查询上补 OCP/OCD 和帧数消融，四帧反而退步；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch25 的有界评价差额，不重计方法首发或物理干预 |
| [Honeybee v1](https://arxiv.org/pdf/2312.06742v1) | 2023-12-13 | 视觉投影器的局部信息与 token 数分别受控；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的受限模块对照，不审批部署净时延 |
| [HyperRouter v1](https://arxiv.org/pdf/2312.07035v1) | 2023-12-13 | 冻结超网络、训练条件 embedding，并区分训练生成与推理预生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch21 的模型形态和 k 限制，不签稀疏系统净省 |
| [VILA v1](https://arxiv.org/pdf/2312.07533v1) | 2023-12-13 | 冻结/更新 LLM、图文交错与 SFT 文本回混在配套模型上分别对照；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 阶段交接](../../../../books/part-04-training-system/28-pretraining.md#mid-training能力生产链中的独立阶段)的三路验收，独立写后通过 |
| [FreeInit v1](https://arxiv.org/pdf/2312.07537v1) | 2023-12-13 | 重整推理起点的低频相关性，以去噪循环开销换时序一致性；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 频带与噪声时钟](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#频带噪声时钟与执行网格分别改变什么)的重整起点，独立写后通过 |
| [EgoPlan-Bench v1](https://arxiv.org/html/2312.06722v1) | 2023-12-13 | 分别给出任务目标、第一视角当前观测和此前进展，测下一动作选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 不把离线排序和少数演示升为闭环控制指标 |
| [HACL v1](https://arxiv.org/html/2312.06968v1) | 2023-12-13 | 在视觉桥接训练中显式加入基于正描述改写的错误语义难负例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已有难负例与表示分责；保候选人工真值、生成评价和预算边界 |
| [On Diverse Preferences v1](https://arxiv.org/html/2312.07401v1) | 2023-12-13 | 按来源计算偏好梯度并给每批重配目标权重，分验排序准确率与校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31 的单模型权重干预对照，不等策略对齐或标注共识 |
| [MP5 v1](https://arxiv.org/pdf/2312.07472v1) | 2023-12-13 | 将和子目标有关的主动感知、执行终止检查与反馈重规划分开验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 的封闭游戏对照，保主表标签冲突，不带入真实环境保证 |
| [Model Breadcrumbs v1](https://arxiv.org/html/2312.06795v1) | 2023-12-13 | 在同底座的任务差值上逐层去掉两端再合并；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28 既有合并与独立回归边界，不授全任务保留 |
| [LLM-ROM v1](https://arxiv.org/html/2312.07046v1) | 2023-12-13 | 从校准输出决定低秩投影，再折进线性权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，规模改变可翻转效果，不授实机速度 |
| [MaxQ v1](https://arxiv.org/html/2312.07061v1) | 2023-12-13 | 多轴软权重与逐步 N:M 掩码分开，收尾再折叠；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，区分实际训练、可表达结构与未测部署 |
| [USF v1](https://arxiv.org/pdf/2312.07243v1) | 2023-12-13 | 固定噪声模型，按步选择数值求解策略，再离线搜索组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，低 NFE 与搜索/部署净费用要分账 |
| [Turbo v1](https://arxiv.org/pdf/2312.07408v1) | 2023-12-13 | 对逐层合并同时比较相似冗余与语义价值，改变有限 token 预算的保留选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，保任务质量和真实吞吐两条反侧 |
| [diff History v1](https://arxiv.org/pdf/2312.07540v1) | 2023-12-13 | 保留窗口起点的原观测，用相邻观测差分容纳更多已观察步骤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch77，限短时原始观测表示，不替持久记忆或可靠恢复 |

[首批具体材料及排除理由](../_sources/daily-20231214/DISCOVERY.md)记录在过程稿；未在此将首批视为完整候选表或零命中。

## 4. 证据与知识整合

### [SGLang v1](https://arxiv.org/html/2312.07104v1)

[§4](https://arxiv.org/html/2312.07104v1#S4)的解释器把 prompt 操作排到异步 stream，遇到读取生成结果等依赖再同步；可跟踪的程序还可编成图并改写，但 [§7](https://arxiv.org/html/2312.07104v1#S7) 明写当时编译跟踪不支持数据依赖控制流，且未实现语法约束解码。v2 压缩 FSM 与 JSON 对照不属于此稿。[§5](https://arxiv.org/html/2312.07104v1#S5)维护 token 前缀的 radix tree、活跃状态和叶端 LRU，按匹配前缀长度组织连续合批；命中只省重复历史前向，不省本分支的 decode 及读历史 K/V。其 v1 运行时只把待处理请求与**已有**树比较，尚不索引所有待处理共享前缀。[§6.4 图 10](https://arxiv.org/html/2312.07104v1#S6.F10)以有/无解释器前缀提示作比较：解释器遇到明确 fork 先提交公共前缀，等缓存可供复用后再发分支；已到后端的陌生请求则仍靠后端命中判断。已存在前缀的场景不一定从提示中另获益，简单 MMLU 各策略表现接近。

[§6.1–6.2](https://arxiv.org/html/2312.07104v1#S6)多数 7B 试验是单 A10G 24GB，Llama/CodeLlama FP16，LLaVA 例为 4 bit；吞吐分母是大批量下的 program/s，延迟是单程序不合批的平均，不是线上 p99。五样本 MMLU 作者报 4.4 倍于本组最近对手，但 vLLM v0.2.2、Guidance v0.1.4/llama.cpp、LMQL v0.7.3/Transformers 的功能、合批及后端并不等价；不把该值或较大 ReAct 模型的 5 倍单归 radix 或解释器提示，不推广到现在的引擎/API，更不估生产 SLO。共享稀少、cache 紧张或需受控排队时，避免抢占本来就可执行的请求，必要时保留直接逐请求运行。

### [Gemini Pro API 正式披露](https://blog.google/innovation-and-ai/products/gemini-api-developers-cloud/)

原页 `datePublished` 位于 BJT 12-13 23:00；[开发者同步说明](https://developers.googleblog.com/its-time-for-developers-and-enterprises-to-build-with-gemini-pro/)列出当时 Gemini Pro 文本输入/文本输出和 Gemini Pro Vision 文本加图片输入/文本输出。API、AI Studio 和 Vertex 的对外开放不等于重新发布 12-06 基座；首发稿的 60 request/min 是试用/额度声明，不是批处理吞吐、服务 SLO 或现在的配额。同一模型的接入还受平台的数据控制及可用选项限制；不能由能调用模型推出视觉版本与文本版本工具能力一致，更不推内部架构或成功执行外部工具。只留历史接口边界。

### [千帆 ERNIE 响应字段变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)

厂商逐日变更表的 12-13 条目给 ERNIE 3.5/4.0 响应新增 `flag` 的日期、方向和范围。[旧 3.5/4.0 原链](../_sources/daily-20231214/DISCOVERY.md#机构日期定点补核)当前已跳平台入口，未取得同期 schema、值、示例或评测。只报告机器接口层多了一个信号，不将字段当拒绝、截断、拦截、默认行为或保障。接口消费者只有拿到同期契约才可据此分支；本稿无行为主张，无 Books 采用。

### [CWM Physion v1.5 评价事件](https://arxiv.org/pdf/2312.06721v1)

[六月 2306.01828v1](https://arxiv.org/html/2306.01828v1)已有前帧密集、后帧稀疏遮罩和视觉反事实查询，Physion 当时是引用；本窗只收十二月 [§4](https://arxiv.org/html/2312.06721v1#S4)的新评价。Table 2 用 Physion v1.5 分开接触预测 OCP 和动态分组 OCD：K400 上预训练的 CWM ViT-L（304M）为 76.1/88.7，304M DINOv2 为 72.2/85.5，但预训练数据不同，不能归因于遮罩。Table 3b 在同一方案中一帧 70.6/80.8，两帧 73.9/87.1，四帧反降至 68.7/77.7；Table 1 的零样本读出不是同一测量。改变可见 patch 是查询预测器，不等实际场景执行动作；不从合成评价推物理闭环、查询费用或扰动覆盖。

### [Honeybee v1](https://arxiv.org/pdf/2312.06742v1)

§3.2/Figs. 3–4 的 C-Abstractor 用卷积和池化保持局部结构，D-Abstractor 用可变形注意力给聚合读入空间参考点；都不是把任意视觉细节无损压进固定 token。§5.1–5.3 使用短配方的 Vicuna-7B、CLIP ViT-L/14、224 输入并单列 projector。Table 3 的归一均分，C-Abstractor 144 token 为 53.5，高于线性 256 token 的 52.6，但 OL 为 66.7 对 70.8，方向相反。§5.4/Table 4 的混合指令配方另影响整体成绩；Table 7 的秒数只计预训练每步，少输入 token 仍付视觉 encoder 和重排/投影，不能推出服务时延；仅报告。

### [HyperRouter v1](https://arxiv.org/pdf/2312.07035v1)

§§3–4/Fig. 2/Tables 1–3：让冻结超网络从可训练 embedding 产出路由参数，以便表达不完全固定的专家边界；embedding 小不表示冻结权重不占资源，App. A 的推理可预生成正常路由器，又不是每个 token 重跑超网络或实测净加速。受测 WikiText-103/enwik8 的 `k=1` 对比中 SMoE-Dropout 明显退化（PPL 560.93 对 65.17、BPC 3.02 对 1.48），`k=16` 的结果则趋近；不外推普遍倍率。部署仍须观察负载集中、通信和退路；没有路由运行 trace，不作 Ch21 改写。

### [VILA v1](https://arxiv.org/pdf/2312.07533v1)

§3.1/Table 1 固定 Transformer projector、SFT 都更新 LLM，只比较视觉预训练阶段冻结/更新：0-shot 综合分同为 66.8，4-shot 57.6→68.8；OKVQA 0-shot 反为 47.1→44.8。VQA 准确率与 COCO/Flickr 的 CIDEr 混在表内，综合分不是统一准确率；另改 projector 的组不作解冻对照。§3.2/Tables 2–3 的交错文档和图文 pair 含不同文本、图数与 token/图；COYO 只给 51.1/50.3 两个视觉综合值，MMLU 28.8% 对未做文本 SFT 的底座 46.0%，已见三档验收不应互代。同源打散还重新匹配并丢弃文本段，不算纯顺序消融。§3.3/Table 4 回混文本后 MMC4 / MMC4+COYO 的 MMLU 为 51.4/50.9，参照为文本 SFT 的 51.2%，不是 46.0%；不从一项恢复推所有语言能力无损。Ch28 只考虑「视觉零样本、视觉上下文使用、原文本回归」三道独立验收，[写前已通过](../_sources/daily-20231214/BOOKS_PRE_VILA_FREEINIT.md)，保冻结和原文本路径；主对话已写入 Ch28，[独立实际写后](../_sources/daily-20231214/BOOKS_POST_VILA_FREEINIT.md)通过。

### [FreeInit v1](https://arxiv.org/pdf/2312.07537v1)

§3/Figs. 4–6 的训练扰动末端仍可残留视频低频结构；推理的纯高斯起点不含同样的相关性。§4/Fig. 7 先生成一版，用原初噪声按日程把自产 latent 加回末端，再保其低频、换独立新噪声的高频，从新初态重跑去噪。不是再训练、恢复真实未来或保证末端分布相等。§5/Tables 1–2 的 VideoCrafter 时序 DINO 要分列：UCF-101 两表均 89.27；MSR-VTT T1 报 88.72，T2 的 NR/GLPF 报 89.33，不合为一项；去 NR 或改变滤波器有反侧。Fig. 9 边际常在首轮；Fig. 10 比求值计划，不是同完整墙钟或物理运动真值。需算完整去噪、频域处理和画质回归；失配保高斯起点与原采样。[Ch24 窄写前](../_sources/daily-20231214/BOOKS_PRE_VILA_FREEINIT.md)只核自产低频重整起点，主对话已写入 Ch24，[独立实际写后](../_sources/daily-20231214/BOOKS_POST_VILA_FREEINIT.md)通过。

### [EgoPlan-Bench v1](https://arxiv.org/html/2312.06722v1)

§3/T1 的 681 条第一视角视频给 3,355 组选择题；用当前观测与此前动作进展限定同一目标下的下一动作，§3.5 逐候选用模型生成似然排序，而非让候选动作进入环境。§4/T2 普通 Video-LLaMA 27.87%、最高该组 InternLM-Xcomposer-VL 34.40%，四选一的随机参考为 25%；§5.4/T3 配套微调 50.87%、移除对比损失 48.23%，但移除辅助动作识别使 Ego4D 从 41.17% 到 41.39%，并非所有变化都同向。Fig.8 是 zero-shot VirtualHome 中 beam=5 选一路的质性示例，不给分母或实际机器人成功率；离线动作协议、标注来源和执行反馈应分别验。

### [HACL v1](https://arxiv.org/html/2312.06968v1)

§3 让 GPT-4 从正描述生成近邻错误语义，将其作为对比难负例，配合第一阶段的生成损失训练视觉语言接口，第二阶段仍按指令训练。表示距离不是最终文本的忠实度证据。§4.4/T5 LLaVA 无 CL／仅 CL／加入错误描述的 POPE 平均 F1 为 66.48／69.23／78.31；同一个设计在更强 LLaVA1.5 的幅度小，MMHal 2.08／2.09／2.13。§4/T2 LLaVA 的 popular 组召回 99.27→76.60，不能把 F1 当各项更好；T6 同设置解冻视觉编码器也反退。MiniGPT-4 只对约 10M 原语料合成错误描述，LLaVA 分支约 558K 全做；制标和负例队列费用不能抹去。只报告指定评分器/类别分布下的生成回归。

### [On Diverse Preferences v1](https://arxiv.org/html/2312.07401v1)

§2/Fig.2 的 MORE 保留来源划分，在 minibatch 计算各源 reward-head 梯度后求权，再更新整个 reward model；对照是固定混合权、分源顺序更新或独立模型分数集成。§3.1 使用 Pythia-1.4B、五个偏好切片、平衡抽样至每源 17,106 训练对、一 epoch。T1 Hybrid→MORE 平均准确率 60.09→62.35、加权 59.60→61.68、ECE .078→.074，但 OASST1 66.30→65.88；T2 某顺序的平均 62.46 高于 MORE 的 62.35，同时 ECE .076 略差。每批求权及分源采样有成本，作者没完成下游 RLHF，也没系统验证不平衡池或不同底座；这些数值是偏好对的排序/校准，不是共享价值的观测量。

### [MP5 v1](https://arxiv.org/pdf/2312.07472v1)

§3 的 Patroller 以当前目标发起感知查询，执行停止/错误可反馈重规划；§4.1 按每项 50 局上下文判断（人工核终止条件）与 30 局过程任务（计死亡、超时）分验。T3/T13 的 complex 切片，MP5 全局描述 67.5%、目标感知 91.0%，同策略 GPT-4V 是 87.5%。[独立版面复核](../_sources/daily-20231214/EVIDENCE_REVIEW_MP5.md)证实 T4 的缩写与正文相反；按附录 C.2.2/T15 全称列，只读 Diamond full／非情境规划／无具身执行 22%／14%／0%。随机库存丢失下只收 T7/T20 互证的 Diamond 有/无检查 1.33%/0%；Wooden 有检查、Stone 无检查在两表不一致，不拼其它难度。该对照不是开放环境、传感器故障或机器人的恢复保证。仅报告。

### [Model Breadcrumbs v1](https://arxiv.org/html/2312.06795v1)

§3/Alg. 1 对同一底座构造各目标的参数差，每层同时删除极小和极大的差值，再用共享系数叠加回原模型。§4.2/T1 ViT-B/32 的八任务归一准确率，Breadcrumbs 82.35、原 Task Vectors 77.37、随机稀疏 74.00；不是任意模型、不同底座或原始各任务准确率。§4.3 的无需反复验证仅适用于已用少量早期任务定超参后的增量，不消除选参或合并后逐任务回归。底座、原微调、差值/掩码和验证都付费；不改 Ch28。

### [LLM-ROM v1](https://arxiv.org/html/2312.07046v1)

§2 从校准激活的输出协方差决定主轴，投影折进两份线性权重；后续层用前层已压缩后的输出拟合，不是对现有权重直接做 SVD。§3/T1 LLaMA-7B 的约 5.4B 组，未调 ROM 65.0、未调/已调 LLM-Pruner 59.7/63.4；约半规模组却为 47.4 对已调 50.9，参数与 MAC 也没有完全配平。校准样本类型与上下文时长依 T2–4 分看，CPU 能构建不等无数据、服务器峰值变小或两次 matmul 已测净快。Ch49 只留同一工作点的有界比较。

### [MaxQ v1](https://arxiv.org/html/2312.07061v1)

§3 将多轴软系数乘入逐步启用的块 N:M 掩码，收尾把常量折回权重；折叠后仍须验证硬件是否消费该布局。§4.5/T7 ResNet50 ImageNet `1:16` 中 SR-STE→多轴→再加渐进剪枝为 71.5/74.2/74.6，200 epochs 的 75.2 是额外预算。§4.6/T9 在同 RTX 3090 AMP、batch 128 的训练样本/s/GPU，SR-STE 628、MaxQ 502，不能以精度胜出代替训练时钟。论文未实测部署时延；不外推 LLM、`1:16` 原生加速或普遍无损，仅报告。

### [USF v1](https://arxiv.org/pdf/2312.07243v1)

§§3–4 把步点、展开阶、导数近似和校正等放进统一的指数积分框架；S³ 用离线测得的 schedule 质量训练预测器来筛搜索空间，不重训噪声模型，也不是 OMS-DPM 的模型切换。§5/T3 的 Stable Diffusion、MS-COCO 256² 同 5 NFE，默认搜索 FID 16.84 对表中最佳基线 20.59；搜索标签采样与预训练 denoiser 均不含在 NFE 对照内。App. G.3/T16 的 CIFAR-10 固定 2,000 schedules，只把每个 schedule 的搜索样本从 1,000 降为 250，5 NFE FID 6.86→7.84，4 NFE 却 14.94→12.55；不是越省或越多搜索样本必然改善。App. F/T6–7 的额外 GPU 时间与质量对照分别记，不把 NFE 换算成实测墙钟。Ch24 保固定求解器退路，不改书。

### [Turbo v1](https://arxiv.org/pdf/2312.07408v1)

§3 在相似 token 的逐层合并中另加语义贡献评分，避免仅凭接近度先合并对受测任务重要的 token；语义分数只是代理，没证明被压缩 token 均可丢。§4/T4 的 BLIP/Flickr30k 图搜文 R@1，37.0 GFLOPs 时 Turbo 96.8、ToMe 93.7，但作者吞吐列 Turbo 375.0、ToMe 375.6，无合并则 R@1 97.2。生成另见 T5，同表 Stable Diffusion 文生图的无合并 / Turbo ratio 20 为 FID 32.12 / 32.63、吞吐 .32 / .43；不是同检索分母或无损。还需算评分/排序、合并布局与细粒度回归；低质量或无净收益时保原序列或简单合并。不改 Ch23。

### [diff History v1](https://arxiv.org/pdf/2312.07540v1)

§3.3/式(3)–(4) 保留当前窗口最旧的一份完整文本观测，之后以相邻观测的 Unix diff 加动作表示轨迹；已选观察本身不等游戏状态全貌。编码等价须持有起点与完整有序差分，若裁掉锚或中间差分不能保证可重建，部署应重新设锚或回读原记录，原文不测任意截断后的恢复。§4/T2 对 LangHack 的专家片段用同 4,096 token 上限，Raw→Diff 平均视野 8.07→32.5 步、最短 3→4，不是每例 4× 或物理内存减为四分之一。§4.2 的同 124M GPT-2 扩窗后按两种表示分别微调，再在留出 NetHack 实例测回报；非部署切 representation 的单独因果，也不把分数外推真实控制。仍计解析、训练和重新取锚，不将保留窗口改成 Ch77 的长期存储规则。

## 5. 缺口与下一步

- 本窗终态保留项：§2 的 OpenAI/Anthropic/Google/FAIR/DeepSeek/Moonshot/智谱/ERNIE/MiniMax 历史目录，只有取得可枚举同期目录或可定日具名技术原件才逐源定点重开；CogVLM 兼容变化只凭当窗公开事件或确版可读工件重开；Seed 只待缺失实体、日期或具名同期发布；混元仅经明确授权恢复。ICL Markup 只在带同期可见时钟的旧全文或独立评价差额出现后定点重开；USF 仅在找到有公开时钟的较早同核心载荷后重判日期，不宣称全球首发。外部缺件不用于正面证据、Books 或无遗漏断言。
- [六项模型/评价独立回执](../_sources/daily-20231214/EVIDENCE_REVIEW_MODEL_EVAL.md)已消费，均仅报告；CWM 不重计六月同核心，只记十二月 Physion v1.5 评价，候选日期不动。[MP5 独立版面回执](../_sources/daily-20231214/EVIDENCE_REVIEW_MP5.md)只用已互证数值。VILA、FreeInit 的[独立证据/写前](../_sources/daily-20231214/BOOKS_PRE_VILA_FREEINIT.md)和[两处实际写后](../_sources/daily-20231214/BOOKS_POST_VILA_FREEINIT.md)已消费。
- [三项压缩独立证据](../_sources/daily-20231214/EVIDENCE_REVIEW_COMPRESSION.md)已回填 Breadcrumbs、LLM-ROM、MaxQ，均仅报告，保尺寸、参数/算力口径和训练/部署反侧。
- [四项 New 独立校准](../_sources/daily-20231214/CALIBRATION_LATE_NEW.md)已消费：N257/N329/N383 标准证据经终核，均仅报告；N328 workshop 已有标签预训练、MMR 和 LEDGAR 对照，不将 v1 同核心再列。[六组 Replace 独立定点核查](../_sources/daily-20231214/REVIEW_SCOPE_LATE.md)已关闭，不重做。
- [确版代表处置](../_sources/daily-20231214/TERMINAL_HANDOFF.md#已做的定点代表处置)：R626 FP8-BERT v2 仅更正页眉版本和日期；Llama Guard 早有同核心作者材料，本窗只保标注/分母出处误混的防御评价提醒，不重复机制或制品，不采操作性样例。需取得不同确版/新增有界防御对照或明确勘误才重开。
- Books 已落实：主对话写入 Ch51 公共冷前缀职责、Ch28 视觉零样本/上下文/文本能力三路验收、Ch24 用自产低频重整下一轮起点。[SGLang 实际写后](../_sources/daily-20231214/BOOKS_POST_SGLANG.md)与[另外两处实际写后](../_sources/daily-20231214/BOOKS_POST_VILA_FREEINIT.md)均通过；作者未编辑共享正文。
- 千帆 flag：公告事实见 §4；仅取得本窗 schema 或可核历史响应例证时重开行为判断，不因该语义缺口暂停已证公告。

## 6. 复核

复核者：Goodall（非本日报作者，非三处 Books 写者）

结论：通过

- 实核报告路径和 BJT 12-13 来源窗，14 条每日来源和 OpenReview 触发。重取的早、近右界真实榜解析一致，384/31/229 是栏目计数，不是全文覆盖。18 条 §3 家族和 §4 证据逐项对照；其中 16 个在日榜，Gemini Pro API 用作者原始时钟，千帆仅用日账立接口事实。新旧 Gemini 不是同一事件，Imagen 2 独立云稿的原时区落下一窗；不从现行联接补历史日期。
- 复用[独立首批](../_sources/daily-20231214/EVIDENCE_REVIEW_FIRST_BATCH.md)、[模型评价](../_sources/daily-20231214/EVIDENCE_REVIEW_MODEL_EVAL.md)、[MP5 版面](../_sources/daily-20231214/EVIDENCE_REVIEW_MP5.md)、[三项压缩](../_sources/daily-20231214/EVIDENCE_REVIEW_COMPRESSION.md)和[末批准入](../_sources/daily-20231214/CALIBRATION_LATE_NEW.md)。终核 USF v1 T3 同 5 NFE 16.84／20.59、T16 两方向；Turbo v1 T4 同计算量比较与实际吞吐反侧、T5 为另一任务；diff History v1 §§3.3、4.1–4.2 的最老原观测、两个分别微调的模型及固定 4,096 token 分母，不据理论等价签任意截断或真实部署。
- 代表核查：N4 的早披露与 PDF 同核心、N5 的应用边界、N328 workshop 评估不重计；Cross #387 为非目标应用、#391 Rényi 变分目标只给特定构造未建立本窗口下的模型设计比较、#395 新任务适配、#409 的有限维回报 sketch 证据是在表格 MRP/Atari DQN 的条件，不作本项目后训练方法替换。另实际对照[六对精确修订](../_sources/daily-20231214/REVIEW_SCOPE_LATE.md)并核结构性勘误，未逐篇深入全部类别。NeurIPS 限与本窗交集及已定位稿件，不以场次代论文首发。
- Books 限 Ch51、Ch28、Ch24 的三处已落窄改；对照[实际 Ch51 POST](../_sources/daily-20231214/BOOKS_POST_SGLANG.md)和[VILA/FreeInit POST](../_sources/daily-20231214/BOOKS_POST_VILA_FREEINIT.md)，正文已分别引用，没有额外共享写入。§5 外部缺档只按恢复条件重开，当前没有可执行项；机器 V3 仅核结构与一致性。
