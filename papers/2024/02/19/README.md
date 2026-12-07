# Daily Research — 2024-02-19

**规范：** V3
**窗口：** 2024-02-18 ～ 2024-02-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T14:52:45+08:00

## 1. 结论

本窗两项均通过独立复核，各 6 分。llama.cpp #5488 的位置与 mask 分工及三种编译配置的回退已深入核对，Ch45 已有覆盖；LMPC 已由同期公开推送绑定到首份作者 PDF，标准审阅完成，仅保留受限实验案例。#3952 核精确补丁后排除，两个当窗 arXiv 回放均只见旧榜。Books 无改动；无法恢复的历史来源仅按 §5 的实际边界保留。

## 2. 来源覆盖

实际入口、停止位置、排除与哈希见[发现记录](../_sources/daily-20240219/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [02-18 05:32:57Z Research 原样回放](https://web.archive.org/web/20240218053257id_/https://openai.com/research)首项 Sora 02-15；重算[官方 RSS](https://openai.com/news/rss.xml) 1,441 条，本窗 0 | 已检查 | 限可见 Research 索引与 RSS；不含未发布研究 |
| SRC-ANTHROPIC | [02-10 Research 原档](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)、[03-02 原档](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)各有 28 个唯一 `publishedOn`，最新 01-14；[02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)左邻 | 受阻 | 可见 Research 已夹定，News 及同期独立发布目录未复原 |
| SRC-GOOGLE-AI | DeepMind Publications 第 6 页当日唯一 LMPC 回源；二月官方博客无 02-18 项；[02-16 Pubs 原档](https://web.archive.org/web/20240216035518id_/https://research.google/pubs/)实读 15 张研究卡不带日级字段 | 受阻 | 缺可按日核的普通论文库切片，不影响 LMPC 定点证据 |
| SRC-META-AI | [02-17 Research 原档](https://web.archive.org/web/20240217053129id_/https://ai.meta.com/research/)为精选；V-JEPA 官方稿 02-15 在窗外 | 受阻 | 无同期完整 FAIR 日期切片 |
| SRC-QWEN | [官方历史博客第 8 页](https://qwenlm.github.io/blog/page/8/)的日期列表实际覆盖 02-18，无该日条目；Qwen1.5 原文标 02-04 | 已检查 | 限可见官方博客、具名回源 |
| SRC-DEEPSEEK | [02-22 主站原档](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)实读仅产品索引，具名 DeepSeekMath/LLM 稿不在本窗 | 受阻 | 无同期正式技术切片 |
| SRC-MOONSHOT | [02-20 早期站点](https://web.archive.org/web/20240220134923id_/https://kimi.moonshot.cn/)是产品入口，平台 Blog 末端未覆盖 02-18 | 受阻 | 无同期技术目录 |
| SRC-TENCENT-HUNYUAN | 按用户授权保持暂停，不查入口或等价材料 | 受阻 | 仅用户恢复时可重开 |
| SRC-ZAI | Research 近档为 2026；正式 release notes 与 GLM 主题定点 | 受阻 | 可读替代页偏后来，未恢复 Research 同期切片 |
| SRC-BYTEDANCE-SEED | [2024 US 公开论文分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)实际 19/18/10，47 条到终页、邻接 01-19/02-23；技术博客两语言可见项均窗外 | 受阻 | 论文实际 47/52，仍缺其余实体及早期独立发布 |
| SRC-BAIDU-ERNIE | [千帆官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)的 2024 年二月段，02-05/02-27 之间无条 | 受阻 | 仅产品更新表，原同期技术博客或论文未恢复 |
| SRC-XIAOMI-MIMO | 一季度法定披露证首个 MiMo 为 2025-04 | 不适用 | 该来源尚未存在 |
| SRC-MINIMAX | [中文 API p9](https://www.minimaxi.com/api/news?page=9&locale=zh)末页 5 项，最早 2024-10-23；现博客未及本窗 | 受阻 | 未恢复同期目录 |
| SRC-ARXIV | 05:02、05:48 UTC 当窗 cs 榜回放，实际 02-16 三段；DataCite 当窗无新登记，对 LMPC 单独核 DOI | 已检查 | 回放并非整日连续观测，不排除历史临时事件与站外首发 |
| SRC-LLAMA-CPP | 按需，目标时段主线第 1 页 4 条；精确 PR 和合入 patch | 已检查 | 非开发分支全量；未运行构建或模型 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #5488：ALiBi softmax 与逻辑位置](https://github.com/ggml-org/llama.cpp/pull/5488) | 2024-02-18 | 相对位置 bias 需要逻辑 token 位置而非物理槽编号；合入为多序列 KV cell 提供 `KQ_pos` 并显式保留部分后端的旧逻辑；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45：Eviction 与 Offload](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload) |
| [LMPC 作者首份公开稿](https://raw.githubusercontent.com/robot-teaching/robot-teaching.github.io/c92753a0edeb2049054bdca3182099d784b1f999/assets/lmpc.pdf) | 2024-02-18 | 将当次语言纠正和跨交互周期的反馈学习分开衡量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留受限实验及分母反例，不变更 Ch26 的跨周期学习判断 |

## 4. 证据与知识整合

### [llama.cpp #5488：ALiBi softmax 与逻辑位置](https://github.com/ggml-org/llama.cpp/pull/5488)

[精确合入](https://github.com/ggml-org/llama.cpp/commit/8f1be0d42f23016cb6819dbae01126699c4bd9bc)的 [输入构造](https://github.com/ggml-org/llama.cpp/blob/8f1be0d42f23016cb6819dbae01126699c4bd9bc/llama.cpp#L7510-L7547)沿当前 KV span 读取各 cell 的 `pos` 并写入 F32 `KQ_pos`。mask 则按 query 的序列身份与因果位置确定 cell 是否可见，两者不能互相代替。CPU、Metal、CUDA 的融合实现对可见列计算 scaled score 加 head slope 乘 key 的逻辑位置再归一化；固定 query/head 的相对位置公式中 query 项对整行是常数，softmax 不受该项影响。旧 `ggml_alibi` 路径按列索引生成 bias，适用于列与位置一致的布局，不能拿来证明交错 cell 下的同一语义。

必须保留的兼容反侧：[图构造分支](https://github.com/ggml-org/llama.cpp/blob/8f1be0d42f23016cb6819dbae01126699c4bd9bc/llama.cpp#L4824-L4844)在 Vulkan、Kompute、SYCL 编译宏下，对启用 ALiBi 的模型仍走 scale → 旧 ALiBi → mask → softmax；这与 PR 正文的 SYCL 勾选不同。融合需传递一个长度为活跃 KV span 的位置向量；[测试矩阵](https://github.com/ggml-org/llama.cpp/blob/8f1be0d42f23016cb6819dbae01126699c4bd9bc/tests/test-backend-ops.cpp#L2083-L2100)覆盖 F32、有无 mask/bias、两种 scale、邻近 shape 和 32 heads，但不是旧路径/新路径的端到端多序列对照。不引用性能数字，不把源码测试覆盖当作已运行通过。详细对照见[发现记录](../_sources/daily-20240219/DISCOVERY.md#作者续跑精确合入与反侧)。

窗外反证（不改本候选归属）：按 02-19 北京时间合入的 [#5574](https://github.com/ggml-org/llama.cpp/commit/3a9cb4ca6408c29423373dd6cd7aa78a58286c00) 暴露了 CUDA/Metal 无位置输入路径的 NaN 问题。融合接口的逻辑位置职责仍成立；原始合入不能据测试条目宣称无 bias 路径已正确。修订事件单列于 02-20 Daily。

Books 判为「已有覆盖」：`INFER-KV-CACHE` [Ch45 的 Eviction 与 Offload 段](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload)中，多段驻留例已限定按原逻辑位置和 causal 可见范围读取兼容 KV。该合入是历史实现与回退案例，没有对现有约束提出新的长期取舍；未改章。

### [LMPC 作者首份公开稿](https://raw.githubusercontent.com/robot-teaching/robot-teaching.github.io/c92753a0edeb2049054bdca3182099d784b1f999/assets/lmpc.pdf)

[档案中的 GitHub 公开事件](../_sources/daily-20240219/DISCOVERY.md#lmpc-日期重开公开-push-绑定精确正文)把作者仓库精确 commit 绑定到本窗，两个历史事件分片和 26 页作者 PDF 已由非作者独立核验。§III 区分当次会话用上下文响应纠正和跨会话通过训练改变策略；§IV 的实验涉及 35 位非专家、51 项训练任务与 27 项测试任务。训练数据全部采自模拟，评估也以模拟为主，实机仅有有限验证。

Table I/Fig. 5 在测试任务中，PaLM 2-S 与 LMPC-Rollouts 的整体成功率为 39.4% 与 66.3%；2.4 与 1.9 只统计成功会话的平均轮数，不等于整体人工负担或真实时延。LMPC-Skip 成功会话均值更低（1.6），整体成功率却低于 Rollouts；Table II 的人群条件对照有反退，不能将全部收益归因于保留中间失败交互。Table V 的第二轮训练相对第一轮在测试任务反退（Skip −4.7、Rollouts −1.9 个百分点），不能推断重复训练会单调改进。

Books 判为「仅报告」：`MULTIMODAL-EMBODIED-VLA` [示教与上下文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#demonstration-既是-context也可能成为-task-contract)和[版本循环](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#fleet-学习必须把部署干预与再部署组成版本循环)已区分当下反馈与跨任务学习；此稿补的是有限实验、不同分母和反退案例，不改变训练或物理安全规则。未改章，不记录操作步骤或执行代码。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 未恢复的同期技术目录、Seed 未返回的当期实体或非例行 arXiv 线索仅按[覆盖复核的真实边界](../_sources/daily-20240219/INDEPENDENT.md)记录。取得 2024-02-18 可定日的官方档、具名一手正文、缺失实体或独立公告才定点重开对应来源及受影响家族，以上不用于正面证据、Books 或无遗漏断言。
- **LMPC 日期已恢复：** Pages 的成功状态仅在需要证明 Pages 本身时才有必要；本窗采用 GitHub 公开 PushEvent 与作者 PDF，不再等待 Pages。02-20 arXiv v1 保留其公告日，已做同家族文本去重，不作为本窗正文来源。若出现公开事件/哈希冲突或更早完整原件，只重开 LMPC。
- **用户暂停：** 混元仅用户明确恢复后重开，不将暂停作为档案缺失的证明。

## 6. 复核

复核者：主协调者（非本日报作者）

结论：通过

[首批准入和证据](../_sources/daily-20240219/INDEPENDENT_FIRST.md)与[日级独立回执](../_sources/daily-20240219/INDEPENDENT.md)覆盖两个候选、四项主线切片、14 个每日来源及 1 个按需来源；补核博客、存档与产品目录停止位置，纠正首批回执的 Table V 定位，无新增 Books 写入。未核无关全文或未恢复渠道。
