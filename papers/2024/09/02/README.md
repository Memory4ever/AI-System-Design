# Daily Research — 2024-09-02

**规范：** V3
**窗口：** 2024-09-01 ～ 2024-09-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T17:49:25+08:00

## 1. 结论

本窗无 arXiv 常规公告。核实两个家族的当日公开工件。CogVideoX 量化示例在开发分支调整默认 CPU 卸载路径。ViewCrafter 的单视角工件以目标位姿渲染的粗几何作为视频去噪条件。Books 整合 0 项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [08-26 Research](https://web.archive.org/web/20240826110517id_/https://openai.com/research/)与[09-04 News](https://web.archive.org/web/20240904070807id_/https://openai.com/news/)为同期精选。[API 更新日志](https://developers.openai.com/api/docs/changelog)的 08-29 Assistants 变更与 09-12 o1 条目夹窗。 | 已检查 | 仅覆盖官方精选与可见 API 段。 |
| SRC-ANTHROPIC | [09-05 原新闻回放](https://web.archive.org/web/20240905025012id_/https://www.anthropic.com/news)实见 08-27 Artifacts 之后的 09-03 Salesforce 与 09-04 Enterprise。[Research](https://www.anthropic.com/research)按技术主题补查。 | 已检查 | 新闻同期段未见当窗技术项。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/)的 08-21 Vizier、09-07 Causal Multibaker 相邻于本窗。[Google Research 2024 年筛](https://research.google/pubs/?category=2024)有 730 条、49 页，已读前 5 页卡片缺日级首公开字段。[Gemini API 日志](https://aistudio.google.com/docs/changelog)08-30 Flash schema 与 09-13 更新之间无当日条，[09-03 详解](https://developers.googleblog.com/en/mastering-controlled-generation-with-gemini-15-schema-adherence/)亦晚于本窗。 | 受阻 | Google Research 年份/刊会引文缺本日日级日期，无权替代正式发布。 |
| SRC-META-AI | 读[09-01 原 Research 快照](https://web.archive.org/web/20240901044154id_/https://ai.meta.com/research/)的精选条目。[AI at Meta Blog p10](https://ai.meta.com/blog/?page=10)08-29 Llama 下载统计与 09-18 Together 条目夹窗。 | 受阻 | [完整发表目录](https://ai.meta.com/research/publications/)返回内容不可用，精选之外缺当日档。 |
| SRC-QWEN | [官方目录 p6](https://qwenlm.github.io/page/6/)的 08-29 Qwen2-VL 到 09-19 Qwen2.5 连续段未见本日。作者技术正文和社区运行时间分开。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官方 API 更新](https://api-docs.deepseek.com/updates/)08-02 Context Caching 后到 09-05 V2.5；[V2](https://github.com/deepseek-ai/DeepSeek-V2)、[Coder V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2)默认分支 API 用当窗 UTC 边界各返回 0。 | 已检查 | 仓库查询限对应默认分支。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog)08-07 Cache 更新后至 09-02 志愿项目发布，[官方平台日志](https://platform.kimi.com/blog/posts/changelog)08-28 v1-auto 后至 09-30。根据项目定位同时查 [Mooncake](https://github.com/kvcache-ai/Mooncake)当窗默认分支，返回 0。 | 已检查 | 无。 |
| SRC-TENCENT-HUNYUAN | 沿用户全源停止，仅记状态。 | 受阻 | 仅用户明确恢复且官方入口可读时重开。 |
| SRC-ZAI | [Research p2](https://www.zhipuai.cn/zh/research?page=2)结束于 2025-12-07，[旧发布日志](https://docs.bigmodel.cn/cn/update/new-releases)最早 2025-04-14。查 [CogVideoX](https://github.com/zai-org/CogVideo/commits/main/)与 [GLM-4](https://github.com/zai-org/GLM-4/commits/main/)的历史提交。[公开事件原档](https://data.gharchive.org/2024-09-01-10.json.gz)确认两次当窗 CogVideoX 开发分支推送的精确 SHA，GLM-4 默认分支查询无条目。 | 受阻 | CogVideoX 具名动作已核。2024 官方研究目录缺本日原段。 |
| SRC-BYTEDANCE-SEED | [官方 2024 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)按 UI `x-tt-locale: US` 读取页标 0、20、40，实际 19+18+10，夹窗条目为 07-29 ByteCheckpoint 与 09-03 的域外研究。中英文技术 Blog 仅回传 10-11、12-12 后分页无条目。 | 受阻 | 论文 47 个可见条目、总数 52，历史 Blog 也有数组差额。 |
| SRC-BAIDU-ERNIE | [官方 ERNIE Blog](https://ernie.baidu.com/blog/zh/)仅见 7 个现代条目，官方 [Releases](https://github.com/PaddlePaddle/ERNIE/releases)无目标段；[08-31 千帆原公告](https://lipin.baidu.com/article/1887)明确早一天。 | 受阻 | 当窗 ERNIE 原始技术日期段不可用。 |
| SRC-XIAOMI-MIMO | [官方组织元数据](https://api.github.com/orgs/XiaomiMiMo)登记于 2025-04-19，原项目和技术报告均晚于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | 原 News [英文](https://www.minimax.io/api/news?page=9&locale=en)、[中文](https://www.minimax.cn/api/news?page=9&locale=zh)第 9 页终点分别为 2025-02-10、2024-10-23。[伙伴日](https://www.minimax.io/news/3-billion-interactions)正文日期为 08-31，定点查 09-02 活动纪要与 Video-01 接口。 | 受阻 | 未获得当日 MiniMax 技术历史目录，现 API 页含后到的图生视频，不能据页面标注重归当日。 |
| SRC-ARXIV | [2024 原日程、同期回放与半开登记对照](../_sources/daily-20240902/DISCOVERY.md#arxiv)。无当窗 New、Cross、Replacement 常规公告。 | 已检查 | 登记正控不覆盖独立作者渠道。 |
| 表外：[MiniMind](https://github.com/jingyaogong/minimind) | 比对精确 README 版本和 [GitHub v1 工件](https://github.com/jingyaogong/minimind/releases/tag/minimind-v1)，见[定点记录](../_sources/daily-20240902/DISCOVERY.md#定点发布工件)。 | 已检查 | C-Eval 示例与主观统计未给版本变更的同配置对照。 |
| 表外：[ViewCrafter 作者项目](https://drexubery.github.io/ViewCrafter/) | [固定作者 README](https://raw.githubusercontent.com/Drexubery/ViewCrafter/950bbbe54f6623a646527ff7411cec86ac59fadf/README.md)记录 09-01 的项目页、单视角代码与预训练权重公开。[当时代码](https://github.com/Drexubery/ViewCrafter/blob/950bbbe54f6623a646527ff7411cec86ac59fadf/viewcrafter.py)说明单视角执行路径，09-04 arXiv 原榜提供后到正文。 | 已检查 | 早版完整预印本未取得，稀疏视角、迭代视角和 3D-GS 的公开代码均不归本窗。 |
| 补检：[Graphcore 原月评](https://graphcore-research.github.io/2024-09-01-potm/) | 读 09-01 文章的三项原论文说明，追首次角色。 | 已检查 | 月评没有重新公开所引研究。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVideoX 量化示例调整 CPU offload](https://github.com/zai-org/CogVideo/commit/24ea0e9417a11f45242f33ecab5e7d47cce66d14) | 2024-09-01 | 公开开发分支的新示例只执行模型级卸载，改变默认调用路径。1 + 1 + 1 = 3 | 已关闭 | 仅报告 |
| [ViewCrafter 单视角工件](https://raw.githubusercontent.com/Drexubery/ViewCrafter/950bbbe54f6623a646527ff7411cec86ac59fadf/README.md) | 2024-09-01 | 视频扩散的相机控制从给位姿参数扩展为给按目标位姿渲染的场景粗几何，去噪同时获得相机与可见结构信息。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#修复与几何控制会重新定义历史接口的输入) |

## 4. 证据与知识整合

### [CogVideoX 量化示例调整 CPU offload](https://github.com/zai-org/CogVideo/commit/24ea0e9417a11f45242f33ecab5e7d47cce66d14)

[原公共事件记录](../_sources/daily-20240902/DISCOVERY.md#定点发布工件)显示该 SHA 在 09-01T10:29:01Z 推送到 `CogVideoX_dev`，北京时间 09-01 18:29:01。[固定 patch](https://github.com/zai-org/CogVideo/commit/24ea0e9417a11f45242f33ecab5e7d47cce66d14.patch)移除 `enable_sequential_cpu_offload()` 的实调用，保留 `enable_model_cpu_offload()` 与 VAE slicing、tiling。注释提到 FP8、INT8，代码没有按精度自动选路，FP8 的 model offload 注释和实际调用也不一致。[同期 Diffusers 文档](https://huggingface.co/docs/diffusers/v0.30.2/en/optimization/memory#model-offloading)说明两个接口对应不同搬运粒度。本次只采用该版本的执行路径变化，具体兼容性、显存、帧质量和耗时缺逐配置验证。次日并入 main 无新增差分，只保留渠道沿革。

### [ViewCrafter 单视角工件](https://raw.githubusercontent.com/Drexubery/ViewCrafter/950bbbe54f6623a646527ff7411cec86ac59fadf/README.md)

作者同期 README 标记 09-01 公开单视角推理与两种长度的预训练模型，另外三种代码路径仍列待发布。固定 [`viewcrafter.py`](https://github.com/Drexubery/ViewCrafter/blob/950bbbe54f6623a646527ff7411cec86ac59fadf/viewcrafter.py#L75-L98)将粗点云沿目标相机序列渲染为条件帧，再用图像条件视频扩散补足视差与孔洞。点云给出投影对齐，生成结果的未见内容没有新增的实测观测。

作为后到证据，[arXiv v1 §III-C、§IV-D 及表 III](https://arxiv.org/html/2409.02048v1#S4.SS4)给出同 320×512 架构及训练策略下只替换 Plücker 与点云渲染条件的对照，在作者设置下分别改善图像匹配和相机位姿指标。该表只证明同族作者的后续对照，不追写成 09-01 的发布实验。大视角、深度估计错误、先验造细节、端到端计算和真实几何需分测。规模、有效位姿范围及完整耗时仍按原测试配置理解。

`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#修复与几何控制会重新定义历史接口的输入)已解释几何投影和生成补全的分工，要求新视角实几何、输出外观和费用独立验证。这个单视角工件是可核实例，已有覆盖。

- **代表性排除。** MiniMind 把训练轮次和分词器同时更新，未用同预算对照分离两者贡献。Graphcore 月评的图表及结论回溯到既有论文。Qwen2-VL 社区运行记录和其他作者稿的日期不产生一方新模型公开。细节见[定点来源](../_sources/daily-20240902/DISCOVERY.md#定点发布工件)。

## 5. 缺口与下一步

以下为本窗终态保留项。它们不支持正面证据、Books、无遗漏断言或性能与安全结论。

- Google Research、Meta、智谱、ERNIE 缺可确认 09-01 首公开日的官方目录段。Seed 2024 论文有 5 条计数差，博客分页亦不返回与总数相符的正文。MiniMax 现中英文新闻目录止于目标日之后，旧站回放只保留外壳，09-02 活动纪要晚于本窗。当前材料不支撑各源的完整日级覆盖。取得可核的同一身份、有日期的官方文章、对应时期可解析的官方目录或正式发布记录后，才定点重开相应源。
- 混元全源及同身份材料保留用户的停止条件，只有用户恢复且原入口可读后才定点重开。

窗外线索：[Nanhu-vdot](https://arxiv.org/abs/2409.00661v1)于 09-01 提交，[同期 arXiv 原榜](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item313)确认在北京时间 09-04 批次，归该日窗口。

## 6. 复核

复核者：`/root/weekly_org`（非作者），`/root/weekly_projects` 参与首批准入校准。

结论：通过

核对 14 个登记日源、两期 arXiv 原榜及 0 / 681 DOI 对照。复核区分了 CogVideoX 作者时间、开发分支公开与主干合入三个事件。第一次所见事件查询没有 SHA，复核暂时撤出候选。随后从原始 GitHub 事件流确认精确 `public:true`、时间、ref、head 和 commit SHA，非作者重新读回后恢复 3 分、仅报告。抽核同日另一提交、MiniMind、Graphcore、Nanhu-vdot 四个分层样本。Books 整合为 0，未展开窗外完整榜或用户暂停源。

ViewCrafter 同日工件为后补发现，只重开该家族。`/root/weekly_projects` 独立核对 09-01 固定作者版本、单视角公开范围、后到原文 §III-C、§IV-D 表 III 与 Ch24 对应论点，确认标准完成、已有覆盖。两候选均已处置。V3、Markdown 内链及两侧 `git diff --check` 通过，本窗无剩余可执行事项。
