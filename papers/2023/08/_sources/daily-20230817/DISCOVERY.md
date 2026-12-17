# 2023-08-17 Daily：发现与筛选

执行时间 2026-12-16T10:23:06+08:00，只取北京时间 2023-08-16，即 UTC `[2023-08-15T16:00:00Z, 2023-08-16T16:00:00Z)`。无已验收当日正文或既有候选可继承；不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230815&to=20230817&output=json&filter=statuscode:200&fl=timestamp,digest)。[08-16 原榜](https://web.archive.org/web/20230816060319id_/https://arxiv.org/list/cs/new)1–491/491，三段标 08-16。筛到两项主题首批及紧邻 InsTag v2。

Symphony #58 的 [v1 提交](https://arxiv.org/abs/2308.07470v1) 为 08-14 21:46:37Z，晚于当日美东 14:00，因此最早 08-16 00:00Z；[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2308.07470)为 08-16 01:05:04Z，原榜日期一致。RAVEN #245 的 [v1](https://arxiv.org/abs/2308.07922v1) 提交 08-15 17:59:18Z，早于当日美东 14:00；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.07922) client 为 arxiv.content，记录 v1 Updated 08-16 00:27:13Z，registered 08-16 01:15:27Z。名义最早 08-16 00:00Z，与原榜 New 的日期相符；不把登记时刻当实际公告。版本历史无早于该 v1 的 arXiv 版本，并不证明全球无早稿。#440、#483 以原榜 Replace 日期归属，不用 08-15 提交日替代。

## 具名筛选及复核样本

- 拟入 #58 Symphony、#245 RAVEN。代表排除 [#15 Efficient Neural PDE-Solvers](https://arxiv.org/abs/2308.07350v1)：摘要三架构四数据集均围绕 PDE，未显示可迁移至本项目量化执行/训练的具体新增证据；不能仅因量化关键词收录。OpenAI [Global Illumination](https://openai.com/index/openai-acquires-global-illumination/)为收购公告，无模型或系统技术增量。
- Replace #440 对照 [v1](https://arxiv.org/pdf/2307.03025v1) §2.3 与 [v2](https://arxiv.org/pdf/2307.03025v2) §2.4/Table 1：专家标注从未来工作变实测，200/5,280 是比较分母；本窗只计这份实质修订，不重复计原评测方法。
- Replace #483 对照 [v1](https://arxiv.org/pdf/2308.07074v1) 和 [v2](https://arxiv.org/pdf/2308.07074v2) 的 §4.2/§4.3、Table 3、Fig. 4。两版均有 TagLM 13B、6K 主结果与同池随机对照、固定 6K 后分别改变平均标签数与覆盖率；增加分页与重新排版不把这些证据变成本窗新增。已对照的核心机制与结果不再准入；若发现实际改分或新增制品，以具名差额重开。
- 按需：作者 [IP-Adapter 日志](https://github.com/tencent-ailab/IP-Adapter#release)区分 08-15 论文、08-16 代码/权重和 08-29 训练代码。[GitHub 公开 activity](https://github.com/tencent-ailab/IP-Adapter/activity?sort=ASC) 原始 `pushedAt` 是 08-16 08:00:54Z，指向 `3006c4194777dd1a9476d473a5933ba455360c9b`。该[确版 README](https://raw.githubusercontent.com/tencent-ailab/IP-Adapter/3006c4194777dd1a9476d473a5933ba455360c9b/README.md)列 SD1.5 系的图像条件、inpainting、结构条件与混合提示 demo；[同版 loader](https://raw.githubusercontent.com/tencent-ailab/IP-Adapter/3006c4194777dd1a9476d473a5933ba455360c9b/ip_adapter/ip_adapter.py) 把 `image_proj` 和 `ip_adapter` 分开读取到新增投影和 attention processors。关联 [HF 提交历史](https://huggingface.co/api/models/h94/IP-Adapter/commits/main) 中 08-16 07:43:51Z 的 `8bc5c62` 是 add models，[确版树](https://huggingface.co/api/models/h94/IP-Adapter/tree/8bc5c62a2f7ebf4711e01a909c5550088d2c035b?recursive=true&expand=false) 的 `models/ip-adapter_sd15.bin` 为 44,642,825 B，LFS SHA-256 `68e1df30d760f280e578c302f1e73b37ea08654eff16a31153588047affe0058`；另需独立的图像编码器及同系列底模，不是只有这一文件即可推理。作者侧拟作为同家族实际可复用制品的发布差额送准入，不重计论文，不宣称实际运行、训练复现或 SDXL 支持。本次不访问混元。

## New 与 Cross 补筛

- 重读 New 四项完整题摘及部分关键原节：[#134 STEER v1](https://arxiv.org/abs/2308.07645v1) 保留送准入，比较底模/专家 logits 差与负条件的边际效果；不能由合成内容多样性直接推训练收益。 [#141 Gradient-Based PTQ v1](https://arxiv.org/html/2308.07662v1#S3) 保留受限量化对照，Table 1 同是替代特征匹配损失，AdaRound 在 ResNet-50 上 KL 不如 L2、ViT 上 KL 更高；题摘的 GPTQ 泛称不是特指 LLM GPTQ 实现，无文本端到端结论。[#149 AGM v1](https://arxiv.org/html/2308.07686v1#S3) 保留，Shapley 式分离模态贡献后跨融合式调梯度，不是只调 late-fusion 分支；ICCV 接收不是更早公开正文的凭据，仍请核具名作者仓首发。[#178 FOBAR v1](https://arxiv.org/pdf/2308.07758v1) 保留，给定候选答案回填被遮的题目量再与正向概率合用，非外部真值验证；与 self-consistency 比较需计验证总调用，不采后续 v6 的结论。
- Cross 原榜 #250–290 的 41 个标题已按合同主题分层。完整题摘定点：[#254 Emergent communication for AR](https://arxiv.org/abs/2308.07342v1) 是信道噪声下两个 agent 的通信协议学习，不是 LLM agent 组织或推理调度；[#255 Conic Descent Redux](https://arxiv.org/abs/2308.07343v1) 的内存下降属低秩 SDP 求解器，不是神经训练状态的复用；[#277 Dynamic Low-Rank Instance Adaptation](https://arxiv.org/abs/2308.07733v1) 把逐图更新随 latent 纳入码流，非模型高效微调，暂不扩到神经图像编解码。保留 [#288 SciRE-Solver v1](https://arxiv.org/abs/2308.07896v1)，主类 stat.ML；递归估计 score-integrand 导数的固定 NFE 条件对照，CIFAR-10 连续时间 DPM 的 12/20 NFE 是 3.48/2.42 FID，不是延迟或任意预训练模型保证。到原 v1 做准入，不能用后续同 ID 改题或 ICLR 版替代。Cross 标题与这四项具名停点不外推未交叉的主类独立目录。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。OpenAI 收购公告 RSS 时间 08-16 15:00+08:00；Qwen #201 的三次修改中只有最终合并才是所审目标，不能把中间取消的路径当发布。

从[报告 §5](../../17/README.md#5-缺口与下一步)继续。

- Qwen [#201 合入事件](https://github.com/QwenLM/Qwen/pull/201#event-10104632965) 为 08-16 07:13:24Z（北京 15:13:24），[三步 patch](https://github.com/QwenLM/Qwen/pull/201.patch) 的最终修改是非流式回答改用 `model.chat`，没有采用中间版本的生成器逐项收集。另直接实取主线 `677180a` 和合入 `718c7f2` 的 openai_api.py，两版 L122–149 对照确认流式路径仍走 SSE 和 chat_stream；不据“OpenAI API 兼容”标题外推，也不与 #177 的 role 策略合并。主分支此切片停止，静态核阅不代替运行。独立复核范围为最终文件、合入日和同家族修订资格。
- 15 项公开分支显示条目转北京时间后 7 项落窗：#201 三补丁及一次合入，另 [`4957c33`](https://github.com/QwenLM/Qwen/commit/4957c33d18404bd0b9517604313dda5e36028d48.patch) 只增三语言 README 调用示例，[#204 合并差额](https://github.com/QwenLM/Qwen/commit/c3c61a14b7f268c60b662a09a6379a08200f8cb8) 的公开 diff 清单是三份 README 与三份 demo GIF；不从这些文档提交重计 API 修订。区分 #201 commit 15:13:23 与 PR merge 事件 15:13:24，两者同属该北京日。

## Books 候选与复核点

2026-12-16 北京时间续写由当前会话独占本日 README 与本目录；以下是作者 PRE 提案，不是 Books 写入、POST 或 §6 签收。

- **Symphony → `INFER-SCHEDULING` Ch56**：[Routing、Placement 与 Autoscaling](../../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) 已写清三个控制器的时间尺度与权限；[Ch56 的 SBS 例](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从单轮填满到跨轮进度)写跨组错峰，TokenScale 段写 P/D 阶段容量与实际释放，[此前 SHEPHERD](https://www.usenix.org/conference/nsdi23/presentation/zhang-hong)也已分规划/服务并按模型合批。不再重复这些原则；本次只补「已有就绪工作和空闲 GPU，也可为摊薄本批固定成本而有界延后；此策略会改变 autoscaler 所见负载」。建议在“engine scheduler 让 token 进入下一 iteration，也不能创建新 GPU capacity”段后、“Heterogeneous Offload 必须同时预算 Preemption 与 State Transfer”标题前插一段。不要改相邻段、不另占 Ch46。
- **候选单段**：一次性、不可抢占的 DNN 请求在设备空闲时立即派发，能缩短当前队列等待；若每批有显著启动成本，也可能反复发小批，把设备跑满却更早耗尽达标吞吐。若下一档批执行时间加通信仍落在队首的完成预算内，可短等下一项，并在期限逼近、批成本弱或估计不稳时发出当前可行批。等待边界只是计划条件，不等于锁住设备或保证完成。验扩缩容信号时同时保存批大小、全人口尾延迟、拒绝与吞吐、设备忙闲，不能仅以满忙加卡；[Symphony v1](https://arxiv.org/html/2308.07470v1#S4.SS3) 的策略对照在弱合批 BERT 上接近持平，[§5.3](https://arxiv.org/html/2308.07470v1#S5.SS3) 的容量信号来自模拟设备和特定到达。把 queue timer、profile、网络与放置/重配置纳入费用，不采原比例阈值，不当作逐 token 或 KV 驻留规则。
- **最小独立 PRE**：v1 §2.1 goodput 定义、§4.3 `sched_at` 和保守退化、Fig. 4 的混合/弱合批反侧、§4.4 与 §5.3 Fig. 10 的模拟口径，以及上述两肩。若采用，由主会话协调实际 Ch56 写入，再由非书稿作者核确版段落和两肩；若真实正文已有同约束的可引用段，则以已有覆盖收敛，不造重复段。
- **RAVEN 的三个分母**：[v1 PDF](https://arxiv.org/pdf/2308.07922v1) §4.1／Table 5 是训练目标，§4.2／Tables 3、7 是 FiCL 的编码组织，§4.3／Table 6 是检索示例。先前把 Table 6 的 NQ/TriviaQA 11B 1-shot `+9.8/−0.5` 放到 FiCL 名下，已更正；FiCL 的组数和段数非匹配成本。只复核这一纠正、3B MMLU 零样本反侧和两处 Books 处置，不重审 ATLAS 全文。

## 具名续读与日期边界

- New #134/#141/#149/#178、Cross #288 各回原榜 ID 与 v1，现列 [§3–4](../../17/README.md#3-候选与判断)。独立最小范围依序为 STEER Tables 1–2 与真实保留集、PTQ Tables 1/4 的架构和位宽、AGM §3/Tables 1/3/App. B 的竞争非单向、FOBAR Algorithm 1/Table 4 的回填和复核费用、SciRE §§3–4/Fig. 4/Table 2 的同轨迹对照及连续/离散分母；标准审阅不扩遍附件。STEER 的对数几率专家思路不重抢 [DExperts](https://aclanthology.org/2021.acl-long.522/) 既有贡献，AGM 不重抢 [OGM-GE](https://arxiv.org/abs/2203.15332v1) 的 late-fusion 梯度调制。只处理安全的测量或一般系统内容，不收攻击构造、样例或复现。
- **AGM 的更早公开痕迹**：[作者仓 activity](https://github.com/lihongcs/AGM/activity?sort=ASC) 的 08-10T11:13:35Z 建分支确版 `3db5e17`；[精确树](https://api.github.com/repos/lihongcs/AGM/git/trees/3db5e17ab5d52e7fd5ba67d03f40652ad14259b3?recursive=1)只有 LICENSE 和单句标题 README，无论文、方法、表或代码。下一条 push 08-17T05:46:36Z 在本窗后。保 08-16 New #149 的 v1 正文和实验事件，不把更早仓名当方法公开，也不把后续代码倒填。
- **IP-Adapter 工件**：前窗只计论文；本窗对读锁定的 [loader](https://raw.githubusercontent.com/tencent-ailab/IP-Adapter/3006c4194777dd1a9476d473a5933ba455360c9b/ip_adapter/ip_adapter.py) L31–73、L80–88 及上文 activity/HF 树。确版上看到 encoder 与投影维度/输入契约、两个 state dict 装载和 adapter scale；HF 是权重文件的 LFS 身份，不是已运行回执，也不由指针承诺下载或适配所有底模。只送同族发布差额，Books 不改；独立核 push、tree 与 loader 的三条边，不重读论文方法。

## 来源续查与停止位置

- **日期来源**：[原榜](https://web.archive.org/web/20230816060319id_/https://arxiv.org/list/cs/new)重取 959,341 bytes，SHA-256 `b36b2c0b7bc2e626f3edeada79096857afde5458c8bb9d44d418470cab1b5114`；New #1–249、Cross #250–290、Replace #291–491。实际主题线为视觉/多模态、训练/量化、推理服务、检索/验证；以标题检索和具名题摘补查，不按 491 项发全文队列。另读出的 New 含糊/相关样本 #11、#30、#36、#72、#92、#105、#128、#135/#136/#140/#146/#150/#152、#165/#192、#235/#240/#244。#30 只演示既有提示的人类行为代理；#128/#240 是综述，无新增评价反证；#146 是现有云性能预警，不证模型 serving 调度。其他线索按下段的可执行名单核贡献，不把已读题摘当完成证据。
- **独立分类**：[stat.ML](https://web.archive.org/web/20230818105110id_/https://arxiv.org/list/stat.ML/recent) Wed 08-16 #15–23 共 9 条，前后为 08-17/08-15；SciRE 按 CS #288 合并。[cs.DC](https://web.archive.org/web/20230818101655id_/https://arxiv.org/list/cs.DC/recent) Wed 08-16 #8–13 共 6 条，前后为 08-17/08-15；Symphony 按 CS #58 合并。其余这些小组的标题只保运行时/统计机制范围，联邦/通用 serverless/量子或安全领域不由标题概念直接映射。近邻 CV/CL/LG/AI `recent` 只显示 Thu 08-17 的首 25 条（总量 81/37/103/59）；以对应偏移补页均实际跳至 2024 回放，不能作 Wed 08-16 原页。以上只是不完整的独立原页，不否定 CS 榜的对应主题切片；待有明确 Wed 分组且可定起止的原件才补。
- **机构**：Anthropic [升序第 1、2 页](https://www.anthropic.com/listing/research/sort-oldest/1)实际各 24、末 08-08/次页首 10-04；现行 Research 切片闭合，不宣称未列旧档。DeepSeek 组织首 5 条恢复且最早 10-20，Moonshot master、ERNIE release/v1.5 的精确 REST 均为有效空。按 UTC `[20230815160000,20230816160000)` 对官网/旧域、Seed 两入口、百度技术博客/Research、MiniMax 三入口与 Google 出版页共十二个精确 CDX 查询均返回 `[]`；仅为未见同期回放。DeepSeek、Moonshot、智谱、Seed、百度、MiniMax 的早期分支/当前档边界和缺口见 §2。重开须能定北京日的作者技术正文、工件的公开事件或可枚举同期目录，不能把无捕获说成无发布。混元未访问。
- **Paddle/llama.cpp**：PaddleNLP `develop` 精确窗返回一条；[d75741bb](https://api.github.com/repos/PaddlePaddle/PaddleNLP/commits/d75741bbfa1d4391fff9cd84d712f7819ea21817) 的两个文件删 GPT-3 基准和 CI 脚本里的 P2P 环境变量设定，并未改 NCCL/并行框架实现；不据标题宣布 NCCL 已升级或适用范围扩大。llama.cpp 主线 REST 同窗 `[]`，HTML 筛掉五条窗外提交；[矩阵内核 #2615](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2615) 08-14T18:38:27Z 创建、08-16T20:07:05Z 合入，[allocator #2627](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2627) 08-16T01:30:09Z 创建、08-16T20:08:29Z 合入。后两合入均在下一北京日，不能拿原 PR 创建当确版发布。release 分页尝试返回现时标签，不拿来证明当窗无发布；若有同窗 release 对象/其公布时间与 SHA 可闭合才重开制品判断。

## 具名修订差额

只以本期 CS Replacement 配 arXiv 版本史限定受影响确版，实际都取了相邻 PDF。修改显著不等于项目新贡献。以下不按 PDF 页数或抽取编辑距离决定准入。

- **#299 / #337 保留**：[2105.02510v3](https://arxiv.org/pdf/2105.02510v3) 对 [v4](https://arxiv.org/pdf/2105.02510v4#page=17)，v3 的附录 B 为 gain 表达式，v4 新增时均分配收益的 NP-hard 归约。约束、既有算法、典型模拟设置不重计。[2211.16198v3](https://arxiv.org/pdf/2211.16198v3) 对 [v4](https://arxiv.org/pdf/2211.16198v4#page=27)，只收 App. N/Table 21 的三种额外 T2I 模型及目标切片排序差，不重计支持集或 TIP-X。审阅仅回这两个差额及其边界。
- **#380 / #384 / #395 / #412 不重入**：LayoutDiffusion [v1](https://arxiv.org/pdf/2303.11589v1#page=6)/[v2](https://arxiv.org/pdf/2303.11589v2#page=6) Table 1 对比对象标签由 UniLayout 换 LayoutFormer++，所对读数字与 v1 的对应行相同，条件任务与前向矩阵不是新增；不称新的独立评估人口。DIME-FM [v1](https://arxiv.org/pdf/2303.18232v1#page=7)/[v2](https://arxiv.org/pdf/2303.18232v2#page=7) 的 Table 3 非配对输入文本语料与 Figure 3 的图文规模/鲁棒性主线已在早版，不能拿排版后的表图重计蒸馏。OmniLabel [v1](https://arxiv.org/html/2304.11463v1)/[v2](https://arxiv.org/html/2304.11463v2) §3 把描述索引对匹配的限制解释得更清楚，v1 已有 IoU 与描述索引、负描述，未见新增打分原则。GripRank [v1](https://arxiv.org/pdf/2305.18144v1)/[v2](https://arxiv.org/pdf/2305.18144v2) 已共享排序蒸馏及 Table 3 的 KL 反侧，不重收 v2 分出的流程概览。
- **#438 / #447 / #484 不重入**：BatGPT [v1](https://arxiv.org/pdf/2307.00360v1)/[v2](https://arxiv.org/pdf/2307.00360v2) v2 §4.2 有 C-Eval 新表，但没有拆出双向模型、扩参或偏好来源的受控效应；人类/AI 偏好合并与原方法在 v1 已有，不以新增聚合榜单批准训练机制。PromptMagician [v1](https://arxiv.org/pdf/2307.09036v1)/[v2](https://arxiv.org/pdf/2307.09036v2) 的推荐与交互机制未见改变，主要是相关工作、图表和说明；IR survey [v1](https://arxiv.org/pdf/2308.07107v1)/[v2](https://arxiv.org/pdf/2308.07107v2) 新写检索/查询与未来方向，未提供新机制或导致设计反转的证据。
- **#471 / #488 / #491 的信号不同**：Code Interpreter 评价 [v1](https://arxiv.org/pdf/2308.05713v1)/[v2](https://arxiv.org/pdf/2308.05713v2) p.40 明示单题的数值参照，并增 GHOSTS 引用，不重报 105 题接口失败评价；后版的其它勘误不倒填。AudioFormer [v2](https://arxiv.org/pdf/2308.07221v2#page=9) 实增 unbalanced-only 条件两行，不能写成纯排版；精确作者[版本史](https://arxiv.org/abs/2308.07221)的 v6 是正式撤回、称还需补更详细实验。本日不采用该家族作正面证据，不把 v2 指成被单独撤回；只在重新公开有效确版并说明该数据切分与对照时重开。#491 对 [v1](https://arxiv.org/pdf/2308.07308v1)/[v2](https://arxiv.org/pdf/2308.07308v2) 各七页，仅对版本头归一后的文本一致性做比较，首页只差日期与版本标记，其余六页逐页提取一致，包括防御评估表。不纳攻击内容、示例、复现或非本窗的 v3/v4；不把固定作者集合的防御数值当通用鲁棒性或可部署证明。

## 新线索续点

- **本轮已经落盘的六项**：#11 FLD v1 Tables 3–5（复杂族及 EntailmentBank 反侧）；#72 DreamWalker v1 §§4.4–4.7（真值替换、搜索与仿真）；#92 多模态数据蒸馏确版 HTML Tables 1–4（固定对数的单双侧对照，不用 2024 正式稿回填）；#135 Prompt Switch v1 Tables 1–3（增量训练项、静态双塔与在线重算分开）；#136 EQ-Net v1 Tables 1–3/Fig. 4（轻量模型的位宽边界和搜索预测）；#235 Link-Context v1 Tables 1–2/Fig. 8（测试时固定权重不等无专门微调，合成命名不证因果）。都按原榜 New，本轮仅核确版，出版社收录或提交日不替原榜日期；同范围 Books 留报告。其 [§4 证据段](../../17/README.md#4-证据与知识整合) 即供非作者定点复核，不读全部补充材料。
- **三项新增定点**：#105 CMOTA v1 Tables 2/3 只复核无记忆/顶层/全层对照，文字与表的加权 FID 方向不一致，不从它推新规则；#165 UniTR v1 Table 3 与附录的计时范围，层内交替邻域不含真实控制；#244 v1 只复核 MATH Table 1 的 69.69→73.54→84.32、末组 16 路及 Table 5 的错误验证状态，不看开放工具执行或提示细节。
- **普通排除抽样**：#140 [v1 §实验与 Tables 1–4](https://arxiv.org/html/2308.07661v1) 是自定训练小模型与采样示例、估算算术量和依赖路径，未验证真实端到端或等预算替代，不把短 critical path 当速度反证；#152 [v1 Table 2](https://arxiv.org/pdf/2308.07702v1#page=5) 的角色与反馈一同改变提示，分差不能识别独立机制，也不证等长或等采样；#218 只按防御证据可采范围隔离，不提取攻击技术或实例。#36 [U-Turn v1](https://arxiv.org/html/2308.07421v1) 的前向部分加噪后反向生成与 [SDEdit](https://arxiv.org/abs/2108.01073v1) 早已使用的边界相关；v1 区分初始相关与反向时钟，Fig. 9 的 KID 是总体特征分布量尺，不能证明与输入种子独立，不从本图推可替换的无条件采样或等总求值净收益。保留样本与可重开条件，不将 491 条宽榜排成逐篇待办。
- **最后两项入日报**：#150 [DiffGuard v1](https://arxiv.org/html/2308.07687v1) Fig. 7 与 §5 的低吞吐和更多步不保证更好 AUROC，限静态防御评估的代价对照，不取任何攻击细节。#192 [DiffV2S v1](https://arxiv.org/html/2308.07787v1) §5.3/Table 4 的真值 WER 38.4% 对视觉参照 39.2%，正文称 WER 反优与表不符；只采观测权限、训练音频监督和分项量尺，不听取样本或提炼身份复现。二项均按 New 原事件，不加 Books。

## New 218 跨快照防御测量

- **确版与本窗**：[08-16 CS 原榜](https://web.archive.org/web/20230816060319id_/https://arxiv.org/list/cs/new) New 第 218 条为 `2308.07847`，对应 [v1 版本史](https://arxiv.org/abs/2308.07847v1)的提交 `2023-08-15T15:51:52Z`。按美东截点最早公告界为 `08-16T00:00Z`，[同一 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.07847) `arxiv.content`、`findable` 的 `registered=2023-08-16T01:13:44Z` 为最晚界，两界同属北京 08-16，与原榜一致。不把提交或登记当实发时刻，不纳后续版本。
- **由隔离改为只收防御汇总**：早筛隔离仍适用于攻击机制、步骤、示例、代码与复现。后续只查 [确版 §4.3、§5.2.1 / Figs. 6、8、§7](https://arxiv.org/html/2308.07847v1)，核到升级并不使各任务的干净准确率、受扰准确率及相对下降同时改善，构成分任务回归的反例，不因安全隔离丢弃这套汇总证据。`2 + 1 + 2 = 5`；限两代 GPT-3.5、文中分类任务与既有评价设定，不采攻击材料或操作说明。不变更来源覆盖，不扩大原榜筛选。
- **Books 与交接**：Ch66 [评估身份与同题变体](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声)已承载分责；本项只给历史快照反例，不写书。Archimedes 写本条 [§3/§4](../../17/README.md#3-候选与判断)，不作为本条或整日复核者；请非作者定点核相对量基准、Fig. 6 的 MNLI 双降、Fig. 8 的 QNLI/RTE 反向以及安全采用边界。原 23 项回执可复用。
