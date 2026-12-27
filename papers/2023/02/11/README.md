# Daily Research — 2023-02-11

**规范：** V3
**窗口：** 2023-02-10 ～ 2023-02-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:43:48+08:00

## 1. 结论

本窗确证 arXiv 02-10 官方日榜。UniPC 调整数值求解而复用模型评价，Q-Diffusion 在部署前从不同时间步收集校准状态；两者均不能把方法指标直接当作服务端墙钟收益。Toolformer 给普通工具 trace 的离线筛例证据，不替工具调用的运行时授权。外部检索和代理训练路径同样需要分开核对目标模型、数据或索引和上线工作点。

16 个候选家族已完成对应深度的证据审阅及独立复核：14 个首公开家族、两个重要修订。440 是宽榜原始行数，不是初筛项数。Ch78 落实 Toolformer 训练筛例一段且独立写后通过；Q-Diffusion 的采用命题已有覆盖，其余仅报告。§5 的外部保留项不是覆盖通过或候选证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 条，按带时区 `pubDate` 收窗内零条；[ChatGPT Plus](https://openai.com/index/chatgpt-plus/) 官方页补注 02-10 扩展地区，只有供应范围，无技术机制；同期 Research 的 CDX 无 200 捕获。 | 已检查 | News 与具名发布切片不是完整历史 Research 存档。 |
| SRC-ANTHROPIC | Research/News 同期 CDX 无 200；[最近 Research 回放](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research) 和[具名 Claude 官方发布](https://www.anthropic.com/news/introducing-claude) 都在 3 月。 | 受阻 | 缺 02-10 实际 Research/News 题录或具名同窗原发；窗外实物不代。 |
| SRC-GOOGLE-AI | [当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-09T16%3A00%3A00Z&published-max=2023-02-10T16%3A00%3A00Z&max-results=50) 一条且无下一页，量子硬件不入；02-06 Google Pubs 完整载荷 15,015 条/2023 年 71 条，按主题核同源早稿；02-16 DeepMind Blog 两页为窗外。 | 受阻 | Google Pubs 只有年级且非同期；DeepMind 缺同期。必要时限具名当窗原件，Atom 不涵盖两者。 |
| SRC-META-AI | [Newsroom 精确窗口 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-09T16%3A00%3A00Z&before=2023-02-10T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle) 无条目；[FAIR 02-10 实物](https://web.archive.org/web/20230210053834/https://research.facebook.com/publications/) 核首十卡片，Load More 跳到 02-06 回放。 | 受阻 | 卡片多是卷会日期，不证明首公开；缺当窗后续分页或原发。 |
| SRC-QWEN | [Tongyi Qianwen 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 在 04-11；官方开放 Qwen 首版也晚于 02-10。 | 不适用 | 只限具名 Qwen 项目路线，不外推 Alibaba 研究。 |
| SRC-DEEPSEEK | 当前 Research 精确 CDX 续查空，[官方 DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)的具名事件晚于本窗；组织 API 403。 | 受阻 | 缺该时段的官方目录，后发路线不能代表机构全部。 |
| SRC-MOONSHOT | Kimi Blog 当窗 CDX 空，官方公开组织 API 直接 403；现有具名 Help Center 是后发资料。 | 受阻 | 缺可验证的当年开放项目起始或同期原发；不绕限额。 |
| SRC-TENCENT-HUNYUAN | 用户指定继续暂停，未访问研究页或备选入口。 | 受阻 | 只有用户解除暂停才重开，不用于覆盖或无遗漏断言。 |
| SRC-ZAI | Research 同期 CDX 空；[GLM-130B 提交窗口](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-09T16:00:00Z&until=2023-02-10T15:59:59Z&per_page=100) 返回空；[官方沿革](https://www.zhipuai.cn/en/about) 对应 02-10 无具名发布。 | 已检查 | 仅已核历史项目与具名发布，提交时间/仓史不能覆盖全目录或证明未公开。 |
| SRC-BYTEDANCE-SEED | [官方年度 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 依次检查 `article_type=1/2/3/4`，本次均 `total:0/has_more:false`；正式论文页为动态目录。 | 已检查 | 只限当前接口的历史回填，不外推历史覆盖。 |
| SRC-BAIDU-ERNIE | [ERNIE 当窗默认分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-02-09T16:00:00Z&until=2023-02-10T15:59:59Z&per_page=100) 返回空；ERNIE Blog 同期 CDX 续查空。 | 受阻 | 缺同期技术发布目录或可验证日期的具名原件；仓查询也不提供公开发布。 |
| SRC-XIAOMI-MIMO | [小米季度披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3) 确认首个开源推理语言模型 MiMo 为 2025-04。 | 不适用 | 仅限 MiMo 路线。 |
| SRC-MINIMAX | 官文中英文 Blog 同期 CDX 无 200；[公司披露](https://ir.minimax.io/corporate-information/company-profile) 确认窗前已经成立。 | 受阻 | 不把空档或后续模型发布当作 02-10 确认零命中；需同期原发。 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20230210022625id_/https://arxiv.org/list/cs/new) 页头为 Fri 10 Feb，New/Cross/Replace 一页 440 行；[主题收窄、两页 DataCite 和 Replace 定点差分](../_sources/daily-20230211/DISCOVERY.md)，未用 Catchup。 | 已检查 | 两个 ICLR 家族最早公开/实质差分独立隔离，详见 §5。 |
| SRC-OPENREVIEW | ICLR 精确候选论坛，定点查 EVA 与分层 VAE 的更早可见版本，而非扫描 ICLR 全会议。 | 受阻 | 论坛验证页，公开 API 403，精确早期 CDX 空；需要带读者权限与日期的公开版本历史/早稿。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Toolformer](https://arxiv.org/abs/2302.04761v1) | 2023-02-10 | 用后续 token loss 与无调用/无返回双对照筛选工具 trace；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78 既有 Toolformer 段落](../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移) 已限范围写入，[独立 POST 通过](../_sources/daily-20230211/BOOKS_POST_COORDINATOR.md)；不改运行时授权。 |
| [Q-Diffusion](https://arxiv.org/abs/2302.04304v1) | 2023-02-10 | 跨去噪时步采校准状态，重新限定 PTQ 的采样单元；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [校准深度](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数) 已承载共享权重跨步采校准与轨迹偏差。 |
| [UniPC](https://arxiv.org/abs/2302.04867v1) | 2023-02-10 | 用已算网络输出形成无追加 NFE 的高阶校正；2 + 2 + 2 = 6 | 标准完成 | 仅报告：此版本限定特定 ODE 工作点、只测 NFE/FID，不另写生产时延。 |
| [FLS](https://arxiv.org/abs/2302.04440v1) | 2023-02-10 | 分离样本质量与特定训练数据复制的评价盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：train/test 双边与参考特征可得时的诊断。 |
| [Offsite-Tuning](https://arxiv.org/abs/2302.04870v1) | 2023-02-10 | 压缩代理上训练的 adapter 插回真实主干，部署另验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低维代理训练与同源插回是局部接口，不作保密或代理通用保证。 |
| [Re-ViLM](https://arxiv.org/abs/2302.04858v1) | 2023-02-10 | 图文检索加入 captioning 上下文，同图与同 caption 路径区分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像描述和特定索引对照，不一般化成缩模型或对任意多模态任务有益。 |
| [Geometry of Score Based Generative Models](https://arxiv.org/abs/2302.04411v1) | 2023-02-10 | 以另训投影补大步近似偏差，暴露步数与计算区别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定 SDE、64×64 图像和追加投影网络，缺同 NFE 性能对照。 |
| [Object-Centric Representations for RL](https://arxiv.org/abs/2302.04419v1) | 2023-02-10 | object-slot 预训练收益依赖关系任务及跨 slot aggregation；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控模拟的对照与反例，不推广到视觉覆盖或物理执行。 |
| [Athena-RR](https://arxiv.org/abs/2302.04424v1) | 2023-02-10 | 固定生成器后对照任务排序与线上交互结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定会话环境，线上不等独立内容、事实或跨域保证。 |
| [DQMQ](https://arxiv.org/abs/2302.04453v1) | 2023-02-10 | 将输入质量纳入动态逐块精度选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ResNet 图像分布与指标，未验证目标推理栈。 |
| [PyFiXV](https://arxiv.org/abs/2302.04662v1) | 2023-02-10 | 用代理回译＋AST 一致性对语法反馈做拒收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：是教学语法反馈的验证 proxy，不是语义或代码安全证明。 |
| [Explanation Selection](https://arxiv.org/abs/2302.04813v1) | 2023-02-10 | 无标注集上用单示例 proxy 收窄解释组合搜索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖可调用模型与同模型银标，未改变解释忠实性结论。 |
| [Weight-space regions](https://arxiv.org/abs/2302.04863v1) | 2023-02-10 | 分离同源 checkpoint 权重的局部插值与无约束融合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限起点、任务和插值试验，不外推任意 model merging。 |
| [ELBA](https://arxiv.org/abs/2302.04865v1) | 2023-02-10 | 具身的何时询问和问答信息选择是两个模块；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟环境和有限 QA，低绝对成功率，未验证开放环境。 |
| [COMPS v4](https://arxiv.org/abs/2210.01963v4) | 2023-02-10 | 重要修订：新增 nonce/措辞对照与 miniCOMPS 区分稳健继承和表面偏好；不重复评分 | 深入完成 | 仅报告：旧干扰结论并非本窗新发，新对照限测量协议。 |
| [Better Pre-Training v2](https://arxiv.org/abs/2210.04246v2) | 2023-02-10 | 重要修订：DDRP Eq. 10 删除位置投影，更新额外参数口径；不重复评分 | 深入完成 | 仅报告：原稿部分数学表述更正，Books 无对应错误公式；无更版重训或新实现证据。 |

## 4. 证据与知识整合

确版的条件、关键对照、反例与边界详见[作者证据工作稿](../_sources/daily-20230211/EVIDENCE.md)。以下判断不表示已有独立复核或 Books 写入。

### [Toolformer](https://arxiv.org/abs/2302.04761v1)

§2 的双对照要求工具结果本身改善后继 token loss，避免把调用串的文字线索当作返回收益。§4 Table 4 在普通计算器场景比较同底座的 CCNet 对照、增强训练后禁用/启用工具；Table 8 的 WikiText 相对同 CCNet 微调对照持平，不优于未微调 GPT-J。这里只补 Ch78 的训练筛例，采用范围限普通计算与翻译对照；离线预测效用不是线上必要性、访问/执行授权或返回真实性。已有两道 gate 不改。

### [Q-Diffusion](https://arxiv.org/abs/2302.04304v1)

§3.2/Alg. 1 跨步采中间激活并按 block 校准；原模型走过的参考轨迹不等于部署低精度更新可达的全部状态。§4 Table 2 在固定 100 步 DDIM 的 W4A8 对照改善 FID，定制 CUDA kernels 仍是未来工作。现有 Ch49 跨步校准与误差累积已覆盖首版采用命题，不把后续版本的拼接分拆倒填。

### [UniPC](https://arxiv.org/abs/2302.04867v1)

§3.1/3.4 的高阶校正复用网络结果而非取消所有额外计算；§4 Table 1 的较优 `B(h)` 随 NFE 预算改变。有限 FID 改进不等 latency 或通用质量提高。

### [FLS](https://arxiv.org/abs/2302.04440v1)

§3.2 用 train 样本估核宽、用 test 样本估泛化；§4 对复制、变换及特定模型测试。特征空间与数据拆分决定可解释性；不是隐私保证或另一套万能评分。

### [Offsite-Tuning](https://arxiv.org/abs/2302.04870v1)

§4 先用缩层代理拟合 A，再在原模型插入 A'；§5.4 Table 4 显示代理和插回的困惑度不同。不能用代理能拟合来断言插回成功，也不能用代理较弱来证明保密。

### [Re-ViLM](https://arxiv.org/abs/2302.04858v1)

§3.3 的同图去重与训练标签参与的 caption 去重权限不同；§5 中零样本提升伴参数差，8-shot 的个别指标略退。索引的维护成本和时延未测。

### [Geometry of Score Based Generative Models](https://arxiv.org/abs/2302.04411v1)

§7–9 的额外投影在部分少步设置改善 FID；SVHN 100 步反退。额外投影网络的训练和每步推理不得从基线预算消失。

### [Object-Centric Representations for RL](https://arxiv.org/abs/2302.04419v1)

§4/Table 2 将对象因素与聚合器区分；简单目标可不用显式对象关系，复杂关系任务中去掉相应聚合器后可能崩。仅支持受测任务。

### [Athena-RR](https://arxiv.org/abs/2302.04424v1)

§6 的 Recall@1 与上线 A/B 结果依赖不同数据、模型训练条件和会话长度阈值；不是任何通用评估器必然劣于任务 ranker 的证明。

### [DQMQ](https://arxiv.org/abs/2302.04453v1)

§IV–V 以人工质量扰动测试动态精度；模型质量和执行系统的位宽换挡、吞吐及 SLO 仍是两个问题。

### [PyFiXV](https://arxiv.org/abs/2302.04662v1)

§3.3 的回译一致性与报告精度绑定阈值和额外调用，覆盖下降清晰可见；不授反馈语义保证或代码安全。

### [Explanation Selection](https://arxiv.org/abs/2302.04813v1)

§4–7 将单例 proxy 与最终组合选择分开；同一模型生成和银标导致共同偏差，StrategyQA 本身不是一致正收益。

### [Weight-space regions](https://arxiv.org/abs/2302.04863v1)

§4/5/App. B 的同源起点和对齐参数是关键控制；低损失区是采样证据，不给任意排列、架构或模型族通用合并法。

### [ELBA](https://arxiv.org/abs/2302.04865v1)

TEACh §6 的混淆触发降低固定频问代价但不一定拿到最高任务成功。模板问答/已预测候选不证明真实人类反馈可用。

### [COMPS v4](https://arxiv.org/abs/2210.01963v4)

§4.3/App. C 相对 v3 新增造词、句式与 miniCOMPS 的控制样本。原/替换 nonce 下的相对偏好总体约 80% 一致，含干扰的两组约 73%，这是偏好方向一致率而非正确率；较大的 GPT-3 在 miniCOMPS 的特定中插干扰子集仍低于 chance。仅这组受控证据是本窗修订增量，不重复采用旧任务机制，也不推任意语境或开放问答鲁棒性。

### [Better Pre-Training v2](https://arxiv.org/abs/2210.04246v2)

两份确版的 Eq. 10 与 §5.4 共同显示，由方向与距离向量的逐元素积再乘投影矩阵，改为只用逐元素积；额外参数口径同步变化。GLUE 主表不变，不能以更版说明训练重跑、旧代码有误或部署加速。书稿没有该确版公式需要修订。

## 5. 缺口与下一步

- 本窗终态保留项：[EVA](https://openreview.net/forum?id=G-uNfHKrj46) 与[分层 VAE](https://openreview.net/forum?id=eWtMdr6yCmL) 的同期上榜与 v1 证据已取得；EVA 匿名早稿已见同核心内容，两项的 ICLR 早稿公众可见时间或实际版差未确定。需要同期 OpenReview 可读版本及日期、已存档作者根稿，或足以定位实际 v1 新差分的原件；仅重开对应家族，不用会议信息或 arXiv 题头替首次公开。未用于当窗正面证据、Books 或无遗漏断言。
- 本窗终态保留项：Anthropic Research/News 需本日目录；Google Pubs/DeepMind 需同期实体或具名原发；FAIR 需原分页或可归日的作者发布；DeepSeek、Z.ai、ERNIE、MiniMax、Kimi 需相应的同期技术目录或带日级证据的原发。仅重开该源或该材料，不把空档、API 访问受限或后发时间用作负面证明。Hunyuan 是用户明确暂停，只有用户解除后才访问。均不用于正面证据、Books 或「无遗漏」。

## 6. 复核

复核者：Sartre（非作者）。

结论：通过

[日级独立回执](../_sources/daily-20230211/FINAL_INDEPENDENT.md)核对实际公告、来源切片与隔离、全部候选的证据和分层排除。复用了[首批准入](../_sources/daily-20230211/ADMISSION_INDEPENDENT.md)、[尾批准入和 Ch78 写前](../_sources/daily-20230211/ADMISSION_SUPPLEMENT_INDEPENDENT.md)、[两项重要修订](../_sources/daily-20230211/REVISION_INDEPENDENT.md)与 [Ch78 实际书稿写后](../_sources/daily-20230211/BOOKS_POST_COORDINATOR.md)的有效结果。未复读宽榜全文，不将 §5 保留项算作覆盖。

最终落盘后 V3 结构校验通过；语义结论以上述非作者证据为准。
