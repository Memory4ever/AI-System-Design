# Daily Research — 2025-03-03

**规范：** V3
**窗口：** 2025-03-02 ～ 2025-03-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:13:35+08:00

## 1. 结论

本窗确认 1 个候选家族，Wan2.1GP v1 已完成标准审阅，并核对了同日的 RIFLEx 接入。它提供了按组件配置显存驻留的早期可查实现，但不足以证明普遍省一半显存或质量不变。长期设计判断已有 Books 覆盖，无新增书稿。arXiv 无例行公告由同期规则和原榜互证；历史目录缺口仍单列，不据此声称零遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 15–17 页、RSS](../_sources/daily-20250303/SOURCES_A.md#机构-a-查询与停止)，相关窗界 03-10／02-27、03-04／02-28 | 已检查 | 无窗内技术候选 |
| SRC-ANTHROPIC | [Research 第 7 批、Engineering/Alignment 第 2 批、News 第 9 批及 API release notes](../_sources/daily-20250303/SOURCES_A.md#机构-a-查询与停止) | 已检查 | 官方可见日期跨过窗口；月档具名材料均在 2 月 |
| SRC-GOOGLE-AI | [DeepMind p3、Google Blog 2/3 月和按主题 Publications 分页](../_sources/daily-20250303/SOURCES_A.md#机构-a-查询与停止) | 受阻 | DeepMind 与 Blog 已查；Google Research 年目录不支持历史日级筛选 |
| SRC-META-AI | [替代官方 Publications p9/10、Blog p5/6](../_sources/daily-20250303/SOURCES_A.md#机构-a-查询与停止) | 已检查 | 按当前筛选与当期区判断，不拿旧直达路由、推荐混排或 02-28 同核重发当窗口新事件 |
| SRC-QWEN | [Blog 第 3 页](../_sources/daily-20250303/SOURCES_A.md#机构-a-查询与停止) 03-06／02-25 | 已检查 | 无窗内官方模型发布 |
| SRC-DEEPSEEK | [Open Infra Index 与作者 #51／#52、API 更新](../_sources/daily-20250303/SOURCES_A.md#机构-a-查询与停止) | 已检查 | Day 6 03-01 首公开；03-02 转载不重收 |
| SRC-MOONSHOT | [Blog 03-03／02-19、changelog、作者仓库](../_sources/daily-20250303/SOURCES_B.md#来源覆盖与停止点) | 已检查 | Moonlight 具体版本和公开渠道分开；无本窗确认正项 |
| SRC-TENCENT-HUNYUAN | 按用户要求停查，未访问或找替代 | 受阻 | 解停后定点重开 |
| SRC-ZAI | [Research 第 2 页终点、旧快照、官仓与发布说明](../_sources/daily-20250303/SOURCES_B.md#来源覆盖与停止点) | 受阻 | 早期研究日档未恢复。CogView4 具名原件窗后 |
| SRC-BYTEDANCE-SEED | [论文偏移 60/80、英中博客历史分页、相关官方项目](../_sources/daily-20250303/SOURCES_B.md#来源覆盖与停止点) | 已检查 | 当窗目录不含新项；Babel Tower 正好在窗口右边界外 |
| SRC-BAIDU-ERNIE | [研究列表、旧博客快照、官仓与近邻公告](../_sources/daily-20250303/SOURCES_B.md#来源覆盖与停止点) | 受阻 | 旧站日档缺失；03-16 具名发布不回填 |
| SRC-XIAOMI-MIMO | [小米披露、首代项目和权重历史](../_sources/daily-20250303/SOURCES_B.md#来源覆盖与停止点)相互印证：注册的 MiMo 公共模型研究线 2025 年 4 月才出现 | 不适用 | 无 |
| SRC-MINIMAX | [英中 Blog、Agent Tech、旧官网原件、作者仓库](../_sources/daily-20250303/SOURCES_B.md#来源覆盖与停止点) | 受阻 | 未恢复本窗早期活动流；Director 03-03 只作相邻界 |
| SRC-ARXIV | [同期公告规则和 5 个历史原榜实取](../_sources/daily-20250303/SOURCES_A.md#arxiv-归属与实际停止) | 已检查 | 本窗没有例行公告；不以提交时间或相邻日宽榜充数 |
| SRC-OPENREVIEW | [仅具名 TC-MoE、FlexPrefill、Babel Tower 的相关会议记录](../_sources/daily-20250303/SOURCES_B.md#首批拟入与代表排除) | 已检查 | 取公开记录所具日期字段判断本窗，不扫会议全年 |
| 表外：[WanGP](https://github.com/deepbeepmeep/WanGP) | [公开事件、精确提交和停止点](../_sources/daily-20250303/SOURCES_A.md#表外与代表排除)；北京 11:06 v1、23:47 RIFLEx 接入 | 已检查 | 已绑定本窗原件；未把 README 标签或窗后 issue 当发布依据 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Wan2.1GP v1](https://raw.githubusercontent.com/deepbeepmeep/WanGP/18940291d4cc9f295d5abbb983d0e62329925624/gradio_server.py#L424) | 2025-03-02 | 将 Wan 单卡生成从去噪器整件搬入改成可配置的组件驻留，迫使容量评估区分去噪与解码；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 固定、动态与瞬时占用](../../../../books/part-05-inference-system/54-gpu-memory.md#固定动态与瞬时占用) |

## 4. 证据与知识整合

### [Wan2.1GP v1](https://raw.githubusercontent.com/deepbeepmeep/WanGP/18940291d4cc9f295d5abbb983d0e62329925624/gradio_server.py#L424)

对照精确[父版 I2V 循环](https://raw.githubusercontent.com/deepbeepmeep/WanGP/6797c48002e977f2bc98ec4da1930f4cd46181a6/wan/image2video.py#L295)，去噪前要把 denoiser 整体转到 GPU，配置 offload 时在循环后移回主机。v1 的加载器给 I2V/T2V pipeline 调用 MMGP 3.2.1 的 profile；profile 2/4 给 Transformer 和默认组件传不同预算。它核实了驻留策略被接入，而非 MMGP 是这次发明。把权重从持续占用 HBM 改成按工作阶段供给，会增加对主机 RAM、传输链路和同步的依赖；[作者 v1 界面](https://raw.githubusercontent.com/deepbeepmeep/WanGP/18940291d4cc9f295d5abbb983d0e62329925624/gradio_server.py#L947)也将 VAE 的瞬时压力与主体生成区分。

作者列有 3090/4090、两档模型、分辨率与帧数示例，但没有在这些示例旁披露一组固定 checkpoint、量化、profile 和解码配置的逐阶段对照、时延或配对质量结果。同一加载器还能独立启用量化、编译和不同 Attention 后端，不能把示例的显存或速度变化全归给驻留。这里采用源码中的机制区别，不采用倍数、无损或端到端容量保证。工程上仍须在目标配置核对各阶段 HBM 峰值、host 内存和传输。

同日末尾的 [RIFLEx 补丁](https://github.com/deepbeepmeep/WanGP/commit/3731ab70e1d258b926b7a6fb823ae3af8391f212.patch)使 I2V/T2V 把按 latent 帧数求得的时间 RoPE 频率送入 denoiser；该路径与 offload 分开，代码能证明接入，不能证明所有更长视频质量稳定。精确补丁仍把关闭态的 `RIFLEx_k=None` 传给[时间频率生成器](https://github.com/deepbeepmeep/WanGP/blob/3731ab70e1d258b926b7a6fb823ae3af8391f212/wan/modules/model.py#L650)，其中直接计算 `k-1`，静态路径会抛出 `TypeError`，不是验证过的普通 RoPE 回退。未运行这套历史环境，不外推后续版本。它是同一家族的功能接入，不是新的位置机制。现有 [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) 的「串行多阶段生成」段已分别论证权重/缓存驻留、去噪与 VAE 峰值、传输及质量回归，足以承载本次可采用命题；不另写项目或倍数介绍。

## 5. 缺口与下一步

- **本窗终态保留项。** [Google Research Publications](../_sources/daily-20250303/SOURCES_A.md#机构-a-查询与停止)和[智谱、百度、MiniMax](../_sources/daily-20250303/SOURCES_B.md#外部保留与复核交接)的目标历史日片未恢复。仅在可取的官方日档、能跨过窗口的原始清单或具名官方发布出现时定点重开。混元仅在用户解停后定点重开。不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Arendt（非作者）。
结论：通过

[最终独立签收](../_sources/daily-20250303/INDEPENDENT.md#最终独立签收2026-12-02)涵盖 14 个每日来源和触发源、一个候选家族的两次公开事件、窗口与排除抽检、Ch54 已有覆盖及修正后的 RIFLEx 边界。必要外部历史档案隔离，不作为正面证据或覆盖证明。V3 格式校验通过，不替代独立语义复核。
