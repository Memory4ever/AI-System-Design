# Daily Research — 2024-03-03

**规范：** V3
**窗口：** 2024-03-02 ～ 2024-03-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:40:00+08:00

## 1. 结论

本窗入选并完成深入审阅 1 个材料家族。llama.cpp 的 IQ3_S 变更说明：**旧量化文件能加载，不保证新执行器从相同码字重构相同的数值**；同日 SYCL 变更则把多卡部署扩至按层分布，但没有提供按行切分。两者都改变了该版本的部署验证边界，不构成新的通用加速结论；Books 无改动。另有一篇视觉表示评价稿的首公开日期与精确正文未能绑定，隔离于 §5，不计为已审候选。

arXiv 的 DataCite 精确自然日登记切片为 0，不等于所有来源无事件。以下覆盖限定于登记范围、固定入口的可查历史片段与具名按需事件，不是全站、全网召回。[本日发现记录](../_sources/daily-20240303/DISCOVERY.md)保留查询停止位置和排除依据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 日期限界补检模型和系统主题；核 [Sora 技术报告](https://openai.com/index/video-generation-models-as-world-simulators/)为 2 月 15 日，无本窗技术事件线索 | 已检查 | 无具名缺口；限可索引历史条目 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与[模型目录](https://www.anthropic.com/news/models) 日期限界；[Claude 3 发布](https://www.anthropic.com/news/claude-3-family)为 3 月 4 日，窗外 | 已检查 | 无具名缺口；限可索引历史条目 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 与 [Google Research Publications](https://research.google/pubs/) 的日期与主题补检；DeepMind 命中 1 个相关摘要页，无法绑定同版全文的首公开日 | 受阻 | Ahlert 等原稿的版本与公开日期见 §5；非零命中 |
| SRC-META-AI | [Meta AI Research](https://ai.meta.com/research/) 的日期限界补检；[V-JEPA 原始发布](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/)为 2 月 15 日，无本窗技术事件线索 | 已检查 | 无具名缺口；限可索引历史条目 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/) 与[论文目录](https://qwenlm.github.io/publication/)的 2024 相邻发布；[Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)为 2 月，无本窗正式模型或机制变更线索 | 已检查 | 无具名缺口 |
| SRC-DEEPSEEK | [官方发布总览](https://deepseek.com/en/transparency/)、[DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math) 与 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release) 相邻日期；VL 发布为 3 月 11 日，窗外 | 已检查 | 无具名缺口；限可恢复公开记录 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI) 日期限界查 Kimi/上下文/模型；现 Blog 未列本窗技术正文，补检未见同期原件线索 | 已检查 | 当前目录不完整回溯早期产品线；无具名必要原件 |
| SRC-TENCENT-HUNYUAN | 继承本批用户暂停，不扫描，也不通过表外混入不可拆分的混元材料 | 受阻 | 用户授权范围排除，不是访问故障或来源零命中；见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 与[早期 THUDM/智谱公开项目](https://github.com/THUDM) 日期限界查 GLM/多模态/Agent；未见本窗相应技术发布 | 已检查 | 当前目录不等历史全量；无具名缺口 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)、[Seed 组织](https://github.com/ByteDance-Seed)及日期限界补检；团队成立于 2023，不因目录偏新视为不存在；未见本窗项目范围内原件 | 已检查 | 早期目录回溯有限；无具名缺口 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)及 [Paddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)、[早期 PaddleNLP 模型目录](https://github.com/PaddlePaddle/PaddleNLP/tree/develop/slm/model_zoo/ernie-3.0) 查早期文心技术线；未见本窗技术事件线索 | 已检查 | 早期目录回溯有限；无具名缺口 |
| SRC-XIAOMI-MIMO | [小米官方 2025 年一季度公告 § AI](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)把首个开源推理模型 Xiaomi MiMo 定在 2025 年 4 月；指定 MiMo 技术发布线尚未出现 | 不适用 | 不外推为当时小米无 AI 研究 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog) 与 [MiniMax-AI](https://github.com/MiniMax-AI) 日期限界查 abab/语言/语音/视频；[同年合作伙伴日公告](https://www.minimax.io/news/3-billion-interactions)为 8 月 31 日，无本窗技术事件线索 | 已检查 | 现有目录未完整回溯早期技术材料；无具名缺口 |
| SRC-ARXIV | [常规公告及发号](https://info.arxiv.org/help/availability.html)、DataCite `arxiv.content` 的北京时间 3 月 2 日 `registered` 切片 0、前一日阳性对照有记录；补检 12 个官方分类月表首切片及具名日期误命中 | 已检查 | 非全球首发或所有版本／修订的无遗漏证明；停止处见原始记录 |
| SRC-LLAMA-CPP | 实际触发：主分支本窗时间片第 1 页 11 次提交（100/页），经 PR 合入时间校正；一个家族，重点核 IQ3_S、SYCL 及具名纠错 | 已检查 | 未进行历史构建、跨后端或性能复现 |
| SRC-OPENREVIEW | 实际定点触发：查 Re-Align 的 `cHlKB28bjV` 及其同题版次，不扫描会议其他投稿或用户暂停材料 | 受阻 | 缺绑定 3 月 2 日公开文本的版本历史或原件；见 §5 |
| 表外：[TokyoTech-LLM / Swallow](https://huggingface.co/tokyotech-llm/Swallow-7b-plus-hf) | 核 [3 月 2 日原始模型卡](https://huggingface.co/tokyotech-llm/Swallow-7b-plus-hf/blob/d6120bae983c8d02bdc13737361cef1c68563d6e/README.md)及提交历史；同模型规模增加日语持续预训练数据，少样本任务结果有升有降，但不足以分离语种配比和训练预算，无新算法或接口 | 已检查 | 不用此产物发布断言更高数据量是差异的唯一原因；初筛关闭 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：IQ3_S 与 SYCL layer split 的主线合入](https://github.com/ggml-org/llama.cpp/pull/5829) | 2024-03-02 | 同一 IQ3_S 类型沿用已存索引但改变重构；SYCL 可按层分布而非按行切分，主设备选择接口也变更。2 + 2 + 2 = 6（版本的数值、部署接口和正确性变化触发深入） | 深入完成 | 仅报告：保留原提交准确边界；低比特重构/兼容与拓扑一般机制不变，不把该历史后端行为写成通用机制。 |

## 4. 证据与知识整合

### [llama.cpp：IQ3_S 与 SYCL layer split 的主线合入](https://github.com/ggml-org/llama.cpp/pull/5829)

- **IQ3_S 文件与数值兼容是两回事。** [合入 `bbde6eb`](https://github.com/ggml-org/llama.cpp/commit/bbde6eb2561153aabbdfac5001c690fe00cad639.patch) 的 `dequantize_row_iq3_s` 仍从旧 `block_iq3_s` 的低位索引和高位标志查表，但换入更新的 `iq3s_grid`；量化端还调整块尺度和搜索范围。原文件可继续读，不等同于重构权重或输出逐值相等。部署时要把权重、量化工具与实际执行后端版本一起锁定，同一文件跨运行时需重验。作者讨论及同一 PR 中的反向困惑度报告不能认证普遍收益，尤其 CPU AVX 路径随后有单独修正（见 §5）。本次只核对代码与讨论，不采信未完整披露配置的吞吐、困惑度为跨模型或服务结论。
- **SYCL 的新能力是按层部署，不是任意多卡并行。** [合入 `7156413`](https://github.com/ggml-org/llama.cpp/commit/715641391dda1ff9762dc5d99d9a30acce99f2c6.patch) 同时修改 `README-sycl.md`、参数解析、设备选择与 GPU 层放置：`none` 与 `layer` 可用，显式拒绝 `row`；主设备指定改为 `--main-gpu`，不沿用环境变量 `GGML_SYCL_DEVICE` 作为运行时接口。官方 PR 说明自动检测的 Level Zero／最大计算单元条件。可核实部署配置的限制，不能从“多个设备被选中”推断张量行分片、异构设备普遍支持或扩卡后性能线性增长。
- **同一家族的局部纠错。** [未知架构处理修正](https://github.com/ggml-org/llama.cpp/commit/802da0091ba646ecf02e1a8fae2da0b8e76409bd.patch) 给 `LLM_ARCH_UNKNOWN` 明确名称并改用常量映射查找，修复这一错误路径，不代表所有错误文件都能安全处理。[Vulkan 检查路径修正](https://github.com/ggml-org/llama.cpp/commit/c2224f003bf9cf558b1a3c57033563e11a4de9a5.patch) 在调试读取前显式取得 buffer 引用，并简化 CPU softmax 对照，仅涉及比较工具，不能作为内核数值全量通过的证据。不单独计家族或外推可靠性保证。
- **Books：仅报告。** [Ch49 `INFER-TENSORRT-LLM` 的低比特表示](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)已有重构规则属于格式合同、低位产物和 consumer 必须配对以及绑定目标 kernel 复验的论证；同章讨论 [distributed tiling 与拓扑](../../../../books/part-05-inference-system/49-tensorrt-llm.md#distributed-tiling-把-execution-plan-扩展到层次化拓扑)。本窗补充的是一次真实 runtime 版本的重构和后端可执行范围，未改变通用量化、分层放置或调度条件，保留日报作为版本证据。

## 5. 缺口与下一步

本窗终态保留项：[How aligned are different alignment metrics?（DeepMind）](https://deepmind.google/research/publications/75635/)。官方目录标 2024-03-02，列 `95` 模型 / `51` 指标的摘要，并指向 [Re-Align cHlKB28bjV](https://openreview.net/forum?id=cHlKB28bjV)；现有 [OpenReview 修订附件](https://openreview.net/notes/edits/attachment?id=AmbP95ooKT&name=pdf#page=1)与[后来 arXiv v1](https://arxiv.org/abs/2407.07530v1)给的是不同的汇总口径，不能替用。需能将本窗公开事件与对应文件绑定的论坛历史／公开记录，或带可核发布日期和版本的作者稿，以及足以复查样本筛选与汇总方法的正文。恢复时只重开 `cHlKB28bjV`：先核首公开及版次，再核比较不同指标平均方式能否支持一个可迁移的评价设计判断。现仅保留入口及不一致，不作为正面证据，不纳入候选或 Books，也不支持无遗漏断言。

用户范围排除：[SRC-TENCENT-HUNYUAN](https://hunyuan.tencent.com/research) 及不可拆分的混元材料保持暂停；本窗不以未核内容支撑零命中、证据或 Books。仅在用户明确恢复后重开受影响来源范围，不属于当前代理可推进事项。

窗外，不阻塞本窗：llama.cpp [#5834 IQ3_S AVX 修正](https://github.com/ggml-org/llama.cpp/pull/5834)与 [#5409 计算取消回调](https://github.com/ggml-org/llama.cpp/pull/5409)分别于 `2024-03-02T18:00:49Z` 和 `2024-03-02T19:52:25Z` 合入，均属北京时间 3 月 3 日；交 `2024-03-04` 独立筛选，不在本次评分。[其他窗外与原日期](../_sources/daily-20240303/DISCOVERY.md#窗外和排除)见原记录。

## 6. 复核

复核者：`root`（未撰写本报告的独立复核角色）
结论：通过

核对每日来源 ID 及具名触发、官方公告日程与 DataCite 零登记切片的边界，不把周末登记为零视为无外部首发。复查全部入选（1 个材料家族）：四个主线合入的日期、IQ3_S 查表与 SYCL layer/row 行为；跨窗 AVX 纠错与计算取消另交真实日期。分层复查 Swallow 对照及代理脚本移除、常规转换变更，核对 LAB 与 Self-Synthesized Rehearsal 不以提交日入选；其余常规提交依已记录关闭，不重读全部变更。独立尝试 OpenReview 精确 ID 的两个公开 API，仍需浏览器验证；现读到的附件与目录不是同一口径，保持隔离。修正混元来源的用户暂停状态；核对 Ch49 不因本次版本事实新增 Books。V3 结构校验通过，未复现历史构建或实验。
