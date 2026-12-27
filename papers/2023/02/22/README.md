# Daily Research — 2023-02-22

**规范：** V3
**窗口：** 2023-02-21 ～ 2023-02-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:52:50+08:00

## 1. 结论

本窗 7 个可采用家族：5 个首发工作候选及 2 个已有家族的重要扩展，均完成作者的确版审阅。函数空间扩散先决定随机过程再决定坐标离散；输出约束评价必须把不成结构的请求与结构内数值错误分开。两项的长期采用边界已由 Ch24、Ch66 承载，本次没有 Books 写入。UTP 的精确日期及历史全 CS 新批、机构目录仍有缺口，不能当作零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 原发戳 1492 条裁北京时间窗，无条目 | 已检查 | 只限所获 RSS，非同期全部 Research 归档 |
| SRC-ANTHROPIC | 研究页精确 CDX 无记录；[03-09 近邻原回放](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research) 与 [Claude 官宣](https://www.anthropic.com/news/introducing-claude)均在窗外 | 受阻 | 缺目标日可读 Research 目录或具名原发 |
| SRC-GOOGLE-AI | [当窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-02-20T16%3A00%3A00Z&published-max=2023-02-21T16%3A00%3A00Z&max-results=50)零条；[近邻 Pubs JSON](https://web.archive.org/web/20230222165357id_/https://research.google/static/data/publications-95dd7ba9d499c1ad903245d241eb1871a9ec30959f7755c46ea2866cf61c36b7.json) 2023 年 90 条但无日字段；DeepMind 精确 CDX 空、近邻超时 | 受阻 | 需两研究目录的日级发布信息或确切日期的具名原发 |
| SRC-META-AI | [Newsroom 窗口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-20T16%3A00%3A00Z&before=2023-02-21T15%3A59%3A59Z&per_page=100&_fields=title,date_gmt,link)一条社群宣传，范围外；[FAIR 当窗首屏](https://web.archive.org/web/20230221082606id_/https://research.facebook.com/publications/)实际十卡，下一页回放跳到 02-06，日级身份见侧记 | 受阻 | 首屏卷会标签不证明全文首发；缺本窗后续实物 |
| SRC-QWEN | [通义千问具名产品公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11 | 不适用 | 仅 Qwen 线路，不外推集团全部研究 |
| SRC-DEEPSEEK | 官网当窗精确 CDX 空，现 [Transparency](https://www.deepseek.com/en/transparency/) 不是同期题录 | 受阻 | 缺当窗研究源可读内容或具名原发 |
| SRC-MOONSHOT | Kimi 官方 Blog 当窗精确 CDX 空；[具名机构披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)所列上海 Moonshot AI 2023 年 4 月成立 | 不适用 | 仅具名项目/组织，不判断前身或个人 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除暂停后重开 |
| SRC-ZAI | Research 精确 CDX 空；[GLM-130B 同窗接口](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-20T16%3A00%3A00Z&until=2023-02-21T15%3A59%3A59Z&per_page=100)403 | 受阻 | 限额不当零命中；缺同期研究目录或具名原发 |
| SRC-BYTEDANCE-SEED | [英语论文目录](https://seed.bytedance.com/en/public_papers)对应原 API 2023 年切片 11 条且无下一页，本窗位于 02-20/05-25 的标签之间 | 已检查 | 仅当前回填，不作历史首公开或全覆盖断言 |
| SRC-BAIDU-ERNIE | Blog 精确 CDX 空；[ERNIE develop 同窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-20T16%3A00%3A00Z&until=2023-02-21T15%3A59%3A59Z&per_page=100)403 | 受阻 | 缺同期发布目录或具名原发 |
| SRC-XIAOMI-MIMO | [季度披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理语言模型为 2025 年 4 月 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | [官方中文 Blog](https://www.minimaxi.com/blog)精确 CDX 无匹配，公开路线不能还原本日研究目录 | 受阻 | 缺本窗原始目录或带日的具名技术发布 |
| SRC-ARXIV | [实际近邻原榜](https://web.archive.org/web/20230220213801/https://arxiv.org/list/cs/new)捕获在本窗但页头为 Mon 20 Feb 旧批；本窗 [DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-20T16%3A00%3A00Z+TO+2023-02-21T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)四页 1112 个唯一 DOI，按主题缩窄并对具名项核 v1 联合日期 | 受阻 | 无本日全 CS New/Cross/Replace 原件；联合判日只对满足条件的 v1 成立 |
| 表外：[Amazon Science / Alexa KILM](https://www.amazon.science/publications/kilm-knowledge-injection-into-encoder-decoder-language-models) | [官方仓历史](https://github.com/alexa/kilm/commits/main/)与[公开事件独核](../_sources/daily-20230222/KILM_PUBLIC_HISTORY.md)定位同核心工件已于北京 02-18 公开；本窗只审 arXiv v1 新的对照证据 | 已检查 | 代码与论文是同一材料家族的不同事件，不把公开工件移日 |
| 表外：[IFAAMAS 前稿](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p1684.pdf) | MAIE 家族触发；实读 AAMAS 2022 三页原稿并与 2023 年 arXiv 扩展 §V-D 精确比对 | 已检查 | 只核这一个家族，未扫会议 |

[实际查询、日期约束和分层排除](../_sources/daily-20230222/DISCOVERY.md)包括近邻不能补覆盖的证据。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ViTA v1](https://arxiv.org/html/2302.09108v1) | 2023-02-21 | Head 流水及跨 MLP 阶段留存共同避免中间层往返片外；2 + 1 + 2 = 5 | 标准完成 | 仅报告：目标 FPGA 的配置路径，无生产 LLM 实现、同资源跨设备对照 |
| [KILM v1](https://arxiv.org/html/2302.09170v1) | 2023-02-21 | 重要修订，不重复评分；论文公开同数据 BART+Merge 对照及一般任务回归，不重列已公开方法 | 深入完成 | 仅报告：BART 与有限评价协议，不推广到事实性或无能力回归 |
| [Bounding Capabilities with Prompt Constraints v1](https://arxiv.org/html/2302.09185v1) | 2023-02-21 | 按客观结构与标注风格拆约束，显示结构失败被筛掉会改变分母；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 的量尺与分母](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#主线新版本答对更多为什么先不上线) |
| [Scalable Prompt Generation v1](https://arxiv.org/html/2302.09236v1) | 2023-02-21 | 用示例或可变长度软提示形成多 labeler，另学标签读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：PET 半监督分类，不是通用 Agent prompt 或免无标注数据 |
| [Infinite-Dimensional Diffusion Models v1](https://arxiv.org/html/2302.10130v1) | 2023-02-21 | 在函数空间指定噪声协方差和参考测度，再离散及分账误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 连续场与坐标](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态) |
| [Cross-domain Compositing v1](https://arxiv.org/html/2302.10167v1) | 2023-02-21 | 限制去噪内外区域的更新和回跳，暴露局部保真与代价的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部图像编辑，不推广到语义保证或任意生成模型 |
| [MAIE 扩展稿](https://arxiv.org/html/2302.09318v1) | 2023-02-21 | 重要修订，不重复评分；相对 2022 前稿加入将两个模块分开关掉的仿真对照 | 深入完成 | 仅报告：只增加这一具体环境的组件证据，不重报原机制或物理能力 |

## 4. 证据与知识整合

下列 v1 的日期是[独立验证的同日联合范围](../_sources/daily-20230222/ADMISSION_COORDINATOR.md)，不是逐篇精确公布时刻。完整对照边界见[确版证据](../_sources/daily-20230222/EVIDENCE.md)。

### [ViTA v1](https://arxiv.org/html/2302.09108v1)

§III-B/Fig. 3 的收益来自两个位置的存活量重排；§IV/Table IV 的 Zynq ZC7020、150 MHz、ViT-B/16 256×256 RGB 设置报告 93.2% HUE、2.17 fps，固定配置的 DeiT-T HUE 仅 66.2%。不把 FPGA 综合结果当板级独立实测，也不把算术利用率换算为任意芯片的吞吐。

### [KILM v1](https://arxiv.org/html/2302.09170v1)

[02-18 公开的精确早仓](https://github.com/alexa/kilm/tree/0c1f1e170d4a2bc2fe846f47400d073c41b269b1)已有实体知识填空机制、训练代码与评估流程；本窗新增证据是 §5 同数据但不保结构的 BART+Merge 与 KILM 区分（收益随实体频率和评估项变化），以及 Table 6 的一般任务对照：BART-large GLUE 87.1→87.7，但 CNN/DailyMail ROUGE-1 44.14→43.15。不能把结构效应归为仅多读同源内容，也不能称整体无回归或验证每条事实。两事件不重复评分，不改旧日期或 Books。

### [Bounding Capabilities with Prompt Constraints v1](https://arxiv.org/html/2302.09185v1)

§4.3 受测 text-davinci-002 的写作风格人工一致度只有 α=0.31；§5.2 Fig. 5 先排掉不产生目标结构的回答，词/句/段分别 18%/39%/64%。这种条件分布不代表实际全部用户的精确结构成功率；其他模型端点的最大输出也不匹配。不由单条件结果签开放写作能力，现有 Ch66 已基本覆到测量和分母。

### [Scalable Prompt Generation v1](https://arxiv.org/html/2302.09236v1)

§2、§3.7、Table 3 分开软提示 labeler、数据伪标注和最终 classifier；同一 SSL 比较中 Demo+Soft 平均准确率 73.2，对 Fixed Soft 72.3。部分低资源条件可倒序，多模型训练、无标签推断和最终训练都计成本；不把这里的 readout 迁移到线上 Agent 工具。

### [Infinite-Dimensional Diffusion Models v1](https://arxiv.org/html/2302.10130v1)

§3/4/Theorem 2 把有限终点先验失配、指定积分器误差和拟合误差分开；Wasserstein-2 界依赖逆漂移二阶矩、Lipschitz 与优化误差，协方差并非单一采样网格旋钮。§6 有限高斯函数与一维路径对照不保证任意网格、物理变量、图像质量或时延。现有 Ch24 连续场与坐标的边界已覆盖采用选择。

### [Cross-domain Compositing v1](https://arxiv.org/html/2302.10167v1)

§3/4.4 的掩码内外更新和重采样在边界融合与既有主体保持间取舍。Table 4 单图 RTX 2080 Ti 的作者时延从 `R=0` 7s 到 `R=0.8` 54s；Table 1 的 116 人配对偏好和 Fig. 9 的困难视角失败不支持身份、几何及通用工作量保证。

### [MAIE 扩展稿](https://arxiv.org/html/2302.09318v1)

相对 [AAMAS 2022 前稿](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p1684.pdf) 已有两模块和 Mining 结果，本窗仅采用 §V-D/Fig. 9 的普通 Audio-Visual Navigation 仿真，在仅去 alignment、仅去 importance、两者都去的条件比较组件。作者读到的训练趋势不证明各外部条件中的实际时延或执行安全。

## 5. 缺口与下一步

- 本窗终态保留项：缺含实际 Tue 21 Feb 日头的全 CS New/Cross/Replace 原榜、日期可核的当时邮件或同等原件，及 [UTP v1](https://arxiv.org/abs/2302.09302v1) 的单篇原发日期（登记加规则的完整区间跨日）。只针对受影响事件重开，不否定已经有联合范围的 v1。
- 已切分的非待办：[KILM 公开事件核验](../_sources/daily-20230222/KILM_PUBLIC_HISTORY.md)已把工件定为北京 02-18，属于已验收的 02-19 报告窗，不由本日重跑或写入；本日 §3/4 只接 02-21 arXiv 正文新增的受控证据。
- Anthropic、Google Pubs/DeepMind、FAIR 后续分页、DeepSeek、Z.ai、ERNIE、MiniMax 需 §2 所述同期目录或有可核日期的具名原发；Hunyuan 仍暂停。以上隔离项不用于候选、正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：总协调（非本日日报与证据稿作者）

结论：通过

[独立终验](../_sources/daily-20230222/FINAL_INDEPENDENT.md)已实际核 7 个确版家族、代表性排除、日历与来源隔离、KILM 工件/论文事件分离以及 Ch24/Ch66 的已有覆盖。沿用[首批准入及日期校准](../_sources/daily-20230222/ADMISSION_COORDINATOR.md)和 [KILM 公开事件补证](../_sources/daily-20230222/KILM_PUBLIC_HISTORY.md)。本次无 Books 写入；V3 校验另行通过，不替代语义复核。
