# 2023-11-10 Daily 发现与首批准入校准交接

北京时间 2023-11-09 全天，UTC [2023-11-08T16:00:00Z, 2023-11-09T16:00:00Z)。2026-12-11 执行；非独立校准。

[同期原榜](https://web.archive.org/web/20231109155650id_/https://arxiv.org/list/cs/new)、[CDX](raw/arxiv-cs-cdx.json)、[gzip 原件](raw/arxiv-cs-20231109155650.html.gz)。HTTP 200 完整 1,008,760 bytes，SHA-256 `6ab60a8b6f4a9311609c165e37281315a5af346998dcd860ac87ac150420d202`；三个段同写 Thu, 9 Nov 23，519 条，New #1–267、Cross #268–314、Replace #315–519，页脚和闭合 HTML 复核。按 [同期官方时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)，周三 20:00 EST 对应北京周四 09:00；实物榜位标公告，不替全球首发，未用 Catchup。

## 首批完整题摘

主题：模型表示与干预、训练目标与参数编辑、检索评价、长序列、压缩、稀疏路由、多模态、推理/硬件成本、本地验证；实际先对下表及后续显著题摘读原榜。

| 榜位及精确版 | 作者增量判定和证据口 |
| --- | --- |
| #16 [mPLUG-Owl2 v1](https://arxiv.org/abs/2311.04257v1) | 共享 language decoder 中保普通流和模态自适应路径，目标是同一模型保持文本和跨模态能力；拟 Ch23，需同骨干的模态适配与共享减法对照。ModelScope 有 [11-08 更新标记](https://modelscope.cn/models/iic/mPLUG-Owl2)和早制品线索，先定点对固定制品，不拿后版 v2 当初发，也不把制品日期与新增实证混算。 |
| #55 [Circuit Probing v1](https://arxiv.org/abs/2311.04354v1) | 用假设的中间变量找到参数级电路掩码，再定点消融验证其作用，区别只证明读出；拟 Ch5。核共享电路和同一功能多路径、断支后的替代解释，不由 GPT2/合成算术推出唯一解释。 |
| #131 [Loss Masking / SLD v1](https://arxiv.org/abs/2311.04534v1) | 离散 ASR 输入完全 mask loss 放弃学习音频 token 依赖，而直接 CE 不稳定，作者改用平滑标签 KL；核多个 tokenizer 下是否有同配置 WER 与代价，拟 Ch23，不把 token 生成收益写成所有语音下游都涨。 |
| #155 [TEAL v1](https://arxiv.org/abs/2311.04589v1) | 冻结文本骨干，把既有模态 tokenizer 的离散码映入可训练共享空间并以各自解码器还原；区分统一 AR 接口和统一感知解码质量。拟 Ch23；核连续特征对照与代价。 |
| #181 [MALMEN v1](https://arxiv.org/abs/2311.04661v1) | 批量改变事实时，通过最小二乘聚合局部参数改动、解耦 hypernetwork 与模型批大小，拟 Ch28/76 唯一 owner；重点看事实更新相互干扰/旁侧保持。具名 [ICLR L6L1CJQ2PE](https://openreview.net/forum?id=L6L1CJQ2PE)是同核心线索，未核首次可读；当前留日期疑点，不绕挑战。 |
| #246 [Rethinking Benchmark and Contamination v1](https://arxiv.org/abs/2311.04850v1) | 只拟收防御评价：词面去重的检测盲区、近义来源的人工核验，以及新测试集独立性。不采用污染或规避步骤、数据与参数；拟 Ch66，校同 11-07 类材料的不同命题，只点核语义检测分母和误报。 |
| #253 [LongQLoRA v1](https://arxiv.org/abs/2311.04879v1) | Position Interpolation、低比特 PEFT 与 shifted attention 组合都已有；拟收的是单 V100 32 GB 设置下分别核 rank/步数/推理 attention 的对照及能否区分“装得下”和“有效利用”。没有有意义对照则不收成机制，拟 Ch22。 |
| #257 [AutoChip v1](https://arxiv.org/abs/2311.04887v1) | 在普通 Verilog 练习中，把语法/功能仿真反馈变成后续生成输入；是否在给定测试更正确与是否满足完整 RTL 规格、时序或部署相独立。拟 Ch81 的验证分责，不收攻击用途。 |
| #260 [DAMEX v1](https://arxiv.org/abs/2311.04894v1) | 用已知训练数据来源指导 token→expert，区别无监督 router 和每域全拆 head；拟 Ch21 检查相同专家量/数据下域内性能及混合集推理的无域标签语义。 |
| #267 [GBLM-Pruner v1](https://arxiv.org/abs/2311.04902v1) | weight/activation 判断之外加入少量 calibration 梯度的一阶项；不是无反向、训练免调不等零开销；拟 Ch49，需同 sparsity 与 calibration 的质量区别，不声称实际稀疏 kernel 加速。 |

## 代表排除和续核

### 三个具名 v1 的归属续查

- #16 [mPLUG-Owl2 v1 §4.3 Table 5–7](https://arxiv.org/html/2311.04257v1#S4.SS3)：共同指令数据下开 modality-adaptive module，MMLU 51.6→52.8、BBH 43.2→45.0；只用多模态指令时 MMLU 在该条件下为 45.4/46.1。增加视觉 queries 64→128，TextVQA 42.5→44.4，但 VQAv2/其他几列略退，不以更长序列保证收益。[作者 HF 制品史](https://huggingface.co/MAGAer13/mplug-owl2-llama2-7b/commits/main)实见 11-03 的 43 文件、11-04 README、11-08 新的权重提交，ModelScope 也已有较早更新线索；这些不能证明历史公开权限，也不是“本日制品首发”。只需判早期固定可读模型卡是否已有以上同条件实证；不再重复读 Table 5–7。
- #55 [Circuit Probing v1 §3.2 Table 2](https://arxiv.org/pdf/2311.04354v1#page=5)：去共享变量电路在两个合成任务约均为 3.6–3.7%；去 task 1 私有变量区的两任务为 3.2%/28.1%，其影响非完全没有跨任务重叠。证明该干预改变特定小模型行为，不证明真实 LLM 的唯一电路。具名同核心匿名稿 `sZq3lDDETp` 仍须当时公开可见证据及和 v1 的这一对应实验，不把该发现误判成可直接签本日。
- #260 [DAMEX v1 §5.2 Tables 2/5](https://arxiv.org/html/2311.04894v1#S5.SS2)：训练期用数据集映射监督路由推断，不需要用户在推理时指定专家。混合的 KITTI 100-shot 与普通 MoE 对照 20.9→23.5 AP，而 Kitchen 46.3→46.0；KITTI 全量则 68.7→68.5。内容为视觉检测下低资源与局部反侧，不支持自然语言专家路径或端上时延。[微软研究页](https://www.microsoft.com/en-us/research/publication/damex-dataset-aware-mixture-of-experts-for-visual-understanding-of-mixture-of-datasets/?lang=ko-kr)已有同方法、同平均结果且标 October 2023；[同题正式稿](https://papers.neurips.cc/paper_files/paper/2023/file/dc192b3eeffebba21bd1d82f6752b84b-Paper-Conference.pdf)当前实见实验，不能以网页现时可用回推该月某天。只接受足以绑定相同对照或新增差额的旧稿原件，不当本窗首发。

- #42 是课程理论讲义，完整摘要未指向本窗新增机制或设计反例，排除；#184 是 BabyLM 指定预算与任务提交，摘要没证明有较传统 baseline 反直觉的等成本结果，先不纳，若复现反例来自等设置正文再核。
- #129 及 #87 按安全边界只记范围：前者不收漏洞/错误复现路径，后者如有确切防御性能结论也必须限静态检查范围，不展开操作；#3 RuLES 可看只读规则合规测量，不处理越权方法或材料；#58 与 Cross #295 仅医疗范围排除。
- #80 题摘是性能测量线索，还须定位控制误差：区别整机/单算子、不同软件栈与数据格式再定；#189 用户模型是否足以改变生成检索评价还需区分既有综述，非首批准入。Cross 主题待复查；Replace #317/#441/#459/#502 已做[确版定点核](REVISION_REVIEW.md)，不重收题名。
- #55 已定位 [同核心 ICLR 匿名稿](https://openreview.net/pdf?id=sZq3lDDETp#page=1)，摘要已有用可训练二值掩码找中间变量并做定点消融的核心。还需独立验同版首次公众可见性与 v1 是否有新对照；不能从检索日期或后发 COLM 正式稿反推。
- #260 [DAMEX v1](https://arxiv.org/html/2311.04894v1) 的训练域标签监督 router 实际贡献可分于无监督 balance；Table 1 中相对混训 DINO-MoE 的均值增加不等逐域改进，KITTI 方向较差。只采通用路由与共训比较，不采专域数据或指标。[NeurIPS 匿名补充原件](https://proceedings.neurips.cc/paper_files/paper/2023/file/dc192b3eeffebba21bd1d82f6752b84b-Supplemental-Conference.pdf)已含数据-专家专门化，同稿可公开时钟未定，暂不计 v1 为首发。
- [OpenAI Data Partnerships](https://openai.com/index/data-partnerships/)名义 11-09，原公告是征集和未来 public/private 合作意向，没有实际交付可核训练集/数据治理机制；先排为非技术产出，不强求跨时区时钟。Google Research 同期月档的 [CAIR](https://www.research.google/blog/responsible-ai-at-google-research-context-in-ai-research-cair/)作为治理/项目回顾线索先按原文区分新实证与案例；同日量子计算材料按范围排除。不把这两条代 Google/DeepMind 同窗目录。
