# Ch11 独立语义复核

日期：2026-11-17。Owner：`MODEL-TOKENIZER`。本次只写 `books/part-02-model/11-tokenizer.md` 与本记录；未改其他章节、State、todo、plan，未 stage/commit/push。

## 实读范围与结论

先完整读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅取顶部 Books 授权用于路由。当前章机制正文从开篇至小结逐段实读，包含固定分词、概率/计量、增量执行、多语言、词表搜索、联合迁移、byte/patch 与层级边界全部分支；不是标题、关键词或格式代替语义审阅。Ch10 末尾知识树交接与 Ch12 开篇至 lookup/梯度入口定点顺读。未使用既有作者收据、前序 Review notes 的通过结论替代本次判断。

本章主线可成立：开放词汇与计算粒度 → 固定 ID 与编码合同 → 序列/词表成本 → 事件与概率口径 → 执行优化或联合模型迁移。增量编码保 canonical 等价，动态分词/patch 改变模型接口，两者没有混写为同一兼容优化。研究分支正文包含操作对象、执行或训练机制、费用、直接反侧与旧方案回退，不只报论文结论。本次修正后，本章范围内未发现仍需阻断的语义缺口；此结论不扩大为全书、全论文核验或运行证明。

## 具体修复

1. BPE 原文解释了训练合并，却没有说明新文本怎样执行规则。补充当前可合并 pair 按既有 merge rank 处理，与重新统计请求频率、最长词表匹配区分。定点读取作者 primary 实现 `subword_nmt/apply_bpe.py`：rank 构造与 encode 中最小 rank/重叠处理；新增作者仓库来源链接。未扩展为所有 BPE 实现版本审计。
2. 首次使用 perplexity 时补其平均负对数概率取指数的含义；首次机制讨论 logits 时说明它是候选打分。系统尺寸处补 embedding/output projection 的最小定义，并分清全位置 logits shape 与生成时通常只需当前位置，不越界推导下一章向量机制。
3. BPB 使用前补 `L_bits=-Σ log2 p(zi|z<i)`、`BPB=L_bits/bytes` 与 token perplexity 的不同分母；保留原文统一 byte 分母仍不保证能力排名的边界。
4. 分词路径概率处补 `[ab]` 与 `[a,b]`、显式 EOS 的互斥事件示例。说明普通 token Transformer 在同字符边界的状态仍依赖不同 token 历史，因此不能直接继承 Unigram 或字符前缀模型的 DP 合并条件。

## 保全与验证

本轮快照：`/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/11-tokenizer.md`。修改前与该快照 SHA256 核同：`07861bf5ccfc667b0a1d9661d4ebec3b798fa6dffd10aedbdbe96dcc6ceed9c8`。

逐项读取本次与快照的完整 diff，修改为四处说明新增、两句前置定义扩展及相邻标点调整；未删原机制分支。对本轮快照的限定机械检查：元数据相等、28 个代码围栏且闭合、全部 HTML 来源/绑定标记同序、旧 Markdown 链接出现次数保留、Review notes 字节相等；正文没有需解析的本地 Markdown 链接。新增作者链接已实际读取对应 primary 代码。所有修改及直接上下文已实际读回，限定 `git diff --check` 通过。

最终正文 SHA256：`54c2f3088d0d628a147f108c23fb6f1c7341fddc82821e0e59672c0d3063c68b`。

限制：上述保全只相对于本轮快照。首轮完整旧稿已失，index 不能补成完整基线，故不认证首轮全无损。未重新审计本章所有历史论文/版本、未运行研究代码或复现实验，格式/链接/数量检查也不代替逐段语义判断。
