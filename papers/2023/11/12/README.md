# Daily Research — 2023-11-12

**规范：** V3
**窗口：** 2023-11-11 ～ 2023-11-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T10:38:00+08:00

## 1. 结论

一个准入家族、一项受影响接口深审：ChatGLM3 的微调 demo 修正了工具定义的 JSON 渲染差异。它是输入契约纠错，不是新增工具运行机制，也没有定量行为评价。Books 已有覆盖，未改。arXiv 同期例行时钟及当窗快照均未发现当窗新批次；机构目录缺口不解释为零产出。

## 2. 来源覆盖

具体入口、时钟、原榜和筛选记录见 [DISCOVERY](../_sources/daily-20231112/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 当前索引、LLM/训练/Agent 日期补检；官方 RSS 1,457 项可解析，按北京时间本窗无项目；DevDay 原件与窗内外快照见 §5 | 受阻 | News RSS 不代 2023 完整 Research 出版目录；DevDay 更正不能归入本窗 |
| SRC-ANTHROPIC | Research 与相关主题日期补检，核 Claude 2.1 原公告窗外 | 受阻 | 缺同期可定日研究目录 |
| SRC-GOOGLE-AI | Google Research 11 月 Blog 卡片，11-10/11-14 邻界；DeepMind 相关生成公告窗外 | 受阻 | DeepMind/Research Publications 缺同期可按公开事件切分的目录 |
| SRC-META-AI | FAIR Research 当前入口及模型、训练主题日期补检 | 受阻 | 缺同期可定日目录 |
| SRC-QWEN | Qwen Blog 与 Qwen 仓库 BJT 本窗 commits 请求 | 受阻 | 默认分支空数组；非整个发布档案 |
| SRC-DEEPSEEK | 官方 DeepSeek-Coder 仓库 BJT 本窗 commits 请求 | 受阻 | 默认分支空数组；非整个发布档案 |
| SRC-MOONSHOT | Kimi Platform Blog 当前壳及官方域长上下文补检 | 受阻 | 缺 2023 年可定日公告正文/目录 |
| SRC-TENCENT-HUNYUAN | 授权边界：延续暂停，未访问 | 受阻 | 暂停项不作覆盖结论；授权恢复后仅重开此行 |
| SRC-ZAI | 当前 Research、同期 ChatGLM3 分支和 PR；初筛一项纠错 | 受阻 | PR 日期明确；机构全目录未恢复 |
| SRC-BYTEDANCE-SEED | 2023 论文目录 API，12 条且无下一页；未见当窗目录时间 | 受阻 | 当前目录不能证明历史团队首发无遗漏 |
| SRC-BAIDU-ERNIE | 文心当前 Blog 和 ERNIE 默认分支 BJT 本窗 commits 请求 | 受阻 | 分支空数组；缺同期研究发布目录 |
| SRC-XIAOMI-MIMO | [小米 2025 中报 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)：2025-04 才推出首个开源推理 LLM MiMo | 不适用 | 不代表其他小米研究 |
| SRC-MINIMAX | 当前官方博客与日期主题补检 | 受阻 | 缺当窗可复查的早期 Abab 研究列表 |
| SRC-ARXIV | 同期日程及本窗存档的 cs New/Cross/Replace 栏，覆盖所列 12 分类的常规公告入口 | 已检查 | 仍为 11-10 批次，未见本窗例行新批次；不宣称异常事件或非 arXiv 无遗漏 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM3 PR #239](https://github.com/zai-org/ChatGLM3/pull/239) | 2023-11-11 | 默认支纠错对齐两阶段工具定义的一个渲染参数，涉及输入分布而非输出解析；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么) |

## 4. 证据与知识整合

### [ChatGLM3 PR #239](https://github.com/zai-org/ChatGLM3/pull/239)

原 PR 11-09 已可见；本日事件是 [a3d15f9](https://github.com/zai-org/ChatGLM3/commit/a3d15f9cca3bf0e0d0919c82d265e98c309360e3) 11-11 07:11:51Z 合入默认分支（以 PR API 的 `merged_at` 为准），不是权重、公用 API 或缺陷的首次公开。父提交与合并提交在 `format_conversation` 的差分只给工具定义的 `json.dumps` 增加四空格缩进；此前可取的 [模型 tokenizer e46a148](https://huggingface.co/zai-org/chatglm3-6b/blob/e46a14881eae613281abbd266ee918e93a56018f/tokenization_chatglm.py#L194) 确以该参数序列化 system 历史项的工具定义，再由 `build_single_message` 进 tokenizer。训练和推理使用结构等价对象仍可能有不同的渲染文本：对无副作用的中文天气工具定义，以该两种参数用标准库复算，反序列化对象相等，UTF-8 文本分别 52 和 80 字节；字节计数不是 token 计数。

修复的是这一个参数，不是两侧完整 prompt 或 token 序列的等价性；prefix、键顺序、角色前缀、上下文和 tokenizer 版本仍是输入契约。Loss mask、推理 tokenizer 和工具执行没有改动；实现差分不支持工具成功率、质量、时延、复现或安全收益。同一份 [Ch29「Demonstration 数据定义了什么」](../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么) 已明确把工具协议与 whitespace 引起的训练/部署分布偏差放入同一接口论点，故保留这个受限实现案例在报告，不另写 Books。

## 5. 缺口与下一步

- 本窗终态保留项：各机构的实际入口与未恢复的档案见 §2。当前目录、带边界的分支查询和辅助搜索只证明其可见切片。拿到本窗有日期的同期目录、发布正文或可信可定界的公开版本记录时，只重开对应来源行和受影响材料；混元等待解除暂停。不用于正面证据，不进入 Books，不支撑无遗漏断言。
- OpenAI DevDay 定点核验：原文 11-06，不入本窗。[窗内 11-11 09:15:34Z](https://web.archive.org/web/20231111091534id_/https://openai.com/blog/new-models-and-developer-products-announced-at-devday)与[窗后 11-11 17:16:14Z](https://web.archive.org/web/20231111171614id_/https://openai.com/blog/new-models-and-developer-products-announced-at-devday)解压后 SHA-256 一致，均仍写原升级计划；窗内 11-10 20:55:12Z 与 11-11 03:41:44Z 的正文也相同。现在页面的取消说明不能由这些快照定到本窗，不作候选。若得到夹定本窗的修订正文或带日期的官方更正事件，只重开该事件。

## 6. 复核

复核者：历史批次主对话（非本日作者；首批另由 11-17 至 11-21 作者校准）

结论：通过

对照[首批回执](../_sources/daily-20231112/CALIBRATION.md)重新检查本窗 UTC 换算、同期公告日程和完整原榜的末项及散列；不用 512 个窗外条目做待审队列。1/1 拟入选家族：复读 GitHub PR 的合并时钟、原差分、精确 tokenizer 的序列化与编码边界，复算相同对象的 52/80 字节例子，检查 Ch29 实际表达和本批无该书稿写入。高信号排除 DevDay 更正采用四份实播快照定点核验；复查代表性 Anthropic 首发、Google 月档日期夹界、OpenAI RSS 处置、从小米中报移除对现行 About 页的日期依赖。其余机构只证已列实际入口和停止位置，未恢复的同期目录维持 §5 外部保留，不认可全量覆盖。Python V3 单报告格式/一致性校验通过；未运行模型或复现训练。
