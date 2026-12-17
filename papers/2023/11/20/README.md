# Daily Research — 2023-11-20

**规范：** V3
**窗口：** 2023-11-19 ～ 2023-11-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:20:55+08:00

## 1. 结论

本窗一项制品经标准审阅：DiffRIR 初版代码把保留区作为编辑后修补的参考，并在输出时按掩码合成原区。代码、权重和论文是不同公开事件；初版依赖使当时的可运行性和质量收益均无法确认。两份同期 arXiv 快照仍是周五旧榜。现有章节已解释局部编辑的控制边界，本次不写 Books。

## 2. 来源覆盖

具体查询、停止位置与版本见 [DISCOVERY](../_sources/daily-20231120/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | RSS 1,457 项按窗口日期复算；同期 Research payload 两个索引均回放 429 | 受阻 | 可读的同期 Research 载荷，不用 RSS 补齐未知存量 |
| SRC-ANTHROPIC | 研究公告定点，Claude 2.1 官方页明列 11-21，旧索引 exact CDX 空 | 受阻 | 当窗可定日同期目录 |
| SRC-GOOGLE-AI | Google Research 11 月 Blog（11-17/21 邻界）、DeepMind Publications p8（11-17/23 邻界）及 Blog p10 | 受阻 | 目录切片已查，Google Research Pubs 和 DeepMind 同期源档不可得 |
| SRC-META-AI | FAIR 目录当窗 exact CDX 空，Meta 现行搜索 p10 查 Emu/后续研究日期 | 受阻 | 只核现行目录可枚举切片 |
| SRC-QWEN | 默认支定窗 API 200 空；旧 Blog p8/p9 至末页 | 受阻 | 早期项目发布、权重或代码原件档 |
| SRC-DEEPSEEK | DeepSeek-Coder 默认支当窗查询 200 空；Research & News 可见年份晚于目标 | 受阻 | 当时期模型/研究公开目录 |
| SRC-MOONSHOT | Kimi Blog 可枚举史晚于 2023；同期旧域 CDX 空 | 受阻 | 当窗长上下文/Agent 机制原件 |
| SRC-TENCENT-HUNYUAN | 按用户指定继续暂停，未访问 | 受阻 | 仅在明示恢复后补查 |
| SRC-ZAI | 默认支 API 403 后核公开 git 历史：ChatGLM3 #364 演示与依赖变更排除，CogVLM 当窗无可达提交 | 受阻 | 历史 Research 论文目录；本次核查只涵盖具名仓的当前可达历史 |
| SRC-BYTEDANCE-SEED | 2023 US 论文目录实得 11/声明 12，末 token 为空；可见日期无 11-19 | 受阻 | 缺一实体，另保留历史真实公开日期 |
| SRC-BAIDU-ERNIE | 千帆表 11-17/21 邻界；技术博客 exact CDX 空，默认支 API 403 | 受阻 | 当窗独立研究、技术制品或历史目录 |
| SRC-XIAOMI-MIMO | [小米 2025 中报 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记 2025-04 首次发布开源推理 LLM MiMo | 不适用 | 不代表其他小米研究 |
| SRC-MINIMAX | 英中官网按 Abab、架构/长上下文与模型训练补检；旧域 exact CDX 空 | 受阻 | 可定日历史技术目录 |
| SRC-ARXIV | 本窗早、晚两个完整 11-17 旧榜，可核分页止于 637，联合官方日程 | 已检查 | 旧榜 409/41/187 为栏目位置；不推断例行批以外所有发布 |
| 表外：[DiffRIR 作者项目](https://github.com/Zj-BinXia/DiffRIR#news) | 作者公告日期、同日建仓及历史完整源码，精确链接见下 | 已检查 | 没有当窗训练权重；作者回顾和 git 日期不提供秒级公开时钟 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DiffRIR: Diffusion model for reference image restoration，初版代码](https://github.com/Zj-BinXia/DiffRIR/tree/9f3931ee2f31253bec5e3a2ae8ca50dd80fbafd1) | 2023-11-19 | 保留区域参与学习式修补，最终合成再显式恢复原区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受固定参考、空间对齐、checkpoint 和确版依赖限制的早期制品；无当窗配对实验改变已有章节取舍 |

## 4. 证据与知识整合

### [DiffRIR: Diffusion model for reference image restoration，初版代码](https://github.com/Zj-BinXia/DiffRIR/tree/9f3931ee2f31253bec5e3a2ae8ca50dd80fbafd1)

- **版本和对照。** [作者发布记录](https://github.com/Zj-BinXia/DiffRIR#news)区分 11-19 代码与 12-19 权重，代码取同日仓最早完整提交 `9f3931ee`。[早期 DiffIR §3](https://openaccess.thecvf.com/content/ICCV2023/papers/Xia_DiffIR_Efficient_Diffusion_Model_for_Image_Restoration_ICCV_2023_paper.pdf#page=3)已有低质观测、紧凑恢复先验和分阶段训练。此次实际增量是加工后图像与同坐标保留区分开入模，并在输出边界恢复原保留区，不把旧先验扩散算成新机制。
- **两个角色与一个失效边界。** [推理入口 56–86](https://github.com/Zj-BinXia/DiffRIR/blob/9f3931ee2f31253bec5e3a2ae8ca50dd80fbafd1/inference_diffir.py#L56-L86)逐张读取生成图、原始 Aligned reference 和二值 mask，将保留区与生成图拼接，经对齐填充后调用恢复器；裁回后把原区合成回去。在默认 `scale=1`、输入网格适配和正确 mask 下，掩码外的输出张量由参考直接提供，掩码内才使用恢复结果。硬合成不会修正坏 mask 或错位参考，也不证明接缝自然。原脚本没有对应缩放分支把输入拼接转成可用的 2×/4× 对齐流程，不能将 README 的倍率例子认证为确版可运行。
- **训练与在线分别计费。** [训练模型 250–283、329–366](https://github.com/Zj-BinXia/DiffRIR/blob/9f3931ee2f31253bec5e3a2ae8ca50dd80fbafd1/DiffRIR/models/DiffRIR_GAN_S2_model.py#L250-L366)从掩码生成参考、将其与低质输入拼接，并在优化过程中以 S1 提供训练先验；[x1 YAML](https://github.com/Zj-BinXia/DiffRIR/blob/9f3931ee2f31253bec5e3a2ae8ca50dd80fbafd1/options/train_DiffRIRS2_GAN_x1.yml)声明 DF2K+OST、256 patch、每 GPU batch 8、400,000 步上限，以及两个前置权重，不是实际跑完的预算。在线路径读取三份输入、做完整图的填充、恢复网络求值、裁回和合成；[S2 网络](https://github.com/Zj-BinXia/DiffRIR/blob/9f3931ee2f31253bec5e3a2ae8ca50dd80fbafd1/DiffRIR/archs/S2_arch.py#L377-L418)静态显示默认 4 步的紧凑先验扩散与独立恢复网络，mask 最后合成不意味着模型只算了编辑区。硬件型号、推理精度、墙钟与质量增益本窗未披露；单张脚本不是并发/SLO 测量。
- **可用性和 Books。** 初版入口 [第 13 行、46–50 行](https://github.com/Zj-BinXia/DiffRIR/blob/9f3931ee2f31253bec5e3a2ae8ca50dd80fbafd1/inference_diffir.py#L13)引用 `DiffIR.archs` 而同提交目录名为 `DiffRIR/`，并严格加载 `params_ema` checkpoint。该 checkout 的运行、权重、环境和结果未复现；保留无后修补或直接 mask 合成为便宜对照，确版不提供相同输入的质量/成本比较。[Ch24 局部编辑](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态)已区分区域支持、参考内容与最终输出是否硬保持。历史附加实现不足以改变该章论点，故仅报告；不回填后来 LLMGA 实验，不写书。

## 5. 缺口与下一步

- **本窗终态保留项。** 只有取得可定日的同版本官方公开载荷或同期发布索引，才定点重开 §2 对应机构来源；Seed 接受能定位缺失第 12 条的同期响应，混元不自动恢复。若取得带当窗公开依据的同版 DiffRIR 权重，再定点重开制品可运行性结论；权重后续发布不倒填。以上缺口不用于正面证据、Books 或无遗漏保证。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

独立核作者分开标注的代码和权重事件、DiffIR 旧方法和初版确切代码，复查保留区条件及最终回填、x1 配置、四步先验、包路径和权重依赖；不由静态审阅证明部署成功或后续实测。Ch24 原文确已区分区域支持、特征控制与硬保持，本次仅报告。来源复核重取窗末完整 arXiv 原榜并复算哈希和周末时钟，抽核 NExT-Chat 的代码日期、PixelDance 的档案边界、ChatGLM3 #364 的变更文件、SC23 日期和 Seed 可读日期切片；其他机构只核有据边界，档案缺失不作零。
