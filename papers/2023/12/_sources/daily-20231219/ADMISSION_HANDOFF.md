# 2023-12-19｜作者首批准入

来源日 BJT 2023-12-18，UTC `[2023-12-17T16:00Z,2023-12-18T16:00Z)`。检查于 2026-12-09 22:11～22:20 +08:00。复读项目入口与当日空停点；不复用邻日报候选。

- [CDX exact](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231218&to=20231218&output=json&filter=statuscode%3A200) 98 条回放索引；[05:19:49 UTC](https://web.archive.org/web/20231218051949id_/https://arxiv.org/list/cs/new)、[15:36:51 UTC](https://web.archive.org/web/20231218153651id_/https://arxiv.org/list/cs/new) 都是 Mon 18 Dec：New 1–324、Cross 325–387、Replace 388–591。三份成功回放的栏、序号和 591 个唯一 ID 一致；这是实榜覆盖边界，不是初筛人数。
- [2023-12-19 当期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 与较早同规则版本：周日 20:00 EST = 12-18 01:00Z；[DataCite 12-18 arxiv.content](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-12-18%20TO%202023-12-18%5D&page%5Bsize%5D=1000) HTTP 成功 779/779 共一页，全学科。阳性样本 [ReST meets ReAct](https://api.datacite.org/dois/10.48550/arxiv.2312.10003) v1 12-15 18:20:15Z、findable 登记 12-18 02:56:10Z，双界同 BJT 日，且榜中 New #312。
- 用 12 类范围栏限定任务；在 New/Cross/Replace 按基础模型与数据、训练初始化、长上下文压缩、采样、视觉 grounding、Agent 与 VLA 带近邻词选题摘。当前下列只代表首批准入请求，未闭分类的各切片、其余公司和实质修订。

| 精确原件 | 原约束、新增及待验证边界 |
| --- | --- |
| N7 [Weight Subcloning v1](https://arxiv.org/abs/2312.09299v1) | 拟入，2+2+2=6，Ch28。无同规格 checkpoint 时由大模型排序并裁嵌入维、删块、初始化小模型，核与随机、小模型蒸馏/继续训练的训练量与终点质量；不把 teacher 的训练当免费。 |
| N8 [Self-Evaluation v1](https://arxiv.org/abs/2312.09300v1) | 拟入，2+2+2=6，Ch66。开放生成置信改成 token 级 pointwise 或组内比较；核 risk-coverage、false abstain、数据协议与额外查询，不泛称“自评可信”。 |
| N103 [Marathon v1](https://arxiv.org/abs/2312.09542v1) | 近邻待定。仅长文选择题和排行不够；只核长度与推理难度是否被独立操纵、三个优化参照有无评价反侧。 |
| N118 [Semantic Compression v1](https://arxiv.org/abs/2312.09571v1) | 拟入，2+2+2=6，Ch75。先根据语义减少送入 LLM 的冗余，不是原生扩位置窗；分账前级压缩开销、压缩率、遗漏必要线索和反例。 |
| N136 [Faster Diffusion v1](https://arxiv.org/abs/2312.09608v1) | 拟入，2+2+3=7，Ch24。观察 U-Net encoder 特征的跨步变化、复用部分步，比较真实采样成本和纹理修正；不把作者速度数字代 SSE、完整生成或所有噪声段。 |
| N303 [LoRAMoE v1](https://arxiv.org/abs/2312.09979v1) | 拟入，2+2+2=6，Ch30。冻结骨架后区分 LoRA 专家分工与局部路由平衡；在固定模型/数据量对照核“保知识”是参数不变还是回答准确，普通 LoRA/Routing baseline 不能省略。 |
| N312 [ReST meets ReAct v1](https://arxiv.org/abs/2312.10003v1) | 拟入，2+2+2=6，Ch81。把不可微检索调用的交互轨迹过滤再训练，不是端到端反传；核采集、筛选老师、调用次数/上下文和评估适用域。 |
| N321 [Challenges with unsupervised LLM knowledge discovery v1](https://arxiv.org/abs/2312.10029v1) | 贡献明确，纠错须深入，Ch66/Ch5 拟取唯一 owner；一致性损失对非知识的高方差特征同样成立，独立对照真值和干扰特征。12-18 榜与 DOI 互证 arXiv 事件；[Google 目录](https://deepmind.google/research/publications/66937/)标 12-15 但仅连 arXiv，不能证明 12-15 正文已可读。定点核该日期差异（不直接以 v1 提交替换）。 |
| N322 [Osprey v1](https://arxiv.org/abs/2312.10032v1) | 拟入，2+2+2=6，Ch23。指令证据从全图/包围盒换为 mask 对齐视觉特征，核 region 指令数据与 extractor 各自贡献，以及区域级与全图指标分离。 |
| N324 [PTv3 v1](https://arxiv.org/abs/2312.10035v1) | 拟入，2+2+2=6，Ch23。放弃精确 KNN 邻域换序列近邻，使感受野和计算预算变化；核单/多数据训练分开、速度/内存的同配置限制，不泛化到文本 attention。 |
| N35 [Arabic Mini-ClimateGPT v1](https://arxiv.org/abs/2312.09366v1) | 代表排除。题摘结果是阿拉伯语气候领域数据与检索应用的回答偏好，未分离支持通用训练或检索策略的新机制；不另追日期。 |
| N76 [No-Skim v1](https://arxiv.org/abs/2312.09494v1) | 防御可靠性边界：保留“动态跳算不可只用均值授固定资源保障”的高层信号；不提取构造和攻击复现，不把攻击流程作为采用证据。 |

机构边界：[OpenAI Preparedness Beta PDF](https://cdn.openai.com/openai-preparedness-framework-beta.pdf)封面 12-18，不是带时区的公开时间；[讨论线索](https://community.openai.com/t/foundational-must-read-gpt-llm-papers/197003/77)原帖时间 12-18 19:32:05Z 即 12-19 BJT，且后编辑，不是原始发布边界。恢复作者公告或同期原站载荷再决定归属；风险治理仅作高层 release gate 条件，不展开攻击/双用资料。智谱 [CogVLM 团队 release 日志](https://github.com/zai-org/CogVLM/blob/main/README.md#release)记 12-18 Web UI 是单独界面工件，未见更改模型、评估或可靠性机制，不重复算 12-15 CogAgent 论文。

### 追加校准：CogAgent-VQA 发布兼容变化

[HF 提交史](https://huggingface.co/zai-org/cogagent-vqa-hf/commits/main)给 [8523fb2](https://huggingface.co/zai-org/cogagent-vqa-hf/commit/8523fb2e9d1d67b306439b19e60059545f5882cc) 12-18 03:00:30Z、后续模型代码提交 03:07:05Z、[5413a5b](https://huggingface.co/zai-org/cogagent-vqa-hf/commit/5413a5b7f1ddf5749f93b6a3ae823673498bc8b1) 更新权重 10:49:34Z。比较父子原文件（先统一换行，非 +967/-917 的表观大改）：[父](https://huggingface.co/zai-org/cogagent-vqa-hf/raw/952cd27008430513edf62f27b025e00626cc4d12/modeling_cogagent.py) 从 util 导入 FastRotaryEmbedding，[修订](https://huggingface.co/zai-org/cogagent-vqa-hf/raw/8523fb2e9d1d67b306439b19e60059545f5882cc/modeling_cogagent.py) 改在模型文件以 PyTorch 构造 sin/cos cache，按 position IDs 读取并旋转 Q/K，主 attention 的 SDPA 分支前后都在。拟作重要兼容修订，不重复计 12-15 论文；须确认当日精确公开边界及 03:07 后继是否覆盖决定性实现。不能由变更标题推出整个仓无 Triton、逐位等价或 GPU 性能。10:49 权重变化另记工件，不与依赖改动合并归因。若只有提交时间仍缺首次可访问凭据，不把兼容命题放入当窗正式候选。

### 补批：Replace 精确差额

同一 Mon 榜四个 Replace 栏位核 [版本历史](https://web.archive.org/web/20231218153651id_/https://arxiv.org/list/cs/new) 后，读取精确 PDF 作分页及归一空白后的正文差分，不以最新版或 PDF 文件大小独自判断。停在决定候选的 §4/表格与说明，不扩展到无关领域任务。

- **拟纳实质修订 R521 Missing U，[v2](https://arxiv.org/html/2310.20092v2) → [v3](https://arxiv.org/html/2310.20092v3)**，不重复评分；需独立校准增量。原 cU-Net/Neural ODE 动态块在五页 v2 已披露，20 页 v3 追加 §4.2 的多噪声去噪、SSIM 与 LPIPS 的分离，以及 §4.3 和附录。§4.1/表 1 与脚注保留实质边界：时延是 CPU，三个数据集的两方案步数不同，CelebA cU-Net 的 FID 反而更差；不把一方更少步和更好单指标概括成等质量、等步或 GPU 快。取 `MULTIMODAL-GENERATIVE-PARADIGMS`（Ch24）；只审修订新增的证据，不将旧动态块重新入选。
- **R575 TigerBot [v1](https://arxiv.org/pdf/2312.08688v1) → [v2](https://arxiv.org/pdf/2312.08688v2)**：15 页、归一文本 7,297 个 token，两份差为 arXiv header 的版本号和日号；未见配方或评价变化。不重计。
- **R590 low-precision outliers [v1](https://arxiv.org/pdf/2312.09211v1) → [v2](https://arxiv.org/pdf/2312.09211v2)**：7 页、各 4,193 个文本 token，差为拼写、大小写与 arXiv header；保持 12-15 的 v1 事件，不以 2024 v3 回填。
- **R562 PaperQA [v1](https://arxiv.org/pdf/2312.07559v1) → [v2](https://arxiv.org/pdf/2312.07559v2)**：20 页，观测差额主要为机构署名、引文格式、断词/重排；仍是同一科学文献全文检索和 LitQA 评价。未确认另有本窗独立通用检索/执行机制，按暂缓范围不收科学任务指标，不扩大周/月补检。

### 主题补筛：系统、评价与多模态

在实榜 1–591 的既定主题切片补看：cs.AR/DC/OS/PF/PL 用 placement、parallel、compiler、GPU、inference、accelerator、quantization；cs.LG/CL/AI 用 representation、retrieval、training、probe、memory；cs.CV/RO/IR/MA 用多模态融合、生成/动作表示、系统执行和评测。浏览主题标题与近邻全文摘要；不是每类的逐项队列。以下原件尚需补批校准，不据此关闭其他仍可执行的具体修订检查。

| 原始榜位 | 判定与可证伪命题 |
| --- | --- |
| N53 [Multi-model scheduling on heterogeneous chiplets v1](https://arxiv.org/abs/2312.09401v1) | 拟收命题是 GPT-2/ResNet50 跨 chiplet 的按层流水、占用和能耗，不是峰值倍率。后到日期反证：v1 明示 AICS'23 接收的海报摘要，[IBM 11-28 会场](https://www.zurich.ibm.com/thinklab/AIcomputesymposium-2023.html)的[当期海报名单](https://www.zurich.ibm.com/pdf/thinklab/AICS2023_Posters.pdf)获取同题 T2.6 与第一作者。确定更早具名技术展示和 arXiv 事件；名单没有海报正文，先不把核心当本窗首发。只有取得海报正文或能隔离 arXiv 实质新增的版本依据才重判。 |
| N163 [Probing Pretrained Language Models with Hierarchy Properties v1](https://arxiv.org/abs/2312.09670v1) | 拟入 2+1+2=5，Ch66。单个 hypernym 分类不涵盖祖先/兄弟约束；核评价设计怎样区分探针学会任务和表示满足结构，以及结构注入对异任务仅部分迁移的反侧。 |
| N207 [DreamTalk v1](https://arxiv.org/abs/2312.09767v1) | 拟入 2+2+2=6，Ch24。将带风格的唇同步和可从音频估计的表现条件拆开；核无参考分支、条件估计和唇同步是否分消融，避免把口型分数当风格/视频泛化。 |
| N315 [Movement Primitive Diffusion v1](https://arxiv.org/abs/2312.10008v1) | 拟入 2+2+2=6，Ch26；只核非临床桌面物体通用控制中，先生成轨迹基系数再解码为平滑动作，而不是逐时间动作噪声。按模拟与真实分报、比较示教量及平滑度与任务成功取舍，不作医疗/实际操作建议。 |
| N18 [WaveCert v1](https://arxiv.org/abs/2312.09326v1)；N304 [ACPO v1](https://arxiv.org/abs/2312.09982v1) | WaveCert 确有验证机制但摘要证据针对 RipTide 一般 C dataflow 编译，无直接模型计算/并行资产；只作编译边界线索，不记录故障复现。ACPO 的学习模型是通用 LLVM loop unroll/inliner 调参角色；基准未给大模型计算图或 kernel 设计取舍，不据 AI 名字入选。 |
| N24 [LLM-MARS](https://arxiv.org/abs/2312.09348v1)、N50 [Talk2Drive](https://arxiv.org/abs/2312.09397v1)、N234 [SMILE](https://arxiv.org/abs/2312.09818v1)、N261 [Distributed MoE](https://arxiv.org/abs/2312.09877v1) | 依次是小场地机器人 LoRA 行为树应用、车辆接口特定用例、解释笑声数据/现成文本基线、经典估计量合并而非 Transformer expert 路由。保系统范围及贡献排除，不将工程数字推成可部署安全或跨域保证。 |
| R455 Label Words、R534 Yuan 2.0、R581 SpeedUpNet | 已由[续核修订](REVISION_NOTES.md)记录替代度量脚注、教师出处删改及精确版本撤回，不将旧机制重复入本日。 |

### 终核补查：检索与诊断近邻

仍用 BJT 12-18 同一实榜，补读系统比较或反侧可能被标题漏掉的具名近邻；不用下面的数量作范围覆盖证据。

| 榜位与精确原件 | 作者处置，待独立差额校准 |
| --- | --- |
| N149 [Interactive Query Simulations v1](https://arxiv.org/abs/2312.09631v1) | 拟窄收，2+1+2=5，Ch66。把上一轮交互与反馈带进 user simulator 的 query reformulation 和会话评价；需核真实行为参照与模拟“更高效”是否不同指标，避免将模型扮演当实人验证。无原实验对照则只作工具记录。 |
| N183 [Whiten-MTD v1](https://arxiv.org/abs/2312.09716v1) | 拟窄收，2+2+2=6，Ch76。多教师视觉检索的相似度坐标不共量，先各自 whitening 再融合监督；如能拆直接融合、同题评价和单小 student 的总费用，则是独立索引生产边界，不是“老师数多便好”。不将预训练权重成本或做白化的统计量隐掉。 |
| Cross #367 [Vectorizing string entries v1](https://arxiv.org/abs/2312.09634v1) | 拟窄收，2+1+2=5，Ch76。只审 fuzzy join 的词法变体与语义多样列之间的编码选择，普通表格分类不作为新增基础模型机制，不推全检索场景；如无法隔离 join 的证据则按应用排除。 |
| N164、N309、N314 | [InstructPipe v1](https://arxiv.org/abs/2312.09672v1)的主要证据是具名可视化编辑器原型的点击与小样本人因，不见对通用工作流执行的错误、动作隔离或语义验证增量；[SCAR v1](https://arxiv.org/abs/2312.09997v1)是单选视觉谜题专用架构，不以多子任务直接纳通用 VLM；[Persona v1](https://arxiv.org/abs/2312.10007v1)的主要增量是特定角色数据，筛选/回喂迭代与“像人”判分不能单独证明人物事实或普适监督改进。维持代表排除。 |
| N184 [Shortcut probes v1](https://arxiv.org/abs/2312.09718v1) | [作者正式同题论文](https://aclanthology.org/2023.findings-emnlp.424/)及摘要与 arXiv 同核心，早期 EMNLP 2023 Findings 有正式纸面出处，不把 arXiv 挂牌当作新诊断机制。若需要归属到精确旧日报，另取会议期间正式可读的时间证据；本日只判无已验证修订增量。 |

### 智谱当窗日切和示例状态合同

[ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-12-17T16%3A00%3A00Z&until=2023-12-18T15%3A59%3A59Z)、[CogVLM](https://github.com/zai-org/CogVLM/commits/main/?since=2023-12-17T16%3A00%3A00Z&until=2023-12-18T15%3A59%3A59Z)均实取主支网页 HTTP 200，`hasNextPage:false`；裁窗分别 2/13。另查 Qwen / Qwen-VL、DeepSeek-LLM / DeepSeek-Coder、ERNIE develop，精确窗口页面均显示无提交；不视为机构技术发布零。

- [ChatGLM3 #615](https://github.com/zai-org/ChatGLM3/pull/615#event-11272983872) 08:13:23Z 实际合入；[精确 patch](https://github.com/zai-org/ChatGLM3/commit/dc6b8ceb6.patch)显示 chat/CI/tool 路由读取同一 `st.session_state.chat_history` 键，retry 时的输入与清理分支调整。拟校准局部会话状态兼容：共享键可跨应用模式保留内容，也改变重置边界；需核具体消费条件及是否另有 mode-reset，不能由共享键直接推出跨用户泄露、数据删除保证或已跑成功。只做良性静态状态合同，不触发实际工具调用。与后日 #617/#620 多卡加载不同事件，不重计模型家族的论文。
- [CogVLM 2495e5c](https://github.com/zai-org/CogVLM/commit/2495e5c59.patch)有固定显存读数式 selector 改随机、路径配置变化的 feature 对象；但 [本日右侧已证 #210 合入树](https://github.com/zai-org/CogVLM/pull/210#event-11277809793) 14:47:16Z 的 [精确 client](https://raw.githubusercontent.com/zai-org/CogVLM/330149096e640da4576d79f54fa926a81b195f2c/composite_demo/client.py)仍调用 `select_best_gpu`。不能只用日切可见的中间对象授「改变正式副本调度」，缺该分支公开事件和实际可采用版本。[#209](https://github.com/zai-org/CogVLM/pull/209#event-11274837461) 10:36:02Z 的随后合入只接图像缺失时示例输入行为；不作新模型或 benchmark。HF 的独立 RoPE 变更定窗缺口仍见前段，不用此页替代。
