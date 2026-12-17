# 2023-08-21 Daily：发现与筛选

执行时间 2026-12-16T10:35:53+08:00，只取北京时间 2023-08-20，即 UTC `[2023-08-19T16:00:00Z, 2023-08-20T16:00:00Z)`。无已验收当日正文或既有候选可继承；不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230819&to=20230821&output=json&filter=statuscode:200&fl=timestamp,digest)。同期规则无美东周六 20:00 常规批次；当窗 DataCite registered 补检为 0，CS 原榜 CDX 查询未返回窗内捕获。08-17 延期批次按官方时刻落至北京时间 08-21，非本窗

[DataCite 同窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-08-19T16:00:00Z%20TO%202023-08-20T15:59:59Z%5D&page%5Bsize%5D=10)返回 total=0。CS 原榜预查询两侧定位到 08-18 的 08-17 邻批及 08-25 后续捕获，不纳入当日主题队列；正常发布规则与独立索引证据不足以排除临时事件。未用 Catchup。

## 具名筛选及复核样本

- 拟入 [llama.cpp #2677](https://github.com/ggml-org/llama.cpp/pull/2677)；见 §4。排除 [Qwen 日语 Tokenization Note](https://github.com/QwenLM/Qwen/commit/2f2ddeb581205c17080eb392641cfc13ebeafc0c.patch)：补文档说明字节级 BPE 和既有控制标记，无 tokenizer 实现变化，仍需抽核 FAQ/上一语言版本确认不新增有效限制。
- [GGUF #2398](https://github.com/ggml-org/llama.cpp/pull/2398)同日讨论明确提示转换和 tokenizer 仍在改，不按讨论日期归入主线制品。若要考虑单独 RFC 事件，先找带日期可复查的 spec 版本，证明新元数据契约已公开且可与后续 release 去重。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。08-20 独立 UTC 切片：Moonshot master 和 ERNIE release/v1.5 均为有效分支、空、无续页；ChatGLM2 main 同样为空。OpenAI 实际邻项 08-16、08-22。中文诸源按 08-20 日期与研究/架构/训练/推理做官方域补找，结果未给可核的当窗具名条目，未把当前入口当同期日档。

从[报告 §5](../../21/README.md#5-缺口与下一步)继续。

## 送审前补核

- CDX 精确 URL 查询 `from=20230819&to=20230821&limit=8&filter=statuscode:200&output=json`，对 Anthropic Research、DeepMind Blog、Google Publications、DeepSeek 官网、Moonshot 官网、智谱 Research、Seed Research、文心 Blog、MiniMax Blog 共 9 个路径，以及 arXiv `cs.CL/new`、`cs.LG/new`、`cs.CV/new` 三个切片，全部实取 `[]`。月档、原项目、有效分支和具名官网替代分别记录在 §2，不能把空的存档索引当“当窗没有任何发布”。
- Qwen 三个实际补丁分别只触及 [日语 tokenizer 说明](https://github.com/QwenLM/Qwen/commit/2f2ddeb581205c17080eb392641cfc13ebeafc0c.patch)、[日语 FAQ](https://github.com/QwenLM/Qwen/commit/7625bf9c8864504c1446b86be393186f6b287d47.patch)、[日语 README](https://github.com/QwenLM/Qwen/commit/d225cf9162ed48d5232d1b20986795ddd8123ca5.patch)；新语言版本不是模型行为改变的证据。百度 2023-08 变更档最接近 08-16 与 08-22，当前档无 08-20 行；这不等于研究档已取到。
- GGUF [上游开发讨论](https://github.com/ggml-org/llama.cpp/pull/2398)给出下游 [LocalAI #932](https://github.com/mudler/LocalAI/pull/932#event-10138418742) 这条独立公开事件。后者 08-20 合入独立固定版本的 gRPC backend；提供可选迁移路径，不等同上游格式本身已发布。就此一条定点纳入，不扩扫项目。两候选已有确切原件和作者侧 Books 比对，待独立校准、最终证据和整日结论。
