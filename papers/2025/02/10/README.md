# Daily Research — 2025-02-10

**规范：** V3
**窗口：** 2025-02-09 ～ 2025-02-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:27:04+08:00

## 1. 结论

确认窗内有一项值得保留的变更：MiniMind2 把已计算却未进入训练目标的 MoE 路由均衡损失，接到模型输出和预训练、全量 SFT 的反传目标。结论只针对公开代码的训练数据流；当天上传的 104M 权重是 Dense，不能证明 MoE 的质量、均衡或速度收益。入选并完成证据审阅 1 个家族，Ch21 对该原理已有覆盖，无 Books 改动。

本窗没有常规 arXiv 公告批次，但这不等于没有其它原始发布。对两条标为周日的论文线索分别核对了提交记录、公告范围与作者版本；落窗的是已有配套代码或页面更新，不是论文 v1 公告。暂停与未能恢复的来源切片单列。

## 2. 来源覆盖

具名原始材料、查询停止点与代表性排除见[来源记录](../_sources/daily-20250210/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)查模型、训练、Agent，定点查 [Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes) o3-mini 至 GPT-4.5 段及 [Deep Research 正文](https://openai.com/index/introducing-deep-research/)的 02-05 附记；[Paris Summit 官方说明](https://openai.com/global-affairs/openai-at-the-paris-ai-action-summit/)署 02-07，为活动说明 | 已检查 | 仅覆盖上述公开切片；未找到本窗模型或机制新增 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)定点查模型、Agent 及防护，[Claude API 变更档](https://platform.claude.com/docs/en/release-notes/overview#january-31-2025) Jan 31–Feb 10 相邻项为 Java SDK beta 和新增组织 ID 响应头 | 已检查 | 未将无时区的 02-10 目录标签搬入本窗；研究目录非逐日快照 |
| SRC-GOOGLE-AI | [DeepMind 新闻第 8 页](https://deepmind.google/blog/page/8/)与 [Google Research Publications](https://research.google/pubs/)只查模型、训练、推理、多模态；回 [Gemini 2.0 官方变更](https://developers.googleblog.com/en/gemini-2-family-expands/)及[前沿安全框架](https://deepmind.google/blog/updating-the-frontier-safety-framework/)的邻期原文，后者只核治理事实 | 已检查 | 目录非完整日档；用户暂停的单一家族未访问或取镜像 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)按 FAIR、Llama、机器人协作定点；[FAIR 研究制品与 PARTNR 发布](https://ai.meta.com/blog/machine-intelligence-research-new-models/)署 02-07，未定位 02-09 有可核验的进一步发布 | 已检查 | 现站不提供完整历史逐日切片 |
| SRC-QWEN | [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)与 [Qwen2.5-Max](https://qwenlm.github.io/blog/qwen2.5-max/)核到 1 月下旬；比对 [Model Studio](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models)近邻记录与 [Qwen2.5-VL 历史页](https://github.com/QwenLM/Qwen2.5-VL/commits/?since=2025-02-08&until=2025-02-10)，近邻 README 更新属北京 02-10 | 已检查 | 型号日期后缀不是独立发布；只核具名公开切片 |
| SRC-DEEPSEEK | [官方变更档](https://api-docs.deepseek.com/updates/)限定 R1 至下一次 V3 模型段；[R1](https://github.com/deepseek-ai/DeepSeek-R1/commits/?since=2025-02-08&until=2025-02-10)及 [Janus](https://github.com/deepseek-ai/Janus/commits/?since=2025-02-08&until=2025-02-10)目标日期页，R1 近邻 README/issue 管理更新在 02-08，未定位本窗技术更新 | 已检查 | 托管商部署旧版本不算 DeepSeek 模型首次发布 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)的 Kimi Latest（02-17）至前一条（2024-09-02）与 [Kimi-k1.5 限定历史](https://github.com/MoonshotAI/Kimi-k1.5/commits/?since=2025-02-08&until=2025-02-10)一页，未定位本窗事件 | 已检查 | 只覆盖上述档案与默认分支 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及关联材料，未打开、重试或寻找镜像 | 受阻 | 不代表该来源无事件，见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)可见目录最早止于 2025-12-09；补 [发布说明](https://docs.z.ai/release-notes/new-released)、[里程碑](https://www.zhipuai.cn/en/about)与 [GLM-4 限定历史](https://github.com/THUDM/GLM-4/commits/?since=2025-02-08&until=2025-02-10)一页 | 受阻 | 目标期官方 Research 目录未恢复；具名公开模型切片不替代该目录 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)限语言、多模态、推理和 Agent；以[官方模型表](https://seed.bytedance.com/en/seed_model_portfolio) Doubao-1.5-pro（01-22）与 Seed1.5-VL（05-13）作边界 | 已检查 | 未定位本窗同类原始发布；现站检索不是历史公告日档，不扫描 AI for Science |
| SRC-BAIDU-ERNIE | [文心入口](https://ernie.baidu.com/blog/zh/)与 [ERNIE 限定历史](https://github.com/PaddlePaddle/ERNIE/commits/?since=2025-02-08&until=2025-02-10)一页及[公司一季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)，具名的 ERNIE 4.5/X1 首发在 3 月 | 已检查 | 仅核公开模型、明确日期及仓库切片 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)和[小米一季报第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)；公开 MiMo 研究发布始于 2025 年 4 月 | 不适用 | 仅判断该公开来源在本窗不适用，不外推小米其他业务 |
| SRC-MINIMAX | [研究博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)及 [Agent 技术博客](https://agent.minimax.io/docs/techblog)定点，核 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 01-15、[Image-01](https://www.minimax.io/news/image-01) 02-28 与 [MiniMax-01 历史页](https://github.com/MiniMax-AI/MiniMax-01/commits/?since=2025-02-08&until=2025-02-10)一页；近邻 badge 更正为北京 02-10 | 已检查 | 非历史逐日快照，仅核现有公开切片 |
| SRC-ARXIV | [历史公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)和前一 [cs](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0)／[cs.CL](https://web.archive.org/web/20250207123318id_/https://arxiv.org/list/cs.CL/new)日期栏；约定 12 类共用排程，本窗无常规公告，下一档北京 02-10 09:00，不扫描下一榜 | 已检查 | 中央排程不排除其它作者渠道；两条具名同主题记录另行核对 |
| 表外：[MiniMind](https://github.com/jingyaogong/minimind) | 作者仓库精确发布与 [104M 上传历史](https://huggingface.co/api/models/jingyaogong/MiniMind2/commits/main)交叉核验；只读相关父子代码和制品元数据 | 已检查 | 未跑模型；未见可隔离训练目标变化的对照 |

未定位需启动额外扫描的按需触发：定点核对的是论文作者仓库和 MiniMind 发布，不是会议、协议或引擎发布批次。未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniMind2 公开代码发布](https://github.com/jingyaogong/minimind/commit/58e3af0359a187bdf2d91fa737b8d1edde9a21a7) | 2025-02-09 | 原路由已算均衡项却未用于反传；此次真实接通 MoE 层到训练目标的梯度路径，提示核对执行中的 loss，而非仅看公式或配置。2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 负载均衡](../../../../books/part-02-model/21-moe.md#为什么负载均衡是模型正确性的一部分) |

## 4. 证据与知识整合

### [MiniMind2 公开代码发布](https://github.com/jingyaogong/minimind/commit/58e3af0359a187bdf2d91fa737b8d1edde9a21a7)

**证据与机制。** 因训练正确性变化，只深入受影响的版本路径。父提交的 [MoE FFN](https://github.com/jingyaogong/minimind/blob/6e9cd28ef9b34a0a10afbdf6f59e65cb6e628efb/model/model.py#L230-L256)取出 gate 算出的 `aux_loss` 却未将其带到模型输出，[旧训练脚本](https://github.com/jingyaogong/minimind/blob/6e9cd28ef9b34a0a10afbdf6f59e65cb6e628efb/1-pretrain.py#L58-L63)反传的是 masked token CE。新代码 [FFN](https://github.com/jingyaogong/minimind/blob/58e3af0359a187bdf2d91fa737b8d1edde9a21a7/model/model.py#L217-L235)保留该项，[模型 forward](https://github.com/jingyaogong/minimind/blob/58e3af0359a187bdf2d91fa737b8d1edde9a21a7/model/model.py#L302-L324)按 MoE 层求和，[预训练](https://github.com/jingyaogong/minimind/blob/58e3af0359a187bdf2d91fa737b8d1edde9a21a7/train_pretrain.py#L46-L56)和[全量 SFT](https://github.com/jingyaogong/minimind/blob/58e3af0359a187bdf2d91fa737b8d1edde9a21a7/train_full_sft.py#L45-L56)才在反传前加到 CE。当 MoE 启用且训练中实际计算该项时，均衡压力经 [router 的 soft 概率](https://github.com/jingyaogong/minimind/blob/58e3af0359a187bdf2d91fa737b8d1edde9a21a7/model/model.py#L162-L197)回传；硬 Top-k 的选择次数本身不是可微路径。这是旧公式开始参与优化，不是新 loss 公式。

**边界与处置。** [同日 104M 权重包](https://huggingface.co/jingyaogong/MiniMind2/tree/98a7d9d2261a551cd2ddbff4649efce93d9853fc)佐证当日发布，配置为 Dense；MoE 代码已可读不等于 MoE 权重同日可用。预训练语料、模型配置和实现同时变更，无固定配置的 aux-loss 对照；不把任何表现变化归因于此项，也不采用延时、占用、成本或质量声明。新版 KV 改为显式传递 `past_key_values`，仍然是追加和复用历史；这项局部接口变化并未验证服务并发或速度。[Ch21](../../../../books/part-02-model/21-moe.md#为什么负载均衡是模型正确性的一部分)已经用 `L_train = L_task + alpha * L_balance` 和软概率梯度解释了“计算统计量不等于产生训练压力”，也明确不推出批内负载均衡或吞吐收益。此处是该机制的实现例证，无新增 Books 论点。

## 5. 缺口与下一步

无剩余可执行的本窗材料恢复工作。终态保留项不用于正面证据、Books 或“无遗漏”断言：

- 腾讯混元整源与 Google/OpenReview `FDruZlKWUb` 单一家族依用户要求暂停；仅在用户解除暂停后，分别定点恢复对应来源窗口或材料版本。
- [智谱 Research](https://www.zhipuai.cn/zh/research)的目标窗历史目录未恢复。发布说明、里程碑和 GLM-4 公开历史不能排除目录中另有旧条目；获得当时官方目录原件或具名同版日期证据后，只重开对应事件。

窗外：两条具名 v1 的 arXiv 公告组合证据均限定在北京 02-11，另有 Social Deduction 的作者站换稿提交为北京 02-10（部署/是否首次公开未定），只为其真实窗提供恢复线索，不列本窗候选。

## 6. 复核

复核者：主智能体（独立于本日作者）
结论：通过

复核唯一入选家族：对照精确父子版本的 gate／语句出口、旧和新预训练脚本、全量 SFT，并核对同日模型托管修订和 `use_moe=false`。5 分通常标准审阅，本项的例外仅限实际纠错路径；没有全仓或模型性能验收。核对 Ch21 的训练目标、硬计数与软梯度分工，不重复改书。复查发布日程、邻窗候选的 arXiv 日期判定和作者网页改动、部署与观点类排除；检查 14 个到期来源的窗口和止点，保留明确权限和智谱历史档案缺口。V3 结构校验和 `git diff --check` 通过。
