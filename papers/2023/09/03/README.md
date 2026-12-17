# Daily Research — 2023-09-03

**规范：** V3
**窗口：** 2023-09-02 ～ 2023-09-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:06:58+08:00

## 1. 结论

1 个入选家族，经标准审阅、兼容性定点核对和独立复核。第三方 `deep_training` 在北京 09-02 晚公开推送 `rellama` 的 RoPE 实现和旧配置兼容补丁；补丁只在 causal LM 入口填缺失字段，不改变已显式配置的分支。次日的主分支合并与 wheel 不计入本窗。同期 arXiv 无常规批次；三项提交日期线索不属于本窗。Books 纳入本次；Ch13 已覆盖通用设计约束，未改书。未恢复的历史目录按 §5 保留。

## 2. 来源覆盖

北京时间窗口为 UTC `[2023-09-01T16:00:00Z, 2023-09-02T16:00:00Z)`。查询参数、留痕与确版见[来源记录](../_sources/daily-20230903/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,459 条，日期换算北京时间；近邻公开条目为 08-31 及 09-06，本窗无条目；Research exact CDX 空。 | 已检查 | 仅作者发布档，不能排除站外首发。 |
| SRC-ANTHROPIC | [官方新闻档](https://www.anthropic.com/news?subjects=alignment)检查 08-23 Claude 2 on Bedrock 到 09-07 Claude Pro，新闻无本窗条目；Research/News exact CDX 当期未返回对象。 | 受阻 | 未取到覆盖本窗的当期 Research 列表，不能用产品新闻替代独立研究档。 |
| SRC-GOOGLE-AI | [Google Research 9 月博客](https://research.google/blog/2023/09/)至最早 09-06；[DeepMind 出版页](https://deepmind.google/research/publications/page/9/)跨 08-31 与 09-04，无 09-02 卡。 | 受阻 | 两个 Research 的历史 exact CDX 空；Google Research Publications 无日级切片。现代 Bard 更新入口不提供 2023 发布技术证据。 |
| SRC-META-AI | [出版目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)复取日期 08-24～09-21；紧邻为 08-30 与 09-03，未见本窗记录；另查 CodeLlama 7B/13B/34B 三个发行工件分支。 | 已检查 | 仅限作者出版目录和具名 HF 分支；不外推全机构、所有工件。 |
| SRC-QWEN | [主仓变更史](https://github.com/QwenLM/Qwen#news)，Qwen 与 Qwen-VL 的 GitHub 公开提交页及五个作者 HF 主分支日切片；最近 Git 提交在北京 09-01。 | 已检查 | 默认分支／具名工件切片，不是全组织推送日志；历史博客首页 exact CDX 空。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)为现行发布；旧根路径 exact CDX 空，具名 DeepSeek-LLM GitHub 提交页无本段条目。 | 受阻 | 早期站点技术发布或具名确版原件未恢复。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)为后年目录；早期 `kimi.moonshot.cn/` exact CDX 空，Kimi-K2 的 GitHub 默认分支近窗页空。 | 受阻 | 缺早期在窗技术原件；不把现代分支空当历史无发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问、不替换入口。 | 受阻 | 只凭用户授权恢复，不是技术缺件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页及[发布说明](https://docs.z.ai/release-notes/new-released)，ChatGLM 两 GitHub 提交页与三个作者工件分支本窗为空；Research exact CDX 空。 | 受阻 | 无同期历史研究目录；第三方 `deep_training` 不是智谱官方版本。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)未展示同期窗，exact CDX 无记录；定点核具名 Seed-OSS 公开提交页。 | 受阻 | 需同期语言、多模态或模型系统作者原件；不按现代资料倒推。 |
| SRC-BAIDU-ERNIE | [千帆 9 月功能档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)读至下一个月份，09-02 无条目；ERNIE GitHub 默认分支窗口空，文心 Blog 现为新版入口。 | 受阻 | 缺文心同期独立研究目录；千帆功能档不替代研究。 |
| SRC-XIAOMI-MIMO | [MiMo 现站](https://mimo.xiaomi.com/)及[小米披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)；MiMo 首代于 2025-04 推出。 | 不适用 | 仅指清单所列项目，不泛化所有小米研发。 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)/[中文技术档](https://www.minimaxi.com/blog)与 [Agent Blog](https://agent.minimax.io/docs/techblog)，两 Blog exact CDX 空；MiniMax-01 GitHub 提交页近窗无条目。 | 受阻 | 缺 2023-09-02 技术档；产品月份不能当日级机制证据。 |
| SRC-ARXIV | [同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[窗内 CS 榜头](https://web.archive.org/web/20230902143602/https://arxiv.org/list/cs/recent)、两个月前缀的 DOI 当窗切片与官方例外补查。 | 已检查 | 常规 New/Cross/Replace 当窗无批；无完整历史状态日志，不用 DOI 证明无未留档特例。 |
| 表外：[deep_training](https://github.com/ssbuild/deep_training) | 定点比对公开事件归档中同一 `dev` ref 的两次 push 与作者提交；区分窗外 PR 和 wheel。 | 已检查 | 只确认当日该开发分支的确切公开工件，不扫描其它工程发行。 |

未发现另需触发的会议、协议或清单按需来源，不扫每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [deep_training：rellama RoPE 配置与兼容修订](https://github.com/ssbuild/deep_training/commit/8c27649c13dc7b2377719b644909a7655da02245) | 2023-09-02 | 引入可选位置 scaling 后，在 causal LM 入口为缺失的两个配置属性恢复默认语义；两次 `dev` push 同一家族。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13 工程约束](../../../../books/part-02-model/13-position-encoding.md#工程约束)。 |

## 4. 证据与知识整合

### [deep_training：rellama RoPE 配置与兼容修订](https://github.com/ssbuild/deep_training/commit/8c27649c13dc7b2377719b644909a7655da02245)

**归属。** 主协调人已独立校准准入，接受一个家族、5 分；不等于最终复核。[公开事件小时归档](https://data.gharchive.org/2023-09-02-15.json.gz)的 `PushEvent` 绑定 BJT 23:21:03 的 `0b976632` 与 23:32:34 的 `8c27649c`，均为 `refs/heads/dev`；[PR #31](https://github.com/ssbuild/deep_training/pull/31)和 [0.2.1 wheel](https://pypi.org/pypi/deep-training/0.2.1/json)的时钟重新核过，均为北京 09-03。

**机制与对照。** 前序 `d4becb3c` 的 `LlamaAttention` 直接构造固定 RoPE，隐含基数 10000。首个[差分](https://github.com/ssbuild/deep_training/commit/0b976632384a2d511a264e5924404cbf1a1acad3.patch)改为直接读取配置属性：`rope_theta` 决定基数，`rope_scaling` 选固定、linear 或 dynamic；若对象确实缺字段，读取处可能报 `AttributeError`。随后[修订](https://github.com/ssbuild/deep_training/commit/8c27649c13dc7b2377719b644909a7655da02245.patch)在 `LlamaForCausalLM` 构造 `LlamaModel` 前原地补 `rope_theta=10000.0`、`rope_scaling=None`，只填缺失属性。收益是这两个字段不再挡住该入口、恢复固定 RoPE 分派；代价是构造时修改传入配置，且不提供其它入口或配置值的迁移验证。

**兼容性边界。** 从确版提取两个字段判断和 `_init_rope`，用替身记录 rotary 构造参数，9 个隔离用例通过：覆盖全缺／单缺、显式 linear/dynamic、显式 `None` 不重写、绕过 guard 时的缺字段，以及缺 factor／未知类型。直接构造 `LlamaModel` 或走分类构造器不会经过这一补丁；其它依赖字段、权重形状与 `state_dict` 兼容也未获验证。第一提交还改了 `inv_freq` 的持久化、三角表缓存的 dtype/重建路径及注意力投影；dynamic 扩窗能更新频率，但当前注意力路径把旧旋转 Key 原样拼接，两字段补丁没有为历史 Key 重建相位。因此不从固定模式分派推出数值等价、任意 checkpoint 可载入、跨扩窗 decode 一致、有效上下文或性能收益。没有运行完整模型或张量，未做服务 benchmark。[确版位置及排除复核](../_sources/daily-20230903/DISCOVERY.md#标准审阅和兼容核对)。

**Books：已有覆盖，无写入。** [Ch13 工程约束](../../../../books/part-02-model/13-position-encoding.md#工程约束)已要求 RoPE 配置与 checkpoint 相符、已有 KV 与位置变换及 position ids 一致；[从共同频谱到内容条件坐标](../../../../books/part-02-model/13-position-encoding.md#从共同频谱到内容条件坐标)明确绑定 checkpoint、缩放表与运行时选表，并要求切换时复核历史 Key 相位。这个补丁是该约束的工程实例，仅说明该入口如何回到自身旧默认值，不提供改变现有通用论点的反证或需要补写的机制。

## 5. 缺口与下一步

**本窗终态保留项**：不用于正面证据、Books 或无遗漏断言；满足以下条件时定点重开。

- arXiv：如有本窗非日程例外，接受本窗内有日期的官方发布通知、邮件头、New/Cross/Replace 历史快照或具名版本事件重开。窗内旧榜的一个采样不证明每一小时没有例外。
- 各机构独立研究目录缺件见 §2。恢复须提供覆盖本窗的同期官方目录，或有可核发布日期的具名研究正文。当前入口或分支无条目不替代缺件，缺件不用于候选、Books 或覆盖保证。

**窗外，不阻塞本窗**

- Bridge Diffusion v1、ModelScope-Agent v1、RenAIssance 在 09-06 New 栏；HF／README 或 arXiv 提交标签不改变公告归属。千帆 09-03、`deep_training` 的 09-03 合并／wheel 和 `llm` 0.9a0 仅作窗外日期反证，不读改对应报告。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

独立重取公开小时包，核对两个 `dev` 事件的时间、commit 和先后，复读确切补丁并核对安装包上传时间，区分公开代码推送与稳定版发布。核对 Ch13 中 checkpoint 配置和历史 Key 相位的约束；两字段补丁不证明端到端等价，Books 无新差额。抽核 OpenAI 两篇近邻原文以及 Bridge Diffusion、RenAIssance 的版本日期与 DOI 登记；DOI 只作旁证，未以登记时间替代 New 栏。各受阻来源只按 §2 所列入口和可验证边界验收，不把缺档当零命中。

机器检查：V3 格式和一致性校验通过，不替代独立语义复核。
