# Daily Research — 2023-01-17

**规范：** V3
**窗口：** 2023-01-16 ～ 2023-01-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:43:59+08:00

## 1. 结论

翻译记忆是否应注入、采样策略是否应上线，都不能只看一个平均分。低匹配记忆会拖累翻译，生成分布更接近语料也不保证读者更喜欢。公告 291 条是宽表，定向初筛及早稿去重后入选 5 个家族，均已标准审阅，仅报告，未改书。所引均为作者离线实验，不作在线性能比较；服务并发及 SLO 不适用。机构限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；未定位当日主线发布 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [官方 CS 公告](https://web.archive.org/web/20230116103220id_/https://arxiv.org/list/cs/new)；Mon, 16 Jan，新 142、交叉 25、替换 124，读至 291/291，十二分类限定主题并补看标题，见[筛选](../_sources/daily-20230117/SCREEN.md) | 已检查 | 限清单主题 |
| SRC-OPENREVIEW | [DIRAC 同题匿名稿](https://openreview.net/pdf?id=4Jq0XWCZQel) 与 [ICLR 2023 公开讨论安排](https://iclr.cc/Conferences/2023/AuthorGuide) 核首发；05487 的匿名 ACL 线索见筛选 | 已检查 | 论坛验证页未给精确首次开放日 |
| 表外：[NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2022/hash/4522de4178bddb36b49aa26efad537cf-Abstract.html) | 仅核 2203.04640 的扩展实验已在会议稿披露 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Language-Informed Transfer Learning for Embodied Household Activities](https://arxiv.org/pdf/2301.05318v1) | 2023-01-16 | 具身迁移存在负收益，状态和目标语义可用于筛源策略；2 + 1 + 2 = 5 | 标准完成 | 仅报告：七个仿真任务未隔离源策略质量 |
| [GOHSP: A Unified Framework of Graph and Optimization-based Heterogeneous Structured Pruning for Vision Transformer](https://arxiv.org/pdf/2301.05345v1) | 2023-01-16 | ViT 头并非等价，图排序可引导头与列联合剪枝；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未分离各环节增益 |
| [Prompting Neural Machine Translation with Translation Memories](https://arxiv.org/pdf/2301.05380v1) | 2023-01-16 | 免重训接入双语记忆，但启用条件受匹配度约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：门槛依赖语对和模型 |
| [In BLOOM: Creativity and Affinity in Artificial Lyrics and Art](https://arxiv.org/pdf/2301.05402v1) | 2023-01-16 | 调高核采样概率阈值时分布指标与人评排名可分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单语体单提示的评价反例 |
| [Improving Generalization of Adapter-Based Cross-lingual Transfer with Scheduled Unfreezing](https://arxiv.org/pdf/2301.05487v1) | 2023-01-16 | 跨语适配器分批解冻可改善迁移，Fisher 调度未必胜过固定顺序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：迁移任务和底座决定收益 |

## 4. 证据与知识整合

### [Language-Informed Transfer Learning for Embodied Household Activities](https://arxiv.org/pdf/2301.05318v1)

v1 图 3–6、表 1。BEHAVIOR 把状态和目标文本经 SimCSE 取余弦相似度；迁移 PPO 网络时重置随对象数变化的 actor 输出层。7 项源任务各训 512 回合取三次最佳，5 个目标对照从零训练。前 80 回合碗碟与橱柜任务互相迁移有利，但高质量的异类策略也可能奏效，160 回合正迁移减少。重训动作头有成本，基线奖励可为负，曲线面积比也不等于成功率；不能据此固定按文本最近邻选真机策略。

### [GOHSP: A Unified Framework of Graph and Optimization-based Heterogeneous Structured Pruning for Vision Transformer](https://arxiv.org/pdf/2301.05345v1)

v1 式 2、8–15，表 1–2、图 3。以头输出余弦相似度构图，稳态权重给头排序，软掩码配合列稀疏投影，需迭代优化。ImageNet 上 DeiT-Tiny，SGD、batch 256、30% 稀疏，GOHSP 的 Top-1 为 70.24%，S²ViTE 70.12%，SSP 68.59%，稠密 72.20%。摘要的 1.65 点针对 SSP，且剩余参数 4.0M 对 4.2M，不是等参数优势。软硬剪枝对照在 CIFAR-10，未证明图排序独立贡献；不推断部署提速。

### [Prompting Neural Machine Translation with Translation Memories](https://arxiv.org/pdf/2301.05380v1)

v1 表 1、4–5、图 3。取最相似句对，源句拼进编码端，译文作解码前缀，代价是检索和两侧额外长度。UNPC 英中 3,000 句，NiuTrans WMT20 无记忆 BLEU 41.42，分号模板 42.31，片段仅 39.85；按模糊匹配分桶，低于 0.6 反降，高于 0.8 各句级模板均改善。分桶非随机干预；WMT19 德英字幕域也未获益，不能把 0.8 复制给任意检索系统。

### [In BLOOM: Creativity and Affinity in Artificial Lyrics and Art](https://arxiv.org/pdf/2301.05402v1)

v1 表 2、图 3、Amazon Mechanical Turk 和 MAUVE Calculation。BLOOM-176B 固定中文提示，MojimLyrics 真实样本 3,000 对各档生成 3,000，MAUVE 固定 seed 0；top-p 从 0.95 升至 0.99，MAUVE 从 0.269 升到 0.293，人工创造性和喜好却从峰值区回落。每档抽 60 条、每条安排 3 人评分并筛低质量回复；人工和自动样本量不同，未据此推断显著性或全局最优采样值。

### [Improving Generalization of Adapter-Based Cross-lingual Transfer with Scheduled Unfreezing](https://arxiv.org/pdf/2301.05487v1)

v1 算法 1、§5、表 2、图 5、§7。冻结多语底座，每隔 k 步按 Fisher 迹排序解冻任务适配器（FUN），另试自上而下 GU、随机与常规训练。英语训练、非英语均值，A100 或 V100 四次运行；XNLI 上 mBERT 准确率从 57.78 到 FUN 61.36，GU 61.67；XLM-R 从 73.31 到 FUN 73.13。需搜 k 并估计梯度统计，FUN 在 mBERT 上顺序接近 GU，相关性不确立因果。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外线索：[2301.05489](https://arxiv.org/pdf/2301.05489v1) 的 DIRAC 感知与失真调节及少步解码已见 ICLR 2023 在审稿；2022 年 11 月公开讨论已开展，不当作本窗首次披露。若恢复该论坛的首次开放记录，仅回对应早稿日；后续添加基础编解码器和 LPIPS 的 v3 也不倒灌。

## 6. 复核

复核者：主协调者（非作者，独立于 jan_c）

结论：通过

核对 291 条公告的使用范围与五份 v1 的证据位置、评分和仅报告边界，分别回看迁移试验的重置、稀疏度对照、匹配分桶、MAUVE 与跨语均值。核查 DIRAC 早稿、2203.04640 会议稿和 2205.14258 小勘误记录；抽查 05372、05421、05499、05508，未全审无关题目。无改书。 V3 单份校验通过。
