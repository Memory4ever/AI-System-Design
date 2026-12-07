# Daily Research — 2025-12-20

**规范：** V3
**窗口：** 2025-12-19T09:00:00+08:00 ～ 2025-12-20T09:00:00+08:00
**窗口说明：** 用户授权2025已有Daily遗漏补查，保留原小时窗口及旧候选日期/评分，新增仅前一完整北京时间自然日。
**补充窗口：** 2025-12-19 ～ 2025-12-19
**冻结候选日期：** [补查前原报告](../_sources/daily-20251220/baseline-before-supplement-20261015.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T18:51:38+08:00
**历史检查时间：** 2026-10-15T18:12:42+08:00（仅原报告）

## 1. 结论

本轮保留原小时窗口、四条原候选行和完整原证据段，只补北京时间 2025-12-19 自然日。当前归并 **194 个唯一家族：原有 4 个，新增 190 个**。新增中 136 项写入 Books 并经同一独立复核者逐处检查了实际磁盘稿，30 项的采用结论已有具体正文覆盖，24 项中心命题存在反证或必要证据不全，只在本报告隔离，不作正面采用。原四项按各自实际历史处置复用，不靠新写入凑数。

本日的三个主要判断是：（1）条件路径可各自成立，混合后的生成场仍须验权重导数；同高斯平滑特例也不能代签最优运输。（2）更低代理成本不是全链节省：最粗注意力池仍计全比较，图像码流瓶颈可能在解码，来源图和生成帧之间还要分别核观察、标注与真实留出。（3）证据口必须和结论口一致：汇池解释相同不证同一因果，静态定位不证实际执行，外部事件评分必须绑定作答时的信息与结果时刻。

采用窗前公告日程与同身份、同版本 DataCite 登记字段的有限组合，只证明 arXiv 公告落窗。两个池的 195 个落窗身份经版本、早稿与平台限制分责后，190 个进入新增表；主题和标题样本、末页和来源限制分别见下文。原有其它月份、2025 年固定队列计数不由本报告推断。真实[本轮启动原档](../_sources/daily-20251220/baseline-before-supplement-20261114.md) SHA256 `381d0205898a5567172ee20ba4390adbfbad41a7853c6f204b75fdddf2181bb1`；[作者记录](../_sources/daily-20251220/REPAIR_20261114.md)和[同一复核者记录](../_sources/daily-20251220/REPAIR_REVIEW_20261114.md)保留分批证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 本日旧Research9/LoadMore有界失败；旧reader实际RSS200/1243及Dec18 00/11/12GMT→Dec22邻接按精确字段复用，不从旧小时窗0直接推新日0，不重试RSS | 受阻 | Research历史/全渠道与个体原公开范围未恢复，不证明Dec19零事件；原有限失败终态保留 |
| SRC-ANTHROPIC | Alignment原Dec19 Bloom/AO→Dec16AF段；两原作者页本次实际Dec19 date-only，旧必要core/评价/限制与本次受影响读取复用；两项Source/PRE/实际POST已通过 | 受阻 | 两Blog日期已解决，不再缺offset；通用Research历史目录仍有限受阻，不影响已证两事件 |
| SRC-GOOGLE-AI | 本日原DeepMind/blog/page/4/24条Feb→Nov、Research2025 Dec18→15→12邻接；Scope2冻结；T5Gemma2原Dec18 18:30UTC=Dec19 02:30BJT为同一已审release/6分/Ch18真实整合，Newton12精确去重；Genesis Dec19 03BJT按科学应用关闭 | 受阻 | 不沿旧小时窗排除早段或重列T5；Publications历史首公开未恢复，当前Scope PDF非不可变2025快照，无两旧链待办 |
| SRC-META-AI | 本日原global_search?page3混合24条中Dec18四水印具体题摘；Post-Hoc与16904v1同身份去重；Dec15/17lidar应用关闭 | 受阻 | 未恢复具名Dec19新公开/修订证据，旧水印first-public限制按原身份保留，不搬日或宣零 |
| SRC-QWEN | 本日实际page_config60＋article/retrieval40，Dec9→Dec19 Layered→Dec23元数据；具名原repo Dec19 release与必要2512.15603v1已读，Blog为0行CSR壳；Qwen3自然日route空无Next | 已检查 | 本窗已恢复一release，非论文首公开/全站历史完备或后加实现倒签；不读后日body |
| SRC-DEEPSEEK | 本日原updates2026Sep/Apr→Dec1→2024May有限邻接；本次两日元数据缓冲按新自然日筛V3 route空/无Next | 已检查 | 仅约定切片，不全网保证 |
| SRC-MOONSHOT | 本日原Blog26 Nov7/6→2024及changelog Nov6→Oct27→Sep5；本次KimiK2 route空无Next | 已检查 | 不以repo空响应证明全网零事件 |
| SRC-TENCENT-HUNYUAN | 本日原publicList11仅2026；本次七repo有界自然日差额，Video1.5三有效patch复用；WorldPlay8个Dec19 committer线索中凌晨四项精确属于已读a8六patch，不重代码/加家族 | 受阻 | 2025目录/相关artifact公开资格仍未知；committer及pushedDate=null不补公开日，无普通patch待重读 |
| SRC-ZAI | 本日原Research page2共18项无More，Dec21GLM4.7→Dec10/9/8/7邻接；未读后日正文 | 已检查 | 目录不证明论文个体first-public |
| SRC-BYTEDANCE-SEED | 本日原Blog type2/year2025/page0 15/49/next20，Dec24→18→16→2；papers type1 18/94/next20，pinned后Oct21→Jun25非严格序 | 受阻 | 论文历史缺段、Seed1.8原card消失/日编码不授新事件；不由pinned目录宣零 |
| SRC-BAIDU-ERNIE | 本日原Blog page1十项Dec23→9→Nov21，next2/2更旧，已越目标段 | 已检查 | 有限目录切片非全网零事件 |
| SRC-XIAOMI-MIMO | 本日原Dec16官方家族非新公开；本次V2Flash自然日commit route空无Next；不按周级扫描SGLang | 已检查 | 仅约定切片，不挪旧事件 |
| SRC-MINIMAX | 本日旧模型Blog12条Dec23→Oct27；另本次独立Agent TechBlog全部66行/llms索引54行，三项2026、无可见分页，不读后日正文 | 受阻 | Agent2025历史列表/具名Dec19事件仍缺，不证明入口当时不存在或历史零事件 |
| SRC-ARXIV | 按 BJT 补窗查 `arxiv.content` 登记线索：语言/基础模型/Agent（100+74）、推理/编译/量化/系统（54）、多模态/生成/World/VLA（61）、训练/优化（98），均实到末页无 Next；[原分页导航](../_sources/daily-20251220/DISCOVERY_INDEX_20261114.json)跨组243去重身份，对旧201多130条。再用 官方 CL 2页、LG 4页、CV 4页、DC 1页、AI 4页（共15页；各组实际读至分页末尾）的[相关标题摘引](../_sources/daily-20251220/TITLE_INDEX_20261114.json)查漏，仅15722–16924段557行/412唯一标题；差额中63篇实际补完整题摘。R7/R9/R15：LoPA/PKUS/CALM在语言首/系统页、MOBIMEM在语言二/学习页，SFTok/Flow Matching 在多模态页。不是逐类 Methods 队列 | 受阻 | 有界主题、同义词、分页、正控与相关标题补检均已处理；[旧154](../_sources/daily-20251220/DATE_BOUNDS_20261114.json)＝98整界Dec19/39整界Dec22/17跨日，[新123](../_sources/daily-20251220/EXTRA_DATE_BOUNDS_20261114.json)＝97整界Dec19/26跨日。仍有具体原件或公开日无法恢复，见 §5；不以提交、月份、周末、空响应或登记单字段作日期/零事件证明，不用 catchup |
| SRC-OPENREVIEW | 仅具名恢复同一 Jailbreak-Zero 家族的 [ResponsibleFM forum](https://openreview.net/forum?id=PvwP4seyQb) 和 [后到 ACL forum](https://openreview.net/forum?id=CLA39Y548W)，两精确原页和各一次公开 notes 均在实际验证处停止，不算两件新材料；PMLR GraFT 所带 `p411a7WHox` 只是指针 | 受阻 | 未取得可签确切首公开的完整 forum/notes，不绕过和不扩查会场；可由同身份可验证官方公告、当时的公开正文或具名版本历史重开 |
| 表外：[PMLR GraFT](https://proceedings.mlr.press/v267/english25a.html) | R66 只核具名记录：同题四作者、官方 issued 2025-10-06 与论文链接支持窗前同核心 | 已检查 | 未见新差额，不重列 Dec19，不扫整会 |
| 表外：[ACL ClarityEthic](https://aclanthology.org/2025.ijcnlp-long.11/) | R51 只读取同题原页，只有年份月份 | 受阻 | 尚缺同正文日证；不以会期代正文 |
| 表外：[IEEE](https://ieeexplore.ieee.org/document/11405274/) | R45/R66/R67/R70 仅核 LLMCache、[TOGGLE](https://ieeexplore.ieee.org/document/11240962/) 和 [FutureG O-RAN](https://ieeexplore.ieee.org/document/11366352) 的精确 DOI/作者 cue 与登记或出版社字段；原入口验证停止 | 受阻 | 未恢复与精确版本绑定的正文公开资格或实质差额，不重试平台限制 |
| 表外：[ACM](https://dl.acm.org/doi/10.1145/3779212.3790183) | R51/R54/R66 只核 LOOPRAG 原发文指针和 InsideOut 等具名发表身份；LOOPRAG 精确页 403 即止 | 受阻 | 后到正式发表只作分责，未恢复所需首公开日，不倒签或绕行 |

本轮实际入口、参数、停止位置及七仓库精确去重见[来源差额](../_sources/daily-20251220/SUP_SOURCES_20261015.md)和[SOURCE_STOPS](../_sources/daily-20251220/SOURCE_STOPS.md)；[同日独立来源复核](../_sources/daily-20251220/REPAIR_REVIEW_20261114.md) R7/R9/R15/R129/R130 记录分页、正控和入池映射。未发现其他需要扫描的新轮次或协议；既有 MiMo 的 SGLang 必要证据仍在 MiMo 身份内，不作为周级扫源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemma Scope 2 release](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/) | 2025-12-19T20:00:00+08:00 | 单层重建不等跨层解释；skip/weakcausal跨层工具改变归因对象及验证条件；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，SAE sensor后两段；root写入、Feynman局部POST |
| [Bloom: an open source tool for automated behavioral evaluations](https://alignment.anthropic.com/2025/bloom-auto-evals/) | 2025-12-19 | 按行为/seed/config生成新场景，配置复现不等固定prompt人口；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，generator完整filter段后/Favia前；Newton8/root2实际接纳释放 |
| [Activation Oracles](https://alignment.anthropic.com/2025/activation-oracles/) | 2025-12-19 | activation问答型sensor的target层/注入位置与未见fine-tune审计接口分责；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Scope2完整两段后/方向干预前；Newton9/root2实际接纳释放 |
| [Qwen-Image-Layered release](https://github.com/QwenLM/Qwen-Image-Layered) | 2025-12-19 | sharedRGBA/clean图条件与可变输出层分工，分层存储不等分解或合成正确；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，LaDe完整第二段后/density前；Newton11/root4实际接纳释放 |
| [LoPA](https://arxiv.org/abs/2512.16229v1) | 2025-12-19 | 填充顺序的lookahead搜索与分支执行改变TPF/设备总预算取舍；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，SOAR后/信息增益前两段；sole R13 actualPOST通过 |
| [PKUS](https://arxiv.org/abs/2512.16238v1) | 2025-12-19 | 将provider adapter与GPU backbone拆到attested TEE/非可信执行域；2+2+2=6 | 争议 | 暂缓：sole R8实核返回线性delta的中心保密/撤回依赖未闭，不作正面安全采用或以NC替代 |
| [Learning to Wait](https://arxiv.org/abs/2512.16262v1) | 2025-12-19 | 异步动作后由历史反馈预测sleep，重估poll与延迟/上下文成本；2+1+2=5 | 争议 | 暂缓：sole R16接受中心ICL归因未闭；重开限同harness固定/backoff/history-shuffle与推理延迟对齐，不以异步覆盖替代 |
| [CALM](https://arxiv.org/abs/2512.16282v1) | 2025-12-19 | CKA逐层选择PTQ算法而非只分bit，增加算法/校准身份；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，PTQ-QAT首段后/SASQ前；sole R13 actualPOST通过 |
| [IBKE](https://arxiv.org/abs/2512.16227v1) | 2025-12-19 | 编辑梯度的latent压缩与token缩放共同约束泛化/局部性；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，获得/保留段原marker后、模块编辑前；sole R19 actualPOST |
| [GFLAN](https://arxiv.org/abs/2512.16275v1) | 2025-12-19 | 静态约束/动态状态分encoder后融合，对比混合条件的干扰边界；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，完整AMBER后/选择性迁移前；sole R19 actualPOST |
| [PoseMoE](https://arxiv.org/abs/2512.16494v1) | 2025-12-19 | 不同可靠性的2D/depth先专家分工后交互，改变融合时机选择；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，GFLAN后/选择性迁移前；sole R19 actualPOST |
| [PDE-Agent](https://arxiv.org/abs/2512.16214v1) | 2025-12-19 | 仅runtime object pool/工具参数分离与stepwise局部检验的执行粒度；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)完整program/持久handles及typed payload作用域论证，Ch81局部→全局修复作控制交接；sole R19接受，不采科学效果 |
| [DualGuard](https://arxiv.org/abs/2512.16182v1) | 2025-12-19 | 双watermark以语义控制区分改写与spoof，检测/trace分责；2+1+2=5 | 争议 | 暂缓：负面sentiment训练/攻击筛选不自证恶意性，须独立相符恶意标签与攻击成功验证；sole R18/R23 |
| [GranularFacts](https://arxiv.org/abs/2512.16189v1) | 2025-12-19 | 原子命题近邻配对与数值/逻辑规则裁决分权；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，deterministic gates完整权限/trace段后；sole R26 actualPOST |
| [VALOR](https://arxiv.org/abs/2512.16201v1) | 2025-12-19 | text/clinical后引入image-conditioned frozen-expert reward，奖励来源/阶段分责；2+1+2=5 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，PeRL-VL后/ZoomZero前；sole R34 actualPOST。仅奖励来源/阶段，不采未闭projector/精确recipe/视觉因果/临床效果 |
| [SPRITE](https://arxiv.org/abs/2512.16237v1) | 2025-12-19 | 自然问题反向编译metadata查询程序，标签计算与语言生成分权；2+1+2=5 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，完整程序视频监督/17693 marker后；sole R26 actualPOST |
| [CFC](https://arxiv.org/abs/2512.16244v1) | 2025-12-19 | LLM提出语义OOD类名，经图去噪/mixup再细化分类；2+1+2=5 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，图exposure/21198原marker后、规则corpus前；sole R34 actualPOST，仅粗Unknown到细标签的生产，不授transductive伪标签真实开放taxonomy |
| [AlignMerge](https://arxiv.org/abs/2512.16245v1) | 2025-12-19 | Fisher敏感子空间/soft-budget约束merge，几何与行为验收分离；2+2+2=6 | 争议 | 暂缓：HH偏好pair到prompt安全二元标签映射未闭，重开限标签制备/过滤去重与独立相符验证；sole R17/R23 |
| [Sigma-MoE-Tiny](https://arxiv.org/abs/2512.16248v1) | 2025-12-19 | 概率均衡-v离散count失配，较密→Top1的阶段训练时钟；2+1+2=5 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)，路由训练入口后/combine梯度前；sole R26 actualPOST |
| [AMusE / RAFT](https://arxiv.org/abs/2512.16250v1) | 2025-12-19 | 多speaker时空grounding/self-eval reward与选择性跨模态更新；2+2+2=6 | 争议 | 暂缓：train/eval隔离、真实reward来源/更新路径未闭；重开限具名split与路径澄清，保AVSA反退；sole R17/R21/R23 |
| [Analytic Hints](https://arxiv.org/abs/2512.16272v1) | 2025-12-19 | checker提示改变错误发现并集及native问题再现；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，16189后/matcher前；sole R39 actualPOST |
| [TSLT](https://arxiv.org/abs/2512.16273v1) | 2025-12-19 | 截断draft支持降低传输并改变接受/残差边界；2+2+2=6 | 争议 | 暂缓：打印采样/接受/残差不符同law，R30中心H，不自行修正为lossless实现 |
| [QuadSentinel](https://arxiv.org/abs/2512.16279v1) | 2025-12-19 | policy编译/predicate store与tool must-check的判定权限；2+2+2=6 | 争议 | 暂缓：LLM verifier/翻译与状态标签不等独立machine proof；R30中心H |
| [Romance Baiting](https://arxiv.org/abs/2512.16280v1) | 2025-12-19 | 逐message筛查不能替整段互动及人的结果；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，完整操纵两段后/DeepResearch前；R39 actualPOST，仅计数单位/误报分母 |
| [UralicTranslate](https://arxiv.org/abs/2512.16287v1) | 2025-12-19 | refusal与译文质量/响应人口分开；2+1+2=5 | 争议 | 暂缓：100attempt与表内85/分母/拒答比例不齐；R30中心H |
| [ICPMIA](https://arxiv.org/abs/2512.16292v1) | 2025-12-19 | context probe的logprob差与访问/候选选择支持；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，membership主链后/multi-prefix前；R39 actualPOST，不授个人证明/破DP |
| [SRMU](https://arxiv.org/abs/2512.16297v1) | 2025-12-19 | signed activation重要性/方向更新改变删除保留取舍；2+2+2=6 | 争议 | 暂缓：activation域/构图时钟与真实计算定义未闭；R30中心recipe H |
| [ForenAgent](https://arxiv.org/abs/2512.16300v1) | 2025-12-19 | process reward检查crop到后继工具的消费连边；2+1+2=5 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，ZoomZero后/层级reward前；R39 actualPOST，仅结构接口，不授完整Rlogic/法证真值 |
| [ManiLongShot](https://arxiv.org/abs/2512.16302v1) | 2025-12-19 | 接触事件primitive与示范区域对应替连续轨迹转移；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，03895关键帧后/ESPADA前；R48 actualPOST，不授连续控制/物理安全 |
| [CogSR](https://arxiv.org/abs/2512.16304v1) | 2025-12-19 | 语义anchor与声学prior条件化latent flow修复；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，07226 source-prior后/GPGD前；R48 actualPOST，不授丢失音频真值 |
| [Prompt Injection Defenses](https://arxiv.org/abs/2512.16307v1) | 2025-12-19 | seed防御精炼与选择/真实攻击误报分验；2+1+2=5 | 争议 | 暂缓：设置/独立持出/指标方向未闭；R36/R37中心H |
| [TOP-R](https://arxiv.org/abs/2512.16310v1) | 2025-12-19 | 组合工具信息/paired benign-leak释放边界；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，MultiPriv/公开信息组合及2601.08235完整paired授权-效用论证；R44，不采H-score/因果保证 |
| [Cost-Aware PoQ](https://arxiv.org/abs/2512.16317v1) | 2025-12-19 | evaluator质量共识与归一延迟奖励的冲突；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，完整panel后/词频前；R48 actualPOST，不授密码学/抗合谋 |
| [HubText](https://arxiv.org/abs/2512.16323v1) | 2025-12-19 | 单constant无意义文本高COMET反驳相关性即抗优化；3+1+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，proxy倾斜、2602.16449 hub及2604.27674无关constant文本负控完整论证；R44 |
| [Edge-Server VLM](https://arxiv.org/abs/2512.16349v1) | 2025-12-19 | entropy触发attention RoI重传与两轮总费用；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，完整DeltaV后/AGFT前；R48 actualPOST，不把代理信心/数据量当真实SLO |
| [Anchored Video / FVG](https://arxiv.org/abs/2512.16371v1) | 2025-12-19 | 前端首帧生成与后段运动去噪的状态/总费分解；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，04675 pyramid后/InfiniteDiffusion前；R48 actualPOST，不采3.3x为全程速度 |
| [HearingTranslate](https://arxiv.org/abs/2512.16378v1) | 2025-12-19 | QE与专名/术语/输出语言的正交失败；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，03295后/TTS-PRISM前；R59 actualPOST |
| [NIKA](https://arxiv.org/abs/2512.16381v1) | 2025-12-19 | 工具调用时的网络快照与检测/定位/根因标签分责；2+1+2=5 | 深入完成 | 整合：`PLATFORM-MONITORING` [Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md)，incident维护段后/Thread-State前；R59 actualPOST |
| [Kascade](https://arxiv.org/abs/2512.16391v1) | 2025-12-19 | 少数anchor head服务多target head的索引/费用；2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，2602.04541后/Full-Shared前；R59 actualPOST |
| [ASR Adaptation](https://arxiv.org/abs/2512.16401v1) | 2025-12-19 | history/source双支持改变窄域适配与遗忘取舍；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，完整source-objective/replay时钟、SALAD两参照与CAMR身份论证；R56 |
| [BrepLLM](https://arxiv.org/abs/2512.16413v1) | 2025-12-19 | 原生face/edge拓扑经graph/query压到语言输入；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，06194后/ReCAD前；R59 actualPOST |
| [SemMark](https://arxiv.org/abs/2512.16439v1) | 2025-12-19 | 输入语义区域控制返回embedding残差，native-null与标记分责；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，encoder水印/纠缠两段后；R64 actualPOST |
| [E-SDS](https://arxiv.org/abs/2512.16446v1) | 2025-12-19 | 地形统计生产reward与环境/sensor对照身份；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，RE-GoT后/反思SFT前；R64 actualPOST |
| [SNOW](https://arxiv.org/abs/2512.16461v1) | 2025-12-19 | 跨帧实例关联→层级时间图→局部窗口消费；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，FOUND-IT后/短video memory前；R64 actualPOST |
| [cuPilot](https://arxiv.org/abs/2512.16465v1) | 2025-12-19 | 策略/代码配对演化与profile经验复用；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，KernelFoundry两段、持久优化KB与profile完整回路；R60 |
| [CPU-GPU MoE](https://arxiv.org/abs/2512.16473v1) | 2025-12-19 | cache层覆盖/ways与冷expert CPU执行/预取取舍；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)，03495 CPU-vGPU与MoEpic预算完整论证；R60，Ch49测量交接 |
| [MIG Scheduling](https://arxiv.org/abs/2512.16099v1) | 2025-12-19 | 合法profile重排/offload与同PCIe竞争；2+2+2=6 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md)，18906后/MPS数值资格前；R57 actualPOST |
| [SALVE](https://arxiv.org/abs/2512.15938v1) | 2025-12-19 | SAE decoder列选通道后只缩放最终head；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，12166读写审计后/稀疏连接前；R57 actualPOST |
| [PrivacyBlur](https://arxiv.org/abs/2512.16086v1) | 2025-12-19 | whitebox逆恢复与标注人口判别的权限不同；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，完整ReasonBreak后/PrivWeb前；R57 actualPOST |
| [PixelSeal](https://arxiv.org/abs/2512.16874v1) | 2025-12-19 | 部署变换模拟/分期训练与感知-鲁棒取舍；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，精确family后处理水印完整段、SyncSeal及MOLM校准边界；R55 |
| [DVIA](https://arxiv.org/abs/2512.16126v1) | 2025-12-19 | 原/删后confidence双view的新增成员信息资格；2+2+2=6 | 争议 | 暂缓：R33/R55中心iff被条件增益反例否定；一般联合transcript覆盖不消争议 |
| [Computational Self-Prediction](https://arxiv.org/abs/2512.16707v1) | 2025-12-19 | 自预测horizon的可计算/可证明边界；2+1+3=6 | 争议 | 暂缓：R29理论H，Lyapunov与Gödel类比不构成完整归约/所有predictor界；日期增量R37 |
| [SLHF](https://arxiv.org/abs/2512.16626v1) | 2025-12-19 | Leader承诺后Follower条件响应的偏好目标/梯度；2+2+2=6 | 争议 | 暂缓：R52 rawratio-vlogratio、Follower条件KL/符号及shared更新未闭，不自行修recipe |
| [PCML](https://arxiv.org/abs/2512.16733v1) | 2025-12-19 | MCTS探测/符号概率capability的保证资格；2+1+3=6 | 争议 | 暂缓：R62 sound-vcomplete/额外support反例及support分区不保概率，非后版MCQS |
| [NRGPT](https://arxiv.org/abs/2512.16762v1) | 2025-12-19 | energy参数化递归forward的离散稳定性条件；2+1+3=6 | 争议 | 暂缓：R63连续导数不授有限步下降/状态收敛，保独立参数化事实与有限反侧 |
| [TTP](https://arxiv.org/abs/2512.16523v1) | 2025-12-19 | 按输入变化检测选择旁路或单步视觉 padding 适配，模型权重只读；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，TTT 章节前；R75 actualPOST |
| [Energy Scaling](https://arxiv.org/abs/2512.16531v1) | 2025-12-19 | 输入尺寸与内部处理网格、常驻与冷加载的资源曲线分开；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，分辨率与下游容量合同段；R76 actualPOST |
| [Memory Bias](https://arxiv.org/abs/2512.16532v1) | 2025-12-19 | 同一偏置历史经 profile、query、候选和重排多个阶段影响曝光；2+2+2=6 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)，派生偏好与 GazeArchive 之间；R75 actualPOST |
| [Code Obfuscation](https://arxiv.org/abs/2512.16538v1) | 2025-12-19 | 同一审计目标的配对形式变换，区分命中目标与报出任意问题；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，SecJS/ArenaJS 与 web testing 之间；R75 actualPOST |
| [NeedleWeb](https://arxiv.org/abs/2512.16553v1) | 2025-12-19 | 三项同页线索允许有效替代 URL，分解网页获取与最终匹配；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Deep Research 证据分层之后；R76 actualPOST |
| [N3D](https://arxiv.org/abs/2512.16561v1) | 2025-12-19 | 用估计深度/相机/掩码生成三维监督，再分阶段学习定位和回答；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，VisReason 后、几何 head 前；R76 actualPOST |
| [KL-Regularized PPO](https://arxiv.org/abs/2512.16565v1) | 2025-12-19 | 有限 tabular 问题中 KL 方向改变目标几何及所需精确 advantage；2+1+3=6 | 深入完成 | 整合：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md)，Reference KL 与 KL game 之间；R84 actualPOST |
| [CausalTune](https://arxiv.org/abs/2512.16567v1) | 2025-12-19 | 冻结视觉权重下，在 DCT 软频带上学习残差再回空间特征；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，FFT 条件段与下游探针之间；R76 actualPOST |
| [SkiLa](https://arxiv.org/abs/2512.16584v1) | 2025-12-19 | 冻结素描 teacher 训练交错的连续视觉推理状态，部署移除 teacher；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，ILVR、CrystaL、SCOLAR 的训练及消费接口；R77 |
| [MuonMVR](https://arxiv.org/abs/2512.16598v1) | 2025-12-19 | 同样本双点方差修正的两种时序与块间耦合条件分开；2+1+3=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，LiMuon 与分组方差之间；R84 actualPOST |
| [Refusal Signal](https://arxiv.org/abs/2512.16602v1) | 2025-12-19 | 用有限回答的拒答标签与 likelihood 形成连续监督来拟合内部方向；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，行为标签与 logits 路径之间；R84 actualPOST |
| [PrefixProbing](https://arxiv.org/abs/2512.16650v1) | 2025-12-19 | 用原模型的条件回答似然提供额外防御读口，缓存固定部分而不是整个检测成本；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；R91 actualPOST |
| [VERM](https://arxiv.org/abs/2512.16724v1) | 2025-12-19 | 把任务级虚拟相机提案和粗细动作读出分成两个时钟，不增加真实观测；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R91 actualPOST |
| [GenEval2](https://arxiv.org/abs/2512.16853v1) | 2025-12-19 | 生成器换版后重新核人标偏差，拆分原子读数和最终图文匹配；3+1+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R91 actualPOST |
| [NEPA](https://arxiv.org/abs/2512.16922v1) | 2025-12-19 | 以目标分支停止梯度的下一 patch embedding 预测替代像素重建；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R91 actualPOST |
| [StageVAR](https://arxiv.org/abs/2512.16483v1) | 2025-12-19 | 保较完整早期尺度，在晚段单独控制当前载荷压缩和前尺度缓存复用；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R91 actualPOST |
| [JustRL](https://arxiv.org/abs/2512.16649v1) | 2025-12-19 | 在两份蒸馏 reasoner 上，单阶段只用终点正确性仍可改善，额外辅助条件未稳定占优；3+1+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 对辅助目标的验收与 outcome-only 回退；R86 |
| [XTC](https://arxiv.org/abs/2512.16512v1) | 2025-12-19 | 复用调度和编译调用接口，而把后端支持与真实性能交给各自的验收；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 调度意图、lowering、后端测量；R86 |
| [MEPIC](https://arxiv.org/abs/2512.16822v1) | 2025-12-19 | 同池对齐文档块和请求缓存，首块私有重算，后续页按引用资格共享；2+2+2=6 | 深入完成 | 整合：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md)；R92 actualPOST |
| [REGLUE](https://arxiv.org/abs/2512.16636v1) | 2025-12-19 | 并行生成原 VAE latent 与全局、局部语义，分别预测速度；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R95 actualPOST |
| [DataFlow](https://arxiv.org/abs/2512.16676v1) | 2025-12-19 | 静态编译解析共享表读写键，算子先复用、缺失时再合成与样本执行；2+2+2=6 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)；R95 actualPOST |
| [MultiAgentGeometry](https://arxiv.org/abs/2512.16698v1) | 2025-12-19 | 视觉解释到文字关系再解题，暴露更换感知提供方与真实分工效应的混杂；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)；R93 具体已有覆盖 |
| [Plausibility](https://arxiv.org/abs/2512.16750v1) | 2025-12-19 | 专家评分中把理由、流畅与独立正确性混淆，给判分构念和人审成本的直接反例；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R93 具体已有覆盖 |
| [CitySeeker](https://arxiv.org/abs/2512.16755v1) | 2025-12-19 | 把目标距离、方向 oracle、轨迹及跨轮图作为不同信息权限分开验；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R95 actualPOST |
| [GinSign](https://arxiv.org/abs/2512.16770v1) | 2025-12-19 | 把逻辑表达构造与外部固定类型签名下的逐参数实体绑定分开；2+2+2=6 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)；R95 actualPOST |
| [KlingOmni](https://arxiv.org/abs/2512.16776v1) | 2025-12-19 | 超分去噪的条件侧不回读带噪目标时才具跨步缓存资格；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R95 actualPOST |
| [JARVIS](https://arxiv.org/abs/2512.15885v1) | 2025-12-19 | 先通过冻结语言主干把视觉预测梯度传给投影，移除目标支路后才解冻适配；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R95 actualPOST |
| [VET](https://arxiv.org/abs/2512.15892v1) | 2025-12-19 | 把声明的 Agent 配置、多组件出处与提交的有界轨迹一致性分开认证；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；R95 actualPOST |
| [TabReX](https://arxiv.org/abs/2512.15907v1) | 2025-12-19 | 原文到表的转换按表、行列与单元分别核遗漏、额外与部分不符；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R95 actualPOST |
| [SA-RAG](https://arxiv.org/abs/2512.15922v1) | 2025-12-19 | 按查询相关边在局部图传播后回读原文，分别验图支持与真实相关性；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)；R93 具体已有覆盖 |
| [Unified Diffusions](https://arxiv.org/abs/2512.15923v1) | 2025-12-19 | 逐位置 likelihood 归一为跨过程可读统计量，区分边际与路径；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R98 actualPOST |
| [DSO](https://arxiv.org/abs/2512.15926v1) | 2025-12-19 | 比较职业内偏好差与正常能力、拒答，理论约束不冒实际训练；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R98 actualPOST |
| [CityNav](https://arxiv.org/abs/2512.15933v1) | 2025-12-19 | 位置估计可有不同于动作的刷新频率，摘要与真实动作记录分开；2+1+2=5 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)；R98 actualPOST |
| [IC-SSL](https://arxiv.org/abs/2512.15934v1) | 2025-12-19 | 同一 episode 的无标签点参与图表示，少量标签供本轮分类读口；2+1+3=6 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)；R98 actualPOST |
| [R4](https://arxiv.org/abs/2512.15940v1) | 2025-12-19 | 时空、语义检索共用可回读对象记录，相似度只提合并候选；2+2+2=6 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)；R98 actualPOST |
| [AIE4ML](https://arxiv.org/abs/2512.15946v1) | 2025-12-19 | 编译时分别绑定可常驻权重的计算数据流与 memory tile 层间行为；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；R98 actualPOST |
| [InsideOut](https://arxiv.org/abs/2512.16790v1) | 2025-12-19 | 成对注释及隐态干预区分概念读数与代码任务影响；2+1+3=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R97 具体已有覆盖 |
| [CAFFE](https://arxiv.org/abs/2512.16816v1) | 2025-12-19 | 配对测试意图、保义变体与阈值的对应关系决定偏差反例资格；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R97 具体已有覆盖 |
| [PhysBrain](https://arxiv.org/abs/2512.16793v1) | 2025-12-19 | 七类第一人称观察标签经时序/可见质检，再单独核各动作头消费；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R100 actualPOST |
| [ConflictRAG](https://arxiv.org/abs/2512.16795v1) | 2025-12-19 | 把文件 verdict、总体冲突及引用答案拆成训练与验收产物；2+2+2=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)；R100 actualPOST |
| [GeoPredict](https://arxiv.org/abs/2512.16811v1) | 2025-12-19 | 用预测轨迹落点定位特权深度监督，线上只读轨迹与空间查询；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R100 actualPOST |
| [Tiny Recursive Control](https://arxiv.org/abs/2512.16824v1) | 2025-12-19 | 以共享参数驻留和快慢状态更新换取可变重复算力；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R100 actualPOST |
| [Prosody MI](https://arxiv.org/abs/2512.16832v1) | 2025-12-19 | 两个通道各自的信息下界相减不构成额外声学信息的下界；2+1+3=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R100 actualPOST |
| [Layer-Wise Attention](https://arxiv.org/abs/2512.16841v1) | 2025-12-19 | 保整图输入，仅对视觉 keys 施加可随层改变范围的软先验；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R100 actualPOST |
| [LaMer](https://arxiv.org/abs/2512.16848v1) | 2025-12-19 | 让可复位实验的后续实际任务回报参与反思训练；2+2+2=6 | 深入完成 | 整合：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md)；R100 actualPOST |
| [Ridge Functions](https://arxiv.org/abs/2512.15987v1) | 2025-12-19 | 区分有限误差的函数一致近似和待恢复方向的可辨识性；2+1+3=6 | 深入完成 | 整合：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4](../../../../books/part-01-worldview/04-why-models-learn.md)；R100 actualPOST |
| [Time-Frequency Ridge](https://arxiv.org/abs/2512.15992v1) | 2025-12-19 | 有界域上窗口及时频结构约束决定有条件的 ridge 近似率；2+1+3=6 | 深入完成 | 整合：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4](../../../../books/part-01-worldview/04-why-models-learn.md)；R100 actualPOST |
| [SNAC-Pack](https://arxiv.org/abs/2512.15998v1) | 2025-12-19 | 用 HLS 反序区分资源代理、cycles、纳秒估计和启动间隔；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；R100 actualPOST |
| [DVS/APS](https://arxiv.org/abs/2512.16178v1) | 2025-12-19 | 同步事件/亮度输入必须分验亮暗双向迁移，不用单向效果签不变性；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R100 actualPOST |
| [Rank-Based Zeroth-Order Optimization](https://arxiv.org/abs/2512.16200v1) | 2025-12-19 | 判断双端排序方向能否给纯秩优化的完整查询保证；2+1+3=6 | 争议 | 暂缓：R100，纯秩步长和非凸全局目标证明未闭 |
| [ARMFlow](https://arxiv.org/abs/2512.16234v1) | 2025-12-19 | 训练可同时读取两角色的生成历史；线上因果读口不得读未到的对方动作；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R105 actualPOST |
| [TextEditBench](https://arxiv.org/abs/2512.16270v1) | 2025-12-19 | 编辑区域外的保真参照和文字指令／语境成立须分验；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R105 actualPOST |
| [OS-Oracle](https://arxiv.org/abs/2512.16295v1) | 2025-12-19 | 独立前置 critic 预测拟议 UI 动作是否有助推进，不授动作许可；2+2+2=6 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)；R105 actualPOST |
| [EverybodyDance](https://arxiv.org/abs/2512.16360v1) | 2025-12-19 | 目标区域与外观参考在训练时配对，身份监督不沿用固定槽位；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R110 actualPOST |
| [BoxQTE](https://arxiv.org/abs/2512.16386v1) | 2025-12-19 | 单反例和指定输入域/测度下的不一致比例界不是同一项证据；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R110 actualPOST |
| [Self-Referential GHN](https://arxiv.org/abs/2512.16406v1) | 2025-12-19 | 模型产后代扰动尺度，但计算图、初始噪声基和外置选择分离；2+1+3=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)；R110 actualPOST |
| [SC2BA](https://arxiv.org/abs/2512.16444v1) | 2025-12-19 | 固定、混合及共同训练对手对比较的时钟和支持不同；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)；R107 具体核验 |
| [KT](https://arxiv.org/abs/2512.16866v1) | 2025-12-19 | 跨任务代理标签只有在自然输入配对与未来独立验证成立时才有部署资格；2+1+2=5 | 争议 | 暂缓：R107，自然配对与独立未来监测不成立 |
| [PolaRiS](https://arxiv.org/abs/2512.16881v1) | 2025-12-19 | 真实与仿真场景成对评价，混训与比较版本另列；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R110 actualPOST |
| [AdaSearch](https://arxiv.org/abs/2512.16883v1) | 2025-12-19 | 双权限学求解，再用固定策略的无检索可答率训练独立路由；2+2+2=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)；R110 actualPOST |
| [LinkedOut](https://arxiv.org/abs/2512.16891v1) | 2025-12-19 | 逐层非语言特征供下游的自适应门控须有独立输入定义；2+1+2=5 | 争议 | 暂缓：R107，自适应门控输入或定解未闭 |
| [MMRB2](https://arxiv.org/abs/2512.16899v1) | 2025-12-19 | 在筛后偏好比较和实际选中结果上分别验评分器；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R116 actualPOST |
| [In-Context Algebra](https://arxiv.org/abs/2512.16902v1) | 2025-12-19 | 跨序列重新绑定符号，分别验已给事实和组合运算；2+1+3=6 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)；R116 actualPOST |
| [Alchemist](https://arxiv.org/abs/2512.16905v1) | 2025-12-19 | 代理验证梯度学样本评分，再分验抽样和目标训练；2+2+2=6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)；R116 actualPOST |
| [MomaGraph](https://arxiv.org/abs/2512.16909v1) | 2025-12-19 | 区分任务图的空间边、功能提案、动作类型与真实观察；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R116 actualPOST |
| [Spurious Reward](https://arxiv.org/abs/2512.16912v1) | 2025-12-19 | 目标值比例不能代剪裁梯度，低熵不签后期稳定；3+1+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)；R116 actualPOST |
| [DAP](https://arxiv.org/abs/2512.16913v1) | 2025-12-19 | 深度有效范围和绝对尺度分责，不用筛后区域代全任务；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R116 actualPOST |
| [CCA](https://arxiv.org/abs/2512.16914v1) | 2025-12-19 | 事前以改变终答的反事实选组件，再限后续更新与旁侧验证；2+2+2=6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)；R116 actualPOST |
| [GAR](https://arxiv.org/abs/2512.16917v1) | 2025-12-19 | 判别者和策略共同训练时分别验短片段和终答；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)；R116 actualPOST |
| [AdaTooler-V](https://arxiv.org/abs/2512.16918v1) | 2025-12-19 | 按 teacher 同题两权限的平均差调整工具奖，不代单次必要性；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)；R116 actualPOST |
| [AuditDM](https://arxiv.org/abs/2512.16921v1) | 2025-12-19 | 诊断候选、真值确认及持出修复是不同环节；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R116 actualPOST |
| [WorldCanvas](https://arxiv.org/abs/2512.16924v1) | 2025-12-19 | 逐对象参考、路径和可见窗口独立，出现与误出现分验；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R116 actualPOST |
| [CoVAR](https://arxiv.org/abs/2512.16023v1) | 2025-12-19 | 双路视觉／动作去噪共享读口与执行分账；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R115具体核验 |
| [TurboDiffusion](https://arxiv.org/abs/2512.16093v1) | 2025-12-19 | 少步、稀疏注意力和低精度组合的墙时不能归单组件；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R115具体核验 |
| [Dynamic Rank RL](https://arxiv.org/abs/2512.15973v1) | 2025-12-19 | 动态注意力秩门槛需合法误差界及端到端代价；2+2+2=6 | 争议 | 暂缓：R115，秩变动界和实际代价未闭 |
| [BRAID](https://arxiv.org/abs/2512.15959v1) | 2025-12-19 | 图式提示可读，真正受限路径、停止和因果需另证；2+1+2=5 | 争议 | 暂缓：R115，可执行界与同信息对照未闭 |
| [TSOrchestra](https://arxiv.org/abs/2512.16022v1) | 2025-12-19 | 区分早期已披露集成与新披露的代理模型校准，检验正增益和归因；2+1+2=5 | 争议 | 暂缓：R115，局部基线复现与通用收益／说明未闭 |
| [Words to Wavelengths](https://arxiv.org/abs/2512.15971v1) | 2025-12-19 | 冻结分光谱编码、共用类词查询并单独验融合与补标；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R118 actualPOST |
| [Sage](https://arxiv.org/abs/2512.16041v1) | 2025-12-19 | 分开换序一致和最小弱全序修订；满足参照假设才得到错误下界；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R118 actualPOST |
| [MMA](https://arxiv.org/abs/2512.16056v1) | 2025-12-19 | 一个 host–GPU 拷贝可借同机其它链路但须保护原完成依赖；2+2+2=6 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)；R118 actualPOST |
| [SBS](https://arxiv.org/abs/2512.16134v1) | 2025-12-19 | 错开不可抢占的 prefill 副本，按真实就绪与 chunk 预算提交；2+2+2=6 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)；R118 actualPOST |
| [Perceptual Observatory](https://arxiv.org/abs/2512.15949v1) | 2025-12-19 | 在受控外观变换和原图配对下分别验匹配、位置与属性；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R119 具体核验 |
| [WeMusic-Agent](https://arxiv.org/abs/2512.16108v1) | 2025-12-19 | 已学习的知识与工具使用资格以双权限条件训练和评估；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)；R119 具体核验 |
| [LyAT](https://arxiv.org/abs/2512.15996v1) | 2025-12-19 | 连续随机轨迹和参数的最终有界性不是有限样本或数字执行证书；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R121 actualPOST |
| [Multilingual Bias](https://arxiv.org/abs/2512.16029v1) | 2025-12-19 | 以不同目标和对照分开显式答案与隐式词联想；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R121 actualPOST |
| [KalshiBench](https://arxiv.org/abs/2512.16030v1) | 2025-12-19 | 外部到期结果与给定决策时点的信息分别验收；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R121 actualPOST |
| [LLM4Perf](https://arxiv.org/abs/2512.16070v1) | 2025-12-19 | 真实采样与文档预剪枝要在同评估预算下比较；2+1+2=5 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)；R121 actualPOST |
| [DeepOSets](https://arxiv.org/abs/2512.16074v1) | 2025-12-19 | 集合表示需绑定同一算子、采样覆盖和连续性假设；2+1+3=6 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)；R121 actualPOST |
| [AV3DOD](https://arxiv.org/abs/2512.16077v1) | 2025-12-19 | 二维词汇候选与原三维检测分别衡量；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R121 actualPOST |
| [GRAST-SQL](https://arxiv.org/abs/2512.16083v1) | 2025-12-19 | 真实表关系和预测连边分开验，较短连接不能替代语义；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)；R121 actualPOST |
| [SegGraph](https://arxiv.org/abs/2512.16143v1) | 2025-12-19 | 跨视重叠与相邻关系分开传播，回写到原点；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R126 actualPOST |
| [Initial Noise Adapter](https://arxiv.org/abs/2512.16219v1) | 2025-12-19 | 筛选离线反演配对，另在原生成器前预测初态残差；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R126 actualPOST |
| [GMODiff](https://arxiv.org/abs/2512.16357v1) | 2025-12-19 | 回归增益初始化去噪，解码另消费用于细节的回归特征；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R126 actualPOST |
| [DPDFNet](https://arxiv.org/abs/2512.16420v1) | 2025-12-19 | 同帧频率可双向，跨帧时间仍前向而保各频点状态；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R126 actualPOST |
| [Emergent Bias](https://arxiv.org/abs/2512.16433v1) | 2025-12-19 | 固定成员经讨论和兜底后仍须重测各组错误；2+2+2=6 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)；R126 actualPOST |
| [LLSA](https://arxiv.org/abs/2512.16615v1) | 2025-12-19 | 最粗全比较仍计预算，粗细代表的重数不能靠乘 K/V 复刻；2+2+2=6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)；R126 actualPOST |
| [Progressive Tandem](https://arxiv.org/abs/2512.16476v1) | 2025-12-19 | 逐层制作无 BN 量化资产，再独立核全链整数执行；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；R126 actualPOST |
| [VenusBench](https://arxiv.org/abs/2512.16501v1) | 2025-12-19 | 同为静态截图也须把可见、功能推断及拒答分开；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R126 actualPOST |
| [ToolForge](https://arxiv.org/abs/2512.16149v1) | 2025-12-19 | 真实工具执行与虚拟训练环境的 gold/检验分开；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)；R124 具体核验 |
| [PixelArena](https://arxiv.org/abs/2512.16303v1) | 2025-12-19 | 像素掩模能力结论依赖实际颜色标签映射和同口径对照；2+1+2=5 | 争议 | 暂缓：R124，必要版本证据仍未解 |
| [KOSS](https://arxiv.org/abs/2512.16723v1) | 2025-12-19 | 整窗频谱、非线性状态反馈的因果资格和合并证明分开；2+2+2=6 | 争议 | 暂缓：R124，必要版本证据仍未解 |
| [Task Sequencing](https://arxiv.org/abs/2512.16871v1) | 2025-12-19 | 训练顺序的收益须在各域曝光相同后比较；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)；R132 具体核验 |
| [SNN Representation](https://arxiv.org/abs/2512.16872v1) | 2025-12-19 | 保序且保持同时关系的时钟重标，不是任意时间误差鲁棒；2+1+3=6 | 深入完成 | 整合：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4](../../../../books/part-01-worldview/04-why-models-learn.md)；R134 actualPOST |
| [PostBC](https://arxiv.org/abs/2512.16911v1) | 2025-12-19 | 同状态动作抽样概率的下界不保证能到达这些状态；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R136 actualPOST |
| [Consistent Subject Generation](https://arxiv.org/abs/2512.16443v1) | 2025-12-19 | 双投影的语义保持取决于有效秩、归一与被保留子空间；2+1+2=5 | 争议 | 暂缓：R132，中心机制待定点证据 |
| [DFF](https://arxiv.org/abs/2512.16468v1) | 2025-12-19 | 外观、输出、中间表示与汇池后的解释不是同一证据；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R134 actualPOST |
| [4DPM](https://arxiv.org/abs/2512.16564v1) | 2025-12-19 | 遮挡段以其它可见刚体给出运动假设，不能充新观测；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R134 actualPOST |
| [FrameDiffuser](https://arxiv.org/abs/2512.16670v1) | 2025-12-19 | 外生结构和自产上帧分别进入递归渲染，需重测长流；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R134 actualPOST |
| [FlashPortrait](https://arxiv.org/abs/2512.16900v1) | 2025-12-19 | 高阶特征估计要与真算刷新、长流质量和全部预算分开；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R132 具体核验 |
| [SFTok](https://arxiv.org/abs/2512.16910v1) | 2025-12-19 | 训练重建在对齐阶段消费自产首步码，不等全部生成条件已匹配；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R134 actualPOST |
| [EasyV2V](https://arxiv.org/abs/2512.16920v1) | 2025-12-19 | 源与目标序列拼接，模拟共享运动与真实配对分验；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R134 actualPOST |
| [C-DGPA](https://arxiv.org/abs/2512.16164v1) | 2025-12-19 | 边缘域对齐与类条件原型匹配需两路验收；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R135 actualPOST |
| [Abacus](https://arxiv.org/abs/2512.16581v1) | 2025-12-19 | 整段归一事件比例与局部时序恢复分别作为目标；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)；R135 actualPOST |
| [TreeNet](https://arxiv.org/abs/2512.16743v1) | 2025-12-19 | 分组熵读口及解码侧成本独立于编码树算量；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R135 actualPOST |
| [Hidden Biases of Flow Matching](https://arxiv.org/abs/2512.16768v1) | 2025-12-19 | 混合权重的空间导数决定是否仍有势函数，不等最优运输；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R135 actualPOST |
| [AcademicGraph](https://arxiv.org/abs/2512.16661v1) | 2025-12-19 | 早剪掉的必要图支路不能由末端语言重排恢复；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)；R133 具体核验 |
| [Polyharmonic Spline Packages](https://arxiv.org/abs/2512.16718v1) | 2025-12-19 | 固定地标的稠密核分解可跨多个输出共享后串联；2+1+3=6 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)；R135 actualPOST |
| [TODSynth](https://arxiv.org/abs/2512.16740v1) | 2025-12-19 | 掩模参与生产读口，生成代理、像素匹配和真实留出分验；2+2+2=6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)；R135 actualPOST |
| [Ev-Trust](https://arxiv.org/abs/2512.16167v1) | 2025-12-19 | 信誉决策筛选了参与人口，拒绝与已服务应分报；2+1+2=5 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)；R135 actualPOST |
| [KineST](https://arxiv.org/abs/2512.16791v1) | 2025-12-19 | 离线关节和时间联合扫描须独立验证可见支持与延迟；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R138 actualPOST |
| [Single-View Shape Completion](https://arxiv.org/abs/2512.16449v1) | 2025-12-19 | 可提资产、成功条件几何误差和下游资格分开；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R138 actualPOST |
| [Make-It-Poseable](https://arxiv.org/abs/2512.16767v1) | 2025-12-19 | 可对应的姿态 latent 与新显露面需要不同监督；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R138 actualPOST |
| [FlowDet](https://arxiv.org/abs/2512.16771v1) | 2025-12-19 | 匹配框候选容量和实际求值才谈生成检测替代；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R138 actualPOST |
| [DenseBEV](https://arxiv.org/abs/2512.16818v1) | 2025-12-19 | 共享稠密 BEV 网格提候选，抑制与后续精化分别验；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R138 actualPOST |
| [OpenTouch](https://arxiv.org/abs/2512.16842v1) | 2025-12-19 | 跨模态配对检索不等独立重测触压，长窗另有等待；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R138 actualPOST |
| [Gaussian Head Avatar](https://arxiv.org/abs/2512.16893v1) | 2025-12-19 | 二维教师训练、首份资产和重复渲染的费用分开；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R138 actualPOST |
| [ReinforceGen](https://arxiv.org/abs/2512.16861v1) | 2025-12-19 | 分技能结果不能代替交接状态与完整组合的验收；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R139 actualPOST |
| [RePlan](https://arxiv.org/abs/2512.16864v1) | 2025-12-19 | 区域计划、实际编辑与未指定内容保持分开；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R137 具体核验 |
| [Sceniris](https://arxiv.org/abs/2512.16896v1) | 2025-12-19 | 场景批处理须分候选、有效批和冷启动；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R139 actualPOST |
| [VIVA](https://arxiv.org/abs/2512.16906v1) | 2025-12-19 | 视频编辑按目标、保持、画质与实际总费分验；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R137 具体核验 |
| [EgoMAN](https://arxiv.org/abs/2512.16907v1) | 2025-12-19 | 真实 waypoint 与部署自产条件分验，真值挑候选仅是离线量尺；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R139 actualPOST |
| [SceneDiff](https://arxiv.org/abs/2512.16908v1) | 2025-12-19 | 对齐、对象变化和验证标签分别记录；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R139 actualPOST |
| [StereoPilot](https://arxiv.org/abs/2512.16915v1) | 2025-12-19 | 前馈生成另一视点减少中间交付，不解决几何不可观测；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R139 actualPOST |
| [DVGT](https://arxiv.org/abs/2512.16919v1) | 2025-12-19 | 同视、同刻跨视、同视跨刻分别读取，再独立验绝对度量与相对位姿；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R139 actualPOST |
| [DeContext](https://arxiv.org/abs/2512.16625v1) | 2025-12-19 | 输入保护的受限代理、真实授权与合法用途误损不能互相代证；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；R139 actualPOST |
| [Activation Watermark](https://arxiv.org/abs/2512.16658v1) | 2025-12-19 | 白盒激活标记统计需同版独立负样本，不能证明权属；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；R137 具体核验 |
| [Inpainting Detection](https://arxiv.org/abs/2512.16688v1) | 2025-12-19 | 全图排序不代表局部编辑固定阈值误报；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；R137 具体核验 |
| [Closed-Loop Scenario Evaluation](https://arxiv.org/abs/2512.16055v1) | 2025-12-19 | 合成感知差与压力闭环回退是不同的评价对象；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R137 具体核验 |
| [Private In-Context Evaluation](https://arxiv.org/abs/2512.16059v1) | 2025-12-19 | 经验泄漏下界、理论保护上界和发布效用独立验收；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；R137 具体核验 |

## 4. 证据与知识整合

### [Gemma Scope 2 release](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/)

完整核心及官方所链18页技术PDF pp1–13实际已读。PDF首页打印2025-09-16不授首公开；Blog当前modified2026-07-06，不声称不可变2025文本。采用明确定义与受限验证：SAE重建activation、transcoder近似MLP，skip承担仿射项；弱因果crosscoder不得用未来层编码过去。全层SAE/skip工具覆盖270M–27B，但CLT仅270M/1B。FVU不考虑误差后续因果作用，deltaLMloss、自动解释预测与circuitinfluence是不同证据；Fig5固定1BITprompt结果不证明通用安全解释。

Ch66原sensor非releaseauthority与干预须保持accuracy，并不整项覆盖测量对象和skip/跨层参数化差额。root现已在唯一owner `PLATFORM-EVALUATION-SYSTEM` SAE sensor之后、Harness Identity之前整合两段；作者实际读当前218–220行及family末注：重建、输出扰动、解释预测与任务干预分账，CLT270M/1B与固定prompt限制保留。Feynman非writer局部POST见[独立记录](../_sources/daily-20251220/INDEPENDENT_REVIEW.md)，无Books待办，未复现、未授生产安全或日级通过。原[局部提案](../_sources/daily-20251220/BOOKS_SCOPE_PROPOSAL.md)保留为差额证据。

### [Bloom: an open source tool for automated behavioral evaluations](https://alignment.anthropic.com/2025/bloom-auto-evals/)

采用Dec19原作者Blog披露，核心/评价/限制旧同日有效层与本次具体差额实际复用。四阶段及diversity/变体/模拟回复/停止/judge使同seed配置重新生成不同测试人口，故保存配置不等固定prompt重放；诱发率属于此生成过程，不是部署风险基率。40例/12行为人工校准、model-organism对照、依Claude失败改prompt及self-bias不足以认证全人口真值；模拟tool不证effect，多阶段与复核全费保留。不是开源或四阶段名称贡献，6分只针对generator/rollout/judge间的稳定对象差额。

当前Ch66已有生成器影响任务人口和主动probe分支，未明确同配置重生成与逐题固定复现的区别；已在完整generator filter段后/Favia候选检索前新增单自然段及本人末注。Newton5 Source/PRE、Newton8实际完整新增/两侧/note POST及root2实际读回接纳释放，行政差额已闭合，不重审或回写已闭合链。详见[必要Source与实际保存](../_sources/daily-20251220/SUP_ANTHROPIC_SOURCE_20261015.md)。

### [Activation Oracles](https://alignment.anthropic.com/2025/activation-oracles/)

采用Dec19官方Blog事件，不把2512.15674旧论文或submitted挪日。target不同层向量注入AO第1层placeholder，问题中另保target层号；受训解释器从activation接受开放提问，在未参与AO训练的fine-tuned target上显示有限迁移，不是目标模型直接自述或机制真值。保四审计任务中的Secret Side Constraint反侧、解释器自行组合/猜测、非mechanistic/非exhaustive及访问/训练/多forward/外部验证费用，不采用普遍审计保证。

实际比较Ch5完整null/bias解释器段、Ch66后续AOconfidence及当前sensor邻接后，唯一Ch66承载问答型sensor身份与OOD审计条件，非重复表示形成或后续校准。Scope2两完整段后/方向干预前新增批准单段与本人note，旧Scope2不动；Newton5 Source/PRE、Newton9实际POST和root2真实接纳释放均已发生。5分与具体缺口必要深入不由Books决定倒推；[Source/PRE/保存包](../_sources/daily-20251220/SUP_ANTHROPIC_SOURCE_20261015.md)保未证边界。

### [Qwen-Image-Layered release](https://github.com/QwenLM/Qwen-Image-Layered)

Dec19 release由本日两真实官方目录与原repo News分责支持，paper首次另责。必要方法采用[2512.15603v1 §3–4.4](https://arxiv.org/html/2512.15603v1)：共享RGB/RGBA codec、逐层无层轴压缩，clean输入与输出层拼接交互并用独立layer位置，三阶段从RGBA到multi-RGBA再I2L。PSD过滤/合并和caption改变层定义；Crello再finetune、order-aware DTW/邻层合并、逐步非全因子消融、跨base重建及定性编辑均限制归因，不能采用宣传中的全一致/无限层。当前发布I2L整体caption不是逐层命令，存储其它层不变不证重新合成像素不变；完整多层token/codec/训练/采样/编辑验证费用保留，未核代码或复现。

现Ch24 LaDe段是共同生成/各层文字条件及packing、层域和分验，不完整覆盖本次clean输入角色和I2L发布能力边界。Newton6必要Source/5分/唯一owner/PRE通过，root3实读邻接/Ch25边界后授指定单段和本人note；作者已真实保存、完整两侧顺读并保护外部unstaged6/cached40，Newton11实际POST/root4实际完整读回接纳释放，作者仅同步本人note及保存包的已有行政状态，不重正文。具体证据及写后包见[Qwen Source](../_sources/daily-20251220/SUP_QWEN_SOURCE_20261015.md)，实际单项整合不代日级。

### 本轮新增候选的共同日期依据

按官方公告日程、身份一致的唯一 v1 和 `arxiv.content`／`findable` 的 `registered` 字段，把最早可能公告与最晚登记构成有限联合界。旧池见[日期原件](../_sources/daily-20251220/DATE_INDEX_20261114.json)和[154项计算](../_sources/daily-20251220/DATE_BOUNDS_20261114.json)，新增池见[123项计算及原件索引](../_sources/daily-20251220/EXTRA_DATE_BOUNDS_20261114.json)；资格只到本版 arXiv 公告日，不是全球首次、历史文本逐字或贡献证据。后到出版、早稿和实质修订只在具名身份上分责，跨界不能截入，见 §5。首批 R5 和[作者 §5](../_sources/daily-20251220/REPAIR_20261114.md#5-已实际读取的首批必要证据仍有普通工作)只是当时进度；各候选当前采用和书稿依对应证据段、独核批次及真实 POST 判定，不用抓取或初筛冒充审阅。

### [LoPA](https://arxiv.org/abs/2512.16229v1)

exact-v1 §3–4/T1–4/AppA–B：anchor后按剩余mask平均confidence选一轮lookahead winner并复用logits，CUDA pre-write/broadcast与Ascend block-causal是不同状态合同。D2F attention共改、GSM8K反退、低门槛peak/设备精度与分支全部费均限制净加速。只具体future-parallelism代理/winner-cache差额深入，Ch24 SOAR完整后两段已SAVE/自读，sole R13 actualPOST。详见[完整拟稿/边界](../_sources/daily-20251220/REPAIR_20261114.md#6-lopacalm-完整窄拟稿-pre-请求)。

### [PKUS](https://arxiv.org/abs/2512.16238v1)

exact-v1 §3/4.1–4.5/5.1–5.6/6：provider rank8 adapter在SEV CVM，untrusted GPU跑backbone并接收线性delta；signed plan/attestation不限制恶意host已知输入查询，存储权重隐藏不证明算子/知识不可提取。已输出/缓存不因enclave清理撤回。2RTX3090/EPYC7302、三任务三runs支持有限性能，不证明MPC/HE保密等价。保6分/安全域深入、中心H；sole R8接受，重开仅具体输入/返回约束与独立提取/撤回证据，不写Books、不采全生命周期保证。

### [Learning to Wait](https://arxiv.org/abs/2512.16262v1)

exact-v1 §2/3/Limitations/AppC–D：三Gamma完成时间、PENDING/DONE、前episode反馈ICL而非参数学习。固定sleep60仍竞争，prompt已给专家阶段启发，hidden Ttrue只作regret评价，generation latency未分离。标准充分即停，保5分/中心归因争议；sole R16接受。不以Ch78 async覆盖关中心；重开限同harness固定/backoff/history-shuffle与推理延迟对齐。

### [CALM](https://arxiv.org/abs/2512.16282v1)

exact-v1 §3/4.1–4.5/T1–6/6：候选量化层消费前层quant stream，与FP stream target比较CKA并贪心选算法。128×1024 C4/W4A8有限对照，CKA不是任务最优；Qwen型号口径、predicted3bit表不扩实测，分项弱于FP/SpinQuant及异构kernel/layout费用保留。标准充分，只逐层算法producer/双stream gap深入；Ch49真实单段整合，sole R13 actualPOST。

### [IBKE](https://arxiv.org/abs/2512.16227v1)

exact-v1 II–IV必要域/Eq26–36：激活/梯度分解压入Gaussian slots，以KL先验训练hypereditor再token-scale FFN更新。token级locality surrogate/top-k命中不等自由生成/全知识保持，512增强/少样本人口另列；2A6000的3–7天准备费与高rank互扰保留。原5分/标准充分，仅压缩编辑信号gap深入，Ch5原26455 marker后单段与两侧已真实检查，sole R19 actualPOST。

### [GFLAN](https://arxiv.org/abs/2512.16275v1)

复用原exact-v1 §3.2.2–3.2.3/AppB；补§3.4/4/5/A1.2。静态condition-v自产centroid state分路，stage2回归/冻结与硬几何后处理共改；ResPlan17k→RPLAN490、A100/b1/256²、不同baseline输入与定性single-encoder消融不授唯一因果。5分/标准充分，仅条件可变性gap深入，Ch23完整AMBER后单段真实整合，sole R19 actualPOST，不授cache/物理资格。

### [PoseMoE](https://arxiv.org/abs/2512.16494v1)

复用原IV/V-D/T6–8，补V-A/B：已观测2D与待估depth先分支再cross交互，Gaussian tokens不是新sensor/真实prior，MI非因果。Human3.6M subject split、MPI GT2D与detected输入分开、3DPW、2RTX3090/b16/90epoch与动作反退保留。5分/标准充分，只交互时机gap深入，Ch23 GFLAN后真实单段与邻接检查，sole R19 actualPOST，不授真实3D/控制安全。

### [PDE-Agent](https://arxiv.org/abs/2512.16214v1)

原Newton7 exact-v1 §3.1–3.3/5.1/5.3/T2必要层按身份命题复用。唯一采用是对象/参数引用与局部-v全局修复；baseline也同享pool、局部修复相近/失败反侧，不采PDE科学效果。Ch78实际完整program/interpreter/持久handles及typed payload作用域论证，Ch81完整local尝试→partial证据移交→global改链已承载此窄命题，sole R19接受具体NC，不造PRE/POST。

### [DualGuard](https://arxiv.org/abs/2512.16182v1)

exact-v1 §3.1–3.4/Alg1–2/§4与AppC–F必要安全域：双head共享mapping、窗口语义选head，watermark/恶性score/trace是三份读口。A10080G/OPT1.3B与Llama3.1-8B、有限改写/攻击人口；logit均值平衡不保每context softmax原law，PPL不证事实。SiEBERT仅正负sentiment，训练与攻击filter不自证恶意性，跨目标score大小不能选真恶意detector。5分保中心H/Books暂缓，sole R18/R23接受；重开限独立相符恶意标签/攻击成功验证，不以Ch72主题覆盖替中心，不采密码学provenance。

### [GranularFacts](https://arxiv.org/abs/2512.16189v1)

exact-v1 §3.2/4.1–4.3/5.2/T3–4/5.3：NER等抽(e,a,v,t)，embedding提候选配对，再数值/离散规则裁决。LLM-free非model-free；104记录/3786命题仍288FP与unsupported specificity .6949，26104生成训练人口另责，accuracy/F1不合及跨文献比较不采。标准充分，只配对-v裁决gap深入；sole R24完整PRE，Ch66真实SAVE/完整自读后R26 actualPOST通过，整合生效。

### [VALOR](https://arxiv.org/abs/2512.16201v1)

v1摘要projector-only与v1正文frozen-expert visual reward本已不同，不是v2才引入；sole R14由同v1 PDF/HTML核实，不能倒填模块更新路径。§5.1–5.4/T1–3、IU-Xray7:1:2/MIMIC官方split、LLaVA-Med1.5/LoRA/b8/lr1e-6/3ep及stage1-only对照支持有限奖励阶段判断；MIMIC ROUGE-L仍弱MMedPO，图非唯一grounding因果。硬件全预算Not Disclosed；不采无外部模型/精确周期与优势recipe/医疗安全。原5分标准充分（R22），仅奖励producer/启用阶段的独立差额深入；R31完整PRE→21:29:40真实SAVE/自读→R34实际POST已写Ch33，不因其余recipe矛盾删P或预认该recipe。

### [SPRITE](https://arxiv.org/abs/2512.16237v1)

exact-v1 §3.1–3.5/4.1–4.3/T1–2/A4：自然问题编译metadata程序，三程序与LLM QC可共错，navigation/compound仍LLM依赖；标签可算不保题意/可见性。300k同量不等制备同费，8A10080G/LoRAr256等受限SFT及ERQA/NL反侧保留。原5分标准充分，仅producer gap深入，sole R24完整PRE修唯一owner为Ch27训练数据；真实SAVE/自读后R26 actualPOST通过，Ch66不复制正文。

### [CFC](https://arxiv.org/abs/2512.16244v1)

exact-v1 §3/实验T1–2/必要消融：test nodes由LLM提OOD名，经图传播去噪/mixup训C+1，再归并类名/重标。这是transductive测试池伪标签，非未来新流真实类；6图/e5/GPT4o/.7/5runs保输入人口，ID/OOD切片与去噪有反退。原5分标准六要素充分（R17），不扩定理证明；仅粗Unknown监督到提名/归并细标签的实际差额深入，R31完整PRE→21:29:40SAVE/全段自读→R34实际POST已写Ch27，不授类名为真值或开放安全。

### [AlignMerge](https://arxiv.org/abs/2512.16245v1)

exact-v1 §3.1–3.4/4/7.1–7.2/AppE–F：Fisher低rank+soft quadratic budget非硬安全不变量。8A100/BF16/5家族及受限judge/256token评价不补独立安全验证；HH accepted/rejected是偏好pair，不天然prompt safe/unsafe，丢response后二元映射须另证。原6分/安全必要域充分，sole R17/R23通过中心H/Books暂缓；重开限真实标签制备、过滤去重与独立相符验证，不用几何覆盖关中心。

### [Sigma-MoE-Tiny](https://arxiv.org/abs/2512.16248v1)

exact-v1 §2/2.2/3.2–3.5/T1–3：96选1时低层平均概率趋匀而实际count偏斜，前8层前90%较密/末10%回1，较密训练费不能按最终active省掉。A10040G/TP4/EP96有限配置、200B延续MMLU63.53<63.69与跨模型预算差保留。原5分标准充分（R21），仅统计-v阶段时钟gap深入，R24完整PRE后Ch21真实SAVE/自读，R26 actualPOST通过。

### [AMusE / RAFT](https://arxiv.org/abs/2512.16250v1)

exact-v1 §3.3–3.7/4.1–4.2/T3–5/AppC/D必要/G/H：结构监督、候选reward、选择性更新与时间正则分责；正文teacher/perceptual-v附录internal score、temporal公式和mode工具提示不合，不补无外部依赖/唯一自治因果。AVSA T19 RAFT54.22<GRPO62.23，不照录全任务最高；split/epoch/GPU Not Disclosed，不为填空遍历附件。保6分/中心H/Books暂缓，R23接受；重开限具名train/eval隔离与真实reward/更新路径，不以融合章节覆盖替依赖。

### [Analytic Hints](https://arxiv.org/abs/2512.16272v1)

exact-v1 Sx2–4：100开发故障与100fresh合成COBOL、四judge，checker/native发现错误的并集不是独立完整gold。94.4限此并集，原问题再现45–70%说明提示还可丢旧支持，所有制备/匹配/两路judge/提示搜索均费，硬件/完整预算ND。R30必要独核、R38完整PRE、writer21:46:12真实SAVE/全段自读及R39 actualPOST后，仅把两份支持分账写Ch66，未认证代码无错。

### [TSLT](https://arxiv.org/abs/2512.16273v1)

exact-v1 §2–6/Alg1–8关键式与官方PDF文本：打印Alg3用q/p接受但(P-Q)+补残差，后Alg5又用p/q；二元p=(.8,.2)、q=(.5,.5)按前者得到(.5,.5)而非p，此为代数反例非运行复现。Eq12支持方向/Eq28正成本也未支持中心lossless速度；2A800/FP16计算+模拟通信不等真实无线端到端。R30中心H，不进入Books；重开限明确同law采样/验证/残差及实际配置，不索全部proof。

### [QuadSentinel](https://arxiv.org/abs/2512.16279v1)

exact-v1 §3–6/A2/A5：policy→predicate/topk+MustCheck与stale frame；实际verifier仍GPT4o-mini，referee读NL policy且缺历史默认支持违规，形式式不等独立machine proof。ST/AgentHarm有限人口/基线Agent不同、Qwen recall反退、guard额外3.7Mtokens/3550s保留。R30中心H；重开限真实可复算verifier、状态/翻译独立标签，不以一般规则gate覆盖。

### [Romance Baiting](https://arxiv.org/abs/2512.16280v1)

exact-v1 §4.1/4.3/4.4/5.2/5.3，未读操纵执行prompt。36招募→4pilot/32main→22分析，一周配对与app/pretext/人类经验混杂；46%-18%良性安装不是诈骗损失。另250生成对话/组按任一turn触发标整段，flagged内误报占比不是负类分母FPR，toxicity也非长程操纵真值。R30/R38/21:46:12SAVE自读/R39 POST后，仅message/conversation/人的结果三单位及误报分母写Ch66，伦理/互动/生成/全筛查与独立人审均计费。

### [UralicTranslate](https://arxiv.org/abs/2512.16287v1)

exact-v1 §3–5/6.3/limits：5句×4语×5models声称100attempt；表内36.4/33.3不由每格5次生成，T2合85、GPT4拒答45与T1四语均10不合。chat/.1-vreasoning默认/Responses也非同设置；少拒答不等译文好。R30中心H；重开限实际同100attempt响应/重试/缺失与分母，不降5分或采架构因果。

### [ICPMIA](https://arxiv.org/abs/2512.16292v1)

exact-v1 §3–5/6.1/6.2/6.5/6.6/6.8/7.3/-A：context logprob差/候选min是sensor，rho.547非逐样本gradient证明；3约3B/2ep fullFT/H100/2048/b16、500member+500nonmember使1%FPR只有五个错误的分辨。SP/Ref有反退，外部模型/embedding/全部K查询均费；另1B/LoRA DP实验不证破DP。R30/R38/SAVE自读/R39 POST，仅访问与选择接口写Ch72，训练时钟/controls仍独立验。

### [SRMU](https://arxiv.org/abs/2512.16297v1)

exact-v1 §3–4/E2–5/Alg1/T2–4：signed activation的ratio log域、product/max归一到[0,1]未闭；每minibatch动态-v优化前一次构图不一，不代补abs/clamp。独立随机±1不是已知语义方向，unigram overlap不等latent同一。Zephyr7B/150steps/b4下Bio/MMLU均有反退，WMDP低不等知识删除/合规。R30中心recipe H；重开限activation域、构图时钟与实际计算定义。

### [ForenAgent](https://arxiv.org/abs/2512.16300v1)

exact-v1 §3.1/3.2/4.1–4.4/4.6：Qwen2.5VL7B/8H200/full2ep后GRPO80iter/b256×8/max7tool；global-before-local、预测类crop权重及crop被低层tool消费是结构事实，Rlogic/chain/权重未给完整可执行定义。原图族split未闭、authentic弱UnivFD，tool频数非信息收益，teacher/执行/失败训练/独立标签全费。R30/R38/SAVE自读/R39 POST仅结构消费接口写Ch33，不授完整recipe、法证真值或无泄漏。

### [ManiLongShot](https://arxiv.org/abs/2512.16302v1)

exact-v1 §3–6及必要A3：rule三接触phase、GT实例mask/对应监督region、RGBD/pose/RRT；主收益不是VLM，30.2对7.4为22.8百分点。10SH训练/20LH各一demo，sim25trial/5seed、real3任务各5次只小位置扰动，困难任务仍低/连续wiping不适配。R36标准六要素足，全部GT/示范/匹配/规划与失败执行计费，Ch26事件primitive/区域对应差额已实际整合，R48 POST通过。

### [CogSR](https://arxiv.org/abs/2512.16304v1)

exact-v1 §3–4/5.1/5.2/5.4/6：冻结Qwen2Audio语义属性/转写经T5条件化DAC latent RF与F0/bandwidth。244h/声明speaker-independent split、A100/b128/32Euler；A40约实时/24GB非免费端侧。WER noisy5dB-vLSD/SIM clean不同人口，2kHz WER23.12仍错，CoT-vtranscript差不隔离推理因果。R36标准充分，语义prior不认证原音/身份，全部reasoner/codec/训练/独立原音回归费保，Ch24语义anchor/声学软prior差额已整合，R48 POST通过。

### [Prompt Injection Defenses](https://arxiv.org/abs/2512.16307v1)

exact-v1 §4–7/9：seed/GPT4o迭代按同pool选优；设置/Analysis为空，数据量/split/N/seed/hardware ND。APS混合方向，详细防御在3.2-3B的FPR .49高于base .39/concise .30，已知攻击搜索不能自签泛化。R36/R37中心H；重开限独立攻击/benign分母、选择与测试隔离及实际排序方向，不索全部攻击脚本，不降5分。

### [TOP-R](https://arxiv.org/abs/2512.16310v1)

只exact正文v1八模型/PEP，非current六模型/TOP-Align。§3.1/3.2/4.2/5.1–5.5/6/7.2/G2/J：210paired、全部模拟tool returns预填后一次推理，不是自主编排/最小读取。H-score不含helpfulness，DLR/BLR不证因果理解，部分分母未齐，PEP平均降漏仍有FIR反退。R36仅组合释放/paired benign窄事实采用；Ch72 MultiPriv/公开知识组合及完整2601.08235配对授权-效用论证已具体覆盖，R44 NC；不采精确风险排名、thinking-tax根因或真实防护，制数/重试/judge/独立核验全费。

### [Cost-Aware PoQ](https://arxiv.org/abs/2512.16317v1)

exact-v1 §3–5/6.3：400英文QA/摘要、五模型一次输出/三evaluator，5000诚实离线MonteCarlo非对抗市场。实际reference-output评分，evaluator按含自身均值的接近奖励，K1完美自洽不等真值；cheap CE负相关仍高reward。4090/BF16/b1/max128与evaluator b32/64不可直接当SLO，归一latency不是货币/能耗。R36标准足，全部reference/profiling/生成/判分/独立质量费保，Ch66共识/延迟归一目标冲突差额已整合，R48 POST通过。

### [HubText](https://arxiv.org/abs/2512.16323v1)

exact-v1 §3–4/5.1/5.2/limits：WMT23调优→WMT24，COMET白盒embedding优化、mT5反演/1024候选/local search；离散constant nonsense获79.1/67.8但chrF2.7/12.6，连续91/97不是可交付文本。只单COMET案例，不推全部metric；原人口人评相关不证抗优化。R36评价反证充分，搜索/失败候选/训练与独立人评全费，Ch66 proxy倾斜/几何hub与完整2604.27674无关constant文本负控已具体覆盖，R44 NC。

### [Edge-Server VLM](https://arxiv.org/abs/2512.16349v1)

exact-v1 §4–8：global首答minentropy gate→relative attention RoI→client新crop重传→global/local第二答，generic prefill亦费。三VLM/五VQA含TextVQA OCR，Qwen被强制224²；最大20tokens/首5近似、信心与ROI都非真值。归一图像量/prefillFLOPs省略真实roundtrip/decode，hardware/precision/并发SLO/阈值split ND。R36标准足，全部两stage/上传/额外prefill和失败回退费保，Ch23两轮entropy/RoI重传消费差额已整合，R48 POST通过。

### [Anchored Video / FVG](https://arxiv.org/abs/2512.16371v1)

exact-v1 §4–7/A：LLM首帧描述→QwenImage anchor→clean latent/time0及LoRA；未适配hybrid失败，5000videos/6ksteps/b16/r256/48–96GPUhours不等零训练。主要human-preferred anchor，composition涨伴identity/fidelity退；50→15步3.3x不是全程，含anchor的99s-v210只受限2.1x且硬件/完整前端预算ND。R36标准足，不采用附录可疑FLOPs单位或epsilon-vvelocity精确recipe；rewrite/选择/T2I/视频/训练全费，Ch24首帧anchor/后段motion及总费差额已整合，R48 POST通过。

### [HearingTranslate](https://arxiv.org/abs/2512.16378v1)

exact-v1§3.1–3.3/4/5.1–5.3/limits：五SpeechLLM/四直接系统/十二cascade、13英语中心语对/9条件；句级QE较高仍可专名/术语很差，wrong-language人口须保。噪声下ASR幻觉可改变cascade排名，少量人评不认证全部语种；硬件/完整时延未披，全部转写/判分/人审费保。Ch66原source代理论证未分这三种错误，已补独立分项验收段，R59 actualPOST；[必要证据/完整差额](../_sources/daily-20251220/REPAIR_20261114.md#28-第五批四项完整pre与asr具体nc请求)。

### [NIKA](https://arxiv.org/abs/2512.16381v1)

exact-v1§3.2/3.3/4/5：incident检测、设备/组件定位、根因分别验，工具调用关联当时拓扑/注入及I/O。150场景/900轨迹非640配置全测，Kathara/TC/stress仿真及GPT5/API-vOSS20B/4090不等真实高速网；89/68.7/55.3的分层结果说明低tool-error不等RCA正确。Ch67原incident链缺per-call快照与三标签接口，已补，R59 POST；完整配置/限制和全费见[§28](../_sources/daily-20251220/REPAIR_20261114.md#282-251216381-nika--5--platform-monitoring--ch67)，不授自动修复。

### [Kascade](https://arxiv.org/abs/2512.16391v1)

exact-v1§3/4：anchor完整post-softmax选择、many-to-one head映射再读各自KV，非删除全KV/恢复dense law。H100FP16局部attention与预设5:32权重非E2E，AIME下降/输出更长、短prefill反慢；a/b印式不一不补recipe。Ch45原同index跨层和Full/Shared不承载多target映射与anchor全pass费用，已补，R59 POST；[§22/28](../_sources/daily-20251220/REPAIR_20261114.md#283-251216391-kascade--6--infer-kv-cache--ch45)保校准/搜索/全部生成费。

### [ASR Adaptation](https://arxiv.org/abs/2512.16401v1)

仅原v1 BridgingRealityGap，非current AbsoluteFisher；§3–5/7中history/source回放同时改rank、段数和人口比例。GramVaani局部WER40.94→33.94，general11.57→14.78仍遗忘，47%只是遗忘增量减少，不归因history唯一作用。Ch29完整source-objective/replay时钟、SALAD两参照/阶段预算与CAMR身份已承载采用命题，R56具体NC；[§28.5](../_sources/daily-20251220/REPAIR_20261114.md#285-251216401-asradapt--5具体已有覆盖请求)保全费/未披硬件/边缘延迟，不造POST。

### [BrepLLM](https://arxiv.org/abs/2512.16413v1)

exact-v1§3/4/5.1–5.3/5.5：face/edge几何与拓扑graph→128node上限→32query→语言接口，三阶段/MQE残差，冻结encoder非consumer输出不变。134722shape/269444QA、QwenMax制题/判分和200heldout不授CADtruth，A80080G/200ep/b256不补具体精度/阶段费用。Ch23原typed曲面/程序生成不覆盖只读BRep压缩，已补，R59 POST；[§28.4](../_sources/daily-20251220/REPAIR_20261114.md#284-251216413-brepllm--5--multimodal-representation--ch23)保截断/反退及全费。

### [SemMark](https://arxiv.org/abs/2512.16439v1)

exact-v1§3/4.1/4.2/4.5/4.6：PCA6/LSH语义区域映射、LOFk50代理调embedding残差，STS训练mapper/ada002-vBERTsurrogate、四任务三seed。原native区域可不均匀，KS不能独证水印；cosΔ/L2Δ不独立，分类/CSE反退保留，额外对齐权限/全费用不消失。Ch72补服务返回carrier-v原encoder水印的差额，R64 POST；[§32.1](../_sources/daily-20251220/REPAIR_20261114.md#321-251216439-semmark--6--platform-security--ch72)不采盗取/版权裁决。

### [E-SDS](https://arxiv.org/abs/2512.16446v1)

exact-v1§3–5：地形短时模拟统计→LLM reward代码→候选PPO反馈；G1四地形/多次训练，foundation对照同时删环境与policy sensor，不能把差距全归reward。gap速度/torso反退、原地不动低波动不等成功，约99min每地形非所有策略总费。Ch26补地形/初态/sensor/reward同身份对照，R64 POST；[§32.2](../_sources/daily-20251220/REPAIR_20261114.md#322-251216446-e-sds--5--multimodal-embodied-vla--ch26)。R43正式章FirstOnline2026-07-02不把2025会议举行当早稿公开。

### [SNOW](https://arxiv.org/abs/2512.16461v1)

exact-v1§3/4/10：HDBSCAN/SAM2/patch→实例、Hungarian跨帧关联→层级时间图/10frame局部窗口；同步/标定、KISS/MapAnything估计不能当世界真值。38.1mIoU弱44.6替代、存在/兼容类可退，H100约1.1FPS与对象增长context不授实时恒内存。Ch25原静态对象/FOUND-IT未承载此跨帧producer，已补，R64 POST；[§32.3](../_sources/daily-20251220/REPAIR_20261114.md#323-251216461-snow--6--multimodal-world-models--ch25)保完整建图/语言/回归费。

### [cuPilot](https://arxiv.org/abs/2512.16465v1)

exact-v1§4/5.1–5.3：策略-kernel配对/对齐、分开演化/roofline及历史RAG，100KernelBenchL1/ACE-R1/8A100/CUDA12.4/1410MHz、有限三重复消融非同全预算。3.09×孤立kernel及<3h每kernel每轮不等完整模型净速/正确性，所有生成/失败/编译与独立回归费保。Ch49 KernelFoundry策略archive/共演化两段、持久KB及profile回路已实际承载，R60具体NC，详[§32.4](../_sources/daily-20251220/REPAIR_20261114.md#324-251216465-cupilot--6具体已有覆盖请求)。

### [CPU-GPU MoE](https://arxiv.org/abs/2512.16473v1)

exact-v1§III/IV：cache miss的expert在CPU执行，再异步补权重供未来；ways/层coverage随CPU核/链路费用比较。7960X/4090PCIe4x16、两Top2 MoE中PreGated只是perfect-overlap估计，全CPU仅expert，单线程177.7>171.3J/token反退，不能从bytes猜精度/从RAPL+nvidia-smi推设施能耗。Ch54完整03495和MoEpic及Ch49 combined-schedule测量已具体覆盖，R60 NC；[§32.5](../_sources/daily-20251220/REPAIR_20261114.md#325-251216473-cpugpumoe--6具体已有覆盖请求)保完整请求/质量未披与全费。

### [MIG Scheduling](https://arxiv.org/abs/2512.16099v1)

exact-v1 IV-A–E/V-A–E：合法profile布局、Lazy/Busy compact迁移与CPUoffload共争PCIe；四A10040G/OPT-Bloom/filteredBurstGPT-Poisson，wait+execution被称makespan，不与全局跨度混用。新建副本再停旧副本不证KV/session/effect透明，完整精度/尾SLO未披。Ch63原18906不迁移合法index-v整GPU anchor与C2C offload各不同，已补三分支/总费，R57 POST；[§27.1](../_sources/daily-20251220/REPAIR_20261114.md#271-251216099-mig--6--platform-gpu-scheduler--ch63)。

### [SALVE](https://arxiv.org/abs/2512.15938v1)

exact-v1§3/4.1–4.4/5/A2–4：SAE decoder列绝对权重提出通道，仅乘性缩放最终head，GradFAM只图示，不是梯度编辑。ResNet18/ViTB16有限分类、linearSAE1000epoch/10初始化仍有副作用；logit零、决定翻转与类准确率不同，不授LLM或概念删除。Ch5原atom读写/activation干预缺最终head consumer，已补，R57 POST；[§27.2](../_sources/daily-20251220/REPAIR_20261114.md#272-251215938-salve--5--worldview-representation--ch5)保全部训练/搜索/回归费。

### [PrivacyBlur](https://arxiv.org/abs/2512.16086v1)

exact-v1§3.2–3.3/4–6/T1–7：知变换参数的whitebox逆与同分布有标签的判别者是不同observer，OCR不能换成人脸，背景排除不授完整图匿名。像素化rank损失非DP，constant mask只覆盖已声明区域；MetaCLIP/ResNet局部utility仍有反退。Ch72 ReasonBreak未分这两个权限/目标，已补，R57 POST；[§27.3](../_sources/daily-20251220/REPAIR_20261114.md#273-251216086-privacyblur--6--platform-security--ch72)保全攻击/变换/独立效用费，不发布完整逆配方。

### [PixelSeal](https://arxiv.org/abs/2512.16874v1)

exact-v1§3–5/T1–4：message BCE+GAN、分三阶段、原分辨JND/resize模拟部署与短视频pooling。adversarial-only并非删message loss，有限变换/视频仍有检出反退，binomial null与多key误报未实证认证。Ch72精确family完整段已承载部署路径/分期训练，后SyncSeal与MOLM保bit-vmessage/FPR及多key资格，R55具体NC；[§27.4](../_sources/daily-20251220/REPAIR_20261114.md#274-两项非写入处置请求)保全费和来源权限，不重存书段。

### [DVIA](https://arxiv.org/abs/2512.16126v1)

exact-v1§3–7/8.1：原/删后confidence配对攻击需original/shadow权限、CIFAR/SVHN/ResNet-ALLCNN/4RTX3090及大量shadow/unlearning费，balanced人口阈值不授低基率隐私。中心iff把δ边缘分布差当新增信息：令成员bit M、原score=M、删后score=0，则δ=M可分但原观察已知M、Gain=0。R33/R55理论H；[§27.4](../_sources/daily-20251220/REPAIR_20261114.md#274-两项非写入处置请求)重开限条件增益/δ条件分布与正确假设，不用一般联合transcript NC吞中心。

### [Computational Self-Prediction](https://arxiv.org/abs/2512.16707v1)

exact-v1 S1/S4及必要理论定义由R29实际核，6分不变；positive Lyapunov并不对所有predictor给统一误差下界，Gödel/自引用也未提供所宣称自预测horizon的完整归约。R37精确新增日界落Dec19不等理论已证。中心理论H，不用于Books或普遍不可预测性；重开限有限精度/误差量尺、预测器类别、完整量词与相符证明，不遍所有动力系统文献。

### [SLHF](https://arxiv.org/abs/2512.16626v1)

exact-v1§3–6/A.1–A.4/B/C实际必要域；raw likelihoodratio并非logratio KL无偏梯度，Leader漏随y变化的Follower KL/Follower符号亦不符打印目标，共享参数更新不继承独立tabular定理。R52中心H；HelpSteer/Qwen.5B与Tulu8B局部偏好收益不消IFEval61.92低于Leader71.71/DPO75.23，全部训练/二次生成费保。重开只真实目标/条件项/logratio/sign/stopgrad及相符实现证明，详[§26](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [PCML](https://arxiv.org/abs/2512.16733v1)

只原v1 PCML非后v4 MCQS；§2–5/7与四短proof实际核。需fully-observable可reset/revert simulator及可信有限抽象，MCTS-E分布/TV与S版support代理不混。Theorem1正文/附录sound-vcomplete不一，Theorem5只要求包含已见转移却排除额外support不成立；同effect-set也不保证各state概率相同。R62中心H，有限五/十run sampleVD与20query无新早停不证稀有effect全覆盖，过滤失败intent改变人口；[§35–36](../_sources/daily-20251220/REPAIR_20261114.md#351-251216733-pcml-6中心理论资格拟h)保独立反例、全费和精确重开，不用通用capability覆盖关闭。

### [NRGPT](https://arxiv.org/abs/2512.16762v1)

exact-v1§2–4/6/E.1/E.2：energy梯度形成共享权重parallel block、free-v受限eta分开；连续链式导数不能给有限步下降，PSD步长也可在一般二次能量使离散能量升高，有界非增不单独证state固定点/有限时冻结。R63中心finite-forward稳定性H；有限ListOps/Shakespeare/OWT及更多FLOPs/超参敏感反侧保，128M等参数OWT仍弱recurrent/deep，不由小模型MMLU子集授普遍优越。重开限ODE-v离散map/合法步长、状态收敛假设与对应实现，详[§35.2](../_sources/daily-20251220/REPAIR_20261114.md#352-251216762-nrgpt-6中心离散稳定性资格待sole核)，不自行补定理。

### [TTP](https://arxiv.org/abs/2512.16523v1)

§3.2/4.1–4.3：按 padding 前后图文相似度变化触发，低熵增强视图参与适配，融合前后分类读数；无参数写入不等免费或无误拒。三组 CLIP clean 精度均略退，检测准确率不是低误报率，未证明对整管线的自适应威胁有效。保多视图、梯度与回归费用，按 Ch72 区分输入资产变更与权重变更。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [Energy Scaling](https://arxiv.org/abs/2512.16531v1)

§II–IV：M2 与 Raspberry Pi 5 的单图分辨率扫描暴露内部 resize 上限；常驻语言模型与重载视觉模型不能横比。CPU/RAM 利用率积分不等 FLOPs 或物理能量；USB 功率采样及峰值也不自动给出能量积分。压缩斜率与长输出 RAM 有反侧，只采用网格及负载口径。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [Memory Bias](https://arxiv.org/abs/2512.16532v1)

§2–4：固定合成招聘历史经画像、query、召回候选和重排可改变曝光；去显式性别仍可能留 proxy，部分切片方向不同。这不是在线多轮记忆反馈，排名和相似性效用不是实际录用或能力真值。采用分阶段消费核验，计构造、检索与重排费。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [Code Obfuscation](https://arxiv.org/abs/2512.16538v1)

exact-v1 PDF p5–6/9/12–13/18：四语言 565 个正例的配对审计既有升也有降；目标识别与任意报告不同。人工看过转换不证明功能等价；只用正例不能估部署误报，小样本判级校准不替全量。仅采用防御性评价分母与失配边界，不提供变换或漏洞复现流程。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [NeedleWeb](https://arxiv.org/abs/2512.16553v1)

§3/4/7：663 题经同页三 claim、遮蔽与难度筛选构造，原 URL 或满足条件的有效替代页均可过。只验同页支持，不是外部事实核查或唯一性证明；抓取、渲染、切片和推理失利可能混在错答中。六系统工具并不等同，84 题限时专家结果不是全量人类上界。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [N3D](https://arxiv.org/abs/2512.16561v1)

§3/4/A1.3：估计深度反投影和伪框用于定位再问答，不是独立物理观测。数值容差、开放答案 judge 与投影或深度对齐 IoU 不等同真实三维；反射、拥挤漏检和较大模型局部反退都保留。计估计器、伪标与两阶段训练费用。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [KL-Regularized PPO](https://arxiv.org/abs/2512.16565v1)

首版 §2–4：forward KL 全局关系与 reverse KL 首版的驻点及局部速率严格分开；独立状态 softmax、正支持、含未来 KL 的精确优势及累计步长均是条件。不把后版全局结果倒填，也不把常见神经 PPO/GRPO 或采样罚项视为同一 oracle。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [CausalTune](https://arxiv.org/abs/2512.16567v1)

原 v1 Method/Setup/Comparison/Ablation：DINOv2/Mask2Former 配置上的层间软选频与低秩残差改变激活，不是冻结所有表示。中频只是假说，目标域阈值选择缺层，City/Night 及低通单独反侧不支持真实因果或驾驶安全；DCT/iDCT、训练及搜索均付费。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [SkiLa](https://arxiv.org/abs/2512.16584v1)

§3/4/6：27 个池化目标、联合投影与文本/门控训练是原实现区别；无新增外部观测，推理仍逐步生成。DirectSFT 的监督不等，VRWQA 70.5 对 69.3 为反侧，2K 强停非自主正确终止。Ch23 已具体承载辅助训练目标、部署去 teacher、自产 latent 的消费和非真值边界，不重写。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [MuonMVR](https://arxiv.org/abs/2512.16598v1)

§3/5/7 与 A4.1 相关证明：可直接修正 momentum，或先修正梯度再平滑；后者引入双历史。每步同样本的两点仍各求梯度；Assumption 5/8 的逐块界不是一般耦合目标的保证。124M 单 A100 结果有近持平切片，不代多 seed、真实总墙钟和通用神经网络率。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [Refusal Signal](https://arxiv.org/abs/2512.16602v1)

§3–5/9：均值 logprob 归一后的权重不等序列概率，重复 greedy 无独立样本，连续信号不是校准拒答率。WRMD 协方差口径未闭不采完整配方；选择后的拒答收益与过拒、代码等通用能力退步分验。不提供绕过方法，仅采用防御侧监督资格、行为回归和全部费用。 [必要证据与反侧](../_sources/daily-20251220/REPAIR_20261114.md#26-第六批十二项必要域齐slhf真实梯度证明触发)。

### [PrefixProbing](https://arxiv.org/abs/2512.16650v1)

v1 §3/4 与 A.1–2/B/C 必要域（R61）：回答似然是提示风险传感器，不是工具授权或输出安全。固定前缀缓存不能免请求注意力；4 A100 80GB、八模型五类数据的 3.3–15.4ms 是局部增量，跨模型转移和误拒漏报须重验，被识别的危险输入仍有危险输出。不提供诱发、复现或绕过流程。按 R86/91 仅将防御读口、缓存资格和独立 effect gate 写入 Ch72。

### [VERM](https://arxiv.org/abs/2512.16724v1)

v1 §III–V（R61）：一次任务级 MLLM 选姿态，融合已有 RGB-D 的正交渲染给动作头，误差代理决定是否细化。RLBench 17 任务、每任务 100 示范；均值 83.6≈3DDA 83.5，形状和插销任务明显反退；实机 FR3 八任务各 10 次不签可达或安全。全传感/点云/可能重选与控制验证计费。Ch26 仅写两类消费者和同观测限制，R91 实际核过。

### [GenEval2](https://arxiv.org/abs/2512.16853v1)

v1 §3–5/C.1–2（R29）：旧 553 项／八模型／多人评价和新 800 项模板集含单标的标签口径不同；净偏差不是 FPR。图文原子问题上的概率及其几何/算术聚合不是联合正确率，单一 judge/提示不总优，原提示和改写也不能混报。Ch66 新增生成器换版后重校、逐 atom 与人类排序分验；R91 实际检查。

### [NEPA](https://arxiv.org/abs/2512.16922v1)

v1 §3–4、Alg1 与 D/E 必要反侧（R35）：因果顺序的错位、目标停止梯度是该训练配方依赖而非普遍防坍塌证明。8 H100、batch 4096，长预训和下游训练均付费；双向与因果分类不可混报，MAE 对照及低线性读出限制“单结构足够”的解释。Ch23 只采用目标、梯度与下游可见性差别；R91 核过实际段。

### [StageVAR](https://arxiv.org/abs/2512.16483v1)

v1 §3–4/T1–5（R35）：当前尺度的投影和上尺度的近似缓存不是一项廉价动作；完整 SVD 制备可能比一次生成还贵。Infinity/STAR 在 1024²、3090 或 A100 80GB 的受限结果伴 GenEval/DPG、FID 等反退，强迫二选人评不证明等质。Ch24 仅写早保全、晚压缩与另计缓存，R91 核实际正文。

### [JustRL](https://arxiv.org/abs/2512.16649v1)

v1 §3–5/限制（R61）：两份蒸馏 1.5B，各 32 A800 80GB 约 15 天，DAPO17k 二元奖励与固定配置；近似 token 预算不是 FLOPs 或墙时，嵌套的长度/长度加 verifier 不能隔离 verifier 单因果。R86 核实 Ch33 已将简单 outcome-only 作为可验终点的基线，长度/熵等目标另验并保原回退；新负面结果留报告，不造重复写入。

### [XTC](https://arxiv.org/abs/2512.16512v1)

R29/R35 的精确 v1 必要域：统一 API 的后端不拥有相同的 pack、fusion 与循环优化；M4 Max 的预测相关不等实测排名，实验 CUDA 与 Aidge/未优化 C++ 不能替代 LLM serving 对照。R86 核实 Ch49 已有 scalar→virtual tile→memory-access 到实际 lowering、语义与执行身份及目标测量三者分责，保 XTC 局部对照和编译/搜索费，无新增书稿。

### [MEPIC](https://arxiv.org/abs/2512.16822v1)

v1 §3/Alg1/§4/T1–2/§5（R88）：文档块与请求的 padding 负责页边界，不证明 KV 相同。首页依请求当前上文重算，后续页近似共享，已有引用不回收；位置变换不恢复漏掉的跨块因果。Ascend 910B 64GB、Mistral 7B Instruct v0.3、四个 QA 集各 300；SQuAD 的总时延反退，News 和 Narrative 质量略退。占用只报 KV，端到端时延不报 TTFT，软硬件精确预算与置信未齐。Ch47 仅补页身份/回收差额及回退，R92 实际检查通过，不授精确复用或 SLO。

### [REGLUE](https://arxiv.org/abs/2512.16636v1)

精确 v1 §3.2–3.3/§4/C（R61）。冻结多层视觉特征经压缩和局部 VAE 投影相加，另有一枚全局 token 和三速度头；干净对齐目标另计。ImageNet256、SiT-B/XL、250 步 SDE；20 通道及部分浅层设置反退，较少训练步不是全链加速。Ch24 只写三类生成状态、冻结目标及费用，不授语义或像素无损。

### [DataFlow](https://arxiv.org/abs/2512.16676v1)

精确 v1 §4–5/7.7–8（R61）。键和支持范围可在执行前检查，但同键、图通过与样本可运行都不能签语义或副作用权限。18 个问法的描述评分与参考代码评分不同，难例退步，下游训练的部分 code/knowledge 劣于原模型。Ch81 只写 key 编译及复用资格，保合成、执行和独立回归成本。

### [MultiAgentGeometry](https://arxiv.org/abs/2512.16698v1)

精确 v1 §3–5/限制（R61）。多体均用同一更强 Gemini 解释器，和原单体不同；文字关系相似度不是几何真值，7B 在 MathVerse 反退，Gemini 多数任务单体优。Pass@3、判分及两模型均计费。Ch82 已明确角色能力分账、交接损失及同预算单模型基线，R93 核实该中心覆盖。

### [Plausibility](https://arxiv.org/abs/2512.16750v1)

精确 v1 PDF p5–14、18–19（R65）。单机构六位研究者、三轮改变题型与计分协议；可说明观察到的合理感、正确、深度和引用负担不同，不能作为随机化风格因果或普遍人群比率。Ch66 现有四格核错、真人信念与构念效度分别覆盖该中心。

### [CitySeeker](https://arxiv.org/abs/2512.16755v1)

精确 v1 §3–6/H/C.1/E.4（R65）。1257 测试路线，干预子集 650，35 步预算。距离提示不授目标可见，跨轮图非当前记忆；R2 有路径代价退步，论文的 nDTW 口径不作公共归一。Ch66 只写导航诊断的分支权限与总费，不由街景图推出可达或实际安全。

### [GinSign](https://arxiv.org/abs/2512.16770v1)

精确 v1 §2.2–2.3/§4–6/A.7（R65）。给定签名和实体常量表，先生成抬升逻辑，再选类型兼容实体；类型合法与模型检验不确认原意或实际环境。三个有限域，OOD joint F1 可低于 66，分片不等全表评分。Ch79 仅写位置绑定及独立确认，保训练与所有候选费。

### [KlingOmni](https://arxiv.org/abs/2512.16776v1)

精确 v1 §2.1–2.6/§3–5（R65）。MVL+LR 条件与带噪 query 读域不同；局部/交错窗口不证无限时因果。十步蒸馏不是同比等质墙钟，私有 GSB 样本不证真实物理，97% 未给出可移服务分母。Ch24 只写条件缓存何时成立，全部 PE、teacher 和重建费保留。

### [JARVIS](https://arxiv.org/abs/2512.15885v1)

精确 v1 §3.2/§4/A/D（R69）。视觉 encoder 先处理全图再 mask embedding，未隔绝目标像素，冻结 LLM 仍往投影传梯度。558k/665k 两阶段及多主干对照，OCR、MMVP 及部分空间切片退，完整训练和运行预算未证便宜。Ch23 只写可训路径和遮蔽权限。

### [VET](https://arxiv.org/abs/2512.15892v1)

精确 v1 §3–5/7.2–5/8/10（R70）。配置身份不是已执行证明，API 出处不是内部权重/事实真值。顺序、有界、信任方与时效仍是前提，作者明确未证完整尝试或活性；32 轮末端部分开销 7.89×/6.70×，不是完整服务基准。Ch72 仅防御性审计与 effect gate，不提供攻击或协议操作。

### [TabReX](https://arxiv.org/abs/2512.15907v1)

精确 v1 §2/3/6/B/C（R71）。无需人工参考表仍需原文和提取/匹配；相关性不能当事实置信。710 个来源，合成数与独立人标不可混，真实生成 Spearman 约 .39，参照方案在部分口径更好。Ch66 只写原文支持到结构化表的验收、回读和全部费用。

### [SA-RAG](https://arxiv.org/abs/2512.15922v1)

精确 v1 §3–6（R73）。传播在选定子图为 passage 提候选，图边不是事实；共用 activation 和负边不授精确全图收敛。MuSiQue/2Wiki 各抽 100，非同上下文预算，Gemma 部分对照退。R93 核实 Ch76 已承载有界关系传播、扩散后回读原 passage，与最终证据判定分离。

### [Unified Diffusions](https://arxiv.org/abs/2512.15923v1)

精确 v1 §3–6/B/E2–3/E7/F3（R78）。在相同干净分布与逐位置独立、仅依赖本地原符号的扰动条件下，可构造共享预测统计接口，不等现有网络已跨过程最优。先前从边际推路径不成立；本稿主附时间变换符号冲突，E3 混淆随机 one-hot 与其条件均值，有限 ELBO 不采。LM1B 受限实验及生成 PPL 不签语言真值。Ch24 仅写 E7 可用界与路径区别。

### [DSO](https://arxiv.org/abs/2512.15926v1)

精确 v1 §3–6/B2/D/A2（R79）。可调 activation 对模糊目标的公平代理与正常任务能力前沿，实际未施加 hard KL。Qwen7B-VL 高强度普通准确率与 MMMU 退，拒答变多的条件准确不等总效用；用同一 MMMU 人口选点非单独验收。Ch66 仅写强度、分母与训练/发布分责，不作实际招聘或普遍公平保证。

### [CityNav](https://arxiv.org/abs/2512.15933v1)

精确 v1 §3–5/7/App1（R80）。用当前同一街景另做定位调用，不是独立传感。四城各 100，150 决策及 2000 transitions 独立限制；基线逐项累加组件，不能把纽约增益全归记忆或定位。Ch79 仅写稀疏定位时钟与历史分责，图修剪、重访、API 及验证全计，真实定位/安全未证。

### [IC-SSL](https://arxiv.org/abs/2512.15934v1)

精确 v1 §2–5/A2/D/F8/H（R81）。构造在支持谱条件下取低分量再拟合类别 kernel，所需全批可见输入不同于单 query，非任意 Transformer 自动使用该程序。预提 VGG 的二类 episode 与合成流形不能推广原图或更省算；图槽与元训练仍付费。Ch8 写条件算法及其必要输入。

### [R4](https://arxiv.org/abs/2512.15940v1)

精确 v1 §3–5（R82）。姿态/对象描述与合并要各自保来源，三索引共返回对象记录，不授真实跨时刻同一实体或环境动力学。ERQA 与 LLM-Match 口径不同；五辅助 agent 的总探索不能从主路径较短扣除，部分只读时间退步。Ch77 写对象候选与同记录读口，物理验证仍外置。

### [AIE4ML](https://arxiv.org/abs/2512.15946v1)

精确 v1 §III–VI（R83）。权重装载、累加广播、层间内存 tiler 是不同节点；对量化参考 bit-exact 不是浮点无损。VEK280 性能来自 Vitis 周期精确模拟，VEK385 功能验证不是同等实板性能；满批输出间隔不是单请求时延。Ch49 只写计划和证据责任差异，未证端到端 SLO。

### [InsideOut](https://arxiv.org/abs/2512.16790v1)

精确 v1 §3/4/6（R89）。三份 Qwen32B AWQ4bit，单 A6000 48GB，保与删注释不等 token 位置保持；缺同范数随机方向，任务提示与设置不同。部分 Javadoc 翻译、raw/trim BLEU 或执行不一致，不授专属机制。Ch66 已分别要求 source edit、定位读数和独立功能验证。

### [CAFFE](https://arxiv.org/abs/2512.16816v1)

精确 v1 §3–7 必要域（R89）。从 CrowS-Pairs 1508 对造变体，人核的源数据不是每次输出的真值。LSA@.9 标得更多非更准，使用空对话、三模型、不同阈值和旧 METAL 比率不成同测；假阳性仍未知。Ch66 已覆盖语义保持、输出分母及实际公平效用分责，不采用检测器更准的中心宣传。

### [PhysBrain](https://arxiv.org/abs/2512.16793v1)

v1 §3.1/4/5：近 3M 多任务标签可检不可见／不支持／时序矛盾，并重试；和等量 FineVision 比也有预测、物体运动及操作切片反退。动作头重新适配，WidowX 四任务五轮与 8 H100 约22h 不证明无需机器人示范或现场安全。Ch26 只加入观察标签接口与动作验收分工。

### [ConflictRAG](https://arxiv.org/abs/2512.16795v1)

v1 §3–5：539 题／54 测试，Qwen/Mistral 7B；schema 轨迹有人核而总体类部分继承数据，文档支持、引用正确和拒答须分验。更强的类型标签非上界，Mistral 部分正确与引用反退。Ch76 只收三层监督，不授开放域真值、可靠拒答或在线权重仲裁。

### [GeoPredict](https://arxiv.org/abs/2512.16811v1)

v1 §3.2–4/5：训练以未来点定位局部 Gaussian／voxel 细化，另有点跟踪、几何训练与独立动作回归费。8 H20／b32／40k，表4局部-全局比较、模拟反退、三类实机各20试，不支撑完整净速或现场安全。Ch26 收特权监督位置与消费分工。

### [Tiny Recursive Control](https://arxiv.org/abs/2512.16824v1)

v1 §3–4/5.1：1.5M／RTX3080 上的受限振子，权重共享不固定模拟和多轮计算。未加权相邻改善求和只剩首末差，J0=0 无已证处理；无等算量或置信证明。Ch26 只记快慢状态与计算预算，不取其他应用或物理稳定性。

### [Prosody MI](https://arxiv.org/abs/2512.16832v1)

v1 §3–6/8：690 段、五折、20-run 测试 loss 选点，两估计器误差差无方向。真信息差一般为两个条件信息之差；即使给定音频可唯一得转写，额外信息也未必是韵律。模型容量不同且双通道非总胜，不采纯韵律 bits；Ch66 加通道构造、独立选型和归因条件。

### [Layer-Wise Attention](https://arxiv.org/abs/2512.16841v1)

PDF v1 II.E–H/III.A/IV/表3：外来分割经配准作为视觉预归一化偏置，区域外与文字仍可读。32²视觉网格、GPT2-small、8k、A10040G；有 no/soft/hard 对照，缺同预算固定宽度对照且部分形状口径不闭。Ch23 只收软偏置读口，不采临床或唯一归因。

### [LaMer](https://arxiv.org/abs/2512.16848v1)

v1 §3–6/C/D2：以跨 episode 回报训练反思，部署仅用上下文传递，不写参数。Qwen3-4B、N3×G8 对 G24 不是等时间，约两倍训练费用且部分单次跌、Webshop 原轨迹有反侧。Ch80 加时序信用；不假定可回滚、现场自治或真实交易效果。

### [Ridge Functions](https://arxiv.org/abs/2512.15987v1)

v1 §1/2.1–2.2/Thm8.1/Cor8.2：函数值小误差、激活 Lipschitz 和几何分离可约束函数近似；零权重方向可任换不改观察，未乘权的非线性不能保证方向可辨。Ch4 只收函数与参数身份边界；不采该方向推论或参数提取。

### [Time-Frequency Ridge](https://arxiv.org/abs/2512.15992v1)

v1 §1.1/4 Thm19/5：非零变换及带权条件才支持相应误差率，不能消去常数、维数与选窗口费用。1D/2D 两解析目标、10 seeds 和 100k epochs 不是一般任务，也不证明优化可达。Ch4 收先验、度量和存在性边界。

### [SNAC-Pack](https://arxiv.org/abs/2512.15998v1)

v1 §3–5/表1–3：VU13P/hls4ml 对照，24<25 cycles 却估计 140>125ns，LUT/FF 增而 BRAM 降；最终还共同改变剪枝与量化。Ch49 收多资源估计、产物身份和板上验证分账，不把综合估计当实板或全部加速。

### [DVS/APS](https://arxiv.org/abs/2512.16178v1)

v1 §3/4/表1–4：50ms同步输入，以相同目标训练，暗转亮 DVS 22.05 劣于 APS 21.36；筛选、不同切分及测试选型限制资格。EVA 非一般 R²，保训练、栅格化和全部复验费。Ch23 收双向域移，不授驾驶、控制或安全。

### [Rank-Based Zeroth-Order Optimization](https://arxiv.org/abs/2512.16200v1)

v1 §3/4.3/4.4：Thm1/2 步长仍需真实梯度内积和实值差，尺度含梯度范数；平均梯度平方不能推出 Cor4 (4.42) 的非凸全局值差。分值不变，R100 中心暂缓，不以排序方向或既有覆盖代结案。只在可由实际排序 oracle 取得的步长、完整查询费用与修正目标证明到达时重开。

### [ARMFlow](https://arxiv.org/abs/2512.16234v1)

v1 §4.1–4.4/§5、表2/4–6、§6：CNN-VAE 动作 latent 加因果 DiT，训练双路自产历史，线上响应只读已到条件。完整演员信号的离线任务、CAMDM 热启动/10 帧和四帧线上设定不相同；InterHuman BSCE FID 优于普通 rollout，但表2 多样性有反侧。Ch24 只收训练/推理历史边界，保 VAE、历史、CFG 与完整时延费用，不采实时或安全保证。

### [TextEditBench](https://arxiv.org/abs/2512.16270v1)

v1 §3–4/表3–4/§5：1196 案例的人 mask；合成以编辑后目标、实图以原图作 mask 外参照，不等同同一真值。Step1X Think 合成与实图 MSE 改变量方向相反；GPT-4o 的语境判分读额外信息，非独立真值。Ch66 收参照资格／OCR 与语境分责，保人工、生成和回归费用，不采排行榜或内部推理归因。

### [OS-Oracle](https://arxiv.org/abs/2512.16295v1)

v1 §3.2–3.3/4.1–4.2/5.1、动态对照和消融：Qwen2.5-VL7B 两阶段训练，738 项人核离线检查不等在线成功；拟议动作可重采且有 cap，另一 critic 反退，独立权限和实际 effect 必须另核。Ch78 只加可信快照后的前置建议；保标注、重试、服务全费用和后验核验，不采操作性攻击或执行安全保证。

### [EverybodyDance](https://arxiv.org/abs/2512.16360v1)

v1 §3–5/表1–2：以目标原帧离线区域与参考汇聚权重，推理仍读姿态和身份输入。约800训练片段、3200评估帧；FVD 不是逐人物身份率，更多层/更强惩罚非单调。Ch24 收训练配对与推理条件分责，不采现实身份识别或永续保持。

### [BoxQTE](https://arxiv.org/abs/2512.16386v1)

v1 §3.1–3.3/4.1/RQ1/5–6：受限决策树在有限区域下给定比例残余，两种测试时限 600s 与 3600s 不可互换，主报告去掉较严格置信门。Ch66 收审计支持、分母与超时；不采见证构造、规避、真实部署流量或公平保证。

### [Self-Referential GHN](https://arxiv.org/abs/2512.16406v1)

v1 §3–6：一条 head 产目标网络参数，另一条产后代扰动尺度，固定计算图、随机基、由外部 fitness 选择。CartPole 10 种子与 Lunar 3 种子、Ant 不达目标，不能拼普遍收益；缺同算量冻结尺度分支。Ch28 收提案生产者与选择分责，不采自主架构、目标或净效率。

### [SC2BA](https://arxiv.org/abs/2512.16444v1)

v1 VI-A/VI-D1–2：五试、默认32评价 episodes；paired 10M 与 mixed 2M、对手不同，8m 混合组早快但对固定 bot 的终点略低。Ch82 2512-08877 已具体承载训练/heldout 对手族和 policy 数、实际交互预算及终态反侧；不从此采现实对抗或控制。

### [KT](https://arxiv.org/abs/2512.16866v1)

v1 §3.3/4.3–4/5/6：按真实类别人工同序配对两流，学生终点非独立未来测试。强教师仍有 .169→.003 的类目反侧；四核 CPU 模拟非目标设备。R107 中心暂缓，仅在可验证的自然配对、类别错误控制、独立未来真值和无标签可观测停止条件到达时重开。

### [PolaRiS](https://arxiv.org/abs/2512.16881v1)

v1 §4–6：视觉扫描与接触几何两份资产，15 场景约350 demo，四种 DROID 模型、六对场景/50 sim/20 real；附加适配可退，真实侧权重身份未全部绑清。最弱相关 .81 不是绝对成功率；Ch26 收成对代理与训练分账，保全制备与验证费用，不能替实机或安全。

### [AdaSearch](https://arxiv.org/abs/2512.16883v1)

v1 §2.1/3–4/B2–3/C3：决策与新求解 prompt 分开；Qwen EM36.0 对38.1，少34–38%是总查数，不是逐次必要性。表格始终不查时若正类频率 .081，打印定义的 F1 应约 .150 非 .081；不采原精确 F1，需同版本口径或原代码解释。Ch76 只收问题级训练/消费接口，保不同资源与端到端费用。

### [LinkedOut](https://arxiv.org/abs/2512.16891v1)

v1 §3.2–4/4.3–5/5：离线仍生成 hidden，5.02s/视频与线上不同分母；在线局部有可观察缓存路径，Eq3 同一融合向量又开 gate 又依 gate，未给可确定输入亦未闭稀疏支持。R107 暂缓中心，重开限同版本独立入参或闭合求解、删 gate 匹配比较和实际存储/在线全费用。

### [MMRB2](https://arxiv.org/abs/2512.16899v1)

v1 §3–4/D：去易对和争议，交换展示并不增加独立 pair；四任务的偏好与推理正确口径不同。八候选固定组的实际选择另验，保部分无收益和评价器同源。Ch66 只收比较资格和真实候选选择，全部生成与复评分计费。

### [In-Context Algebra](https://arxiv.org/abs/2512.16902v1)

v1 §2–3/5–6/A2.1：16变量重新绑定、200比50事实的复制表现变化；单位元读出、消去组合和干预分责。受控小群，容量较小近随机，部分按测试选点，不认证自然路线唯一。Ch8 收临时符号和未见组合的判断。

### [Alchemist](https://arxiv.org/abs/2512.16905v1)

v1 §3–5/表1：轻 rater 由近似验证梯度更新，随后给最终模型抽样。15M FID16.20 优于30M的17.48，但 CLIP、GenEval 退。A800、恒 epoch 非同更新量；计代理、全库评分和训练，不采普遍净省。

### [MomaGraph](https://arxiv.org/abs/2512.16909v1)

v1 §4–6/表2–3/A1.2：现有视图与功能关系分别核，只有新观察后才允许对功能提案再判断；图不是控制器。测试1315、多选另有推理，+11.4为百分点，Tier2一组无提升。Ch26 只收任务图向动作消费者的交接。

### [Spurious Reward](https://arxiv.org/abs/2512.16912v1)

v1 §3–5：17.15 为两个目标期望绝对值之比不界梯度；低激活率仍有去剪裁先升再爆，难题也可无收益。Ch33 收代理、梯度和终局分责，不采伪奖励足够或移除保护。

### [DAP](https://arxiv.org/abs/2512.16913v1)

v1 §3–4/表3–6：代理筛标不是实测，截范围同时改预测与真值人口；GT 对齐后的相对误差不授米制。Ch23 收有效支持与数值读口，保数据、筛标和实际验证费用，不替代真实传感。

### [CCA](https://arxiv.org/abs/2512.16914v1)

v1 §3–7/表1–2：首分歧 token 非必关键，终答翻转是操作标签，不证明唯一原因。模板内实例拆分、同预算未配齐、无 mask 局部更好和旁任务反退。Ch29 收前置定位与后续冻结/验收，不采全能力保持。

### [GAR](https://arxiv.org/abs/2512.16917v1)

v1 §3–4/表4：切短片判别并聚合给策略，标签含 teacher 和终答代理。固定判别器 AIME25 40.4 低于 RL40.7；共同更新不能确保每片正确。Ch33 只收反馈分工，计判别、训练和所有采样。

### [AdaTooler-V](https://arxiv.org/abs/2512.16918v1)

v1 §3–4/表3–5/D：teacher 有无工具各8次形成问题级效用，正差时次数仍可获益、非最少工具规则。V*等局部对照不授权限或证据正确；Ch33 收训练代理与次数分账，保全部费用。

### [AuditDM](https://arxiv.org/abs/2512.16921v1)

v1 §3–5/表5：分歧与模型共识都不是真值，限定诊断人口不是自然错误率；RefCOCO/AI2D 的部分训练变体退。Ch66 仅收防御性证据与独立持出，不采构造攻击或复现。

### [WorldCanvas](https://arxiv.org/abs/2512.16924v1)

v1 §3–4/B.1/E：外观、位置与可见时段分别给生成器，出现率只数该出现帧，跟踪代理不认证消失或重现身份。约100试，旋转和遮挡失败保留，Ch24 只收生成控制和分母，不认物理状态。

### [CoVAR](https://arxiv.org/abs/2512.16023v1)

v1 III–IV/表II–V：两路各自投影再做联合 attention，分辨率和可选 refinement 不同。30步约4s和去桥反侧不授控制截止；Ch26 2606-06147、2610-18697 已实际覆盖两路可见性/求解共享与独立执行验收。

### [TurboDiffusion](https://arxiv.org/abs/2512.16093v1)

v1 §1–3：RTX5090、Wan2.2-I2V14B/720p作者所报4549→38s，另一480p/小模型非同条件；FastVideo 比较的稀疏和质量不等。Ch24 2510-02617 与2607-00712 已具体覆盖多轴预算与非单因子、质量退路；不外推无损或底层模块等同。

### [Dynamic Rank RL](https://arxiv.org/abs/2512.15973v1)

v1 III–VI：式9同一对角矩阵由秩1到10，主奇异值1.01、其余1，logits 增量 Frobenius 为3，所写谱范数和2.02（共同缩放略），不构成界；softmax 后另需证明。Wiki PPL24.7对23.4、作者 FLOPs 不等墙时。只在修正不等式／实际门、形状、SVD与质量/端到端证据到达后重开。

### [BRAID](https://arxiv.org/abs/2512.15959v1)

v1 §2/4–6/A.4：一模型产 Mermaid，一模型只作为 system message 读，未观察按边执行或限步；有返回修订建议，缺同信息同两调用文本对照。74.06 PPD 是省制图项的相对量尺，不等端到端同质量速度。只在真实执行轨迹与预算，或等信息、同费用的独立对照到达时重开。

### [TSOrchestra](https://arxiv.org/abs/2512.16022v1)

v1 §3.2–5/§4/C/D/E/F/H：SLSQP/三模型旧成绩与本轮披露的语言模块分开。R112 的 GIFT-Eval #52/#91 显示旧可用脚本无 LLM，榜单不认证实现或复现。近邻历史由线性单模型零误差满足 I_T>0，反驳一般严格正收益；SHAP 工具输入消融非真实因果。保窄接口、随机指标反侧与费用，重开限修正假设和同预算可核 agent、可行权重或独立解释证据。

### [Words to Wavelengths](https://arxiv.org/abs/2512.15971v1)

v1 §3–6/表6–7：配准 RGB/IR，5/10-shot、50轮、十种子，补标改变监督。表6 66.3 对57.7 非正文“约2点”，A100/640² 下完全监督的双谱27.9不等于单谱31.6或少样本实时时间。Ch23 收两路编码、类词与监督分责，不承诺新类别、应用安全或净速。

### [Sage](https://arxiv.org/abs/2512.16041v1)

v1 §2–4/A.1：六候选双向650×30；图一致和换序后仍可稳定排反，最小修订仅在同真实弱全序与同分母下是下界。同对重采先估众数，不能把集合覆盖当任意对单值 .97；保独立核验、换序与全部比较费。Ch66 只收结构诊断。

### [MMA](https://arxiv.org/abs/2512.16056v1)

v1 §3–6：在原队列保依赖、直接优先与跨 GPU staging，确实传完才释后继。AMD9654/8 H20/NVSwitch，约10MB以下不见同收益、1GB 245对53GB/s是拷贝；TTFT 与恢复不同行、NUMA和全部调度流量需分算。Ch54 收路径和 completion，不批准通用加速。

### [SBS](https://arxiv.org/abs/2512.16134v1)

v1 §3.2/4–6/表1：等待移到入口，按已就绪的副本与 chunk 派发；理想时钟不是无饥饿。H800/DeepSeekV3 不同有负载范围、长短批设和 decode 吞吐各验，不能相加代真实 P99。Ch56 只收错峰、恢复与双队列分账。

### [Perceptual Observatory](https://arxiv.org/abs/2512.15949v1)

v1 §3–6/表1：两域各约1000原图和15+15变体，非独立62k 条；Qwen7B 原图匹配较3B高，而风格变体更低，人核也非全覆盖。Ch66 2606-17423 已承载配对图变与标签条件分验、不可识别性；2604-08294 分粗读/精细和筛选支持，故不重写或签个人身份。

### [WeMusic-Agent](https://arxiv.org/abs/2512.16108v1)

v1 §3–5：旧任务 CPT 及先4+4 rollout 再解限制，改变人口与评分；.8奖励折扣、93%派生标签与25%测试调用不代表真实知识或服务费用。Ch76 AdaSearch 16883和Zero-RAG已具体分请求级双权限、冻结消费者与重校，保本篇任务证据，不采推荐效果。

### [LyAT](https://arxiv.org/abs/2512.15996v1)

[精确 v1 原件](https://arxiv.org/html/2512.15996v1)。v1 的连续随机过程证书依赖已知满行秩、初值／噪声和状态域；结论是跟踪误差与参数的概率最终有界，而非每条轨迹都收敛。Ch26 单独承载控制侧日志、理论证书和实际离散复核，单条仿真不能认证无限时域或现场安全。 书稿已由同一复核者 R121 按实际盘稿核对。

### [Multilingual Bias](https://arxiv.org/abs/2512.16029v1)

[精确 v1 原件](https://arxiv.org/html/2512.16029v1)。v1 的五种语言使用固定 GPT-4 翻译链；BBQ 显式答案与词联想的隐式构念有相反排序。Ch66 在翻译控制和本地独立评价之间新增两种测量的分母／构念边界；不采成员群体实况或语言因果。 书稿已由同一复核者 R121 按实际盘稿核对。

### [KalshiBench](https://arxiv.org/abs/2512.16030v1)

[精确 v1 原件](https://arxiv.org/html/2512.16030v1)。v1 从 1,531 项选 300 项，报告所选测试集的正例率 40.0% 与全池 42.3%；未验证彻底排除未来信息，也不把正文 26× 和计数互换。Ch66 在校准段增加外部事件结果与作答时点可见输入分账，不授权市场决策。 书稿已由同一复核者 R121 按实际盘稿核对。

### [LLM4Perf](https://arxiv.org/abs/2512.16070v1)

[精确 v1 原件](https://arxiv.org/html/2512.16070v1)。v1 的配置文档预剪枝与真实采样适配，以持出性能估计 RMSE 为目标，不是部署效率。Ch56 在配置估时与离线搜索间限定上游版本、负载与测量预算；正式 ICSE 后版不改本轮 v1 归属，另一篇 IEEE 页面受限而未复核。 书稿已由同一复核者 R121 按实际盘稿核对。

### [DeepOSets](https://arxiv.org/abs/2512.16074v1)

[精确 v1 原件](https://arxiv.org/html/2512.16074v1)。v1 的存在性条件含同一未知算子、网格覆盖、紧致性和连续性；集合聚合不能据此保证可训练或识别真实规律。Ch8 在多源任务与模块先验之间加入该可表示性边界。 书稿已由同一复核者 R121 按实际盘稿核对。

### [AV3DOD](https://arxiv.org/abs/2512.16077v1)

[精确 v1 原件](https://arxiv.org/html/2512.16077v1)。v1 先由二维视图产出词汇候选，再由三维表示出框；已匹配集合上的相似分数不等漏检率。Ch23 写入二维读口、三维证据和预制成本分验；不声明无标注或未见域泛化。 书稿已由同一复核者 R121 按实际盘稿核对。

### [GRAST-SQL](https://arxiv.org/abs/2512.16083v1)

[精确 v1 原件](https://arxiv.org/html/2512.16083v1)。v1 的 FK/PK 图是真实声明，另一类边则来自推断；较短连通路径不能恢复早期剪掉的字段。表中 precision .8337→.7010、BIRD EX 59.8→59.7，约束了净收益。Ch76 已接在 2511-00805 后，分别保真边、推测边和最终语义。 书稿已由同一复核者 R121 按实际盘稿核对。

### [SegGraph](https://arxiv.org/abs/2512.16143v1)

[精确 v1 原件](https://arxiv.org/html/2512.16143v1)。v1 §3–4/表4、6、7：同视角点和方向只约束图提案，易误合重复部件；FastSAM 降制备时长也损质量。Ch23 置于几何池化后，分跨视推断和实测点依据。 实际书稿由 R126 写后核验。

### [Initial Noise Adapter](https://arxiv.org/abs/2512.16219v1)

[精确 v1 原件](https://arxiv.org/html/2512.16219v1)。v1 IV/V/表III–VIII：直接反演往往比基础噪声退，筛选后学习适配与在线保真不是同一结论。Ch24 在基础分布再权重与请求内谱幅搜索之间落盘，分账制备、训练和去噪。 实际书稿由 R126 写后核验。

### [GMODiff](https://arxiv.org/abs/2512.16357v1)

[精确 v1 原件](https://arxiv.org/html/2512.16357v1)。v1 §3–4/表2–3：回归条件、增益图、旁路各有角色；感知与 HDR 失真可能反向，μ-law 损失非线性 HDR 误差。Ch24 纳入多曝光的生成与观测边界，不采通用速度或不可见细节真值。 实际书稿由 R126 写后核验。

### [DPDFNet](https://arxiv.org/abs/2512.16420v1)

[精确 v1 原件](https://arxiv.org/html/2512.16420v1)。v1 II–IV/表I–II：频率读口与时间可见性独立，不等所有轴都流式。长静音和低信噪比、指定精度设备实测及汇总分口径限定结果；Ch23 区分轴、时限与真实设备费用。 实际书稿由 R126 写后核验。

### [Emergent Bias](https://arxiv.org/abs/2512.16433v1)

[精确 v1 原件](https://arxiv.org/html/2512.16433v1)。v1 §3/表1–2：相同组协议出现两个误差方向；相对差受分母影响，兜底用最后角色的当轮输出而非固定投票。Ch82 讨论协议，量尺仍归 Ch66。 实际书稿由 R126 写后核验。

### [LLSA](https://arxiv.org/abs/2512.16615v1)

[精确 v1 原件](https://arxiv.org/html/2512.16615v1)。v1 §4–5/表1–3：粗池和层数、最终读取支集、核和全模型结果分验。训练局部加速伴随较差 FID；Ch14 纳入粗搜索与跨层归一边界，不采通用近线性。 实际书稿由 R126 写后核验。

### [Progressive Tandem](https://arxiv.org/abs/2512.16476v1)

[精确 v1 原件](https://arxiv.org/html/2512.16476v1)。v1 III–IV/表I–II：带 BN 教师的中间目标可支持局部学生，误差经串联不保证消失，AlexNet 有反退。Ch49 保存训练与实际权重/激活/舍入/累加分责。 实际书稿由 R126 写后核验。

### [VenusBench](https://arxiv.org/abs/2512.16501v1)

[精确 v1 原件](https://arxiv.org/html/2512.16501v1)。v1 §3–4/表5/§9：基础与功能的模型排序可变，框口径、语言和抽样不是同环境独立总体。Ch66 加静态分层，不从坐标准确推出真实状态变化、执行或安全。 实际书稿由 R126 写后核验。

### [ToolForge](https://arxiv.org/abs/2512.16149v1)

[精确 v1 原件](https://arxiv.org/html/2512.16149v1)。v1 的合成多跳和额外参考检查仅是受限训练对照。Ch78 2512-04535 已区分 gold 特权、纯模拟反退和真实执行验效；2510-06825 已分临时 typed schema/模拟 observation 和外部权限，无新执行身份。

### [PixelArena](https://arxiv.org/abs/2512.16303v1)

[精确 v1 原件](https://arxiv.org/html/2512.16303v1)。v1 §3.2 Eq1 的完美红色在打印式下会被分配给零点积的绿色；v2 同式，版本绑定 evaluator 缺失。保生成掩模这一观察，不采精确对照、涌现或无污染判断；待该 v1 评分器或书面勘误及同分母重测。

### [KOSS](https://arxiv.org/abs/2512.16723v1)

[精确 v1 原件](https://arxiv.org/html/2512.16723v1)。v1 的整观察窗 FFT 可依赖窗内后续样本；固定已观察窗结果可保，不能推逐步流式。式26非线性反馈未证明精确可结合，旧线性最优增益也不代之。保各实现费用和合成反侧；待可见域、复合条件和同设备同质量的递推对照。

### [Task Sequencing](https://arxiv.org/abs/2512.16871v1)

[精确 v1 原件](https://arxiv.org/html/2512.16871v1)。v1 III–VII：带保护的随机覆盖与不带覆盖的 NWOT 不是同一个训练人口，后者漏两域，式6/8掩码也不一致。Ch27 2606-17706 已分曝光、排序和退火，2601-05858 界定完整重访，保反例不重复写。

### [SNN Representation](https://arxiv.org/abs/2512.16872v1)

[精确 v1 原件](https://arxiv.org/html/2512.16872v1)。v1 §2–3/§6.4：在限定事件类里读顺序和联合历史，不能区分只改时钟间隔的序列。Thm3.7 的打印类与证明类不同，未采用错置的下界；Ch4 落有限表示与连接成本，不采训练可达或硬件效益。

### [PostBC](https://arxiv.org/abs/2512.16911v1)

[精确 v1 原件](https://arxiv.org/html/2512.16911v1)。v1 §3–6/D.1：有限 MDP 同状态/时刻混合可保局部动作候选；近似后验、真实状态访问和最终表现不随之保证，Can、Lift 有反退。Ch26 在价值 gate 后新增分工，R136 核了实稿和三维原分。

### [Consistent Subject Generation](https://arxiv.org/abs/2512.16443v1)

[精确 v1 原件](https://arxiv.org/html/2512.16443v1)。v1 §2–3/表1–2：完整正交基会使拟用于隔离的投影成为恒等，单向量投影不保证全语义；文本分可反退。等待实际有效秩、空／零向量支持及对应 evaluator 的正式释义和受控检验，不采用无损或身份结论。

### [DFF](https://arxiv.org/abs/2512.16468v1)

[精确 v1 原件](https://arxiv.org/html/2512.16468v1)。v1 II–III/V–VI：不同局部图可在汇池后相同，说明相似分不是底层因果；固定摄像人口分组与不同任务头另验。Ch66 新增四种量尺及回退，限防御性诊断，不采生成构造或现实认证。

### [4DPM](https://arxiv.org/abs/2512.16564v1)

[精确 v1 原件](https://arxiv.org/html/2512.16564v1)。v1 §2.5–6/§3/§4/§8：对整段回看，按空间和历史速度提议父体；尺度对齐和派生多视参考仅为受限衡量。Ch25 分开可信观察、遮挡依附候选和真实评估，保 precision 反侧与非实时。

### [FrameDiffuser](https://arxiv.org/abs/2512.16670v1)

[精确 v1 原件](https://arxiv.org/html/2512.16670v1)。v1 §3–5/F：首帧真实、几何材质外给，光照与外观是上帧代理；真前帧和自产输入不同，暗域/长片劣化。Ch25 在渲染继承中分几何来源和自产反馈，不外推环境转移或实时。

### [FlashPortrait](https://arxiv.org/abs/2512.16900v1)

[精确 v1 原件](https://arxiv.org/html/2512.16900v1)。v1 §3–4/表1–4：受控跳步提速但量尺回退，重叠融合、姿态条件与特征预测分开；截断余项及零分母未闭。Ch24 2610-26837 与2605-01725 已承载条件刷新、真算回退和时序反侧。

### [SFTok](https://arxiv.org/abs/2512.16910v1)

[精确 v1 原件](https://arxiv.org/html/2512.16910v1)。v1 §3–4/表1–4：首步无梯度预测进入重建，早期固定像素读出，后段另调。保同更新预算的得退、真实下游和全采样费用；Ch23 在码本训练处加入此接口，不等真实码率或全程无偏。

### [EasyV2V](https://arxiv.org/abs/2512.16920v1)

[精确 v1 原件](https://arxiv.org/html/2512.16920v1)。v1 §3–6/表1–5：mask 和可选参照另作条件；全量对照的拼接不普遍优于叠加，参考不同不保证评分更高。Ch24 区分拼接、模拟造对和未改区域的真实回归。

### [C-DGPA](https://arxiv.org/abs/2512.16164v1)

[精确 v1 原件](https://arxiv.org/html/2512.16164v1)。v1 §3–5/表5–6：OfficeHome双支86.5、仅条件86.2、仅边缘85.7，以表内勾选为准，边缘过重反退。Ch23 约束域差、伪标签类读出和独立真实标签，不采用普适风险界。

### [Abacus](https://arxiv.org/abs/2512.16581v1)

[精确 v1 原件](https://arxiv.org/html/2512.16581v1)。v1 §3–4/表1–3：原 Taobao GRU .6423 对单 Abacus .6422，BERT NEP .6170 高于原 .6077；三个种子不证明微差。Ch28 把全窗比例与局部时序分责，混合配置另验，不采确切计数或商业理解。

### [TreeNet](https://arxiv.org/abs/2512.16743v1)

[精确 v1 原件](https://arxiv.org/html/2512.16743v1)。v1 II–IV：四潜变量各熵编码，必须算每支 side information。60.40 kMACs/pixel 中 51.08 在解码，不能从计算量推出实际码长和墙时；Ch23 已加真实码流和两端分账。

### [Hidden Biases of Flow Matching](https://arxiv.org/abs/2512.16768v1)

[精确 v1 原件](https://arxiv.org/html/2512.16768v1)。v1 §3–4/附B.2/B.4：命题 2 的正文否定词写反，证明要求反对称和为零；同高斯源和时间系数的直线族是特例，不外推终点 OT。Ch24 纳入可证判据，尾界限固定样本及 T<1，不采记忆或跑速保证。

### [AcademicGraph](https://arxiv.org/abs/2512.16661v1)

[精确 v1 原件](https://arxiv.org/html/2512.16661v1)。v1 §3–5/7：1000子集图 .24% recall@10 对 hybrid 47.43%，100组重排不能直接同比分数。Ch76 2511-19648 与2511-10240 已确述剪枝及重排不能补回缺边和漏召回；引文匹配不是事实验证。

### [Polyharmonic Spline Packages](https://arxiv.org/abs/2512.16718v1)

[精确 v1 原件](https://arxiv.org/pdf/2512.16718v1)。v1 PDF pp4–7/11–19：每包保核、分解及输入到地标矩阵；固定系数和地标的输入微分不含重新求解。Ch5 落条件、log0 与低维假设，没有实际训练或 benchmark 可证规模／精度。

### [TODSynth](https://arxiv.org/abs/2512.16740v1)

[精确 v1 原件](https://arxiv.org/html/2512.16740v1)。v1 §3–4：三路条件和早期任务反馈的有限对照，表4下游 mIoU升而 FID可退；式12印为梯度等于损失，不采用方向或普适结论。Ch27 保制备、独立真实留出与全费，不采领域应用。

### [Ev-Trust](https://arxiv.org/abs/2512.16167v1)

[精确 v1 原件](https://arxiv.org/html/2512.16167v1)。v1 §3–4/附D：固定模拟主体上测试，局部稳定有可识别评价、未来回报和严格优势条件。Ch82 实际加拒绝/完成、建议来源及授权分责，不把模拟合作或声誉作现实决策。

### [KineST](https://arxiv.org/abs/2512.16791v1)

[精确 v1 原件](https://arxiv.org/html/2512.16791v1)。v1 的关节重排与双向扫描在受测窗分开位置和速度误差；复杂体态、分支反退和等完整时延仍有限。Ch23 区分联合时序与当前帧可见性，不采实际动作。

### [Single-View Shape Completion](https://arxiv.org/abs/2512.16449v1)

[精确 v1 原件](https://arxiv.org/html/2512.16449v1)。v1 §3–4/表2–3：三类中可提网格率上升，但对照在成功人口的 Chamfer 更低；所测消费样本小，端到端4–5秒对2–3秒非等价输出。Ch25 把失败人口纳回，不采未见表面为真。

### [Make-It-Poseable](https://arxiv.org/abs/2512.16767v1)

[精确 v1 原件](https://arxiv.org/html/2512.16767v1)。v1 §3–5/表1–2：已有几何绑定 .45s 对 .59s，真权重另是消融参考；对新面全 latent 监督反退。Ch25 保拓扑、未知面和局部变换的独立资格。

### [FlowDet](https://arxiv.org/abs/2512.16771v1)

[精确 v1 原件](https://arxiv.org/html/2512.16771v1)。v1 §3–4/表1–2：匹配部分骨干／训练／提案可见局部 AP 增益，形式阶数高的积分器会慢或失败。Ch23 分候选、求解和验证，不采普遍速度或端到端应用。

### [DenseBEV](https://arxiv.org/abs/2512.16818v1)

[精确 v1 原件](https://arxiv.org/html/2512.16818v1)。v1 §3–4/表1–5：各数据和尺度须分账，部分较大对象反退，历史队列与当前评价不同。Ch23 只写共同网格生成、上限与误删，动作和时延不采。

### [OpenTouch](https://arxiv.org/abs/2512.16842v1)

[精确 v1 原件](https://arxiv.org/html/2512.16842v1)。v1 §3–5/表2：5→20帧视频对触觉 R@1 5.77→8.49%，加姿态另有信息，轻编码与预训大编码共改多个变量。Ch26 记录各传感时钟、对照和全费用，不批准替代真实触觉。

### [Gaussian Head Avatar](https://arxiv.org/abs/2512.16893v1)

[精确 v1 原件](https://arxiv.org/html/2512.16893v1)。v1 §4–6/表1–2：107.31 FPS 属指定渲染口径，未覆盖全部前置；更快的直接空间形变在其它量尺退。Ch25 只采用局部更新和真实多视验证，不作真实身份结论。

### [ReinforceGen](https://arxiv.org/abs/2512.16861v1)

[精确 v1 原件](https://arxiv.org/html/2512.16861v1)。v1 §5–6/表1–4：重规划的局部对照不等特权终止上界，比较组示教和 rollout 预算不同。Ch26 用真实入口/出口和全任务分母定位组合失败，不采设备流程。

### [RePlan](https://arxiv.org/abs/2512.16864v1)

[精确 v1 原件](https://arxiv.org/html/2512.16864v1)。v1 §3/5/附F：重叠处多个提示仍共同可读，框错、格式错与目标保持是不同层。Ch24 2509-12046 与2510-24133 已实际承载非硬隔离、规划和独立生成/重排，保有限编辑证据不写。

### [Sceniris](https://arxiv.org/abs/2512.16896v1)

[精确 v1 原件](https://arxiv.org/html/2512.16896v1)。v1 IV–V：限定场景、单 L4 压测的524288项含113820无效，约20GB，不把热启吞吐写作同配冷启。Ch25 承载场景图拓扑复用与验收费用，不采实物资格。

### [VIVA](https://arxiv.org/abs/2512.16906v1)

[精确 v1 原件](https://arxiv.org/html/2512.16906v1)。v1 §3–4/附E：有限专家人口，快运动和去除失败；各阶段同时改变数据和评分。Ch24 2511-14760/2603-17989 已拆联合反馈、原片保留与动态反退，不重写。

### [EgoMAN](https://arxiv.org/abs/2512.16907v1)

[精确 v1 原件](https://arxiv.org/html/2512.16907v1)。v1 §4–5/表1–3/附H：best-of K 由参考挑选，支路 FPS 不是整链；粗腕状态不到真实操作。Ch26 采用训推条件核查及候选与真实回归分责。

### [SceneDiff](https://arxiv.org/abs/2512.16908v1)

[精确 v1 原件](https://arxiv.org/html/2512.16908v1)。v1 §3–6/8.2：对齐帮助变化检测，但点入框不等全对象召回；相同物互换在此设置不可识别。Ch25 落配准、变化候选、可信标签和净费用分验。

### [StereoPilot](https://arxiv.org/abs/2512.16915v1)

[精确 v1 原件](https://arxiv.org/html/2512.16915v1)。v1 §4–5/表1–3：两种相机关系分别条件，81帧约11秒非直播，多个对照未等预算。Ch24 在显式 warp 旁保直接生成替代、真实几何及完整费用验证。

### [DVGT](https://arxiv.org/abs/2512.16919v1)

[精确 v1 原件](https://arxiv.org/html/2512.16919v1)。v1 §3–4/表2–3/5–6：不显式输入标定并不清除相机/尺度训练先验；KITTI pose反退，分轴与位置编码共改。Ch23 落点图/摄像位姿分验，不采实际驾驶。

### [DeContext](https://arxiv.org/abs/2512.16625v1)

[精确 v1 原件](https://arxiv.org/html/2512.16625v1)。v1 §5–6/表1–3：指定编辑器代理和参考张数不等同信息；未实证合法用途误损或同意。Ch72 只记防御验收与独立许可，不采保护构造或绕过。

### [Activation Watermark](https://arxiv.org/abs/2512.16658v1)

[精确 v1 原件](https://arxiv.org/html/2512.16658v1)。v1 §4–5：被选图像的激活不是独立模型样本，限定分类器/干净分布；Ch72 2510-06738/2512-03620 的白盒谱系和2512-00094的双负对照已承载实际边界。

### [Inpainting Detection](https://arxiv.org/abs/2512.16688v1)

[精确 v1 原件](https://arxiv.org/html/2512.16688v1)。v1 §0.3–5/表3–6：不同来源、编辑样本及后到生成器不可同分母，部分接近随机。Ch66 2512-04969 已明确分排名/误报、全合成/局部编辑及人口覆盖，不采操作内容。

### [Closed-Loop Scenario Evaluation](https://arxiv.org/abs/2512.16055v1)

[精确 v1 原件](https://arxiv.org/html/2512.16055v1)。v1 II-D/III：实物观察对作者合成感知的 mAP37.93/18.46；模拟压力 PDMS 的两组回落不等真实事故。Ch25 2610-33565/2610-29435 已承载真实与合成读口、压力边界及独立对照。

### [Private In-Context Evaluation](https://arxiv.org/abs/2512.16059v1)

[精确 v1 原件](https://arxiv.org/html/2512.16059v1)。v1 §4–6/附C：当前仅受控单轮；小模型读数低可能因审计灵敏度低，不代表保护更强。Ch72 2605-21938 与2509-10932 已承载上下界与真实预算/效用分责，不用本数据签多轮或全生命周期，无查询细节。

## 5. 缺口与下一步

**可执行待办：无。** 以下为本窗终态保留项，保留明确的定点重开条件；不支持本窗正面证据、Books、无遗漏断言或性能／安全保证。

### 日期、历史来源与外部原件

- 旧日期原件：[154 项联合界](../_sources/daily-20251220/DATE_BOUNDS_20261114.json)中 39 项均落 Dec22，另七个跨界最早界已排除 Dec19；不恢复窗外日期。可能含本窗的十份跨界身份是 `2512.16962/.16963/.16970/.16978/.17796/.20660`、`2601.02380/.02381/.02382/.03265`；R41/R45 分别保存仓库、出版社、机构库和论坛的实际停止。版本标题、repo created、当前页、会期或人机验证壳不证明当时存在同正文；仅同版本公开日期或可核正文公告到达时重开对应项。
- 新增日期原件：[123 项联合界](../_sources/daily-20251220/EXTRA_DATE_BOUNDS_20261114.json)中的 26 个跨界身份逐项保留，读过精确 v1 的具体说明，按 R51 只恢复具名线索，不以共同失败把日期判零。关键例是 [LLaDA2.0 固定原稿](https://github.com/inclusionAI/LLaDA2.X/commit/5790d40b74f3cf9c8a4292ed51255b9bdb1b63ed)文字匹配但 commit 不证公开，[MobiMem 历史 README](https://raw.githubusercontent.com/IPADS-SAI/MobiAgent/702022a81f270c5cdfd17924a4d87013dc1f83cc/README.md)只证模块，[LVP 项目页](https://scenerepresentations.org/publications/large-video-planner/)的 Dec20 未绑定初版，以及 ClarityEthic 原页只见月份、LOOPRAG 精确原页 403、15791 Springer 正式发表在 2026 年。其余无具名更早正文线索不猜路径，若具备同身份公开日或有效有限原件组合，仅重开当条。[日期核查 R41/R45/R51/R94](../_sources/daily-20251220/REPAIR_REVIEW_20261114.md) 保留各自权限和未采用原因。
- 五个已落界但未列候选的身份：16814 [GraFT](https://proceedings.mlr.press/v267/english25a.html) 窗前 PMLR 同核心、16144 [INTELLECT-3](https://www.primeintellect.ai/blog/intellect-3) Nov26 已发核心，此两项未见新差额；16904 与既有 Meta 同身份，不建立 Dec19 实质新事件；16843 [LLMCache 登记字段](https://api.crossref.org/works/10.1109/ISED67359.2025.11405274) 与16855 [TOGGLE 登记字段](https://api.crossref.org/works/10.1109/ICCAD66269.2025.11240962) 有窗前 print、online 缺失且原入口明确验证停止。后两项仅在同题公开正文或重要修订到达时查受影响身份，不重试或绕过。
- 机构历史恢复未闭：OpenAI Research 旧必要段、Anthropic 通用 Research 历史（Bloom/AO 两原作者事件已证）、Google Publications 历史与不可变的原 Scope 快照、Hunyuan 2025目录及 Video1.5 三 patch 的公开资格（已取得的代码层不失效）、Meta 四水印的新事件资格、Seed 旧 card 和论文必要段、MiniMax 独立 Agent 2025 列表。按 §2 对应入口的停止，只接受官方历史列表、不可变发布原件或确切原始事件/card；不补取整站，不从空壳或时间戳宣布零新增。Qwen 精确原件已取得，不为 CSR 壳重做已证层。

### 中心结论暂缓

24 个家族的原件、反证和重开证据逐项见 §4。只在下面窄层发生变化时恢复，不索整个新版本或全域复现：

- **协议与评价：** PKUS 的返回接口保密及撤回条件；Learning to Wait 的同预算等待/历史及真实延迟对照；DualGuard 的独立恶意标签；AlignMerge 的真实二元标签和去重；AMusE 的明确训练/评价隔离及奖励路径；QuadSentinel 的可复算验证器及独立状态标签；UralicTranslate 的逐请求／拒答分母；Prompt Injection Defenses 的独立测试与实际指标方向；DVIA 的条件增益而非边缘差。
- **推导与实现：** TSLT 的相容采样与残差；SRMU 的激活值域、构图时钟和实算；Computational Self-Prediction 的量词和误差门；SLHF 的目标、符号及梯度一致；PCML 的 sound/complete 与支集概率前提；NRGPT 的离散更新界；Rank-Based ZO 的仅排序可用步长及目标证明；Dynamic Rank RL 的可检误差界与端到端。
- **实际任务与时间支持：** KT 的自然配对与独立未来标签；LinkedOut 的确定门控输入；BRAID 的真实执行或等信息对照；TSOrchestra 的可核同预算语言编排、可行权重和独立解释，[旧基线 #52 与差额 #91](https://github.com/SalesforceAIResearch/gift-eval/pull/91)不证明作者榜单归因；KOSS 的流式可见读口、反馈可复合性与同设备同质量对照。
- **视觉量尺：** PixelArena 的 v1 评分器、正式勘误和同分母重算；现版同式、代码入口明确停止，不绕行。16443 主体一致性的 SVD 有效秩、空／零向量和独立语义核验不足，不能以局部相似分代替。

## 6. 复核

复核者：sole `01a1d9fd-fade-7d43-a91e-0ecc96ce3fc9`；作者 `01a1d9fd-fb85-7301-9445-c21953b5ac29`。
结论：通过
[本轮独立记录](../_sources/daily-20251220/REPAIR_REVIEW_20261114.md) R141 已对照实际六部分整稿独立通过，R1–R139 的分批独核对应实际来源、末页和正控、联合日界、具体准入和评分、必要证据、Books 处置及实稿。已确认136项实际写后核对、30项具体覆盖、24项中心争议隔离；并非逐篇全文、全版本、全部明确排除或全网来源均复验。原四项沿用各自未变的实际证据：[Feynman/原报告](../_sources/daily-20251220/baseline-before-supplement-20261015.md)、[Newton 的10月复核](../_sources/daily-20251220/SUP_INDEPENDENT_20261015.md)及[10月整日接纳](../_sources/daily-20251220/ROOT_REVIEW_20261015.md)只说明原范围。实际保存及本地引用、V3 和限定工作树检查见[作者记录](../_sources/daily-20251220/REPAIR_20261114.md)；机器校验不代完整独立复核，未复现或部署。

排除复核按来源、主题和具体理由分层：有界相关标题的63份完整题摘中核16项明确不准入（R20/R23，R25 仅澄清含糊潜力）；主题的96份完整题摘中核18项明确不准入，另定点恢复15791仍缺公开日证（R27）。34条明确范围外标题只是导航层理由，不作为题摘或必要证据已读。未变旧证据按其记录的分层范围复用，不宣全部190份旧完整题摘或全分类均独立复核。
