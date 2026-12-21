# Daily Research — 2023-11-09

**规范：** V3
**窗口：** 2023-11-08 ～ 2023-11-08
**补充窗口：** 2023-11-08 ～ 2023-11-08
**窗口说明：** 按用户要求保留既有候选 URL 与日期，补查与原窗为同一北京时间自然日；不改变归档。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T21:28:22+08:00

## 1. 结论

§3 有 46 个记录家族：42 项有本窗证据及 Books 判断，另有 4 条按原 URL 和公告日期保留、归属受阻，不计作本窗新增。MiMi 和 FISH-DIP 分开训练路径与最终容量；关键词检测对照揭示预注册条件缺失时的退化，属性负例修订给出检索与属性判别的相反排序。Ch49 流水线切分证书只对给定代价模型有效，实际改动和整日报告已分别通过独立复核。单项归属及机构历史缺口按 §5 定点重开。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1457 项按 BJT 无本日条；[API 更新账](https://developers.openai.com/api/docs/changelog)夹窗项 11-06/11-30；[当窗运行事件](../_sources/daily-20231109/DISCOVERY.md#机构实际切片)未披露当时的新机制，论坛重述前窗 DevDay；五个当窗 Research 叶页对应已知旧发布，其中 [CLIP 回放实读](../_sources/daily-20231109/DISCOVERY.md#独立末核来源切片与正文口径)显示正文为 2021-01-05。 | 受阻 | 其余四个历史回放未恢复，原 Research 目录 API 的 CDX 503；重开须同期 Research 目录/分页正文或文件实际改版回执，不把捕获时刻当发布。 |
| SRC-ANTHROPIC | [Research 扩边 exact CDX](../_sources/daily-20231109/DISCOVERY.md#历史目录捕获的北京时间边界)唯一捕获在 BJT 11-09 00:40:30；现站 2/12/16 页参数没有推进到历史条目，sitemap 恢复的两份 10 月对齐论文、11-05 政策文章均窗外。[TPU v5e 合作公告](https://www.prnewswire.com/news-releases/google-announces-expansion-of-ai-partnership-with-anthropic-301981815.html)为 11-08 12:00 ET，即 BJT 11-09 01:00。 | 受阻 | 具名公告已排除；缺同期 Research 日期切片。只在恢复该切片或有发布日的具名原厂技术叶页后重开。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 8/9 页](https://deepmind.google/research/publications/page/8/)隔日夹窗，只有 11-08 [Role Play](https://deepmind.google/research/publications/35223/)，[五月同核心](https://arxiv.org/abs/2305.16367v1)；[Google Research 月档](https://research.google/blog/2023/11/)12 条，AltUp 在[一月稿](https://arxiv.org/abs/2301.13310v1)已公开。[Google Research Publications 年筛的四项主题查询](../_sources/daily-20231109/DISCOVERY.md#续查配额位置与官方历史入口)实读至末页，58 条未去重。 | 受阻 | 具名年筛与精选目录已查，未取得同期带日 Publications 全目录。重开同期目录或具名可绑定当日的官方新正文；不拿年标签代公开日。 |
| SRC-META-AI | [Publications](https://ai.meta.com/research/publications/) exact CDX 200 空；[官方博客第 7 页](https://ai.meta.com/blog/?page=7)实跨 10-20/11-15，主题含视觉、多模态与 FAIR。[旧域 FAIR](../_sources/daily-20231109/DISCOVERY.md#历史目录捕获的北京时间边界)确有窗内首页捕获，回放 503，旧 `/publications/` 和 `/feed/` 确址无捕获。另有 Meta 作者 #531 同日修订的具名证据。 | 受阻 | 博客无当日条只限该切片；等同期旧域首页、论文目录或具名叶页原件。#531 的早公开证据独立按修订停点处理。 |
| SRC-QWEN | [原版项目发布账](https://github.com/QwenLM/Qwen/blob/main/README.md#news-and-updates)在 10-17／11-30 夹窗；[官网 RSS](https://qwenlm.github.io/blog/index.xml)实读 44 条、无 2023 条目。两个公开代码分支和 [14B-Chat/VL-Chat](../_sources/daily-20231109/DISCOVERY.md#具名-new-与模型仓续查)、[7B-Chat/VL](../_sources/daily-20231109/DISCOVERY.md#续查配额位置与官方历史入口)模型仓定日无记录。 | 受阻 | RSS 缺历史年档；只恢复同期可读博客或具名厂商新正文，不把当前四个模型分支当作完整官方发布账。 |
| SRC-DEEPSEEK | [Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-07&until=2023-11-08)网页四条，无下一页，按 BJT 均是 11-07；[33B/6.7B instruct](../_sources/daily-20231109/DISCOVERY.md#具名-new-与模型仓续查)和[6.7B base/1.3B instruct](../_sources/daily-20231109/DISCOVERY.md#续查配额位置与官方历史入口)有界模型仓无当窗 main 提交。实读[官网捕获](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)给出 Coder 技术页链接，但抓取在 BJT 11-07 23:19:28。 | 受阻 | 仅关闭列明的五个分支切片；官网与其链接的 Coder 技术页均缺当窗捕获。恢复同期发布账或带日期、确版的具名厂商材料再重开。 |
| SRC-MOONSHOT | [Cookbook master 定日网页](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/master/?since=2023-11-07&until=2023-11-08) 0 分组；[组织有界仓清单与提交](../_sources/daily-20231109/DISCOVERY.md#发行人文本和现存开源组织)显示仅两个现存早仓，默认分支无当窗提交。[官方博客](https://platform.kimi.com/blog)实读 26 条，最早显示 2024-05-29。 | 受阻 | 当前目录下界晚于历史窗，恢复同期官方长上下文文章或定日发布账再重开；现存仓切片不能代网站。 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，未访问。 | 受阻 | 仅在用户明确解除暂停后恢复。 |
| SRC-ZAI | 官网 Research exact CDX 空；[ChatGLM3](https://github.com/THUDM/ChatGLM3/commits/main/?since=2023-11-07&until=2023-11-08)有当窗技术 PR [#214](https://github.com/THUDM/ChatGLM3/pull/214) 与文档 PR [#176](https://github.com/THUDM/ChatGLM3/pull/176)，[CogVLM](https://github.com/THUDM/CogVLM/commits/main/?since=2023-11-07&until=2023-11-08)两条当窗前 README；[6B/32K 制品仓](../_sources/daily-20231109/DISCOVERY.md#续查配额位置与官方历史入口)无当窗 main 提交，[现发布说明](https://docs.z.ai/release-notes/new-released)读至最早可见 2025-09-30。 | 受阻 | 现有代码与制品切片完成；历史研究页前缀档 503，需同期研究目录或具名技术叶页，不代官网覆盖。 |
| SRC-BYTEDANCE-SEED | [现站论文目录前端分页实核](../_sources/daily-20231109/DISCOVERY.md#seed-论文目录实际翻页)2023 年英语公开清单 3 页共 11 条，现总数也为 11；夹窗日期字段折算后为 BJT 10-20 SALMONN 与 11-18 Make Pixels Dance。[博客端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)无 2023 条，现存组织仓始于 2024。 | 受阻 | 现页已读尽，旧查询声明 12 而仅给 11 的实体差异仍未恢复；只在得到可定位缺项的公开同期快照或具名定日发布时重开，现目录不代历史全量。 |
| SRC-BAIDU-ERNIE | [ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-11-07&until=2023-11-08)网页日筛 0 分组；[中文博客首页](https://ernie.baidu.com/blog/zh/)实读 6 个 2026 日期，[研究目录](https://ernie.baidu.com/zh/research/)实读 19 个日期，最旧 2025-06-30。[发行人](https://ir.baidu.com/baidu-general-business)把 EB4 公开订阅明确写为 11-01，非当窗。 | 受阻 | 站点目录晚于历史窗；需要同期技术文章/原厂发布账，单分支空及 11-01 订阅日期不补技术覆盖。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记 2025-04 首个开源 MiMo 推理模型。 | 不适用 | 不扩展到小米其它 AI 工作。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog) exact CDX 200 空；[中文入口](https://www.minimaxi.com/blog) 实取当前首屏 23 个日期元素。现存组织仓、Agent Tech Blog 均始于后窗；[发行人里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf#page=204)在窗前后分别记 abab5.5 与 abab6，但 Speech-01 只定到 2023-11。 | 受阻 | 只在恢复 Speech-01 有具体日期的同期技术原件、或其它具名当窗模型技术发布时重开；不把月标签或现代目录当当窗记录。 |
| SRC-ARXIV | [同期原榜与实际主题停点](../_sources/daily-20231109/DISCOVERY.md#当日主题筛选的停止位置)，367 New、43 Cross、267 Replace 原始榜位。完成项目主线的题摘查漏、跨类去重、具名新证据与[实质修订的直接父子比较](../_sources/daily-20231109/REVISION_REVIEW.md#最后一组父子确版与反侧)。 | 已检查 | 只及总榜合同主题切片；单分类历史索引补检 503。具名早稿和制品隔离见 §5，不以总榜或候选数担保无漏。 |
| SRC-OPENREVIEW | [定点同题搜索](../_sources/daily-20231109/REVISION_REVIEW.md#具名会议公开时钟复算)及[末批公开字段](../_sources/daily-20231109/DISCOVERY.md#最后补定的窗前同题及恢复点)只用于精确家族的去重、归属核查。 | 受阻 | 部分窗前公开 note 可定日，初显附件不可绑定；只按 §5 指定实验、公式或文本恢复，不以晚稿或当前摘要回填。 |

## 3. 候选与判断

以下为作者定点核对的本窗候选及四条保留原 URL、日期的隔离行。隔离行不计作本窗新增、来源覆盖或 Books 证据。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Orion v1](https://arxiv.org/html/2311.03470v1) | 2023-11-08 | 加密推理映射代价含布局和 bootstrap，不仅局部卷积，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Linear Representation Hypothesis v1](https://arxiv.org/html/2311.03658v1) | 2023-11-08 | 原拟评分 2 + 2 + 3 = 7；仅留 arXiv 公告日，§3.1 定理与 Fig. 5 的当窗差额未确认 | 受阻 | 暂缓：隔离，不作本窗正面证据、覆盖或 Books；见 §5。 |
| [Dissecting Runtime Performance v1](https://arxiv.org/pdf/2311.03687v1) | 2023-11-08 | 用形状和测量分层反证单算子效率等于训练时间，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Pipeline Parallelism for DNN Inference v1](https://arxiv.org/pdf/2311.03703v1) | 2023-11-08 | 区分图划分可行上界与给定代价的瓶颈下界，3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 窄段](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从逻辑可行域进入编译后的物理计划)，root 独立实际 POST 通过 |
| [RL Fine-tuning Extractability v1](https://arxiv.org/html/2311.04046v1) | 2023-11-08 | 分开可提取性和训练反例对 RL 使用特征的影响，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Rephrase and Respond v1](https://arxiv.org/html/2311.04205v1) | 2023-11-08 | 解耦问题重述与回答并点证改写换意图的风险，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LITE v2](https://arxiv.org/html/2310.18581v2) | 2023-11-08 | 重要修订：同家族新增 13B 的早退 FLOPs 验证；不重复评分 | 深入完成 | 仅报告：计算量不等 decode 墙钟收益 |
| [Atom v2](https://arxiv.org/html/2310.19102v2) | 2023-11-08 | 重要修订：低位宽质量表修数，恶化方向不能用初版替代；不重复评分 | 深入完成 | 仅报告：对应精确实验版本，不是新量化机制 |
| [GQKVA v1](https://arxiv.org/html/2311.03426v1) | 2023-11-08 | Q 与 K/V 分组是两条配置轴，同 ViT 训练中参数、精度与耗时不等幅变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不改生成阶段的分组取舍 |
| [Explanation Uncertainty v1](https://arxiv.org/html/2311.03533v1) | 2023-11-08 | 自报置信与两类解释稳定性分测，再用忠实度代理查反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史评测对照，不等可验证的推理轨迹 |
| [Noisy Pair Corrector v1](https://arxiv.org/html/2311.03798v1) | 2023-11-08 | 把错配检测与软纠正分开，检索指标不随二者一同改善；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索训练的局部噪声处置 |
| [Generative Negative Mining v1](https://arxiv.org/html/2311.03964v1) | 2023-11-08 | 增加图像侧生成难负例；与仅微调 COCO 比能检查匹配语义而非只换数据域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能孤立双向生成的独立增益 |
| [Sequence Continuation Circuits v1](https://arxiv.org/html/2311.04131v1) | 2023-11-08 | 方向不对称的跨任务子图迁移反证“共享头等于共享整条回路”；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限 GPT-2 Small 与三个合成任务 |
| [Shared Invariances v1](https://arxiv.org/html/2311.04166v1) | 2023-11-08 | 固定 reference 上扰动响应的共享程度，反证单报 IID 准确率差足以刻画蒸馏行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限选定扰动与 reference |
| [RMT v4](https://arxiv.org/html/2309.11523v4) | 2023-11-08 | 重要修订：修正同配置分割指标，不能沿用 v3 数值；不重复评分 | 深入完成 | 仅报告：未披露重跑设置 |
| [ChatGLM3 #214](https://github.com/THUDM/ChatGLM3/pull/214) | 2023-11-08 | 复合 demo 在生成前区分配置预算与模型上限，提前返回普通消息；3 + 1 + 1 = 5 | 深入完成 | 仅报告：局部界面正确性，不是新版 API 契约 |
| [HIDA v1](https://arxiv.org/html/2311.03379v1) | 2023-11-08 | 分级 IR 将数据流/节点内并行和存储 bank 分责，保留 FPGA 资源不匹配的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限 HLS 栈与作者负载 |
| [TWIST v1](https://arxiv.org/html/2311.03622v1) | 2023-11-08 | 用模拟器特权状态教师为观测学生提供动态监督，区分交互效率与配对数据、教师训练费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非通用真实闭环结论 |
| [InMeMo v1](https://arxiv.org/html/2311.03648v1) | 2023-11-08 | 冻结骨干时可训练示例边框不是添加越多越好，图像/标签/查询位置有可测反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉特定任务及已测提示位置 |
| [LLM Metrics Prompting v1](https://arxiv.org/html/2311.03754v1) | 2023-11-08 | 评分与解释任务各自校准，加入示例或打分聚合会反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文本摘要评价的局部对照 |
| [BEQUE v1](https://arxiv.org/html/2311.03758v1) | 2023-11-08 | 用检索器反馈排序改写并分开相关性和新增覆盖，候选数调大并不支配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用业务下的可测权衡 |
| [Meta-Adapter v1](https://arxiv.org/html/2311.03774v1) | 2023-11-08 | 原拟评分 2 + 2 + 2 = 6；仅留 arXiv 公告日，门控与 Table 2 的当窗差额未确认 | 受阻 | 暂缓：隔离，不作本窗正面证据、覆盖或 Books；见 §5。 |
| [SFERD v1](https://arxiv.org/html/2311.03830v1) | 2023-11-08 | 蒸馏区分教师和学生的空间拟合，并显示增加训练阶段仍可能降低质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不将 NFE 改写为等墙钟 |
| [FLORA v1](https://arxiv.org/html/2311.03912v1) | 2023-11-08 | 从统一 rank 改为逐算子选 rank，压缩可与动态 token 裁剪共存但精度需另验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：搜索账、FLOPs 与实际部署费用分开 |
| [Explicit Planning v4](https://arxiv.org/html/2303.15714v4) | 2023-11-08 | 重要修订：PrOntoQA 的最终验证输入与结果表改变，保留不同深度的反向对照；不重复评分 | 深入完成 | 仅报告：对比协议改变，非逻辑规划新机制 |
| [BPO v1](https://arxiv.org/html/2311.04155v1) | 2023-11-08 | 冻结回答器，训练独立改写器并用偏好反馈对照普通重写；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不等零训练或等总预算 |
| [OtterHD v1](https://arxiv.org/html/2311.04219v1) | 2023-11-08 | 可变视觉 token 预算带来小目标细节反侧，和训练分辨率及通用基准分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有 Fuyu 架构下的局部评测 |
| [EMMA v1](https://arxiv.org/html/2311.04067v1) | 2023-11-08 | 在同一多模态输出接口表达行动及澄清，是否允许澄清会改变统一与模块方案排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限离线或模拟环境 |
| [Rust Proof Synthesis v1](https://arxiv.org/html/2311.03739v1) | 2023-11-08 | 证据必须分自动通过、约束传播/反馈和人手修正，不能把验证器通过率都算模型能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一般验证评价，不采程序或安全操作 |
| [LD4LG v2](https://arxiv.org/html/2212.09462v2) | 2023-11-08 | 重要修订的归属受阻；保留原 arXiv 修订公告日，训练墙钟、质量反侧及 QQP 对照的当窗差额未确认；不重复评分 | 受阻 | 暂缓：隔离，不作本窗正面证据、覆盖或 Books；见 §5。 |
| [ODE/SDE Training Weight v2](https://arxiv.org/html/2306.02063v2) | 2023-11-08 | 重要修订的归属受阻；保留原 arXiv 修订公告日，CIFAR-10 权重对照的当窗差额未确认；不重复评分 | 受阻 | 暂缓：隔离，不作本窗正面证据、覆盖或 Books；见 §5。 |
| [LRP2 v1](https://arxiv.org/pdf/2311.03788v1) | 2023-11-08 | 将中间层访问事实与输出语言分开，检索正确率与跨语正确集重合也各测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型、定型答案池及择层上界 |
| [Heavy-Tailed Noise v1](https://arxiv.org/html/2311.04161v1) | 2023-11-08 | 对称重尾与非对称余项分开处理，稳健估计的收益取决于梯度调用预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：结构化噪声与凸目标，非通用训练优化器对照 |
| [Scene-MMKG v1](https://arxiv.org/pdf/2311.03783v1#page=8) | 2023-11-08 | 同一导航骨干分别核知识源和视觉检索去噪；更短路径不保证更高未加权成功率，2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限的室内导航和离线定位，不作闭环知识授权 |
| [What is Lost in Knowledge Distillation? v1](https://arxiv.org/pdf/2311.04142v1#page=3) | 2023-11-08 | 同一教师的层、宽度和头数消融显示削减头数可同时损吞吐和部分任务质量，2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 RoBERTa/GLUE/V100 比较，不增设通用压缩规则 |
| [MiMi v1](https://arxiv.org/html/2311.03873v1#S4.T2) | 2023-11-08 | 把训练起始宽度和最终适配器容量分开，按双投影共同缩减；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30 已区分训练探索、实际裁剪与部署成本；只新增非 LoRA 视觉适配器的局部反例 |
| [JaSPICE v1](https://arxiv.org/pdf/2311.04192v1#page=6) | 2023-11-08 | 旧日语评分器在不同字幕任务人口重验，并增加同人口人评参照，2 + 1 + 2 = 5 | 标准完成 | 仅报告：绑定日语数据、参照与相关性；不重收 3 月方法、旧 STAIR 对照或消融 |
| [MindGames v2](https://arxiv.org/html/2305.03353v2#S4.SS3) | 2023-11-08 | 重要修订：补模板逻辑题的人评准确率与评者一致性；不重复评分 | 深入完成 | 仅报告：仅两名专家的渲染质量检查，不复计旧难度字段，不验证社会推断 |
| [ATST v2](https://arxiv.org/html/2306.04186v2#S5.SS4) | 2023-11-08 | 重要修订：新增帧/片段模型在同强标签 AudioSet、加/不加按类方差罚项的排序反侧；不重复评分 | 深入完成 | 仅报告：受测事件检测与评分协议，非通用音频 encoder 选择规则 |
| [FISH-DIP v1](https://arxiv.org/html/2311.03748v1#S4.T7) | 2023-11-08 | 在相同小参数更新比例下比较静态与周期重选，另保全量更新反侧，2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知早期代码线索只作去重，接受确定版本的测量，不称训练净省 |
| [Personalizing Keyword Spotting v1](https://arxiv.org/html/2311.03419v1) | 2023-11-08 | Cross：显式缺失注册条件的训练恢复近基线读出，不能用条件存在的均值代缺失反侧，2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定关键词、受测语言人口和模拟注册协议 |
| [SparseCSE v1](https://arxiv.org/html/2311.03881v1) | 2023-11-08 | 将对齐与均匀性作为连接删减代理，报告单稀疏点和逐任务最佳点的差别，2 + 1 + 2 = 5 | 标准完成 | 仅报告：STS 工作点不改真实检索任务与索引验收 |
| [Dataset-Scale Indicators v1](https://arxiv.org/html/2311.04016v1) | 2023-11-08 | 同是类别不均，头部样本集中与尾部样本不足要分开诊断，2 + 2 + 1 = 5 | 标准完成 | 仅报告：限 IN100/OI100 样本重组，不给通用采样阈值 |
| [CALM v3](https://arxiv.org/pdf/2303.00333v3#page=9) | 2023-11-08 | 重要修订：从相对准确率热图增加任务条件下单独的读出重合量尺与相反侧；不重复评分 | 深入完成 | 仅报告：代理条件化，不能代替有标签任务成功率 |
| [Attribute Context v2](https://arxiv.org/html/2303.10093v2#S5.T4) | 2023-11-08 | 重要修订：新增 CLIP 负例策略跨属性检索与归因测量的排序反侧；不重复评分 | 深入完成 | 仅报告：不重收 OVR-CNN 旧结果或新建通用负例规则 |
| [ZEETAD v2](https://arxiv.org/html/2311.00729v2#S3.SS2) | 2023-11-08 | 重要修订：帧×类相似度将矩形文本矩阵的逆更正为转置；不重复评分 | 深入完成 | 仅报告：源公式正确性，不声称实现曾用逆、mAP 重跑或新架构 |

## 4. 证据与知识整合

### [Orion v1](https://arxiv.org/html/2311.03470v1)

§III–IV 和 Tables II–III：在加密域里布局、旋转与模数链层级共同决定端到端。ResNet-20 的 H++ 布局卷积 28.9s、快于 P 布局 40.4s，但 bootstrap 144.6s 对 92.0s，总耗时反成 181.4s 对 139.7s；不能单用卷积耗时选方案。模型、CKKS 参数和安全目标不随意混比；是加密视觉推理的受限实例，未做 LLM serving、对抗测试或代码复现，不将 v1 承诺开源写成当窗制品。

### [Dissecting Runtime Performance v1](https://arxiv.org/pdf/2311.03687v1)

Table XII 平均 320 次测量，第一 MLP GEMM 在 Naive 和 Recomputation 的 M 维不同（666 对 10624），后者硬件峰值占比 79.4% 高于 66.6%，但实际算子耗时 3.870ms 对 0.289ms。Table XIII 的正向和反向 GEMM 份额也不同，故不能由效率比直接签总训练节省，更不能套到 decode。仅给模块归因的反例，没有复现栈或服务 SLO。

### [Pipeline Parallelism for DNN Inference v1](https://arxiv.org/pdf/2311.03703v1)

§§3–5 将每阶段计算和分割边的 I/O 放到瓶颈目标；启发式可行方案成本 `U` 与求解器已证明的下界 `L` 均属于固定图、stage 数、权重及代价模型。求解未完取有效 lower bound，不能拿当前可行目标值代替。Table 3 固定 BRKGA 候选 `U`，逐图取当前及较便宜各求界法中的最大有效 `L`，再对 `U/L`（`L > 0`）取生产图几何均值：16 stages 从 2.175 收紧到 1.058，64 stages 为 1.270。不是切分改进、每图保证或上线吞吐；为便于对照实验忽略溢出费用，App. B.3 的精确求解限 60 min，不作在线调度或 SLO 证据。

[Ch38 Stage Balance](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)已有最慢阶段、跨边和 profile，不重复。唯一 owner `INFER-TENSORRT-LLM` [Ch49 从逻辑可行域进入编译后的物理计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从逻辑可行域进入编译后的物理计划)在 root 独立 PRE 后保存一段及 `SF-2023-ARXIV-2311-03703` 注记。root 非写入者实读新段、上游 reduction algebra、下游编译后 DiT、Table 3、App. B.3 的有效界及超时口径、§4 溢出处理，以及 PDF 和注记的位置，实际 POST 通过。只确认本段 Books 整合，不授日级验收。

### [RL Fine-tuning Extractability v1](https://arxiv.org/html/2311.04046v1)

§3–4 将证据频率与 probe MDL 分开，比较只出现真实特征、只出现代理特征、不出现和都出现的验证切片。Appendix D Fig 4 同代理反例比例时，合成任务里易提取的目标获较高 reward，难提取目标则需更多反例；Appendix E 用小 GPT-2 的 MDL 作为 large 的代理，限制外推。只采局部关联与可靠训练验证，不把代理变量或热身设定推广为生产 RLHF 的因果规律。

### [Rephrase and Respond v1](https://arxiv.org/html/2311.04205v1)

§3 的单次和两次模型方案分别承担意图转述与回答；两阶段保原问，不把改写直接当新用户指令。§4 Table 2 有把“月份序号是偶数”错写为“该月天数是偶数”的具体反例，并披露两个数据集对 GPT-3.5 的固定过滤。单模型增 token、多模型增调用，不能把任务准确率写成同预算普遍支配 CoT。仅保报告案例。

### [LITE v2](https://arxiv.org/html/2310.18581v2)

与 [11-01 原候选 v1 的确版](https://arxiv.org/html/2310.18581v1)定点比，v2 Fig. 1 增 13B 曲线，Appendix B.8 Table 4 在四个指令集的模型 FLOPs 减少 43.60%–50.84%，均值 46.35%；§6.5 的 7B 均值 37.86% 是旧证据，不做跨模型无差基线。需保原版中间层训练与置信门槛；计算比依赖生成轨迹、层路径和选定阈值。作者也对照普通指令微调后早退的质量边界，不从模型 FLOPs 推服务墙钟、并发吞吐或这些裁判以外的质量。

### [Atom v2](https://arxiv.org/html/2310.19102v2)

与 [11-01 原候选 v1 的确版](https://arxiv.org/html/2310.19102v1)对读：v2 Table 1 中 7B/13B W3A3 的 WikiText2 PPL 由 12.86/9.10 改为 15.07/9.29；Table 2 的 W4A4 7B 任务平均略升，但 BoolQ 72.05→69.79，且 FP16 表格基准也有修数。不能把全部差额归因于实现改变；Figure 11 仍分实测和基线显存不足时的估计，不把修正质量当新 kernel 或新低位数字。仅给本窗精确审计差额，原机制日期不移。

### [GQKVA v1](https://arxiv.org/html/2311.03426v1)

同期 New #44。§2 让 Q 和 K/V 的共享方式分别变化。§3 Table 1 的 ViT-small 图像分类、六个 V100 32GB GPU、batch 288、300 epochs 下，MHA 为 22.05M / 71.56% / 178.90 ms，GQKVA-3.2 为 18.79M / 70.59% / 175.67 ms；只算表中训练计时降幅约 1.8%，不是参数少约 14.8% 就同幅加速。TPS 由训练 batch 计时得到；该节未指名数据集，也没有 LLM decode、KV cache 带宽或服务 SLO 的对照，精度与计时区间未披露。仅报告。

### [Explanation Uncertainty v1](https://arxiv.org/html/2311.03533v1)

同期 New #70。§3–4 Fig. 4–7 将解释的自报置信、改写同一输入后的解释一致性及重复采样稳定性分开。五个数学/常识数据集上自报置信多偏高；Fig. 6 中 InstructGPT 的 CoT 解释置信估计与该文忠实度代理在四个数据集上正相关，不外推到每种稳定性量尺、每个数据集或因果关系。输入改写取十条、模型侧抽五条温度 1 的解释，开销和改写保义本身要付；用输入干预定义的代理不是内部因果轨迹，也不是独立真值或概率校准证书。

### [Noisy Pair Corrector v1](https://arxiv.org/html/2311.03798v1)

同期 New #201。§3 先用正/易负配对的相对困惑度标记疑似错配，再用 EMA 教师给软目标，不能把检测当直接删掉难样本。§4 Table 3 不开 hard negatives 时，只加 correction 的 NQ R@20 从 48.22 到 55.90，StaQC R@3 却从 31.09 到 31.01；加检测及纠正为 77.50 / 33.55。NQ 部分人为设 50% 错配，StaQC 是真实采集噪声代理而非所有 pair 人核；教师、逐步检测及 hard-negative 是额外预算，不能说任何半监督去噪都更好。

### [Generative Negative Mining v1](https://arxiv.org/html/2311.03964v1)

同期 New #263。§3–5 从图片造对照文字之外也从描述生成对照图；过滤合成质量要用额外分割、生成与匹配资源。Table 5 的 Winoground text/image/group：CLIP 30.75/11.0/8.75、单纯 COCO 微调 30.75/12.5/9.5、作者方案 34.25/12.5/10.0。因此 image 这列与 COCO 对照持平，不能用与未微调 CLIP 的差额孤立图像负例的作用。§6 与附录的过滤保留和子类反侧意味着样本难度与预算不同，只作为组成评测的窄证据。

### [Sequence Continuation Circuits v1](https://arxiv.org/html/2311.04131v1)

同期 New #328。§§3–5 用 GPT-2 Small 及三个可继续的短序列任务，把回路保留原子任务表现的约 97% 与跨任务保留值分开。Table 1 的数字回路到月份为 82.43%，反向仅 16.91%；Table 2 的单头去除可让多个任务都退，却不使整条回路等价。消融样本选择、阈值、tokenizer 和同模型任务均限制因果定位，不扩为更复杂序列或更大模型的结构结论。

### [Shared Invariances v1](https://arxiv.org/html/2311.04166v1)

同期 New #346。§3 定义相对参考模型的扰动不变性，分别看硬标签和软概率移动，与对任一替代输入的静态 OOD agreement 不等义。§4 Fig. 3 在 SST-2 固定 BERT reference 时，DistilBERT 相对 BERT 的同义词/拼写扰动共享程度不同，Appendix B 的 AG’s News 给另一观察；不能用同一 IID 分差推所有扰动等价。reference、扰动强度、构造及样本预算都在测量定义中，不能直接推出蒸馏架构的普适因果。

### [RMT v4](https://arxiv.org/html/2309.11523v4)

原榜 #600，[父版 v3](https://arxiv.org/html/2309.11523v3#S4.T7) 与 [v4 Table 7](https://arxiv.org/html/2309.11523v4#S4.T7) 的 ADE20K RMT-B + UperNet 在同一列 83M/1051G 下，mIoU 51.5→52.0；FPN 同家族行 50.4 未变，且其参数和计算预算不同。两版没有把这个数字变更与新训练条件、统计区间或新机制绑定。因此只在同设置引用修正数字，不当成可重现实验或跨配置收益，不重复评分。

### [ChatGLM3 #214](https://github.com/THUDM/ChatGLM3/pull/214)

当窗公开开帖及合并，实际只改 [复合 demo 客户端](https://github.com/THUDM/ChatGLM3/pull/214/files)。在进入模型流生成前，按本地 input tensor 长度区别「超过生成参数但未越模型上限」和「超过模型上限」，两支都返回普通消息、history 并结束。隔离提取确版两个判断：生成上限 8、模型 10 时输入 8 仍进后续路径，9/10 走参数提示，11 走模型上限提示；生成/模型均 10 时输入 10 也不被两支拒绝。这不是上游统一参数验证、不抹掉已写入 history，也不证明含历史 cache/保留输出的总预算或带 typed error 的 API；没有加载模型或跑完整客户端。与 [#93](https://github.com/zai-org/ChatGLM3/pull/93) 的另一路 `utils.py` 裸异常不同。

### [HIDA v1](https://arxiv.org/html/2311.03379v1)

New #17。§§4–7 用层次 IR 表示块间生产/消费，再在节点层分配并行因子与数组分区；银行、计算和合法数据流不能分别选到最优后直接拼接。Table 9 的 HIDA 与 ScaleHLS 以文内 200 MHz 计算各自吞吐，ResNet-18 为 45.4 vs 3.3 samples/s，但与引用的 DNNBuilder 相比，ZFNet 是 90.4 vs 112.2，不能把不同对照的几何均值当统一实机加速。该表另列 LUT/DSP 与 HIDA 编译时间；没测 Transformer 服务及相同资源预算下的跨平台线上吞吐。

### [TWIST v1](https://arxiv.org/html/2311.03622v1)

New #114。§§IV–VI 将模拟器状态可见的教师与只读随机化图像的学生分开，同时在配对数据上对齐隐状态/分布及 imagined rollouts；教师不是部署输入。Table I 的 held-out 模拟 500K 环境步、3 seeds 下，Cup Catch 的 TWIST 856.6±29.6 对朴素 DR 744.3±93.8、对 Asymmetric SAC 873.0±11.1；不是在全部任务击败全部基线。Fig. 5 是两项受控机械臂操作、20 trials/3 seeds，不给通用机器人安全结论；教师、配对渲染和学生的全部计算并未用环境步数抵消。

### [InMeMo v1](https://arxiv.org/html/2311.03648v1)

New #127。§3 只训练输入展示周边的视觉提示，冻结主体模型；随机选示例仍有离线提示训练，不等训练免费。§4 Table 3 的四 fold 分割均值：仅示例图像 42.67，仅查询 40.90，示例图像+标签 43.14，加查询后反到 36.58。Table 1 的检测结果与分割分开。更接近给测试输入加一个条件不代表可叠加收益，作用受任务、冻结视觉模型、训练人口和固定画布限制；不对调用延迟作结论。

### [LLM Metrics Prompting v1](https://arxiv.org/html/2311.03754v1)

New #177。§§4–5 Table 1 在开发集以 Kendall τ 评价摘要打分。Orca-13B 同 human、细粒度、direct 配置，无示例 0.4468，Reason-best 示范 0.4133；把同模板改为 logprob 聚合是 0.4210。作者没有从一个模板的排序结果证明解释忠实；Appendix C Table 9 中优选解释示范降低一类幻觉编码，却提高不一致编码。只采评价配置与得分/解释分责，不把开发集最优作跨任务推广。

### [BEQUE v1](https://arxiv.org/html/2311.03758v1)

New #180。§3 让线下真实搜索栈给改写候选排部分顺序，相关、增量和 hitrate 互有冲突，不让模型自己的写法替代检索验收。Tables 4/6 中候选数 2→5，相关代理 53.3→58.8，但增量 215.6→190.3、hitrate 17.66→17.21；线上 all、covered、long-tail 是不同人群，不能拿长尾增益当全量。报告所述 10 月上线早于论文，但在同日报家族不把部署声明当 11-08 新 rollout；不采用业务外推或同算力收益，额外检索反馈仍计费。

### [SFERD v1](https://arxiv.org/html/2311.03830v1)

New #213。§§3–6 把教师预测和学生拟合分开处理；附加语义梯度预测不是免费。Table 1 的 1-NFE CIFAR-10 下 CD / SFERD-CD FID 8.21/5.31，同列 DFNO 4.12 仍更低；Table 6 的 1/2/4 阶段训练量 32/64/128M 时 FID 16.79/7.54/9.31，更多阶段并不单调。只保选定蒸馏配置和模式质量；NFE 不是计入额外网络的等墙钟、等训练或通用生成结果。

### [FLORA v1](https://arxiv.org/html/2311.03912v1)

New #247。§4 搜不同子层的低秩组合，继承预训练子网并按低秩配置抽样分配训练；不是对任意矩阵选同一 rank。§5 Table 2 的 DeiT-S + DyViT 从 3.4G / 79.6 到叠加 FLORA 的 2.3G / 79.3%，同一模型族中 FLOPs 下降伴精度反侧；不能用两种压缩的降幅相加或当作硬件加速。搜索、再训练、算子形状和实际 kernel 收益无等开销验证。

### [Explicit Planning v4](https://arxiv.org/html/2303.15714v4)

Replacement #493，[v3 Appendix C.6/Table 8](https://arxiv.org/html/2303.15714v3#A3.T8)已有 proof-score 消融和规划机制。[v4 §6.3/C.6 与 Table 8](https://arxiv.org/html/2303.15714v4#A3.T8)的最终 GPT-3.5 复核改读推理路径（v3 写扩展理论）；基线 COT 深度 3 也从 0.57 变 0.72。v4 的 System A modified/original proof score 深度 3 是 0.81/0.79，深度 5 则 0.70/0.74。评价边界和结果的共同变化不能归成同算法普遍提升；可取的同题正式稿 Table 8 仍显示 v3 的旧数字，不推断发布顺序。不使用执行代码，不重复评分。

### [BPO v1](https://arxiv.org/html/2311.04155v1)

New #340。§3–4 冻结最终回答模型，另训 Llama-2-7B 改写器消化反馈数据；不能从标题理解为不训练任何模型或无需额外调用。Table 7 同原 GPT-3.5 对照下，BPO 的四集汇总「胜率减负率」+22.0 点，无反馈改写 +4.6 点，并非 22 点绝对胜率提升；配对裁判、构造与催熟预算限制外推，对目标安全、用户意图不作保证。公开 BPO 仓在同一 BJT 窗已证，不单计技术家族或把下载链接当可用权重，见 [具名日期](../_sources/daily-20231109/DISCOVERY.md#具名日期续查)。

### [OtterHD v1](https://arxiv.org/html/2311.04219v1)

New #367。§§2–4、Tables 1–2：既有 Fuyu 路径支持不同画布，不把无独立视觉编码器当新机制。作者的 512/1024 设置使视觉 token 从 324 到 1225（另有 18/35 个换行标记），MagBench 多选 33.5→37.8，但 POPE 86.1→81.5、MM-Vet 25.1→19.8；表中训练/评估尺寸同时变化，不能说升分辨率单因果。MagBench 只有 166 图、283 问，未给资源配平或线上费用。只收输入预算与细粒度失效的案例。

### [EMMA v1](https://arxiv.org/html/2311.04067v1)

New #305。§§4–6 把行动、澄清和定位接成统一输出，Table 2 的 Alexa Arena 无澄清时模块化/统一分别 33.76/33.26，加入 QA 才变成 35.16/36.81，不能从最优分数断言统一或更多对话总有效。Table 4 的目标定位人口与任务成功率不同，预训练和问答也是可用信息/开销。只采设计对照，不用模拟成功给现实执行可靠性或安全作证。

### [Rust Proof Synthesis v1](https://arxiv.org/html/2311.03739v1)

New #169。仅核良性软件形式验证的评价分母：§5 Table 1 的 110 段中 55 不需证明，18 直接验证、17 需不变量传播、2 需验证反馈、1 两者兼需、16 要人手改；余 1 未验证。模型、形式验证器、辅助步骤和人工最终修正的产物不互换，因此不能拿最终共有的通过数报告模型全自主率。只报告核对口径，不保存程序、重现步骤或漏洞场景。

### [LRP2 v1](https://arxiv.org/pdf/2311.03788v1)

New #197。§3 的两层偏移先以层内语言均值将表示往英语移动，再往原语言移回，不更新权重但要收集语料估计向量、逐语言搜索插层。mLAMA TREx Table 1 的非英语均值，BLOOM 559M 的检索准确率 18.0→21.7，和英语正确集的交并比 20.4→24.6；mBERT 同两项只有 20.0→20.6、35.2→36.3。不同模型的答项池和打分方法不同；用组内对照。X-FACTR 仅给 mBERT 六语，Table 3 的 ceb 准确率 14.3→15.6，但交并比 25.4→25.3。App. A.4 逐语言试层并报最优，未说明独立择层切分；不能当固定层或开放生成的收益。仅报告。

### [Heavy-Tailed Noise v1](https://arxiv.org/html/2311.04161v1)

Cross #410，主类 math.OC。§2 Assumption 2.1 容许缓慢衰减的对称主项，却限制反对称余项的二阶矩和衰减；§4 Lemma 4.5 的平滑分组均值中位数以分批梯度换有界偏差与方差，§5 再在光滑凸设定中分析截断更新。§6 Fig. 1 是 50 维二次目标、每设置 50 次，横轴为 oracle 调用次数；提议法每步 10 次，基线每步 5 次。对称 Cauchy 下直接中位数路线更省；混合非对称噪声使普通中位数路线被偏差卡住。这是样本预算和噪声结构的设计边界，不是任意重尾、深网非凸或分布式墙钟验证。仅报告。

### [Scene-MMKG v1](https://arxiv.org/pdf/2311.03783v1#page=8)

New #194。§IV 把场景知识检索与图文相关性过滤分开；§VI/Table II 固定 CKR 骨干，在 REVERIE Val-Unseen 把 ConceptNet 换为场景知识，轨迹长 26.26→20.38、路径加权成功率 SPL 11.84→16.13。比文本单模态 13.74 SPL 更高，但普通成功率从 20.51 降到 20.04；去掉多模态过滤后 SPL 为 12.50，不能说多取图像就保证更好。Table III 所提 LOCKET 只填了 SNARE 验证集，测试栏空。训练报告两张 RTX A6000；未披露匹配端到端时延、精度或 SLO，不是实机闭环。Ch26 已区分检索到的语义对象、几何和动作提交；这里只新增局部知识包与指标的反侧，不改该边界。

### [What is Lost in Knowledge Distillation? v1](https://arxiv.org/pdf/2311.04142v1#page=3)

New #332。§4 用同一个 12 层 RoBERTa-base 教师在 GLUE 分别减层、缩宽、减头；Table 1 在 MNLI 上原模型／6L／4-head 的准确率为 0.88／0.83／0.81；§5.1/Table 2 对应为 185.8／278.1／153.9 样本每秒（AWS p3.8x、4 张 V100），不能从减头直接推吞吐更高，更不是每请求时延。蒸馏 batch=12 不能当计时 batch；计时精度、划分、长度、并发、SLO 未披露。表不能识别是 kernel、并行方式还是其他实现代价所致，只有一款教师，不给通用剪枝顺序。Ch29 已区分学生结构与监督对齐，Ch15 的注意力机制不因这组部署测量改写；只保结果反例。

### [MiMi v1](https://arxiv.org/html/2311.03873v1#S4.T2)

New #232。§3 让冻结 Swin-T 的 MLP 适配器先在较宽状态训练，再按共同连接的 down 行和 up 列的幅值、以连接数归一，作跨层排序和成对裁剪，之后续训；不是输入相关路由或把 LoRA rank 当 MLP 宽度。§4.2/Table 2 的 VGG-Flowers、同终点 `sigma=64` 预算栏，直接训窄 90.12%，迭代随机裁剪 95.43%，MiMi 96.59%；`sigma` 是名义压缩配置，不保证实际计算同费。Table 3 大 Swin-L 从普通 adapter 20.1M、97.88% 到 6M、97.48%，压缩同样可能退步。宽模型早期训练、重复裁剪与续训要付费；未披露部署等 SLO 实测。仅报告这个视觉工作点，[Ch30 容量分配和结构裁剪](../../../../books/part-04-training-system/30-lora.md#adapter-内的条件容量不能使用全局统一裁剪规则)已区分训练探索、删除参数和重验成本，不将该量尺另立为通用 LoRA 规则。

### [JaSPICE v1](https://arxiv.org/pdf/2311.04192v1#page=6)

New #355。3 月 NLP2023 已给日语谓词论元图、同义扩边、STAIR 相关系数及消融；不能重记为新评分法。本窗确版只收新增评价人口：§5.4 Tables 3–4 的 PFN-PIC 文本，在同组人评分下 JaSPICE Pearson 为 0.572，ROUGE 为 0.500，英语翻译后 SPICE 的较高行是 0.427。§5.5 的 Shichimi 报 500 名评者、103,170 次评分和作者定义的人评内部相关 `r_human=0.759`，不是 103,170 名独立评者或普适人类上限。依赖日语解析与参考文本，相关性不是图像事实核验，也不把 PFN-PIC 的相关直接与 STAIR 值拼成提升。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口)已分开参照、集合与有效人口，仅报告该新增切片。

### [MindGames v2](https://arxiv.org/html/2305.03353v2#S4.SS3)

Replace #510。保留 v1 的逻辑题生成与模型对照为旧；官方早期数据卡已列 `difficulty` 和 DeBERTa 字段，不能把 v2 §4.2 重新说明当首发，也不把置信度称为实际去除捷径。本窗只用 §4.3 的直接质检：每个设置抽 50 题，两名 NLP 研究者的平均准确率 94%、作者报评者一致性 0.89；混淆「知道是否」与「知道某事为真」是明确错误类。只是英文合成题与文本渲染可读性的局部验证，[Ch66 难度切片](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#难度切片沿生成约束展开而不是只沿输入长度)已有难度与总体成绩分验，不据此断言人类水平、模型社会推理能力或给全套数据重新签字。

### [ATST v2](https://arxiv.org/html/2306.04186v2#S5.SS4)

Replace #538，[v1](https://arxiv.org/html/2306.04186v1)已有片段／帧表征、DESED 和互蒸馏；本窗 §V-D/Table XI 新加强标签 AudioSet。微调条件下，ATST-Clip 对 ATST-Frame 的无方差罚 `PSDS1` 是 0.328 对 0.347，加入罚项则 0.083 对 0.069；`PSDS2` 同样由 0.478 对 0.538 反为 0.178 对 0.152。相同数据评价的按类波动罚项改变选择，不能把帧级优势当所有类稳定，或当定位/生产性能保证。§V-B Table VI 的同 token 数的 frame 与 patch、频率变换也有交互，不能把后一项单独归因于时间粒度。[Ch23 音频时钟](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#音频时钟空间通道与可见范围)已有分验声学时间和消费者任务的约束，只报告这一新反侧。

### [FISH-DIP v1](https://arxiv.org/html/2311.03748v1#S4.T7)

New #174。§2.3/Algorithm 1 先计算训练样本的损失，以退步样本为反馈，周期性重估参数重要性及更新掩码；这与只给原始输入增加样本权重或裁去冻结参数不同。§4/Table 7 固定 T5-large 的 CoNLL’05 WSJ 评测，在 1% 训练数据、1% 参数预算时，固定 FISH 的 F1 为 65.60，动态 75.49；在 5% 数据时，动态 80.90 反低于全量 TANL 的 82.10。相同 mask 比例不代表反传/重估同费；作者伪码先反传再应用 mask。只收父方法已存在时的稀疏支持重选对照，不声称代码或整个机制在本窗首发；[Ch30 的动态分配相邻段](../../../../books/part-04-training-system/30-lora.md#初始梯度只能提出-adapter-placement)已要求把重要性提议与实际更新、训练成本和 held-out 回归分开，不把基础参数掩码当 adapter 路由。

### [Personalizing Keyword Spotting v1](https://arxiv.org/html/2311.03419v1)

§§III-B–C、IV Table II 固定文本相关注册支路：有注册/无注册时普通条件模型 EER 为 1.88%/39.54%，训练混入同维常量表示缺失后为 1.85%/2.03%；无条件基线 1.93%，所以缺注册仍未超基线。Table I 的同段 self-enrollment 另有同次前向成本，不和预注册混算。数据是模拟同说话者注册、英语口音切片，未测真实线上注册失败率、误唤醒工作点或实机总延迟。[Ch23 已分缺失支持和任务下游](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#缺失条件下的共享初始化与预测支持)，只留这个关键词触发反例，不据 EER 认证身份、普适补全或可用性。

### [SparseCSE v1](https://arxiv.org/html/2311.03881v1)

§§2–3、Table 1 与 Appendix A/C 对已训练的 SimCSE 先按对齐/均匀性敏感度选权重再回绕训练。RoBERTa-base 在统一 1% 稀疏点的 7 项 STS 平均 Spearman×100 为 76.31（稠密 76.02），而逐任务选择 1%–20% 汇总出 76.48，不是一份模型的结果。统一点也由所报任务的均值选择，不能充预注册测试；稀疏率不是内核或时延证据。[Ch76 的度量与真实检索分责](../../../../books/part-07-agent/76-rag.md#度量选择先诊断几何再验收任务收益)不变，只采局部表征与择点口径，不替换 encoder 或 ANN 验收。

### [Dataset-Scale Indicators v1](https://arxiv.org/html/2311.04016v1)

§4.2 Table 3 用头部前 5 类样本占比和少于 100 例的类别比例分别量化。在两行约 135k 样本的混合数据中，头部 64%/极少类 9% 的一行 IN100-Val/平均转移准确率为 67.7%/37.2%，头部 31%/极少类仍 9% 的一行是 73.9%/40.7%；90k 样本无极少类的 76.6% 验证高于后者，平均转移却为 38.8%。故头部和尾部值得分开查，不能将重混合、类组成、样本数差额归给一个指标。只保固定分类人口内的采样反侧；[Ch28 的训练人口与梯度支持](../../../../books/part-04-training-system/28-pretraining.md#逻辑输出物化边界与梯度支持)不改，不发布通用每类 100 样本阈值。

### [CALM v3](https://arxiv.org/pdf/2303.00333v3#page=9)

[v2 Fig. 5](https://arxiv.org/pdf/2303.00333v2#page=7)是相对准确率变化，v3 §§2.3、4.2、5/Fig. 5 另报由任务参考结构定义的 top-k 预测重合量尺。14 个 LAMA ConceptNet 关系上，BERT/RoBERTa 的平均表现为 0.3099/0.3094，代理量尺为 0.381/0.334。图误差线是 10 轮探针重训的最小/最大，不是置信区间；任务结构是实验假设，且未把真实标签是否预测正确纳入新量尺，不能自证真实语言能力或泛化。按 [Ch66 的参照与有效人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口)只采评价构念的反差，不采构造扰动的方法，也不授安全或替代标签保证。

### [Attribute Context v2](https://arxiv.org/html/2303.10093v2#S5.T4)

[v1 Tables 2/3/6](https://arxiv.org/pdf/2303.10093v1#page=8)已含 OVR-CNN 属性负例、COCO 检测和文本到区域检索，均不重收。v2 §5.2 Table 4 加入 CLIP 对照：随机形容词负例、顺序负例的文本到区域 R@1 分别为 60.06/56.97，Visual Genome 属性判别却是 67.93/73.87；两项任务不能拿一个负例排序互相代签。Table 5 的 OVR-CNN 链路与 Table 4 也不是同底模对照。[Ch23 保留类别读出与空间证据分层](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#监督候选排序与稠密恢复)；这里只增同模型离线任务反侧，不断言更好细检索等于更好检测或通用组合推理。

### [ZEETAD v2](https://arxiv.org/html/2311.00729v2#S3.SS2)

[v1 Eq. (2)](https://arxiv.org/html/2311.00729v1#S3.SS2)写 `(F_text)^-1`，本版改用转置；输入帧表示 `T×d` 和类表示 `C×d` 给 `T×C`，通常不存在 v1 字面所写的矩阵逆。两版 §3.3 Eq. (5)–(6) 都把长为 `T` 的候选掩码沿类别广播、按时间汇聚后取类别；Tables 3–5 相同，例如 THUMOS14 的 75/25 切分仍为 I3D 定位＋CLIP 分类 43.2 AVG mAP，去 segment generator 后 33.4。只收读口更正，不重复旧稿定位机制，不声称作者代码原来调用逆或新跑了指标。[Ch23 的监督与消费者责任](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#监督候选排序与稠密恢复)不因符号勘误扩写。

### [Linear Representation Hypothesis v1](https://arxiv.org/html/2311.03658v1)

**隔离，归属受阻。** #133 只查早期 workshop 附件是否已含 v1 §3.1 的条件性对偶和 Fig. 5，不将读出与干预混用。恢复需能绑定该定理和图的早期公开原件，见 §5。

### [Meta-Adapter v1](https://arxiv.org/html/2311.03774v1)

**隔离，归属受阻。** #189 只查早附件是否已有同一门控和 Table 2 中 base/novel 的反向对照。测试期不做梯度更新不是没有离线成本；现有版差不用于本窗贡献，见 §5。

### [LD4LG v2](https://arxiv.org/html/2212.09462v2)

**隔离，归属受阻。** #470 只查 11-03 附件是否已有同一验证 MAUVE 目标的训练墙钟分母及质量／QQP 对照；3.86× 不指解码或推理。在早公开原件可见前仅保留 arXiv 父子版差，见 §5。

### [ODE/SDE Training Weight v2](https://arxiv.org/html/2306.02063v2)

**隔离，归属受阻。** #534 只查 11-03 附件是否已有同 trial、同精度的 CIFAR-10 权重对照，父版已有 MNIST 权重实验。现有 FID 证据不授当窗归属或普适 ODE/SDE 优劣，见 §5。

## 5. 缺口与下一步

- [部分回执](../_sources/daily-20231109/REVISIONS-CALIBRATION.md)只覆盖当时六个已列修订和 ChatGLM3 #214。#470/#534 的证据口径原回执保留，后来补出更早公开信号，见下；New/Cross、高信号排除、其余机构及 Books 不计入该批。候选与排除见 [发现入口](../_sources/daily-20231109/DISCOVERY.md#追加证据排除与交接)。
- [具名会议历史附件](../_sources/daily-20231109/REVISION_REVIEW.md#具名会议公开时钟复算)：#133 [Linear Representation v1](https://arxiv.org/html/2311.03658v1)和 #189 [Meta-Adapter v1](https://arxiv.org/html/2311.03774v1)在 §3 保留原 arXiv 事件日 **2023-11-08**，与下条两个确版 URL 一并隔离为归属受阻，不计本窗正面证据、Books 或覆盖；早期公开 note 的确版附件直取及哈希请求未得正文。只在取得绑定早期公开时间的原件或同期独立快照时，按链接所列定理、图表或门控复开。AWEQ、S-LoRA、#559 及后批相邻版排除不在 Nash 回执中。
- [后查修订归属](../_sources/daily-20231109/REVISION_REVIEW.md#三项修订独立证据的归属补查)：#470 [LD4LG v2](https://arxiv.org/html/2212.09462v2) 和 #534 [ODE/SDE v2](https://arxiv.org/html/2306.02063v2)的原 arXiv 事件日 **2023-11-08** 不改；两篇同题会议 note 均已在北京时间 11-03 公开，但未取得对应当时附件。仅保留 arXiv 父子差额，不计作本窗贡献或 Books。#493 的具名 note 则为 12-02，不触发早稿隔离；回执的协议差额继续沿用。另有未入表的 #530 和 #531，其同题公开记录也在 11-03；[固定附件和编辑记录未取到](../_sources/daily-20231109/REVISION_REVIEW.md#具名会议公开时钟复算)。只在早公开的确版能够绑定位置编码 1.3B/30B 的 Appendix F 比较，或 induction 的 Appendix D/Figs. 10–11 时重开；两项不作正面证据、覆盖或 Books。
- **具名早稿外部保留：** #91 只等[早期确版的校准 Table 2](../_sources/daily-20231109/DISCOVERY.md#第二轮具名查漏)；[末批 #308/#309/#356](../_sources/daily-20231109/DISCOVERY.md#最后补定的窗前同题及恢复点)与 [#560](../_sources/daily-20231109/REVISION_REVIEW.md#最后一组父子确版与反侧)只看与各自早期公开时钟绑定的修改消融、问卷人口、Habitat 适配或三类稳定性对照。均不入候选、不作当窗正面证据、不入 Books、不支撑无漏项。#349 的 11-04 BJT 同证据公开是[已定点排除](../_sources/daily-20231109/DISCOVERY.md#具名-new-与模型仓续查)，不是等早稿的同类缺口。
- **本窗终态保留项（制品、归属和历史目录）：** #367 [历史制品回放](../_sources/daily-20231109/DISCOVERY.md#otterhd-论文与历史制品分开)当窗只有数据集 CDX 索引，回放 429，现存数据集和演示 API 401；只在恢复同期数据卡/文件清单或具名模型制品时重开，不重做已定日论文对照。其他每日机构、单分类辅助榜的恢复条件分别见 §2。以上外部保留项均不支持本窗正面证据、Books 或无遗漏断言，不从当前目录反证历史缺失；只在对应原件可得时定点重开。
- 本窗题摘、必要确版和 Books 处置已到可验收停点；非原稿作者已复核实稿、代表排除、外部保留边界及 §2 实际覆盖，见 §6。不按原榜剩余行数重筛。#153 的 Ch49 独立实际 POST 只证明这一个 Books 改动。

## 6. 复核

复核者：root（非原稿、非 Ch49 段落作者），复用 Nash 的[四项确版和 #214 独立回执](../_sources/daily-20231109/REVISIONS-CALIBRATION.md)。

结论：通过

[实际落稿复核](../_sources/daily-20231109/DISCOVERY.md#独立末核来源切片与正文口径)覆盖 46 个记录家族、日期隔离、具名修订和分层代表排除；核主线榜单停止条件和机构实际读取，修正 #70 的指标说法，并把已恢复的 OpenAI 旧叶页与仍缺的目录分开。唯一书稿改动 Ch49 已对原表、限定条件和相邻正文做实际写后独核，见 §4。未将全榜、历史不可达条目或暂停源计为覆盖；本窗终态保留只在 §2／§5 的确切证据出现时逐项重开。结构校验用 `python3 scripts/validate_research.py --report papers/2023/11/09/README.md`，不替代语义复核。
