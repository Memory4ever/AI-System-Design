# Daily Research — 2024-02-12

**规范：** V3
**窗口：** 2024-02-11 ～ 2024-02-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:36:48+08:00

## 1. 结论

2 个候选家族均已取证并独立复核：新 ARM MMLA 量化 GEMM 分支；既有 Vulkan matmul chooser 对 Apple 的正确性修订。字符串 bias 和 Llama 2 模板只接入既有能力，单独排除。Books 无改动。周日 arXiv 仍为周五榜；Chain-of-Table 的 02-11 页不证明新公开或修订。未做历史构建或跑分。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实取 1441 条，逐条换算北京时间后 2024 年 170 条，本窗 0；相邻日期 01-31、02-13，另核社区条目不是发布 | 已检查 | 限官方 RSS 所列发布；不声称全站无遗漏 |
| SRC-ANTHROPIC | [Research 年份参数](https://www.anthropic.com/research?year=2024)与 News 第 16 页仍无 2024；sitemap 只给 URL/修改时刻，Alignment archive 只覆盖子集 | 受阻 | 全研究目录的当窗快照 |
| SRC-GOOGLE-AI | [DeepMind 第 6 页](https://deepmind.google/research/publications/page/6/) 02-12→02-08 之间只有 02-11 Chain-of-Table，作者稿与登记归一月；Google Research Pubs 仅有年级筛选 | 受阻 | DeepMind 目录已查；Google Research 日级切片未恢复 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、Blog 14/15 页混排，定点公告及论文在窗外 | 受阻 | FAIR 本日主题目录 |
| SRC-QWEN | [旧 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)与 [官方 RSS](https://qwenlm.github.io/blog/index.xml)相符，RSS 共 44 条，02-04 到 03-28 夹定 | 已检查 | 无，限指定博客 |
| SRC-DEEPSEEK | DeepSeekMath 主线当窗首个返回页两条：Cog 封装和 README，均非新模型或执行机制 | 受阻 | 已核项目事件，官网本日目录未恢复 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)可见有日期的 26 项，最早为 2024-05-29；官方项目与 Mooncake v1 为窗外定位 | 受阻 | 公开博客没有覆盖到本窗 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户明确恢复时重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、发布说明未到同期，ChatGLM3 主线当窗为空 | 受阻 | 当窗官方 Research 切片 |
| SRC-BYTEDANCE-SEED | [Publications 公开年份 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=40&order_desc=true)按 0/20/40 至终页，US 可见 19/18/10 条；目标日两侧为 01-19、02-23 | 已检查 | 限当前公开 US 切片，元数据 52、实返 47；不覆盖未返回项和其他独立渠道 |
| SRC-BAIDU-ERNIE | [千帆官方变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 2024 年 2 月段，邻接 02-05 和 02-27 之间无条目；旧技术博客转当前产品、仓库为 4.5 | 受阻 | 只闭合产品变更表，不覆盖早期独立技术档案 |
| SRC-XIAOMI-MIMO | [小米 Q1 公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)定位技术线首开源在 2025-04 | 不适用 | 仅 MiMo 技术线 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog)各语种、Agent 入口未到同期；公司招股书列 abab6 在 1 月 | 受阻 | 当窗技术发布记录 |
| SRC-ARXIV | 两个周日捕获均为 Fri 02-09，三段 369/55/218，首尾 1–642；当窗 DataCite 0，[原件位置](../_sources/daily-20240212/DISCOVERY.md#续跑原件与判断) | 已检查 | 仅常规公告与登记 |
| SRC-LLAMA-CPP | [主线日期区间](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-10&until=2024-02-12)首个 HTML 批次 22 条，前沿 #5437、后沿 #5423 分别在窗外；与当窗 API 的 10 条相符，定点核母事件、合入和补丁 | 已检查 | 无来源缺口；未跑历史构建 |
| SRC-OPENREVIEW | 点查 [Chain-of-Table revisions](https://openreview.net/revisions?id=4L0xnS4GQM)，主页面挑战、v2 notes/edits 和 v1 note 为 403，v1 references 空；核 ICLR 正式稿与一月作者稿 | 受阻 | 无法核目录 02-11 是否对应另一个当日重要修订 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp ARM MMLA for quantized GEMM #4966](https://github.com/ggml-org/llama.cpp/pull/4966) | 2024-02-11 | 原 dot 路径每次处理一对行列，ARM MMLA 通过 vec-dot 步幅与输出成组契约，为相容格式和形状提供特化分支；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#计算量从哪里来)，按形状、精度与硬件验证，不能外推 TTFT |
| [llama.cpp Apple Vulkan matmul chooser #5412](https://github.com/ggml-org/llama.cpp/pull/5412) | 2024-02-11 | [既有 Vulkan 后端 #2059](https://github.com/ggml-org/llama.cpp/pull/2059)的重要修订：Apple vendor 改用 M 变体规避作者报告的 S/L 正确性问题；不重复评分 | 深入完成 | 仅报告：历史后端 dispatch 资格纠错，不改变通用 kernel 选择与设备验证规则 |

## 4. 证据与知识整合

### [llama.cpp ARM MMLA for quantized GEMM #4966](https://github.com/ggml-org/llama.cpp/pull/4966)

[a07d0fe 精确补丁](https://github.com/ggml-org/llama.cpp/commit/a07d0fee1f05c5c1dc49948ae1a3293db017275f.patch)在 `ggml-quants.c`、`ggml.c` 明确三种组合（Q8_0×Q8_0、Q4_0×Q8_0、Q4_1×Q8_1）、`__ARM_FEATURE_MATMUL_INT8` 与 2×2 输出；`nr0` 或 `ne11` 为奇数走 `nrc=1`。作者在 Graviton3 上报告相对默认 SDOT 的 prompt-eval 吞吐最高 1.5 倍；模型、量化配置逐项对应、线程、batch、输入长度和重复次数未披露，没有 Decode、并发或 SLO 测量。收益只能归于所报条件，不代表所有 ARM/量化或用户 TTFT。Ch43 的[执行顺序与布局](../../../../books/part-05-inference-system/43-prefill.md#不少算也能改变数据放置与执行顺序)已给出适配硬件与形状并保留通用 fallback 的原则。

### [llama.cpp Apple Vulkan matmul chooser #5412](https://github.com/ggml-org/llama.cpp/pull/5412)

母事件 #2059 于 UTC 2024-01-28 17:03:59 合入，[原实现 2307523](https://github.com/ggml-org/llama.cpp/blob/2307523d322af762ae06648b29ec5a9eb1c73032/ggml-vulkan.cpp#L1850)已有基于形状、精度、对齐等条件的 S/M/L chooser。[本窗 c88c74f 精确补丁](https://github.com/ggml-org/llama.cpp/commit/c88c74f967028ae3d5ebade40ae586d20a961abc.patch)由 vendor 分流：Apple 固定同一组 M-sized pipeline，但仍区分 F16/F32 与对齐路径。PR 报告 S/L 在 Apple GPU 不正常，未披露故障模式、对照或覆盖 GPU/驱动；补丁只证明此 chooser 对 Apple 选择 M，不证明所有 Apple Vulkan 路径修复、M 普遍更快或 Metal 行为改变。同一补丁的 AMD/Intel 分流也没有一般性能结论。与 [Ch49 候选 kernel 的资格与排序](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从候选-kernel-到带条件的成本模型)对照，这里移除本版本的两个不合格候选，只留下具体历史版本记录，不改 Books。

独立排除的 [#5003 和 #5425](../_sources/daily-20240212/DISCOVERY.md#候选家族纠偏与精确停止点)分别是 token bias 输入适配、既有聊天格式的配置接入，未改采样语义或生成机制。

## 5. 缺口与下一步

本窗终态保留项：§2 各受阻机构的原目录、邻接入口或定点 Git 历史已查到[列明的边界](../_sources/daily-20240212/DISCOVERY.md#续跑机构源窗停止与重开)，新增产品切片见[独立回执](../_sources/daily-20240212/INDEPENDENT.md)。仅取得可定日的 02-11 官方目录、Seed 未返回的同期公开条目或同日具名一手正文时，定点重开相应行及受影响准入。Chain-of-Table 一月作者稿不入当窗；取得带当窗公开日期的重要修订原件及可比较差异时定点重开，会议 PDF 不是该日期证据。以上不用于正面证据、Books 或无遗漏断言。混元仅用户明确恢复后重开。

窗外线索：BERT 功能主线记录 UTC 02-11 16:21:38，属后续来源窗；按其日级窗口复核，不阻塞本日。

## 6. 复核

复核者：主协调者（非本日报作者）

结论：通过

[独立回执](../_sources/daily-20240212/INDEPENDENT.md)复算来源窗口与实际停止位置，核两项候选、纠错归属、两项接口排除及三项普通样本；补千帆产品目录，不将缺失技术档案写成零。检查 Books 处置，无实际写入。V3 结构与一致性校验通过。
