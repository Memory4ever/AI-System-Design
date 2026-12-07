# 2024-08-28 Daily：原始来源与筛选

只覆盖北京时间 2024-08-27；2026-12-03T05:41:41+08:00 为本轮检查取证时点。日窗及具体证据处置见[日报](../../28/README.md)。

## arXiv 日期及停止位置

- 使用 [arXiv 官方 CS 原始日榜回放](https://web.archive.org/web/20240827051303id_/http://arxiv.org/list/cs/new)（CDX `MMXM66BHG6GVOLINDRIMQQ7QRWRL5D25`）；本地临时复本 `/private/tmp/asd-julaug24.Wfv7wY/20240827.html`，SHA-256 `41032b389c85e0482f7f261504831992fd6a5e5fde4a91857ec12b4388fb9c0a`。三段均标 Tuesday, 27 August 2024，显示数/声明数为 New 534/534、Cross 58/58、Replacement 384/384；这是宽日榜计数，不是贡献筛选计数。官方 20:00 ET 公告日程与北京时间次日一致；不以 v1 或修订页的 UTC 上传时间代替该榜公开日期。跨分类、跨入口按 arXiv ID 去重。
- 窗口止于三段尾，不翻前后日。限定 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`。查询/发现采用（1）language/language-model，LLM/GPT/Llama，foundation，attention/induction，context，sampling，pruning，pretraining/preference；（2）GPU、communication/allgather，parallel，kernel/compiler，training，inference/routing/serving，runtime，quantization，bandwidth/latency；（3）multi-modal/multimodal、Video/Vision、diffusion/generation、world model、grounding，occupancy/control；（4）agent/workflow、working memory、retrieval/RAG、judge/evaluation/contamination。补检潜在相关标题的另类命名（如 Fire-Flyer、FoMo-in-Flux、ID³、NoiserBench、DOCE 及 K-Sort），按完整题摘判断；New/Cross 只识别新正文，Replacement 只深核能改变结论的具体信号。不是按术语/正则自动接受，也未把宽榜或分类条目作为逐项待审队列。
- 日报候选的 `arXiv:2408.*v1` 由榜 New 定日；Replacement 的三个重要修订另记。名单中 31 个新论文家族（含 DeepSeek、Google 共同入口）、3 个有实质改动的已存在论文家族、1 个官方工件家族。HTML/PDF 的正文与当时版本页分开验证，现行页面未以新修替换精确版本；对当前元数据的轻量排查不把所有后续版本都重新审。便于独立检查的临时文本为 `/private/tmp/asd-julaug24.Wfv7wY/D24-<id>v<version>.txt`、同名 `.abs`（个别 PDF 路径同基名）；稳定证据链接都在日报 §4。个别准备线索（如 1-Bit FQT）以精确原文更正：除视觉迁移外还有 BERT/GLUE 的反证，非“大模型成功”。

## 代表性初筛、校准和修订

首批正例：MobileQuant 针对实际端侧执行约束（而非只降低权重量化位数）；Fire-Flyer 有节点内外/CPU 算术分层（而非只换硬件报价）；GPU-to-GPU 通信拆主机/设备与后端对照；FocusICL 有 query 注意力竞争证据但不证明唯一原因；CogVideoX 核实际许可证和 5B 权重而非宣传性能。复核反馈：保留 protocol、模型/硬件、定位/计算的区别，不能用展示例、代理指标或厂商性能断言填空。补批对照接纳 Allgather 的注入预算、Intelligent Router 的估计误差/混批仿真、SePO 的 oracle 与目标策略区分、NoiserBench 的受控输入，以及单跳 induction 的指定精度下界；严禁通用化。

| 分类 | 例子与裁决 |
| --- | --- |
| CL/LG：同主题非增量 | [2408.13296](https://arxiv.org/abs/2408.13296) 为既有微调方法综述，无新增控制或经检验的适用边界；[LlamaDuo](https://arxiv.org/abs/2408.13467) 是迭代合成再微调的部署配方，试验不能把任务模仿一项当服务可用性/故障切换方案。 |
| CV/低精度：只有组合或任务 | [2408.13402v1](https://arxiv.org/pdf/2408.13402v1) §III–V 接既有 OLMoBitNet 与 LLaVA recipe，比较同时改变预训 token、大小和体系，三值 ISA/kernel 实效列为未来工作；不因是小模型排除，而是该对照无法解释三值与多模态接入的独立作用。[2408.13925](https://arxiv.org/abs/2408.13925) 的红外域适配不提供大模型低位执行或通用校准对照。 |
| AI/IR/Agent：应用或已知编排 | [AgentMove](https://arxiv.org/abs/2408.13986) 用地理/个人历史预测移动，不产生可跨应用验证的工作状态契约；[CodeRefine](https://arxiv.org/abs/2408.13366) 主要为论文—代码配方的流水线应用，未将图结构、恢复/验证机制的贡献与替代基线隔离；[CoT Rerailer](https://arxiv.org/abs/2408.13940) 重组自洽、辩论和纠错，未给独立状态/验证器的可靠性条件。 |
| CV/RO 跨域 | [2408.13890](https://arxiv.org/html/2408.13890v1) §§3–4 用一组驾驶场景配对 CoT 与轨迹，改的是数据打分/对齐，轨迹误差对照不足以把生成解释当动作因果；不同于 Drive-OccWorld 中可用于另一个规划器的未来占据接口。[2408.13787](https://arxiv.org/html/2408.13787v1) 的 split-learning 掩码修复依赖端云分割的激活解码路径；当前报告没有把小视觉/分割传输结果当 FSDP 梯度归约。 |
| Evaluation：为什么有的纳入 | [2408.13338](https://arxiv.org/abs/2408.13338) 是物流领域人工评价流程化，未隔离 evaluator 的可靠性变量；DHP 有扰动对照，LogProber 有可造“污染无痕”的反例，PoEM 给独立性假设，ConceptMix 和 FLEURS 分别检组合难度与模态/签者混杂。 |
| 安全及暂停 | 对 `2408.13333` 及 `2408.13985` 等仅按公开题录关闭，不提取操作路径；`2408.13461`、`2408.10668` 不将外部攻击或规避机制写进报告。领域医疗/科学应用过滤（如 `2408.13378`、`2408.13621`），混元及不可分材料和用户指定暂停的 OpenReview 对象及替代入口未打开；这些都不冒称已覆盖。 |

| Replacement 当窗精确对照 | 判断 |
| --- | --- |
| [APO v2](https://arxiv.org/html/2408.06266v2) vs v1 | 新增两个 MixEval-Hard split 同列、长度控制 AlpacaEval 及出入排序；历史有效方法不计第二家族。 |
| [Minitron v2](https://arxiv.org/html/2408.11796v2) vs v1 | 新 §5.3/图 10 为 Llama 4B 运行证据，v1 的 Mistral 路线不当本窗首次。 |
| [AST v2](https://arxiv.org/html/2407.20584v2) vs v1 | 表 4–6 有新消融/算子对照，不只排版。 |
| [Show-o v2](https://arxiv.org/html/2408.12528v2) vs v1；[The Fellowship v2](https://arxiv.org/abs/2408.08688v2)；[SMILE v2](https://arxiv.org/html/2408.10174v2) vs v1 | Show-o 的 diff 主要修正文残缺与引文格式，训练预算和生成流程未变；Fellowship 原文未显示当窗有支撑新机制的改动；SMILE 精确版本主要术语/推导笔误与相关工作，未改变主要对照。均不把家族首发移到本窗。 |
| [LoQT v2](https://arxiv.org/html/2405.16528v2) vs v1；[From Text to Pixel v2](https://arxiv.org/html/2405.14213v2) vs v1 | 核心方法与表/图的结论未变：LoQT 复核主内存比较与表 1，缩写及引用变化而非新对照；From Text to Pixel 对照主要新增致谢。 |
| [Computer Control Data Scaling v4](https://arxiv.org/html/2406.03679v4) vs v3；[Monkey v4](https://arxiv.org/html/2311.06607v4) vs v3 | 前者补数据字段描述和表格字样，不是新的 ACT 覆盖规模结论；后者主要排版与图注增加正确/错误可视化，没改变所检关键结果。 |
| `2405.10529v2` 对防御开销段的修订检查 | 新文字强调推理开销并给随机平滑的跨论文量级例子；原防御评测和场景仍在，未给同约束新增端到端比较，不能作公平性能证据，不纳入；只记防御证据边界。 |

## 机构入口和触发的范围

- OpenAI：RSS 以 08-26/09-05 邻接止；官方状态页见当日延迟事件，和训练方法不等价。Anthropic：官方 Research、Newsroom 的 08-14～09-03，GA 增加可用范围，原 [Claude 3.5 发布/Artifact 简介](https://www.anthropic.com/news/claude-3-5-sonnet)早于本窗，未把旧机制重新入选。
- Google：Google Research 08 月索引全文可见日期止于 22 日；DeepMind News 历史页按 Jul/Sep 夹查和模型条目核验。FLEURS-ASL 的在窗日期取原榜，不以新闻目录没有单独页面为漏项证据。Meta：官方 Research 当前未见可分页到该日的完备清单；按 `site:ai.meta.com/research/publications` 日期和模型、SAM、FAIR 检索，定位到此前直接公告，未得到该日完备档案。只保留已核定范围。
- Qwen：RSS、Qwen2-VL 原文各核，其公开日为 08-29。DeepSeek：官方 API 日志与模型组织定点；当日 Fire-Flyer 以本窗 arXiv，后来的 [3FS 工件](https://github.com/deepseek-ai/3FS)不替代它。Moonshot：Kimi 更新 07-31 到 08-28 的邻接，组织内只定点查看相关长上下文/训练推理项目，不把后来的公开仓库当 2024-08 证据。
- Z.ai：官方 Research + 原 CogVideo 告示 + [5B 历史](https://huggingface.co/zai-org/CogVideoX-5b/commits/main)及 [2B 历史](https://huggingface.co/zai-org/CogVideoX-2b/commits/main)。5B `c08ffaca2d5f52fa4a7c766c0a20ef556e3fc88f` 源 UTC 11:01:35，2B `2844d07b93dbb09686423ed045f6f8a6ad04d451` 源 UTC 12:04:37，均标 2024-08-27 且转换仍为当日。分别验 tag 中实际许可证文本与模型目录；首个提交、测试发布及后补量化文档不是同一事件。
- Seed：官网显示数据接口 `/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true`（后续 `page_token=20,40`；检查时用英文 locale）。服务声明 52 项但实际 19/18/10 条；第三页 `has_more=false`；英文博客对应 `article_type=2`、页 0/20 实见 2/0 条。源端声明数与返回条数不同，不能用作全量公开断言；原件是临时 `seedpaper*.source`、`seedblog*.source`。当窗没有在可见页与定日题材补查中找到另一个当日技术原件。英文目录遗漏的五条和不随分页返回的博客仅作缺口，不能写成已读标题。
- Baidu：千帆官方的 2024-08 月段逐日检查；两条 08-27 是导入第三方模型与 SDK/模型供给，不支持同日推理机制（服务宣传无测试条件），不计候选。小米 MiMo 官方目录最早型号发布于 2025，故 2024-08 不适用。MiniMax：双语官方目录历史落点恢复不全，定点找到 [08-31 合作伙伴发布](https://www.minimax.io/news/3-billion-interactions)、[08-31 Video-01](https://www.minimax.io/news/Video-01) 原件，无本窗具名技术原件；来日只复核缺失历史目录或具名本窗发布。
- 按需：MLPerf Inference v4.1 定日原公告为 08-28；TensorRT-LLM 0.12.0 官方公告为 08-29。Minitron 只使用作者精确修订内的 TRT-LLM 实验，未将后续 release 当历史依赖；无明确本窗 JAX、llama.cpp、训练控制协议或正式会议批次触发，不为修订或 2024 年会议标志遍历后来的论文。用户指定的 OpenReview 对象及替代入口仍暂停。
