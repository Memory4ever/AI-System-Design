# Daily Research — 2024-01-10

**规范：** V3
**窗口：** 2024-01-09 ～ 2024-01-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T19:34:40+08:00

## 1. 结论

同期 CS 原榜共有 867 个唯一家族（447 New / 81 Cross / 339 Replace），不是审阅分母。本窗纳入 39 个家族，25 项标准、14 项深入审阅，均已独立复核证据和 Books 判断。主要证据涉及带预算的表示融合、特定负载下的推理开销，以及区分测量口径的版本修正；未发现需要改写现有 Books 机制的证据。N178 按 CoRL 早发正文去重；R819 的比较器延迟勘误不改变本项目选型，未纳入。§2 与 §5 的外部保留不作零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-ARXIV | [01-09 原榜回放](https://web.archive.org/web/20240109050745id_/https://arxiv.org/list/cs/new)，05:07:45Z，三栏止于 #867；[首批发现](../_sources/daily-20240110/DISCOVERY.md)、[按主题复核与具名 Replace 差分](../_sources/daily-20240110/AUTHOR_BOARD_INCREMENT.md)、[作者投影及独立分层抽检](../_sources/daily-20240110/INDEPENDENT_TOPIC_FINAL.md#作者投影与来源复核) | 已检查 | Cross 只定具体事件，不代表主分类整栏覆盖；N170/N252 另有明确的归窗保留 |
| SRC-OPENAI | [窗内 Research](https://web.archive.org/web/20240108223035id_/https://openai.com/research) 01-08 22:30:35Z，与 [01-10 11:05:28Z 回放](https://web.archive.org/web/20240110110528id_/https://openai.com/research) 比，两份默认页均 20/168、最新卡 2023-12-14 | 已检查 | 只结算 Research index 排序位置，未观察不入表的渠道；今版日期参数未用作历史证据 |
| SRC-ANTHROPIC | [01-19 Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 头两条标注分别为 01-14 和 12-07；[01-17 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 最上为 12-19 API/政策公告，其后为 12-07 Research | 已检查 | 这是两个当时公开列表的可见日期边界，不代表未归档的附录或其他私有渠道 |
| SRC-GOOGLE-AI | [Research 一月博客](https://research.google/blog/2024/01/) 无 01-09 条目；[DeepMind 第 7 页](https://deepmind.google/research/publications/page/7/) 第 9/10 条为 01-10/01-04，相邻页界亦查过。[Google Research 2024 目录](https://research.google/pubs/?category=2024&sort=publication__year) 实返 730 篇但只按年份；具名事件见 C490、C460、R704，不重复计 | 受阻 | **终态保留**：只限 Google Research 论文目录的日级覆盖。目录及确切标题页仅给年份；须可定日的旧目录或具体同期官方原件 |
| SRC-META-AI | [FAIR 论文搜索第 20 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20) 实见唯一一张署期 01-09 的 [W4A16 SplitK](https://ai.meta.com/research/publications/accelerating-a-triton-fused-kernel-for-w4a16-quantized-inference-with-splitk-work-decomposition/) 卡片，原页同日，摘要明说在瘦矩阵乘法中融合反量化与 SplitK GEMM。官方按钮现在可下载正文，[对读和元数据](../_sources/daily-20240110/AUTHOR_FOLLOWUP.md#meta-具名摘要及附件)见原件停点 | 受阻 | **终态保留**：仅保现见的具名署期摘要。可达附件内嵌时间晚于本窗，与后续 arXiv v1 的可抽取正文相同，但不能证完整正文当日可见；须同窗附件回放/发布记录绑定版次。历史 Blog 另缺当日切片；不将当前第 20 页作全站覆盖 |
| SRC-QWEN | [Qwen 公共提交](https://api.github.com/repos/QwenLM/Qwen/commits?since=2024-01-08T16%3A00%3A00Z&until=2024-01-09T15%3A59%3A59Z) 三个提交、两个事件；Qwen-VL 同窗主线为空；[#934、29fea23](../_sources/daily-20240110/INDEPENDENT_SECOND_ADMISSION.md) 已独立核排除；今版博客跳转、旧址同月近窗精确查无捕获 | 受阻 | **终态保留**：只限早期博客，须有同期带日期的作者发布或可审回放；不重开已处置补丁 |
| SRC-DEEPSEEK | [Base 历史](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base/commits/main)、[Chat 历史](https://huggingface.co/deepseek-ai/deepseek-moe-16b-chat/commits/main) 有窗内提交；作者公开推送 01-11 04:41:17Z，Base/Chat 所见原页回放均为 01-11 晚间 UTC | 受阻 | **终态保留**：当窗公开未证；须同期作者发布、页面捕获或能绑定确版的公共取用记录；不以窗外推送倒推 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog) 最早 2024-05-29；[更新记录](https://platform.kimi.com/docs/changelog) 最早 2024 年 4 月；Cookbook 同窗公共主线空，旧站仓最后提交 2023-10-23；[01-18 回放](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/) 是应用壳 | 受阻 | **终态保留**：今版不能回补早期公告；须到手同期官方稿、公开 PR 或能复原正文的捕获 |
| SRC-TENCENT-HUNYUAN | 按本批暂停指令保留清单行，未访问 | 受阻 | **授权暂停**：非站点故障、非零命中，恢复须明确授权 |
| SRC-ZAI | [ChatGLM3 #717](https://github.com/zai-org/ChatGLM3/pull/717/files) 01-09 06:36:28Z 合入，两个微调 demo 的证据及 Books 决定已独立通过；[Research](https://www.zhipuai.cn/zh/research) 精确旧址无近窗捕获，[公开版本记录](https://docs.z.ai/release-notes/new-released) 最早 2025-09-30 | 受阻 | **终态保留**：只限历史 Research，须同期官方目录切片或正文；#717 已关闭 |
| SRC-BYTEDANCE-SEED | [论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&order_desc=true) 英文实见 47/52 个唯一条目，最早 01-19 Depth Anything（视觉深度估计）；中文三页均缺列表字段。[博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&order_desc=true) 英 2/31、中文 2/43，是同两篇合作公告的双语版（10-11 清华 AIR、12-12 北大联合实验室）；[核账与替代入口](../_sources/daily-20240110/AUTHOR_FOLLOWUP.md#seed-实际列表与替代入口) | 受阻 | **终态保留**：已显示记录没有 01-09，缺字段及声明总数差不是零条；今版列表、当期归档索引和替代入口未补足。须恢复带日期的完整论文/技术博客目录或同期具名发布 |
| SRC-BAIDU-ERNIE | [文心研究目录](https://ernie.baidu.com/zh/research/) 当前首屏到 2025-06-30；[千帆变更记录 2024 年 1 月](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 实读 8 条（01-04/08/11/12/19/25），无 01-09；官方 ERNIE Releases 一条 2025，主线同窗空 | 已检查 | 千帆历史变更切片和公共仓无窗内条目；今版技术博客不证明遗失的当时文章，若发现同期技术帖仅重开该帖 |
| SRC-XIAOMI-MIMO | [小米官方大事记](https://www.mi.com/global/about/) 和 [2025 Q1 公告](https://ir.mi.com/system/files-encrypted/nasdaq_kms/assets/2025/05/27/6-24-34/25Q1_CN_Announcement.pdf#page=3) 证实 MiMo 是 2025 后设的来源窗口 | 不适用 | 本来源限定 MiMo，不扩大至小米所有历史研发 |
| SRC-MINIMAX | [中文动态](https://www.minimax.cn/news)、中英文 Research 与 Agent Tech Blog 均非同窗切片；[官方公开仓](https://api.github.com/orgs/MiniMax-AI/repos?type=public&sort=created&direction=asc&per_page=40) 最早 2025-01-14；[01-12 旧站回放](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/) 是外壳，旧 /blog 无同期回放 | 受阻 | **终态保留**：须可定日的旧博客正文或同窗官方发布，不能以今版或旧站壳结算 |
| SRC-OPENREVIEW | N170 [Tiramisu 论坛](https://openreview.net/forum?id=NSIVHTbZBR) 公开页阻于验证，所见[正式 ICLR 正文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/03df5246cc78af497940338dd3eacbaa-Abstract-Conference.html) 不证投稿当时已公开；N178 另已在 [PMLR 定位 CoRL 旧稿](https://proceedings.mlr.press/v229/mishra23a.html)，经独立对读去重 | 受阻 | **终态保留**：N170 缺可定公开时点且能比较内容的论坛正文、版次记录或同期回放；验证页不是零命中，N178 不受此限制 |
| SRC-STANFORD-CRFM | R587 同期替换：[v4](https://arxiv.org/html/2212.09746v4)→[v5](https://arxiv.org/html/2212.09746v5) 对照，所取方法/评价与表格相同，唯一增量为致谢文本 | 已检查 | 这是具名 v5 的排除依据，不覆盖整个 CRFM 历史项目目录 |
| SRC-LLAMA-CPP | [同窗主线 API](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-01-08T16%3A00%3A00Z&until=2024-01-09T15%3A59%3A59Z)，7 个提交；[#4742](https://github.com/ggml-org/llama.cpp/pull/4742/files) 证据与 Books 已独立通过；[#4828](https://github.com/ggml-org/llama.cpp/pull/4828/files)、[#4825](https://github.com/ggml-org/llama.cpp/commit/1fc2f265ff9377a37fd2c61eae9cd813a3491bea.patch) 已独立核排除 | 已检查 | 结论限本窗公共主线与受影响补丁，不证明跨后端容差或服务 SLO |
| SRC-TENSORRT-LLM | [主线 API](https://api.github.com/repos/NVIDIA/TensorRT-LLM/commits?since=2024-01-08T16%3A00%3A00Z&until=2024-01-09T15%3A59%3A59Z) 按提交时间切片两条；[#848](https://github.com/NVIDIA/TensorRT-LLM/commit/12e82e30) 仅 high-level API 编译文档；[#846](https://github.com/NVIDIA/TensorRT-LLM/commit/d879430b) 有请求 logits 和 LoRA 差分 | 受阻 | **终态保留**：#846 须 PR 公开/合入回执、同期回放或可绑定 SHA 的公开事件；提交时间不替代，PR 元数据 403 不重试 |
| SRC-LM-EVAL-HARNESS | [同窗主线 API](https://api.github.com/repos/EleutherAI/lm-evaluation-harness/commits?since=2024-01-08T16%3A00%3A00Z&until=2024-01-09T15%3A59%3A59Z) 返回空数组 | 已检查 | 仅该公共主线的同窗事件，未声称覆盖其他仓或评测目录 |

## 3. 候选与判断

表内 39 项的确版证据与 Books 判断已独立通过；末组为 4 个 New/Cross 和 2 个 Replace。arXiv 用本窗原榜公告日，GitHub 工程事件用公开 PR 合入日；不拿初次提交时间替代公开日，重要早发正文另去重。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Latte v1](https://arxiv.org/html/2401.03048v1) | 2024-01-09 | 时间与空间注意力因子分解；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体去噪变体，不提供整流水线的取代依据 |
| [Visual Experts v1](https://arxiv.org/html/2401.03105v1) | 2024-01-09 | 视觉特征读口和显式工具读口分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限任务和外部读口下的互补证据 |
| [Continual pretraining forgetting v1](https://arxiv.org/html/2401.03129v1) | 2024-01-09 | 续训后输出重复与知识测量分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单语言迁移切片和单基模，不能写续训处方 |
| [CaMML v1](https://arxiv.org/html/2401.03149v1) | 2024-01-09 | 跨模态示例压入固定上下文槽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：例内/多例压缩的原型比较，不裁定检索费及部署净收益 |
| [3DMIT v1](https://arxiv.org/html/2401.03201v1) | 2024-01-09 | 场景及分割对象共同条件化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验仍依赖既有编码和对象切分，问答增益不稳 |
| [HaluEval 2.0 v1](https://arxiv.org/html/2401.03205v1) | 2024-01-09 | 有效回答覆盖与事实错误率分账；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 回答/拒答的测量合同](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同) |
| [PIXAR v1](https://arxiv.org/html/2401.03321v1) | 2024-01-09 | 自回归连续像素块成为文本表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖渲染和 OCR 的小规模替代读口 |
| [Activation Beacon v1](https://arxiv.org/html/2401.03462v1) | 2024-01-09 | 远端压缩 KV 与近窗原始 KV 并存；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 压缩表示的信息交接](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接) |
| [InFoBench v1](https://arxiv.org/html/2401.03601v1) | 2024-01-09 | 按原子约束拆解指令评测；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 审查的诊断粒度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人审界面与诊断粒度属于测量路径) |
| [Numbers read-out v1](https://arxiv.org/html/2401.03735v1) | 2024-01-09 | 线性读回与精确算术分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成加法诊断，没有可采用的因果机制 |
| [FlightLLM v1](https://arxiv.org/html/2401.03868v1) | 2024-01-09 | 稀疏算路、片上 decode 与长度编译协同；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 低比特与 kernel 的分账](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) |
| [FFSplit v1](https://arxiv.org/html/2401.04044v1) | 2024-01-09 | 固定划分重通道与压缩通道；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态稀疏选择的局部质量证据，不替代已有执行成本判据 |
| [Minimaximalist RLHF v1](https://arxiv.org/html/2401.04056v1) | 2024-01-09 | 用胜率优化可能非传递的偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：比较式目标有独立意义，未在人类 LLM 对齐反馈上证实采用边界 |
| [MoE-Mamba v1](https://arxiv.org/html/2401.04081v1) | 2024-01-09 | 稀疏每位置容量与序列状态分工；2 + 2 + 3 = 7 | 深入完成 | 仅报告：和 Ch21/22 的容量合同兼容，只有小模型训练步数证据，不改状态选型 |
| [GPT-4V text-to-3D judge v1](https://arxiv.org/html/2401.04092v1) | 2024-01-09 | 渲染品成对评价并按 Elo 汇总；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 局部比较与全局排名](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间) |
| [EAT v1](https://arxiv.org/html/2401.03497v1) | 2024-01-09 | 片段级和帧级自监督联合约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：音频分类原型、跨硬件预算不等同训练墙钟比 |
| [DiarizationLM v1](https://arxiv.org/html/2401.03506v1) | 2024-01-09 | 在文本侧修订说话轮次后映射回 ASR；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在两套电话会话上的文本修订，未建立其他人群或声学状态边界 |
| [TextBind v4，R705](https://arxiv.org/html/2309.08637v4#S6.T5) | 2024-01-09 | 重要修订：拆分人工评价，补 FID 与 MM-Vet；不重复评分 | 深入完成 | 仅报告：补测暴露评价维度 trade-off，不改变多模态条件化机制 |
| [SecFormer v2，R829](https://arxiv.org/html/2401.00793v2#S4.SS2) | 2024-01-09 | 重要修订：GeLU 近似族、实验条件记法和误差比较域一起变；不重复评分 | 深入完成 | 仅报告：采修订及单版描述，不采用跨版速度、真实带宽或安全保证 |
| [TPC-ViT v2，R843](https://arxiv.org/pdf/2401.01470v2) | 2024-01-09 | 重要修订：由以 FLOPs 为主转为披露单 A100 forward；不重复评分 | 深入完成 | 仅报告：新证据范围仍是单设备的图像分类前向，不改 token 保留原则 |
| [GOAT-Bench v2，R846](https://arxiv.org/html/2401.01523v2#S4.T2) | 2024-01-09 | 重要修订：防御性评价的模型分母由 13 更正为 11；不重复评分 | 深入完成 | 仅报告：表值及实验未改变，无污染判断不获得证据 |
| [ChatGLM3 #717](https://github.com/zai-org/ChatGLM3/commit/fc2d7e9dae33c9a1abc8d1876fbbfd299301723a) | 2024-01-09 | 从显式恢复路径改为 demo 内查找最大编号；2 + 2 + 1 = 5，恢复语义纠错深入 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 只加载已提交状态](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-应像事务一样提交) |
| [llama.cpp #4742](https://github.com/ggml-org/llama.cpp/commit/8f900abfc09851e281bc9027e0ab2f16bf079b29) | 2024-01-09 | softmax 中间值按块容量留片上、以构建条件约束 FP16；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 目标层级的流量与容量分账](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动) |
| [SPADE v1，N34](https://arxiv.org/html/2401.03038v1) | 2024-01-09 | 已有候选断言之上的子集选择、重复与误拒评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线覆盖与误拒的工程原型，不建立线上断言默认门控 |
| [中文字符级生成 v1，N238](https://arxiv.org/html/2401.03512v1) | 2024-01-09 | 收窄词表及模型头以匹配字符约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同底座的单任务格式结果，不替换通用 tokenizer |
| [MAPF v1，N282](https://arxiv.org/html/2401.03630v1) | 2024-01-09 | 局部冲突判定不能代替整局可达和规划；2 + 2 + 2 = 6，负证据深入 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 局部验收条件与解释接口](../../../../books/part-07-agent/79-planning.md#局部验收条件与解释接口) |
| [MADRAL 复现 v1，N290](https://arxiv.org/html/2401.03648v1) | 2024-01-09 | 商品单侧属性条件下对比隐式聚合、显式 CLS 和不融合；2 + 2 + 2 = 6，负证据深入 | 深入完成 | 仅报告：公开数据重建的局部结果，不判原私有实验或通用召回方案 |
| [StepGame 勘误 v1，N410](https://arxiv.org/html/2401.03991v1) | 2024-01-09 | 模板勘误后分开验关系提取与组合推理；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 输入构造与评估身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-还必须覆盖测量路径工作负载与规范目标) |
| [BitFit、Adapters 与全量微调 v1，N428](https://arxiv.org/html/2401.04051v1#S6) | 2024-01-09 | 分开比较训练数据、epoch 与固定墙钟下的任务表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一个 BERT-Base 与 T4 配置，未建立方法通用排序或显存结论 |
| [ReFusion v1，N21](https://arxiv.org/html/2401.02993v1#S5.T2) | 2024-01-09 | 检索向量在模型内选位置与选择规则，不固定拼接文本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 NLU 配置，不用训练迭代或模型算量承诺服务提速 |
| [Grimoire v1，N188](https://arxiv.org/html/2401.03385v1#S4.T1) | 2024-01-09 | 分离离线准则生成、在线选择及事后选优；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定任务池和选择器，没有证明跨模型、同预算的一般优势 |
| [Multiscale AV Bottleneck v1，N423](https://arxiv.org/pdf/2401.04023v1) | 2024-01-09 | 多尺度音频、瓶颈交互和监督损失的组合对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两任务增量异质，不将不同 batch 的显存写作配平收益 |
| [Multichannel AV-wav2vec2 v1，C486](https://arxiv.org/html/2401.03468v1#Sx4.T3) | 2024-01-09 | 同通道和跨通道学习目标的远场对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：在给定采集与远场识别条件下的局部证据 |
| [Entity Resolution v1，N207](https://arxiv.org/html/2401.03426v1#S4.T6) | 2024-01-09 | 按预期不确定性下降分配澄清预算，回答作软证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低预算条件不改善最终记录匹配，不形成数据合并默认 |
| [SpeechAgents v1，N398](https://arxiv.org/html/2401.03945v1#S5.T1) | 2024-01-09 | 把消息状态、场景协调和一般语音能力拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成场景下的局部语音消息对照，不改 Agent 通信合同 |
| [IDoFew v1，N424](https://arxiv.org/html/2401.04025v1#S4.T4) | 2024-01-09 | 伪标签中间训练的两次读入与最终人工标签分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：短文本分类取舍不一致，不形成伪标或样本比例默认 |
| [StreamVC v1，C460](https://arxiv.org/html/2401.03078v1#S2.SS4) | 2024-01-09 | 分开结构等待与端侧逐块计算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单机平均、无尾部和网络证据，不改推理性能边界 |
| [USM-SCD v3，R704](https://arxiv.org/html/2309.08023v3#S4.T3) | 2024-01-09 | 重要修订：CallHome 和 pooled 的 WER 变更；不重复评分 | 深入完成 | 仅报告：替换确版数值，不引入机制/性能改进或跨协议推论 |
| [Concept-level Spurious Correlations v2，R756](https://arxiv.org/html/2311.08648v2#A2.T6) | 2024-01-09 | 重要修订：增 Llama 2 训练与缓解的条件结果；不重复评分 | 深入完成 | 仅报告：多一个模型切片，不改评估框架或写成通用减偏处方 |

## 4. 证据与知识整合

下列均实读所链接确版的必要方法和对照；数字是作者实验，未自行运行模型、硬件或代码。

### [Latte v1](https://arxiv.org/html/2401.03048v1)

§3.2、§4.2 图 6(d) 从头训练四种时空 attention 变体：第 4 种用一半 heads 看空间、一半看时间，表 3 约 1,545 GFLOPs，对第 1 种约 5,573 GFLOPs，但其 FVD 最弱，参数均约 674–676M。作者 FVD 以 2,048 个 16 帧样本度量，不是硬件墙钟，也不包含 VAE/采样全链路的净差额。只保存为多模态去噪分解案例。

### [Visual Experts v1](https://arxiv.org/html/2401.03105v1)

§3.2 的各视觉 encoder 特征投影不是 OCR/检测器生成的显式结构文本，也不同于语言 MoE 按 token 路由。表 5 中仅语义编码的 VQAv2/TextVQA 为 67.1/43.8，加入训练及推理的结构增强后为 70.6/50.8；仅推理加入时为 67.9/47.4，训练与推理条件不能合并。表 6 用的是 ground-truth 结构替代输入，不能移植给真实解析器。外部工具/encoder 的算力与可靠性另付，不写通用补偿结论。

### [Continual pretraining forgetting v1](https://arxiv.org/html/2401.03129v1)

§4.3、表 2–3 和附录 C 对比已对齐 Llama 2 7B Chat 与繁体中文续训版本。繁中 prompt 的 rep-4 从 .103 升到 .552，同时 MMLU 46.6→49.1、ARC 53.6→52.0。重复度以 BPE 切片并包含 prompt 与续写，不能作知识遗忘比例；学习率也改变 LoRA 结果，不能从一模型一语料把某种冻结或混配写成普适解法。

### [CaMML v1](https://arxiv.org/html/2401.03149v1)

§3 按示例先用视觉/语言 Perceiver 联结模态，再用共享 Context Perceiver 汇聚多示例，以控制 LLM 输入预算；示例仍由检索池供给。表 4 的 7B ScienceQA 图文切片从 89.2 到去掉 Perceiver 的 85.8，纯文本切片同为 93.2；图 4 右同原样塞 token 的 baseline 比推理时间和显存，只支持该配置的收益，未把检索池构建、候选命中率和外部查询耗时纳入整服务比较。不写通用槽位或长度上界。

### [3DMIT v1](https://arxiv.org/html/2401.03201v1)

§4 将多视角场景和分割后的对象编码送给语言模型，不单做场景语言对齐，但仍依赖场景/对象的预训练编码、投影及分割。表 4 加图时 Vicuna-7B 的 BLEU-1/CIDEr 27.86/44.38→24.78/40.23，LLaVA1.5 为 24.08/37.45→26.93/46.42。表 3 另测 ScanRefer IoU 门槛，不能把问答变化解释为定位或物理状态改善。只报告输入接口及有反例的图像增量。

### [HaluEval 2.0 v1](https://arxiv.org/html/2401.03205v1)

仅审防御性事实评价。表 2 Claude 2 的开放域比例带星号，作者明确有效回答很少；回答覆盖和在可审回答中的错误率应分开报告。表 3 来自旧 HaluEval，不是同批输入得到的识别对照，也不能把评估分数按模型训练阶段作因果归因。Ch66 的测量合同已区分回答、拒答与风险效用，不采用任何诱发方法或样例。

### [PIXAR v1](https://arxiv.org/html/2401.03321v1)

§3.1–3.4 将文本渲染为连续像素块，由 decoder 自回归预测；预训练窗固定 360 patches，patch 形状决定相同前向能容纳多少文本。可读性依赖 OCR 及英语词典，不是字符逐一匹配。表 1 是 GLUE 验证集与 BERT/Pixel 引用基线，PIXAR 85M 与 Pixel 参与 GLUE 的 86M encoder 比较，不应以 Pixel 全 112M 推理。保留渲染/OCR 和 patch 成本，不把此项升级为通用 tokenizer 替代。

### [Activation Beacon v1](https://arxiv.org/html/2401.03462v1)

§2.2–2.4 用 beacon 保存区间压缩 KV，使后续 query 读取远程压缩状态与原始近窗；冻结 Llama 2 7B Chat，以 RedPajama/LongAlpaca 80K 个 1,024–8,192 token 样本、1,024 区间、2–128 压缩率训练。表 6 固定 4 倍时 32K PG19 perplexity 超过 100，逐步采样为 8.56，且加长数据使 Single-Doc QA 24.02→27.14、PG19 几乎不变；不能由处理 400K 或平均 PPL 推远端可回读。表 4 是 100 次 forward，在 4K 为 0.071s vs FA2 LongChat 0.045s，在 32K 为 0.473s/20.4GB vs 0.460s/58.4GB，不能说用时、显存一起下降；表 5 的 8×A800 与 8×A100 也不属于同硬件训练对照。Ch22 已区分原始位置选择与将近/远历史交给不同表示，后者不能恢复丢失信息，故本例不另设书稿机制段或迁至 Ch45。

### [InFoBench v1](https://arxiv.org/html/2401.03601v1)

§3 将指令拆为逐条二元需求，同一要求可以带多个类别标签，不能相加类别计数当作题数。50 条同一批人先直接评、后拆解，表 3 总 κ .284→.532 尚有固定次序混杂；表 4 GPT-4 的 89% 是相对专家聚合结果，并非独立真值或另一任务通用费率。Ch66 已承载诊断粒度、人工参考与逐层查看的成本边界，不引新全局 evaluator。

### [Numbers read-out v1](https://arxiv.org/html/2401.03735v1)

§2–4 用 9,000 个由 2–10 位数字构造的同位数加法，训练作用在 log2 数值上的 Ridge probe，拟合 Llama 2 中间层读出，不是控制隐藏态替代原模型计算。图 5 中 7B 对大数输出近乎无法读出，13B 仍仅能粗略读出。相关性、数值误差和精确答对率不同；不采用为计算机理或因果干预。

### [FlightLLM v1](https://arxiv.org/html/2401.03868v1)

§3.2、§4.1–4.4、§5.2 将可配置 sparse DSP 链、片上复用、在 FPGA 内把 2/3/4-bit 转成统一 INT8、prefill/decode 分别按长度阈值编译组合；剩余指令约 4.77GB 也要占 DDR。§6.1 的 U280 是 225MHz 实板，VHK158 是周期模拟、以 RTL 作核对。图 11 的端到端延迟与输出段吞吐分开；图 13 的 Llama2-7B U280 相对 V100S PyTorch / vLLM+SmoothQuant 为 6.0×/5.5× Token/J，作者批大小 1；未披露服务并发和 SLO，不能当成同质量相同 kernel 的净值。表 4 Llama2-7B Wikitext-103/2 从 8.7/21.2 到全压缩 10.2/21.9，质量并非等价。Ch49 已要求由低比特格式、消费 kernel 和执行路径共同决定净收益，这里是不同器件的实例，不搬能效倍数进书稿。

### [FFSplit v1](https://arxiv.org/html/2401.04044v1)

§4 从样本激活和权重识别反复有贡献的通道，高贡献子网络保留、其余压缩，部署不是每 token 重新路由。表 1 三次实验、同参数预算低秩对照的 BERT-base 平均 81.1 vs 普通低秩 79.8（未压缩 81.4），个别任务方向不同；没有从该对照证明同质量条件下少墙钟，成本还包括样本选定、两路布局及下游回归。只报告早期的静态分配手段。

### [Minimaximalist RLHF v1](https://arxiv.org/html/2401.04056v1)

§3.2–3.4 以两轨迹胜率为目标，并通过在线偏好 oracle 为当前策略的比较更新提供反馈；Theorem 3.3 先假定全反馈，附录 A.6 的 bandit 扩展另有重要性采样条件。§4 的三群体离散闭式比较及 MuJoCo Ant 连续控制是分别用来查合成循环和看定性策略，不是人类反馈 LLM 验证。它与标量奖励的 GRPO 组内归一目标不同，但未实证共同数据/人评预算和偏好稳定性，不作为第 31 章算法替换。

### [MoE-Mamba v1](https://arxiv.org/html/2401.04081v1)

§3 交替安排 Mamba 块和 Switch 专家 FFN，稀疏路由不进入 SSM 状态转移；§4 与附录 D 用 English C4、GPT-2 tokenizer，Mamba 调得的学习率复用于其他分支。表 1 不含 embedding/输出层：416M 总/26M 激活的 MoE-Mamba 到 27M 总/激活的 Mamba 的目标 loss 用 46% 步数；表 2 四专家及单专家不达该目标，32 专家的改进同时改变总容量，不是固定驻留对照。未测同硬件墙钟、多卡路由与每 token 状态量，并未改变 Ch21 稀疏激活不等驻留、Ch22 状态表示不等权重容量的现有论证。

### [GPT-4V text-to-3D judge v1](https://arxiv.org/html/2401.04092v1)

§4–6、附录 B.2–B.3 分离输入 prompt 生成、固定渲染视图成对比较和 Elo 汇聚。表 1 看对 20 位图形/视觉研究生（每对每维三人评）的 Kendall 排名相关；表 2 看单对概率一致，不能互换。视角由评估者/开发者适配，prompt 与评分使用同系模型，不能把评分当几何真值或外推拍摄角度。Ch66 已拆开局部比较与全局排序校准，仅作 3D 可见性的案例。

### [EAT v1](https://arxiv.org/html/2401.03497v1)

§3.1.1、§4.1–4.3 用 teacher/student spectrogram 特征联合预测片段级目标和遮蔽帧的局部目标，轻 CNN decoder 主要服务训练；§4.3 说明全局目标权重存在任务取舍。表 1 的 AS-20K 为 40.2 mAP；表 2 EAT 10 epoch/4 RTX 3090、BEATs 和 Audio-MAE 使用不同 V100 集群及不同 epoch/监督/伪标条件，GPU 小时倍数不等同同硬件墙钟比。只报告声音分类能支持的目标组合，不外推生成质量、语音身份或生产吞吐。

### [DiarizationLM v1](https://arxiv.org/html/2401.03506v1)

§3 把已有 ASR 词及匿名说话轮次编码为文本，LLM 修订后把标签对齐回原 ASR（不是重写音频或词识别）。表 1 固定 USM/turn-to-diarize，Fisher/Callhome WDER 分别 5.32→3.94、7.72→5.33，ASR WER 15.48/15.36 不因标签修改而下降；表 2 用参考转写假定 WER=0，是另一协议。Fisher 训练、Callhome 外测仅两套电话语料；额外 LLM 和对齐成本未据此写部署收益或识别真实身份。

### [TextBind v4，R705](https://arxiv.org/html/2309.08637v4#S6.T5)

相对于 [v3 §6](https://arxiv.org/html/2309.08637v3#S6.T5)，v4 表 5 在 100 个随机样本上拆分四级人评：TextBind/LLaVA 的指令遵循 3.99/3.59、上下文理解 3.82/3.56，但信息量 3.72/3.78。表 6 在原 CLIP/LPIPS 对照上新增 FID，MIM 139.46、SD-XL 144.76，是分布层统计，不能当逐对正确性；表 7 新 MM-Vet 列 TextBind 19.4、LLaVA 23.4，混合训练 Mix 23.9 另作一个分母。由此可区别“更贴合指令”与“信息更丰富/通用图文问答更强”。图像生成设计及逐轮对照原版已有，不改变 Books 的表示机制。

### [SecFormer v2，R829](https://arxiv.org/html/2401.00793v2#S4.SS2)

[v1 §4.2](https://arxiv.org/html/2401.00793v1#S4.SS2) 的 erf 中段（±2.5）用 7 阶多项式；v2 §4.2.1 的中段缩至 ±1.7，用 7 项正弦 Fourier 近似，区间外饱和。LayerNorm 与 Softmax 小节换序，不能误报成三个算子都换方法。v2 表 4 中段测试区间 ±5 不是 v1 的 ±3，且不是 erf 的分段阈值；不能把两版误差均值当同分布。§5.1 同报三台 Tesla V100、CrypTen 半诚实框架，链路写法 10 Gb/s→10 GB/s，表 3 通信列也重标且数值不按统一常数换算。BERT Base 的表 3 total：SecFormer 20.462/19.513s，Puma 69.661/69.661s，MPCFormer 18.617/18.591s；选 Puma 或 MPCFormer 的比较结论不同，表 2 的选定 GLUE 任务质量还须分别对照。这是受限的防御性聚合证据；真实链路、同台架再测及两版可比性未证，需原始运行配置重开，不推安全保证或采用速度倍数。

### [TPC-ViT v2，R843](https://arxiv.org/pdf/2401.01470v2)

[v1 合订附录 §2](https://arxiv.org/html/2401.01470v1) 因公开吞吐条件无法复现，以 FLOPs 为主要效率证据。v2 PDF 的实验设置明确训练八张 A100、吞吐只测单张 A100 的 model forward 并有意排除 CPU/磁盘路径；不重计 pause/restart 设计。v2 说明所链[补充件](https://drive.google.com/file/d/15LhYlBdCXtompA0_TLAp_ZJb4_sq2N5V/view?usp=sharing)仅作旁证：ImageNet-1K 的 DeiT-B 原版/本法为 23,474/41,903 img/s、Top-1 均 81.8，同表 AViT-B 30,831 img/s。固定对照只支持该作者前向；batch、实际精度和服务并发未披露，不复原补件首公开，不折算整请求加速。

### [GOAT-Bench v2，R846](https://arxiv.org/html/2401.01523v2#S4.T2)

[v1](https://arxiv.org/html/2401.01523v1#S4.T2) 与 v2 Results 表 2 和 3 各列同样的 11 个具名模型，分数行未变；正文声明从 13 修到 11 才与实际模型分母相符。保这个防御性勘误，不从分数一般推出训练集无污染，不纳题样、操作或新实验。它改变引用口径，不改变 Books 的评估设计。

### [ChatGLM3 #717](https://github.com/zai-org/ChatGLM3/commit/fc2d7e9dae33c9a1abc8d1876fbbfd299301723a)

公开合入于 06:36:28Z。base/chat 两个 `finetune.py` 由把用户显式路径交给 Trainer，改为先扫描输出目录，再以参数非 `None` 决定是否尝试恢复最大数字编号；脚本默认开启不等于通过完整性校验。目录存在、名称可解析、恢复路径可用、以及 optimizer/scheduler/data 真实恢复是不同条件；这里没有 manifest，还在 POSIX demo 用反斜杠拼接路径。未做运行复现，不能承诺最后完整点。Ch35 已要求 loader 只接受验证并正式提交的 manifest，不能拿目录名替代。

### [llama.cpp #4742](https://github.com/ggml-org/llama.cpp/commit/8f900abfc09851e281bc9027e0ab2f16bf079b29)

公开合入于 07:58:55Z。确版 `ggml-cuda.cu` 用 shared-memory budget 选择留中间值或回退输出 scratch，规则列宽另有专门化；FP16 受 `GGML_CUDA_F16` 和设备目标条件约束，AMD HIP 保留 FP32。测试改为确定种子的多尺寸 NMSE；它不等于各长窗/不同后端数值验收。[作者 PR](https://github.com/ggml-org/llama.cpp/pull/4742) 的 softmax 局部约 2.4×，RTX 3090、llama 7B Q4_0 的 pp512 为 3462.88→3527.40 t/s，tg128 为 136.90→136.73 t/s；同 PR 的量化 PPL 小变化不是任意输入容差，未见生产并发或 SLO。Ch54 已区分每块可用容量、流量经过的内存层级和实际阶段关键路径，故不把此次局部优化写成新性能默认。

### [SPADE v1，N34](https://arxiv.org/html/2401.03038v1)

[2023-11-08 作者发布](https://www.langchain.com/blog/spade-automatically-digging-up-evals-based-on-prompt-refinements)已公开由 prompt 编辑生成候选断言，不作本窗首发。v1 §3 把真实失败覆盖、高质量样本被误拒和选用函数数量分开，覆盖/误拒由开发者标签与候选回放得到，互相蕴含的断言用于去冗余；运行异常按失败计会影响拒绝率。§4 测九个有版本历史的管道，八个公开；模板/历史真实但多数输入及标签经过构造。作者相对不建模断言互动的基线报告函数数少 14%、误拒少 21%，不是端到端延迟或任意输入的准确率。它只支持一次离线筛选；prompt/分布漂移、代码实际运行、额外 LLM 调用和审计成本另验，不把通过写成事实正确或自动部署门控。

### [中文字符级生成 v1，N238](https://arxiv.org/html/2401.03512v1)

§3 在明确保留的 1,000 词表项做字符读回探针，按共享字符排除相似训练项；探针不是诗格得分。§4 对 Qwen-Chat-7B 的输入词表去除含多个中文字符或中文与非中文混合的长 token，输出另以 logits mask 屏蔽这些 token，仍使用离散字符/字节单元，再做特定诗词微调。以相同任务数据补训的原 tokenizer 作对照：[确版 §4.2 的十格式结果表](https://arxiv.org/html/2401.03512v1#S4.T1)在 100 个关键词×10 个样式上给出 0.96/0.84（正文称 Table 2，HTML 显示 Table 1）；GPT-4 的 0.38 属另组。内容人评未见显著差别不等同综合语言质量相同。更细粒度改变生成步数和有效上下文，模板、训练干预与粒度也不完全独立；未见同延迟/显存对照，只报告格式敏感任务特例。

### [MAPF v1，N282](https://arxiv.org/html/2401.03630v1)

方法和失败分析：LLM 给出各步候选，外部规则 checker 验邻接和冲突；本步合法不证明打破对称、避免长等候或必达。表 1 的 step-by-step 版本在 8 个 agent 的空/房网格分别 100%/20%，迷宫上 2 个已为 0；表注每设置只用 5 个场景，不把各百分比外推或反算总体样本。表 2 房间中，GPT-4-8K 的 4-agent 全局观察/加单步合法信息为 20%/60%，GPT-4 Turbo 为 60%/80%；型号同时变化，不能把差异归因于窗长。成功情形中的重试次数不代表所有尝试成本，未在同预算加入低层 solver、外部记忆或全局搜索。Ch79 已明确局部验收条件与最终结果分责；这里只采用小网格负证据，不推真实任务或普遍规划上限。

### [MADRAL 复现 v1，N290](https://arxiv.org/html/2401.03648v1)

§§3–7 明确原 Google Shopping 的查询/商品都有属性、数据和代码未公开；重建用 MA-Amazon 仅商品有属性，测试约 8.9K 查询。表 1 的 NDCG@10：重建原方法 0.2086、双编码器 0.3148、加强版 0.3291，增强版也换了表示/融合，不能把总差值都归一处。表 2 固定 CLS-gating 的方法框架，显式 CLS/隐式 OTHER 为 0.3158/0.1809；不融合而仍学方面任务为 0.3172，说明“加入方面向量”不必然帮助匹配。表 3 另拆 extra embeddings 与内容前缀重用，图 4/表 4 显示属性预测与检索目标可异向。评估限公开替代数据、标注覆盖和索引设置；不声称推翻原私有对照或所有 dense retriever。

### [StepGame 勘误 v1，N410](https://arxiv.org/html/2401.03991v1)

旧生成器 214 个关系句模板有 14 个错，4 个在既有样本无法直接修，表 2 的 clean 1-hop/10-hop 受影响率 7.64%/54.29%，noise 为 20.43%/74.21%。这些是包含错误模板的样本比例，不是同样比例的模型误答。Methods、表 3–4 分离读出关系、ASP 消费和全程生成；已知模板的 Map+ASP 在作者修正集满分不是开放场景空间理解。旧 SOTA 用不同原料、GPT-4/ToT 与其他模型的子集规模及计划生成权限不一，不能当同分母排名。Ch66 已要求把输入构造、任务标签和测量路径纳入身份，不另写通用空间能力或确定性保证。

### [BitFit、Adapters 与全量微调 v1，N428](https://arxiv.org/html/2401.04051v1#S6)

§5.3–6/图 1–4 在单张 Tesla T4 的 BERT-Base 上按 CoLA/MRPC/STS-B 比较。先用 30/50/70/100% 训练数据看 15 epoch 曲线，再用 100% 数据、10 分钟（约 6–8 epoch，随任务变）测定时结果；训练参数少、稳定性、最佳点与墙钟性价比是不同指标。BitFit 在部分 CoLA 切片较强，作者在该实现未获 adapter 的稳定通用优势；并未给定统一显存峰值、不同模型或相同调参预算的排序，不改通用微调默认。

### [ReFusion v1，N21](https://arxiv.org/html/2401.02993v1#S5.T2)

§3 的句向量库离线构建，在线取 top-k 后直接融合到表示；reranker 调整近邻次序，ordered mask 可按表示维度保留不同数量的近邻。架构搜索在选定层模块处比较两种融合和原模块，不在每请求重搜完整模型。表 2 用 RoBERTa-large 的 QNLI 观察原模型、仅 reranker、ReFusion 65.0/68.8/73.0，同表 NAS+reranker 为 73.5，不能断言最终混合方案在每任务都优。§6 表 3 的 MPQA 文本 query/动态 hidden query 为 87.9/88.7，作者按训练迭代报 3.7s/108.2s；这不是服务延迟。离线索引、在线查库/搬运和任务架构搜索须分开计费。只报告有限 NLU 机制比较，不将“少拼接文本”等同资源净省。

### [Grimoire v1，N188](https://arxiv.org/html/2401.03385v1#S4.T1)

§3.4 和 §4.2：强模型 GPT-4-1106-preview 离线从分层训练示例编写文字准则，测试用 GPT-3.5-Turbo 消费；按 MPNet 相似度或训练的双塔分类器选准则，事后按任务挑最佳单准则不是同一个可运行选择器。表 1 在八个测试数据集上的实际行：零样本 70.43%，相似度 73.21%，分类器 73.82%；HSS-PG 的 `k=4,r=1.0` 为 75.15%，`r=0.5` 为 72.49%，不沿用正文对配置的混叙。表 2 的分类器相对 zero-shot +3.39 个百分点，事后 `Max(single)` 为 +7.21 个百分点；分类器在 SST5 52.23% 仍低于 zero-shot 的 53.87%。代表例选择、强模型生成、选择器训练及推理开销未在同预算配平，不写通用推理或线上净收益。

### [Multiscale AV Bottleneck v1，N423](https://arxiv.org/pdf/2401.04023v1)

§§3–4 的层级音频编码逐级降尺度，融合模块让瓶颈 tokens 依次从视频和音频读取；跨模态及模态内监督对比目标另影响性能。表 3 Video Only→完整 MMT 在 VGGSound Top-1 为 56.1→66.2，Kinetics-Sounds 为 91.6→92.3；同表去 MAT 的瓶颈对照在两个任务的相对方向并不一致，不能把总收益全给瓶颈。表 2 的 Epic-Kitchens-100 只音频 MAT/AST：46.2/131 GFLOPs、16.8/20.6 GB，显存对应 V100 上 batch 64/8，不能说同 batch 省显存 9.8× 或完整请求提速。只报告普通 AV 分类下的分支与训练损失对照。

### [Multichannel AV-wav2vec2 v1，C486](https://arxiv.org/html/2401.03468v1#Sx4.T3)

§方法与实验设置：多通道视听与单通道音频分支用同/跨通道对比目标，使同一语音内容在通道和噪声变化下形成可学习表征；训练中的模态/通道 dropout 不等同对任意缺失输入稳健。仅用 MISP2021-AVSR 预训练的表 3 在 C4 far-audio/far-video 下，从只用通道内损失的 73.12% CER 到联合目标的 70.65%，C1 为 44.68%→43.01%。这是同表消融，不拿表 2 加 900 小时的另一行，也不混表 4 分段评价或真实身份。只支持这套远场条件的识别改善，通道数量、位置、额外输入和部署成本须另验。日期限 [主类公告时间约束、当窗 DOI 和 CS Cross 实榜](../_sources/daily-20240110/AUTHOR_BOARD_INCREMENT.md)，不宣称主类整榜或其他制品首发。

### [Entity Resolution v1，N207](https://arxiv.org/html/2401.03426v1#S4.T6)

§III 从已有匹配器的候选划分与概率分布出发，以预算内预期熵降挑选要澄清的匹配问题，再用有误差的应答对划分重加权，而非直接提交一次合并。§IV-D 表 VI 的 accuracy：Base 与 1k/6 轮同为 0.4156，固定 5k 时 6→16 轮为 0.4182→0.4361。图 3–5 的熵/选问效率不是这张准确度表；答案能力、置信校准与候选划分漏召回也不由预算解决。仅报告数据决策原型；Ch27 的数据治理边界不因这组对照改写，不能充当个人识别、数据授权或生产合并证据。

### [SpeechAgents v1，N398](https://arxiv.org/html/2401.03945v1#S5.T1)

§4.1 让各角色保有自己的观察和轮次，把语音消息作为状态输入而不是从最终文本倒推谁看到了什么；§§5.1、6.1 将场景训练与一般语音对话训练分开比较。表 1 去混训→完整方法，合成多角色场景的平均 C/Q 为 4.0/3.8→4.1/3.8，而单列的一般语音能力为 1.0→3.9；级联 Speech-ChatGPT 的场景 C/Q 为 4.5/4.3。既不能拿一般能力的差额代替协作收益，也不能把这些合成任务写成人类沟通验证。仅报告；Ch82 已把消息通道与接收方兼容性分开，此切片不足以改变其采用条件。不采用个体身份或声音复刻结果。

### [IDoFew v1，N424](https://arxiv.org/html/2401.04025v1#S4.T4)

§3 第一轮对所选未标训练集聚类，利用其伪标签做中间训练；第二轮用前段结果重新表征并聚类，另控读入比例，之后才用人工标注样本微调。表 2 各对照的最终标签预算为 64；表 6 的 5%/10%/20% 只指第二轮，表 7 单独改变第一轮。表 4 三个 BERT 配置按原列 Be-SIB-KMeans / Be-SIB-SIB / Be-SIB-KMeans FT 顺序，Yahoo accuracy 为 54.26/46.24/52.54，AG News 为 81.42/81.84/84.64；不是三个不同 backbone，也没有一个配置在这两行都最优。仅报告；Ch27 已把分布和派生数据的选择分开，单一分类设定不足以改变训练配方。

### [StreamVC v1，C460](https://arxiv.org/html/2401.03078v1#S2.SS4)

§2.4 在普通端侧流式执行上区分两个等待来源：20ms 是进块节拍，60ms 是结构等待；单核 Pixel 7 用 XNNPACK 测得 10.8ms/chunk 平均推理，作者相加的 70.8ms 是该本地流水线估算，不是完整通话实测，也无尾部、网络或负载扩展。20ms 的节拍不能当作首个可交付输出延迟。仅报告延迟分账；Ch43 已区分部件时间和用户等待，不把该设备结果变成服务 SLO。不采专用音色生成过程或身份结论。[主类提交、登记和 CS Cross 的当窗组合](../_sources/daily-20240110/AUTHOR_BOARD_INCREMENT.md#末组归窗与正式停点) 不等于 Google Research 目录按日可查。

### [USM-SCD v3，R704](https://arxiv.org/html/2309.08023v3#S4.T3)

对读 [v2](https://arxiv.org/html/2309.08023v2#S4.T3) 和 v3 的 §4 同名 En-US-Eval 表 4。两行 WER（SCD loss / USM SCD）：CallHome 从 57.3/44.2 修为 33.0/18.6；pooled 从 34.3/21.6 修为 33.5/20.7。这是各列的确版替换；AMI/Fisher/ICSI 对应 WER 未变，DIHARD1、Inbound、Outbound 缺转写的 WER 仍空，轮次分割 precision/recall/F1 的行也未变。表 3 的多语切片不计入这次差分；不能从两版数值推断重跑、改善训练或纠错原因。仅报告；Ch66 的版本及评测切片身份已支持分别保存两版，不把此处 ASR WER 与 C490 的词归属或 C486 的远场 CER/分段 DER 拼成单一指标。

### [Concept-level Spurious Correlations v2，R756](https://arxiv.org/html/2311.08648v2#A2.T6)

对读 [v1 主体](https://arxiv.org/html/2311.08648v1#S5.T4) 与 v2 §2、§5 及附录 B 表 6–7：按概念有/无分开准确度，原有微调、ICL 和缓解设计不重计；v2 新增 Llama 2 的条件结果。表 6 原数据→构造相关性数据，Amazon Shoe Size 的 Acc@C 为 57.24→51.86、Bias@C 为 -1.46→-7.69；而 IMDB Comedy 的 Bias@C 为 1.23→0.40，Acc@C 为 97.55→97.19。表 7 中 Size 的上采样方案将绝对 Bias@C 由 1.46 降至 0.62，但 Acc@C 为 57.24→56.53，不能把条件准确与减偏当同一量。仅报告这一追加适用域；Ch66 的切片分账无需变更，相关性指标及有限数据干预不提供通用因果结论。

## 5. 缺口与下一步

- **首批已关闭：** [独立证据及 Books 回执](../_sources/daily-20240110/INDEPENDENT_EVIDENCE_FIRST.md) 覆盖 §3–4 的全部 17 个确版（14 标准、3 深入），复用 [首批准入](../_sources/daily-20240110/INDEPENDENT_FIRST.md) 的归窗结论，核过 Ch22、Ch49、Ch66 的相应段落；无需改书，不再重审本批。此回执不关闭 Replace、工程、来源或日级复核。
- **第二批已关闭：** [独立证据及 Books 回执](../_sources/daily-20240110/INDEPENDENT_EVIDENCE_SECOND.md) 覆盖 R705/R829/R843/R846、ChatGLM3 #717、llama.cpp #4742；不改首批，不重开此六项。R829 的真实链路单位仍只在有原始运行配置时定点重开。
- **主题补查第一组已关闭：** [独立证据回执](../_sources/daily-20240110/INDEPENDENT_TOPIC_EVIDENCE.md) 已核 N34/N238/N282/N290/N410/N428 的确版证据及 Books；N238 已按确版结果表锚区分编号，N178 已独立确认早发去重。不改原候选日期、不重开窗外日报。
- **主题补查余组已关闭：** N21/N188/N423/C486 的确版证据与 Books 判断见 [末组回执中的四项实读](../_sources/daily-20240110/INDEPENDENT_TOPIC_FINAL.md#已写入的四项)；C486 两处正文链接已改至实际表 3。
- **末组六项及原榜抽检已通过：** N207/N398/N424/C460 为 4 个标准，R704/R756 为 2 个针对受影响材料的深入修订；六项均为仅报告，不写 Books。见[独立正文投影及分层排除核查](../_sources/daily-20240110/INDEPENDENT_TOPIC_FINAL.md#作者投影与来源复核)，保留 R819 具名不收。
- **本窗终态保留：** N170 需同一 OpenReview 论坛的可定日公开全文、官方公开版次或等价同期回放；N252 需可定日的旧稿或同期发布记录，且含可对照的完整评估协议（已知旧项目/PR 只证此前公开的环境接口）。[具名原件与排除](../_sources/daily-20240110/AUTHOR_BOARD_INCREMENT.md#另组具名排除和日期待证) 不支持按本窗收录两家族。
- **本窗各站外部终态保留：** 缺失的历史日期切片及无法确认的公开事件逐行见 §2 与[恢复复查](../_sources/daily-20240110/AUTHOR_FOLLOWUP.md#终态保留复查)。Meta 的当日同版全文和 Seed 多语言缺页各自隔离：前者不使用后到附件的表/性能值，后者不从声明总数或终页判空。各保留项不用于正面证据、Books 或无遗漏断言；仅满足相应恢复条件才重开受影响行。腾讯混元独立按暂停处理。

## 6. 复核

复核者：本对话主协调者（非本日报作者）。

结论：通过

逐项对照 39 个具名家族的 §3–4、确版证据与 Books 判断，25 标准、14 深入，无共享书稿写入。复用 §5 所列前批独立结果；最后一组实际文本、引用更正和分层排除见[独立复核](../_sources/daily-20240110/INDEPENDENT_TOPIC_FINAL.md#作者投影与来源复核)。检查同期公告的三栏止点及实际机构来源范围，纠正 C486 的表链接、Meta 目录漏项和 Seed 的分页覆盖误判。Meta 当日完整原件、Seed 缺页及其余来源限制均按 §5 定点保留，不作正面采用或完备性结论。结构校验只核格式与可判定一致性，不替代本次语义复核。
