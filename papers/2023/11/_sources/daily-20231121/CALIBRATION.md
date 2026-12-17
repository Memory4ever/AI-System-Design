# 2023-11-21：非作者校准

作者为 Ampere；复核窗口只有北京时间 2023-11-20，UTC `[2023-11-19T16:00:00Z, 2023-11-20T16:00:00Z)`。本回执先核同期原榜、[首批八项](DISCOVERY.md#首批拟准入原榜完整题摘)及两个代码家族；不改正文、Books 或 §6。

## 原榜与家族日期

- 独立实播 [11-20T15:20:49Z](https://web.archive.org/web/20231120152049id_/https://arxiv.org/list/cs/new)；解码 856,404 字节、SHA-256 `fd0ea7acfdafb7c099ebee2cb906f57d4db0152a3ed65c9a35f9f9b482723317`，单页闭合、429 个唯一榜位，三栏均 Mon, 20 Nov 23：New 1–236、Cross 237–274、Replace 275–429。更早 [01:26:06Z 档](https://web.archive.org/web/20231120012606id_/https://arxiv.org/list/cs/new) 实得 1,308,096 字节、637 条、三栏 Fri, 17 Nov 23。按[同期公告时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)周日 20:00 EST 转出 11-20 09:00 BJT，为名义时点，不是材料公开秒级实测。没有用 Catchup，也不把原榜总量当候选数。
- Emu Video #236：独立实际取得 [11-16T19:49:46Z 作者 PDF](https://web.archive.org/web/20231116194946id_/https://emu-video.metademolab.com/assets/emu_video.pdf)（BJT 11-17）及 [当窗 arXiv v1](https://arxiv.org/pdf/2311.10709v1)，各 29 页，哈希与作者记录一致：`8f78483c953beaf31443c7e26ff369431e49dc34affffc52415f052451519e22`／`5042bcca7e4239435d9328493c8ea7d49b55a5b7567a6ff91b9c820ddad0d692`。题名、首帧条件分解、噪声计划和主要表格人口一致，v1 可见 MCVD 新引文而非对照；同意排除重复首发，未宣称图像像素或 PDF 字节相同。
- #52 综述独立读题摘，不提出可校正方法选择的新对照。#170 临床多角色不采医疗应用流程；#171/#278 仅按风险和范围核身份，不采方法、复现、真实攻击或可操作副作用。它们不是用来证明某部署安全的负证据。

## 首批八项

下表独立读原榜全题摘及各精确 v1 所列章表。不从标题或可执行性推认可所有结果；所有建议仅报告或使用既有覆盖，不涉及书稿写入。

| 榜位 | 准入建议与证据边界 |
| --- | --- |
| #10 [Automatic Engineering of Long Prompts v1](https://arxiv.org/html/2311.10117v1#S4) | 保留 `2+1+2=5`。Table 2 八个 BBH 任务固定训练集上 50 次评价、3 次重复，不是固定请求数、token 或费用；原提示平均 55.3，普通 greedy 测试 59.3，完整 63.5；Color Reasoning 原 82.0、完整 83.5，但低于部分对照。Table 3 移除两分支只在四个任务，不能完全隔离两个搜索算子的相互作用。 |
| #14 [MetaDreamer v1](https://arxiv.org/html/2311.10123v1#S5) | 保留 `2+1+2=5`。§4/Fig. 2 先用参考图和视角条件优化几何，再改善细部与纹理；不是一次前向。Table 3 单 A100 走各法默认的不同迭代次数，本文 1300 次约 20 分钟，DreamFusion 10000 次约 60 分钟；不是等质量预算或线上吞吐。Table 1 的 GT 是生成的 2D 参照，非真实 3D 真值。 |
| #16 [I&S-ViT v1](https://arxiv.org/html/2311.10126v1#S5) | 保留 `2+2+2=6`。分别处理 Softmax 后长尾标尺和 LayerNorm 后粒度稳定性。ImageNet Table 1 的 ViT-B 同 W3A3，PD-Quant 13.09、本文 63.77、FP32 84.54；50.68 是百分点差，不是普遍相对增益。Table 2 COCO 的 4/4 AP 不与 ImageNet 3/3 互换，Table 3 组件对照不能替代真实 kernel、校准费与端到端性能。 |
| #23 [Improving Unimodal Inference with Multimodal Transformers v1](https://arxiv.org/html/2311.10170v1#S4) | 保留 `2+2+2=6`。Table 1 同 I3d 的 EgoGesture RGB 单模态 90.69→91.96，去知识传递为 90.54；Depth 切片不同。训练看到两模态、部署只有一路与 #234 的交替更新/融合并非同一增量。不能从配齐的训练语料外推部署任意缺模态鲁棒性。 |
| #46 [SimToM v1](https://arxiv.org/html/2311.10227v1#S5) | 保留 `2+2+2=6`。§4 将角色实际可见事实的模型重述专门交给答题层；Table 2 GPT-3.5 的 BigTOM false-belief，0-shot CoT 56.25→SimToM 70.5，合并单次调用 50.75、人工 oracle 96，后者有额外信息监督。两次生成需要分账，重述可能漏事实，不将角色模拟当实际数据权限或人类心智证明。 |
| #100 [FIKIT v1](https://arxiv.org/html/2311.10359v1#S4) | 建议 `3+2+2=7` 按深入证据处理：依测得的间隙与 kernel 时间估计进行低优先提交，是独立的 launch 选择，不是硬件抢占。§4 / Figs. 13–18 为单 RTX 3090、有限同机组合；高优先 1.33–14.87× 相对默认共享的任务 JCT，部分组合取开始 19 秒；低优先另有 0.84 的对照，不能写给全部模型、负载和真实尾部 SLO。已有 [Ch63](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) 明写 profile 后判高优完成预算、launch admission 不拥有硬件抢占；历史实验仅作已有边界的例，不改书。 |
| #104 [In-Context Learning and Instruction Tuning v1](https://arxiv.org/html/2311.10367v1#S3) | 保留 `2+2+2=6`。§2–4 / Fig. 3：同示范改为输入或小规模 LoRA 的两条路线，在特定 LLaMA-2 7B/13B 任务读最后输入 token 的最后层状态，作者报相似约 .9。反标签仍可高相似但较不稳定，去任务指令使对应变弱；表示相似与每 token loss 不是函数或优化等价，不称 ICL 执行了权重更新。 |
| #235 [SelfEval v1](https://arxiv.org/html/2311.10708v1#S4) | 保留 `2+2+2=6`。§3–4 用条件扩散分数做联合判别，不等精确归一 likelihood 或实采生成质量。Table 1 Winoground：PDM-CLIP image 14.00、text 17.00，外部 OCLIP 12.75/30.75 两方向反转。Fig.4 只在四个模型及固定人评切片作排名；评估时前向/多时间步、配对与人评另计，不让自身得分代替生成真实性。 |

## 两个代码事件

- **CogVLM 合并 #111 + SAT，建议 `2+2+1=5`，按兼容事件深入、Books 已有相关覆盖。** GitHub 的确版记录表明 [b801614 #111](https://github.com/THUDM/CogVLM/commit/b80161407524235dc8226a68d3a8a75a237e6fa3) BJT 14:51:12，相对第一父 `ee9103d` 只有两个 README，新增 Transformers 消费说明与权重链接；[11-17 HF 树](https://huggingface.co/api/models/THUDM/cogvlm-chat-hf/tree/4c1034a5570cf30211f5da9f69aaa96fc188e90b)实见实现、配置、索引和八片权重，[提交序列](https://huggingface.co/api/models/THUDM/cogvlm-chat-hf/commits/main) 11-20 的三条是 README。区别于 [SAT a6ea8a9 差分](https://github.com/THUDM/CogVLM/commit/a6ea8a9d808088e41ed80883fea6fcba784e7943.diff)，BJT 16:48:31 实改 chat/vqa 标签、历史前缀及输出分隔，且图像参数与文本处理不再沿用旧拼接边界。两条是同一家族不同接口层；不称只有文档、不称新权重或首部署。23:04:27 的续提交只是 README。未比较同样本 token/缓存/行为或做跨 checkpoint 测试。Ch45 的前缀与状态身份已覆盖验收要求。
- **ChatGLM3 #377，建议 `2+2+1=5`，按具名接口兼容事件深入、仅报告。** [确版合入和 diff](https://github.com/zai-org/ChatGLM3/commit/35f21dda9f567abdacf3389259c97dd53c996ab1.diff) 在 BJT 15:42:49，第一父 `f223c68`、八文件；部分 CLI、Web、API/Tool demo 从直接上 CUDA 改为先选设备，非 CUDA 路径 `.float()` 是 FP32，不按旁边 Float16 注释。**重要反侧：** [composite client](https://github.com/zai-org/ChatGLM3/blob/35f21dda9f567abdacf3389259c97dd53c996ab1/composite_demo/client.py) 的旧分支会自动判 MPS，新默认只选 CUDA/CPU，MPS 仅是手动示意；LangChain 改的只是 MODEL_PATH，不计入全部设备支持。Web2、API lifespan 清理有 CUDA 可用性守护；[API utils](https://github.com/zai-org/ChatGLM3/blob/35f21dda9f567abdacf3389259c97dd53c996ab1/openai_api_demo/utils.py) 另外仍有显式 CUDA 调用。不假定整个程序 CPU/MPS/XPU 可用，没有运行历史依赖矩阵；仅作已合入的具体选择变化，不改书。

## 冻结稿逐项复核

作者冻结稿共 26 族：22 个首版、2 个重要修订、2 个兼容事件。上面的八个首版与两个兼容事件已纳入，以下复核其余 16 族。只核当天事件，不改 Books 或相邻日报。

| 榜位 | 独立确版复核 |
| --- | --- |
| #6 [VideoCon](https://arxiv.org/html/2311.10111v1) | Tables 2–3 的人工和人工困难集 ROC-AUC 分别为 78.3/72.4、74.4/65.0；对齐和解释评价是分开的，解释指标不是人工忠实性实测。 |
| #13 [Video-LLaVA](https://arxiv.org/html/2311.10122v1) | Table 5 MSVD 64.8→70.7、MSRVTT 58.3→59.2。星号注明仅视频条件在两个训练阶段都只用视频；不是仅改投影的受控实验。作者[制品公告](https://github.com/PKU-YuanGroup/Video-LLaVA#news)同列 11-20，精确落窗仍依原榜，不单用 README 日期。 |
| #28 [TAPA-CS](https://arxiv.org/html/2311.10189v1) | §§4–5/Table 10 四板 U55C 的 300 MHz 是布局布线后的时钟，不是四板吞吐；单板未布完是可实现性反例，不是零吞吐。 |
| #39 [Stella Nera](https://arxiv.org/html/2311.10207v1) | §§II–V 区分替代矩阵乘和需要保留的查表/精度代价。14 nm TT 0.55 V、25°C 布局后仿真与单列的 3 nm 缩放不是同一实测芯片；小模型例不外推。 |
| #64 [BERT fine-tuning energy](https://arxiv.org/html/2311.10267v1) | Table 4 的 SQuADv1 每千样本推理/微调分别 1.08e-3/3.04e-3 kWh，SST2 则 0.65e-3/0.40e-3。Table 2 原估计另受电源损耗校准；不能没有次数和总量就推生命周期碳排。 |
| #67 [Continual DST Prompt Pool](https://arxiv.org/html/2311.10271v1) | Table 3 的 SGD 平均 JGA 0.346→0.363、Acckey 0.783→0.811，但 flights_3 的 JGA 0.422→0.353、Acckey 0.922→0.836；回放需旧样本，无任务 ID 不等无旧数据。 |
| #76 [FedFish](https://arxiv.org/html/2311.10291v1) | §§2–5 对角 Fisher 是参数变化到函数变化的局部近似。C4 模型既验 C4 留出客户端也验 Stack Overflow 等分布偏移；区分全局、客户端微调后，以及额外统计/通信，未测通用净时间。 |
| #116 [Bias A-head](https://arxiv.org/html/2311.10395v1) | §4/Table 1a 分别读 SEAT、PPPL 和下游能力；某一干预人口的代理改善与更大范围的语言能力损失不能合称公平保证。未记录敏感样例或配置。 |
| #147 [Loop Invariant Generation](https://arxiv.org/html/2311.10483v1) | Fig. 3/§6 的模型候选要由符号分析和求解器验给定规格；受限形式的成功不能证明任意程序安全。只保留防御验证原则，不摘复现流程。 |
| #171 [Testing Language Model Agents Safely](https://arxiv.org/html/2311.10538v1) | 同意防御性改判。§§4–6 区分生效前拦截和日志给人复查；Fig. 3 的 AUC 0.982 限受控测试集，不是现场漏检率；人工复查不追回副作用。只核隔离、监督和证据分母，不记录目标、操作或运行材料。 |
| #200 [Scaling TabPFN](https://arxiv.org/html/2311.10609v1#S2) | 100 特征/3,000 行时 12/17 指差异显著的子集，不是全部数据集；CatBoost 取全量后两法胜率相同。**引用纠错**：Table 1 在 §2；关键方法 §2.3–2.4，不是原冻结稿的 §§3–4。 |
| #212 [Shallow FFN substitution](https://arxiv.org/html/2311.10642v1) | Tables 1–3 是不同翻译方向、替换位置和宽度；有 encoder 切片接近原 BLEU，但更宽可能更大，decoder/cross 的反侧不能省略。没有服务提速证据。 |
| #224 [DROC](https://arxiv.org/html/2311.10678v1) | §§III–IV/Fig. 3 技能结果平均六轮、误差条为标准误，和另外的计划级试验不是同一人口。可检索的纠正经验不是动作许可；不取危险任务或实施细节。 |
| #234 [Alternating Unimodal Adaptation](https://arxiv.org/html/2311.10707v1) | Table 1 的 CREMA-D 单音频 MLA 59.27 低于 QMF 59.41，而多路 MLA 为 79.70；Tables 2–3 的缺失率与梯度/融合干预不互代，尤其不等 #23 的固定单路部署。 |
| #315 [RCI v2](https://arxiv.org/html/2303.17491v2)→[v3](https://arxiv.org/html/2303.17491v3) | v3 §4/App. Table 17 新增无外部反馈的普通推理对照，非 v2 编号相同而人口不同的表。GSM8K 77.95→72.83 / CoT 82.28→74.40，StrategyQA 48.42→48.81，不能称全下降。Ch80 已区分误拒正确结果与无可靠反馈时的有限重试；不取操作实验。 |
| #376 [CrossCodeEval v1](https://arxiv.org/html/2310.11248v1)→[v2](https://arxiv.org/html/2310.11248v2) | 两版 Table 1 已是 471/239/193/99，v2 改的是正文与表一致；The Stack 单文件精确匹配不是 v2 新方法。v2 Table 4 增加 ada 检索；有真值 reference 与实用只检索不可同口径。Ch66 的血缘/行为/运行时分责已承载这个限制。 |

## 高信号排除与来源停点

- #109 Near-Memory SpMV 有真实的存储访问设计，确版 §IV 针对间接访存与通用 SpMV；HTML 最相关为 Figs. 3–6，不是 DISCOVERY 的 6–9。未看到有关模型稀疏粒度、decode 或 KV 读写的代表工作量。#185 LUNA-CIM 的 §IV/Figs. 14–18 是 65 nm 单元/阵列仿真和占比，并非 Stella Nera 那种同时连上具体网络准确率及整体候选取舍的同层证据。均不把真实硬件增量写成假零。
- 对版排除 #338/#354/#399/#403/#406/#421/#425/#426：复取每对版本的 HTML，核对正文标题、结果表和定点段落，不比较图片字节。#338 v1 已有两个 OOD 人口与附录，仍有引文、表述和致谢差别；#354 仅作者名处有实质可见拼写差；#399 的 causal→intermediate 是有意义的措辞纠偏，但定点实验不变，不重计方法；#403 变化落到附录示例版式和引文，不是新污染对照；#406 变的是相关工作比较，不升格为新的可配平消融；#421/#425/#426 没有新的结果表和主张增量。#278 保持非操作性按范围排除。
- 对 New/Cross 的其余排除分层重读完整题摘：#2 对照把角色和示例设置一并改变，未证明独立决策协议；#7 是时序图任务；#40/#127 分别是概念论证/认知分析；#52/#106 综述不等新增对照；#112 音乐生成应用、#124 Web 观察、#170 临床题评价、#222 专用模拟后验、Cross #258 工厂排程均无拟议的跨域机制证据。Emu Video 据上文更早原件去重；Orca 2 的官方机器字段为 `2023-11-21T02:04:33Z`，PixelDance 的索引登记 `2023-11-21T03:09:54Z` 均不在本窗，后者仍缺同期同版作者制品，不能单用索引否定更早公开。
- 独立复取 OpenAI 同档解码 202,353 B、SHA-256 `a480a72a22c9edcedfbb9523f89cd252dff0c0869edecdb2c813ef898db60e18`，可见 20 个日期最新 10-03。Seed 无 locale 查询参数、`x-tt-locale: US`：29,248 B、11 实得/12 声明、空 token/无后页；只在缺实体身份或同期可枚举原目录恢复时重开。Anthropic、DeepMind、Google Pubs、FAIR、Moonshot、Zai、ERNIE、MiniMax 的 exact CDX 当窗实为空数组，不代技术内容零命中。独立读 GitHub `commitsRoute.filters.pagination`：Qwen、Qwen-VL、DeepSeek-Coder 和 ERNIE 指定分支无节点且 `hasNextPage=false`；CogVLM 六条、ChatGLM3 显示九条中 UTC 重筛留七条。均不证明机构所有历史渠道。混元未访问。SC23 官网正式排期在本窗口之前；窗外技术制品只凭其自身发布时间判断。

复看：实际正文已写明 Video-LLaVA 的两阶段视频基线和 TabPFN 的 §2/Table 1；底稿已更正 #109 的 Figs. 3–6 与 Ch45 路径。26 条独立候选与 §4 证据条目逐一对应，V3 结构与相关本地链接检查通过。上述 26 族及高信号排除的独立语义复核通过，无 Books 写后任务。机构外部缺项维持正文 §5 的终态隔离。交主对话据本回执签正文 §6；本回执不自行改正文状态。
