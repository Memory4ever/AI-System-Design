# 08-27 · 作者续跑停点

只处理 2025-08-26 北京自然日。承接根会话的 [CALIBRATION](CALIBRATION.md)，完整原响应已从临时文件原样归档为[官方 CS 公告原件](arxiv-cs-20250826-official.html)。独立于根稿记账重新解析原件：869 New、78 Cross、517 Replacement，1,464 个唯一 ID；大小 4,391,049 bytes，SHA-256 与校准稿一致。此是原榜身份分母，不是逐篇筛读分母。

## 独立准入输入

首批 7 个提议（#84/#110/#210/#349/#440/#477/#480）和三个代表排除（#131/#290/#318）仍以 CALIBRATION 为准。作者只复算全部十条榜位和 ID，未将提议写入日报 §3，未签准入；另一个复核者可直接使用已持久化原件，不依赖临时路径。后续标准审阅只展开独立放行的必要域，安全或健康相关材料只采用可分离的良性测量，不取复现操作或临床外推。

## Replacement 状态首轮

在本页 Replacement 的 517 条中，298 条有非空 comments；只用显式撤回、纠错及勘误词定位后核具名信号，不把 298 条元数据当逐版本审阅，不宣称无其它状态信号。

- #1192 [2505.15075v5](https://arxiv.org/abs/2505.15075v5) 与 #1270 [2507.09497v2](https://arxiv.org/abs/2507.09497v2)：精确官方版本页确认正式撤回。前者保留撤回/学术诚信状态，不读取或保存相关载荷；后者是作者信息和同意问题，不冒充技术结果被反驳。二者仅记本窗撤回事实，不评分、不作正证、不进 Books。按论文 ID 定点检查当前 Books 与对应 2025 年 5、7、8 月 Markdown，未找到采用链路；不动旧归属。
- #1282 [DPI-PAC-Bayesian v3](https://arxiv.org/html/2507.14795v3)→[v4](https://arxiv.org/html/2507.14795v4)：原榜称 Theorem 1 typo，实际 §II-A/Eq.1 将概率事件中的「同时对所有假设」改成「先固定假设，再对独立测试集取概率」；正文测试协议原已要求先固定，数值式未变。若用同一留出集挑模型，不可引用单个固定假设的界为整个选择过程作证。是可识别的理论使用边界，不是新家族、不是整篇框架获重证；作者提议按重要修订仅报告、不重复评分，待定点非作者核实，不遍历余下证明。
- #1198 [2505.18397v3](https://arxiv.org/abs/2505.18397v3) 的当前 comments 只报参考文献改正，v3 HTML 可读，v2 HTML 未取得（缓存未命中）。若要立版差，尚须把具体引用改动与采用过的主张关联，不能因出现“纠错”一词直接升格。#1294 榜面明确仅所属机构；#1324 榜面只列措辞、引用与署名，且该领域案例不在项目取证范围，不读操作。

## 日频入口的首批日期切片

| 来源 | 实际查到与止点 |
| --- | --- |
| SRC-OPENAI | [08-26 厂商公开说明](https://openai.com/index/helping-people-when-they-need-it-most/)明确区分短/长对话中保护可靠性及仍待完善的控制，只留防御性的失效边界，不收案例过程。没有同口径的长度分层结果、统一分母或本日已交付修复；[GPT-5 System Card](https://openai.com/index/gpt-5-system-card/)是更早的报告，不借用它把声明写成新实测。暂作为来源信号，不列正式候选；Research Index 历史日期流仍待核。 |
| SRC-ANTHROPIC | 原始新闻入口正常转到[现行官方 Chrome 试点页](https://claude.com/resources/articles/claude-for-chrome)，标 08-25。对照 [8 月 25 日窗原件记录](../daily-20250826/SOURCES.md)的具名去重项，原页也只有同一日期级 08-25；后来更新不回填，不移入本窗。不使用攻击案例或方法。其余 Research 目标日历史目录未核完。 |
| SRC-GOOGLE-AI | [8 月 Research Blog](https://research.google/blog/2025/08/)确有 [08-26 评价量表博文](https://research.google/blog/a-scalable-framework-for-evaluating-health-language-models/)；针对性的布尔准则、动态筛选及一致性/耗时的核心对照早见 [2503.23339v1](https://arxiv.org/abs/2503.23339v1)，[机构论文页](https://research.google/pubs/a-scalable-framework-for-evaluating-health-language-models/)同核。现行博文引用后来的出版链接，不能倒填正式出版。未见足以立新事件的通用评价增量，不迁移临床结果；Google Pubs 和 DeepMind 的当日历史日期流仍未核完。 |
| SRC-QWEN | [旧版英文 Blog](https://qwenlm.github.io/blog/)仍可见一段 08-19 编辑公告到 09-23 安全模型公告，无 08-26 条目；页面指向新站。定点查新站索引的 08-26 文献线索未获正控；旧页不代理新站或当日制品。 |
| SRC-DEEPSEEK | [API 正式目录](https://api-docs.deepseek.com/news/news250821/)在 08-21 V3.1 发布与 09-22 V3.1 更新之间无另一条正式 API 新闻。[英文主站](https://www.deepseek.com/en/)能看具名 Research 项，但未获得当日日流；API 的夹窗不代 Research 或权重变更。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)的 08-22 和 09-05 模型服务公告夹窗，日期定点查询没有新正控；[Kimi-K2 官方 Releases 页面](https://github.com/MoonshotAI/Kimi-K2/releases)明确没有正式 Releases。只签公告切片和该页面，不从正式发行记录缺席推无制品。 |
| SRC-BAIDU-ERNIE | [中文研究目录](https://ernie.baidu.com/zh/research/)与[英文 Blog 第 2 页](https://ernie.baidu.com/blog/page/2/)均在 08-14 FastDeploy 和 09-12 ERNIE 4.5 推理条目之间夹住所见日期段。本次只签中英文目录可见段，不扫普通仓库提交。 |
| SRC-XIAOMI-MIMO | [官方 Paper 目录](https://mimo.xiaomi.com/)的 MiMo-VL（06-04）与 MiMo-Audio（09-19）夹窗；[MiMo-VL 官方 Releases 页面](https://github.com/XiaomiMiMo/MiMo-VL/releases)明确没有正式 Releases。只到论文目录与具名发行页，不代表 Blog 或普通仓库变更。 |
| SRC-TENCENT-HUNYUAN | 用户停查。无请求、无替代。 |

## New / Cross 的第一条具名补检

先在 947 条 New/Cross 的题名里定位前缀/KV 缓存、分布式 serving、专家并行、投机解码、rollout 调度与 attention kernel 的部分词形，只命中原有 #349 和新线索 #840；不是题摘分母或主题完结。新线索 [#840 Flash Sparse Attention exact v1](https://arxiv.org/abs/2508.18224v1) 题摘实有同一 NSA 选择注意力下，小 GQA group 的 kernel 调度替代，分报 kernel、训练、prefill 而不立新的 attention 语义；可作下一批窄准入，最先核模型与 GPU、tile 填充/加载差额、组大小交叉点和基线对齐。作者仓的 [News](https://github.com/Relaxed-System-Lab/Flash-Sparse-Attention#news)只标 2025-08 的代码和论文，不能据此推定更早公开或把 beta decode 合入 v1 的 benchmark。未见项目已收录精确 ID；本轮不取后来的 v2/v3，不提前计正式候选。

下一处可执行：其余日频入口、已有日期切片缺失的具名正式制品、New/Cross 的本窗主题补检，以及重要修订受影响层。先做可独立推进的来源和状态，不等待首批准入去扫整栏。没有确认的实际按需扫描，未使用 Catchup；未写日报、Books、索引或 State。

## 2026-11-24 续跑定位

上述是 11-23 历史停点，不是当前待办镜像。作者按既有独立准入复用首批原件，新的实际正文、分批审核输入和机构缺口见 [日报 §3–6](../../27/README.md#3-候选与判断)与 [AUTHOR_TAIL 的续跑段](AUTHOR_TAIL_20261123.md#2026-11-24-续跑与分批交接)。#1198 已取回精确 v2 PDF，不再按全文不可得阻塞；只有受影响引文结论待非作者抽查。旧首批准入及原始文件保留原样，未替 Avicenna 签 Evidence、Books 或 DAY。
