# Daily Research — 2023-06-26

**规范：** V3
**窗口：** 2023-06-25 ～ 2023-06-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T21:24:00+08:00

## 1. 结论

ChatGLM2-6B 的作者发布日在窗内。确版代码说明较少 KV groups 能缩小常驻 cache，但分组 K/V 仍会在普通计算前展开，不能从存储量推得等比例速度。arXiv 本窗实际回放仍是周五旧公告。1 个候选家族完成标准审阅，Books 已有覆盖，无写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)1,481 条，窗口零；06-13 与 06-28 夹界，旧 Research 精确 CDX 空。 | 已检查 | 仅该日期目录与历史精确键，不代旧全站。 |
| SRC-ANTHROPIC | Research 精确 CDX 空，旧 News 原件回放 TLS。 | 受阻 | 需本窗同期研究目录或具名作者发布。 |
| SRC-GOOGLE-AI | [月档](https://research.google/blog/2023/06/)两页 12+4，06-23/27 夹界，另查 DeepMind 新闻时段。 | 受阻 | Publications 同窗精确键空，待同期有日书目。 |
| SRC-META-AI | FAIR 三次实际回放各六张同序正式研究卡，见[来源账](../_sources/daily-20230626/DISCOVERY.md#机构范围)。 | 受阻 | 仅检查实际策展原件，待可按日裁的独立出版目录。 |
| SRC-QWEN | 历史首页精确 CDX 空；Qwen/Qwen-VL 两 main 窗口过滤无提交。 | 受阻 | 需正式日档或确日作者制品。 |
| SRC-DEEPSEEK | 官网历史精确 CDX 空；DeepSeek-Coder main 日期切片为空。 | 受阻 | 需同期研究目录，仓库不是全源。 |
| SRC-MOONSHOT | Kimi Blog 历史精确 CDX 空；两个站点仓分支同窗无提交。 | 受阻 | 需同期技术记录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，无访问。 | 受阻 | 仅获授权后重开。 |
| SRC-ZAI | Research 精确 CDX 空；ChatGLM-6B 与 ChatGLM2-6B 两分支共 2+6 提交，已核作者实发与早期 HF 资产。 | 受阻 | ChatGLM2 具名事件可定日，仍缺完整历史 Research。 |
| SRC-BYTEDANCE-SEED | 英文论文年筛两页 10+1，博客年筛 0，06-13/08-28 夹界，旧论文精确 CDX 空。 | 受阻 | 当代目录不代同期完整记录，待可裁日原件。 |
| SRC-BAIDU-ERNIE | 中文技术博客精确 CDX 空，ERNIE develop 日期切片空。 | 受阻 | 待当期研究日志或作者技术原件。 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开放 MiMo 推理模型为 2025-04。 | 不适用 | 限该模型线。 |
| SRC-MINIMAX | 中文技术博客精确 CDX 空，MiniMax-01 main 日期切片为空。 | 受阻 | 需同期可裁日技术资料。 |
| SRC-ARXIV | [双摘要与窗口首末](../_sources/daily-20230626/DISCOVERY.md#已核原榜)均 06-23 旧榜 230/57/152；窗后 06-26 新榜实取 180/45/135；指定发行方同窗登记零。 | 已检查 | 限实际回放、周末规则与登记字段，不推所有发行方或个别修订。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM2-6B](https://github.com/zai-org/ChatGLM-6B#更新信息) | 2023-06-25 | 同期开放制品显示 KV 常驻分组与 attention 读取时展开可以同时存在；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 分组定义](../../../../books/part-02-model/15-multi-head-attention.md)；该早期执行例留在报告。 |

## 4. 证据与知识整合

### [ChatGLM2-6B](https://github.com/zai-org/ChatGLM-6B#更新信息)

作者当日发布记录和早版 [HF 制品树](https://huggingface.co/api/models/zai-org/chatglm2-6b/tree/90387f43bc1d74bf86dd9ceb6ea4f4e4fba8f913?recursive=false)互补；七个分片、索引、词表、配置和代码口径分开。配置 32 个 Query heads、2 个 KV heads，不是现代定义下只有 1 个 KV head 的 MQA。实际 forward 先缓存 2 组历史，再展开供旧 attention 路径读取。28 层、每 head 宽 128、FP16 且不计布局时为每 token 28 KiB 常驻，若构造同维度的 32 KV 对照则为 448 KiB；不等两代模型实测总显存比，更不等带宽或速度提升。32K 配置、8K 对话训练和长文本有效利用也各自验收。[确版及 Books 比较](../_sources/daily-20230626/DISCOVERY.md#chatglm2日期结构与实际执行)不采用缺可比负载的速度或 INT4 容量推广。

## 5. 缺口与下一步

- **外部终态保留项：** §2 尚缺的历史研究目录不用于正面证据、候选、Books 或无遗漏判断；仅取得本窗可裁日的独立书目或带日期作者原件后定点重开对应行，暂停源不恢复。Seed 差项的具体重开条件见[独立回执](../_sources/daily-20230626/INDEPENDENT_REVIEW.md#来源覆盖抽查与终态)。

## 6. 复核

复核者：Codex 独立复核线程 `01a29bc9-62d7-70f3-a6b1-fe7ffaa97261`（非报告作者）
结论：通过

见[独立复核回执](../_sources/daily-20230626/INDEPENDENT_REVIEW.md)。重核唯一候选的北京首发日、定版代码和 KV 裸载荷，读回 Ch15/Ch45 确认已有覆盖；审查 14 条来源处置并抽查原始停止点，同窗修订信号不改变采用命题。受阻来源保留 §5 边界，不计为零命中或完整覆盖。
