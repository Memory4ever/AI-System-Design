# 2024-08-10 Daily：来源与筛选记录

目标窗口只有北京时间 **2024-08-09**。本页是 [Daily](../../10/README.md) 的原始查找轨迹和代表性筛选依据；采用和独立验收以报告正文为准。2026-12-03 04:12–04:29（+08:00）检查。

## 官方列表、主题与止点

[arXiv 官方 CS 当日榜快照](https://web.archive.org/web/20240809013953id_/https://arxiv.org/list/cs/new)，榜页 Friday, 9 August：294 New / 43 Cross / 241 Replacement，digest `AOT3MDUNSRLUJMPRYSK5ODRCRXUES2HR`。本机原件 `/private/tmp/asd-julaug24.Wfv7wY/20240809.html`；同目录 `browse.rb` 按 New/Cross/Replacement 读取 `dt/dd` 的论文 ID、类别、完整题摘。目录类别诊断命中 214/29/181，仍不是需逐项关闭的队列。公开日期取榜头，不取 08-07/08-08 提交元数据或归档时点。

- 主入口 `cs.CL/LG/DC/AI`，补查 `cs.CV/RO/AR/PL/OS/PF/IR/MA`。匹配 ID 与实际候选见 [§3](../../10/README.md#3-候选与判断)；各 arXiv v1 候选均在当日 **New**，`2408.02666v2`、`2311.09805v2`、`2310.17876v3` 在 **Replacement**。不用分类或重复事件增加家族数。
- 系统检索：`GPU/accelerator/NPU, runtime/operator/ISA/compiler/tiling, distributed/heterogeneous/pipeline/sequence parallel, checkpoint/fault tolerance, KV/long-context/decode, SLO/serving/tuning, embedding/ANN/sparse retrieval`。分别复看分片归约、快照年龄、异构 microbatch、片上内存、索引内存等仅用 LLM 不会涵盖的机制；看完当天各段主题切片和邻近标题。
- 模型和消费者检索：`Transformer/attention/pretraining/ICL/MoE/tokenization/distillation, alignment/preference/reward, retrieval/RAG/citation/agent/reasoning, diffusion/latent/conditioning, foundation model/multimodal/world model/VLA/interactive video`。以 “multi-head”“modality fusion”“synthetic instructions”“interactive video”“ordered block traversal” 等复查异名，不以单一术语决定入选；读完入贡献判断的完整题摘。
- 候选的当前作者摘要页用于查显式撤回、勘误及修订说明，未发现需要推翻采用命题的明确撤回/纠错声明；有后续版本的仍使用本窗精确历史版，不把现版本倒填。`2408.04532v1` 的 HTML 404 已由官方同版本 PDF 恢复，以 PDF §3–7/Figure 1 判读。

## 代表性边界与版本判断

| 线索 | 核验位置 | 本窗判断 |
| --- | --- | --- |
| [NaCl v2](https://arxiv.org/html/2408.03675v2) | Replacement；[v1](https://arxiv.org/html/2408.03675v1) 与 v2 必要正文差异 | 算法、消融、关键结论未变，不把 KV eviction 再计。 |
| [Gemini 1.5 v4](https://arxiv.org/html/2403.05530v4) | Replacement；对 [v3](https://arxiv.org/html/2403.05530v3) 的必要变更 | multimedia analytics 描述、MathOdyssey 引用、附录评分文字及作者信息变更；未见长窗机制、Flash 设计或对应结果表实质变化。 |
| [Self-Taught Evaluators v2](https://arxiv.org/html/2408.02666v2) | Replacement；对 [v1](https://arxiv.org/html/2408.02666v1) | **保留重要修订**：§6.4–6.6、Appendix A.3/Table 9 与 A.4 有实质新对照；不重计合成 judge 主设计。 |
| [DocMath-Eval v2](https://arxiv.org/html/2311.09805v2) | Replacement；对 [v1](https://arxiv.org/html/2311.09805v1) 看 §5.2/Tables 3–4 | **保留重要修订**：原有 RAG、题集和人模差距不重计，新增相同模型在 RAG 与全文之间的反向表现；当前 v3 提交于之后，不倒填。 |
| [TarGEN v3](https://arxiv.org/html/2310.17876v3) | Replacement；对 [v2](https://arxiv.org/html/2310.17876v2) 看 §5、Appendices A.2/A.3/H | **保留重要修订**：上下文预算、生成器替换和作者样本抽检是新证据，不重计 seedless 生成或自纠流程。 |
| [HALVA](https://research.google/blog/halva-hallucination-attenuated-language-and-vision-assistant/) | 08-09 Google Research Blog 与 [05 月稿](https://arxiv.org/abs/2405.18654v1) | Blog 回用 5 月 contrastive tuning；未见改变模型、数据或评估设计的新比较。 |
| [Meta／Zoom](https://ai.meta.com/blog/llama-zoom-ai-companion/) | 08-09 官方 Blog 主文 | federated 为多来源模型交付，不是 federated training；没有路由、负载对照或基础模型评价，不据客户端反推内部机制。 |
| [Arctic-TILT](https://arxiv.org/html/2408.04632v1) | [05-02 作者稿](https://www.snowflake.com/en/blog/arctic-tilt-compact-llm-advanced-document-ai/)、[08-06 更新](https://docs.snowflake.com/en/release-notes/2024/other/2024-08-06-document-ai)、v1 §3/表 2 | **保留新技术披露**：首发、375K 宣传与已见 DocVQA 不重计；新文说明编码分块后压力转移到 decoder，分项测容量。 |
| [Qwen2-Audio](https://qwenlm.github.io/blog/qwen2-audio/) | RSS `2024-08-09T16:18:19+08:00`、[7 月论文](https://arxiv.org/abs/2407.10759v1)、[Base](https://huggingface.co/Qwen/Qwen2-Audio-7B/commits/main)/[Instruct](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct/commits/main) 历史 | **保留开放权重公告**；音频/文字进、文字出。早期 Git commit 不能证明当时公开权限，不重计既有训练机制。 |
| [SyncSC](https://arxiv.org/abs/2408.04535) / [HydraFormer](https://arxiv.org/abs/2408.04325) | Cross 完整题摘 | 前者是面部/语音信号的包丢失纠错，不是基础模型表示/训练合同；后者是 ASR 适应不同比率下采样，不与词表 Hydra 同家族。 |
| [Implicit Format Control](https://arxiv.org/html/2408.04392v1) | §2–5 的示例格式、SFT 和评估 | 一例隐式格式任务化 SFT，未引入新语法执行/失败检测；不支持用学到的格式模仿替代可判定约束。 |
| [Robustness of RALMs](https://arxiv.org/html/2408.04414v1) | §3/4 与限制 | 冲突/不可答题内案例有效的局部提示结果，未提供新检索决策、证据校验或超出案例提示的一般有效性条件。 |
| [BA-LoRA](https://arxiv.org/html/2408.04556v1) / [ComKD-CLIP](https://arxiv.org/html/2408.04145v1) | 前者 §3 的 regularizers；后者 IFAlign、EduAttention 与 Table 4 | 一致性/多样性/SVD 约束组合，或教师特征与跨模态对齐监督的局部组合；无独立的新 adapter/模型表示合同，未用本组合的得分涨幅授一般规则。 |
| [NeuBAROCO](https://arxiv.org/html/2408.04403v1) | 三段论题型与符号化提示的对照 | 可作局部诊断，改写提示后不同题型出错不证明内部推理机制；不与可干预的多头 ICL 同等采用。 |
| [FT K-means](https://arxiv.org/abs/2408.01391) | Replacement 完整题摘 | 专用聚类 kernel 的纠错及不规则数据形状性能；未在基础模型训练/推理算子或恢复合同验证，不因 Tensor Core 标签扩池。 |

不采集混元或不可分割材料；不恢复用户指定暂停的 OpenReview 条目或替代路径；AI for Science/纯领域使用排除；不整理可用于漏洞利用开发、攻击复现或暴力/生物伤害的操作内容。对这些边界不绕道寻找替代来源。

## 机构入口、查询停止与缺口

- [OpenAI RSS](https://openai.com/news/rss.xml) 转 +08:00：System Card `2024-08-08T08:00:00+08:00`，SWE-bench Verified `2024-08-13T18:00:00+08:00`；对照[官方日志](https://help-lb.openai.com/en/articles/9624314-model-release-notes)到 08-12 未见当日机制。[Anthropic Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news?subjects=alignment)定点 08-08—08-12；08-08 项目公告不等新模型或评价协议证据。
- [Google Research 8 月目录](https://research.google/blog/2024/08/)读 08-09 HALVA 与后一日期 08-16，另定点 [Research 论文](https://research.google/pubs/)／[DeepMind](https://deepmind.google/research/) 和同窗 Replacement。[Meta](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)页 13 的 08-08 邻近日到[页 14](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)首 07-29 夹口，再看 08-09 Zoom 和 arXiv 修订。[Qwen RSS](https://qwenlm.github.io/blog/index.xml)锁定 08-08 Math、08-09 Audio。
- [DeepSeek 日志](https://api-docs.deepseek.com/updates/) 08-02 后一下日期 09-05，[作者组织](https://github.com/deepseek-ai)核定点。Moonshot 用 [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)与[作者组织](https://github.com/MoonshotAI)查可见项目；Z.ai 用 [Research](https://www.zhipuai.cn/zh/research)、[zai-org](https://github.com/zai-org)、[发布说明](https://docs.z.ai/release-notes/new-released)查具名 GLM 家族。两者现站不提供 2024-08-09 全量冻结目录，没有具名须追复的本窗全文。
- Seed 2024 [论文目录](https://seed.bytedance.com/en/public_papers)实际 API 参数 `article_type=1, publish_year=2024, count=20, order_desc=true`；英语游标 0→20→40（19+18+10＝47 条，声明总数 52，最后 `has_more=false`），日期近窗命中 07-29 ByteCheckpoint 等非 08-09 记录。中文三个游标均返回零条，不作完整证据。Blog `article_type=2` 英语 0→20（2+0，声明 31），中文 0→20→40（2+0+0，声明 43），停止同为 `has_more=false`。声明数不是已读数。
- [ERNIE 项目](https://github.com/PaddlePaddle/ERNIE)、[技术 Blog](https://ernie.baidu.com/blog/zh/)与[文心更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)作 08-09 定点，现记录不是逐日历史目录。MiniMax [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)与[当期原文](https://www.minimax.io/news/3-billion-interactions)按模型系统范围，未把使用量算技术贡献；未恢复逐日旧目录。Xiaomi [首代 MiMo](https://github.com/XiaomiMiMo/MiMo)在 2025，本窗不适用。

独立准入校准起点：协调者核过 Tree、MMScale、PEC、ZeroC、SCOOT、Deeploy 的首批判断、TCloud 模拟的准入条件，以及 SyncSC 与机构重复来源等代表性排除。新补候选、版本差异、完整报告与 Books 写后复核见 [日报 §6](../../10/README.md#6-复核)，此处不把首批校准说成当日验收。
