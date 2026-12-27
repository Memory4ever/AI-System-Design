# Daily Research — 2023-04-27

**规范：** V3
**窗口：** 2023-04-26 ～ 2023-04-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:44:00+08:00

## 1. 结论

四项首次公开和一项重要修订已审到确版对照。低精度训练应分别定位输入/权重/梯度格式和优化器更新失稳；patch 训练虽然便宜，纯局部监督和大数据 FID 有反侧；受测翻译模型则说明固定状态和逐 token 源句读出的适用条件不同。Ch28、Ch24 均已通过独立写后复核，本日整日独立复核通过。RPTQ 的新增位宽对照不是新 kernel；ICL v3 的无 CoT 图原就存在。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 1492 条 [News RSS](https://openai.com/news/rss.xml)本窗零；[04-26 07:47:37Z Research](https://web.archive.org/web/20230426074737id_/https://openai.com/research)实得 20 个去重链接，最近 03-17，定点读到 2022-01。 | 已检查 | 仅当日快照和 News，不代其他出版通道。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)本窗精确 CDX 200/空。 | 受阻 | 无可读当窗正文；有目标原页才重开。 |
| SRC-GOOGLE-AI | [定日 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-25T16%3A00%3A00Z&published-max=2023-04-26T16%3A00%3A00Z&max-results=50)一条 [LayerNAS](https://research.google/blog/layernas-neural-architecture-search-in-polynomial-complexity/)，BJT 01:20；同核心 [v1](https://arxiv.org/abs/2304.11517v1)在 04-25 New，未作新实验。 | 受阻 | 已核博客事件，DeepMind/Research 当窗论文目录仍缺。 |
| SRC-META-AI | FAIR Publications 精确 CDX 200/空。 | 受阻 | 当窗论文、训练原件无可读档。 |
| SRC-QWEN | [官方首页](https://qwenlm.github.io/)精确 CDX 200/空。 | 受阻 | 缺当窗可定位原件。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)精确 CDX 200/空。 | 受阻 | 非机构零发布声明。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)精确 CDX 200/空。 | 受阻 | 缺当窗官方资料。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查。 | 受阻 | 只在明确解除后重开。 |
| SRC-ZAI | [ChatGLM-6B 04-26 确切补丁](https://github.com/zai-org/ChatGLM-6B/commit/286b4cb8f4175865fd0736d36e032ad08ca7ad43.patch)只增加 ChatSQL 社区链接；精确 GitHub Release/Issues 查询空。 | 受阻 | 不把社区链接当首发；旧 Research 当窗原件未恢复。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)按 `article_type` 1/2 × `x-tt-locale` US/CN 实际重放：论文 US/CN 11/0，博客 US/CN 0/0，均无续页。按原 `ArticleMeta.PublishDate` 转北京时间，窗前最近 02-20、窗后最近 05-25，04-26 无项（见 §6）。 | 已检查 | 仅限可见目录，不代同期发布全集。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 定日 REST](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-25T16%3A00%3A00Z&until=2023-04-26T15%3A59%3A59Z&per_page=100)200/空，旧技术博客精确 CDX 200/空。 | 受阻 | 缺博客原件或具名官方报告。 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代公开在 2025-04。 | 不适用 | 仅指 MiMo。 |
| SRC-MINIMAX | 技术博客精确 CDX 200/空。 | 受阻 | 缺当窗对应原件。 |
| SRC-ARXIV | [04-26 05:32:00Z 实际合并榜](https://web.archive.org/web/20230426053200/https://arxiv.org/list/cs/new)，New 290/Cross 52/Replacements 202。按 12 类主题及早稿/修订具名信号筛查；单 DOI 补登记边界。 | 已检查 | 544 原位置非审阅量，DataCite 不代公告。 |

[精确入口、原件指纹和代表排除](../_sources/daily-20230427/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SwitchBack / StableAdamW](https://arxiv.org/abs/2304.13013v1) | 2023-04-26 | 低比特只给相容的乘法，更新失稳另作 tensor 级诊断；3+3+2=8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#动态逐层控制带来的新状态)仅采累计二阶矩时效诊断，[独立 POST](../_sources/daily-20230427/BOOKS_POST_ADAM_INDEPENDENT.md)通过。 |
| [Patch Diffusion](https://arxiv.org/abs/2304.12526v1) | 2023-04-26 | 随机尺寸和少量全图监督的训练成本与全图质量取舍；2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#training--inference-mismatch)，已通过[独立 POST](../_sources/daily-20230427/FINAL_INDEPENDENT.md)。 |
| [State Spaces Aren't Enough](https://arxiv.org/abs/2304.12776v1) | 2023-04-26 | 翻译长句暴露固定状态读出限制，明确源侧访问的混合分支；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史)已对压缩状态与显式注意力区分写读和两份成本。 |
| [Multi-Chain Reasoning](https://arxiv.org/abs/2304.13007v1) | 2023-04-26 | 多链中间问答可作为下一模型输入，非末答案投票；2+2+2=6 | 标准完成 | 仅报告：受限的问答聚合与解释可读性，不作独立 verifier。 |
| [RPTQ v3](https://arxiv.org/abs/2304.01089v3) | 2023-04-26 | 新增量化对照，同模式收益依赖位宽且有反退；重要修订，不重复评分 | 深入完成 | 仅报告：配置相关的 PPL 修订和反侧，不补写为目标 kernel 或运行时采用。 |

## 4. 证据与知识整合

### [SwitchBack / StableAdamW](https://arxiv.org/abs/2304.13013v1)

v1 §2.2/Figs. 1–4 把输入和梯度逐行、权重逐张量量化；int8 做前向及输入梯度乘法，内积跨 batch×sequence 的权重梯度保高精度。受测 CLIP ViT-Huge 相对 BF16 只低 0.1 个百分点，对照 LLM.int8 计算路径低 5.9 点；4×A100、每卡 batch 256、重算的单节点速度另按自制与原生 PyTorch 线性基线，不把裸 GEMM 或 int8 原生结果嫁给 FP8 仿真（FP8 准确取值加 FP16 算术）。§3.4–3.6/Figs. 9–11 另看 patch embedding 的当前平方梯度/二阶矩 RMS，原日志中可领先 loss 尖峰 1–8 步，不是任意层预警。按张量减小更新与全局梯度裁剪都可减轻所测尖峰，前者的所测零样本结果较好；累计二阶矩滞后只是一条诊断，受控干预本身会改变训练轨道。Ch28 只采用诊断与按张量更新的分工，经[独立 POST](../_sources/daily-20230427/BOOKS_POST_ADAM_INDEPENDENT.md)确认；量化命题留在日报。

### [Patch Diffusion](https://arxiv.org/abs/2304.12526v1)

v1 §§3.1–3.4 用整图归一位置的两个通道给不同尺寸裁块设条件，随机混合半幅、四分之一边长和全图，反向采样仍处理整图。§4.1 16×V100、batch 512、200M 样本试验中纯局部 p=0 的 FID 较差，少量整图有帮助；不是验证任意 patch 独立。Table 3 的 AFHQv2-Cat（约 5k 样本），同 EDM 骨干、训练 75M 输入、50 NFE，从约 18 h/FID 4.60 到约 9 h/3.11；Dog 边际较小。Table 1 大数据同 EDM 骨干、50 NFE 却由 FID 1.66/2.60 变 1.77/3.11，约 48→24h，不说同质量普遍加速。额外全局监督、解码、采样费用和不同数据规模需分算。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#training--inference-mismatch)已在空间支持段后补裁块尺度、整图比例及独立布局验收，经非写入者检查实际段落及前后文。

### [State Spaces Aren't Enough](https://arxiv.org/abs/2304.12776v1)

v1 §3 区分把源与目标接进 S4 状态与在 S4 decoder 上另开 cross-attention 到显式源位置。WMT’14 En→De Table 2 的长句 BLEU 26.4（Transformer）/21.4（普通 S4），反转源 S4 到 22.5 并未闭合；Table 5 同切片 S4-S4a 25.3、Transformer-S4a 26.5，但层分配不同，不当单因果证据。Table 6 有四方向，De→En 的 hybrid 与标准 Transformer 同为 31.4，其余有小幅提升；不把遮挡热图解释成确证逐词内部因果或业务长上下文能力。显式读取要保源状态并支付额外注意力，仍未核同密度部署时间。覆盖与 Ch22 的保留/消费原则相符。

### [Multi-Chain Reasoning](https://arxiv.org/abs/2304.13007v1)

v1 §§3–5 的同一 code-davinci-002 基座先交织检索生成一条 greedy 加四条采样链，把各中间问答作为另一次请求的文本，而非只投末答案。§4.2 Table 2 HotpotQA（500）SC@5/SCR/MCR 是 51.3/56.4/57.0，说明加入聚合器和再给多链是两个影响；Table 4 的 Fermi 测试 SC@5 39.8、MCR 39.7，存在反侧。Table 3 同 15 条提案不等同费用，MCR+SC 另走三次聚合，阅读上下文更长。§5 的解释检验只在质量得分为 3 的已选子样本手工尝试得到同答案，不能证明解释忠实、模型不共错或外部事实已经核实。

### [RPTQ v3](https://arxiv.org/abs/2304.01089v3)

较 [v2](https://arxiv.org/html/2304.01089v2)，[v3 Appendix A.2 Tables 4–5](https://arxiv.org/html/2304.01089v3#A1.SS2)加 SmoothQuant 与相同分组设置的 PEG。OPT-30B/WikiText-2，W4A4 的 SmoothQuant/RPTQ PPL 18435.66/11.15，而 W4A8 9.96/10.22 反排序；同样应看 PT/C4 与组数、校准覆盖。RPTQ 的激活 min/max 聚类重排与配合的 GPTQ 权重路径不是附录新发明，不能把不同布局的质量差宣称单一缩放策略的唯一因果，也没有目标 kernel、重排开销或服务延迟的同预算证明。

代表性排除：当日 ICL v3 的无 CoT 图和分组规则在 v2 已经存在；SwiftTron 仍为综合数据、DiffFit 未恢复出实质边界变化。PEFT-Ref 的统一抽象未证明组合落地；AudioGPT 没有同底座/工具及预算的配对系统新证据，未读取媒体。见[具名原记录](../_sources/daily-20230427/DISCOVERY.md)。

## 5. 缺口与下一步

- 本窗无可执行待办。Ch28 [实际 POST](../_sources/daily-20230427/BOOKS_POST_ADAM_INDEPENDENT.md)和 Ch24 [实际 POST](../_sources/daily-20230427/FINAL_INDEPENDENT.md)均通过；两处写入位置已释放。
- **本窗终态保留项：** §2 尚无历史原件的日级目录及 ChatSQL 的独立首发证据，不用于正面证据、Books 或无遗漏断言。有可读当窗原页、具名发布或真实版本事件才定点重开相应分支；Hunyuan 仅在明确解除暂停后重开。

## 6. 复核

复核者：主协调（非本日报作者及书稿写入者）

结论：通过

[整日独立回执](../_sources/daily-20230427/FINAL_INDEPENDENT.md)覆盖原榜主题与停止范围、Seed 四组重放、四项首次公开和 RPTQ 两版对照、具名更版与分层排除，并读回 Ch24 与 Ch28 实际段落及 §5 隔离。原榜与未恢复档案不作逐条审完的声明。V3 报告校验通过。
