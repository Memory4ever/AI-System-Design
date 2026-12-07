# Daily Research — 2024-02-26

**规范：** V3
**窗口：** 2024-02-25 ～ 2024-02-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T15:20:00+08:00

## 1. 结论

当窗已找到 4 个可审的 llama.cpp 主线变化。两个并发问题发生在不同地方：处理完某个 embedding slot 后是否继续扫其余 slot，以及投递结果后是否唤醒等待它的线程。另有 StableLM 配置转译及 Android 目标 ABI 的修正。四项均按纠错要求深入审阅精确补丁，未运行历史测试。Books 三项已有覆盖、一项仅报告，无需改书。周日 arXiv 原件仍是周五旧榜；其余来源的外部限制单列，不作全覆盖断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实际解析 1,441 条带日期项，02-15/03-05 邻接，本窗零；当日论坛报障不是原始研究 | 已检查 | 限 RSS 与具名线索 |
| SRC-ANTHROPIC | 实读 [02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)、[02-29 News](https://web.archive.org/web/20240229121208id_/https://www.anthropic.com/news)和 [03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)，可见的最近研究条目为 01-14；未恢复 02-25 Research 原件 | 受阻 | 当窗同目录原件 |
| SRC-GOOGLE-AI | [Research 二月博客](https://research.google/blog/2024/02/)末条 02-22；[DeepMind P6](https://deepmind.google/research/publications/page/6/)本日 FLT 是 [旧作者稿](https://arxiv.org/abs/2302.01925v1)；[02-27 Pubs 回放](https://web.archive.org/web/20240227074426id_/https://research.google/pubs/)首屏不提供当窗逐项日期 | 受阻 | 普通论文库日切片 |
| SRC-META-AI | [02-23 Research 回放](https://web.archive.org/web/20240223003648id_/https://ai.meta.com/research/)实读旧作精选；已定位 [02-15 V-JEPA](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/) 为窗外 | 受阻 | FAIR 本窗可定日论文目录 |
| SRC-QWEN | [02-20 官方博客回放](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/)和 [03-06 回放](https://web.archive.org/web/20240306134117id_/https://qwenlm.github.io/blog/)首项均为 02-04 Qwen1.5 | 已检查 | 限可见博客，不外推未入目录渠道 |
| SRC-DEEPSEEK | [02-22 主站](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)是产品索引；API 403 后独立核对[公开 DeepSeek-Math 主线](https://github.com/deepseek-ai/DeepSeek-Math/commits/main/?since=2024-02-24&until=2024-02-26)无当窗记录，[较宽窗口](https://github.com/deepseek-ai/DeepSeek-Math/commits/main/?since=2024-02-01&until=2024-03-14)返回 9 条 | 受阻 | 指定仓主线已查，缺机构同期技术档案 |
| SRC-MOONSHOT | [Kimi 官方 Blog](https://platform.kimi.com/blog)带日期卡片最早 2024-05-29，近窗主站回放仅产品入口 | 受阻 | 官方同期技术发布原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查 | 受阻 | 仅用户明确恢复后重开 |
| SRC-ZAI | Research 近档为 2026；[同期主站](https://web.archive.org/web/20240223164144id_/https://www.zhipuai.cn/)为应用容器；API 403 后独立核对[公开 ChatGLM3 主线](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-02-24&until=2024-02-26)，9 条中 02-24/02-26 北京日邻接，当窗 0 | 受阻 | 指定仓主线已查，缺同期论文目录或具名一手版本 |
| SRC-BYTEDANCE-SEED | [官方 2024 年目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)用 US 语种头读 0/20/40 至末页；正反序及尾页复核合并仍 47 个唯一 ID，02-23/03-02 邻接；两语种博客可见项在窗外 | 受阻 | 声明 52 而实返 47；未返回论文及博客不能算已读 |
| SRC-BAIDU-ERNIE | [官方千帆更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 2024 年 02-05/02-27 邻接；旧技术博客不是可检索同期档案 | 受阻 | 产品更新表之外的早期技术原件 |
| SRC-XIAOMI-MIMO | [小米公司披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首次开源 MiMo 为 2025-04 | 不适用 | 仅该项目，不代小米其他研究 |
| SRC-MINIMAX | [中文 API p9](https://www.minimaxi.com/api/news?page=9&locale=zh)末页五项、最早 2024-10-23；Archive 近窗只定位到 2026 页面 | 受阻 | 未恢复同期主题正文 |
| SRC-ARXIV | [02-25 原件](https://web.archive.org/web/20240225020011id_/https://arxiv.org/list/cs/new)读到 02-23 旧榜 378/40/244，单页 662；02-26 原榜是下窗；[发现记录](../_sources/daily-20240226/DISCOVERY.md#arxiv本日观测的是旧公告)有 DataCite 本窗 0 | 已检查 | 覆盖常规 CS 公告和可见 DOI 登记，不据旧榜排除非例行修订 |
| SRC-LLAMA-CPP | [官方主线](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-24&until=2024-02-26)首批 25 条跨本窗两侧，7 条在窗均核精确补丁；不查开发支线 | 已检查 | 主线合入证据，未跑历史构建或服务评测 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #5699：embedding slot 完成不退出整轮](https://github.com/ggml-org/llama.cpp/pull/5699) | 2024-02-25 | 将本 slot 完成与整轮扫描结束分开，纠正其他已可推进请求被略过；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-CONTINUOUS-BATCHING` [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md#continuous-batching-的直觉) |
| [llama.cpp #5708：结果唤醒与分阶段监控](https://github.com/ggml-org/llama.cpp/pull/5708) | 2024-02-25 | 共享结果通知需要相关等待者重查自身谓词；同时同一路径的记录桶由快照任务重置，区分阶段指标与固定时间吞吐；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-MONITORING` [Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md#先定义目标再选择可测信号)，原版线程实现仅留本日报 |
| [llama.cpp #5703：StableLM 导出配置纠错](https://github.com/ggml-org/llama.cpp/pull/5703) | 2024-02-25 | 架构名和参数键变动会破坏导出或改变下游解释；把真实配置值写入 GGUF，而不是沿用旧常量；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#格式转换与在线交接让目标消费者接收到同一候选) |
| [llama.cpp #5702：Android armeabi-v7a 构建资格](https://github.com/ggml-org/llama.cpp/pull/5702) | 2024-02-25 | 将原合并的 armv7 FPU 选择拆成平台分支，修正此版本的目标 ABI 编译条件；2 + 1 + 2 = 5 | 深入完成 | 仅报告：版本相关的工具链兼容，不增添通用内核或推理机制 |

## 4. 证据与知识整合

### [llama.cpp #5699：embedding slot 完成不退出整轮](https://github.com/ggml-org/llama.cpp/pull/5699)

[主线补丁](https://github.com/ggml-org/llama.cpp/commit/9e359a4f47c1b2dceb99e29706c9f7403d32ab5e.patch) 于 02-24 18:16:04 UTC 合入。`update_slots` 原来发送 embedding、释放 slot 后 `return true`，使循环的余下 slot 本轮未处理；改 `continue` 后只跳过本 slot 的生成分支。原 [issue #5655](https://github.com/ggml-org/llama.cpp/issues/5655) 与 PR 开启早于本窗；本日记可落地主线修订，不把工单创建当作修复日。并行测试覆盖多 embedding 请求、兼容接口和多输入，但测试源码不证明同批混合生成、普遍公平性或 99 分位收益。Ch46 已明确区分退出单请求与整个可调度迭代，现有机制解释足够。

### [llama.cpp #5708：结果唤醒与分阶段监控](https://github.com/ggml-org/llama.cpp/pull/5708)

[主线补丁](https://github.com/ggml-org/llama.cpp/commit/d52d7819b8ced70c642a88a59da8c78208dc58ec.patch) 的 `utils.hpp` 将共享结果条件变量改为 `notify_all`，等待者仍按 task ID 查自己的结果。原 `notify_one` 可能唤醒不同任务的线程；扩大唤醒范围解决这个实现中的通知选择，不等于任务独享条件变量或无锁扩展。`server.cpp` 在 prompt 完毕、生成完成各更新对应计数；兼容监控接口默认关闭，启用后经已有队列取快照。快照任务写回前会重置阶段桶，包括其他复用同任务的相关查询；进程累计总量与阶段速率不同，后者分母是已记录的阶段耗时之和，不是固定抓取墙钟窗口或服务级 goodput。测试源码只支持解析和某类样本存在，并发唤醒与额外开销未做运行验证。Ch67 已要求先定义指标人口、时间分母及收集开销；不写旧实现细节进 Books。

### [llama.cpp #5703：StableLM 导出配置纠错](https://github.com/ggml-org/llama.cpp/pull/5703)

比对 [Stability AI 上游实变](https://huggingface.co/stabilityai/stablelm-zephyr-3b/commit/8b471c751c0e78cb46cf9f47738dd0eb45392071.diff)及 [llama.cpp 精确补丁](https://github.com/ggml-org/llama.cpp/commit/69917dfa55674c608360638bb4d6a12a315e2810.patch)。新 `StableLmForCausalLM` 加入转换器和 GGUF 架构对照，保留旧标识；旋转比例兼查 `partial_rotary_factor` / `rope_pct`，归一化 epsilon 从以前硬编码 `1e-5` 改为读取 `layer_norm_eps` / `norm_eps`。这能解释原本拒绝新名称，以及装载方可能错误解释配置的成因；并未修改权重、训练或证明固定输入 logits 等价，也不声称支持所有旧配置。Ch35 对配置、tokenizer 和目标表示的独立制品验收已覆盖此约束。

### [llama.cpp #5702：Android armeabi-v7a 构建资格](https://github.com/ggml-org/llama.cpp/pull/5702)

[精确补丁](https://github.com/ggml-org/llama.cpp/commit/12894088170f62e4cad4f8d6a3043c185b414bab.patch)只在 CMake `armv7` 路径区分 Android 和非 Android：Android FPU 标志改 `neon-vfpv4`，非 Android 的 `neon-fp-armv8` 不改，`armv8` 后续块只加注释。修正范围是该版本的编译目标，未在 NDK 版本或设备矩阵中实测。本次作为明确兼容性纠错做必要取证；没有新的运行时调度、数值或性能证据，不增订 Books。

分层排除和七项完整主线切片见[独立首批](../_sources/daily-20240226/INDEPENDENT_FIRST.md)：日志格式、枚举符号和 README 链接并非上述四个机制；未把同仓变化自动归为一个家族。

## 5. 缺口与下一步

本窗无未处理的可执行事项。以下为本窗终态保留项；达到相应条件后，按 §2 所列入口、[当日原始记录](../_sources/daily-20240226/DISCOVERY.md#续跑机构原件和停止位置)和[独立回执](../_sources/daily-20240226/INDEPENDENT.md)定点重开。保留项不用于正面证据、Books 或无遗漏断言。

- Anthropic、Google Research 普通论文库和 Meta FAIR：恢复限 2024-02-25 的有效目录、可定日的原始公告或具名一手版本后，只重开对应来源。已核的 News、博客、DeepMind FLT 和窗外稿不重跑。
- DeepSeek、Moonshot、智谱、百度 ERNIE、MiniMax：恢复同期官方主题档案、可定日技术正文或指向具名发布的官方版本记录后，只查受影响项。两个已核指定仓主线、千帆产品更新表和近窗产品页都不是机构研究档案。
- Seed：目录元数据与返回实体不一致。只在官方接口/原件提供未返回实体的身份及可判公开日，或出现具名的当窗官方技术稿时重开该项；不重扫已核的 47 条。腾讯混元只在用户明确恢复后重开。

窗外线索：#5691 为北京时间 02-26 04:12:24 的主线 KV 变化，在后继日报按其自身窗口审，不搬日。

## 6. 复核

复核者：Codex 续班对话（非本日作者）

结论：通过

复用[首批校准](../_sources/daily-20240226/INDEPENDENT_FIRST.md)，独立核对最终投影的四项证据、三个常规排除层、当日来源停点及 Books 处置。补核公开主线和 Seed 末页，确认未增加候选；保留未恢复的机构目录边界。三处 Books 现有论点与采用范围吻合，Android 工具链纠错只留日报，没有待落实的 Books 写入。详见[最终独立回执](../_sources/daily-20240226/INDEPENDENT.md)。

机器校验：`python3 scripts/validate_research.py --report papers/2024/02/26/README.md` 通过（1 份 V3）；仅是格式与一致性检查。
