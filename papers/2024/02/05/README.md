# Daily Research — 2024-02-05

**规范：** V3
**窗口：** 2024-02-04 ～ 2024-02-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T15:38:00+08:00

## 1. 结论

本窗有 3 个候选家族：Qwen1.5 通过通用 Transformers 接口公开交付新模型；llama.cpp 的量化校准制品新增续跑与多文件导入，但不能把导入接口当统计合并；Vulkan 后端针对 Intel 修订 kernel 选择，并未开放外部异步传输接口。Books 两项已有覆盖、一项仅报告，无需改书。arXiv 周日实取的仍是 02-02 旧榜，下窗才有新常规公告。未恢复的机构档案不作零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)实取 1,441 个日期转北京时间，本窗 0，邻接 01-31、02-13 | 已检查 | 限可见 RSS 发布 |
| SRC-ANTHROPIC | 实读 [02-02 News](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)及 [02-05 Research](https://web.archive.org/web/20240205050027id_/https://www.anthropic.com/research)，两份可见研究最近为 01-14；正式域主题补检无可定日本期正文 | 受阻 | 未恢复本窗可定日原目录 |
| SRC-GOOGLE-AI | [二月官方 Blog](https://research.google/blog/2024/02/)与 [DeepMind P6](https://deepmind.google/research/publications/page/6/)可见日期夹在 02-02/02-06；[02-07 Pubs 快照](https://web.archive.org/web/20240207043104id_/https://research.google/pubs/)首屏缺日级字段 | 受阻 | 非博客及非精选论文日切片未恢复 |
| SRC-META-AI | [02-05 Research 原档](https://web.archive.org/web/20240205052550id_/https://ai.meta.com/research/)为旧作精选，定点补检未见当窗技术原件 | 受阻 | 不以精选代 FAIR 研究目录 |
| SRC-QWEN | [官方博客](https://qwenlm.github.io/blog/qwen1.5/)与 [RSS](https://qwenlm.github.io/blog/index.xml)绑定当窗 Qwen1.5；读 [早期博客](https://web.archive.org/web/20240205162344id_/https://qwenlm.github.io/blog/qwen1.5/)及两个公开权重的精确配置，按家族归并 | 已检查 | 限实际公告、目录和配置；不重写所有工件上传或可见史 |
| SRC-DEEPSEEK | [主站近档](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)为产品索引；[DeepSeek-Math 主线切片](https://github.com/deepseek-ai/DeepSeek-Math/commits/main/?since=2024-02-03&until=2024-02-05)当窗无记录，[早期权重记录](https://huggingface.co/deepseek-ai/deepseek-math-7b-base/commits/main)初始对象为北京时间 02-05 | 受阻 | 已核具名仓与权重，不代官网研究档，不挪用次日上传 |
| SRC-MOONSHOT | [同期近档](https://web.archive.org/web/20240131172124id_/https://kimi.moonshot.cn/)是产品页，平台 Blog 最早 2024-05-29 | 受阻 | 缺本窗技术公告或具名同期原稿 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查 | 受阻 | 仅用户明确恢复后重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)近档为 2026；[ChatGLM3 主线切片](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-02-03&until=2024-02-05)实返 3 条均为北京时间 02-05，窗内无 | 受阻 | 已核具名仓主线，缺 02-04 官方日目录或可定日具名原稿 |
| SRC-BYTEDANCE-SEED | [2024 官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)公开 US locale 三页 19/18/10，实返 47；02-04 准确夹在 01-19/02-23，博客可见项亦是窗外 | 受阻 | 论文 47/52 与博客可见数量均不足覆盖未返回实体 |
| SRC-BAIDU-ERNIE | [千帆产品变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)2024 年 02-02/02-05 夹定无条 | 受阻 | 缺早期技术博客或论文，不把产品变更表作全机构覆盖 |
| SRC-XIAOMI-MIMO | [小米公司披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首次开源 MiMo 为 2025-04 | 不适用 | 限注册项目 |
| SRC-MINIMAX | [中文末页 p9](https://www.minimaxi.com/api/news?page=9&locale=zh)五项，最早 2024-10-23 | 受阻 | 缺同期档案 |
| SRC-ARXIV | [当窗原榜](https://web.archive.org/web/20240204020310id_/https://arxiv.org/list/cs/new)三段均 Fri 02-02、379/49/215，有界排期和本窗 0 项 DOI 登记详见[原证](../_sources/daily-20240205/DISCOVERY.md#来源查询与停止位置) | 已检查 | 只覆盖可定日常规公告和登记；非例行修订若有原件仍可单独重开 |
| SRC-LLAMA-CPP | [主线截面](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-03&until=2024-02-05)首批 24 条跨窗，实际 6 条逐一读补丁；精确变更与排除见[原证](../_sources/daily-20240205/DISCOVERY.md#主线制品与作用边界) | 已检查 | 不扩查普通开发分支；没有构建/运行验证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen1.5 官方发布](https://qwenlm.github.io/blog/qwen1.5/) | 2024-02-04 | 跨训练制品与下游库原生加载，能验配置、词表、权重分别交付，非新 Attention 机制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 制品交接](../../../../books/part-04-training-system/35-checkpoint.md#格式转换与在线交接让目标消费者接收到同一候选) |
| [llama.cpp #5302：校准制品续算与多文件输入](https://github.com/ggml-org/llama.cpp/pull/5302) | 2024-02-04 | 把 collector 状态恢复与新 chunk 处理分开；同名项覆盖的实际语义限定多文件组合的有效性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 校准人口与重构目标](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替) |
| [llama.cpp #5301：Intel Vulkan 选择与校验](https://github.com/ggml-org/llama.cpp/pull/5301) | 2024-02-04 | [母事件 #2059](https://github.com/ggml-org/llama.cpp/pull/2059)的重要修订：Intel 改变 pipeline 资格、增加 dequant 诊断并保外部 async 兼容限制；不重复评分 | 深入完成 | 仅报告：特定后端/版本的选择与验证，不推广通用设备取舍 |

## 4. 证据与知识整合

### [Qwen1.5 官方发布](https://qwenlm.github.io/blog/qwen1.5/)

[当日 RSS 和早期博客](../_sources/daily-20240205/DISCOVERY.md#qwen-制品与版本)支持 02-04 发布、初始六档和 base/chat/量化交付；7B、72B 的精确配置中 `model_type=qwen2`，Q 与 KV head 数分别 32/32、64/64，两者为 MHA，位置上限字段为 32768 且未启用 sliding window。这不证明家族统一、训练覆盖或应用能利用 32K。精确配置提交早于发布不等于当时已经向公众交付；公告和早期留档证明的是该次公开发布。文章使用已知 DPO/PPO 方法，未披露足以隔离算法贡献的控制。72B-chat 的 MT-Bench 8.61（标准差 0.04，三个种子）是作者对该协议的报告，不是人评、部署基准或跨运行时一致性证据。已有 Ch35 分开验证 config/tokenizer、数值表示和目标 runtime，不加特例。

### [llama.cpp #5302：校准制品续算与多文件输入](https://github.com/ggml-org/llama.cpp/pull/5302)

[5ed26e1](https://github.com/ggml-org/llama.cpp/commit/5ed26e1fc9fab4ce96ecf2d84183fe45bdcab0d4.patch)读入口、同名 item 处理、保存与 chunk 边界：续算是在已有统计上继续收集，前缀位置由 chunk 参数另管，不是恢复一个完整训练状态；多文件路径同名项由后读文件覆盖数组与 `ncall`，不是加权汇总。这个版本不能保证不同分片、不同模型、重复样本或不连续语料的校准等价。已有 Ch49 要求固定校准数据身份、切片与样本及保留既有验证，精确历史工具行为放在报告。不处理外部不可信输入，不声称量化质量或训练效率实测。

### [llama.cpp #5301：Intel Vulkan 选择与校验](https://github.com/ggml-org/llama.cpp/pull/5301)

[e920ed3 精确实现](https://github.com/ggml-org/llama.cpp/blob/e920ed393d989ed35625ddaf182ebb52cda07fcd/ggml-vulkan.cpp#L1840-L1905)在这份 chooser 区别 Intel vendor 并派入小档，保留精度和布局分流。[反量化 shader](https://github.com/ggml-org/llama.cpp/blob/e920ed393d989ed35625ddaf182ebb52cda07fcd/ggml_vk_generate_shaders.py#L158-L200)部分中间值改用 float，并非关闭全部 FP16。对照测试的存在不等于确认 driver 根因或实际通过。[最终函数表](https://github.com/ggml-org/llama.cpp/blob/e920ed393d989ed35625ddaf182ebb52cda07fcd/ggml-vulkan.cpp#L4774-L4790)中三项异步 tensor 回调和 `synchronize` 均仍为 NULL，不能从内部传输实现或 PR 子提交推断已公开异步能力。未重跑 Intel GPU/driver 矩阵、反量化回归或端到端；原后端的设备适配修订不增订 Books。

其他四项见[独立首批](../_sources/daily-20240205/INDEPENDENT_FIRST.md#llamacpp66-精确版按机制分开)：#5309 修 Makefile 旗标传递，#5298 修影响 `_WIN32_WINNT` 的默认型别且 PR 记录了 MinGW/JNI 构建失败，均是具体工具链纠错，不独立推广为执行机制或 Books 增量；Nix 是既有后端的打包资格，#5310 仅打印版本。这四项没有历史运行基准。

## 5. 缺口与下一步

本窗无未处理的可执行事项。终态保留项：§2 所列机构日目录缺失，只在恢复 2024-02-04 当日切片、可定日具名一手正文，或 Seed 未返回的实体身份及公开日时定点重开对应来源。arXiv 仅在有具名、可确认的窗内非例行公告或修订时重开；不重扫旧榜。保留项不用于正面证据、Books 或无遗漏断言。暂停混元仅用户明确授权恢复。

窗外线索：DeepSeek-Math 的 02-05 资产按后窗核，对本日候选归属无影响。

## 6. 复核

复核者：Codex 续班对话（非本日作者）

结论：通过

复用首批，独立核对三家族的精确版本、六条官方主线及四类版本处置，并补核剩余机构停点。厘清首发制品、Intel Vulkan 外部回调与 Windows 构建纠错；未增候选、不迁日期。Ch35 与 Ch49 已承载两条通用约束，Intel Vulkan 仅报告；无需补写共享章。详见[独立回执](../_sources/daily-20240205/INDEPENDENT.md)。

机器校验：`python3 scripts/validate_research.py --report papers/2024/02/05/README.md` 通过（1 份 V3）；不代替语义复核。
