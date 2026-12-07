# Daily Research — 2024-03-17

**规范：** V3
**窗口：** 2024-03-16 ～ 2024-03-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:11:49+08:00

## 1. 结论

本窗入选两个独立材料家族，均完成标准审阅。Yi-9B-200K 的首日权重和位置参数与普通 Yi-9B 不同，不能把它们视为同一模型简单放宽输入上限；作者稍后披露的首版单点回读成绩也不等于有效窗口或部署容量。llama.cpp 在 Llama 构图路径引入由推理 context 持有的激活变换，底座权重不变不代表续写状态兼容。两例所揭示的长期约束已有 Books 正文覆盖，无书稿改动。

周六无 arXiv 常规公告，也没有查到本窗 arXiv DOI 登记；这不意味着周末无机构或代码发布。目录及授权覆盖的限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 和官方 RSS 本窗前后，03-13 新闻合作、03-18 三条客户案例；官方域补检 | 已检查 | 按可见日期切片，不作未归档文章全量断言 |
| SRC-ANTHROPIC | Research、Newsroom 及官方域 03-15～03-17 模型/系统近邻；Claude 3 Haiku 原发 03-13 | 已检查 | 当前入口非完整历史站点 |
| SRC-GOOGLE-AI | DeepMind Blog p8/p9 与 Google Research 3 月归档、2024 Publications 主题切片；SIMA 03-13、Cappy 03-14、ScreenAI 03-19 | 已检查 | 归档或发布博客日期不替代作者论文的首公开 |
| SRC-META-AI | FAIR Research 与 Meta AI Blog p8 的 03 月历史切片，SceneScript 03-20；官方域补检 | 已检查 | 只按可回指的官方材料判断 |
| SRC-QWEN | Blog 历史页 p8；核 02-04 Qwen1.5 与 03-28 Qwen1.5-MoE | 已检查 | 有界目录切片 |
| SRC-DEEPSEEK | 官网/News、API 更新和 DeepSeek-VL、DeepSeek-Math 作者原件定点 | 已检查 | 现行 API 更新不是早期研究全量档案 |
| SRC-MOONSHOT | Kimi Blog、平台变更与作者组织；本窗官方域补检 | 已检查 | 当前可见平台历史不连续，未以窗外产品报道替代技术原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不访问暂停、等价或不可分割材料 | 受阻 | 不作零命中判断，见 §5 |
| SRC-ZAI | 首查官方 Research；里程碑、首代 GLM-4 DevDay、作者组织和发布说明定点 | 已检查 | 按可见早期项目边界，不把后来的目录录入当作首发 |
| SRC-BYTEDANCE-SEED | Research/Public Papers 与官方组织；年度 API 英文实际可见论文 47/52、博客 2/31，中文回退亦不足 | 受阻 | 可见目录日不含 03-16；不可把截断差额当零，见 §5 |
| SRC-BAIDU-ERNIE | 技术博客、官方 ERNIE 仓库与作者 ERNIE 4.0 发布近邻 | 已检查 | 技术博客不覆盖全部早期历史 |
| SRC-XIAOMI-MIMO | 官网、首代作者项目与技术报告 v1 均定位到 2025 | 不适用 | 本窗该系列尚未上线 |
| SRC-MINIMAX | 中英文研究博客、Agent Tech Blog、作者 MiniMax-01 仓库和 abab6.5 官方 04-17 公告 | 已检查 | 有界作者材料，不作全部历史断言 |
| SRC-ARXIV | [官方榜历史切片和登记对照](../_sources/daily-20240317/DISCOVERY.md#arxiv-公告与登记交叉核验)：本窗抽查快照仍为周五榜；DataCite 本窗 0，周五/周一正控 869/882 | 已检查 | 没有例行新榜；不是外部发布或无时标异常事件的零命中保证 |
| SRC-LLAMA-CPP | [当窗默认分支](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-15&until=2024-03-17)核 8 条实际提交，有具体机制或纠错信号的核到源码和 PR | 已检查 | 静态审阅，不是运行时、性能或数值等价验收 |
| 表外：[01.AI](https://github.com/01-ai/Yi) | 当日作者发布、权重提交树、相邻短窗 checkpoint 配置，及随后补记的初版评价 | 已检查 | 作者 NIAH 集合指标不证明通用长文质量；后续权重不并入 |

[查询、停止点、时间对照与排除记录](../_sources/daily-20240317/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [01.AI Yi-9B-200K 首日公开权重](https://huggingface.co/01-ai/Yi-9B-200K/tree/133bf4f560192c621b21e2408889d7da6aec30a7) | 2024-03-16 | 头数和层数不变仍可有独立长窗 checkpoint 与 RoPE 契约；由此区分允许输入长度、同一模型状态是否可复用、实际回读质量。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 利用率](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)及[位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [llama.cpp #5970：推理 context 持有的激活变换](https://github.com/ggml-org/llama.cpp/commit/877b4d0c628cc70dddb5df72ed8fc14d126ca7e8) | 2024-03-16 | 同一底座权重可由不同推理 context 引用，仍产生不同的前向图状态；同权重和同 token 前缀不足以认证续写兼容。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42 请求恢复](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#恢复必须覆盖下一步会读取的状态) |

## 4. 证据与知识整合

### [01.AI Yi-9B-200K 首日公开权重](https://huggingface.co/01-ai/Yi-9B-200K/tree/133bf4f560192c621b21e2408889d7da6aec30a7)

[作者卡](https://huggingface.co/01-ai/Yi-9B-200K)明确列 03-16 发布；[提交记录](https://huggingface.co/api/models/01-ai/Yi-9B-200K/commits/main)分别记录 03-15 仓库初始化、03-16 10:08 北京时间首个权重提交和 03-16 16:39 当日最后一个可见合并。取该当日合并版的[配置](https://huggingface.co/01-ai/Yi-9B-200K/blob/133bf4f560192c621b21e2408889d7da6aec30a7/config.json)对比已有[普通 Yi-9B](https://huggingface.co/01-ai/Yi-9B/blob/f70a5ff8b2e51c5d5b20e649d7b5f4238ffe6d5b/config.json)：二者均 48 层、32 个 Q 头、4 个 KV 头、hidden size 4096，`rope_scaling` 均为 `null`；但配置上限为 4096 对 262144，RoPE 基数为 10000 对 10000000，且权重分片独立。262144 是配置值，不等于发布名的 200K、每个 runtime 的有效上限或总请求 SLO。所声明的 Transformers 4.37.2 的 [Llama 执行路径](https://github.com/huggingface/transformers/blob/v4.37.2/src/transformers/models/llama/modeling_llama.py#L396-L408)先旋转 K 再写进缓存；即使张量形状相容，也不能把按旧权重和旧位置规则生成的 KV 解释为新 checkpoint 的有效状态。这是代码约束下的推论，不是作者做过的缓存实验。

[03-18 作者变更日志首次回填](https://huggingface.co/01-ai/Yi-9B-200K/blob/ea0eedef9eb5ae7abe7a25a475f4b01773e5685e/CHANGELOG.md)把初版描述为使用 256K 上下文训练 6B tokens，列初版 Needle-in-a-Haystack recall 为 87.1%。首日实际有两次权重提交，两个展示版本的配置相同但分片对象不同；日志没有给评测 SHA，所以该数只作首日发行家族的回顾性单针证据，不绑定到某一构建，也不把 03-18 新权重的分数回填到 03-16。配置对照不是训练消融；没有同训练/测试条件下普通 9B 基线可据以归因 RoPE、长样本或训练预算各自收益，也不移植 34B 的回读结果。对该数的完整输入/输出组合、重复运行、实际执行精度、硬件、batch、concurrency 与 SLO 未披露；不将 BF16 配置当成评测运行精度或推理容量。Ch22 现已分别要求验证位置有效性、单点与多证据利用率，以及支付注意力和 KV 成本；这个早期实例不改变其设计取舍。

### [llama.cpp #5970：推理 context 持有的激活变换](https://github.com/ggml-org/llama.cpp/commit/877b4d0c628cc70dddb5df72ed8fc14d126ca7e8)

精确合入版 `877b4d0c628cc70dddb5df72ed8fc14d126ca7e8`。[Llama 构图](https://github.com/ggml-org/llama.cpp/blob/877b4d0c628cc70dddb5df72ed8fc14d126ca7e8/llama.cpp#L5959-L5971)在 block 残差合成后、向下一层交接前读取 context 自己的向量缓冲；[架构分派](https://github.com/ggml-org/llama.cpp/blob/877b4d0c628cc70dddb5df72ed8fc14d126ca7e8/llama.cpp#L8621-L8638)将其他架构送入各自构图路径。与未附带该状态的原图相比，变化发生在每次前向而不需要改写底座权重；成本含独立向量驻留及受影响 block 的附加操作。只判定这条 Llama 路径中的源码行为，不扩展到所有架构、后端或任务，也不采用行为示例当成质量、性能或安全证据。

[该版本状态序列化](https://github.com/ggml-org/llama.cpp/blob/877b4d0c628cc70dddb5df72ed8fc14d126ca7e8/llama.cpp#L13836-L13941)包含 RNG、logits、embeddings 与 KV 及序列信息，没有保存这个额外的前向缓冲。[变更实现](https://github.com/ggml-org/llama.cpp/blob/877b4d0c628cc70dddb5df72ed8fc14d126ca7e8/llama.cpp#L13559-L13592)也没有将现有 KV 一同作废或重算。于是静态推断是：若先前激活路径与恢复后的路径不同，后续层读到的旧 KV 可能与新图不一致；恢复资格需要验证完整配置身份，无法确认一致时应重建。这不是跨 context 复现实验或该版已有缓存隔离的声明。作者没有提供统一基准的 workload、输入输出长度、硬件、精度或并发/SLO；未运行同/异 context 对照。Ch42 已要求除权重和 KV 之外核全未来会读取的 graph-bound live state、兼容性失败时冷重建；该实例不需要第二份知识 owner。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- [Seed 官方目录](https://seed.bytedance.com/en/public_papers)：英文年度响应少于宣告总数，中文可见分页与总数也不相配。不能把不可见项目归为任一日；目录日尤其不等于论文或技术说明首公开日。恢复条件是作者可公开访问、带日期的完整早期目录/快照，或能确证 03-16 的具名作者研究原件；届时只重开 03-16 的 Seed 入口及涉项筛选。
- 用户暂停的腾讯混元源及 [OpenReview 来源组](https://openreview.net/)内已指定的单项排除：暂停内容、等价入口与不可分割材料均未访问，不将排除解释成科学、机制或来源结论。仅在用户明确恢复授权，且该来源或材料对本窗确有相关性与触发时，定点核原件和公开日期；不扩大本次扫描。

窗外路由，不阻塞本窗：[xAI Grok-1 权重原发](https://x.ai/news/grok-os)官方标记 03-17；[Yi-9B-200K 下一公开权重修订](https://huggingface.co/01-ai/Yi-9B-200K/commit/d9ebce912d51ad8c6837fbcf6aac3e2f2035c8e5)记录 03-18 04:18:12Z。仅在各自窗口重新判断是否达到重要发布或修订门槛，本窗不重排材料。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

独立核对周末公告与登记正对照、作者目录边界、同日八次合入的时区和代表性接口排除；两项候选分别核对 Yi 的精确权重与位置配置，以及 #5970 推理状态和序列化范围。保留「可接受长度不等于有效窗口」「相同权重不保证状态兼容」，不把后来新增的权重、命令用法或未运行的兼容性检查当成当窗结果。Ch22、Ch42 已覆盖，无 Books 改动。V3 单份与修改范围内空白检查通过；无运行或实验复现。
