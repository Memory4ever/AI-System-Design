# Daily Research — 2024-04-22

**规范：** V3
**窗口：** 2024-04-21 ～ 2024-04-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:16:53+08:00

## 1. 结论

本窗两条端侧推理证据回答不同问题。Metal 上，小幅增加输入工作量可能跨过矩阵乘法 kernel 的派发条件，不能据此估计平滑的逐 token 成本；ROCm 的实验性 FlashAttention 路径则给出了同负载下分别观察计算缓冲、prefill 与 decode 的理由，但不是正式版本性能或张量核收益的证明。

两项入选并完成作者证据审阅，均为工程披露，不是 arXiv 新论文或正式 release；不改 Books，待独立复核。另有明确的历史目录缺口，不能将可见切片等同于机构当日全部发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)的[官方 RSS](https://openai.com/news/rss.xml)检查 04-17～04-24 北京日期的模型／训练条目；Instruction Hierarchy 在 04-20，下一段可见项在 04-23。 | 已检查 | 限可见迁站 RSS，旧条目的重发日期不作首公开证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[对齐新闻切片](https://www.anthropic.com/news?subjects=alignment)及 04-21 的模型、训练和可靠性定点检索；具名 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024)为 04-26。 | 已检查 | 仅针对实际可见条目与具名补检，不宣称现代索引穷尽 2024。 |
| SRC-GOOGLE-AI | [DeepMind 新闻第 8 页](https://deepmind.google/blog/page/8/)、[第 9 页](https://deepmind.google/blog/page/9/)到 2024 年 4 月卡片；[Google Research 四月档](https://research.google/blog/2024/04/)夹核 04-19 和 04-23，[出版目录](https://research.google/pubs/)只定点补检模型／系统主题。 | 已检查 | DeepMind 唯一四月卡片原页为 04-19；不以博客覆盖整个发表目录。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与 [博客第 8 页](https://ai.meta.com/blog/?page=8)的 04-18／04-25 邻接段，定点比对 [Llama 3 原公告](https://ai.meta.com/blog/meta-llama-3/)与本窗 TGI 用户反馈。 | 已检查 | TGI 发帖不是 Meta 新版本，也不以反馈日期改记模型发布。 |
| SRC-QWEN | [博客第 8 页](https://qwenlm.github.io/blog/page/8/)末端 04-16 CodeQwen 与[第 7 页](https://qwenlm.github.io/blog/page/7/)的 04-25 Qwen1.5-110B 夹核，未见窗内技术条目。 | 已检查 | 不扩大到全部模型仓 commit。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 更新日志](https://api-docs.deepseek.com/updates/)与 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL)／[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)具名技术线索。 | 受阻 | 未恢复 04-21 的机构历史技术目录。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)可见历史端点到 05-29；[官方组织](https://github.com/MoonshotAI)补查 04-21 长上下文／Agent 技术发布。 | 受阻 | 可见博客不覆盖本窗，具名补检没有补齐该缺口。 |
| SRC-TENCENT-HUNYUAN | 此历史接力保持暂停，未访问。 | 受阻 | 未恢复授权，不声称已覆盖。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现行目录、[官方发布说明](https://docs.z.ai/release-notes/new-released)与[组织技术仓](https://github.com/zai-org)按 GLM、训练和多模态定点检查。 | 受阻 | 未恢复可界定本窗的历史目录。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)与[博客](https://seed.bytedance.com/en/research)的官方 2024 API 到 `has_more=false`：实返 47/52、2/31。唯一带本窗目录日期的 Hyper-SD 已定位论文及另行发布的权重、演示和使用说明。 | 受阻 | 论文少 5、博客少 29；可见条目不证明缺行内容。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和 [ERNIE 项目](https://github.com/PaddlePaddle/ERNIE)查 04-21 的语言／多模态、训练和部署机制。 | 受阻 | 当日官方档未恢复。 |
| SRC-XIAOMI-MIMO | [首代仓](https://github.com/XiaomiMiMo/MiMo)与 [2025-05 作者技术报告](https://arxiv.org/abs/2505.07608v1)核品牌历史。 | 不适用 | 当窗早于 MiMo 来源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)，定点核 [abab6.5 官方发布](https://www.minimax.io/news/abab65-series)是 04-17。 | 受阻 | 未恢复覆盖 04-21 的机构历史档。 |
| SRC-ARXIV | [公告排程](https://info.arxiv.org/help/availability.html#announcement-schedule)及 [04-19](https://web.archive.org/web/20240419044123id_/https://arxiv.org/list/cs/new)／[04-22](https://web.archive.org/web/20240423004749id_/https://arxiv.org/list/cs/new)原榜边界：北京时间周日无常规批。仅为 Seed 身份定点查 04-23 的 Hyper-SD 条目。 | 已检查 | 不扩扫邻日宽榜，不使用 Catchup；不将公告边界解释成全平台零公开。 |
| SRC-LLAMA-CPP | 按需定点核 [Metal #6777](https://github.com/ggml-org/llama.cpp/discussions/6777)与 [FlashAttention #5021](https://github.com/ggml-org/llama.cpp/pull/5021)、关联 [ROCm #6773](https://github.com/ggml-org/llama.cpp/pull/6773)的精确代码与同时代评论。 | 已检查 | 不把一个用户编译、本地补丁或后来合并当作本窗通用 release。 |
| 表外：[Hugging Face TGI](https://github.com/huggingface/text-generation-inference/issues/1781) | 仅查 Llama 3 不停止的 issue 首帖与窗内回帖。 | 已检查 | 用户观察，无同一可复现部署链与确认修复。 |
| 表外：[AgentKit](https://pypi.org/project/agentkit-llm/0.1.4/) | 只有该版本上传触发检查；核 0.1.4 与 0.1.3.post1 原始 sdist 差分。 | 已检查 | 无 Agent 图执行机制变化。 |

其余按需来源没有具体触发；没有扫描每周来源或恢复暂停的 OpenReview。分页、日期与代表性排除依据见[发现记录](../_sources/daily-20240422/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp Metal 小批量 kernel 派发说明](https://github.com/ggml-org/llama.cpp/discussions/6777#discussioncomment-9179006) | 2024-04-21 | 同一矩阵乘法在小形状间切换 mat-vec／mat-mat，使追加 token 的成本不一定近似线性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：确证的是特定 Metal 版本的条件和限制，不是普遍最优阈值。 |
| [llama.cpp ROCm 长上下文 FlashAttention 双臂对照](https://github.com/ggml-org/llama.cpp/pull/5021#issuecomment-2068039849) | 2024-04-21 | 同一负载切换 attention 路径时计算缓冲和分阶段速度变化不同；比较后端路径应分别测量，而不是用一个吞吐数替代容量判断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部开发数据，没有正式工件或移植因果证明。 |

## 4. 证据与知识整合

### [llama.cpp Metal 小批量 kernel 派发说明](https://github.com/ggml-org/llama.cpp/discussions/6777#discussioncomment-9179006)

首帖在北京 04-20，以 M2 Ultra 上 Mistral-7B-v0.1 Q8_0 的合成调用追加并撤掉 mock token，观察到从 0 个到 1 个 mock token 时耗时明显变化。04-21 的新增证据是维护者给出矩阵乘法派发解释，并指向[当日精确提交 `e8d35f4` 的 `GGML_OP_MUL_MAT`](https://raw.githubusercontent.com/ggml-org/llama.cpp/e8d35f47cb8cb4002fca02e18aaa1cb9fa21d6f1/ggml-metal.m#L1420-L1455)，并非当天重新运行首帖样例。

在这段实现，启用的 `ne11_mm_min` 是 1；mat-mat 还要求 Apple7 GPU family、两输入未转置、右操作数为 F32、K 维满足最低值和对齐要求，且满足 `ne11 > 1` 或量化左输入的额外 batch 维条件。源码中按权重类型分别选阈值的 M2 Ultra 7B／13B 测量值在 `#if 0` 中，不是该版本的实际派发规则。因而可支持“相邻 shape 可能进入不同路径”，不能从用户合成计时证明其每层都切换、断言任意设备或模型的 break-even，或推出线上 TPOT。长期的单 token 投影、复用和算子并行论点已在 [`INFER-DECODE` Ch44](../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu)，具体旧实现阈值留在日报。

### [llama.cpp ROCm 长上下文 FlashAttention 双臂对照](https://github.com/ggml-org/llama.cpp/pull/5021#issuecomment-2068039849)

[维护者给出成对命令](https://github.com/ggml-org/llama.cpp/pull/5021#issuecomment-2067967673)后，参与者按 8192 prompt、256 output、单序列，对四组量化模型各跑 FA 开／关。报告表分开列 prompt processing、token generation 和 ROCm0 compute buffer。四组成对的运行时所报计算缓冲明显变小，而分阶段吞吐变化较小；该缓冲不是总 VRAM，更不是 KV cache 大小。设备来自同一作者相邻 [RX 7900 XTX / ROCm 原始环境输出](https://github.com/ggml-org/llama.cpp/pull/6773#issuecomment-2067736331)；本条未单列可重建的完整 build SHA、ROCm／rocWMMA 版本、重复次数、质量和 SLO（均 Not Disclosed），故不抄绝对速度，也不向其他后端外推。

该测试关联尚未合并的 [AMD 分支补丁](https://github.com/ggml-org/llama.cpp/pull/6773)及用户的[编译调整](https://github.com/ggml-org/llama.cpp/pull/6773#issuecomment-2067709227)、[HIP 守卫调整](https://github.com/ggml-org/llama.cpp/pull/6773#issuecomment-2067729946)，不等于最终主干的实现。[作者指出单序列路径不能用来归因 rocWMMA](https://github.com/ggml-org/llama.cpp/pull/6773#issuecomment-2067745321)；[同日晚些时候的 f16 mask 兼容意见](https://github.com/ggml-org/llama.cpp/pull/5021#issuecomment-2068076864)是评审警告，不是此数据的因果解释或已发布修复。此处只采用相对资源口径及其局部边界；削减中间物料、mask／精度的数值约束与阶段收益分开验收的长期机制由 [`INFER-TENSORRT-LLM` Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#flashattention-在这里的位置)解释。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- [Seed 2024 论文末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)与[博客末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)：缺行身份／日期不明。只有恢复官方缺失页或获得带本窗日期的具名原始正文，才重开对应条目，不重扫整个年度。
- [DeepSeek](https://api-docs.deepseek.com/updates/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)和 [MiniMax](https://www.minimax.io/blog)：各源本窗历史目录尚缺，无法把无具名命中等同于零发布；取得 04-21 官方目录快照或当天可定界的作者发布才定点补查对应源。
- 暂停项：腾讯混元与指定 OpenReview 路径（含等价入口）按授权未恢复，只有明确授权才重开。

窗外线索，不阻塞本窗：[Hyper-SD v1 正文](https://arxiv.org/abs/2404.13686v1)见北京 04-23 [原榜 #299](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new#item299)，交报告日 04-24；作者另记 04-20 公开 checkpoint 和 demo。版本化的 04-21 README 示范了已发布 LoRA 与 ControlNet 的组合，没有成对评估或新训练机制，不能替代正式正文。本日不移动任何既有候选。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

复核两侧原榜、正文公开与厂方目录差异，定点核对两项独立工程事件的日期和证据：Metal 精确提交包含有效派发条件与未启用的设备阈值；ROCm 同负载试验只给局部工作点，不能推定总显存、主线实现或生产效用。将两项按 5 分标准审阅处置。抽检 TGI 单例、AgentKit 精确制品差分和 Hyper-SD 的不同事件。现有 Ch44/49 论点足以承载已核机制，不将限定实验写为 Books 设计更新；隔离项及重开条件保持。
