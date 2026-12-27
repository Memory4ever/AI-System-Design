# 2023-06-26 Daily 独立复核回执

- 复核者：Codex 独立复核线程 `01a29bc9-62d7-70f3-a6b1-fe7ffaa97261`，不是报告或 [DISCOVERY](DISCOVERY.md) 作者。
- 实际检查日：2026-12-22（北京时间）；审阅 [Daily 正文](../../26/README.md) 的 2023-06-25 北京自然日，UTC `[2023-06-24T16:00:00Z, 2023-06-25T16:00:00Z)`。
- 结论：通过。只写验收记录，不接手候选、覆盖事实、证据或 Books 判断的实质撰写。

## 日期、准入和证据

- **首公开日。** 原始[作者公告补丁](https://github.com/zai-org/ChatGLM-6B/commit/977bcc6b23c6d85d81793b8bfe90e4bb10fffc25.patch)中新增正文明确写 2023-06-25 发布，与当日 +08:00 的补丁日期吻合。[主模型制品史](https://huggingface.co/api/models/zai-org/chatglm2-6b/commits/main)最早权重分片 `2023-06-24T17:01:07Z` 在北京已是 06-25，完整索引 `06:17:43Z`；[INT4 制品史](https://huggingface.co/api/models/zai-org/chatglm2-6b-int4/commits/main)权重为 `12:52:52Z`。制品时间只是交叉证据，不当作公开时刻；[初期树](https://huggingface.co/api/models/zai-org/chatglm2-6b/tree/90387f43bc1d74bf86dd9ceb6ea4f4e4fba8f913?recursive=false)实列七个分片和索引。首发一个家族，merge、INT4、demo 和 API 不重复计数。
- **确版执行。** [配置](https://huggingface.co/zai-org/chatglm2-6b/raw/90387f43bc1d74bf86dd9ceb6ea4f4e4fba8f913/config.json)和[实现](https://huggingface.co/zai-org/chatglm2-6b/blob/90387f43bc1d74bf86dd9ceb6ea4f4e4fba8f913/modeling_chatglm.py#L343-L414)锁定同一 `90387f4`。`SelfAttention.forward` 在 `use_cache=True` 时先拼接旧 K/V 并保存 `(key_layer, value_layer)`，K/V 各为 `[T,B,2,128]`；之后仅对 attention 局部变量 `unsqueeze → expand → contiguous → view`，将每组重复 16 份，形成 `[T,B,32,128]`，再调用 `core_attention`。`expand` 本身不是复制，`contiguous` 才物化这一路的展开；返回 cache 仍是两组。代码字段叫 multi-query，按今天的头数定义实际是 GQA。
- **证据边界。** `2 × 28 × 2 × 128 × 2 = 28,672 B = 28 KiB/token`；只把 `H_kv` 由 2 换为 32 的假想同构对照是 `458,752 B = 448 KiB/token`。这是 FP16 裸 KV 载荷的 16 倍比值，不包含拼接、临时展开、allocator、权重或工作区，也不等于第一代总显存、HBM 读流量或速度。同期[作者卡片](https://huggingface.co/zai-org/chatglm2-6b/blob/0ade0d38ac00258ae09450696315c2ff0b1faf12/README.md)与配置区分了 32K 配置、8K 对话训练和长文理解局限；未用作者速度或 INT4 容量作为 KV 分组的隔离因果证据。未下载权重、执行模型或复现 benchmark。
- **校准。** 复核全部拟入选项（1/1）。重要增量是有公开实现证明“驻留仍分组、消费时却会展开”，限该模型及该执行路径，保留 `2 + 2 + 2 = 6`、标准完成。核同窗 [demo 精度修订](https://github.com/zai-org/ChatGLM2-6B/commit/6fed3d4dc2.patch)、[INT 制品链接](https://github.com/zai-org/ChatGLM2-6B/commit/07957bacf8.patch)和 [API wrapper](https://github.com/zai-org/ChatGLM2-6B/commit/9edf43fa53.patch)：分别为移除演示端 BF16 转换、加入制品指针、封装已有生成接口，不改变所取 KV 机制。官方历史中后来的 [`use_cache=False` 修复](https://huggingface.co/zai-org/chatglm2-6b/commit/efb7a1e2e780cea5bc05829d511ddd67b0df3629)是窗外信号，处理的是禁用缓存时的生成输入切片，不否定所审启用缓存的前向路径；未将当前 README 后增的 32K 版倒归首发。

## 来源覆盖抽查与终态

- **arXiv。** 重取 DISCOVERY 所链 CDX：108 条，摘要组 105/3；复算两组、窗首/中/末共四个回放的 New/Cross/Replace 均为 `230/57/152`，有序 ID 指纹前缀 `e4b369ca9a9c4783`，皆为 06-23 旧榜。窗外 06-26 01:03:59Z 为 `180/45/135`、`1f2468841cbf758c`。同期官方名义规则周日 20:00 EDT 对应北京周一 08:00；同窗 `arxiv.content` 登记接口 `total=0`、无下一页。联合支持常规公告的周末边界，不证明未留档的个别事件不存在；旧榜和下批榜没有作为当日逐篇排除队列。
- **分层复取。** 对照全部 14 条日源的入口、停止点和处置；抽取可见月档/RSS 邻界、旧站回放、仓库日切片、年度分页及后设模型线。OpenAI RSS 最近前后为 06-13/28；Google 月档抽两张相关日期卡（06-23 缓存淘汰、06-27 前缀条件视觉），都在窗外。FAIR 重取三快照并比对六张同序卡，点检儿童绘图动画与手姿估计两张，历史版本记录非当窗，不能把策展抓取日当发表日。Qwen 抽主仓精确窗口，空数组只限该分支；Z.ai 复取两个仓日切片 2+6 条并核上述变更；MiMo 核发行人原件仅约束该模型线。没有重跑其余空仓、机构 CDX 或扩大至其他机构、周源和全量附件；暂停源未访问，未用 Catchup。
- **Seed 停点。** `x-tt-locale: US` 的 2023 英文论文分页复取 10+1，token `10 → 空`，ID 15（06-13）与 29（08-28）夹界；博客同年查询为空。不带 locale 的回空不能作为证据。[后存的旧年筛回放](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)解压后声明 12，实列同一 11 个 ID、无续页。差项身份和日期仍未知，落在 §2/§5 已隔离的 Seed 缺口；只在取得能列出第 12 项的原始记录或具名且可裁日的作者原件时重开该行，不把差项算作本窗命中或零命中。
- 无新增当窗候选或需补做的配置/证据工作；§2 的受阻行保持外部条件，不授予全覆盖，不作候选或 Books 的依据。

## Books

按 ROADMAP 查 `MODEL-MULTI-HEAD-ATTENTION` 和 `INFER-KV-CACHE`。[Ch15 的分组例](../../../../../books/part-02-model/15-multi-head-attention.md#一个-gqa-分组例子)已有 K/V 驻留随 `H_kv` 缩减而每个 Q 保留自己的权重分布、带宽取决于 kernel 实际复用的论证；[Ch45 的逻辑容量公式](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#逻辑-shape-与容量公式)明确排除临时工作区并区分裸载荷、峰值与实际流量。接受“已有覆盖”，这版历史执行例留在报告；无 Books 写入，无写后验收项。
