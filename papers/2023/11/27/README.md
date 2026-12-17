# Daily Research — 2023-11-27

**规范：** V3
**窗口：** 2023-11-26 ～ 2023-11-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T10:46:35+08:00

## 1. 结论

窗内复见 arXiv 旧 CS 榜，窗后切换下一批；结合同期时钟，没有观察到正常 CS New、Cross 或 Replacement 批次在本窗切换。可核原件中有 1 个候选家族完成受影响接口的深入审阅：UltraFastBERT 提案在旧配置存在时改变取值优先级，却不能保证只有顶层字段的配置可加载。仅报告，不改 Books。历史目录缺口不作为零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)完整解析 1,457 条；[API 变更记录](https://developers.openai.com/api/docs/changelog)11 月为 11-06、11-30。 | 已检查 | RSS 与更新账切片未见本窗，不推其它发布渠道。 |
| SRC-ANTHROPIC | 当前 Research、[官方 News](https://www.anthropic.com/news?subjects=alignment)的 11-21 与 12-06 近邻事件；Research 11-25～27 exact CDX 空。 | 受阻 | 缺本日历史 Research 实档。 |
| SRC-GOOGLE-AI | [11 月博客档](https://research.google/blog/2023/11/)读至 11-01，所见最晚 11-22；窗内 Publications 页壳与同 hash 部分数据可读；当前 DeepMind Blog 补检。 | 受阻 | 需带可核日级首发字段的同期 Publications/DeepMind 原件或具名作者正文；博客不补此缺。 |
| SRC-META-AI | [窗内 Research 页](https://web.archive.org/web/20231126113544id_/https://ai.meta.com/research/)读完六条精选出版物卡。 | 受阻 | 缺同期逐日论文列表；精选旧标题不证本日无发布。 |
| SRC-QWEN | 当前 Blog、Qwen 与 Qwen-Audio 默认支窗内筛选，及 [Qwen-Audio-Chat 履历](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main)。 | 受阻 | 这些切片无本日新增，旧 Audio Blog 路径 404，缺日级机构研究目录。 |
| SRC-DEEPSEEK | 当前 Transparency、DeepSeek-Coder 默认支与 PR #52 确版。 | 受阻 | PR 已筛除；现有站点没有完整日级历史 Research，不能用单仓替代。 |
| SRC-MOONSHOT | [博客](https://platform.kimi.com/blog)，官方域名日期/模型主题补检。 | 受阻 | 缺可定日窗内研究正文或制品。 |
| SRC-TENCENT-HUNYUAN | 按用户要求继续暂停，未访问。 | 受阻 | 需明确授权才可恢复；不换路径。 |
| SRC-ZAI | 当前[研究目录](https://www.zhipuai.cn/zh/research)，ChatGLM3 默认分支时段 GitHub 返回空。 | 受阻 | 缺可定本窗的同期研究目录；空数组只限默认支。 |
| SRC-BYTEDANCE-SEED | [2023 年技术论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)有计数，无实际实体。 | 受阻 | 需实体标题、公开日或原始论文，不记零。 |
| SRC-BAIDU-ERNIE | 千帆更新史传输未完整；PaddlePaddle/ERNIE 原仓默认支时段无条目。 | 受阻 | 需同期 ERNIE 技术目录/正文，产品更新不能替代。 |
| SRC-XIAOMI-MIMO | [项目首发](https://github.com/XiaomiMiMo/MiMo)为 2025-04，晚于目标日。 | 不适用 | 限这个研究来源。 |
| SRC-MINIMAX | [当前 Blog](https://www.minimax.io/blog)与官方域名日期/模型补检。 | 受阻 | 缺同期技术目录或有可核日期的作者制品。 |
| SRC-ARXIV | [发现记录](../_sources/daily-20231127/DISCOVERY.md#arxiv-发现)含 3 份窗内旧榜、1 份窗后阳性 CS 榜、同期日历与 DataCite 对照。 | 已检查 | 未观察到本窗常规 CS 批次；不声称其它渠道皆无首发。 |
| 表外：[UltraFastBERT](https://github.com/pbelcak/UltraFastBERT/pull/4) | 早期 FFF 工件线索定点回查；原 PR 日期、正文、diff 与 base/head 确版。 | 已检查 | 不推导其它工件修订或实际兼容性。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [UltraFastBERT：Fix num_labels from config](https://github.com/pbelcak/UltraFastBERT/pull/4) | 2023-11-26 | 两配置层冲突时改用加载器的顶层类别数，但未消除嵌套字段依赖；2 + 2 + 1 = 5 | 深入完成 | 仅报告：局部制品的配置优先级与兼容性反例 |

## 4. 证据与知识整合

### [UltraFastBERT：Fix num_labels from config](https://github.com/pbelcak/UltraFastBERT/pull/4)

当日公开的是修订提案，后续合并日期不回填。对照 PR 元数据指向的 [base](https://raw.githubusercontent.com/pbelcak/UltraFastBERT/4d72f3a0fd2a8b4dc8783deab26f611bbf4520bb/training/cramming/architectures/crammed_bert.py) 与 [head](https://raw.githubusercontent.com/pbelcak/UltraFastBERT/af61e7c77ad1648cd148a1c8d09b19e64327174f/training/cramming/architectures/crammed_bert.py)，逐行差分同 [PR diff](https://patch-diff.githubusercontent.com/raw/pbelcak/UltraFastBERT/pull/4.diff)：序列分类头与 SCRIPT 训练类从嵌套 `config.arch` 读取 `num_labels`，变为 `getattr(config, "num_labels", self.cfg.num_labels)`。序列分类据此构造输出维度并选择损失；SCRIPT 类仅核到取值变化，不据此声称改变其训练目标。两字段存在且冲突时，获取值的优先级变为顶层；若嵌套字段缺失，Python 会在调用 `getattr` 前先求默认参数，顶层已有值也不能避免访问旧字段。用标准库 `SimpleNamespace` 隔离复算调用求值顺序，未运行 OmegaConf、Transformers、模型训练或性能测试。

`PLATFORM-MODEL-REGISTRY` 的 [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md)已区分生产者资料与消费端目标 runtime/schema 的兼容证据；这个提案的两行问题只适合做绑定特定版本的反例，不写成通用迁移方案。

## 5. 缺口与下一步

- 本窗终态保留项：Anthropic、Google/DeepMind、Meta 各需要本窗研究原件或带公开日期的归档目录；Google Publications 的页壳/部分书目没有可核日级首发字段。仅从 [11-27 DISCOVERY 补查](../_sources/daily-20231127/DISCOVERY.md#追加发现)定点重开相应来源。
- 本窗终态保留项：Qwen、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 需要各自 11-26 可核技术正文或原始制品公布记录；Seed 需要具题名和日期的数据实体，百度缺同期 ERNIE 技术来源。混元等待明确恢复授权。以上不用于正面证据，不进入 Books，不支撑无遗漏断言。

## 6. 复核

复核者：历史批次主对话（非本日作者；原批由 11-02 至 11-06 作者先行校准）

结论：通过

复算窗内/窗后完整原榜的栏界和末项，确认分别为 332/60/175 与 418/101/284；修正首批回执若被解读为覆盖整个日窗的误读，不逐篇重读窗外榜。复核全部 1 个拟入选：PR 实播的 `createdTime`、`mergedTime` 与 base/head 身份，确版两处 diff 和区分两字段的三组标准库反例，确认未授真实 OmegaConf 行为或兼容性保证。对照 Ch59 的生产者/消费者证据约束，支持局部实现仅报告；本日无 Books 写入。复用[首批独立记录](../_sources/daily-20231127/CALIBRATION.md)的 DeepSeek 高信号排除与 Anthropic 日期排除，抽核 Meta 同期精选卡、Google Publications 部分响应、OpenAI RSS 的 BJT 停止位置；不扩大为未恢复机构的历史全集复核。Python V3 单报告格式/一致性校验通过。
