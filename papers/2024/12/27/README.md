# Daily Research — 2024-12-27

**规范：** V3
**窗口：** 2024-12-26 ～ 2024-12-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:47+08:00

## 1. 结论

本窗 **1 个家族、深入审阅**：DeepSeek-V3 的作者发布、模型权重与 53 页技术正文在 12-26 已公开，不能等后来的 arXiv 收录才记首发。应保留两个具体机制：双向微批调度如何让可执行的计算覆盖专家通信，以及串接的多步辅助训练如何保留因果顺序却不改变普通解码步长。已分别写入 Ch38、Ch18 并独立复核；其他已有章节不重复写。未采用产品宣称的速度或横向榜单，未把训练框架描述当可复现部署。arXiv 圣诞公告暂停，机构仍单独检查。[发现与原件记录](../_sources/daily-20241227/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 12-20 研究至 12-27 公司结构文章；[官方年终节目](https://openai.com/12-days/)止于已公开预览。 | 已检查 | 机构结构不纳入机制；不补造零时占位字段的精确首发。 |
| SRC-ANTHROPIC | [当时新闻回放](https://web.archive.org/web/20241226114908/https://www.anthropic.com/news)、[研究入口](https://www.anthropic.com/research)与具名邻项日期；Alignment Faking 与 Building Effective Agents 早于本窗。 | 已检查 | 回放仅有可见编目，不是后续全文的时间证据。 |
| SRC-GOOGLE-AI | [Google Research 年末档](https://research.google/blog/2024/12/)、[DeepMind 出版选列](https://deepmind.google/research/publications/page/3/)12-23 latent deliberation → 12-26 appropriateness → 12-31 sequential tasks。 | 已检查 | 没有以“AI”字样纳入本窗社会规范论文；见发现记录。 |
| SRC-META-AI | [Publication p9](https://ai.meta.com/global_search/?page=9)、[p10](https://ai.meta.com/global_search/?page=10)及[Blog p13](https://ai.meta.com/blog/?page=13) 12-18 → 次年 01-02，按模型架构与训练检索。 | 已检查 | 只对可见相关发布切片。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) QVQ `2024-12-25 +0800` → 2025-01-14 PRM；[QVQ](https://qwenlm.github.io/blog/qvq-72b-preview/)是本窗前首发。 | 已检查 | 不把重复挂载或版本名当新实现。 |
| SRC-DEEPSEEK | [12-26 官方发布](https://deepseek.com/news/deepseek-v3/)、[同期 API 原公告](https://api-docs.deepseek.com/zh-cn/news/news1226/)、[发布提交](https://github.com/deepseek-ai/DeepSeek-V3/commit/4c2fdb8f55e049553b9f4f1a3241f86d739c8cf8)和[固定模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/dd31960ee457249502f7c6a652a30ff78e9fc792/README.md)。 | 已检查 | 公开权重与推理接口不是全训练栈及原始数据公开；不引用无可比条件的性能数字。 |
| SRC-MOONSHOT | [Kimi 平台日志](https://platform.kimi.com/blog/posts/changelog)12-02→2025-01-13，辅以 [当日组织查询](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2024-12-26..2024-12-27)；Kimi k1 已在本月前段发布。 | 已检查 | 空建仓不是全部研究完整记录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料，未访问、未换入口。 | 受阻 | 仅授权恢复后重开。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)、[发布档](https://docs.z.ai/release-notes/new-released)，只定位当天 GLM、CogAgent 及系统论文线索。官网 CogAgent 公开说明标 12-30；早期提交不代公开。 | 受阻 | 不能从模型命名或当前目录证明 12-26 同期研究齐全。 |
| SRC-BYTEDANCE-SEED | [2024 英文论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)上界 12-19、[博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)上界 12-12，停止于首个降序页。 | 已检查 | 日期是作者目录记录不重置 paper。 |
| SRC-BAIDU-ERNIE | [千帆 2024 更新史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)12-26 的 SFT 基座、批推理/评估与导出条目，[文心术博客](https://ernie.baidu.com/blog/zh/)同日查漏。 | 已检查 | 当日开放能力和 API 参数不证明新的长上下文训练机制。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首次发布是 2025 年 4 月。 | 不适用 | 仅指 MiMo。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)研究、[Agent Tech](https://agent.minimax.io/docs/techblog)和[官方仓日期切片](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-26..2024-12-27)定点。 | 受阻 | 无可建立 12-26 覆盖的同期研究目录；后出模型不倒填。 |
| SRC-ARXIV | [2024 圣诞官方公告](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)明确取消 12-25 ET 公告，[上一实际榜](https://web.archive.org/web/20241225023302id_/https://arxiv.org/list/cs/new)为北京 12-25。 | 已检查 | 取消的是 arXiv 公告，不是作者独立发布。 |
| SRC-OPENREVIEW | [NeurIPS 2024 时间表](https://neurips.cc/Conferences/2024/Dates)已经结束；本窗无已确认相关新批次。 | 未触发 | 不扫每周来源，不查询用户暂停单项。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek-V3 首发技术报告](https://github.com/deepseek-ai/DeepSeek-V3/blob/4c2fdb8f55e049553b9f4f1a3241f86d739c8cf8/DeepSeek_V3.pdf) | 2024-12-26 | 专家通信与双向微批调度改变可用重叠，串接式多步监督改变训练目标但不强制块解码；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 双向流水](../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages)，`MODEL-DECODER-ONLY` [Ch18 多步辅助目标](../../../../books/part-02-model/18-decoder-only.md#块级输出还要定义联合分布与离散反馈) |

## 4. 证据与知识整合

### [DeepSeek-V3 首发技术报告](https://github.com/deepseek-ai/DeepSeek-V3/blob/4c2fdb8f55e049553b9f4f1a3241f86d739c8cf8/DeepSeek_V3.pdf)

**版本。** 首发 GitHub `4c2fdb8f55e049553b9f4f1a3241f86d739c8cf8` 在北京 12-26 19:01:57 加入正文；同期官方发布直接指向它，发布模型卡 `dd31960…` 也在北京时间当日 19:17:12 链接该文。实际可取首发 53 页 PDF，不将后出的 [arXiv v1](https://arxiv.org/abs/2412.19437v1) 或 v2 内容回填。当前默认分支删除旧 PDF 不影响固定提交。报告、代码/权重与新闻为同一首发家族，不因两个技术 owner 或多个镜像重复计分。

**流水线。** §3.2.1 图 4 先把同 stage 里可分开的 F/B 工作与专家 dispatch/combine 和 PP 传输排入同一图；B 的 `dI` 更早进入上游因果链，`dW` 能在不违反更新顺序的空档完成。图 5 从两端喂入微批，形成彼此有重叠机会的配对；表 2 对照 1F1B/ZB1P，双份参数与额外峰值激活是代价，不是无代价通用零气泡。§3.2.2 跨节点传输与本地转发、对通信 SM 的约束说明该计划依赖实际拓扑与重叠条件。Ch38 落实这个调度层次；不采全程速度倍率，不从理想图推断实机尾部或收敛。

**多步目标。** §2.2 图 3、式 21–25 用前一深度的隐状态和对应已知 token 构造下一深度输入；与同一隐状态上并列的独立 head 不同，是按预测顺序连接的训练目标。§4.5.1 表 4 的比较与发布训练均采用一个辅助预测深度；评估移除辅助模块，训练须付这一步额外计算，不是等训练费用的独立 head 对照。§5.4.3 另有使用该模块提供草稿的口径。训练目标、可选草稿与常规 next-token 推理不是一件事；可移除辅助模块，不由其训练效果保证无损块提交或任意任务净收益。Ch18 落实这一差别。

**已有覆盖与证据约束。** §2.1.2 的负载 bias 只进选择，专家贡献仍用原亲和度；§4.5.2 的比较不认证所有分布自动均衡。[Ch21 的全局负载段](../../../../books/part-02-model/21-moe.md#global-balance局部负载与训练动态分别观测)已分开 Top-k 支持集与专家语义权重。§3.3 的混合精度按算子选精度及累加路径，[Ch28 的混合精度段](../../../../books/part-04-training-system/28-pretraining.md#mixed-precision-为什么不是简单改-dtype)已单列 operand、累加误差与输出 dtype；不覆写书稿或沿用 v2 数字。官方阶段 GPU 账单不涵盖过去的研究与架构试验，且公开权重/推理支持不返推完整训练可复现。宣传式吞吐、跨模型排行榜及销售成本不采用。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 智谱、MiniMax 的 2024-12-26 相关研究目录未复原，只在获得同期官方目录或具名原始材料的日期时，重开对应源。
- 用户暂停的腾讯混元整源与不可分材料及指定 OpenReview 单项均不访问，也不使用替代入口；仅在获授权时重开。AI for Science 继续暂缓。

窗外线索，不阻塞本窗：12-27 模型卡出现 vLLM 接口说明和 FP8 转换脚本修复，按实际发布日另判定是否为重要修订。后续 arXiv 载体不改变此日首次公开。

## 6. 复核

复核者：`audit20241227`（独立、非作者及非 Books 写入者）。

结论：通过

核官方发布、固定 53 页 PDF、GitHub 与作者模型卡公开链、后续 arXiv 入库与圣诞公告断档；逐项核唯一家族 §2.1.2/§2.2/§3.2/§3.3/§4.5/§5.4.3，实际顺读 Ch18、Ch38 新段及相邻论证。修正 Figure 4/正文的 SM 说明、MTP 消融预算限制，并定位 Ch21/Ch28 对应段。按机构、类型与日期抽检 Google、百度、Qwen、Anthropic、OpenAI 和 Seed 原始入口；其余复核记录而非全量重扫。保留未恢复目录和暂停线索，不用于无遗漏断言。V3 和空白检查通过。
