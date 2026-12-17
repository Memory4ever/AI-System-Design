# Daily Research — 2023-12-03

**规范：** V3
**窗口：** 2023-12-02 ～ 2023-12-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:47:12+08:00

## 1. 结论

两份同期 CS 榜仍列星期五批次，没有观察到另一个常规公告，不等于没有其他公开事件。本窗已审 1 个家族：AirLLM 2.0.0 把量化用在分片供给路径，而非让算子按原生 4/8 bit 执行；具体现有章节已覆盖这一取舍，独立证据复核同意不改 Books。DeepMind 的 IIA 目录日期未证明该窗首发。日级复核通过，尚不可恢复的来源边界单列 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [两侧同期 Research 实榜](../_sources/daily-20231203/DISCOVERY.md#机构历史入口收口) 的 20 条可见研究路由同序；API Changelog 前后条目 11-30/12-14 | 已检查 | 仅归档可见列表与该 API 表 |
| SRC-ANTHROPIC | Newsroom 的选定旧索引切片及官方 11-21/12-06/12-07 原件 | 受阻 | 只限可见切片；缺同期 Research 原件 |
| SRC-GOOGLE-AI | Google Research 月度 Blog、[本窗 Publications 实档](https://web.archive.org/web/20231202131547id_/https://research.google/pubs/)及其 15,142 条 JSON；DeepMind p8 与 IIA 精确榜 | 受阻 | Google 目录无可靠逐日公开字段；IIA 独立首发未证实 |
| SRC-META-AI | 归档第 8 页，11-30 与 12-04 相邻 | 已检查 | 仅归档公开范围 |
| SRC-QWEN | 原项目发布账和 72B、72B-Chat、Audio-Chat、VL-Chat 作者分发履历日切，无本窗变更 | 已检查 | 只限实际仓和指定制品 |
| SRC-DEEPSEEK | LLM 和 Coder 作者制品 [版本历史](../_sources/daily-20231203/DISCOVERY.md#机构历史入口收口) 与当期主题查，按主支相邻日期终止 | 已检查 | 两个具名模型主支，不等独立研究目录 |
| SRC-MOONSHOT | 官方平台自述 2024-01-31 才公测；另查产品历史域、官方 GitHub 和研究站 | 受阻 | 消费端 2023 原报告或有日期的历史发布表 |
| SRC-TENCENT-HUNYUAN | 既有暂停，不访问 | 受阻 | 仅获授权才重开 |
| SRC-ZAI | 研究首屏、[ChatGLM3-6B 主支](https://huggingface.co/THUDM/chatglm3-6b/commits/main) 相邻两日和 AlignBench 原榜 | 受阻 | 具名制品已判；缺旧 Research 日级目录 |
| SRC-BYTEDANCE-SEED | 官方年度 API 带 US locale 实返 11/12，日夹 11-29 与 12-04；CN 无文章列表 | 受阻 | 缺失对象及 CN／博客的同期题名和日期 |
| SRC-BAIDU-ERNIE | [千帆 2023-12 逐日表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 最早 12-07；另核文心 4.0 官方记录及旧版技术档 | 受阻 | 平台表已查，旧 ERNIE Research 日级档无法恢复 |
| SRC-XIAOMI-MIMO | [小米一季报](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 确认 MiMo 首个开源推理模型在 2025-04 介绍 | 不适用 | 仅指 MiMo 专属来源，不适用于所有小米 AI 工作 |
| SRC-MINIMAX | 中文/英语站定点及[公司披露里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212) 相邻 2023-11 / 2024-01 | 受阻 | 月级里程碑不等同日级 Research |
| SRC-ARXIV | [两份同期三栏和具名例外](../_sources/daily-20231203/DISCOVERY.md#arxiv同期实榜无新常规批次) | 已检查 | 只对约定主题、常规 CS 公告与具名例外 |
| 表外：[AirLLM](https://github.com/lyogavin/airllm) | [2.0.0 工件记录](https://pypi.org/pypi/airllm/2.0.0/json)、精确 wheel，前后发布批次分开 | 已检查 | 未找到可支持作者倍率的同配置对照 |

## 3. 候选与判断

首批见[独立准入校准](../_sources/daily-20231203/CALIBRATION.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AirLLM 2.0.0](https://pypi.org/project/airllm/2.0.0/) | 2023-12-02 | 以压缩的权重分片供给逐层执行、在 CUDA 重构计算表示，分开压缩供给与低比特计算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY`，[Ch54 的慢层等待与预取边界](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) |

## 4. 证据与知识整合

### [AirLLM 2.0.0](https://pypi.org/project/airllm/2.0.0/)

[精确工件记录及静态读点](../_sources/daily-20231203/DISCOVERY.md#airllm-200-精确工件)：`compress_layer_state_dict` 和 `split_and_save_layers` 保存逐层量化 payload 和状态；`load_layer` 在 CPU 读取 `.safetensors`，再将压缩数据搬到 CUDA 解量化，`move_layer_to_device` 以运行 dtype 安装，随后 `forward` 计算。无压缩分支提供同路径的实现对照，不提供配对性能测量。压缩可减少供给字节但引入量化/重构与临时状态，不能由位宽推导吞吐、质量或最低显存。作者 `3×` 未同时绑定模型、GPU/存储、序列长度、batch 与同质量对照，未采用；本次只静态核验，未安装或运行。

Ch54 把 CPU/SSD 扩容与显式等待、读取窗口和临时 buffer 区分，且区分了“少读字节”与请求时延；[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#冷启动的执行计划要包含加载和解包) 另已有储存位宽低于计算位宽、转换成本要付费的具体分支。AirLLM 是 2023 年公开实现实例，未改变这条设计判断或提供新的可比因果结果，不改书。

## 5. 缺口与下一步

以下外部缺口为本窗终态保留项，不支持正面证据、Books 或无遗漏断言；仅在取得指定材料后定点重开。

- 无剩余可执行项。AirLLM 实现与已有覆盖取得[独立证据复核](../_sources/daily-20231203/EVIDENCE_REVIEW.md)；若有同模型、GPU/存储、负载、质量目标下的 2.0.0 压缩/无压缩测试，只定点重开性能判断，不以作者倍率支持 Books。
- 隔离：[IIA 原目录](https://deepmind.google/research/publications/63806/) 标 12-02，但现有确证是 12-05 arXiv 公告。只在找到本窗实发的独立作者原稿或同期页面公开证据后重开首公开判断，不改 arXiv 事件归属。
- 隔离：本窗 [历史入口补检](../_sources/daily-20231203/DISCOVERY.md#机构历史入口收口) 的内容边界不用于候选、Books 或“不漏”结论。Google 需日级日期字段或有日期的作者正文，不重查同哈希年度目录；Moonshot 缺 2023 消费端原发目录，Seed 缺一条年度对象的题名/日期与同期 CN／博客，Baidu 缺独立于千帆表的旧 ERNIE 研究日级档；Anthropic、智谱、MiniMax 只覆盖可见索引切片或具名制品/里程碑。取得该窗对应官方快照、同版作者初发或有题名及日期的归档后，只重开相应来源；腾讯混元继续既有暂停，不访问，须明确授权才恢复。

## 6. 复核

复核者：Codex 01a25b22-1b90-7ee0-b169-d41976d98a09，非本日报作者。
结论：通过

独立重放两份 696 条旧常规榜、复算本窗登记、定位 IIA 公开归属。复用 1/1 候选的[独立证据与 Books 复核](../_sources/daily-20231203/EVIDENCE_REVIEW.md)，确认只采用分片供给与重构的实现事实，无性能外推或书稿改动。机构抽查补正 Google 当窗目录、Seed 可见条目和 Qwen 作者制品；未把窄范围变成全站结果。具体样本、停止位置及复核边界见[独立日级验收记录](../_sources/daily-20231203/REVIEW.md)。
