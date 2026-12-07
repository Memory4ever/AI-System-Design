# 03-26 首批独立准入校准

复核者：Codex（非本日报作者）。本次限北京时间 2025-03-25 首批准入、代表排除、日期与同核；不签正式证据、Books 或整日。

独立实取 [03-25 CS 原榜](https://web.archive.org/web/20250325125245id_/https://arxiv.org/list/cs/new)：HTTP 200，4,401,057 bytes，SHA-256 `6b1a4f9c41e854432f30e6f6091db6342a872e9755c0b25090611d10b5382c38`。页头 Tuesday, 25 March 2025；785 New / 86 Cross / 603 Replacement。下列具名项逐个从原 HTML 抽取榜位、链接及完整题摘，并对照精确 v1，不把提交时间或抓档时刻当公开时刻。本次不审其余榜项。

## 首批可推进项

| 原榜／精确材料 | 准入校准与正式证据边界 |
| --- | --- |
| New #64 [Curriculum Extraction v1](https://arxiv.org/abs/2503.17494v1) | 通过，2+2+2=6。最终老师的隐藏表示经随机投影构造阶段目标，再接最终老师输出，实际替代保存／挑选老师早期 checkpoint，区别普通一次蒸馏。正式审阅须分开稀疏 parity 定理、Transformer parity 与语言建模，并把全部训练阶段计入预算；不授普遍加速。 |
| New #270 [WindowKV v1](https://arxiv.org/abs/2503.17922v1) | 通过，2+2+2=6。连续 token 窗与组内共享**位置索引**是可拆的设计变量；不把共享索引表述成 KV 张量共享。正式审阅把同保留预算质量、各任务反侧与物理显存/延迟成本分开，12% 名义 KV 比例不等整卡显存。 |
| New #624 [Oaken v1](https://arxiv.org/abs/2503.18599v1) | 通过，3+2+2=7。离线阈值、在线 scale 与专用量化器/内存管理共同决定是否能避免动态 outlier 路径的成本，区别仅改 KV bitwidth。深审以实际 accelerator 和 GPU 的不同硬件路径、模拟/测量及容量/准确度分母为界；不直接采用摘要跨硬件倍率。 |
| New #704 [BitDecoding v1](https://arxiv.org/abs/2503.18773v1) | 通过，3+2+2=7。低比特布局适配 Tensor Core、warp 解包与细粒异步流水是从存储缩减转为可执行吞吐的差额。深审拆微基准、同类低位基线和 128K 单 batch 解码，核 GPU、物理 KV 布局、量化及转换费用，不把最高算子倍率当完整服务速度。 |
| New #759 [xKV v1 §4](https://arxiv.org/html/2503.18893v1#S4) | 通过，3+2+2=7。K 与 V 分别在 prefill 作层组联合 SVD，跨层共享 token 轴低秩基，保留逐层重构矩阵；decode 重构 prompt KV，生成 KV 默认不压。不同于 WindowKV 共享位置索引，也不是共用一份 KV。深审须拆相对另一压缩方法的倍率、原始 KV 体积和 prefill／重构代价，并保留 rank 与分组近似误差。 |
| New #776 [AdaWorld v1 §2](https://arxiv.org/html/2503.18938v1#S2) | 通过，3+2+2=7。相邻帧对经受限的连续概率 latent 表示转移，解码时以前帧加 latent 重建后帧，并用此 latent 对世界模型预训练条件化。深审区分示范转移、少量动作标签适配和实际闭环；瓶颈促使表示聚焦变化，不保证物理解耦或不泄露场景。早公开核验见下。 |
| New #782 [Aether v1 §3](https://arxiv.org/html/2503.18945v1#S3) | 通过，2+2+2=6。射线图表示相机轨迹，同一生成模型以条件掩码区分几何重建、相机轨迹条件预测及目标条件视觉规划。标准审阅用 v1 的消融和数据定义，区分任务训练所用合成数据与继承的预训练基座；不把相机轨迹或归一化深度外推到机器人控制或标定距离。 |
| OpenAI [4o 原生图片发布](https://openai.com/index/introducing-4o-image-generation/)＋[Addendum](https://openai.com/index/gpt-4o-image-generation-system-card-addendum/) | 同一家族通过，2+2+2=6，仅一项。[原安全卡 PDF §§1–2.3](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf) 区分原生 AR 图像与 DALL·E 的 diffusion，并给聊天端调用前拒绝、生成器输入和输出门控。安全反侧只定点读 `not_unsafe` 与 `not_overrefuse`：输入、输出门控作为组合与再加聊天端拒绝比较，不能分别归因，也不给编解码器、服务级成本或部署保证。不提取攻击或规避方法。 |

## 代表性排除

- New #276 [Dataset Distillation for Quantum Neural Networks v1](https://arxiv.org/abs/2503.17935v1)：范围排除通过。原榜完整题摘具体为参数化量子电路版 LeNet、Hermitian observable 及 MNIST/CIFAR-10 的量子执行成本，未给可移入基础模型蒸馏的新条件；不因名称排除一般数据蒸馏。
- New #342 [Query Classification v1 §§3–5](https://arxiv.org/html/2503.18076v1#S3)：代表排除通过。多数票可绕过强 judge，是真实分流，不是 token 验证或目标分布保持。实测限简单多数票，不能把列出的置信判据算作已测；其一致率以 judge 为参照，worker/judge 的 P95 分列，无独立真值下的误放行率或实测端到端分流 P95，尚不能据此建立新分流条件。不因行业领域或名字排除。
- [Hebbia 客户案例](https://openai.com/index/hebbia)：在 [原 RSS](https://openai.com/news/rss.xml) 的旧 `/index/hebbia` 条目确认北京时间 03-25 18:00 和单客户自动化声明。实时跳转后的商业案例不是当日正文的完整副本；当窗可核材料不含匹配质量与性能对照或可复用分流规则，不把宣传百分比纳入候选。
- New #1 [Constitutional AI 评估 v1 §§3.3–3.5](https://arxiv.org/html/2503.17365v1#S3)：不计入本次八项。原文确有同样输入上初答与改答的配对，并记有部分改答向不安全方向退化；不能写成完全没有配对。未见同模型无批评重写的匹配对照或良性请求误拒反侧。给作者的窄停点是判断该防守负例相较现有守卫验收是否增量；不把跨模型/推理模式差别归因于批评环节，不纳入攻击操作。

## 日期与同核抽检

- **OpenAI 图片：** 独立解析官方 [RSS](https://openai.com/news/rss.xml) 的两个原 URL：03-25 11:00Z Addendum、11:05Z 发布，分别为北京时间 19:00、19:05；这是发行方记录，不声称全网首次分钟。两篇互为发布与附属安全评估，不拆项；PDF SHA-256 `8b420728f228fc4f56aa3ddbf33d7e29e44d7776a63731428767643400117f29` 与作者记录一致。
- **Aether：** [当窗作者项目历史快照](https://web.archive.org/web/20250325040811id_/https://aether-world.github.io/) 实取 HTTP 200、5,440 bytes，抓档为北京时间 03-25 12:08:11；题名和三项任务同 #782。按钮虽标 arXiv，实际为作者项目别名，不是 v1/PDF；同核作品不拆项，公告证据仍以原榜为准，不借后续会议版。
- **AdaWorld：** #776 是当窗 v1 原榜位；03-24 17:58:15Z 是提交。实时[作者项目](https://adaptable-world-model.github.io/)链接同一 arXiv 版本族，但没有可证更早的正文时间；前窗未取得项目存档，[ICML 正式论文集](https://proceedings.mlr.press/v267/gao25u.html)属 7 月，不补作早公开。会议评审入口遇验证即停。以已证当窗公告准入；如出现北京时间 03-25 前有日期的同核项目或会议正文，再定点复查归属，不断言全球首发。
- **Gemini 2.5：** [Google 官文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)原始发布的 JSON-LD `datePublished` 与 HTML `meta name="published_time"` 均为 03-25 17:00Z，即北京时间 03-26 01:00，非本窗；`article:published_time` 只有日期。文中另标 March 26 更新 MRCR，不能反填本窗；不涉及另日报处置。

本次只签 8 项首批准入、上述代表排除和时点/同核抽检。后续候选、具名修订、来源覆盖、正式证据和 Books 不在此回执签署范围内。

## 首批八项正式证据与 Books 比差

复核者：Codex（非本日报作者）。对照 [作者证据](EVIDENCE.md) 的精确原件和现行 Books 局部现文；沿用上节准入，不重做日期或来源筛选。结论：八项核心证据与不写 Books 的判断成立；#64、#704 下列两处引文口径请作者在投影报告时修正。不签整日，不签 PRE／POST。

- **#64 Curriculum Extraction，6，标准；仅报告。** [v1 §3、§4.3、§5.1](https://arxiv.org/html/2503.17494v1#S3) 支持从最终教师取中间层，按层固定随机投影，逐段启用学生深度；稀疏 parity 理论、MLP/Transformer 实验、BERT 结果不能互代。Fig. 3a 的 MLP 在百万步时 progressive 略胜，Transformer 切换为 10⁵；BERT §5 损失式最终以被遮盖的真词 one-hot 监督，不笼统写成匹配 teacher logits。**必修：**固定 6,000 步（2,700 课程、3,300 全网）的单层／三层消融，§5.1 正文标 Fig. 4(b)，图注标 (c)；用「§5.1 / Fig. 4 的固定预算消融（原正文与图注子图编号不一致）」，不要只断言 4(b)。单层方案可低于直接蒸馏，不把步数当含教师制备的等 FLOPs。[Ch29 固定投影与阶段目标](../../../../../books/part-04-training-system/29-sft.md#表示匹配的坐标层位与更新职责)已将两类选择分开；本例新增的是具体课程安排和受限比较，不另写一个机制段。
- **#270 WindowKV，6，标准；已有覆盖。** [v1 §2.2、Table 2 与 App. A.4](https://arxiv.org/html/2503.17922v1#S2.SS2) 一组首层只选一次连续窗口位置，组内共享索引而非张量。Table 2 是单 A100 40G、Llama3-8B-Instruct、7,950 输入／242 输出、KV size 512、十次均值；764／894／881 tok/s 及对应 ms/token 不等 TTFT 或 SLO。另在 KV size 2048，Qwen 的组宽 7→14 平均 32.75→27.83，不能把不同表的 KV 预算和指标混用。Ch45 的 Full→Shared 已明写各层用自己的 KV；其 indexer 和本例的实际淘汰不是同一实现，连续窗口的被测工作点可留报告。
- **#624 Oaken，7，深入；仅报告。** [v1 §§4–6](https://arxiv.org/html/2503.18599v1#S4) 的离线每层阈值取代在线排序，不取消在线每 token、分组的 min/max 与 scale；group-shift 还作用于中间组，稀疏值与索引可装进 dense 槽。§6 区分 GPU 上算法段实测、Oaken 完整执行模拟、RTL 功能验证与综合/功耗模型；GPU 量化/反量化存在 warp divergence 的反侧，长度 sweep 中小于 8K 作者报 QServe/vLLM 更快；Table 2 的 0.87% 是作者相对 FP16 的汇总退化，非逐任务保证。Ch45 已要求布局与真实消费者共同验收，Ch54 已将驻留容量与每步物理流量分开；此处独特的槽复用、调度与器件组合可报告，不能将模拟跨硬件倍率提升为选型结论。若将来拟改变实机选型，需同工作负载/质量约束下的完整器件路径和匹配基线。
- **#704 BitDecoding，7，深入；已有覆盖。** [v1 §§3–5](https://arxiv.org/html/2503.18773v1#S4) 低位格式按 MMA 的布局服务，warp 内解包和反量化形成计算操作数，再与异步加载重叠，不是原生两位 MMA。**必修：**A100 Fig. 13 对 Llama-3.1-8B 分 128K 单请求与 **4K** 的 Batches；显存允许的最大 batch 是 Fig. 14 的 **32K** 分页 setting，不能挂到 Fig. 13。KIVI OOM 非零速度，Table 3 的 128K packing 局部开销不是全请求。Table 2 另在 32K 报 LongBench 平均 FP16 48.25 / INT4 48.16 / INT2 47.38。Ch49 现文已有 warp 重排／scale／高精度 MMA operand、tile 双缓冲，以及低位格式不等性能保证；不为该内核实例另起段。
- **#759 xKV，7，深入；仅报告。** [v1 §§4–6、Table 1](https://arxiv.org/html/2503.18893v1#S4) 对当前 prompt 的 K 与 V 分别做组内联合 SVD、共享 token 轴基且逐层保重构矩阵；作者实现压 pre-RoPE K，读取重施 RoPE，新生成 KV 默认保原精度。Llama-3.1-8B 的 64K RULER，原 KV 92.0、同 2.5× 的独立 SVD 90.7／xKV-2 91.4；FWE 84.7→80.6 指原 KV 到 xKV-2（独立 SVD 是 79.5）。§4.1 有局部 prefill 开销陈述，§6 仍明确没有完整系统的 decode 速度／吞吐验证。Ch45 的 LowRAM 已载明 context 拟合、跨层低秩 Key、历史重建/新状态及真实费用；不能说它与 xKV 的 K/V 分别联合分解完全同法。新质量对照可保，不另写 Books 性能选择规则。
- **#776 AdaWorld，7，深入；已有覆盖。** [v1 §§2.1–2.3、§3.2、§5](https://arxiv.org/html/2503.18938v1#S2) 相邻两帧的概率 latent 与当前帧一同输入解码器，重建实际下一帧，并以 KL 瓶颈限信息；仅支持无标签变化条件，不保可识别物理动作。将同一有标签动作示范各自编码再求均值以接入适配，非直接发送给设备。Table 2 的 Minecraft 21.59/0.457 vs 离散条件 21.33/0.465 是三未见环境中的模拟质量，统一 800 步和每动作 100 样本；Table 3 规划平均 44.83%→56.67%，Jumper 68.00%→58.67%，不是 Table 2 的同一评价。作者明示尚不实时。Ch25 在 AFRO 邻接已经区分无标签表示、用真实示教适配和独立闭环验收；均值初始化是该研究分支，不足以改该合同。
- **#782 Aether，6，标准；仅报告。** [v1 §§3.1–3.4、§5.2](https://arxiv.org/html/2503.18945v1#S3) 从已有 CogVideoX-5B-I2V 后训练联合预测 RGB、归一化深度及相机 raymap，用观测/目标帧和轨迹是否可用区分条件；不认证米制深度、执行动作或真实闭环。Table 5 是有轨迹条件的导航像素指标；Table 6 是无动作条件的视觉规划 VBench。后者动态程度两组 in/out 分项恰相同，表报 Overall 为 96.15→95.19，引用须标「表报 Overall」、不私算分母或推命中率。Ch25 已将几何或轨迹输出和下游独立验证分开；联合输出为局部消融，不需写书。
- **OpenAI 4o 原生图片，6，涉及安全门控定点深入；仅报告。** [官方初版安全卡 §§1–2.3、Tables 1–3](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf) 区分调用前聊天拒绝、调用后生成前输入门及生成后输出门。可对比的是按同一评价人群，把聊天拒绝叠加到已有输入＋输出的组合；例如 Table 1 外部测试数据的离线自动回放，`not_unsafe` 0.955→0.971，`not_overrefuse` 0.941→0.856。不能分别归因输入/输出，也不要拼合其他测试人口，或把报告中未实测的门控开销写成量化结果。Ch24 将目标及生成状态/提交分开，Ch72 已把输入检查、交付检查、误拒及各阶段费用分开；此公开材料给的是特定发布的防守对照，不给可写入的 codec、生产性能或普遍防护保证。不采攻击或规避细节。

本次 Books 处置：已有覆盖 3 项（WindowKV、BitDecoding、AdaWorld），仅报告 5 项；无建议写入。未核代码、运行复现或来源全量，不更改准入日或分数。

## 第二批独立准入校准

复核者：Codex（非本日报作者）。仅复核本批具名事项，不重做已签首批。核 [03-25 CS 官方原榜实档](https://web.archive.org/web/20250325125245id_/https://arxiv.org/list/cs/new)，独立副本 SHA-256 `6b1a4f9c41e854432f30e6f6091db6342a872e9755c0b25090611d10b5382c38`。下列十个原榜位置及完整题摘已对到精确 v1；#649 原榜无 HTML 键，精确 v1 PDF 已实取 5,747,716 B。原榜证明北京时间 03-25 的 arXiv 事件，不用提交日；不把这一点外推为排除一切可能的早稿。本节签准入和两个排除，不签作者正式证据、Books PRE／POST 或整日。

- **New #271 [WLB-LLM v1](https://arxiv.org/html/2503.17924v1)：准入，建议深入。** 总 token 数固定仍可能有注意力和传输长尾；从 pipeline 微批的变长文档 packing，再到 context 并行组内按文档切分，分别重分配工作。足以改变选择的不是平均加速，而是联动处理两个不同层级的负载；后续核估算条件、组内均衡与实际吞吐的反侧。
- **New #457 [Jenga v1](https://arxiv.org/html/2503.18292v1)：准入，建议深入。** 固定长度页减少外部碎片不解决不同层的缓存条目尺寸、依赖及回收寿命差异。按条目大小的最小公倍数定义物理页，再按层分配块并表达保留和回收策略，给可验证的替代分支；后续分验物理利用、缓存复用、保真与不适合的层组合。
- **New #201 [CODA v1](https://arxiv.org/html/2503.17760v1)：准入。** 与从零同时学感知压缩和离散码相比，固定既有压缩路径后适配离散化和下游重建，分开已有 VAE 的训练投入和增量 tokenizer 预算。验证重建、码本利用和实际生成消费者，不从 rFID 单项批准替换。
- **New #272 [Noise-Aware Preference Optimization v1](https://arxiv.org/html/2503.17928v1)：准入。** 用有控制的弱化模态生成特定偏好负例，再按代理噪声估计调整偏好损失；改变负例如何构造以及何时下降其训练影响，而非加入更多任意偏好对。后续需分开噪声估计与数据改造、真实遗漏和合成反事实。
- **New #19 [IRef-VLA v1](https://arxiv.org/html/2503.17406v1#S3)：准入。** §III 明确区分对象真实存在与错/不完整指代，后者须报告未找到并给备选，不只回一个最高分框。它改变了 VLA 放行动作前的评价口径；定点核否定与备选的分母、真值图权限和实扫数据来源，不把 benchmark 当实际导航闭环。
- **New #547 [DDIM-InPO v1](https://arxiv.org/html/2503.18454v1#S4)：准入。** 用反演估计不同偏好图的特定中间 latent，再以重参数化 DDIM 把配对优化落到可比较的一步条件；改变偏好更新的目标和支出，不能把一步训练对象当一步完整推理、也不把 400 优化步等同端到端费用。
- **New #649 [Similar v1](https://arxiv.org/pdf/2503.18665v1)：准入。** 将终局奖励拆到动作步的不同监督维度，分开训练数据选择和推理候选重排，非单加一个总体 judge。仍须单列搜索、标注和推理评分全费，人工同意度及单步评价不等自主成功、许可或安全。
- **New #777 [Bottleneck Sampling v1](https://arxiv.org/html/2503.18940v1#S3.SS2)：准入。** 高分辨率首尾/低分辨率中段不是减少每一步分辨率，转折重加噪与时间映射给固定模型无需重训的另一采样方案。后续只取等画质或明确质量取舍、总步数和任务失效人口，不采广告最高倍数作通则。
- **[DeepSeek-V3-0324 中文技术公告](https://deepseek.com/news/v3-0324/)：准入为同家族的实质公告，不重复评分。** 中文官文有 03-25 日标，“模型开源”明说同 base、仅后训练改变，私有部署需一起更新 checkpoint 与用于工具调用的 `tokenizer_config.json`，托管/API 与开放权重上下文声明也不同。这是比 [03-25 API 短讯](https://api-docs.deepseek.com/news/news250325/) 的能力宣称更具体的兼容性披露，并非另一个新模型；[03-24 API 变更](https://api-docs.deepseek.com/updates/#date-2025-03-24) 是别名切换，不搬日、不把早期权重上传认作此次披露。保兼容性和后训练边界，不推特定 RL 算法、等成本能力或工具执行可靠性。

### 第二批代表排除

- **New #325 [(G)I-DLE v1](https://arxiv.org/html/2503.18050v1#S3)：认可排除“新条件分布”主张。** 固定前缀和非空允许集时，§3 Eq. (3)/(7) 在允许坐标上只比原 logits 多一个共同常数；对禁止坐标置 `-∞` 后直接 softmax 得完全相同分布。Eq. (5) 的正向 KL 最小化正确描述条件化，但未增加可采用的分布机制。§4 的 K2-Eval 实际实验不删改；结果区别不能归因于等价公式，需单独对齐允许集、logits processor 顺序、数值与采样，才可重开归因。逐步掩码也不等对整条合法序列条件化。
- **New #703 [AlphaSpace v1](https://arxiv.org/html/2503.18769v1#S3)：认可贡献排除。** §3 确有高度/坐标符号和合成训练，§3.3/Table 1 只对 24 个已结构化的 EB-Manipulation pick/place 动作；相对别的大模型的分数未隔离坐标编码、数据/微调或对象状态来源。§5.2 明写依赖预 tokenize 场景，未给视觉重定位或动态反馈的可采用边界。理由不是“小样本／模拟器就不能入”，而是当前比较没给该项目新的可归因决策；固定消费者的人口匹配/编码消融或可核执行约束可定点重开。

## 第二批正式证据与 Books 比差

独立逐项回读 [作者证据](EVIDENCE_NEXT.md) 与同版原件。八篇论文及一条技术公告的核心证据可推进；以下边界请作者同步。Ch36／Ch54 只有比差结论，尚未签完整 PRE 或实际 POST。

- **#271 WLB-LLM，7，深入；Ch36 窄增量成立。** [§§4.2／5.2–5.3、§6.4](https://arxiv.org/html/2503.17924v1#S4.SS2) 确是新 global batch 入列时按长度桶延迟极长文档，达到微批数量才释放，分到每个微批一个；不保证等待上限或失败恢复。CP 做组内 full KV AllGather 后再按实际 profile 和 kernel padding 估两种 shard 延迟，不将数据层去 padding 当 kernel 无 padding。§6.4 的 0.5 iterations 是每 token 平均，550M 训练曲线接近单批固定 pack 并非等样本或等收敛证明；Fig. 16 的另一基线跨八 global batches，loss 上升，不能拿它当 WLB 等待上界。Ch36 已有冻结 step membership 的 pool，且邻接的有界 lookahead 已讲换共批、次序和恢复，所以**不能把“跨 step 改样本”本身再写一段**。可考虑的唯一窄补充是**有选择地把长度离群项移进跨 batch 同桶等待，达到一轮微批份数再均摊**，不同于固定窗口对全量记录置换。保存队列／样本身份、等待或饥饿、未满 flush 与 restart 是采用前的项目验收/回退条件，不归给论文已实现；保原固定 step 或有界等待方案。
- **#457 Jenga，7，深入；Ch54 窄增量成立。** [§4.3/Fig. 8 与 §5.4](https://arxiv.org/html/2503.18292v1#S4.SS3) 支持同请求尽量同大页、优先用已有归属，必要时另取页，容量不足仍允许借用，故无生命周期/整页释放保证。明确分开全部 empty 与全部 evictable 的父页；正在消费的小页不可逐出，不能把缓存可回收与已空当同一状态。§7 基线是 vLLM v0.6.3 替换 manager，而非跨引擎端到端；Fig. 14 高请求率 TTFT 减少伴 TPOT 增加，保标准 Llama 相近吞吐的反侧。[Ch54 Rimuru 邻接](../../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract)已有 LCM、不同布局、子页全空才能合并及消费完成后回收。只考虑补“放置时把回收时机相近的子页聚拢，减少结束后被别的活请求钉住的大页”，保空闲与放弃有效缓存的区别、低负载驻留/独占和 fallback；不重复论文地址翻译、块规格或已写 Rimuru。
- **#201 CODA，6，标准；仅报告。** [§5.1 与 Tables 2–4](https://arxiv.org/html/2503.17760v1#S5.SS1) 证实 MAR/FLUX 原 encoder-decoder 冻结、卷积 LoRA rank 32 与残差码另训；MaskGIT 独立 500K 步、累计 batch 2048。Table 2 16× CODA-MAR 的 rFID 1.43、码本利用 100%，但 SSIM 59.4 低于 LlamaGen 67.5，不能将重建指标互签，Table 3 生成 FID 又另列。Ch23 的 codec 与消费者分工不缺，原连续 VAE 成本不从训练迭代数免单。
- **#272 NaPO，6，标准；仅报告。** [§3.2／Table 2](https://arxiv.org/html/2503.17928v1#S3.SS2) 把 Box–Cox 形状的噪声代理和对不同对的加权分开：A2 去掉的是 `γ_i`，不要叫成直接把 Eq. (12) 的动态 `q` 关掉；A3 才替为 DPO。CB 58.9／50.0／43.4，视觉支路 VB1 可高至 62.3，说明不同指标/人口不互签。合成负例或似然代理不是真标签噪声率；只报告受限偏好训练对照，不改 Ch34。
- **#19 IRef-VLA，6，标准；仅报告。** [§III-B、§V Table III/IV、§VI](https://arxiv.org/html/2503.17406v1#S3.SS2) 支持把缺失状态和备选质量分别评价。78.3／94.4 是存在分类 F1；图搜索读启发式预生成 scene graph，非与点云模型同一观测接口。94.0% 是解析准确率，61% 是按类别、属性、关系加权的备选相似度，不是接受或重定位成功率。单轮合成语句未盖视角依赖、实际沟通和闭环；保 Ch26 原闭环门槛。
- **#547 DDIM-InPO，6，标准；仅报告。** [§4.2 Eq. (12)–(18)](https://arxiv.org/html/2503.18454v1#S4.SS2) 区分基模型反演近似、一步目标和最终配对损失；不是生成只需一步。Table 1 对 DPO-SDXL 的 HPDv2/HPS 65.81%，但同条件 CLIP 胜率 46.91%，Parti-Prompts/CLIP 42.28%；须同带反侧，自动 scorer 和人评不混，优化步/反演费用不拼成总省。Ch24 保原有限生成与训练责任。
- **#649 Similar，6，标准；仅报告。** 独立读 [v1 PDF](https://arxiv.org/pdf/2503.18665v1) 和 §3–5 表；三个模拟派生量和两个模型评判量不等环境事实。Table 2 同 UGround+Llama reward backbone 的 WebArena 23.4→36.7、Android World 33.0→34.6 是 DPO 训练比较；Table 3 则是候选重排中的推理任务结果。GPT-4o 采轨迹范围与人工标注的训练/评估切分按相应实验绑定，不代未知任务安全、许可或真实执行保证；Ch81/84 的外部执行验收不由过程评分替代。
- **#777 Bottleneck Sampling，6，标准；仅报告。** [§3.2–3.3／Tables 1–3、Fig. 7](https://arxiv.org/html/2503.18940v1#S3.SS2) 支持重加噪和时间移位的受限反侧。必须分名义乘数、FLOP 及实测 DiT 延迟：FLUX 的“3×”档 33.85→14.46s（约 2.34×）；其 GenEval 0.6807→0.6773。视频“2.5×”档 1896→834.7s（约 2.27×）；在同表中“3×”档虽更快，CLIP/VBench 也继续下降。未计整条文本编码/解码，不写成完整请求倍率，Ch24 不固化分辨率路径。
- **DeepSeek-V3-0324 技术公告，受影响兼容性深入；已有覆盖，不写书。** 另取精确两版 [新 JSON](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/raw/f6be68c847f9ac8d52255b2c5b888cc6723fbcb2/tokenizer_config.json) 3,882 B 与 [旧 JSON](https://huggingface.co/deepseek-ai/DeepSeek-V3/raw/86518964eaef84e3fdd98e9861759a1384f9c29d/tokenizer_config.json) 3,128 B，静态核对确从按正文有无分支切到 `tool_calls` 已定义且非 null，并改变带文本的调用和工具输出边界；该检查不是非空数组检测。配置的 16,384 与发布所说开放 128K／托管 64K 分列，未运行不得判真实上限。 [TRAIN-CHECKPOINT Ch35 部署 artifact](../../../../../books/part-04-training-system/35-checkpoint.md) 现文已把 exact weights、tokenizer/特殊 token、chat template/stop 决定同一 artifact 身份，明确 load 不证协议并要求 request-level smoke；本例仅增加该版本的兼容证据，不需另写通用规则。03-25 两公告同事件；是否给具体这条新公告打分不重算同家族旧分，不改既有日期。

## Ch36 与 Ch54 窄 PRE

复核者：Codex（非本日报及以下拟文作者）。已读 [两段完整拟文与实际插点](BOOKS_HANDOFF.md)、原件必要段及现有左右邻段；两个基线章 SHA-256 都与拟案一致。仅 PRE，未写书、未签 POST/整日。如授权后落笔前章指纹或邻接改变，先重核受影响段；只准这两个原位单段，不改相邻段。

- **Ch54 Jenga：PRE 通过原拟段。** 基线 `637f9a92d88aa90b44123e309dbb18ea2a83ab13f6c71b77e9e8dd7513de0656`。位于 Rimuru 完整段后、「多模型切换还可在 tensor 身份上复用驻留」段前。§4.3/Fig. 8 的 A/B 分配对照支持新差额，§5.4 支持分开有效可逐出、全空和仍在读；Fig. 14 支持 TTFT/TPOT 分验。原拟文只解释同一大页内小页的放置如何改变某页何时可换型，未重写 LCM 与原 copy/reclaim 契约。协调方可按原拟文保存，实际写后交独立 POST。
- **Ch36 WLB：PRE 通过以下逐字替换后的拟段。** 基线 `42b1b6af772d67e6956dbc92b9a7c4c30101ac1fa6cb91430d7213299b9629a7`。位于有界 pool 段（末句分出 Ch27/38 owner）后、CAD「另一种拆分不是扩大固定pool」段前；仅替拟段第二句，即从「若特别长的文档」至「延迟到可配对的后续批。」为：「若特别长的文档让流水线等待，并且允许调整样本进入训练批的时点，sampler 可以把到达的离群文档按长度分桶暂存，桶内凑齐一轮的微批份数时每个微批分一篇；其余文档仍按各自的 attention 工作与线性算子成本装包。」其余逐字保留。§4.2/Fig. 8 的队列决定在新 batch 到达时发生，而非尝试装包失败后的 fallback；桶内达到微批数是相对既有固定窗口 lookahead 的新约束。不能把等待上限、队列持久化或 exact restart 说成作者已实现。协调方可按此确切版本保存，交独立 POST。

## Ch36 与 Ch54 实际 POST

复核者：Codex（非本日报、拟文及实际入书作者）。从两章实读新增段和完整直接邻段；独立将拟文与上节准许的 Ch36 替句组装比对，两段实文均逐字相同，两个 source-family 标记各只出现一次。整章各移去本次新增段及其后一个空行，在内存重算 SHA-256 均还原上节基线，非只核行号或采作者自读。

- **Ch36 WLB 实际 POST 通过。** 实际 L929，整章 SHA-256 `119018dafc4459be9b9609979326356349e44d963fd5bc937df0702f09aa7c13`。固定样本 pool 和 CAD 左右仍各自保持原语义；WLB 实段明确是长度桶的跨批延迟，等待和恢复写为应用验收而非作者已有能力，按 profile 选择 CP，固定 step 路径仍保留。
- **Ch54 Jenga 实际 POST 通过。** 实际 L419，整章 SHA-256 `058408c60255d01f348e2fbe11d22fd8b3af01b57046b7710659bbcdefa3e830`。Rimuru 和多模型张量驻留两邻段未动；实段分开同页共回收的机会、活引用及可逐出/空闲，保池化与 TTFT/TPOT 的反侧，不把放置写成一致生命周期或无碎片保证。

两文件 `git diff --check` 无输出。两段可同步实际整合、释放写位，非日级终验。

## 七组具名修订独立回读

原榜 Replacement 的实际版本链接和下列七组原件相合，不按当前最新版本或提交日期代替。三个重要修订通过差分判断，另四组不新增候选；#1339 必须修正排除记录中的具体事实。

- **#1306 [EAGLE-3 v1](https://arxiv.org/html/2503.01840v1#S4)→[v2](https://arxiv.org/html/2503.01840v2#S4.SS3)：重要修订，仅报告。** 新增是 SGLang v0.4.4 单 H100、Llama 3.1 8B/MT-Bench、无树链 3 的 Tables 3–4：同框架禁投机基准下，batch 24 的 EAGLE 0.93×／EAGLE-3 1.39×，batch 64 EAGLE-3 1.38×；Table 4 标 latency 却用 tokens/s。**必修：**v2 Table 5 的 vLLM 数值矩阵逐格等于 v1 Table 3，不能概述成 v2 新增 “Tables 3–5” 实验；v2 §4.4 把它重编号并加配置说明，RTX3090 正文/A100 表题冲突未解，且 24/56 是表中最后仍大于 1 的已测试 batch，不是最大倍率。附录树深 6→8 是另一配置，不能拼给无树链测量。Ch48 已有饱和/接受率/验证成本，不写章。
- **#1236 [SANA-1.5 v2](https://arxiv.org/html/2501.18427v2#S2.SS5)→[v3](https://arxiv.org/html/2501.18427v3#S2.SS5)：重要修订，仅报告。** v2 已用 VLM 比较候选、用同样 2048 张做 GenEval，4.8B Table 2 是 0.72→0.80；v3 区分旧 Pre 0.72 与新的 0.81 单样本，新的 best-of-2048 为 0.96。逐图 yes/no、同答时以 logprob 决胜、2M GenEval 风格训练以及另一个 144,291 图 SFT 校正切片是新差额；报告 0.81→0.96 要明确为 **v3 内新模型** 的选择对照，0.15 为绝对差，不能将跨论文修订、多数据和多采样的变化归一给选择器。作者说排除了评测集原 prompt，不使同风格迁移或预算可比性成立。
- **#1200 [VisionReward v1](https://arxiv.org/html/2412.21059v1#S3)→[v2](https://arxiv.org/html/2412.21059v2#S3.SS3)：重要修订，仅报告。** 新增反证是 v2 Table 9 对 dominance 级别的**同一组并列**，不是首次给整体 MPO 4.573，也不独立重收 v1 已出现过的 4.514。CogVideoX-5B 上 dimension/sub-dimension/question 用总分门槛 0.6/0.5/0.4 得约 5k 对，batch 64、lr 2e-6、β500、300 步；同源 VisionReward 在 MonetBench 报 4.573/4.539/4.514。阈值变、配对人口变且由同类 scorer 评，不是只改粒度或人类偏好证据。
- **#1339 [SANA-Sprint v1](https://arxiv.org/html/2503.09641v1#S3.T2)→[v2](https://arxiv.org/html/2503.09641v2#S3.T2)：不新增候选，但必须记具名数值更新。** Table 2 的 1.6B 4、2、1 步 FID 分别 6.66→6.54、6.76→6.50、7.59→7.69；CLIP 同三档 28.38→28.45、28.32→28.45、28.00→28.27，1 步 GenEval 0.74→0.76。步数、延迟、其余评估表、主体公式与图注的实核范围未变；没有新方法，也不能写“评价不变”。查现行 Books 未找到该 ID/题名或 Ch24 对这三行的依赖；现有决定只维持不新增候选、不用于书稿，有其他采用依赖再定点纠错。
- **#1253 [PIM v1](https://arxiv.org/html/2502.07578v1)→[v2](https://arxiv.org/html/2502.07578v2)、#1288 [AIOS ECCOS v2](https://arxiv.org/html/2502.20576v2)→[v3](https://arxiv.org/html/2502.20576v3)：排除成立。** 归一后的正文分别 112／74 段，章节、定量表、图注及 ECCOS 公式逐组一致；实际摘要变化未提供新硬件取舍或双阶段机制。不宣称所有二进制附件等同。
- **#1247 [Dynamic Noise v3](https://arxiv.org/html/2502.05400v3)：不重复收。** 当前 history 将 v2 标 withdrawn；只对 [v1](https://arxiv.org/html/2502.05400v1)→v3 的有效原件复算，72 个正文段、15 个表节点、18 个公式节点和 31 个图注一致，恢复不是审阅证明；不采用 v2 或推断撤回原因。

## 日级来源与终态边界抽检

- [03-25 CS 原榜](https://web.archive.org/web/20250325125245id_/https://arxiv.org/list/cs/new)的 New/Cross/Replacement 区间和作者二轮主题、具名版本相合；按训练/系统、生成、VLA 与 Agent 多路取样，不是逐篇覆盖原榜。首批 8、次批 9（含 DeepSeek 官文）和 3 个重要修订与正式表合计 20；两条代表排除加四组不重复列的修订分开。
- **机构正向与排除抽检。** [OpenAI Hebbia](https://openai.com/index/hebbia/)确有多模型并行与检索应用，但 92%／68% 没给足以把模型、检索、预算独立归因的原控制，不另收。实取 [Anthropic News 历史档](https://web.archive.org/web/20250331110544id_/https://www.anthropic.com/news)的内层 03-20 16:24Z→03-27 09:16Z 夹窗。实际 [Google DeepMind p3](https://deepmind.google/research/publications/page/3/) 03-24→03-28、[Google Research Blog](https://research.google/blog/2025/03/) 03-21→03-31；[Google Research Pubs 历史页](https://web.archive.org/web/20250328094057id_/https://research.google/pubs/)独立实得 257,249 B，未给可定日的列表，受阻只限此入口。官方 [FAIR p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)确有 03-25 音频所有权验收刊卡，身份比对不展开易误用机制；保既有 arXiv 归属，不以该页外推全部 FAIR。Seed 复算年度公开页的 15 论文／17 技术 Blog，论文内独一 03-25 为 ID 252、1742832000000 ms（北京时间 03-25 00:00）、链接同 RayFlow；博客无当窗条目，停在日期夹档内，不要把历史分类重建说成完整机构覆盖。
- **必须补 §2 实际触发。** AdaWorld 首批同核检查已实际触发 `SRC-OPENREVIEW`：[PMLR 正式记录](https://proceedings.mlr.press/v267/gao25u.html)的[论坛 QQegZj99sk](https://openreview.net/forum?id=QQegZj99sk)独立实到 verification，未绕过。请区分该论坛在旧稿证明上受阻，与本窗 arXiv 原榜准入已有足够直接证据；不可达页不作为正面日期证据。§5 只在可访问的原论坛有日前同核稿、可核发布日期，或出版方给同等可追溯原记录时定点重开，不重试已触发验证。
- **其余保留项。** 所审 §5 对历史独立切片缺失、当窗已证公告、用户停查三类划分可以沿用。DeepSeek 仅 Research 历史目录受阻、03-25 中文公告和配置是独立足证；不可用档不否定已核事件。混元明确不访问、不重试，只有用户授权变化才重开。本轮不对无法访问的历史档作独立通过或无遗漏断言。除明确的 OpenReview 行/锚外，无需为理论上的精确全站日快照再拉宽搜索。

两处实际 POST 已签。本轮正式表投影尚待作者按上面具体事项修正，尤其 EAGLE 旧表、SANA-Sprint 未记的数值更新、DDIM-InPO/Bottleneck 反侧与 OpenReview 实际触发行；当前不签整日。

## 整日独立验收

复核者：Codex（非本日报作者、非两处实际书稿作者）

结论：通过

最终回读实际 [03-26 日报](../../26/README.md)与作者源笔记。前次分批证据和抽检继续有效：20 个家族有最终处置，2 处实际整合经独立 POST、4 项已有覆盖、14 项仅报告。SGLang 新实验与 EAGLE 的旧 vLLM 表已区分；SANA-1.5 用同一 v3 模型的选择比较，SANA-Sprint 将实际表格改数保作具名订正而不重复收录；DDIM-InPO 与 Bottleneck 同时保正反指标和实际计时分母。OpenReview 的实际触发与受阻入口已写入 §2/5，既不否定 arXiv 已证日期，也不据此宣称历史来源无遗漏；混元停查，不访问、不重试。其余终态限制与定点重开条件沿用，不影响已证正面项。

最后一处 WindowKV 归属链接已从空行修到真实 [Ch45 Full/Shared 索引分工](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L919)，与现文的“各层仍读取自己的 KV”逐句相合。实际日报 V3 与本日／两目标章 `git diff --check` 通过；机械检查不代以上语义验收。由协调方同步 canonical §6 与状态，本回执不改作者正文或书稿。
