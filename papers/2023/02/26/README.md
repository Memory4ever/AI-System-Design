# Daily Research — 2023-02-26

**规范：** V3
**窗口：** 2023-02-25 ～ 2023-02-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:08:00+08:00

## 1. 结论

本窗验收一项：Meta 官方 LLaMA 参考实现的仓库公开化。代码公开、取得权重和按原布局加载是三个不同条件。早期参考路径给出明确的 rank/shard 绑定，却不是成熟服务或任意布局转换的证据。论文正文的首公开日期与本次仓库事件分开，不作为本窗候选或知识证据。现有 Books 已覆盖原布局载入的限制，本次不改书。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,492 个时戳裁窗 0；AGI 治理公告不在目标窗 | 已检查 | 限现 RSS 覆盖 |
| SRC-ANTHROPIC | 旧 Research 同窗 CDX 空，Claude 具名原发在 03-14 | 受阻 | 需同期研究原件或具名原发 |
| SRC-GOOGLE-AI | [定窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-24T16%3A00%3A00Z&published-max=2023-02-25T16%3A00%3A00Z&max-results=50) 1 项 Spotlight 作者解读，与 2022 原稿相同机制；Pubs/DeepMind 历史检查另见发现记录 | 受阻 | Blog 可核，其余目录未取 |
| SRC-META-AI | Newsroom 定窗空；[具名论文、官方仓库](../_sources/daily-20230226/DISCOVERY.md#llama仓库事件与论文正文分开)分拆，仓库公开化有原始事件 | 受阻 | FAIR 一般档缺失；论文首公开不能精确归窗 |
| SRC-QWEN | [通义千问正式发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11 | 不适用 | 限目标路线 |
| SRC-DEEPSEEK | 同窗官网 CDX 空，近邻 02-01 不覆盖 | 受阻 | 缺同期原始 Research 目录 |
| SRC-MOONSHOT | [Kimi 官方组织](https://api.github.com/orgs/MoonshotAI)03-28 创建 | 不适用 | 仅项目路线 |
| SRC-TENCENT-HUNYUAN | 未访问，用户暂停 | 受阻 | 仅用户解除暂停后重开 |
| SRC-ZAI | GLM-130B 分支有界查询 200 空，现 Research 无同期原件 | 受阻 | 与完整机构题录分开 |
| SRC-BYTEDANCE-SEED | [当前年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类别终页均 0 | 已检查 | 不证明历史档完整 |
| SRC-BAIDU-ERNIE | ERNIE develop 当窗实际 200 空，Blog 无同期存档 | 受阻 | 具名分支不替机构目录 |
| SRC-XIAOMI-MIMO | [公开发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首代 2025 年 4 月 | 不适用 | 限 MiMo 路线 |
| SRC-MINIMAX | 中文 Blog 历史同窗 CDX 空；现目录不是同期档 | 受阻 | 缺具名或同期研究原件 |
| SRC-ARXIV | [当窗 CDX、近邻原榜、日历与登记](../_sources/daily-20230226/DISCOVERY.md#arxiv)；当窗无例行公告，后邻 02-27 批次不计当窗，精确登记 0 | 已检查 | 少量非例行事件若有具名线索仍需原证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LLaMA 参考推理代码的仓库公开化](https://github.com/meta-llama/llama/commit/1076b9c51c77ad06e9d7ba8a4c6df775741732bd) | 2023-02-25 | 代码公开后可检查按 rank 消费权重制品与 KV 状态的接口，权重取得仍须另授权；2+2+2=6 | 标准完成 | 已有覆盖 `TRAIN-CHECKPOINT` [第35章：原布局和 resharding](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难) |

## 4. 证据与知识整合

### [LLaMA 参考推理代码的仓库公开化](https://github.com/meta-llama/llama/commit/1076b9c51c77ad06e9d7ba8a4c6df775741732bd)

同仓的 GitHub 公开化事件落本窗；用 Git graph 与后继公开 fork 绑定到当时 root。更早关注事件不用于声称所有渠道的首次可见，也不能把提交时间当推送时间。README 的下载授权和加载路径分别成立：取得 tokenizer、配置和 checkpoint 后，各 rank 取一个已切分的文件，示例强制 world size 等于文件数；运行中每层各 rank 将该进程的本地 head K/V 追加到指定位置。代码路径可以检查，不等于相同模型在任意 rank 数可以重切、完整训练能恢复、或具备动态批处理及任何 SLO。

参考实现未提供这种部署性能或重新分片的受控对照。本次不复现或请求受权重访问限制的资产。Ch35 明确区分按原布局加载、按全局张量坐标重新切分与 weights-only 转换；这一早期实现仅给原布局绑定的历史例证，不需要改书。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- Meta LLaMA 同核心论文首公开日尚不能定位到北京时间一日。取得带真实发布戳的同版 PDF、第一方部署记录或可同日合围的公开原证才重开论文归属；博客被链接时间、论文题录的日期字段和代码仓公开化不替代它。现有候选日期保持原样。
- Anthropic Research、Google Pubs/DeepMind、FAIR 的其它研究、DeepSeek、Z.ai、ERNIE 和 MiniMax 的同期目录没有恢复。[当窗来源记录](../_sources/daily-20230226/DISCOVERY.md#机构日级扫描)分列已查与未取；取得缺口对应的可读目录或可核日期及版本的具名发布才定点重开，不使用这些限制支持正面结论或无遗漏。Hunyuan 继续暂停。

## 6. 复核

复核者：Pauli（本日非作者）

结论：通过

[独立记录](../_sources/daily-20230226/FINAL_INDEPENDENT.md)实核仓库事件、精确代码和同期公开 fork，覆盖原榜与机构分层抽样；补核 Spotlight 后发和 Meta 实际原题录，不将其视为本窗新增论文结果。V3 机械校验通过，未执行代码或请求受限模型权重。
