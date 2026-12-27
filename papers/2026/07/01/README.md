# Daily Research — 2026-07-01

**规范：** V3
**窗口：** 2026-06-30T09:00:00+08:00 ～ 2026-07-01T09:00:00+08:00
**补充窗口：** 2026-06-30 ～ 2026-06-30
**冻结候选日期：** [补查前原报告](../_sources/daily-20260701/baseline-before-supplement-20261106.md)
**窗口说明：** 按用户“保留已有候选日期、评分和旧小时窗，只补遗漏”授权；新增按前一北京时间自然日核查，原14候选及有效证据不搬移、不重Methods。启动原稿见[真实baseline](../_sources/daily-20260701/baseline-before-supplement-20261106.md)，本轮记录见[补查依据](../_sources/daily-20260701/SUPPLEMENT_20261106.md)。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-06T15:57:39+08:00

## 1. 结论

本轮范围已收束并冻结：当前62个唯一材料家族＝原14＋新增48。仅新增层的Books结果为8处窄整合、31项具体已有覆盖、7项仅报告、2项中心普遍保证隔离；48项均完成相称的必要审阅，隔离的保证不作正面证据。原14的时间、评分与有效§4逐字保留，不与其历史5I/9NC重新相加。七主题11页/487身份与官方相关标题片只作发现导航，不是当天新论文数或逐项关闭队列；13机构按当前每日清单处理。本轮独立R29 DAY已通过，普通研究与Books待办为0；完成稿真实保存后由同一reader实际FINAL读回，旧完成声明不替本轮验收。

以下两段保留旧小时窗的历史结论，609/41/14只属旧层，并非本轮导航/候选统计。

本窗复用并核实 609 个去重 arXiv v1 身份；逐条先读标题、含糊项再读完整摘要后，14 个材料家族通过当前贡献门槛。旧恢复队列共有 41 项，其中 27 项因规范/可访问性应用、通用工作流、社交平台审计、普通领域路由或仅重复已有 Agent 组织方式而转为 pre-denominator closure；不是因审阅成本删候选。

真正的主线集中在五类约束变化：安全不能只看 attack success，还要计量 fidelity；训练和 Agent 状态需要可撤销或可归因的 owner；长上下文 KV 由固定预算转向可恢复的分层表示与估计误差；speculation 必须保留 target/commit authority；多模态 workflow 需要同时管理控制流、数据流与执行流。14 项均已完成与其评分相称的原始版本审阅。5 项历史 `Integrate` 已在 Books 正文找到真实承载位置，其余为已有覆盖，不新增重复文字。

旧报告将Anthropic两项贡献前关闭；本次依据具名评价纠错与安全边界变化窄重开：Sonnet Jun30 Changelog修正BrowseComp协议，Fable披露classifier/fallback与severity提案。两项已进入当前候选，不继承旧N；分别已有覆盖/仅报告，不重无关systemcard或Jul2后续。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方RSS原件](../../06/_sources/daily-20260627/RAW_ORG_OPENAI_RSS_20261105.xml)仅解析Jun30 BJT及两侧日期：当日adoption、GeneBench-Pro/cases、core-dump四条；完整核心/范围判断见补查依据，未把全feed转队列 | 已检查 | 无；只授约定RSS/Research入口覆盖 |
| SRC-ANTHROPIC | Research七team原目录在Jun30前后已跨界；[Models目录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260701/SUP_ANTHROPIC_MODELS_20261106.html)Jun30 Sonnet5/Fable5两项。原前N因具名评价纠错/classifier与严重性提案窄重开；不扩Jul2后续详情 | 已检查 | 具名纠错已有覆盖、severity提案仅报告；当前Jul1 update与Jun30主张分开，不倒填Jul2 |
| SRC-GOOGLE-AI | [Research六月目录](../../06/_sources/daily-20260627/RAW_ORG_GOOGLE_JUNE_INDEX_20261105.html)12项无分页，Jun30 TabFM/heat；DeepMind page2十一June卡日字段已核，最邻近Jun30 16:00UTC实为Jul1 BJT，不移日 | 受阻 | Blog目标片已检查；Pubs当前只有year-level filter，Jun30日级历史段未恢复，不授零论文 |
| SRC-META-AI | [Blog1/2原件](../../06/_sources/daily-20260627/RAW_ORG_META_BLOG1_20261105.html)及[实际2026 year/page2目录字段](../../06/_sources/daily-20260627/ORG_IAB_ROOT_20261105.md#meta-publications--year-filter与实际第三页目标切片)：Jul3→Jun29→Jun5跨Jun30，12卡已到footer | 已检查 | 只授实际官网目标切片，不授全渠道首次公开保证 |
| SRC-QWEN | [真实Research目录字段](../../06/_sources/daily-20260627/ORG_IAB_ROOT_20261105.md#qwen--目标切片已读取)，实际load-more一次10卡，Jul21→Jun23→Jun16跨Jun30后停止；未展开更旧项不作全站断言 | 已检查 | 无约定切片缺口 |
| SRC-DEEPSEEK | [News/Research原件](../../06/_sources/daily-20260627/RAW_ORG_DEEPSEEK_NEWS_20261105.html)：动态Sep10→Apr24，研究Jun24→Feb25，首10条已越Jun30，停止于更旧“查看全部” | 已检查 | 无约定切片缺口 |
| SRC-MOONSHOT | [当前Kimi Research原件](../../06/_sources/daily-20260627/RAW_ORG_KIMI_CURRENT_RESEARCH_20261105.html)19项至2024、无分页，Jul16→Apr20跨Jun30；旧platform blog只至2025不能代证；Code0.20.3 Jun30的rg/gitignore/partial-warning与malformed-arg schema fallback均按实际版本语义贡献前N，不把partial/fallback当搜索完备或工具成功 | 已检查 | 无约定Research片缺口 |
| SRC-TENCENT-HUNYUAN | [官方all-list实际AX原字段](../../06/_sources/daily-20260627/ORG_DISCOVERY_20261105.md#8-src-tencent-hunyuan)13条至footer，无下一页；Jul6→May21跨Jun30。HTTP shell不代替该动态列表 | 已检查 | 无约定Research片缺口 |
| SRC-ZAI | [Research全部/时间排序原件](../../06/_sources/daily-20260627/RAW_ORG_ZAI_RESEARCH_20261105.html)，首15条Aug14→Jun16→May20至2025Dec，已跨Jun30才停止“查看更多” | 已检查 | 无约定切片缺口 |
| SRC-BYTEDANCE-SEED | [Publications原件](../../06/_sources/daily-20260627/RAW_ORG_SEED_PUBLICATIONS_20261105.html)Newest/oldest page1/13、20卡：Jul1 MSQA→Jun30 Seed2card→Jun19；五Blog主题完整当前片均已跨Jun30，未扫247篇全目录 | 已检查 | Seed2card完整AB/官方日期已独核，能力/评价诉求未具体化机制或盲点，N；非按card标签排。MSQA仅窗外线索 |
| SRC-BAIDU-ERNIE | [官方Blog page1原件](../../06/_sources/daily-20260627/RAW_ORG_ERNIE_INDEX_20261105.html)最新May9至2025Nov，目标Jun30已晚于最新；下一页2/2仅更旧，停止page1 | 已检查 | 无约定Blog片缺口 |
| SRC-XIAOMI-MIMO | Paper8条Jun29 MOPD→Mar13；[More展开15条目录字段](../../06/_sources/daily-20260627/ORG_IAB_ROOT_20261105.md#mimo--more实际展开但blog日期不能凭目录补造)，raw route/frontmatter和具名iframe原件分别核Jun10/Jun8/May30、Apr/Mar/2025Dec，不借Paper日签Blog日 | 已检查 | 仅授有日期原字段/具体家族；无日期Flash展示页不授当日零发布或历史逐字保证 |
| SRC-MINIMAX | [英14卡](../../06/_sources/daily-20260627/RAW_ORG_MINIMAX_EN_20261105.html)/[中15卡](../../06/_sources/daily-20260627/RAW_ORG_MINIMAX_ZH_20261105.html)Jul31→Jun9→Jun1跨Jun30；Agent当前10链接及文档索引只到Sep19 | 受阻 | 当前Blog目标片已查；旧Agent Tech Blog的Jun30历史段未恢复，明确隔离、不授零项 |
| SRC-ARXIV | [七主题11页原登记导航](../_sources/daily-20260701/SUPPLEMENT_20261106.md)在Jun30 BJT注册窗，MODEL4/MULTI2其余各1页均到meta末页；公开日另逐候选核精确v1/官方规则/同DOI findable登记联合界。另在[官方历史分类片](../_sources/daily-20260701/SUP_OFFICIAL_TITLES_20261106.json)仅浏览ID28325–30645邻域相关标题；已成功页与[有限补片](../_sources/daily-20260701/SUP_OFFICIAL_TITLES_EXTRA_20261106.json)保原URL/HTTP/分页，未扩全月逐篇 | 受阻 | 主题导航与具名候选已闭合；仅AI尾页skip4000、CV尾skip2000、RO/MA及IR指定canonical片429/超时，局部可读不替完整日公告。28351/28385必要日期跨日另隔离，不授无遗漏 |

本窗由 RaBitQCache 触发其作者仓库定点核查；代码只支持公开 artifact 身份，不冒充性能复现。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Security–Fidelity Tradeoffs](https://arxiv.org/html/2606.30783v1) | 2026-07-01T08:00:00+08:00 | 防注入评价必须同时度量 security 与 fidelity；`3+3+3=9` | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Revocable Learned State via Process Sidecars](https://arxiv.org/html/2606.30788v1) | 2026-07-01T08:00:00+08:00 | 把可撤销私有学习状态从公共权重隔离；`3+2+3=8` | 深入完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Predictable GRPO](https://arxiv.org/html/2606.30789v1) | 2026-07-01T08:00:00+08:00 | 用受限闭式动力学解释 group size 与训练轨迹边界；`2+2+2=6` | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [When Calibration Rankings Reverse](https://arxiv.org/html/2606.30814v1) | 2026-07-01T08:00:00+08:00 | 校准比较需控制 accuracy，否则模型排序可翻转；`3+2+3=8` | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [When Does Learning to Stop Help?](https://arxiv.org/html/2606.30852v1) | 2026-07-01T08:00:00+08:00 | early-exit 收益取决于轨迹结构、错误容忍度与 probe/re-prefill 成本；`2+2+3=7` | 深入完成 | 已有覆盖：`INFER-DECODE`，[Ch44](../../../../books/part-05-inference-system/44-decode.md) |
| [RoPoLL](https://arxiv.org/html/2606.30931v1) | 2026-07-01T08:00:00+08:00 | judge 聚合需要显式污染模型与鲁棒边界；`2+2+2=6` | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Omni-Flow](https://arxiv.org/html/2606.31093v1) | 2026-07-01T08:00:00+08:00 | 多模态推理把 workflow、tensor/KV identity 与执行计划统一成三层 owner；`3+3+3=9` | 深入完成 | 已有覆盖：`INFER-SGLANG`，[Ch51](../../../../books/part-05-inference-system/51-sglang.md) |
| [SeKV](https://arxiv.org/html/2606.31145v1) | 2026-07-01T08:00:00+08:00 | KV 从二元保留/驱逐扩展为 query-adaptive resolution 与可恢复层级；`2+2+2=6` | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [BlockPilot](https://arxiv.org/html/2606.31315v1) | 2026-07-01T08:00:00+08:00 | input-aware block policy 调整 speculative depth，但 target 保持验证权；`2+2+2=6` | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [RaBitQCache](https://arxiv.org/html/2606.31519v1) | 2026-07-01T08:00:00+08:00 | 低比特无偏 proxy 支持 attention-mass Top-p，并暴露索引扫描与不规则执行成本；`3+2+3=8` | 深入完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [MemLearner](https://arxiv.org/html/2606.31734v1) | 2026-07-01T08:00:00+08:00 | 视频世界模型的读取策略随帧与 denoising timestep 变化；`2+2+2=6` | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [TRIAGE](https://arxiv.org/html/2606.32017v1) | 2026-07-01T08:00:00+08:00 | heterogeneous agent trajectory 需要 role-typed credit，而非广播单一 outcome advantage；`2+2+3=7` | 深入完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Reinforcement Learning with Metacognitive Feedback](https://arxiv.org/html/2606.32032v1) | 2026-07-01T08:00:00+08:00 | 自报置信度必须绑定外部正确性校准，不能直接当真值概率；`2+2+3=7` | 深入完成 | 已有覆盖：`TRAIN-RLHF`，[Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [QVal](https://arxiv.org/html/2606.32034v1) | 2026-07-01T08:00:00+08:00 | 在完整训练前以 reference-Q 筛选 dense supervision signal；`2+2+2=6` | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Morphing into Hybrid Attention Models / FlashMorph](https://arxiv.org/html/2606.30562v1) | 2026-06-30 | 独立层评分忽略组合依赖→冻结双支联合gate选预算后恢复；`2+2+2=6` | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md#hybrid-attention-还需要按层分配精确访问预算)的组合/选后训练与异构费用 |
| [Smooth Scaling Laws Hide Stepwise Token Learning](https://arxiv.org/html/2606.29858v1) | 2026-06-30 | 平均loss平滑不等每token连续学习→共同pulse近似下以学习位置谱重建下降率；`2+2+3=7` | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW`，[Ch7](../../../../books/part-01-worldview/07-scaling-law.md#为什么会出现相对平滑的规律)两条件分解/测量费用段，独立R6实际POST通过 |
| [Breaking the Rounding Trap / QuantGuard](https://arxiv.org/html/2606.29239v1) | 2026-06-30 | FP审计不覆盖量化触发后门→带一致性/距离约束的rounding修复与真实产物复验；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)数据→artifact段后两段，独立R6实际POST通过 |
| [The Heterogeneous Safety Impacts of Benign Multilingual Fine-Tuning](https://arxiv.org/html/2606.28843v1) | 2026-06-30 | Benign SFT的安全漂移随训练/评价语言变化且不由能力读数代签；`2+2+2=6` | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29](../../../../books/part-04-training-system/29-sft.md)多语prompt辅助目标段与[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)数据/行为验收交接 |
| [Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](https://arxiv.org/html/2606.29983v1) | 2026-06-30 | halting分布改变训练轨迹，低OOD方差仍可稳定次优计算；`2+1+2=5` | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER`，[Ch17](../../../../books/part-02-model/17-transformer-layer.md#parameter-depth-与-execution-depth-可以分离)停止训练/真实读出/固定受训loop回退 |
| [Depth-Staggered Fibonacci Spacing for Sparse Attention](https://arxiv.org/html/2606.28560v1) | 2026-06-30 | static-depth布局对照learned dilation，执行路径/训练长质量反退须分账；`2+1+2=5` | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md)静态relay/规则加载与质量边界 |
| [BV-Blend](https://arxiv.org/html/2606.28707v1) | 2026-06-30 | cluster历史矩与本题统计混合，先读旧状态/后写历史决定信号资格；`2+1+2=5` | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)共享std后两段，root R10实际POST通过 |
| [DLR: Zero-Inference-Cost Latent Residuals for Low-Rank Pre-Training](https://arxiv.org/html/2606.28932v1) | 2026-06-30 | 固定latent复制残差参与低秩预训练后fold，函数与优化路径分责；`2+1+2=5` | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md)参数化/部署fold与optimizer轨迹 |
| [FlipGuard](https://arxiv.org/html/2606.28962v1) | 2026-06-30 | 跨量化midpoint固定top-k扰动是QuantGuard连续优化的不同替代，DER不能遮住格式/效用反退；`2+2+2=6` | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)量化产物/parseability验收；不重复写算法名 |
| [Masked Diffusion Decoding as x-Prediction Flow](https://arxiv.org/html/2606.29066v1) | 2026-06-30 | embedding连续progress/re-edit与hardcommit分离，但MDLM中间状态支持需额外核验；`2+2+2=6` | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)连续状态/commit及CADD条件 |
| [On the Nonlinearity of Learning Rate Scaling for LLM Training](https://arxiv.org/html/2606.29158v1) | 2026-06-30 | normalized-weight步长/D轴减少受测LR外推曲率，非通用迁移公式；`2+1+2=5` | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md#换规模时学习率外推也需要适用域)已有同SF受限论点 |
| [Dead-Direction Conditioners](https://arxiv.org/html/2606.29176v1) | 2026-06-30 | gauge分解conditioning optimizer state；精确group/RoPE/实现近似条件不可省；`2+2+2=6` | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md)basis等变/坐标历史与非普遍泛化 |
| [Multi-Block Diffusion Language Models](https://arxiv.org/html/2606.29215v1) | 2026-06-30 | 异质noise running-set训练配合static BlockBuffer，物理工作量不等有用commit；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)OCR后/MAGE前单段，root R14实际POST通过 |
| [Understanding Evaluation Illusion in Diffusion Large Language Models](https://arxiv.org/html/2606.29228v1) | 2026-06-30 | prompt/step/fewshot交互可逆decoder排序，只授所测局部反例；`2+2+2=6` | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment)评价身份/保义扰动与噪声控制 |
| [Adaptive Block Diffusion](https://arxiv.org/html/2606.29275v1) | 2026-06-30 | 按prefix/window分布训练可缓解offgrid，但support本身不保证共享参数逐配置最优；`2+2+2=6` | 深入完成 | 暂缓：Theorem1/2保证已隔离；需同时可实现/可分假设及有效证明，经验支持设计不写普遍保证 |
| [Claude Sonnet 5 — June30 Changelog](https://www.anthropic.com/news/claude-sonnet-5) | 2026-06-30 | 非标准BrowseComp纠正为具名标准10M预算/工具协议；`1+2+2=5` | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment)harness/预算身份 |
| [Redeploying Fable 5](https://www.anthropic.com/news/redeploying-fable-5) | 2026-06-30 | classifier/fallback与false-positive margin改变防护边界，四轴仍是proposal；`2+2+2=6` | 深入完成 | 仅报告：具名厂商版本事实/未验证严重性提案，不当共识标准或全攻击保证 |
| [Fast Enough to Act: Spatio-Temporal Visual Token Merging for Low-Latency Robotic VLMs and VLAs](https://arxiv.org/html/2606.29350v1) | 2026-06-30 | 固定后端压token不能省浅层encoder→早层queue/位置加权merge，但几何与实际consumer资格不可合并；`2+2+2=6` | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[23章](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)Ch23:1976–1993/2024具体论点 |
| [SAFE-DiT: Semantics-Aware Fast-path Execution for High-Resolution Diffusion Transformers](https://arxiv.org/html/2606.29360v1) | 2026-06-30 | 非语义常数mask阻断fastpath→provenance消去与近似row更新分开，不借实数等价授数值/采样等价；`2+2+2=6` | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION`，[14章](../../../../books/part-02-model/14-self-attention.md)Ch14:100–131具体论点 |
| [Mixture of Debaters: Learn to Debate at Architectural Level in Multi-Agent Reasoning](https://arxiv.org/html/2606.29425v1) | 2026-06-30 | 固定低秩专家组合限制局部功能→A/B独立router对应配对，角色标签不认证真实论辩；`2+2+2=6` | 标准完成 | 已有覆盖：`TRAIN-LORA`，[30章](../../../../books/part-04-training-system/30-lora.md)Ch30:75–107具体论点 |
| [The Mirage of Optimizing Training Policies: Monotonic Inference Policies as the Real Objective for LLM Reinforcement Learning](https://arxiv.org/html/2606.29526v1) | 2026-06-30 | 训练policy改善不等推理policy改善→分离旧sampler校正与同步候选validation/共同rollback代理；`2+2+2=6` | 标准完成 | 仅报告：具名validation/rollback代理，不将未证真return单调的acceptance recipe写成通用准则 |
| [PS-PPO: Prefix-Sampling PPO for Critic-Free RLHF](https://arxiv.org/html/2606.29758v1) | 2026-06-30 | 完整生成仍需全量更新→正包含率随机前缀省backprop，只条件保持固定loss估计；`2+2+2=6` | 深入完成 | 整合：`TRAIN-GRPO`，[33章](../../../../books/part-04-training-system/33-grpo.md)belief截断后/DRE前单段，真实保存/selfread，root R17实际POST通过 |
| [Nemotron-Labs-Diffusion-Image: Advancing Masked Discrete Diffusion for High-Resolution Image Synthesis](https://arxiv.org/html/2606.29814v1) | 2026-06-30 | hard-code监督惩罚相邻码→hard CE叠加多粒度cluster质量目标，与输入corruption分开；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[24章](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)语义邻域corruption后单段，真实保存/selfread，root R17实际POST通过 |
| [MATCH: Modulating Attention via In-Context Retrieval for Long-Context Transformers](https://arxiv.org/html/2606.29844v1) | 2026-06-30 | SWA永久丢远context→保raw并重构chunk辅助KV复用，但非恢复原上下文exactKV；`2+1+2=5` | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[45章](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)Ch45:264–272具体论点 |
| [DuoMem: Towards Capable On-Device Memory Agents via Dual-Space Distillation](https://arxiv.org/html/2606.29961v1) | 2026-06-30 | 弱模型自写memory质量低→teacher外部经验与参数蒸馏双环，收益随受者能力/检索质量变化；`1+2+2=5` | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[77章](../../../../books/part-07-agent/77-memory.md)Ch77:150–155/263–270具体论点 |
| [Online Data Selection for Instruction Tuning via Gaussian Processes](https://arxiv.org/html/2606.30077v1) | 2026-06-30 | 固定选样分数随learner失效→finite GP策略池/固定份额在线选择，但proxy regret不等训练效用；`2+1+2=5` | 标准完成 | 已有覆盖：`TRAIN-DATA`，[27章](../../../../books/part-04-training-system/27-data.md)Ch27:1610–1626具体论点 |
| [SA-VLA: State-aware tokenizer for improving Vision-Language-Action Models' performance](https://arxiv.org/html/2606.30113v1) | 2026-06-30 | 固定动作幅度压入码本→state scale归一/还原使code条件化，近零scale与状态身份须另验；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[26章](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)RoboCode后/EnergyFlow前单段，真实保存/selfread，root R17实际POST通过 |
| [CORTEX: High-Quality Cross-Domain Organization of Web-Scale Corpora through Ontological Corpus Graph](https://arxiv.org/html/2606.30175v1) | 2026-06-30 | 单质量分难同时表达等级→ordinal+regression拟teacher与ontology chain后验准入，但标签一致不授真质量；`2+1+2=5` | 标准完成 | 仅报告：该web语料版本的teacher量尺/ontology pipeline，不把标签一致与终止升真质量/完备性 |
| [Before Thinking, Learn to Decide: Proactive Routing for Efficient Visual Reasoning](https://arxiv.org/html/2606.30217v1) | 2026-06-30 | 单difficulty不量大模型相对收益→reason前估draft/target能力并路由，rating仍需独立校准；`2+2+2=6` | 标准完成 | 已有覆盖：`PLATFORM-GATEWAY`，[62章](../../../../books/part-06-ai-infrastructure/62-gateway.md)Ch62:180–195具体论点 |
| [UniGP: Taming Diffusion Transformer for Prior-Preserved Unified Generation and Perception](https://arxiv.org/html/2606.30332v1) | 2026-06-30 | 生成/感知梯度互扰→冻结基干/复制branch与task gate，不授完整条件功能不变或免费forward；`2+2+2=6` | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[24章](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)Ch24:134–145具体论点 |
| [Lossy Compression for Sparse Aggregation](https://arxiv.org/html/2606.30425v1) | 2026-06-30 | 非负稀疏support可跨client扩张→单轮离散alphabet的cover+sketch率失真边界，不外推float训练；`2+2+2=6` | 标准完成 | 仅报告：单轮离散alphabet率失真上下文，不当浮点训练AllReduce/收敛保证 |
| [HSAP: A Hierachical Sequence-aware Parallelism for Hybrid-Context Generative Models](https://arxiv.org/html/2606.30460v1) | 2026-06-30 | hybrid context与packing破固定均分→mask子块/序列拓扑和分层通信排程，逻辑身份与ready依赖保持；`2+2+2=6` | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[36章](../../../../books/part-04-training-system/36-distributed-training.md)Ch36:772–790具体论点 |
| [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/html/2606.30639v1) | 2026-06-30 | 冻结worldmodel难在线适配→真实transition记忆/规则反思与概率拒交，实际动作后果仍由观测提交；`2+1+2=5` | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[25章](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)Ch25:316–322/2048–2053具体论点 |
| [Clearer Sight, Fewer Lies: Oriented Pickup Preference Optimization for Multimodal Hallucination Mitigation](https://arxiv.org/html/2606.29805v1) | 2026-06-30 | 固定同faithful回答，在强/锚/弱view比较各自policy/reference比；view顺序不授语义因果，KIE/MMBench仍退；`2+2+2=6` | 标准完成 | 已有覆盖：`TRAIN-DPO`，[目标章](../../../../books/part-04-training-system/34-dpo.md)Ch34条件pair/CounterVid/VIGIL段 |
| [Learning Transferable Dynamics Priors from Action to World Modeling / A2World](https://arxiv.org/html/2606.29501v1) | 2026-06-30 | 按relative-action弧长选history并将同prior适配sim/policy；view/action/历史身份与两consumer分别验；`2+2+2=6` | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[目标章](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)Ch25有界History Bank/Context Query段 |
| [Symbolic Mechanistic Data Attribution: Tracing Training Influence to Learned Behavioral Policies](https://arxiv.org/html/2606.29171v1) | 2026-06-30 | 单步SFT造成ΔX/ΔY作用于Ridge/SAE surrogate权重；不授完整行为policy或按影响删样的因果收益；`2+1+2=5` | 标准完成 | 仅报告：特定低fidelity surrogate诊断，未验证按影响删样干预，不改现有因果采用链 |
| [Selective Memory Retention for Long-Horizon LLM Agents / TraceRetain](https://arxiv.org/html/2606.29178v1) | 2026-06-30 | clean饱和不能给retention排胜负，受控75%noisy-write才区分规则检索precision；不授success排序；`2+1+2=5` | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[目标章](../../../../books/part-07-agent/77-memory.md)Ch77:185–201保留value/hardcap与heuristic回退 |
| [Representational Depth of Evaluation Awareness Shifts With Scale in Open-Weight Language Models](https://arxiv.org/html/2606.29196v1) | 2026-06-30 | probe峰层随部分family规模变且与行为脱钩；AUROC不证明策略性觉察或普适scaling；`2+1+2=5` | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[目标章](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)Ch5层间probe身份/行为与因果消费段 |
| [Exploring the Cryptographic Limits of Transformer Networks](https://arxiv.org/html/2606.29389v1) | 2026-06-30 | 理想hard-attention门电路映射给条件可实现构造；不授任意Transformer最小depth下界或真实随机源；`2+2+2=6` | 标准完成 | 仅报告：条件理想构造；普遍下界与真实随机源主张隔离，不当已训练/生产密码能力 |
| [Closing the Activation-Cone Blind Spot: Response-Time Probing and Unified Defense](https://arxiv.org/html/2606.29441v1) | 2026-06-30 | prompt gate可漏prefill→前N生成hidden probe/halt补监控，但模板/环境/自适应与FPR反侧限制覆盖；`2+2+2=6` | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)Ch72 Trigger邻域/benign与policy-bound sensor段 |
| [UCOB: Learning to Utilize and Evolve Agentic Skills via Credit-Aware On-Policy Bidirectional Self-Distillation](https://arxiv.org/html/2606.29502v1) | 2026-06-30 | skill不恒为特权teacher→同task/anchor两view实际rollout按观察return gap选局部监督方向；`2+2+2=6` | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)GAPD后/多步Credit前单段，root R24实际POST通过 |
| [Do Models Read What They Write? Causal Registers in Scratchpad Reasoning](https://arxiv.org/html/2606.29522v1) | 2026-06-30 | 固定可见scratchpad只patch内部state，验下一move后果而非只读probe；只授受训有限状态任务；`2+2+2=6` | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[目标章](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)Ch5:99–105受控规则/局部干预与实际消费 |
| [SEVA: Self-Evolving Verification Agent with Process Reward for Fact Attribution](https://arxiv.org/html/2606.29713v1) | 2026-06-30 | 过程reward区分结构输出但产生label偏置/跨bench特化；两个普遍梯度/方差保证有直接反例；`2+1+2=5` | 深入完成 | 暂缓：仅§2.3/C.7普遍方差/非零梯度保证，root R23/R25已独核反例；保算法与经验 |
| [A Diagnostic Framework and Multi-Evaluator Audit of Evaluator-Driven Preference Dynamics in Self-Adapting LLM Agents](https://arxiv.org/html/2606.29719v1) | 2026-06-30 | 同endpoint重测可反转coupling结论，但第三方proxy不识别官方backend唯一因果，format/N/协议仍混杂；`2+1+2=5` | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[目标章](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)Ch66 Evaluation Identity/harness/environment/scorer段 |
| [Know Before You Fetch: Calibrated Retrieval-Budget Allocation for Retrieval-Augmented Generation](https://arxiv.org/html/2606.29959v1) | 2026-06-30 | 校准已有signal再选0/1/5/abstain；k1仍retrieval call，oracle frontier与部署阈值分开，小reader可反增时延；`2+1+2=5` | 标准完成 | 已有覆盖：`AGENT-RAG`，[目标章](../../../../books/part-07-agent/76-rag.md)Ch76:35–45/458–470跳检索/consumer/全费 |
| [Does Verbose Chain-of-Thought Really Help? In-Distribution Evidence that Content, Not Length, Matters](https://arxiv.org/html/2606.30128v1) | 2026-06-30 | 自然same-plan短长与受控rewrite分开比较，validator/OOD redaction仍混杂；不由更长推出纯计算或纯内容因果；`2+2+2=6` | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE`，[目标章](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)Ch8:365–381计算预算/轨迹与中间state消费 |
| [A Stochastic–Geometric Theory of Scaling Laws in Grokking](https://arxiv.org/html/2606.30388v1) | 2026-06-30 | shell/core与Adam-SDE/scalar扩散假设下的转移时间解释，有限两层代数任务不授AdamW/LLM普适尺度律；`2+2+2=6` | 标准完成 | 仅报告：强先验/近似下的条件解释模型，不作为普通LLM/AdamW训练规律 |
| [Pessimism's Paradox: Conservative Offline Training Amplifies Reward Hacking During Online Adaptation in Reasoning Models](https://arxiv.org/html/2606.30627v1) | 2026-06-30 | reference接近不授后续reward保真；三β反证须拆onlineκ混杂与entropy/Goodhart内部冲突；`2+2+2=6` | 深入完成 | 已有覆盖：`TRAIN-DPO`，[Ch34](../../../../books/part-04-training-system/34-dpo.md)reference/support/beta冻结与独立outcome，强保证不采用 |

## 4. 证据与知识整合

### [Security–Fidelity Tradeoffs](https://arxiv.org/html/2606.30783v1)

精确版本为 v1。1,168 个样本、48 个配置只支持其 security–fidelity frontier，不能外推到未测防御或生产攻击分布；Ch72 已把 fidelity 写成 security 之外的独立 release 约束。

**Evidence Review 细节。**
- **拟采用命题：** prompt-injection defense 若通过统一压低不可信文本影响力获得安全，会同时破坏必须原样处理的数据；security 与 fidelity 是两个独立 release constraint，不能由单一 attack-success 指标代替。
- **证据与未证明：** exact v1 的 1,168 样本、48 配置支持论文 threat model 内存在可测的 security–fidelity frontier；不证明未测 defense、适应性攻击或生产流量仍落在同一 frontier，也不证明模型内抑制可替代模型外 effect gate。
- **证据定位：** Method 为 §3.2、Appendix A.2、E.1；Evaluation 为 §3/§3.4、§4；Limitations/边界为 §2 threat model 与 §7。
- **取舍与回退：** 更强的指令抑制能降低已测注入成功率，却会损坏必须原样保留的不可信文本；当 fidelity slice 越界时，应把数据与指令通道隔离并交给模型外 effect gate，而不是继续提高统一抑制强度。

### [Revocable Learned State via Process Sidecars](https://arxiv.org/html/2606.30788v1)

精确版本为 v1。Qwen-2.5 0.5B/1.5B 与 Llama-3.2-1B 的实验支持 sidecar 撤销分支，不证明任意架构完全遗忘；Ch77“可撤销状态与 process sidecar”已承载机制、provenance 代价与重训 fallback。

**Evidence Review 细节。**
- **拟采用命题：** 需要撤销的 learned state 应从公共参数基底分离到带 provenance 的 process sidecar，使删除操作只撤销私有增量而不默认破坏公共技能。
- **证据与未证明：** Qwen-2.5 0.5B/1.5B 与 Llama-3.2-1B 的作者实验支持受测 sidecar 撤销分支；不证明任意架构完全遗忘，也不证明 sidecar 组合后不存在表征残留或旁路泄漏。
- **证据定位：** Method 为 §3 与 safety-post-training/sensitivity 描述；Evaluation 为 §2、§5/§5.1；Limitations 为 §6、§7、Appendix B.7。
- **取舍与回退：** sidecar 提高可撤销性，却新增基底/私有状态的版本绑定、组合推理与泄漏面；若撤销后行为或表示审计仍残留目标信息，应停用 sidecar 并回到隔离数据后的重训/恢复路径。

### [Predictable GRPO](https://arxiv.org/html/2606.30789v1)

精确版本为 v1。闭式模型在三个模型、两个 group size 的作者设置中拟合良好，但 residual group dependence 与 OOD transfer 限制其普适性；Ch33 仅把它作为诊断模型。

**Evidence Review 细节。**
- **拟采用命题：** GRPO 的 reward rate、group size 与噪声可在局部线性化域内形成闭式诊断模型，用于预测更新趋势而不是取代真实训练曲线。
- **证据与未证明：** 三个模型、两个 group size 的作者设置支持局部拟合；residual group dependence 与 OOD transfer 表明它不是普适动力学定律，也不能据此承诺大规模训练稳定性。
- **证据定位：** Method/假设为 §3.1 与训练算法描述；Evaluation 为 §4/§4.2、Figure 7 的线性化边界；Limitations 为 §6。
- **取舍与回退：** 闭式模型降低试参成本，却依赖线性化区间、group-size 与数据分布；residual 或 OOD 误差超出校准范围时，只能把它当诊断先验并回退真实训练曲线与保守超参搜索。

### [When Calibration Rankings Reverse](https://arxiv.org/html/2606.30814v1)

精确版本为 v1。结果说明不控制 accuracy 时 calibration ranking 会翻转；Ch66 已把 accuracy、calibration 与 scorer contract 分离。

**Evidence Review 细节。**
- **拟采用命题：** calibration ranking 必须控制 accuracy 与 confidence-elicitation method；否则能力差异会把“更准确”伪装成“更校准”，甚至反转排序。
- **证据与未证明：** exact v1 支持受测模型/任务中 accuracy conditioning 会改变 calibration ranking；不证明某个 calibration metric 或 elicitation 方法对所有模型族公平，也不能从条件排序推出部署可靠性。
- **证据定位：** Method 为 calibration metrics/methods、confidence elicitation 与 §4 ACE；Evaluation 为 §4 setup；Limitations 为 Limitation 与 §7。
- **取舍与回退：** accuracy-controlled 比较减少能力差异造成的混杂，却会引入匹配/重采样方差并改变评价分布；因此必须同时报告原始 accuracy、条件化 calibration 与置信区间，不能用单一排序替代。

### [When Does Learning to Stop Help?](https://arxiv.org/html/2606.30852v1)

精确版本为 v1。同一 stopper 在 KV fork 与黑盒重复 prefill 下成本方向可反转；Ch44 已把退出策略绑定 lost-correct risk、probe overhead 与执行路径。

**Evidence Review 细节。**
- **拟采用命题：** reasoning early exit 必须把 lost-correct risk、stopper calibration、probe overhead 与真实执行路径放入同一停止合同；不能只用少生成 token 证明省成本。
- **证据与未证明：** 作者实验支持同一 stopper 在可复用 KV fork 与黑盒重复 Prefill 下成本方向可反转；不证明跨模型/任务稳定，也不证明 stop score 等同答案正确概率。
- **证据定位：** Method 为 training-free exit、§3/§3.3；Evaluation 为 §4/§4.1；Limitations 为 §5、§7。
- **取舍与回退：** 提前停止节省 decode work，却承担 lost-correct risk 与 probe 开销；没有 KV fork、probe 未校准或答案仍不稳定时，应继续完整推理而不是复用黑盒重跑成本来宣称收益。

### [RoPoLL](https://arxiv.org/html/2606.30931v1)

精确版本为 v1。结论依赖论文定义的 judge 污染模型与聚合器；Ch66 已承载污染假设、鲁棒聚合与 evaluator version 边界。

**Evidence Review 细节。**
- **拟采用命题：** LLM judge panel 的误差可能相关且呈 Byzantine/systematic bias，聚合合同必须显式声明污染比例、相关性与不确定性，不能假设独立高斯噪声。
- **证据与未证明：** exact v1 支持其定义污染模型下鲁棒聚合优于简单平均；不证明现实 judge 满足污染上界或独立性，也不证明 panel consensus 是事实 ground truth。
- **证据定位：** Method 为 §3/§3.1；Evaluation 为 §6/§6.1、§6.7 noisy-GT control；Limitations 为 scope/limitations 与 §7。
- **取舍与回退：** 鲁棒聚合可降低有界污染的影响，却可能压掉有效少数意见，并依赖污染比例与 judge 独立性假设；假设不可验证时回退独立 evaluator、人工抽检和分歧保留。

### [Omni-Flow](https://arxiv.org/html/2606.31093v1)

精确版本为 v1。论文给出 Control/Data/Compute Flow 三层抽象与跨角色 KV sharing，但没有受控端到端 benchmark；Ch51 已写入三类 owner、layout compatibility、atomic eviction 与恢复责任。

**Evidence Review 细节。**
- **旧方案与约束变化：** `本章的核心判断是：**SGLang 将 language-model program 的结构暴露给 runtime，使 prefix reuse、structured generation 与并行分支不再只是应用层偶然模式，而能成为 KV management 和 scheduling 的输入。**`（`books/part-05-inference-system/51-sglang.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。
- **机制、状态与代价：** 多模态 pipeline 不能只把异构模型串成应用 DAG：workflow activation、跨角色 tensor/KV identity 与 physical execution 必须由可分离但可提交的 Control Flow、Data Flow、Compute Flow 共同拥有。框架级 KV takeover 提高跨请求、跨角色和跨层级复用，却新增全局 metadata、layout compatibility、atomic eviction、failure recovery 与 runtime coupling；v1 没有提供受控性能 benchmark。 它改变 `INFER-SGLANG` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。
- **证据定位：** Method：`https://arxiv.org/html/2606.31093v1#S3 :: declarative cyclic graph, streaming frames, OR-AND activation and static plan; https://arxiv.org/html/2606.31093v1#S4 :: framework-owned global KV/tensor pools, tiered storage and distributed metadata; https://arxiv.org/html/2606.31093v1#S5 :: SGLang interface takeover and common LLM/DiT execution path`；Evaluation：`https://arxiv.org/html/2606.31093v1#S7 :: three supported deployment scenarios are described; the v1 paper does not publish a controlled benchmark or independent comparison`；Limitations/Counterevidence：`https://arxiv.org/html/2606.31093v1#S7 :: framework is early-stage; performance, attention variants, TP/CP transfer, cache-aware scheduling and broader model coverage remain future work`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。
- **取舍与回退：** 框架级 KV/tensor 共享减少重复计算，却把全局 metadata、layout compatibility、原子驱逐和恢复责任引入统一 runtime；身份或布局不能证明兼容时，回退角色内独立执行和重算。

### [SeKV](https://arxiv.org/html/2606.31145v1)

精确版本为 v1。方法把 KV 从保留/驱逐推进到 query-adaptive resolution，同时新增 CPU 回取和 segmentation 风险；Ch45 已承载分层表示与恢复边界。

**Evidence Review 细节。**
- **旧方案与约束变化：** `Offload/recall can keep a recoverable cold tier and use query-dependent selection to fetch only the needed KV, but selector calibration, host transfer, prefetch misses and pinned-memory capacity enter the Decode critical path.`（`books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L350-L390`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。
- **机制、状态与代价：** KV capacity can be managed as query-adaptive resolution rather than a binary keep/evict decision: compact GPU summaries choose spans, coarse contributions remain resident, and selected CPU bases are reconstructed on demand. This preserves recoverability but moves routing calibration, segmentation quality and host bandwidth into Decode correctness and latency. 它改变 `INFER-KV-CACHE` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。
- **证据定位：** Method：`https://arxiv.org/html/2606.31145v1#S3 :: entropy-guided spans, GPU routing summaries, query-adaptive zoom and CPU-resident low-rank bases`；Evaluation：`https://arxiv.org/html/2606.31145v1#S4 :: author evaluation covers long-context retrieval/reasoning workloads and several open-weight backbones; performance figures are not promoted outside that contract`；Limitations/Counterevidence：`https://arxiv.org/html/2606.31145v1#S6 :: sensitivity to span quality and thresholds, host-device bandwidth, adversarial repeated activation and untested broader modalities`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。
- **取舍与回退：** query-adaptive resolution 减少常驻 KV，却增加分段误判、CPU 回取和不规则读取；query shift、miss 或质量预算越界时恢复高分辨率热 KV 或完整重算。

### [BlockPilot](https://arxiv.org/html/2606.31315v1)

精确版本为 v1。controller 只选择候选 block，target 仍保留 exact verification；Ch48 已承载 label search、predictor drift、batch opportunity cost 与串行 fallback。

**Evidence Review 细节。**
- **旧方案与约束变化：** `本章的核心判断是：**Speculative Decoding 用额外且便宜的 proposal work，换取一次 target-model verification 推进多个 output tokens；经典算法通过 acceptance 与 residual sampling 保持 target distribution，而不是用 draft model 改写模型行为。**`（`books/part-05-inference-system/48-speculative-decoding.md#L16-L16`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。
- **机制、状态与代价：** 固定 verify length 在 acceptance 分布稳定时简单，但不同输入的可安全推进深度不同。输入级 controller 可从当前 hidden state 选择局部候选 block size，再交给 target 做原有 verification；它不改变 correctness owner，却新增离线 label search、predictor drift、版本绑定与 batch opportunity-cost accounting。 它改变 `INFER-SPECULATIVE-DECODING` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。
- **证据定位：** Method：`https://arxiv.org/html/2606.31315v1#S2.SS3 :: local candidate interval and hidden-state classifier for per-instance block size; https://arxiv.org/html/2606.31315v1#S2.SS4 :: label construction and model integration`；Evaluation：`https://arxiv.org/html/2606.31315v1#S3 :: author evaluation spans math, code and chat workloads with autoregressive and diffusion speculation baselines; no result is externalized as a production constant`；Limitations/Counterevidence：`https://arxiv.org/html/2606.31315v1#A3 :: offline label search scales with model and candidate count; broader policy generalization and cheaper search remain open`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W27/README.md#L641-L656`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。
- **取舍与回退：** 自适应 block 深度减少无效 draft work，却新增 controller 预测、label 搜索与 batch 碎片；target 必须保留 exact verification，预测漂移或机会成本过高时回退固定深度/串行解码。

### [RaBitQCache](https://arxiv.org/html/2606.31519v1)

精确版本为 v1。旋转后 1-bit proxy 支持 attention-mass Top-p，但引入索引空间、扫描和不规则执行成本；Ch45 已承载 estimator-to-quality gap 与 exact mode 边界。

**Evidence Review 细节。**
- **旧方案与约束变化：** `KV Cache 利用 causal decoding 中历史 K/V 不再变化的性质，以随序列增长的 memory state 换取历史 layer computation 不重算。`（`books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。
- **机制、状态与代价：** 固定 Top-k 只约束 token 数，无法随不同 layer、head 与任务的 attention mass 改变预算。RaBitQCache 用随机旋转后的 1-bit Key 索引、校正因子和 INT4 Query scan 构造带误差界的无偏 proxy，据此按累计 attention mass 执行 Top-p，再只读取选中 KV 与局部窗口；Prefill 异步建索引、Decode lazy update 把 estimator 开销放进 phase-aware runtime。新增代价是在 KV FP16、校正因子 FP16、D=128 的论文 case study 中约 3.5% 的索引空间、线性索引扫描、p/分布假设与不规则选择执行，且 estimator guarantee 不等于最终语义质量保证。 它改变 `INFER-KV-CACHE` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。
- **证据定位：** Method：`https://arxiv.org/html/2606.31519v1#S3.SS2 :: randomized rotation, 1-bit Key index, correction factor and unbiased estimator; https://arxiv.org/html/2606.31519v1#S3.SS3 :: INT4 Query scan, adaptive Top-p selection, exact selected KV plus local window; https://arxiv.org/html/2606.31519v1#S3.SS4 :: asynchronous Prefill index construction and lazy Decode updates; https://arxiv.org/html/2606.31519v1#A1.SS3 :: unbiased estimator, high-probability error bound and an explicit Top-p application remark; the remark is rationale, not a Top-p mass or retrieval-quality theorem; https://arxiv.org/html/2606.31519v1#A1.SS4 :: proofs of estimator unbiasedness/error bound and query-quantization error`；Evaluation：`https://arxiv.org/html/2606.31519v1#S4.SS1 :: vLLM 0.10.2, FlashInfer 0.5.3, LMCache, Triton/custom CUDA and NVIDIA Hopper architecture (exact GPU SKU not disclosed); https://arxiv.org/html/2606.31519v1#S4.SS2 :: LongBench, RULER 8K-64K and GSM8K on LongChat-7B and LLaMA-3.1 8B/70B with baseline configurations and p thresholds; https://arxiv.org/html/2606.31519v1#S4.SS3 :: TTFT, TBT and end-to-end latency for 10K-32K contexts; author maximums are 3.88x TBT and 2.16x end-to-end, not production constants`；Limitations/Counterevidence：`https://arxiv.org/html/2606.31519v1#S4.SS4 :: p-sensitivity and centroid re-centering ablation; removing re-centering changes LongBench average 50.63 to 50.25; the uniform-hypersphere assumption may fail for clustered Q/K and under Decode drift; https://arxiv.org/html/2606.31519v1#A3.SS1 :: index-space derivation; https://arxiv.org/html/2606.31519v1#A3.SS2 :: complexity derivation; exact GPU SKU, serving concurrency, arrival process, precision outside the selector, tail-SLO and independent replication are not disclosed`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。
- **取舍与回退：** 1-bit proxy 降低候选扫描成本，却占用索引空间并产生 proxy miss 与不规则 kernel；attention-mass 估计未满足质量预算时回退 exact score 或完整 KV attention。

### [MemLearner](https://arxiv.org/html/2606.31734v1)

精确版本为 v1。learned query 只在作者视频模型中证明长上下文读取收益，不提供 action-conditioned causal world state；Ch25 已把它放在 persistent-but-revisable context 分支。

**Evidence Review 细节。**
- **旧方案与约束变化：** `本章的核心判断是：**World Model 不是“生成世界画面”的名字，而是围绕环境状态转移建立的可检验契约。它必须把当前状态、action、预测 horizon 与 uncertainty 绑定起来，并始终区分 observed state、latent belief 和 imagined state。**视觉逼真可以是有用表示，却不能代替 action consequence、controllability 与 closed-loop outcome evidence。`（`books/part-03-multimodal-world-models/25-multimodal-world-models.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。
- **机制、状态与代价：** Long-video memory can evolve from fixed recent-frame retrieval to a learned context-query layer whose read pattern changes by predicted frame and denoising timestep. It improves selective reuse without granting causal world-state semantics, and introduces full-context growth, entity-binding error, query-policy drift and a separate need for compression, update and forgetting. 它改变 `MULTIMODAL-WORLD-MODELS` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。
- **证据定位：** Method：`https://arxiv.org/html/2606.31734v1#S3.SS2 :: learned query tokens extract timestep- and frame-dependent information from context under diffusion loss; https://arxiv.org/html/2606.31734v1#S4 :: mixed rendered/real data strategy`；Evaluation：`https://arxiv.org/html/2606.31734v1#S5 :: author evaluation and ablations cover long-video persistence on an internal 1B model and an open video backbone; no causal-control claim is retained`；Limitations/Counterevidence：`https://arxiv.org/html/2606.31734v1#S6 :: failures with many interacting characters, linear full-context growth, and open compression/update/forgetting problems`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W27/README.md#L747-L761`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。
- **取舍与回退：** learned query 压缩长视频读取成本，却可能不可逆丢失未来问题所需帧，而且不产生 action-conditioned causal state；不确定或分布外请求应保留/重读源帧而不是把压缩记忆当世界真值。

### [TRIAGE](https://arxiv.org/html/2606.32017v1)

精确版本为 v1。role taxonomy 与 judge 不是 causal credit ground truth；Ch33 已承载 typed credit、taxonomy/version ownership 与 reward hacking 风险。

**Evidence Review 细节。**
- **旧方案与约束变化：** `Typed Credit first aligns sample identity with role, block, subgoal and receiver-tested decision boundaries; local process signals remain subordinate to a hard outcome gate and do not establish causal credit by themselves.`（`books/part-04-training-system/33-grpo.md#L865-L890`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。
- **机制、状态与代价：** Broadcasting one outcome advantage across a heterogeneous trajectory confuses exploration, infrastructure, decisive action and regression. Role-typed segment correction can reduce that dilution, but the role judge is not ground truth and cannot establish causal credit; its taxonomy, estimator and policy/verifier versions become training state. 它改变 `TRAIN-GRPO` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。
- **证据定位：** Method：`https://arxiv.org/html/2606.32017v1#S2 :: segment roles and role-conditioned correction over GRPO advantage; https://arxiv.org/html/2606.32017v1#S4 :: MSE/variance rationale and failure conditions`；Evaluation：`https://arxiv.org/html/2606.32017v1#S5 :: author experiments cover three agent environments and two student policies; one search setting has only a single run`；Limitations/Counterevidence：`https://arxiv.org/html/2606.32017v1#S6 :: role labels are semantic estimates, context dependent and not causal identification`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W27/README.md#L888-L902`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。
- **取舍与回退：** role-typed credit 减少广播式 reward 的误归因，却依赖 taxonomy、judge 版本与局部可观测性，并可能被角色策略利用；分层证据不足时保留终局 outcome 与轨迹复核，不自动提交局部更新。

### [Reinforcement Learning with Metacognitive Feedback](https://arxiv.org/html/2606.32032v1)

精确版本为 v1。faithful calibration 依赖任务、模型、自信号提取与外部 correctness；Ch31 已把 metacognitive feedback 限定为训练信号，而非“模型知道自己不知道”的证明。

**Evidence Review 细节。**
- **旧方案与约束变化：** `Reward uncertainty can prioritize trusted human or oracle feedback, but the learned reward remains a proxy whose calibration, distribution coverage and exploitability must be validated independently of policy optimization.`（`books/part-04-training-system/31-rlhf.md#L258-L303`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。
- **机制、状态与代价：** Self-reported uncertainty can become a training signal only after binding intrinsic-confidence extraction to externally judged correctness. Metacognitive feedback may align expression with that internal signal, but does not make language confidence a calibrated probability and introduces self-signal collapse, metric dependence and reward-hacking risk. 它改变 `TRAIN-RLHF` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。
- **证据定位：** Method：`https://arxiv.org/html/2606.32032v1#S2 :: intrinsic-confidence extraction, metacognitive data selection and metacognitive advantage scaling; https://arxiv.org/html/2606.32032v1#A2 :: training details`；Evaluation：`https://arxiv.org/html/2606.32032v1#S4 :: author numerical/factual evaluations and ablations are task- and model-scoped; expressed confidence is not promoted as a universal probability`；Limitations/Counterevidence：`https://arxiv.org/html/2606.32032v1#A3.SS3 :: equal-width cMFG has empty-bin and restricted-support failure modes; self-signal still requires external correctness calibration`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W27/README.md#L732-L746`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。
- **取舍与回退：** metacognitive feedback 能把自信号变成训练特征，却会继承不忠实自报、校准漂移与 reward hacking；它必须由外部 correctness 校准，失配时撤销该信号，不能取得回答或执行的事实权威。

### [QVal](https://arxiv.org/html/2606.32034v1)

精确版本为 v1。reference-Q 是 dense supervision 的早期筛选 proxy，不等于最终策略质量；Ch66 已区分 proxy、训练和最终 evaluator contract。

所有性能数字继续绑定作者披露的 model、workload、hardware、precision、length、batch、concurrency、SLO 与 evaluator；未披露字段为 `Not Disclosed`，本次未复现实验。

**Evidence Review 细节。**
- **旧方案与约束变化：** `A dense process score is only a training proxy and must be checked against future return, terminal verifier evidence and critical slices; correlation does not make it causal credit or a deployment correctness gate.`（`books/part-06-ai-infrastructure/66-evaluation-system.md#L749-L752`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。
- **机制、状态与代价：** A dense supervision signal should be screened against future return or reference Q before paying for full policy training. This is a proxy-quality gate, not a deployment verifier: reference-policy coverage, horizon truncation and offline correlation still limit what the score proves. 它改变 `PLATFORM-EVALUATION-SYSTEM` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。
- **证据定位：** Method：`https://arxiv.org/html/2606.32034v1#S2 :: reference-policy Q alignment as an offline contract for dense signals; https://arxiv.org/html/2606.32034v1#S3 :: controlled dataset construction`；Evaluation：`https://arxiv.org/html/2606.32034v1#S4 :: author comparison covers multiple signal families, environments, modalities and open-weight backbones; correlation is not causal credit or final policy quality`；Limitations/Counterevidence：`https://arxiv.org/html/2606.32034v1#S6 :: training-free Q alignment remains bound to reference-policy quality, trajectory coverage and controlled environment labels`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W27/README.md#L875-L887`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。
- **取舍与回退：** reference-Q 可在完整训练前淘汰明显弱信号，却可能因 proxy 偏差、初始策略与任务分布而误排序；边界不稳时回退小规模训练试验和最终 evaluator，而非用 proxy 直接发布策略。
### [Morphing into Hybrid Attention Models / FlashMorph](https://arxiv.org/html/2606.30562v1)

新增按Jun30自然日核。精确v1 §3.2–3.4/Alg1/§4.1–4.4标准审阅，双支先完成替代训练，再冻结权重联合gate、Top-K硬化后仍需蒸馏/长窗恢复。匹配转换流水线的作者对照支持预算内组合选择；20M tokens/2.1 GPUh只是selection，不等全转换净省，长窗难检索仍有反退。Ch22已有完整组合回验、冻结系数选择后训练及异构状态费用的具体论证，故NC，不因缺论文名改书。完整定位/反侧与原件见[必要Source](../_sources/daily-20260701/SUPPLEMENT_20261106.md#首批必要source与books判断r2准入后)，root R3/R5独核；未核实现/复现。

### [Smooth Scaling Laws Hide Stepwise Token Learning](https://arxiv.org/html/2606.29858v1)

精确v1 §3–6及必要受控解释深入完成。只有aligned pulse近似共享时，平均loss下降率才近似learning-time spectrum与平均pulse的卷积；逐轴采用不同recipe选frontier，不能据fit认定普遍微观因果。参考训练/checkpoint逐token追踪与重排有前置费用，局部11%下降加快不当端到端净加速。Ch7平均直觉后已真实加入两段条件分解/测量成本，R4逐字PRE、实际保存/自读后R6 POST通过；未核代码/复现，不把原作者强措辞照搬。

### [Breaking the Rounding Trap / QuantGuard](https://arxiv.org/html/2606.29239v1)

精确v1题名Breaking the Rounding Trap，方法QuantGuard；§3.1/4/5.6–5.7/6与必要adaptive/clean反侧深入。上游控制权重可使FP良性而量化触发；少量calibration和可微rounding修复仍依赖teacher/校准支持。无效代码能虚增CodeSec，防御感知攻击恢复较弱，GGUF块结构未覆盖，不采headline安全保证或通用净开销。Ch72数据→artifact交接后两段已真实落实，R4 PRE/R6实际POST通过；未核代码/复现。与FlipGuard的rounding保护/后续fine-tune域已窄核，实际算法与部署边界不同，保留两个独立家族，不因同作者/问题合并。

### [The Heterogeneous Safety Impacts of Benign Multilingual Fine-Tuning](https://arxiv.org/html/2606.28843v1)

精确v1 §3–5/7.2标准完成，评估是EN与各自fine-tuning local而非完整9×9矩阵。1000示范译8语、六小模型、三seed；SORRY回译/autorater不是安全真值，Qwen部分compliance下降伴benign响应下降，Irish的17%错误仅抽检口径，不能将过拒当更安全或代表全部语言。Ch29多语辅助目标与Ch72数据/行为分责已明确需各语种安全/utility独验，本次是新局部验证，NC；root R5实际核必要原件与owner。未复现。

### [Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](https://arxiv.org/html/2606.29983v1)

精确v1 §2–4标准审阅；每example抽一个depth的训练分布改变受监督轨迹，不只是线上预算。主表oracle-over-iterations使用gold，不是部署策略；Copy中方差更低仍有更差平均accuracy/frontier，toy解释不授最佳外推。Ch17已区分执行深度、停止器训练支持与实际gate的正确性资格，固定受训loop仍是回退，故NC。root R5已实际核Copy反侧与连续owner正文；未核实现/复现，不外推真实LLM加速。


### [Depth-Staggered Fibonacci Spacing for Sparse Attention](https://arxiv.org/html/2606.28560v1)

精确v1，标准完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批必要source流式完成域其余普通待办保持)。static-depth布局对照learned dilation，执行路径/训练长质量反退须分账。已有覆盖：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md)静态relay/规则加载与质量边界。未核实现/复现；作者结果不授普遍性能/安全。

### [BV-Blend](https://arxiv.org/html/2606.28707v1)

精确v1，深入完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批必要source流式完成域其余普通待办保持)。cluster历史矩与本题统计混合，先读旧状态/后写历史决定信号资格。整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)共享std后两段，root R10实际POST通过。未核实现/复现；作者结果不授普遍性能/安全。

### [DLR: Zero-Inference-Cost Latent Residuals for Low-Rank Pre-Training](https://arxiv.org/html/2606.28932v1)

精确v1，标准完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批必要source流式完成域其余普通待办保持)。固定latent复制残差参与低秩预训练后fold，函数与优化路径分责。已有覆盖：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md)参数化/部署fold与optimizer轨迹。未核实现/复现；作者结果不授普遍性能/安全。

### [FlipGuard](https://arxiv.org/html/2606.28962v1)

精确v1，深入完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批必要source流式完成域其余普通待办保持)。跨量化midpoint固定top-k扰动是QuantGuard连续优化的不同替代，DER不能遮住格式/效用反退。已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)量化产物/parseability验收；不重复写算法名。未核实现/复现；作者结果不授普遍性能/安全。

### [Masked Diffusion Decoding as x-Prediction Flow](https://arxiv.org/html/2606.29066v1)

精确v1，标准完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批余五项必要source与当前books判断)。embedding连续progress/re-edit与hardcommit分离，但MDLM中间状态支持需额外核验。已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)连续状态/commit及CADD条件。未核实现/复现；作者结果不授普遍性能/安全。

### [On the Nonlinearity of Learning Rate Scaling for LLM Training](https://arxiv.org/html/2606.29158v1)

精确v1，标准完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批必要source流式完成域其余普通待办保持)。normalized-weight步长/D轴减少受测LR外推曲率，非通用迁移公式。已有覆盖：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md#换规模时学习率外推也需要适用域)已有同SF受限论点。未核实现/复现；作者结果不授普遍性能/安全。

### [Dead-Direction Conditioners](https://arxiv.org/html/2606.29176v1)

精确v1，标准完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批余五项必要source与当前books判断)。gauge分解conditioning optimizer state；精确group/RoPE/实现近似条件不可省。已有覆盖：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md)basis等变/坐标历史与非普遍泛化。未核实现/复现；作者结果不授普遍性能/安全。

### [Multi-Block Diffusion Language Models](https://arxiv.org/html/2606.29215v1)

精确v1，具体训练—执行差额深入完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批余五项必要source与当前books判断)。异质noise running-set训练配合static BlockBuffer，物理工作量不等有用commit。整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)OCR后/MAGE前单段，root R14实际POST通过。未核实现/复现；作者结果不授普遍性能/安全。

### [Understanding Evaluation Illusion in Diffusion Large Language Models](https://arxiv.org/html/2606.29228v1)

精确v1，深入完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批余五项必要source与当前books判断)。prompt/step/fewshot交互可逆decoder排序，只授所测局部反例。已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment)评价身份/保义扰动与噪声控制。未核实现/复现；作者结果不授普遍性能/安全。

### [Adaptive Block Diffusion](https://arxiv.org/html/2606.29275v1)

精确v1，深入完成；完整必要机制、评价条件、反侧与费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第二批余五项必要source与当前books判断)。按prefix/window分布训练可缓解offgrid，但support本身不保证共享参数逐配置最优。暂缓：Theorem1/2保证已隔离；需同时可实现/可分假设及有效证明，经验支持设计不写普遍保证。未核实现/复现；作者结果不授普遍性能/安全。root R8实际独核两配置共享Bernoulli反例成立；只隔离中心保证，保算法与经验，无降分或删候选。

### [Claude Sonnet 5 — June30 Changelog](https://www.anthropic.com/news/claude-sonnet-5)

只深入本次明确评价纠错：原非标准BrowseComp不与标准分数混合，Jun30 Changelog将其改为10M预算、compaction/programmatictools标准方法。当前页其他日期修改不倒填Jun30，不重整systemcard。Ch66:988–1023已分harness/environment/scorer与预算责任，root已实际核Source/owner，NC。

### [Redeploying Fable 5](https://www.anthropic.com/news/redeploying-fable-5)

具体安全域深入：公开classifier阻该具名技术后fallback Opus4.8、调整false-positive margin；capabilitygain/breadth/weaponization/discoverability四轴是厂商与伙伴的初步提案，不当共识标准或全攻击保证。当前页含Jul1访问恢复update，不能声称Jun30历史逐字稿，Jul2后续不倒填。仅报告版本事实/尚未独立验证的severity量尺；实际Ch72:1150–1166仍要求sensor非authority、policy版本/rollback和benign/攻击独立回归，不为轴名造Books改动。

### [Fast Enough to Act: Spatio-Temporal Visual Token Merging for Low-Latency Robotic VLMs and VLAs](https://arxiv.org/html/2606.29350v1)

精确v1，标准完成。固定后端压token不能省浅层encoder→早层queue/位置加权merge，但几何与实际consumer资格不可合并。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中29350项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`MULTIMODAL-REPRESENTATION`，[23章](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)Ch23:1976–1993/2024具体论点。

### [SAFE-DiT: Semantics-Aware Fast-path Execution for High-Resolution Diffusion Transformers](https://arxiv.org/html/2606.29360v1)

精确v1，深入完成。非语义常数mask阻断fastpath→provenance消去与近似row更新分开，不借实数等价授数值/采样等价。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中29360项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`MODEL-SELF-ATTENTION`，[14章](../../../../books/part-02-model/14-self-attention.md)Ch14:100–131具体论点。

### [Mixture of Debaters: Learn to Debate at Architectural Level in Multi-Agent Reasoning](https://arxiv.org/html/2606.29425v1)

精确v1，标准完成。固定低秩专家组合限制局部功能→A/B独立router对应配对，角色标签不认证真实论辩。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中29425项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`TRAIN-LORA`，[30章](../../../../books/part-04-training-system/30-lora.md)Ch30:75–107具体论点。

### [The Mirage of Optimizing Training Policies: Monotonic Inference Policies as the Real Objective for LLM Reinforcement Learning](https://arxiv.org/html/2606.29526v1)

精确v1，标准完成。训练policy改善不等推理policy改善→分离旧sampler校正与同步候选validation/共同rollback代理。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中29526项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。仅报告：具名validation/rollback代理，不将未证真return单调的acceptance recipe写成通用准则。

### [PS-PPO: Prefix-Sampling PPO for Critic-Free RLHF](https://arxiv.org/html/2606.29758v1)

精确v1，深入完成。完整生成仍需全量更新→正包含率随机前缀省backprop，只条件保持固定loss估计。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中29758项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。整合：`TRAIN-GRPO`，[33章](../../../../books/part-04-training-system/33-grpo.md)belief截断后/DRE前单段，真实保存/selfread，root R17实际POST通过。

### [Nemotron-Labs-Diffusion-Image: Advancing Masked Discrete Diffusion for High-Resolution Image Synthesis](https://arxiv.org/html/2606.29814v1)

精确v1，深入完成。hard-code监督惩罚相邻码→hard CE叠加多粒度cluster质量目标，与输入corruption分开。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中29814项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[24章](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)语义邻域corruption后单段，真实保存/selfread，root R17实际POST通过。

### [MATCH: Modulating Attention via In-Context Retrieval for Long-Context Transformers](https://arxiv.org/html/2606.29844v1)

精确v1，标准完成。SWA永久丢远context→保raw并重构chunk辅助KV复用，但非恢复原上下文exactKV。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中29844项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`INFER-KV-CACHE`，[45章](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)Ch45:264–272具体论点。

### [DuoMem: Towards Capable On-Device Memory Agents via Dual-Space Distillation](https://arxiv.org/html/2606.29961v1)

精确v1，标准完成。弱模型自写memory质量低→teacher外部经验与参数蒸馏双环，收益随受者能力/检索质量变化。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中29961项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`AGENT-MEMORY`，[77章](../../../../books/part-07-agent/77-memory.md)Ch77:150–155/263–270具体论点。

### [Online Data Selection for Instruction Tuning via Gaussian Processes](https://arxiv.org/html/2606.30077v1)

精确v1，标准完成。固定选样分数随learner失效→finite GP策略池/固定份额在线选择，但proxy regret不等训练效用。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中30077项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`TRAIN-DATA`，[27章](../../../../books/part-04-training-system/27-data.md)Ch27:1610–1626具体论点。

### [SA-VLA: State-aware tokenizer for improving Vision-Language-Action Models' performance](https://arxiv.org/html/2606.30113v1)

精确v1，深入完成。固定动作幅度压入码本→state scale归一/还原使code条件化，近零scale与状态身份须另验。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中30113项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。整合：`MULTIMODAL-EMBODIED-VLA`，[26章](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)RoboCode后/EnergyFlow前单段，真实保存/selfread，root R17实际POST通过。

### [CORTEX: High-Quality Cross-Domain Organization of Web-Scale Corpora through Ontological Corpus Graph](https://arxiv.org/html/2606.30175v1)

精确v1，标准完成。单质量分难同时表达等级→ordinal+regression拟teacher与ontology chain后验准入，但标签一致不授真质量。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中30175项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。仅报告：该web语料版本的teacher量尺/ontology pipeline，不把标签一致与终止升真质量/完备性。

### [Before Thinking, Learn to Decide: Proactive Routing for Efficient Visual Reasoning](https://arxiv.org/html/2606.30217v1)

精确v1，标准完成。单difficulty不量大模型相对收益→reason前估draft/target能力并路由，rating仍需独立校准。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中30217项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`PLATFORM-GATEWAY`，[62章](../../../../books/part-06-ai-infrastructure/62-gateway.md)Ch62:180–195具体论点。

### [UniGP: Taming Diffusion Transformer for Prior-Preserved Unified Generation and Perception](https://arxiv.org/html/2606.30332v1)

精确v1，标准完成。生成/感知梯度互扰→冻结基干/复制branch与task gate，不授完整条件功能不变或免费forward。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中30332项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[24章](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)Ch24:134–145具体论点。

### [Lossy Compression for Sparse Aggregation](https://arxiv.org/html/2606.30425v1)

精确v1，标准完成。非负稀疏support可跨client扩张→单轮离散alphabet的cover+sketch率失真边界，不外推float训练。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中30425项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。仅报告：单轮离散alphabet率失真上下文，不当浮点训练AllReduce/收敛保证。

### [HSAP: A Hierachical Sequence-aware Parallelism for Hybrid-Context Generative Models](https://arxiv.org/html/2606.30460v1)

精确v1，深入完成。hybrid context与packing破固定均分→mask子块/序列拓扑和分层通信排程，逻辑身份与ready依赖保持。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中30460项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[36章](../../../../books/part-04-training-system/36-distributed-training.md)Ch36:772–790具体论点。

### [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/html/2606.30639v1)

精确v1，标准完成。冻结worldmodel难在线适配→真实transition记忆/规则反思与概率拒交，实际动作后果仍由观测提交。必要机制、具体训练/运行条件、主要对照、反侧与完整费用见[本轮Source笔记](../_sources/daily-20260701/SUPPLEMENT_20261106.md#第三批余项必要source实际原件必要域已读books比较另列)中30639项；未核代码/未复现，未披露配置仍为Not Disclosed，不外推生产性能/安全。已有覆盖：`MULTIMODAL-WORLD-MODELS`，[25章](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)Ch25:316–322/2048–2053具体论点。

### [Clearer Sight, Fewer Lies: Oriented Pickup Preference Optimization for Multimodal Hallucination Mitigation](https://arxiv.org/html/2606.29805v1)

精确v1，标准完成。固定同faithful回答，在强/锚/弱view比较各自policy/reference比；view顺序不授语义因果，KIE/MMBench仍退。已有覆盖：`TRAIN-DPO`，[目标章](../../../../books/part-04-training-system/34-dpo.md)Ch34条件pair/CounterVid/VIGIL段。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#oppo必要source与具体已有覆盖)。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Learning Transferable Dynamics Priors from Action to World Modeling / A2World](https://arxiv.org/html/2606.29501v1)

精确v1，标准完成。按relative-action弧长选history并将同prior适配sim/policy；view/action/历史身份与两consumer分别验。已有覆盖：`MULTIMODAL-WORLD-MODELS`，[目标章](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)Ch25有界History Bank/Context Query段。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#a2world必要source与具体已有覆盖)。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Symbolic Mechanistic Data Attribution: Tracing Training Influence to Learned Behavioral Policies](https://arxiv.org/html/2606.29171v1)

精确v1，标准完成。单步SFT造成ΔX/ΔY作用于Ridge/SAE surrogate权重；不授完整行为policy或按影响删样的因果收益。仅报告：特定低fidelity surrogate诊断，未验证按影响删样干预，不改现有因果采用链。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#root首次必要source的实际消费与最终处置)；reader首次准备的六项已由本作者实际消费[R22/R23](../_sources/daily-20260701/REVIEW_20261106.md)，不重复Methods。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Selective Memory Retention for Long-Horizon LLM Agents / TraceRetain](https://arxiv.org/html/2606.29178v1)

精确v1，标准完成。clean饱和不能给retention排胜负，受控75%noisy-write才区分规则检索precision；不授success排序。已有覆盖：`AGENT-MEMORY`，[目标章](../../../../books/part-07-agent/77-memory.md)Ch77:185–201保留value/hardcap与heuristic回退。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#root首次必要source的实际消费与最终处置)；reader首次准备的六项已由本作者实际消费[R22/R23](../_sources/daily-20260701/REVIEW_20261106.md)，不重复Methods。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Representational Depth of Evaluation Awareness Shifts With Scale in Open-Weight Language Models](https://arxiv.org/html/2606.29196v1)

精确v1，标准完成。probe峰层随部分family规模变且与行为脱钩；AUROC不证明策略性觉察或普适scaling。已有覆盖：`WORLDVIEW-REPRESENTATION`，[目标章](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)Ch5层间probe身份/行为与因果消费段。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#root首次必要source的实际消费与最终处置)；reader首次准备的六项已由本作者实际消费[R22/R23](../_sources/daily-20260701/REVIEW_20261106.md)，不重复Methods。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Exploring the Cryptographic Limits of Transformer Networks](https://arxiv.org/html/2606.29389v1)

精确v1，标准完成。理想hard-attention门电路映射给条件可实现构造；不授任意Transformer最小depth下界或真实随机源。仅报告：条件理想构造；普遍下界与真实随机源主张隔离，不当已训练/生产密码能力。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#root首次必要source的实际消费与最终处置)；reader首次准备的六项已由本作者实际消费[R22/R23](../_sources/daily-20260701/REVIEW_20261106.md)，不重复Methods。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Closing the Activation-Cone Blind Spot: Response-Time Probing and Unified Defense](https://arxiv.org/html/2606.29441v1)

精确v1，深入完成。prompt gate可漏prefill→前N生成hidden probe/halt补监控，但模板/环境/自适应与FPR反侧限制覆盖。已有覆盖：`PLATFORM-SECURITY`，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)Ch72 Trigger邻域/benign与policy-bound sensor段。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#29441-activation-cone必要source具体安全域深入)。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [UCOB: Learning to Utilize and Evolve Agentic Skills via Credit-Aware On-Policy Bidirectional Self-Distillation](https://arxiv.org/html/2606.29502v1)

精确v1，深入完成。skill不恒为特权teacher→同task/anchor两view实际rollout按观察return gap选局部监督方向。整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)GAPD后/多步Credit前单段，root R24实际POST通过。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#ucob必要source与局部teacher差额pre)。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Do Models Read What They Write? Causal Registers in Scratchpad Reasoning](https://arxiv.org/html/2606.29522v1)

精确v1，深入完成。固定可见scratchpad只patch内部state，验下一move后果而非只读probe；只授受训有限状态任务。已有覆盖：`WORLDVIEW-REPRESENTATION`，[目标章](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)Ch5:99–105受控规则/局部干预与实际消费。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#29522-causal-registers必要source与具体已有覆盖)。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [SEVA: Self-Evolving Verification Agent with Process Reward for Fact Attribution](https://arxiv.org/html/2606.29713v1)

精确v1，深入完成。过程reward区分结构输出但产生label偏置/跨bench特化；两个普遍梯度/方差保证有直接反例。暂缓：仅§2.3/C.7普遍方差/非零梯度保证，root R23/R25已独核反例；保算法与经验。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#seva受影响保证窄隔离评分5不变经验不抹)。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [A Diagnostic Framework and Multi-Evaluator Audit of Evaluator-Driven Preference Dynamics in Self-Adapting LLM Agents](https://arxiv.org/html/2606.29719v1)

精确v1，深入完成。同endpoint重测可反转coupling结论，但第三方proxy不识别官方backend唯一因果，format/N/协议仍混杂。已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[目标章](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)Ch66 Evaluation Identity/harness/environment/scorer段。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#29719-evaluator-audit必要source)。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Know Before You Fetch: Calibrated Retrieval-Budget Allocation for Retrieval-Augmented Generation](https://arxiv.org/html/2606.29959v1)

精确v1，标准完成。校准已有signal再选0/1/5/abstain；k1仍retrieval call，oracle frontier与部署阈值分开，小reader可反增时延。已有覆盖：`AGENT-RAG`，[目标章](../../../../books/part-07-agent/76-rag.md)Ch76:35–45/458–470跳检索/consumer/全费。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#29959-retrieval-budget必要source)。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Does Verbose Chain-of-Thought Really Help? In-Distribution Evidence that Content, Not Length, Matters](https://arxiv.org/html/2606.30128v1)

精确v1，深入完成。自然same-plan短长与受控rewrite分开比较，validator/OOD redaction仍混杂；不由更长推出纯计算或纯内容因果。已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE`，[目标章](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)Ch8:365–381计算预算/轨迹与中间state消费。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#root首次必要source的实际消费与最终处置)；reader首次准备的六项已由本作者实际消费[R22/R23](../_sources/daily-20260701/REVIEW_20261106.md)，不重复Methods。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [A Stochastic–Geometric Theory of Scaling Laws in Grokking](https://arxiv.org/html/2606.30388v1)

精确v1，标准完成。shell/core与Adam-SDE/scalar扩散假设下的转移时间解释，有限两层代数任务不授AdamW/LLM普适尺度律。仅报告：强先验/近似下的条件解释模型，不作为普通LLM/AdamW训练规律。原始必要机制、条件/对照、直接反侧及全费用见[本轮Source对应项](../_sources/daily-20260701/SUPPLEMENT_20261106.md#root首次必要source的实际消费与最终处置)；reader首次准备的六项已由本作者实际消费[R22/R23](../_sources/daily-20260701/REVIEW_20261106.md)，不重复Methods。未核代码/训练或线上复现，不外推质量、安全或净性能。

### [Pessimism's Paradox: Conservative Offline Training Amplifies Reward Hacking During Online Adaptation in Reasoning Models](https://arxiv.org/html/2606.30627v1)

精确v1，设计反证受影响域深入完成。Qwen3-14B NF4 QLoRA/三1.7B reward ensemble、UltraFeedback与GSM8K/单H10080GB的三β报告不能单独识别offline保守性：onlineκ也随β且各自reference变化。Eq2的proxy−true与负gap解释相反，正部AUGC/轨迹未消歧；高β在线entropy反增、centroid距离更小，Prop5.1与proof/A4方向互相矛盾。不采用完整因果链、真实accuracy损失保证、三点power-law/最优安全β；保作者有限报告。已有覆盖：`TRAIN-DPO`，[Ch34](../../../../books/part-04-training-system/34-dpo.md)68–84与573–583已有reference/support/beta冻结、entropy不授质量与独立held-out outcome；上述metric/因果/entropy保证未闭，三组值不为现有原则增加实验认证。具体原件、条件/代价与反例见[本轮必要Source](../_sources/daily-20260701/SUPPLEMENT_20261106.md#30627尾部具名漏项必要source与受限已有覆盖)，root R28有限NC已独核。仅取得可复算统一normalization轨迹/绝对准确率与独立β/κ对照、纠正entropy理论后定点重开保证。未核代码/复现，未披露实际步数/seeds/墙钟不补造。该一项来自独立尾部具名漏收，局部修正61/47→62/48，不扩新队列。

## 5. 缺口与下一步

普通研究待办：无。已约定的来源检查、具名题摘/日期/必要Source、Books处置与8处实际写后检查均到安全终态，本轮R29 DAY已通过。不再扩新主题、分类或宽目录队列；以下隔离项不作正面证据，也不支撑全渠道无遗漏。

本窗终态保留项（外部来源）：Google Pubs只恢复year级目录，缺Jun30日级历史正文片；MiniMax旧Agent Tech Blog缺该日历史段；arXiv官方相关标题补检的上述失败片只授检索受限。定点重开分别须官方日级索引/dated历史页/相应category目标分页成功原件，不用扩大月份替代。这些范围不支持正面证据、Books、零命中、无遗漏或候选保证。MiMo无日期Flash展示页只授当前具体可见内容，不签历史逐字或全渠道零发布。


日期保留项：[28385 RoboGaze](https://arxiv.org/abs/2606.28385v1)与[28351 HyperSU](https://arxiv.org/abs/2606.28351v1)具潜在贡献，但官方日程下界分别Jun23/Jun4，findable登记上界均Jun30，区间跨BJT日；完整AB/history与原字段已存本次Source，不以Submitted冒公开或把登记日当first。不记确定当窗候选、不评分/入Books；仅在取得官方当日公告片或dated作者首正文时重开该身份，不遍假想发布渠道。

中心主张保留项：ABD（29275）的共享参数同时最优/只按support转移，以及SEVA（29713）的process-reward普遍非零方差/梯度保证已有具体反例，评分与算法/有限经验不删。有效的同时可实现/可分假设及证明、或明确component联合分布/梯度条件及证明到达时，分别定点重开；不以未读附件或多一个component替代该证据。

旧小时窗的五项历史语义增量已有Books anchor与原独核，本轮不重做；新增8处整合已真实保存、自读并经root实际POST通过：Ch7/72（R6）、Ch33 BV（R10）、Ch24 MultiBD（R14）、Ch33 PS-PPO/Ch26 SA-VLA/Ch24 cluster-loss（R17）、Ch33 UCOB（R24），与旧五项分开。

## 6. 复核

本节末三段是旧14候选的历史验收，非本轮日级完成声明。本轮唯一独立reader为root；[R1–R29实际记录](../_sources/daily-20260701/REVIEW_20261106.md)覆盖当日查询/停点、全部48新增准入/必要Source/具体Books处置、8次实际POST，具名纠错/安全与N均有独核，其余明确N按来源/理由分层抽检，未称全导航摘要或全部附件已读。root首次准备的六项必要域已由作者实际消费，不第三遍Methods。R29 DAY实际通过六节/最终62行、旧14逐字/完整旧§4保护、157本地链接、V3与限定working/cached diffcheck；作者已修StableID/候选表断空行/过期推进文字，30627有限NC另经R28。完成状态终存后由同一reader核实际FINAL，最终记录以所链Review为准，机器不代语义验收。

本轮复核者：root（唯一非本Report作者）

本轮结论：R29 DAY通过；八处实际POST通过。外部范围、日期与中心保证隔离仍生效，不授正面Coverage/Evidence或无遗漏保证。

复核者：主任务独立复核（非本报告作者）

结论：通过

独立复核逐项检查 14 个候选的窗口归属、exact-v1 locator、评分与 Books 处置，并重读对应章节正文；五项旧 `Integrate` 的机制命题均已有正文 anchor，不是只有 trace。另对旧队列中的 VLA 可识别性、belief trajectory、RAG hallucination probe、多模态 uncertainty 等高风险排除项，以及应用型 Agent/VLA 项分层抽检；未发现需要恢复的系统性漏项。格式校验与 `git diff --check` 通过。
