# 2026-11-24 Daily｜发现与日期依据

目标窗：北京时间 2026-11-23 自然日。主判断见[日报](../../24/README.md)。只处理本窗确切事件；日期为对证据的归属，不把提交日当发布日。

## arXiv 官方公告检查

[公告规则](https://info.arxiv.org/help/availability.html)：周日美东 20:00 例行发布，换算到本窗 11-23；以真实 catchup 而非规则单独证明。每页已打开全列表，不继续旧页。

| 窗内官方入口 | New | Cross | Replacement |
| --- | ---: | ---: | ---: |
| [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-23?abs=True) | 58 | 34 | 51 |
| [cs.LG](https://arxiv.org/catchup/cs.LG/2026-11-23?abs=True) | 96 | 75 | 133 |
| [cs.DC](https://arxiv.org/catchup/cs.DC/2026-11-23?abs=True) | 12 | 6 | 6 |
| [cs.AI](https://arxiv.org/catchup/cs.AI/2026-11-23?abs=True) | 87 | 128 | 137 |
| [cs.CV](https://arxiv.org/catchup/cs.CV/2026-11-23?abs=True) | 132 | 39 | 100 |
| [cs.RO](https://arxiv.org/catchup/cs.RO/2026-11-23?abs=True) | 69 | 20 | 36 |
| [cs.AR](https://arxiv.org/catchup/cs.AR/2026-11-23?abs=True) | 11 | 3 | 5 |
| [cs.PL](https://arxiv.org/catchup/cs.PL/2026-11-23?abs=True) | 1 | 0 | 0 |
| [cs.OS](https://arxiv.org/catchup/cs.OS/2026-11-23?abs=True) | 2 | 1 | 0 |
| [cs.PF](https://arxiv.org/catchup/cs.PF/2026-11-23?abs=True) | 1 | 3 | 1 |
| [cs.IR](https://arxiv.org/catchup/cs.IR/2026-11-23?abs=True) | 4 | 4 | 9 |
| [cs.MA](https://arxiv.org/catchup/cs.MA/2026-11-23?abs=True) | 6 | 12 | 8 |

宽列表合计 1,290 个分类行（479 + 325 + 486）、跨类按 ID 归并为 896 个身份，**不是合格候选或全文队列**。按 ROADMAP 主线浏览训练/数值、语言模型架构、模型上下文、推理编译及资源、Agent 状态和评估、视觉生成及控制，分类交叉后先去重；标题语义不足时读完整摘要，近邻标题作有界反查。Replacement 先查具名版本变化、正式作者纠错或安全/关键证据变更，不默认逐版审阅。

已比对 [MemT v4](https://arxiv.org/html/2610.26825v4) 的公开版本事件与[此前 v3](https://arxiv.org/html/2610.26825v3)：v4 出现在窗内 Replacement，v3 已有 Pro 及编码应用正文。归属原有论文家族；精确版本正文差分不支持把两段机制当本窗新内容。HF [作者工件历史](https://huggingface.co/api/models/MemTensor/MemT-1.0-Pro/commits/main)的写入、徽章修改均早于本窗。只保留真实事件，不重计原始论文。

代表性负样本：[2611.27807](https://arxiv.org/abs/2611.27807v1) 的跨语言提示对照仅为特定情感抽取，没有一般推理或部署变量；[2611.26715](https://arxiv.org/abs/2611.26715v1)是林业 LiDAR 对实例分割的特点；[2611.27225](https://arxiv.org/abs/2611.27225v1)的通用 Wasm 检查点/迁移未提供模型执行、缓存或训练证据。撤回项按公告标记排除，不作为技术依据。

直接近邻补检不重复全类：用 `prefill / KV / sparse index / speculative / verifier / MoE / warp` 回运行时，`RL / co-residency / pretraining / retrieval / residual mixer` 回架构与训练，`world model / action / VLA / rollout / latent` 回多模态；设备编译与侧信号只采 AI 工作负载和防御边界。近邻追加阅读 CoPyro、PRISM、cmHC、Skill-JEPA、QueryLM 和 DepThink 的决定性原件。已定位但日期仍不闭合的 VLA Multi-Client、Model Carving 见日报 §5，不记为零命中。Mosaic 本窗有 Replacement，但 [ACM DOI](https://doi.org/10.1145/3828523.3857033) 的先行作者定稿已经包含对应内容，不能把后转载体当新增机制。

Skill-JEPA 的[作者仓活动](https://github.com/tcouso/Skill-JEPA/activity)有 11-18 北京时间的早期 branch creation；QueryLM 的[早期模型卡](https://huggingface.co/Kausp11/querylm-wiki-360m/raw/30f5c0398/README.md)明说完整评价尚未加入。活动时间不能独自证明那时公众可取得正文。分别保留本窗正式 arXiv v1 的可核实验与初始家族工件线索，不将早期工件重新计作 11-23 发布。

## 具名表外与按需线索

- [LingSante 公告](https://www.antgroup.com/en/news-media/press-releases/1795402800000)及[多模态](https://huggingface.co/inclusionAI/LingSante-3.1-air-VL)、[文本](https://huggingface.co/inclusionAI/LingSante-3.1-flash)作者模型卡：针对医疗任务的专项权重和评价，本查未确认足以修改基础模型/训练/推理选择的架构对照，不把资产数量或专业成绩计为系统机制。公告日期不替代更早的作者工件可见性；已按贡献排除，不继续追全量医疗时间线。
- llama.cpp 从官方 Releases 中仅回读触发的端侧机制及纠错；[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM/releases)最接近具名 release 是 11-20，`pushed_at` 不证明重要发布；[llm-d](https://github.com/llm-d/llm-d/releases)无同窗 tagged release；只作已具名线索回查，不重扫按需表。
- [OpenAI 聊天版本系统卡](https://deploymentsafety.openai.com/gpt-6-2-chatgpt)有独立的官方 11-23 日期和部署范围，并非 Research 首页的合作公告，也不是已处理的 11-17 版本；独立复核发现后追加。
- [Sarvam 原发布](https://www.sarvam.ai/blogs/sarvam-105b-1711)用 `datePublished=2026-11-22`，当窗逐项核的是[作者 HF 配置修订](https://huggingface.co/sarvamai/sarvam-105b-1711/commit/e8a53d10330aa07c4ac007a9c3cb21524f0639e2)；不沿用聚合器日期。
- [MLSys](https://mlsys.org/Conferences/2026)和 [NeurIPS](https://neurips.cc/Conferences/2026)活动日期不证明当日新增相关论文批次；BMVC 当日开会也不等于本窗首发作者论文。不展开会议全库。
