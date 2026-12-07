# Daily 2024-11-19：发现、归属与筛选原始依据

窗口：北京时间 2024-11-18 自然日。检查执行日期：2026-12-02（+08:00）。只查本日每日来源及受具体线索触发的原件；不扫描每周入口、Catchup 或其他日报。

## arXiv 公告原件和筛查边界

- 唯一公告集合：[Wayback 保存的 arXiv cs/new RAW](https://web.archive.org/web/20241118023455id_/https://arxiv.org/list/cs/new)，源站标题 `Showing new listings for Monday, 18 November 2024`，正文 1,677,286 字节，SHA256 `9fc72e2e7108ae23428e21a699b15714bce72d11437c48096a16adb643488979`。一页完整到 `item563`：New 332、Cross 37、Replacement 194；段锚 `item0`、`item333`、`item370`。这些是 CS 宽榜记录，不是贡献数、逐项待办或独立家族统计。
- 参照[适用当时的 arXiv 规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：美东周四 14:00 至周五 14:00 截点提交的正常公告批次在周日晚间，本批按美东冬令时周日 20:00 转为周一北京时间 09:00；档案标签是公告日，抓取戳只证当时有页面。没有把 ID 的 v1 提交时间、PDF 封面日期、编目页日期或新分类转列误作首公开。New/Cross 按 ID 和家族归并，Replacement 只对相应本批显示版本判实际增量。
- 主题取交集：`cs.CL/LG/DC/AI` 的基础架构、长上下文/注意力、量化/剪枝/优化器、MoE/通信、偏好及推理；`cs.CV/RO` 的多模态表示/生成、视觉动力学、VLA；`cs.AR/PL/OS/PF` 的 LLM 低精度、并行执行与性能；`cs.IR/MA` 的模型路由、检索、记忆、规划和协作。用 transformer、reasoning、language model、foundation、vision-language、generative/diffusion、attention、microscaling、quantization、pruning、variance reduction、expert、parallel、GPU、memory、reflection、planning、decoding、sparsity、distillation、world model 等同义线索窄取，再浏览分类标题补漏（如 Guard、CART、MARS）；不靠词命中判入选。主题命中及歧义项读全题摘，入选与复核例见下。明确医疗诊断、科学应用、非模型系统任务或通用图像处理不进入证据队列。
- 版本入口优先 `https://arxiv.org/html/{exact-version}`，原件有截断时改用同版 PDF；必要才逐段比较上一实质版本。书稿未使用未复现的性能/安全结论；安全仅保独立、无操作细节的防御判读。

本日入选事件在同一期公告的位置（源站 URL 追加 `#itemN` 即可核原题摘）：

- 首次论文：`49=2411.09837`、`59=2411.09858`、`83=2411.09909`、`112=2411.09968`、`127=2411.09998`、`130=2411.10003`、`187=2411.10115`、`217=2411.10180`、`255=2411.10257`、`260=2411.10272`、`318=2411.10414`、`327=2411.10436`、`328=2411.10438`、`329=2411.10440`、`332=2411.10446`；均取 v1。
- 重要修订/扩展：`100=2411.09945v1`（旧 `2310.07152` 家族扩展）、`481=2410.04422v5`（完整 HTML v4/v5 分别 335,897 / 345,267 字节，§4.3.3 增列表法对照，附录未删）、`482=2410.06169v2`、`484=2410.07571v2`。

## 每日机构入口

| 来源 | 本窗入口、停止点和结果 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) 从 11-19 07:00 GMT 的 Rox 客户稿至 11-15 00:00 GMT 的法国站点稿，两条转换北京时间后仍夹住本窗；无窗内条目。 |
| Anthropic | [Research](https://www.anthropic.com/research) 按 2024-11-18 和项目主题定点；[历史前页](https://web.archive.org/web/20241118071816id_/https://www.anthropic.com/research) 与 [历史后页](https://web.archive.org/web/20241120012651id_/https://www.anthropic.com/research) 的可见 `publishedOn` 字段，新增 `statistical-approach-to-model-evals` 为 `2024-11-19T16:11:00.000Z`（北京 11-20），非本窗。API 变更 11-13 → 11-20，透明度文档 Nov 19 均不算当日技术事件。只核可见目录与 API 时序。 |
| Google / DeepMind | [DeepMind Blog 第 8 页](https://deepmind.google/blog/page/8/)、[Publications 第 3 页](https://deepmind.google/research/publications/page/3/)、[Google Research 2024 目录](https://research.google/pubs/?category=2024) 与 [Gemini API 变更日志](https://ai.google.dev/gemini-api/docs/changelog) 11-14 → 11-21 夹段；站内/站域限定 11-18、模型/基础设施/多模态主题，未确认新技术事件。当前年/月目录和检索不是完整历史日导出。暂停的特定 Google/OpenReview 家族不以标题、镜像或其他入口绕查；两条独立 arXiv 线索的可分性另见报告 §5，不扩大为暂停整个 Google。 |
| Meta / FAIR | [Publications 日期段](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12) 查 11-14 到 11-20 相邻条目与 Llama 关联公告。正式 Meta 刊载给 Guard Vision 标 11-20；官方 arXiv v1 本窗公开（公告 `item318`），权重/原 model card 是较早事件，不重计。相邻 Guard 3-1B-INT4 [论文](https://arxiv.org/abs/2411.17713) 的 Nov 18 21:42 UTC 是提交，不在本公告；[Meta 刊载](https://ai.meta.com/research/publications/llama-guard-3-1b-int4-compact-and-efficient-safeguard-for-human-ai-conversations/) 标 11-20，和 9 月模型事件不混算。 |
| Qwen | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 日期前后原件为 11-15 Context Length 1M 和 11-28 QwQ；11-18 无当日项目主题稿。 |
| DeepSeek | [官方研究与动态](https://www.deepseek.com/news/)、[API Changelog](https://api-docs.deepseek.com/updates/) 限 2024-11 与当日；近窗 [R1-Lite-Preview](https://www.deepseek.com/en/news/r1-lite-preview/) 官方标 11-20，非本窗。 |
| Moonshot / Kimi | [官方平台 Blog](https://platform.kimi.com/blog)、[版本日志](https://platform.kimi.com/docs/changelog) 11-04 → 12-02 日期段和 [MoonshotAI](https://github.com/MoonshotAI) 按 2024-11-18 日期、长上下文/Agent 定点补检；日志无当天变更，未确认其他当日主题发布。 |
| Tencent Hunyuan | 用户暂停本源及不可分衍生项；未发请求或做绕查。腾讯其他独立公开团队不据机构名一刀切，逐项核材料身份和基座。 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research) 首查已显示的日期列表；定点查 [zai-org](https://github.com/zai-org) 与其原公开项目及[发布说明](https://docs.z.ai/release-notes/new-released) 的 GLM-4 时代主题/本日，未确认本日技术发布。当前站点未提供完整 2024 历史日切片。 |
| ByteDance Seed | [官方论文 API 页 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)、第 20 起始页，type 2 博客相同页，`x-tt-locale: US`；四个返回的英文条目数 19 / 18 / 2 / 0，不以服务总数 52 / 31 当实际读到数。论文页 0 夹段 LSH-MoE `1731427200000` → DSTC `1732032000000`；第 20 页已早于本窗。另定点 [MARS Seed 书目](https://seed.bytedance.com/en/public_papers/mars-unleashing-the-power-of-variance-reduction-for-training-large-models) 和 [作者仓库](https://github.com/AGI-Arena/MARS)，以当日公告当首次论文口径，不把后收录当新家族；仓库元数据不能定早稿正文公开。 |
| 百度文心 | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 当日主题补检，[文心千帆 2024 年 11 月官方档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) 相邻更新是 11-14、11-20，段内无 11-18。 |
| Xiaomi MiMo | [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo) 的初代出版物与 release 在 2025-04，源项目在 2024-11 尚不存在。 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[MiniMax-AI](https://github.com/MiniMax-AI)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 限定 2024-11-18 与模型/多模态/平台；官方 2024 [Partner Day 技术发布](https://www.minimax.io/news/3-billion-interactions) 08-31、[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 2025-01-15 是窗外。未找到本日命中；现代索引不能代作 2024 逐日全档。 |

## 首公开、代际与版本去重

对有明示会议/早报告信号的未暂停家族，定点查 `api2.openreview.net/notes/search`，用精确题名、`content=title&limit=8`，只取同题正文且 `readers: ["everyone"]` 的有效 `odate`，不把索引条目 `odate=null` 或投稿时间当公开。

| 身份 | 已核的日期及内容，不进入本窗新家族 |
| --- | --- |
| [2411.09816](https://arxiv.org/html/2411.09816v1) / [ICLR OpenReview](https://openreview.net/forum?id=tGsumqfOUk) | `1728008565725`，北京 10-04；`everyone` 条目带原匿名 PDF。相同共享底、稀疏因子、SVD 初始化、块重构，连 DeiT-B/Swin-L MLP 参数与精度对照都一致；本窗公告 `item40` 是后收录。 |
| [2411.09893](https://arxiv.org/html/2411.09893v1) / [ICLR OpenReview](https://openreview.net/forum?id=Zf7EFQt04n) | `1728008565725`，北京 10-04；`everyone` 条目带原匿名 PDF。相同三层层级、自监督地图代理、WayNet 和低层离散避障，且同为 Image-Goal Navigation；本窗 `item76` 不足以建立新机制或重要修订。 |
| [2411.10175](https://arxiv.org/abs/2411.10175v1) / [NeurIPS](https://openreview.net/forum?id=LvAy07mCxU) | `1730873985515`，北京 11-06。公开条目携正文；同一 PVR 比较 DreamerV3/TD-MPC2 和模型从头学、样本效率/域外泛化负面结果；11-18 arXiv 是后收录，不因负面而排。 |
| [2411.10442](https://arxiv.org/html/2411.10442v1) / [InternVL 官方 MPO 原发布](https://internvl.github.io/blog/2024-11-14-InternVL-2.0-MPO/) | 作者 11-14 的精确原项目技术页，含 DPO/BCO/SFT、MMPR 的图像无标签配对与可比较评价。早发正文与论文同核；不误作 11-18 首公开。 |
| [2310.02170v2](https://arxiv.org/html/2310.02170v2) / [COLM](https://openreview.net/forum?id=XII0Wp1XA9) | `1724633541260`，北京 08-26。正式条目同一动态组队与推理重配；v2 足有实质改写，和原 COLM 正文/摘要确认的新增执行语义不是此次才出。 |
| [2404.02827v3](https://arxiv.org/html/2404.02827v3) / [NeurIPS](https://openreview.net/forum?id=0uXtFk5KNJ) | `1730873881266`，北京 11-06。v2→v3 确实加 Llama 3-70B/四 A100 80GB、更新谱和 SGD 消融，正式会稿已有这些（§3/表 6/图 2–3）；不把 arXiv 后收录当首次增量。 |
| [2410.08119v2](https://arxiv.org/html/2410.08119v2) / [NeurIPS](https://openreview.net/forum?id=gxMfNArldP) | `1730873857823`，北京 11-06。新增跨层熵代理对照与 OpenFlamingo 3B 分布验证，在会议正文同版附录 A–C 已在；不重计。 |
| [2411.05818v2](https://arxiv.org/html/2411.05818v2) / [NeurIPS](https://openreview.net/forum?id=Jf40H5pRW0) | `1730873845407`，北京 11-06。正文的私有训练语料与请求数据要分别定义暴露面，在早会稿已出现；v2 不增新的适用威胁条件。只保防御性边界，不复现暴露。 |
| [2411.08933v2](https://arxiv.org/html/2411.08933v2) / [TMLR](https://openreview.net/forum?id=99GovbuMcP) | `1723029957710`，北京 08-07。对应置信选择和 ImageNet/CIFAR 认证范数；v2 长附录是已接受稿，本窗不把附录回填当新的大模型安全证据。 |

当窗四个容易误判的日期：[LLaVA 作者项目](https://github.com/PKU-YuanGroup/LLaVA-CoT)明确 11-18 论文、11-20 权重、11-28 数据集且有 2025-01-02 AI2D split 勘误；AMXFP4 的 [ACL ARR 正文条目](https://openreview.net/forum?id=e1UF51Ss2g) `1746821355472` 为后公开；MARS 的 [ICML 正文条目](https://openreview.net/forum?id=NrcKQ3ASLZ) `1750230982484` 为后公开；[Guard Vision OpenReview 备用条目](https://openreview.net/forum?id=GY9n5CGRbF) 没有有效 `odate`，只采用本窗 arXiv 公告和可区分的正式官网/权重事件。

## 代表性贡献排除及修订约束

| 公告项/家族 | 读过的主要增量和取舍 |
| --- | --- |
| [2411.10083](https://arxiv.org/abs/2411.10083v1) Xmodel-1.5 | 新 1B 多语言模型和泰语测评集；不同语言成绩有用，但题摘不能区分是采样、训练目标还是规模带来改变量，没有新的训练系统约束。 |
| [2411.09947](https://arxiv.org/abs/2411.09947v1) LoRA-LiteE | 以 SFT/LoRA 预测 Arena 偏好后 ensemble；偏好预测得分不证生成策略对齐，也无新偏好优化机制。 |
| [2411.10323](https://arxiv.org/abs/2411.10323v1) Claude GUI 案例 | 固定已发布的 Computer Use 与示例框架；展示实例，不建立规划、校验、回滚或运行时比较的可复用分界。 |
| [2411.09944](https://arxiv.org/abs/2411.09944v1) SlimLM | Galaxy S24 与文档助手若干固定模型/长度的局部取样；报告部署可行性，但没有可比跨栈决策证据或新执行机制。 |
| [2411.10055](https://arxiv.org/abs/2411.10055v1) 气候科学文献 | AI for Science 暂缓，既有模型做垂域检索不是通用 RAG 训练/索引证据。 |
| [2411.09921](https://arxiv.org/abs/2411.09921v1) GROUNDMORE | 像素掩码运动问答数据和 MLLM→SAM→时序定位 baseline；增加任务断面有价值，题摘的相对任务成绩不区分空间 grounding 与推理，未证明不同设计必须改选。 |
| [2411.10016](https://arxiv.org/abs/2411.10016v1) 间歇机器人监督 | 应用已有视频模型做查询摘要，实测 30 人提高检索但增耗时；界面设计试验没有新的 planner、状态模型或闭环控制边界。 |
| [2411.10145](https://arxiv.org/abs/2411.10145v1) 长文数值工作流 | 大小模型+提取+外部算术的局部组装，两个任务基准增益不足以把已有 typed tool/状态分责改成新机制。 |
| [2411.10156](https://arxiv.org/abs/2411.10156v1) SDI | 小范围二元题上合成数据干预，未区分合成数据/训练额外预算/提示人口；不能据此修改 sycophancy 的成因或部署判断。 |
| [2411.10163](https://arxiv.org/html/2411.10163v1) Compound-QA | 将既有 QA 合成复合提示，八模型局部降分和拆问可恢复；顺序、评价协议与生成设定改变，无独立证据证明新增分项击中此前未知的机制，作为普通 benchmark 不入选。 |
| [2411.10213](https://arxiv.org/abs/2411.10213v1) SWE-bench Lite | 若干既有系统的回顾性比较，不把跨系统差异归因单一执行组件；只记测试隔离和验证边界，未读取或转述任何攻击/漏洞复现方法。 |
| [2411.10069](https://arxiv.org/html/2411.10069v1) AVSS/EAVSS | 观测激活方差与稀疏度再做层剪枝和对比训练；两个改动的效用、能力保持和幻觉因果未分离，不采用其通用层级判据。 |
| [2411.10171](https://arxiv.org/abs/2411.10171v1) Imagine-2-Drive | CARLA 场景组合 action-conditioned world model 和 diffusion actor；题摘只给 simulator 特定回报，尚未把拟合多峰、动力学误差或策略净收益隔离成新设计结论。 |
| [2403.17710v3](https://arxiv.org/abs/2403.17710v3) | 涉安全的当日 replacement，原注释刊载 CCS 2024；风险为低信任内容影响评审，不用攻击操作作证据。已限版本/防御语义，未建立本窗有新的可采用防御约束。 |
| [2402.00888v2](https://arxiv.org/abs/2402.00888v2) | 受限修订主题查漏：更新调查分类、术语、概览和防御引用；没有原源可比新防御评估。不纳入操作性段落。 |
| [2408.14090v2](https://arxiv.org/html/2408.14090v2)、[2409.17550v2](https://arxiv.org/html/2409.17550v2)、[2411.09510v2](https://arxiv.org/html/2411.09510v2) | 分别主要补既有互联实验 artifact 段、补代码链接、以及保留同一通信量化范围；未把格式/代码链接或无新增受测机制的 replacement 当新推理收益。 |
| [2212.02098v2](https://arxiv.org/html/2212.02098v2)、[2406.05191v4](https://arxiv.org/html/2406.05191v4)、[2410.14979v5](https://arxiv.org/html/2410.14979v5)、[2410.19715v2](https://arxiv.org/html/2410.19715v2) | 按记忆架构、解释诊断、CRT 题型压力、环境生成分别对过受影响正文位置；标题/图号/表述/会刊编排不足以构成已核的设计结论变化。 |
| [2407.15527v2](https://arxiv.org/html/2407.15527v2)、[2408.06740v3](https://arxiv.org/html/2408.06740v3)、[2410.09298v2](https://arxiv.org/html/2410.09298v2) | 概念规则干预补表、DiffLoRA 增局部人评、线性回归 DeepOSets 增 Janossy pooling 对照。前两者新增证据不改变 selector/规则与超网络生成 adapter 的机制或已支持边界；后者 k-ary 配对的对照只在合成低维线性算子，不能变成大模型 ICL 效率结论。 |

未列宽榜全部条目；不把并未展开的领域、用户暂停项或未核数据当作零命中。
