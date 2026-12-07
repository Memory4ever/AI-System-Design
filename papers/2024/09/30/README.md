# Daily Research — 2024-09-30

**规范：** V3
**窗口：** 2024-09-29 ～ 2024-09-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:01:20+08:00

## 1. 结论

智谱在 9 月 29 日公开 CogView3 两级接力扩散的 SAT 工件，以及采用单一 DiT 主干的 CogView3-Plus。Plus 的工程价值是把联合读域、共享计算权重和按模态调制分开。文字与图像各自调制，拼接后共用 Attention 投影和 MLP，最终只输出图像去噪值。这一权重选择与联合序列的计算成本分开核算，已写入 Ch24。

本窗 arXiv 无普通公告批次。发现两个候选家族，均完成深入审阅。CogVideoX 的本日成果是两份 PR 所暴露的具体兼容性问题，其中 BF16 分支提案未合入，演示路径修改的合并在后窗。未运行模型或训练。历史研究目录的材料限制见 §5，整日报仍待非作者验收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml) 1434 项中 09-26 至 10-01 段、[9 月 API 记录](https://developers.openai.com/api/docs/changelog) 和 SDK `v1.50.2` 的 [官方时间](https://github.com/openai/openai-python/releases/tag/v1.50.2)。 | 受阻 | 上述已核发布均在窗外。保留当期 Research 目录缺口。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[09-23 当期 News](https://web.archive.org/web/20240923001116id_/https://www.anthropic.com/news)、[09-29 18:55:14Z 原页](https://web.archive.org/web/20240929185514id_/https://www.anthropic.com/news) 及 [API 日志](https://platform.claude.com/docs/en/release-notes/overview)。两份 News 实见最新为 09-19 Contextual Retrieval。 | 受阻 | 新闻旧快照从两侧夹住本窗，当前研究入口未恢复当期研究目录。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/) 09-26→10-09、[博客第 9 页](https://deepmind.google/blog/page/9/) 九月条目，[Google Research 2024](https://research.google/pubs/?category=2024) 与 [Research Blog](https://research.google/blog/?category=2024)，以及 [Vertex 09-25→09-30](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | DeepMind 可定日期的邻项和 Vertex 窗内无技术候选。年度 Research 过滤没有逐日目录，不推论完全阴性。明确要求验证的旧 OpenReview 身份仍封存。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[官方新闻第 10 页](https://ai.meta.com/blog/?page=10) 09-24→09-30，九月 [工程目录](https://engineering.fb.com/2024/09/) 和 [Llama 模型仓提交](https://api.github.com/repos/meta-llama/llama-models/commits?since=2024-09-28T16:00:00Z&until=2024-09-29T15:59:59Z)。 | 受阻 | 09-30 Digital Twin Catalog 属后窗。该仓当窗返回空结果。FAIR Publications 历史查询未返回本窗目录。 |
| SRC-QWEN | [Qwen 博客第 6 页](https://qwenlm.github.io/page/6/)，[Qwen2.5](https://github.com/QwenLM/Qwen2.5)、[Qwen2-VL 原文](https://qwenlm.github.io/blog/qwen2-vl/)，历史仓更名后的 [Qwen3-VL 窗内提交](https://api.github.com/repos/QwenLM/Qwen3-VL/commits?since=2024-09-28T16:00:00Z&until=2024-09-29T15:59:59Z&per_page=60) 和 [72B AWQ 工件](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)。 | 已检查 | 当窗两个仓 API 均无结果。AWQ 的 TP padding 与权重修订已见前窗。 |
| SRC-DEEPSEEK | [官方 Research 入口](https://www.deepseek.com/)、[API 历史](https://api-docs.deepseek.com/updates/) 09-05→12-10，[V2.5 工件历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main) 及 [V2 当窗 commits](https://api.github.com/repos/deepseek-ai/DeepSeek-V2/commits?since=2024-09-28T16:00:00Z&until=2024-09-29T15:59:59Z&per_page=70)。 | 已检查 | 所核 API、工件与代码历史无独立窗内变动。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)、[Changelog](https://platform.kimi.com/blog/posts/changelog) 08-28→09-30 及 [组织仓](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 09-30 的联网搜索、文件管理入口保留后窗角色。已查记录限于对外日志与组织仓。 |
| SRC-TENCENT-HUNYUAN | 依用户的全源及同身份停止约定。 | 受阻 | 需用户明确恢复并确认原入口可用后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首屏和请求第 2 页、[现行 Release](https://docs.z.ai/release-notes/new-released)，核 [CogView3 当日原页](https://web.archive.org/web/20240929091716id_/https://github.com/THUDM/CogView3)、SAT 实现与两个 CogVideoX PR，GLM-4 窗内提交为空。 | 受阻 | CogView3 与两个 CogVideoX PR 的日期及原件已核。旧 Research 本日目录未恢复，最邻快照为 2026-06-28。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[组织仓](https://github.com/ByteDance-Seed) 与 2024 按研究/博客分页。论文页 `0/20/40/60` 为 `19/18/10/0`，博客为 `2/0/0/0`。 | 受阻 | 论文按 2024-10-03→10-02→05-02 核过与本窗相邻区间。接口仍报论文 52、博客 31，实际只有 47 和 2 条可读，未得差额。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 工件](https://github.com/PaddlePaddle/ERNIE/releases)、[当窗仓 commits](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2024-09-28T16:00:00Z&until=2024-09-29T15:59:59Z&per_page=50) 与 [千帆历史版本](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)。 | 受阻 | 窗内仓查询为空，现行博客最近存档 2025-06-30。缺少具日当期技术目录。 |
| SRC-XIAOMI-MIMO | [MiMo 官方站](https://mimo.xiaomi.com/)、[组织仓](https://github.com/XiaomiMiMo) 和 [初始报告 v1](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 已核该项目首条研究证据是 2025 年。 |
| SRC-MINIMAX | [双语产品/技术目录](https://www.minimax.io/blog)与[中文站](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[组织仓](https://github.com/MiniMax-AI)。双语 news 分页 8/9/10 均为 `6/5/0`。 | 受阻 | 英文止于 2025-02，中文止于 2024-10-23。Video-01 两条具名旧文不证明本窗技术发布。旧新闻最邻可见快照为 2025-05-14。 |
| SRC-ARXIV | [窗内原榜](https://web.archive.org/web/20240928235008id_/https://arxiv.org/list/cs/new)退回同一 Friday 27 September 页面。起点前、窗内及次一正式批前的原榜字节相同；CDX 106 条窗内快照同一摘要。目标窗 DataCite 注册为 0，次窗同参数为 834。 | 已检查 | 旧榜共 810 项，只作周末日期验证。普通新批、跨投或修订未建复审队列。 |
| 表外：[DiffiT / NVIDIA Research](https://research.nvidia.com/publication/2024-09_diffit-diffusion-vision-transformers-image-generation) | 检查实际 09-29 本窗目录条目与 [2023 原稿](https://arxiv.org/html/2312.02139v1)、会刊和作者权重史。 | 已检查 | 当期页面复述旧设计和原评测，没有本日新 checkpoint。 |
| 表外：[ViDoRe / Hugging Face](https://huggingface.co/vidore/colqwen2-v0.1) | 只核 ColQwen2 v0.1 当时工件上传及相邻 README 更新。 | 已检查 | 两个早期原件日期均落北京时间 09-27，定点交旧日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogView3-Plus SAT 发布](https://web.archive.org/web/20240929091716id_/https://github.com/THUDM/CogView3) | 2024-09-29 | 对照两阶段接力路径，单一 DiT 可分别选择图文调制、公共权重和联合读域。2 + 2 + 2 = 6 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 多通道](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#多通道统一后条件角色与输出角色仍需声明) |
| [CogVideoX 精度与演示兼容提案](https://github.com/zai-org/CogVideo/pull/380) | 2024-09-29 | 既有家族的 BF16 分支纠错提案与另一演示路径改动。重要修订，不重复评分 | 深入完成 | 仅报告：独立提案及具体 checkpoint 入口边界，运行与官方合入另验 |

## 4. 证据与知识整合

### [CogView3-Plus SAT 发布](https://web.archive.org/web/20240929091716id_/https://github.com/THUDM/CogView3)

GitHub [UTC07 原始事件](https://data.gharchive.org/2024-09-29-7.json.gz)记录仓 861571397 在 07:22:30Z 转公开。09:17:16Z 原站回放的 `currentOid` 为 `02658aae44d48cf2433d7aec11cea1647d92e763`，具体链接包含 [SAT 下载与运行说明](https://github.com/zai-org/CogView4/blob/02658aae44d48cf2433d7aec11cea1647d92e763/sat/README.md)。旧 CogView3 的低清采样→添加噪声→高分辨率 relay 和渐进蒸馏已有 [2403.05121v1 §§3–4](https://arxiv.org/html/2403.05121v1)，当日 SAT 文件对其是工件角色。Plus 切换至 DiT 配置，`relay_model: False`，使用冻结 T5、16 通道 VAE 和 224 文本位置，以及其指定的 ZeroSNR 参数。配置和高分辨率运行的实际适配分开核验。

精确 [SAT 类](https://github.com/zai-org/CogView4/blob/02658aae44d48cf2433d7aec11cea1647d92e763/sat/sgm/modules/diffusionmodules/dit.py)把文字与图像 patch 拼成 token 序列。`AdalnAttentionMixin.layer_forward` 给两类位置不同的 shift/scale/gate，重新拼接后走同一层 Attention 和 MLP，最终层仅将图像位置还原输出。联合 Attention 的计算仍取决于 token 数、mask 与实际 kernel。README 的单 A100、batch 4、各自精度/分辨率显存数缺少同质量同预算对照，且同一表的面积上限与 2048×2048 项冲突。只采纳实现上权重与调制分责，不把显存、速度或质量作为跨模型结论。Ch24 补的是这条设计约束，后续 Diffusers 的 10 月适配另有工件角色。

### [CogVideoX 精度与演示兼容提案](https://github.com/zai-org/CogVideo/pull/380)

[PR #380 的 09-29 开启补丁](https://github.com/zai-org/CogVideo/pull/380.patch) `096fd2eab312aa0a81522622bd8803d69afa5d5f` 只改 `finetune/train_cogvideox_lora.py` 的 DeepSpeed BF16 enabled 分支，将原取 `torch.float16` 改为 `torch.bfloat16`。此局部 dtype 被 text encoder、transformer、VAE 的 `.to` 及输入/校验加载消费，因此是精度接口纠错。公开 PR 未合入，不确认当日主支已修、全部优化器精度兑现或真实训练完成。

同日 [PR #379](https://github.com/zai-org/CogVideo/pull/379) 的原公开补丁 `df3da996d3fcca547997026c226ea0978f39e7f6` 将本地路径换到公开 `THUDM/CogVideoX-5b`，并把旧 I2V 的独立 transformer path 一同替换。原 [I2V](https://huggingface.co/THUDM/CogVideoX-5b-I2V/raw/c5c783ca1606069b9996dc56f207cc2e681691ed/transformer/config.json) / [T2V](https://huggingface.co/THUDM/CogVideoX-5b/raw/8d6ea3f817438460b25595a120f109b88d5fdfad/transformer/config.json) 配置分别为 32 / 16 输入通道，公开仓库名的可解析性和 I2V 模型兼容性须分开判断。这里只确认静态错配风险。原 PR 10-01T04:24:39Z 才合入，合入和后继变更交对应日核，未以创建时的改动证明生产修复。

## 5. 缺口与下一步

[本日原始来源记录](../_sources/daily-20240930/SOURCE_EVIDENCE.md)留下两个事件的身份、查询、原件与范围停点。

**本窗终态保留项。** OpenAI Research、Anthropic Research、Google Research、Meta/FAIR、智谱旧 Research、Seed 的条目差额、ERNIE 和 MiniMax 的当期技术目录未完整恢复。仅在具体具日官方清单、同身份具日原站正文或直接原工件能补上各自 §2 的缺口时定点重开。混元及同身份按用户停止状态，已确认验证阻断的旧 OpenReview 身份仍封存。以上不用于正面证据、Books 或无遗漏断言。

**跨日。** [Liquid AI 首批 LFM](https://www.liquid.ai/blog/liquid-foundation-models-our-first-series-of-generative-ai-models)、Meta Digital Twin Catalog、Kimi 联网搜索和 Vertex prompt templates 对外目录落 09-30，按实际正式日期各自核对。CogVideoX #379 的 main merge 落 10-01，若无新的实现差额，保留工件记录即可。ColQwen2 官方早期上传和 README 属北京时间 09-27，不作为 09-29 发布。

## 6. 复核

复核者：/root（非作者）

结论：通过

独立核原榜跨窗相同字节、下一轮更换、DataCite 0/0/834；检查 CogView3-Plus 的公开仓事件和同日实际 02658aae 工件，区分早期 CogView3 relay、当日 SAT 和后续移植。重读 02658aae 中分开调制和残差门控、共享套件的实际代码。对 CogVideoX 两个 PR 核原 head/parent 和配置，#380 的 BF16 修正是公开但未合的提案，#379 的 I2V/T2V 输入通道风险属静态旧版，不用后续 merge 替它证明。重核 DiffiT、ColQwen2 早稿与实际工程发布日期，抽查 OpenAI、Anthropic、Google、Seed、Kimi 的同窗边界和覆盖限制。

Ch24 指定位置已实际写入一段，前后文保留，写前 SHA256 `b63c06696e8ae3940707887289aaf61e07a57fae819e9c347251699b6406f96e`，该次写后 `6ec3844a45d7b2671c94ef09abe6f3a10ac3aca8688c62454f177b29895e2b38`，原 index `253632229bdf4856c88ab1f7a4a1d5e14f3795c6` 未变。V3、相对链接和 Git 空白检查通过。
