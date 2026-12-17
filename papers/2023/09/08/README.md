# Daily Research — 2023-09-08

**规范：** V3
**窗口：** 2023-09-07 ～ 2023-09-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T16:07:11+08:00

## 1. 结论

21 个家族已逐项处置，CM3Leon 保留原 09-07 日期但按七月正文去重，不计新增。UMS 区分迁进程与恢复生成状态；Persimmon 的两份词表投影换跨段通信，Ch38 实际书稿已独立写后。局部 cs.DC 切片、主题查漏与不可恢复三栏分别记。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1,470 个 pubDate；9 月邻项为 09-06 DevDay 与 09-13 Dublin  | 已检查 | 限公开 RSS；预告/办公室新闻非机制 |
| SRC-ANTHROPIC | [历史 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)的 `publishedOn` 将 [Claude Pro](https://www.anthropic.com/news/claude-pro)归于 09-07 21:00 BJT；此项是用量与产品计划，不是新模型机制。另核 09-04 Research 回放的历史切片。 | 已检查 | 限可读的作者栏目，不作跨渠道零命中 |
| SRC-GOOGLE-AI | [Google Research 9 月归档](https://research.google/blog/2023/09/)在 09-07 只有 CFD，按范围排除；[DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/)当窗无条。四条目录 URL 的 [09-06～09 历史精确 CDX](../_sources/daily-20230908/DISCOVERY.md#google-官方月档与历史目录边界)均无 HTTP 200 捕获 | 受阻 | 已检查可见月档和对应现行分页；缺同期论文目录，仅以同期官方目录、出版社原始记录或具名作者正文定点重开 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)，标日序列涵盖 09-12 至 09-03；现行第 24 页观测 09-06 至 09-10 中间无 09-07 项 | 已检查 | 目录日期不是论文首次公开；仅作限域定位 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-04&until=2023-09-12) / [Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-04&until=2023-09-12) 的主分支历史 JSON 无下页，按北京日期过滤；Qwen 与 Qwen-VL 主线均没有该北京日提交；不据此判未在别处发布 | 已检查 | 只覆盖两个主分支；不外推全部权重/机构发布 |
| SRC-DEEPSEEK | [DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)检索到较晚的发布材料，不能回填当期官网 | 受阻 | 需同期官方公开档或具名正文 |
| SRC-MOONSHOT | [默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-06T16%3A00%3A00Z&until=2023-09-07T16%3A00%3A00Z)有效 `currentOid=4501715…`，本窗提交分组空且无续页；另查现行 [Kimi Blog](https://platform.kimi.com/blog)作为来源边界 | 受阻 | 缺 2023 年同期站点发布档；有效分支空不证明没有部署 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 主分支](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-04&until=2023-09-12)：09-04 与 09-11 有记录；本窗没有提交 | 受阻 | 项目主线不能代机构 Research |
| SRC-BYTEDANCE-SEED | [现行 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)英文切片 11/11 、无续页；09-09 AudioLDM 2 与其他日期条目不是本窗论文公告 | 受阻 | type 2 技术博客接口空，不推同期博客无发布 |
| SRC-BAIDU-ERNIE | [默认 release/v1.5 精确窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-06T16%3A00%3A00Z&until=2023-09-07T16%3A00%3A00Z)有效 `currentOid=c5d8c03…`，本窗提交分组空且无续页；[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)未恢复本窗记录 | 受阻 | 后来的开源工程不能代同期机构研究档 |
| SRC-XIAOMI-MIMO | [官方 MiMo 发版仓](https://github.com/XiaomiMiMo/MiMo)所指 2025 开始的系列 | 不适用 | 不外推此前小米研究 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog)可打开但可见返回为现代条目 | 受阻 | 待同期作者正文或官方快照 |
| SRC-ARXIV | [精确 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230904&to=20230912&output=json&filter=statuscode%3A200&fl=timestamp,digest)只回 09-06 与 09-08 捕获；DataCite 两页共 1,981 个 DOI、筛 40 个系统类题名；HF 日期页 8 项。[cs.DC 局部回放](https://web.archive.org/web/20230908130054id_/https://arxiv.org/list/cs.DC/recent)当日标题下 9 行，本轮定点处理 UMS #7、Grove #12、Roulette #13 与 HF 的 SLiMe，见[分类与证据](../_sources/daily-20230908/DISCOVERY.md#三条具名恢复与判断) | 受阻 | 定向主题及现有具名线索已审结；局部 recent 不是 New/Cross/Replacement 三栏 |
| SRC-LLAMA-CPP | 定点 [#3024 Metal RoPE](https://github.com/ggml-org/llama.cpp/pull/3024)、[#3060 kernel_norm](https://github.com/ggml-org/llama.cpp/pull/3060)、[#3059 warmup](https://github.com/ggml-org/llama.cpp/pull/3059) | 已检查 | 主线事件与发行制品分开；#3048 F32 合入过北京时间日界 |
| 表外：[Persimmon-8B](https://www.adept.ai/blog/persimmon-8b/) | Adept 作者文章明确标日 09-07；最早找到的[文章捕获](https://web.archive.org/web/20230907173828id_/https://www.adept.ai/blog/persimmon-8b)、[仓库捕获](https://web.archive.org/web/20230907190411id_/https://github.com/persimmon-ai-labs/adept-inference)与 [HF 镜像](https://huggingface.co/api/models/adept/persimmon-8b-base/commits/main)时间记录均在北京次日 | 受阻 | 不以镜像/归档代作者文章日期，不把公告日当独立权重分发日；当期原下载端公开可见时钟缺证 |

详见[当日本窗来源与日期停点](../_sources/daily-20230908/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Norm Tweaking](https://arxiv.org/abs/2309.02784v1) | 2023-09-07 | 将量化后的传播偏差转成分通道的均值与方差校准，更新归一化层而非重新学习所有权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：归一化层的局部校准不改 Ch49 的量化产物、校准与 kernel 分责。 |
| [llama.cpp Metal RoPE 与回归](https://github.com/ggml-org/llama.cpp/pull/3024) | 2023-09-07 | 把位置变换的 GPU 并行实现、归一化正确性和基准路径分别核实，不能从同日补丁数合并性能归因；1 + 2 + 2 = 5 | 深入完成 | 仅报告：相位计算的 Metal 实现不改 Ch13 的位置语义。 |
| [Persimmon-8B 作者技术公告](https://www.adept.ai/blog/persimmon-8b/) | 2023-09-07 | 为避免首末流水段共享词表权重的梯度同步，模型从训练开始采用两份参数；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#tied-weights-与跨-stage-依赖)补拆绑的阶段通信与参数取舍；实际段落 POST 通过。 |
| [PhysObjects v1](https://arxiv.org/html/2309.02561v1) | 2023-09-07 | 用目测相对属性作 VLM 监督，给规划器补超出对象类别的证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 的问答线索不替代实物测量和动作许可。 |
| [ResFields v1](https://arxiv.org/pdf/2309.03160v1) | 2023-09-07 | 共享残差权重字典，时间相关系数可以插值，比较加宽主干与按时间分配表示容量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch25 的表示拟合与可控状态分开，不从重建验证预测。 |
| [Bayes' Rays v1](https://arxiv.org/html/2309.03185v1) | 2023-09-07 | 从固定辐射场得到空间不确定性代理，再用深度误差排序而非 RGB 拟合验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch25 的世界状态与置信边界不由静态重建代理替代。 |
| [Matcha-TTS v1](https://arxiv.org/html/2309.03199v1) | 2023-09-07 | 把条件声学流训练和每次求值的架构费用拆开，联合验语质与含 vocoder 的耗时；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 的少步生成必须逐项验质量和全链成本。 |
| [UMS v1](https://arxiv.org/pdf/2309.03168v1) | 2023-09-07 | 跨编排器不能假定有同层控制权；在编排器、应用进程与嵌套容器三层选可迁路径，再按进程数和恢复成本选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：进程迁移不证明 Ch56 在途生成请求的 KV、提交前沿和设备状态可恢复。 |
| [SLiMe v1](https://arxiv.org/pdf/2309.03179v1) | 2023-09-07 | 不重训分割主干，用少量掩码优化扩散模型条件向量，以 cross-attention 加权 self-attention 读出指定部件粒度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：为 Ch23 冻结表示的可训练读出补局部实例，不改变对任务适配与空间分辨率的约束。 |
| [Roulette v1（仅防御证据）](https://arxiv.org/abs/2309.02820v1) | 2023-09-07 | 设备前段局部重训、共享端冻结，将真实分类标签也纳入保密目标，而不只保护输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch72 的真实部署信任边界不能由作者受限分类测量替代。 |
| [AdapT v1](https://arxiv.org/pdf/2309.02772v1) | 2023-09-07 | 在代码生成的结构边界改变温度，而非全序列用同一随机性，区分首答和多样本可用性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch20 不用特定代码布局作为默认采样设置。 |
| [Phrase Grounding and Task Performance v1](https://arxiv.org/pdf/2309.02691v1) | 2023-09-07 | 在同一批视觉语言任务中分开量定位和任务正确性，检验新增定位监督是否同时改变两者；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 密集空间输出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)分离空间读出与任务成功；保留反例。 |
| [Self-Familiarity v1](https://arxiv.org/html/2309.02654v1) | 2023-09-07 | 在正式回答前用掩码重建的概率估计概念熟悉度并决定是否作答，改变拒答时点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 的可答与应拒人口不能用熟悉度代理替换。 |
| [DiffSegmenter v1](https://arxiv.org/pdf/2309.02773v1) | 2023-09-07 | 用固定扩散过程的一步读图、文字 token 分类与 self-attention 补区域，不需为零样本分支迭代优化掩码；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 密集空间输出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)已有冻结表示、类别条件及密集输出；不换训练假设。 |
| [HERON v1](https://arxiv.org/pdf/2309.02632v1) | 2023-09-07 | 用已知回报因素的显式优先级生成弱轨迹偏好，再学奖励模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31 区分比较标签、真实偏好与策略验收；不把一个局部规则换作默认。 |
| [EMO v1](https://arxiv.org/pdf/2309.02666v1) | 2023-09-07 | 随机丢输入与按可观测变化选择性跳过昂贵检测是不同路径，独立测关联质量和运行处理量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 的观测有效性不能由检测复用或 FPS 证明。 |
| [Diffusion-based Time Series Data Imputation for Microsoft 365 v1](https://arxiv.org/pdf/2309.02564v1) | 2023-09-07 | 以可见时序条件生成未观测值，用同一预测头比较插补代价与下游质量；1 + 2 + 2 = 5 | 标准完成 | 仅报告：Ch27 分开样本制备及真实任务验证；不改数据默认方案。 |
| [On Reducing Undesirable Behavior in Deep RL Models](https://arxiv.org/pdf/2309.02869v1) | 2023-09-07 | 从局部状态—动作标签学习惩罚条件，再独立测被标行为和原任务回报；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-RLHF` Ch31；额外监督与可验执行约束仍分开 |
| [HAE-RAE Bench v1](https://arxiv.org/pdf/2309.02706v1) | 2023-09-07 | 按文化知识、阅读和词汇分别定义韩语评估，再区分 API 生成与显式似然选项；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Gender-specific Machine Translation with LLMs](https://arxiv.org/pdf/2309.03175v1) | 2023-09-07 | 模糊输入给出两种文法性别翻译，用对应与反向参照核验受控变化，再验一般文本别被改坏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；受限模型/语言的参照对照，不代表社会属性或任意文本质量 |
| [Compressing Vision Transformers for Low-Resource Visual Learning](https://arxiv.org/pdf/2309.02617v1) | 2023-09-07 | 在同一边缘设备上分别验参数体量、精度与执行路径；同一降精度配置可对不同模型有相反吞吐结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49；窄视觉部署边界，不改 LLM 量化默认 |

原候选 [CM3Leon v1 检索深度对照](https://arxiv.org/html/2309.02591v1#S3.SS2) 保留 **2023-09-07** 的 arXiv 事件日期和 [否决记录](../_sources/daily-20230908/DISCOVERY.md#cm3leon-原候选去重)，不计新增、评分或本次 Books。

## 4. 证据与知识整合

本节区分原件支持范围、作者侧判断与已复用的局部回执，不代替整日独立复核。

### [Norm Tweaking](https://arxiv.org/abs/2309.02784v1)

[v1 方法、Tables 2/3/6/8/9](https://arxiv.org/html/2309.02784v1)：权重量化后只校准归一化层参数，以分通道均值和方差对合浮点模型而非逐点重建；Table 8 的 BLOOM-7B/GPTQ 对照中，匹配真实校准输入均值和方差的高斯输入仍差，自生成文本不等无需校准人口，增加迭代也可能过校准。W2 下 LLaMA-7B 的 LAMBADA 相对 GPTQ 改善但离 FP16 仍远；Table 3 单 A100 是离线量化加工时间，不是端到端推理，不采用“少训参数就无开销”或“2-bit 通常无损”。

### [llama.cpp Metal RoPE 与回归](https://github.com/ggml-org/llama.cpp/pull/3024)

[Metal RoPE 固定差异](https://github.com/ggml-org/llama.cpp/commit/be8c9c245bd129ebabb80e0a7a8dd7daeb4d30af.patch)把每线程组由 1 改为 32 线程、按坐标独立计算相位；[#3060 固定差异](https://github.com/ggml-org/llama.cpp/commit/be6beeb8d75294552c4918fce06d7b84eebf3d79.patch)恢复 kernel_norm 组内共享归约的同步，不是 RoPE 消融。因正确性与基准口径变化作局部深入：[#3059 固定差异](https://github.com/ggml-org/llama.cpp/commit/15b67a66c2f2d6032415b28a699b5131962318f1.patch)在 prompt eval 暖机用 `min(2, n_batch)`，生成暖机仍为一个 token，不能拿旧路径与新路径时延互代。只核静态差异，未跑数值或性能回归。

### [Persimmon-8B 作者技术公告](https://www.adept.ai/blog/persimmon-8b/)

[Model Details](https://www.adept.ai/blog/persimmon-8b/#model-details)明确将首段输入嵌入和末段词表输出投影拆为不同参数，目的是避免大词表共享梯度跨慢链路同步。为验证 Ch38 原有绑权重论证缺少的替代分支，定点核对共享逻辑参数在初始化、归约、优化器、checkpoint 四处的一致性条件：拆绑只撤去这一跨 stage 共享约束，末段投影仍做，常规 TP/DP 归约仍由实际并行布局决定，且须存储两份独立逻辑参数及相应状态。Q/K norm、激活与长序列预算一并改变，原公告无等条件拆绑消融；不采纳推理等价、固定吞吐增益或质量改进，模型质量、逐卡驻留及推理成本须复验。只采用作者日期级技术公告，不把它当成权重独立分发或执行凭据。

### [PhysObjects v1](https://arxiv.org/html/2309.02561v1)

§§3、5.1–5.2/Tables 2、3、6、18：质量／易碎等连续属性用相对判断，允许等价或不清楚，不输出物理测量单位。51 个任务（8 场景）的人评计划对照为无 VLM 33.3、原 InstructBLIP 56.9、PG 88.2；不是执行成功率。现有 VQA 两项 71.4→67.5、52.4→48.7，说明局部监督有跨能力反退。真实任务仍需感知、可行性检查与闭环控制。

### [ResFields v1](https://arxiv.org/pdf/2309.03160v1)

§§3–4/Eqs. (3)–(4)、Fig. 4：整段信号共享一组残差权重基，线性插值的是相邻时间格点的系数；系数与权重基再合成各时刻的层权重残差，不是普通残差激活或线上 LoRA。相比每个时间点独立存完整层权重，共享基限制参数规模并保留跨时间耦合。Fig. 4/Table 1 的主实验按帧独立置系数，留出 10% 随机像素而不是留帧；时间插值的附录 Table A.2 才留出 10% 帧。两者都不验证未观测动力学、因果转移或控制。

### [Bayes' Rays v1](https://arxiv.org/html/2309.03185v1)

§§4–5/Figs. 4、6：固定原 NeRF，在空间扰动上用局部二阶近似估计不确定场，沿射线聚合。分别按预测不确定性和参考深度误差从高到低移除像素，AUSE 是剩余像素的两条深度误差曲线之差的面积，不是各算一项 AUSE。4 个 ScanNet 场景使用真值深度，4 个 Light Field 场景使用伪深度，不能当任意场景的校准置信。去除漂浮伪影时，逐场景从十个候选阈值选最好点不同于固定阈值；图质与像素覆盖率分开。

### [Matcha-TTS v1](https://arxiv.org/html/2309.03199v1)

§§3–4/Table 1/Fig. 3：以 OT 条件 flow matching 学声学 ODE，并另改网络。给定测试集的 MAT-2／MAT-4／MAT-10 RTF 0.015／0.019／0.038，MOS 3.65／3.77／3.84；FS2 RTF 0.010 但 MOS 3.29。GRAD-4 对 GCFM-4 比目标，但 GRAD 用官方 checkpoint 而非等预算重训；GCFM-4 对 MAT-4 再比结构，不能把全部差值归 flow。单实验温度、40 条人工听测和这份声学协议不等实时首帧、多说话人或任意服务吞吐。

### [UMS v1](https://arxiv.org/pdf/2309.03168v1)

§III/Figs. 1–3 将可用控制权与迁移状态分开：可改编排器时用其生命周期接口；可改服务部署时只恢复应用进程；两者不可改仍可在允许嵌套运行时的环境迁移内层容器，并非不需任何运行前提。先准备目标，区分冻结／checkpoint、传输与恢复，并保留源直至目标确认；决策器的何时、迁什么、迁往哪里在 v1 仅为占位。§IV/Figs. 4–6/Table I：两台 1 Gbps 相连的 VM 上，单进程 memhog 的进程级路径较轻，但多进程且权限受限时恢复成本可使排序反转。YOLOv3-tiny 的 160 KB 单图推理期间每路径重做 30 次，用辅助进程每秒心跳估停顿，不是客户端请求尾延迟，且辅助进程本身也改变恢复工作；异构编排器对照另用 128 MiB 单进程服务。不能从进程重新运行推出 GPU/分片状态、在途请求完成、无中断或 LLM SLO。Ch56 的抢占／撤机段仍以请求级可恢复状态为准，原结果仅报告。

### [SLiMe v1](https://arxiv.org/pdf/2309.03179v1)

§§4–7/Fig. 8/Tables 1–2、6：保留 SD 2.1 主干，按参考掩码优化文本条件向量，用聚合 cross-attention 加权空间 self-attention，再对指定部件读出；测试图在固定噪声时点前向读图，不重新训练，也不跑完整图像生成。适配仍需带掩码样本和迭代优化（§6 为 150 epochs），不是零样本或无需计算。PASCAL-Part 裁图马类的单标注平均 mIoU 为 46.6，对 SegGPT 的 39.7，但头、腿退步；10 标注的 ReGAN 对照是另一组，不能混作同预算。Table 6 的损失项消融限所测车类，Fig. 16 低分辨率图会漏小部件。均值与局部跨类示例不证明任意粒度、开放域或实时分割；Ch23 按表示生产者和任务读出分别验收，本项只作局部实证。

### [Roulette v1（仅防御证据）](https://arxiv.org/abs/2309.02820v1)

只采用 v1 §1.2、§5.2/Table II 的防御目标与作者测量：相同 CIFAR10 设置的 baseline／防御服务任务准确率为 80.40%／71.46%，100 张上的重建相似性 SSIM 为 0.4295／0.1025。设备端承担本地适配、远端共享部分冻结，真实标签也作为保护对象。质量下降与相似度变化分别保留，不能从较低 SSIM 认证标签安全、全路径差分隐私或真实部署保护。未展开攻击机制或过程；Leibniz 已独立核对保留边界与图表所在小节。

### [AdapT v1](https://arxiv.org/pdf/2309.02772v1)

§3–4/Eq. (3)、Tables 1、3：Python 代码块首 token 用较高温度，其余位置用较低温度，不读预测熵或修改模型；为打破同一种程序骨架的采样集中。固定 top-p 0.95、15 次采样下，HumanEval 的 CodeGeeX-13B 相对最佳所列恒温 pass@15 从 36.0% 到 40.9%；InCoder 的 pass@1 为 15.2%，低于匹配的最佳恒温 15.3%。模型、编程语言、温度选择和执行测试人口有界；同段倍率不证明每一次回答都更可靠或等时延，须计多样本与跑测试，保留恒温和 greedy 对照。

### [Phrase Grounding and Task Performance v1](https://arxiv.org/pdf/2309.02691v1)

§§3–5/Table 3：用 Flickr30k Entities 的指称游戏在同一语境分报选中图像与所指区域的平均 IoU，并比较加入域内标注。ViLT-Aligner 在已有定位预训时，任务准确率 63.37→65.85%，而显式区域 IoU 4.70→40.98；变化幅度相差很大。KiloGram、Touchdown 与 Flickr 的输入及任务定义不同，不能直接均比分；训练要付预训与短语框标注，且从显式定位或相关性都不能推出每次决策依赖该区域或部署动作安全。

### [Self-Familiarity v1](https://arxiv.org/html/2309.02654v1)

§§3–4/Table 2：先提取指令中的概念并生成解释，遮掉解释中的概念词，再用受约束、含原概念的候选得到生成概率分数，聚合后用阈值决定是否给正式答案。Concept-7 的 515 条测试指令来自 106 个真实和 74 个虚构概念；Falcon-7b-instruct ROC-AUC 0.926，最佳表内采样基线的 AUC 0.666，全部列出的非本方法基线最高为 0.706。任务是识别这种构造的可能不熟悉指令，不是核最终自由回答是否正确；模型调用和阈值校准没有消失，熟悉术语也可能答错。域变、长尾事实或拒答代价高时必须验覆盖和答案质量，不能替事实检索。

### [DiffSegmenter v1](https://arxiv.org/pdf/2309.02773v1)

§3、Tables 3–5：从候选类别词与噪声图像 latent 读 U-Net cross-attention，再利用较高空间分辨率 self-attention 补全遮罩，可加 BLIP 的文字条件和类别过滤。以 VOC 训练子集作 mask 消融，平均 cross 方案 61.25 mIoU，全配置 70.49；固定其余设置，单噪声时点 100 为 70.30，多个步的平均 70.49。零样本冻结读出与弱监督下游 ResNet101 另训不是同一实验；仍花条件制备、主干前向和每类评分，未经任意类词、背景或在线延迟验收。

### [HERON v1](https://arxiv.org/pdf/2309.02632v1)

§3、Tables 1/2/4：从最优先的已定义回报因素开始比较两条轨迹，若不足以区分才降到下一层；由规则生成训练对，再用偏好奖励模型指导策略。需要人工定义因素和顺序，并生成与评分轨迹，不等同人类逐对评价，更不保证学到偏好本身。APPS raw pass@1 低于 CodeRL 奖励（1.282 对 1.371），raw pass@80 则反向（9.92 对 9.44）；按题给公开测试筛候选是 Table 2 另一人口。受制于采样、测试和阈值；不认为代理能替最终正确性或可泛化的偏好。

### [EMO v1](https://arxiv.org/pdf/2309.02666v1)

§§III–V/Tables IV、IX、X：对照随机资源掉帧、周期性跳检测和有状态的主动选择；相似度判定可配位置估计，连续跳过仍强制周期内检测。MOT-17 的 FairMOT 分支中，不跳过 IDF1 78.2%、MOTA 73.002；NCC 分支跳 60.7% 的检测，IDF1 78.9% 而 MOTA 71.1，不能用一列宣布整体更好。Algorithm 1 对相似度比较方向的印刷与文字说明不一致；只采用表 IX 的实测策略对照，不从伪码补出精确判定式。检测跳过不是把该帧当没来；须计估计、相似度开销与快运动、移动相机反退。测量不授物理控制安全或任意部署净收益。

### [Diffusion-based Time Series Data Imputation for Microsoft 365 v1](https://arxiv.org/pdf/2309.02564v1)

§§2–4/Tables 1–2：用同一序列的已观测片段对缺失值做条件扩散，单独报遮盖插补误差及下游故障分类。在六个月 Microsoft 365 指标、T4 环境，以同一 Transformer 架构在不同插补结果上分别训练预测器；完整与少步分支的 F1 为 62.18 和 60.62，并非同一已训练预测器的输入替换。作者少步加速只量插补环节，不是告警服务时延。保留时间窗及缺失分布作验收条件；低插补误差不保证故障泛化，模型生成也不能代原始指标与告警策略。

### [On Reducing Undesirable Behavior in Deep RL Models](https://arxiv.org/pdf/2309.02869v1)

§§3–5 的受限树以带标签的状态—动作对判定什么时候修正训练奖励，不在部署端强制禁止。Aurora 使用约 11,000 对正例和 11,000 对负例，图 6 每个乘数训练五模型，报告约 60% 的不良行为比例相对下降而仍非零，训练时间最多增 38%；Traffic Control 是另一人口和训练时钟。树学到的是给定标签的代理，会漏新状态或把合理动作当错误；不能推广成修复所有 corner case 或正式约束证明。

### [HAE-RAE Bench v1](https://arxiv.org/pdf/2309.02706v1)

§§3–4、表 1/2 的六个任务独立构造。Polyglot-Ko 12.8B 与 Text-Davinci-003 的总均分为 49.3/49.2，但阅读为 40.3/60.1、历史为 68.6/30.3；API 用三示例生成，开放权重用对数似然评分。人口、任务和读出协议不一，不能证明小模型同等知识或训练分布是唯一原因。含近期知识的 GK 切片单报，阅读题受再分发限制。

### [Gender-specific Machine Translation with LLMs](https://arxiv.org/pdf/2309.03175v1)

§§3–5、Tables 7、12 用留一示例避免题目自己进入提示；模糊语料把同一译文与匹配、反向两种参照对比，FLoRes 另查一般文本受影响多少。表 7 的平均两种输出 BLEU 差随示例 5/16/32 增至 0.31/0.63/1.02，这不是相对无控制翻译的退化量；分数相同也不是逐句同义。双选项输出、解析错误与语境需求要分别验，参照只支持作者测的语法性别。

### [Compressing Vision Transformers for Low-Resource Visual Learning](https://arxiv.org/pdf/2309.02617v1)

§4 表 2 在 LPCV 场景分割、Jetson Nano 4GB 上，蒸馏后的同为 UPerNet 解码器架构，MobileViT 的 FP32/FP16 吞吐 3.11/4.49 FPS；ResNet18 为 6.02/5.94，参数反较多。论文未逐算子归因，不把两个骨干差写成单一 attention 成本；作者还报模型及系统的 RAM／swap，不能以磁盘权重或平均 FPS 代端到端延迟、显存或机器人可用性。

## 5. 缺口与下一步

- 本窗终态保留项：arXiv 当窗完整 New/Cross/Replacement 或同期邮件未恢复；只在取得带日原榜、同批邮件或能证明具名修订归属的原件时重开 [对应来源范围](../_sources/daily-20230908/DISCOVERY.md#三条具名恢复与判断)。登记分页和 cs.DC 局部组不能补签完整三栏。
- 本窗终态保留项：Persimmon 作者公告已经采用，独立权重分发须有当窗原分发端公开证据才重开。Google 的可见月档和分页已查，缺同期档的机构仅凭同窗官方快照、具名制品或作者正文定点重开。上述缺件不用于正面证据、不进入 Books、不支持无遗漏断言。混元按授权暂停。

## 6. 复核

复核者：Archimedes（原七及尾部四项）、Leibniz（UMS、SLiMe、Grove、Roulette、Google 与 CM3Leon）、Euler（主题七项及 EMO 纠错）、Hegel（Ch38 实际写后）；不复签各自执笔材料。

结论：通过

- 原七项经确版回查，ResFields 分开随机像素留出与时间插值留帧，Matcha-TTS 不混声码器 RTF 与纯声学计时；Persimmon 只证作者披露及两份参数的取舍。Ch38 实际段落核过梯度同步与投影/storage 边界。
- 主题七项复核同步了掩码重建、代码块首 token、相同架构分训及 EMO 伪码不一致；具名尾部四项的回报、韩语评估口径、翻译参照和设备 FPS 反侧通过。未采纳标签安全或任何攻击流程；用有条件的防御指标而非训练中的代理签部署。
- 原 cs.DC 切片、相邻公告、去重与排除抽核包括 CM3Leon 七月同证、Grove 通用系统范围、加密图像域适配和仅模拟的定位。未把 1,981 个宽登记或受阻机构的空索引当实际覆盖。V3 结构校验通过。
