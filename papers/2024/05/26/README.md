# Daily Research — 2024-05-26

**规范：** V3
**窗口：** 2024-05-25 ～ 2024-05-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:29:15+08:00

## 1. 结论

- CogVLM2 的微调示例改适配的投影层，也改默认输入输出上限和多 rank 损失统计。旧 Eval 日志复用了训练损失，新代码从生成结果读取的损失缺监督数据与返回约定。没有共同口径可直接比较两版评估。
- 北京时间周六的 arXiv 同期回放仍是 Friday May 24 三栏目，1671 个身份与前一日正控一致。目标日 DOI 与 OAI 均没有新增记录，普通公告零批次。公开源码和安装包另有各自的版本时钟。
- 全窗 1 个家族已深入审阅，属重要修订，不重复评分。无需写入 Books，待整日非作者验收，保留项见 §5。

## 2. 来源覆盖

[原始来源及定点证据](../_sources/daily-20240526/SOURCE_EVIDENCE.md)保留实得回放和版本角色。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog)及 [SDK 1.30.3](https://github.com/openai/openai-python/releases/tag/v1.30.3)与[精确差分](https://github.com/openai/openai-python/compare/v1.30.2...v1.30.3.patch)。 | 已检查 | 首包在当日，变更限 CI、类型及发布，无独立客户端运行变化。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)和 [SDK 文件](https://pypi.org/pypi/anthropic/json)，看 05-24 到 05-26 的原目录索引。 | 已检查 | 可核官方范围未发现本窗技术工件，Research 邻近日为 05-24，不外推其他不可见条目。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/)／[p5](https://deepmind.google/research/publications/page/5/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[五月博客](https://research.google/blog/2024/05/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)及 [Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 相邻具名 API 及可读发布部分可核，未恢复本窗历史日级目录。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[05-25 工程目录](https://engineering.fb.com/2024/05/25/)和 Llama3/Cookbook Git 截窗。 | 受阻 | 两仓可见提交切片为空；邻近 Research 回放是上一日，目标目录未恢复。 |
| SRC-QWEN | [旧博客 p7](https://qwenlm.github.io/page/7/) 05-11 至 06-06、[Qwen1.5](https://github.com/QwenLM/Qwen1.5)迁移后的默认仓截窗。 | 已检查 | 目录相邻条目可查，默认仓日期切片空，不涉及无法回看的旧分支。 |
| SRC-DEEPSEEK | [API](https://api-docs.deepseek.com/updates/)、[V2 具名 Git](https://github.com/deepseek-ai/DeepSeek-V2/commit/7cafc417b68b1294c5e517840bc2b0c7d4dc8444)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder)按 UTC 筛，核主支公推。 | 已检查 | V2 PDF 的已证公推为 05-24T15:29:35Z，早于本窗；同一 PDF 更新不重复记后到 arXiv。 |
| SRC-MOONSHOT | [Kimi 更新](https://platform.kimi.com/blog/posts/changelog) 04-30 到 05-29、[组织](https://github.com/MoonshotAI)、Cookbook 日期切片、旧站 CDX 与临近记录。 | 受阻 | 现代日志与关联仓均未增加本窗候选；旧站当日可读目录缺失。 |
| SRC-TENCENT-HUNYUAN | 按用户要求保持整组及已识别同身份停止。 | 受阻 | 用户恢复准确来源权限或提供允许处理的原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[发行日志](https://docs.z.ai/release-notes/new-released)、ChatGLM3/CogVLM/CogVLM2 窗内截片与公共事件档。 | 受阻 | eaddf2e2 从当日 public main 证实，71bdbe5c 仅证对象、未证同日公开。Research 目标历史全目录缺失。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)、原 2024 API type 1/2 的 token 0/20/40 及[火山发行](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 已至实际末页，论文实见 47/52，Blog 实见 2/31。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆五月记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[ERNIE](https://github.com/PaddlePaddle/ERNIE)和 SDK 文件时钟。 | 受阻 | 可见 API 版本、主支及 SDK 无新需纳入的差分；目标博客日目录缺失。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)及[首代论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 目标自然日时项目尚未公开建立。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent](https://agent.minimax.io/docs/techblog)、[官方组织](https://github.com/MiniMax-AI)及双语 News API p8–10。 | 受阻 | 两语 p8–10 均 6/5/0，p9 无续，最早可回溯条目晚于窗口，旧域 CDX 无同期记录。 |
| SRC-ARXIV | [当期日程](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)、[同期早回放](https://web.archive.org/web/20240524195047id_/https://arxiv.org/list/cs/new)、[晚回放](https://web.archive.org/web/20240524235548id_/https://arxiv.org/list/cs/new)、原注册与 OAI 正负控。 | 已检查 | 同一 Friday 榜 955 New/126 Cross/590 Replacement，1671 唯一；前后位置不变。目标普通公告没有新批次。 |
| 表外：[GitHub](https://www.gharchive.org/) | 核 05-24 15–16Z、05-25 13–17Z 七个具名小时档，和精确 ref/SHA 比对。 | 已检查 | CogVLM2 同日 main 与 DeepSeek 窗外公推实证；另一 CogVLM2 具名对象的公开时点仍未证。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVLM2 微调示例的参数、评估与显存口径](https://github.com/zai-org/CogVLM2/commit/eaddf2e2a584b40db3e614e66fca128bb6126a56.patch) | 2024-05-25 | 改默认适配投影、长度和损失聚合，同时改变评估读取，需按训练及执行契约独立验证。重要修订，不重复评分 | 深入完成 | 仅报告 · 示范路径和观测条件 |

## 4. 证据与知识整合

### [CogVLM2 微调示例的参数、评估与显存口径](https://github.com/zai-org/CogVLM2/commit/eaddf2e2a584b40db3e614e66fca128bb6126a56.patch)

精确 main PushEvent 38687945741 于 UTC 05-24T16:01:10Z，父 a0e7b079… 至 eaddf2e2…，见[实际公开事件](../_sources/daily-20240526/SOURCE_EVIDENCE.md#日窗内的公开工程工件)。微调脚本把 LoRA 默认目标从 lm_head 切到视觉专家 Q/K/V 投影，输入和输出上限各从 1024 改为 512。README 将 8 卡 A100 80G 与 ZeRO-2 条件绑定，配置同时改变梯度连续性和 collective 桶大小。不是相同长度、冻结策略和拓扑下的对照。补丁也不能证明配置中的 CPU offload 生效。

旧 Eval 日志此前复用了训练 epoch loss。新代码从不同 rank 收集各自累积的总损失然后取平均，缺步数或有效样本分母；评估时先移去 labels，再从 generate 的结果取 loss，随后又把返回值按 token tensor 填充和切割。只有单验实际返回类型及统计分母才可使用相应衡量。时间、显存输出与训练正确性须分开。Ch30 的 target modules 小节已要求固定适配对象对照。Ch41 的 batch/有效 token 分母和分布式观测已覆盖通用机制，本日只保实际示例失效证据。没有运行训练或推理。

## 5. 缺口与下一步

**本窗终态保留项。** 以下各项不用于正面证据、Books 或无遗漏断言，只在取得相应原件时定点重开。

- 腾讯混元整组和已识别同身份继续停止。用户恢复对应授权或提供允许处理的准确原件后定点重开。
- Google Research／DeepMind、Meta FAIR、Moonshot、智谱、百度 Blog、MiniMax 缺失本日可读的历史整日目录。需要能链接到具名原文的同期官方导航，或实际有日期边界的相关作者正文。Seed 的实返与声明总量另缺 5 个论文和 29 个 Blog 对象。
- CogVLM2 [71bdbe5c](https://github.com/zai-org/CogVLM2/commit/71bdbe5c39d38beb0151cb106b3966a2a8e012f6.patch)把单卡例子改回公开权重 ID、给多卡另排内存预算，却在多卡文本处理路径引入空字符串分隔符。只证差分和 Git 对象时钟，公开档已查目标小时和两侧，无匹配事件。收到确切公推、公 PR 或同日公开的固定 repo 回放后只处理这一身份。
- 窗外明确交接：DeepSeek V2 PDF 主支 05-24T15:29:35Z、CogVLM2 INT4 前次发布和 ChatGLM3 #1235 都在前一日。归原始角色处理，不占本窗数量。

## 6. 复核

复核者：/root（非本报告作者）

结论：通过

核对 14 个每日源、窗内计算机原榜的旧批次、stat.ML 同期正控、DataCite/OAI 当窗实际无新和后续日期。独立读取唯一 CogVLM2 候选的公开主支事件、精确改动与同一代码中训练损失分母和评估读口的不一致，保作者显存报告的证据角色。抽核 OpenAI 包、DeepSeek 日期和未证的 Cog CLI 保留。Books 无改动。V3、本地链接与 Git 空白检查通过。
