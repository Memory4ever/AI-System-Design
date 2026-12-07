# Daily Research — 2024-01-21

**规范：** V3
**窗口：** 2024-01-20 ～ 2024-01-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T16:39:00+08:00

## 1. 结论

本窗三项候选都涉及执行成本的边界：FastGen 披露变长合批时削减 KV 状态查询的调度开销；llama.cpp 显式区分 CPU KV 路径、KQV 运算位置和边界张量拷贝；训练示例去掉过早释放分配器的调用，不等最终内存管理修复。未复现作者曲线或运行历史二进制，不需改 Books。arXiv 窗内两次回放仍是 01-19 旧榜，不重计旧候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [原始 RSS](https://openai.com/news/rss.xml)转北京日期，01-16/01-25 邻接；[最接近的 Research 原档](https://web.archive.org/web/20240120161018id_/https://openai.com/research)在窗外，解压见 Research index | 已检查 | 只验可见 RSS 与 Research 近邻，不把窗外快照算本日 Research |
| SRC-ANTHROPIC | [01-20 News 原档](https://web.archive.org/web/20240120053220id_/https://www.anthropic.com/news)与[01-19 Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)，前者是普通 News 索引 | 受阻 | 缺同期可枚举技术研究目录 |
| SRC-GOOGLE-AI | [普通论文库后邻回放](https://web.archive.org/web/20240121034215id_/https://research.google/pubs/)、[DeepMind 索引 P7](https://deepmind.google/research/publications/page/7/)与[一月 Blog](https://research.google/blog/2024/01/)邻接目标范围 | 受阻 | 后窗精选不证明本日日级覆盖 |
| SRC-META-AI | [01-19 Research](https://web.archive.org/web/20240119022346id_/https://ai.meta.com/research/)为精选；工程博客仅定点补检 | 受阻 | 官方 FAIR 同期可定日清单 |
| SRC-QWEN | [历史博客](https://qwenlm.github.io/page/9/)邻接 01-23，[指定主仓](../_sources/daily-20240121/DISCOVERY.md#来源停止与工程差分)日期列表无项 | 已检查 | 限博客及所查主线 |
| SRC-DEEPSEEK | [DeepSeekMoE 日期切片](../_sources/daily-20240121/DISCOVERY.md#来源停止与工程差分)无条目，具名 R1 为 2025 事件 | 受阻 | 机构 2024 年同期技术目录 |
| SRC-MOONSHOT | [01-18 Kimi 历史页面](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)是展示容器；平台 Blog 未达本窗 | 受阻 | 同期公告或具名一手技术稿 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅获授权后重开 |
| SRC-ZAI | [Research 及 ChatGLM3 定点](../_sources/daily-20240121/DISCOVERY.md#来源停止与工程差分)，可见项目无当窗条目 | 受阻 | 缺同期 Research 目录 |
| SRC-BYTEDANCE-SEED | [可见年度论文/博客实体](../_sources/daily-20240121/DISCOVERY.md#来源停止与工程差分)，论文 47/52、近邻 01-19/02-23 | 受阻 | 少于声明数量，不能证缺失实体为零 |
| SRC-BAIDU-ERNIE | [千帆产品条目和 ERNIE 仓库](../_sources/daily-20240121/DISCOVERY.md#来源停止与工程差分)；产品表邻接 01-19、01-25 | 受阻 | 产品表不代历史技术博客 |
| SRC-XIAOMI-MIMO | [小米公开披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首次开源 MiMo 为 2025-04 | 不适用 | 无 |
| SRC-MINIMAX | [中文发布列表末页](https://www.minimaxi.com/api/news?page=9&locale=zh)最早 2024-10-23 | 受阻 | 日级官方历史档 |
| SRC-ARXIV | [01-20 两个不同时间的真实回放和后一日确认](../_sources/daily-20240121/DISCOVERY.md)，日标 01-19，311 New / 54 Cross / 215 Replace，未重入旧候选 | 已检查 | 限日常 CS 原榜，不作任意来源零发布断言 |
| SRC-LLAMA-CPP | [主线日期页](../_sources/daily-20240121/DISCOVERY.md#来源停止与工程差分)共 20 条，无下一页，6 个当窗 commit | 已检查 | 精确补丁静态审阅，无历史设备实测 |
| 表外：[DeepSpeed-FastGen](https://github.com/deepspeedai/DeepSpeed/tree/master/blogs/deepspeed-fastgen) | [精确文档与公开事件](../_sources/daily-20240121/INDEPENDENT.md#三项证据与-books)，同 SHA 的 PR 合入和主线公开推送均落窗，不重复 | 已检查 | 只核此次披露，不视为逐项功能均首次合入 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSpeed-FastGen：变长调度的 KV 查询开销](https://raw.githubusercontent.com/deepspeedai/DeepSpeed/79564203c66e90a95454315c4a3ac493f90f4066/blogs/deepspeed-fastgen/2024-01-19/README.md) | 2024-01-20 | 重要修订：对已公开的 SplitFuse 补充 decode-heavy 状态查询与 sampling 开销的版本差分；不重复评分 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 Host 调度开销预算](../../../../books/part-05-inference-system/56-inference-scheduling.md#gpu-调度之前host-control-plane-也要有容量合同) |
| [llama.cpp #5049：无 KV offload 时的 KQV 路径](https://github.com/ggml-org/llama.cpp/commit/6df465a91d402370bcba6676b19fad85b06ce7e0) | 2024-01-20 | 把特定 attention 图节点绑定到 CPU 并处理 split 的跨后端输入，区分位置和搬运；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 容量与 placement 分责](../../../../books/part-05-inference-system/54-gpu-memory.md#capacity-planning-与-placementprefetch-是两层问题) |
| [llama.cpp #5033：训练示例 allocator 生命周期](https://github.com/ggml-org/llama.cpp/commit/381ee195721d8e747ee31a60c0751822b3072f02) | 2024-01-20 | 从分配后立即释放改为不在四处提前销毁，暴露图对象和 allocator 生命周期边界；2 + 1 + 2 = 5 | 深入完成 | 仅报告：临时修正，非通用训练内存改造或泄漏完成修复 |

## 4. 证据与知识整合

### [DeepSpeed-FastGen：变长调度的 KV 查询开销](https://raw.githubusercontent.com/deepspeedai/DeepSpeed/79564203c66e90a95454315c4a3ac493f90f4066/blogs/deepspeed-fastgen/2024-01-19/README.md)

与[原项目披露](https://www.deepspeed.ai/2023/11/05/deepspeed-fastgen.html)对照，合批处理 prompt 与 decode 不是本窗新算法。固定稿 §§3–4 所引的 [DeepSpeed #4965](https://github.com/deepspeedai/DeepSpeed/pull/4965.patch) 与 [MII #377](https://github.com/deepspeedai/DeepSpeed-MII/pull/377.patch) 区分单 token 解码是否跨 KV 块，并在调度已验准后省掉提交时的重复查询；不是跳过容量准入。原图 Figs. 1–2 为 A100、Mixtral-8x7B-v0.1、persistent mode、TP=4，对比整版与 vLLM，在不同 prompt/生成长度组看 queries/s 与延迟；不是 KV 查询的单项消融。引言占位倍率不采，精度配平和尾延迟未证；KV margin 只缓解死锁。Ch56 已将请求状态、执行资源与 host 调度开销分账。

### [llama.cpp #5049：无 KV offload 时的 KQV 路径](https://github.com/ggml-org/llama.cpp/commit/6df465a91d402370bcba6676b19fad85b06ce7e0)

[补丁](https://github.com/ggml-org/llama.cpp/commit/6df465a91d402370bcba6676b19fad85b06ce7e0.patch)在关闭 `offload_kqv` 时将 `kqv_merged_cont` 绑定 CPU，按 Q/K/V、KV 写与注意力路径组织图；`wo` 投影在此边界之后。scheduler 对分配器不同的后端生成保留布局的输入副本，[同版调度执行](https://github.com/ggml-org/llama.cpp/blob/6df465a91d402370bcba6676b19fad85b06ce7e0/ggml-backend.c#L1312-L1333)仍可发起跨后端拷贝。不能从 KV 驻留位置推整个模型都在 CPU、零搬运或吞吐改善。Ch54 已区分容量、布局、消费与传输。

### [llama.cpp #5033：训练示例 allocator 生命周期](https://github.com/ggml-org/llama.cpp/commit/381ee195721d8e747ee31a60c0751822b3072f02)

[补丁](https://github.com/ggml-org/llama.cpp/commit/381ee195721d8e747ee31a60c0751822b3072f02.patch)实际删除四处 free，限 `train-text-from-scratch.cpp` 的模型、输入、测图和计算分支。上游标作临时修正；它没有增加新的最终释放点，不能据此承诺回收已完整、长期内存稳定或通用训练 allocator 正确。只留生命周期证据，不用单补丁归因任意运行失败。

## 5. 缺口与下一步

本窗终态保留项：§2 所欠同期来源，按各行实际缺口仅在取得可按日核验的技术目录或具名原件后重开；Seed 缺的是未返回实体及其可核公开日期。原榜以外的非例行公告若出现，只核对应身份和事件。以上不用于正面证据、Books 或无遗漏断言。混元只在用户授权后恢复。

## 6. 复核

复核者：Aquinas（非作者）

结论：通过

按 14 个每日来源及实际触发材料核停止点，仅复算旧榜日标、栏目和有序 ID，未重扫旧榜。FastGen 查同一 SHA 的 public 合入和推送、两张原始曲线及关联代码；精确补丁核 llama.cpp 两入选和四项排除。两项 Books 已有覆盖、一项仅报告，无必要写入。未实跑历史环境，未把外部缺档当全覆盖。详见[独立回执](../_sources/daily-20240121/INDEPENDENT.md)。

机器校验：V3 通过。
