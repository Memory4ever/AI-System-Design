# Ch23 第二轮独立语义复核：续段 d

## 边界与恢复约束

- Owner：`MULTIMODAL-REPRESENTATION`，仅修改 Ch23 原第826行 `### Rate、distortion 与下游容量必须联合选择` 起的续段，以及本收据；原1–825由其他 owner 持有，不覆盖。
- 已完整读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；Books 授权取 LEARNING_STATE 顶部当前任务。为读取段落的上一调用意外输出过多 State / 全工作树状态，未用其中研究或前序通过结论作验收依据，后续只作限定读取。
- 本 fresh 复核不读前序作者/独核通过记录，不授未读部分通过，不开展 Research，不写共享 todo/State，不 stage/commit/push，不新建子智能体。
- 本轮基线为 `/private/tmp/books-semantic-review-20261117-rNcFM5/books`；持久快照 `baseline-before-independent-20261117.tar.gz` 由父任务维护。首轮完整基线缺失，不以 index、格式、行数或本次快照冒首轮全无损。
- 恢复时重新读约束、本收据与实际下一停点；这里只记录实际已读/已保存，不预签后续单元。

## 单元1：Rate / distortion / 下游容量

已按顺序实读原826–1007全部机制正文，含 codec/flow与预处理、位置删选/合并、teacher监督位置、consumer条件、声学side channel、频带/逐video容量、codebook schedule、任务边界与有序前缀；不是只读标题或论文列表。

实际窄修：

1. 收窄“信息更多必然要求更大模型、压得更狠必然省下游计算”的单调断言。增加 channels 与独立信息/条件变化的区别，以及重构和预测 latent 两条验收路径；明确合理补全不是原始细节恢复。
2. 在生成 codec → 理解端删选/合并、位置压缩 → teacher/codec 训练间补两处机制交接；将“从固定瓶颈演进到rate再到capacity”的单一谱系收窄为并行/可组合操作点。
3. `2605.22691v1` 原段只有 T 和 signal fraction 名称，V及为何不用幅度未定义。已定点核 primary §II Eq4–9/13、§III Eq27–38 与 §IV Eq43–45：补固定likelihood方差、总数据方差、signal fraction和线性PCA mode阈值，解释缩放相消与utility cutoff；保原nonlinear、finite optimization、下游验收和回退边界。不扩全paper审阅或实验复现。
4. `2605.06207v1` 原段写“累计容量跨数据uncertainty”与“多codebook治理”，容易把理论容量当实际消耗。定点核 primary §2 notation/Proposition1/Eq1、§3 Shared codebook（引言Figure1说明亦一致）：实际用同一Kmax表的前Kt项，不是必须多码表；正文保此可成立的经验接口和有限ImageNet256实验。

实质数学纠正收据：原primary §2 Proposition1写 `H(x_t|x_<t) <= max(0, log2 N-(t-1)log2 K)`，以此推出t*后必零。但链式熵仅给总和上界，`log2 K`也只是各步上界，不是已消耗量的下界，不能这样相减。例如N=K个样本，前两位恒定、第三位区分样本，H3可为log2K，已反驳仅凭N/K推出早期必零；正文不扩此反例，只明确不采用普遍阈值。原经验收益和适用条件不删除、不冒该论文所有结果失效。

保存与读回：上述apply_patch均已实际保存（前两次含不完整长行匹配的尝试原子失败，无半写）；改动及其两侧已实际读回，未改原来源注释/metadata。限定diff、链接和内容保全机械核验将在本次已读范围收尾时记录，不以它们代替语义实读。

## 单元2：Representation Artifact 的分辨率与容量合同

已实读当前1021–1040（原1008–1027）全部正文：native resolution/consumer容量、实际处理网格与装载生命周期、层级codec的内容预算与采样密度、冻结生成器两端适配、全景边界与随机层融合。原分辨率/成本、generator与decoder分责及回退链可顺读，保留其有效内容。

发现随机层融合把“随机非空子集”直接接到“期望等于全层mean”，缺少采样前提和原因。定点核 `2609.31620v1` §3.1–3.3 Eq1–3：原实现是各层同概率iid Bernoulli、条件非空、除以实际保留层数；正文已补可交换归一权重期望1/K的理由，并说明有偏层采样不能继承此结论。未扩附录全证明/实验重审，保原线性平方loss与非线性consumer边界。该完整改段及两侧已保存后实际读回。

## 单元3：从主干表示到密集空间输出

已连续实读当前1041起到“结构化输出的序列与词表交换”结束的全部正文，包含全部中间分支：网格/任务token/动态kernel、独立pixel输出与RGB往返、早stage与BEV、事件/光流与BA/GS、区域辅助/对象mask读口、派生网格/多层多分辨率、噪声时标与dense读出、跨对象功能/跨view集合、共享词表multi-hot、代价聚合/扰动/属性拆分、双时变化和RLE/window输出。工具过长输出曾截断的CORTEX及生成时标至多分支段，后续已用限定sed重新完整读到，不冒截断即读过。

实际修补：

- 首次出现BEV/occupancy/flow/trajectory前补坐标、量纲与输出职责区别，避免默认读者已读驾驶体系；只解释当前表示接口，行动闭环仍交Ch26。
- Selfi前补BA联合调整与Gaussian投影合成的基础前置，使“低重投影/漂亮render不能互证几何”有可解释机制，不再全靠术语；保原方法细节/反侧。
- RLE先定义扫描顺序、同类前景run，用 `[0,2,2,2,0]` 的零起始三字段例串起编码与预测的区别；补S网格、C前景类/N帧与减去全背景组合的含义。定点核 `2602.21627v1` §II、§III-A2与§IV-A/TableI，保原词表/序列交换、group错误作用域、成本及patch拼接边界；不扩全论文/代码重审。完整改段及两侧已实际读回。

## 中间停点（已继续推进，非最终恢复点）

`### 统一像素载体不统一输出语义` 已实际读到其三段正文；下一标题为 `### 载荷布局决定读取难度，而不只决定可逆性`，未读，不授后续通过。本次不是全章完成。最终行号和机械核验结果见后续追加。

## 单元4–5：统一像素载体与载荷布局

已实读统一像素载体全部三段（当前1172–1179），保留RGB carrier、parser、taskstream/噪声与真实感知权限边界，无必要修改。

随后已连续实读载荷布局全部正文（当前1180–1305）：serialization与二维关系、文字渲图/训练媒介与域适配、ARC阶段载荷及适配权限、图拼组/可渲染IR/页面、表格/reading-order/refiner/路径、数值canvas/连续时序/离散时序与事件字段、尺度/频谱迁移、固定图码/高阶incidence与图桥接；不是仅抽首尾。原数值约束、实验反侧、代价/回退和全部source保留。

新增仅三处小桥段：离散关系→量值/单位/时钟；规则canvas→可变图的节点查询支持；以及 `{a,b,c}` 一个共同事件与三次两两事件均可展开为三角形的小例，解释为何必须保存hyperedge/incidence身份。没有新加研究主张、benchmark或实验结论；全部新增及两侧已保存后实际读回。

## 单元6：光学文字载荷

已实读当前1306–1328全部正文：输入视觉压缩/原文回指、重构consumer与续写consumer、PIXEL适配、VIST2历史协议、视觉问题elicitation、字体属性与遮蔽补全。其可见字符与推断补全、任务读出与转录、训练与真实KV/serving边界可连贯理解，无必要修改，不因未修改而冒全source重新审过。

## 单元7：显式空间轨迹与连续中间态

已实读该单元全部正文至“训练轨迹蒸馏不等于部署时执行轨迹”结尾（当前1329–1377）。实际覆盖显式path、canvas监督、ILVR、双stream转移/CrystaL、SCOLAR、语义code与像素往返、显式/latent检索预算和候选权限、PILOT未闭配方、训练轨迹蒸馏与部署删支路；原机制与失败/成本边界保留。

两处窄修：

- 原开头“此前的latent来自原始观察”不适合前文已经讨论生成latent的事实，已改为前文讨论编码/重建/预测载荷；这里专论解题自产中间态，并明确同宽不授同证据资格。
- 原canvas段只给“统一canvas→压缩latent”结果，未说明压缩/监督/消费，亦容易把训练canvas误当部署仍渲图。定点核 `2605.11856v1` §2.1 Eq1–4、§2.2 Eq5–8、§2.3 Eq9：补aspect-aware二维pooling、投影后normalized MSE/cosine对齐与离散CE、两阶段targets、训练teacher forcing和部署K步自产回喂；保可检查性/布局OCR与高风险原文/工具回退边界。不扩全paper/全部表、代码或runtime审查。完整改段和两侧已实际读回。

## 最终本轮停点与保全核验

- 本fresh实际完成实读范围：从 `### Rate、distortion 与下游容量必须联合选择` 起，连续至 `#### 训练轨迹蒸馏不等于部署时执行轨迹` 的末段（`SF-2026-ARXIV-2604-08065`），当前约826–1377。范围内7个自然单元已实际检查并按需窄修/读回，不授Ch23全章通过。
- 下一真实恢复标题：`## Fusion：在哪里让模态相遇`，当前约1378。为检查交接只读过其引入与Early fusion开头，不授Fusion及之后任何机制通过；恢复从此标题完整接读。行号可能被root在原623等不相交范围的修补改变，以标题为准。
- 限定 `git diff --check -- books/part-03-multimodal-world-models/23-multimodal-representation.md` 实际exit0。新收据 `git diff --no-index --check /dev/null ...` 无空白错误输出、exit1为文件有新增差异的正常no-index状态，不冒其为exit0。
- 用Perl实际读取当前与本轮基线的同标题截取段：换行split计527→551；151/151原来源注释完整保留；135个旧Markdown目标全部仍在（现138）；fence2/2；唯一局部Ch24路径存在、目标heading实际FOUND。
- `Fusion`标题起整个未读后缀与本轮基线逐字节相同。14条原非空行被替换，均对应本收据明确列出的收窄/纠错/补原理；其他原行保留。这是本轮范围保全证据，不是缺失首轮基线的替代物，更不以数量/格式授语义通过。
- 机械核验时整文件SHA256为 `0dfa994afaf6b83b643b83b44780ba03503aab978b318673cc7c12da8b3f441b`；root可在不相交范围继续修改，因此它是点时记录，不作全章冻结要求。
- 本worker仅写Ch23授权续段及本收据。现存MM/index内容属于原工作树，未stage/commit/push，未写共享todo/State。首次尝试Node读比对因环境无node失败，已用Perl完成等价只读检查；不将工具尝试当验证成功。
