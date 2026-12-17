# Daily Research — 2023-09-22

**规范：** V3
**窗口：** 2023-09-21 ～ 2023-09-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:40:00+08:00

## 1. 结论

保留 7 项旧稿及其局部独立回执（FreeU 按 4 分关闭其有限证据）；新增 2 项音频材料已核原版与当窗证据，分别限定上下文偏置和合成配对的跨语料收益。CoVe 已由 Ch80 覆盖，LMDX 的字段提交条件已写入 Ch23，非作者写后复核通过。SCREWS 尚不能确证在窗；DALL·E 3 只记当窗预告，不把后来的可用性或技术报告倒填。

## 2. 来源覆盖

[查询、日期原字段和筛选记录](../_sources/daily-20230922/DISCOVERY.md)保留本窗实际停止位置。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [OpenAI RSS](https://openai.com/news/rss.xml) 1470 项无目标日 RSS 命中；[同期嵌入的作者预告](https://community.openai.com/t/dall-e-3-announcement-coming-soon/385170)含 DALL·E 3 本窗作者帖。 | 已检查 | 只核发行档与具名预告，不由此证明模型可用或新技术机制。 |
| SRC-ANTHROPIC | [Anthropic News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)按公开字段转北京，邻点 09-19 与 09-24，本窗未见。 | 已检查 | 限可读新闻档，不代历史研究全表。 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/09/)及[DeepMind 刊目](https://deepmind.google/research/publications/page/9/)：Step-by-Step、Tracr 已有早稿；[LMDX v1](https://arxiv.org/html/2309.10952v1)是 Google Research/Cloud 联署，同 arXiv 家族。Self-Predictive 刊目有当日官方日标。 | 已检查 | [出版入口回放](https://web.archive.org/web/20230922124758id_/https://research.google/pubs/)未恢复本窗结果列表；Self-Predictive 无带本窗公开时点的确版，不以会议稿补公开时钟。 |
| SRC-META-AI | [Meta 刊目第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)的具名点云条目按范围关闭；另以 [10917 v1](https://arxiv.org/html/2309.10917v1)核本窗 Meta 联署语音论文，与 arXiv 去重。 | 已检查 | 限刊目与具名补证，不据此把其它刊目归零。 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen#news) / [Qwen-VL](https://github.com/QwenLM/Qwen-VL#news)：精确 UTC 日切片均有效空、无续页，新闻档无本窗条目。 | 已检查 | 限实际分支及更新公告，不能代各渠道首发。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)当窗历史官网精确 CDX 空。 | 受阻 | 缺同期研究目录或具名可定日制品。 |
| SRC-MOONSHOT | 早期官网 master 精确切片有效空无续页，Kimi 官网同期 CDX 空。 | 受阻 | 缺同期博客/部署档。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 只由授权方恢复。 |
| SRC-ZAI | ChatGLM2 main 精确切片有效空无续页；Research 同期 CDX 空。 | 受阻 | 缺机构同期可定日研究公告。 |
| SRC-BYTEDANCE-SEED | 2023 论文目录实取 11/11、无续页，日期邻点 09-09/10-20；Research 同期 CDX 空。 | 受阻 | 缺同期技术博客；论文可见档不代博客。 |
| SRC-BAIDU-ERNIE | ERNIE release/v1.5 与 [develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-09-20T16%3A00%3A00Z&until=2023-09-21T16%3A00%3A00Z)精确切片均有效空无续页；技术博客同期 CDX 空。 | 受阻 | 缺同期可定日原件，分支空不代机构档。 |
| SRC-XIAOMI-MIMO | [厂商披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 于 2025-04 推出。 | 不适用 | 仅限此项目。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)精确 CDX 窗内为空。 | 受阻 | 缺 09-21 机构日期切片或具名技术页。 |
| SRC-ARXIV | Atom 窄主题提交切片 76/76；DataCite 当窗 684 个唯一 DOI，定点回取 HF 新线索的 3 条。同期 CS 总榜与 CL/LG 精确 CDX 空；后邻捕获三个栏目均标 Fri 22 Sep，排除 EPTQ。 | 受阻 | 不能替 Thu 21 Sep New/Cross/Replace；SCREWS 仍未获本窗可用日期证据。 |
| SRC-OPENREVIEW | 定点核 [Self-Predictive Universal AI](https://openreview.net/forum?id=psXVkKO9No) 同名记录，页面与 notes API 都是访问挑战。 | 受阻 | 缺含公开时钟的版本记录；会议稿只取内容识别与范围，不证明本窗正文。 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers?date=2023-09-21) | 当日页 9/9：6 项与旧候选重复、2 项新增送审、1 项范围排除。 | 已检查 | 推荐不证明首发，也不替代同期原榜。 |

## 3. 候选与判断

旧稿局部独立回执见 §6；旧回执仅复用未变化的证据。新增两项已核公开窗口、准入、原版及报告处置。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CoVe v1](https://arxiv.org/html/2309.11495v1) | 2023-09-21 | 把核验回答与原草稿隔离；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 隔离评审上下文](../../../../books/part-07-agent/80-reflection.md#隔离评审上下文也保留最终验收)已分原答锚定、同源盲点与最终验收；实证边界留日报，不把同源重新生成写成额外事实来源。 |
| [OpenChat v1](https://arxiv.org/html/2309.11235v1) | 2023-09-21 | 用 v1 消融区分来源条件和训练重权；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：不是条件加权首次公开，局部评委均分不改 Ch29 的监督质量与条件分账。 |
| [DreamLLM v1](https://arxiv.org/html/2309.11499v1) | 2023-09-21 | 统一交织文图上下文与生成接口；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`；作为接口案例。 |
| [Kosmos-2.5 v1](https://arxiv.org/html/2309.11419v1) | 2023-09-21 | 把定位 OCR 与结构化文档输出分成任务；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION`；只留边界证据。 |
| [FreeU v1](https://arxiv.org/html/2309.11497v1) | 2023-09-21 | 固定扩散模型下调整主干及跳连分量；2 + 1 + 1 = 4。 | 已关闭 | 仅报告 v1 的结构及视觉消融差额；不支持迁移、默认参数或净成本结论。 |
| [Languini Kitchen v1](https://arxiv.org/html/2309.11197v1) | 2023-09-21 | 在同参考设备时间预算下比较训练损失，快配置因此可处理更多 token；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch7 已区分计算量、硬件吞吐和真实完工时间；单设备参考轴不增通用资源分配规律。 |
| [LMDX v1](https://arxiv.org/html/2309.10952v1) | 2023-09-21 | 结构化抽取输出绑定 OCR 片段并做存在性验证；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 逐字转录与归一化](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#faithful-transcription-与语义归一化是不同输出合同)的字段提交条件已写入；写后通过。 |
| [Contextualized ASR v1](https://arxiv.org/html/2309.10917v1) | 2023-09-21 | 让语音转录消费可选文字上下文，反事实换词检验字面提示的收益和错提示代价；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch23 已分声学取证与词面先验；离线词表结果不授实时可见性。 |
| [Auto-ACD v1](https://arxiv.org/html/2309.11500v1) | 2023-09-21 | 融合音视代理生成音文配对，并用同源与异源检索反向结果约束扩池解释；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch27 的语料分布与标签资格仍分账；不从同源检索收益改写声学事实标准。 |

## 4. 证据与知识整合

### [CoVe v1](https://arxiv.org/html/2309.11495v1)

v1 §§3.2–3.4、Tables 1–3：草稿可用于提问；Factored 在作答核验问题时隔离草稿，末尾修订仍能看草稿与核验信息。Llama 65B 的 MultiSpanQA F1，joint 为 0.46、factored 0.48；传记 FactScore 从 few-shot 55.9 到 factor+revise 71.4，但平均事实条数从 16.6 降至 12.3。两类任务及调用数不能混成固定预算的隔离因果，不把较少输出中的较高精度写成已保留原内容。Ch80 已要求分开锚定、同源盲点和最终验收；同模型另开上下文不引入外部事实。

### [OpenChat v1](https://arxiv.org/html/2309.11235v1)

[早期作者仓 9e3293d](https://github.com/imoneoi/openchat/blob/9e3293deef01c5dedd11d7c12c4e4dd686dcd720/README.md)已写条件策略和加权 loss，不只发布了权重。本窗只收 v1 §§3–5：C-RLFT 在此实际优化为固定记录的条件化带权监督；Table 2 约 70k ShareGPT 对照均分完整 77.3、去权重 74.0、去条件 60.5，数值是三个采用模型评委的评测均分。来源类别不是逐条真质量，推理前缀不是独立奖励或性能保证。[Ch29 数据质量](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)已有监督分层；不由这一消融改写通用 SFT 或离线 RL 选择。

### [DreamLLM v1](https://arxiv.org/html/2309.11499v1)

v1 §3 先对齐视觉输入与生成接口，再用交织文图训练，把上下文中的生成查询投影到冻结扩散解码器。语言模型负责生成条件，不直接预测图像像素。§4 的不同图像模型比较并非一律同训练和抽样条件；没有把训练数据的改善与生成接口的边际效果普遍分离。

### [Kosmos-2.5 v1](https://arxiv.org/html/2309.11419v1)

v1 §§2、4 用不同提示输出带坐标的文本或序列化 Markdown，前者核读到什么、从哪里读到，后者核版面与层级如何组织。任务的字符串指标与树编辑指标不等价；合规坐标或结构也不是文本来源真实性证明。结果仅在原版样本和基准条件内成立。

### [FreeU v1](https://arxiv.org/html/2309.11497v1)

较早 [FreeU README 快照 7102b6a](https://raw.githubusercontent.com/ChenyangSi/FreeU/7102b6a5444b24e0640fe32d001b85fbf6095598/README.md)已有无重训演示与作者声明，不以 Git 时钟标公开。v1 机制见 §2.3 Eq. (3)–(7)，只放大半数主干通道并抑制跳连低频；正文指出全通道放大会过平滑，§3.5 Fig. 15 的 Stable Diffusion 对照为图像示例，主干放大本身也会局部抹平纹理。缺可泛化的质量/全链测时对照，不把“免重训”写成“FFT 无成本”，也不以较晚论文数值补 v1；按原 4 分关闭。

### [Languini Kitchen v1](https://arxiv.org/html/2309.11197v1)

v1 §3.1 的参考硬件是 RTX 3090，先测未训练实例同配置的前向、反向及更新吞吐 `v`，用 `T=3600vh` 折算 6–96 小时参考预算下的训练 token，再可在其它硬件按同配置训练。能比较的是参考轴而非等 token 或同实际完工；§4 的 GPT/qLSTM 交点外推不是实测，换架构和硬件可改吞吐排序。[Ch7 工程容量规划](../../../../books/part-01-worldview/07-scaling-law.md#从论文曲线到工程容量规划)已分 FLOPs、占用率和窗口外时间；本案例仅留参考轴的有限用途。

### [LMDX v1](https://arxiv.org/html/2309.10952v1)

v1 §§2.5、2.7、A.2：验证每个 `(实体字串, OCR 片段 ID)` 对；缺 ID 或逐字不包含则丢弃实体，通过后才合并对应词框。§3.4 Table 4 在 PaLM 2-S/VRDU 十样本上，用只保 ID 的序号替换坐标 token 后 micro-F1 从 54.35 降至 39.37；这隔离的是位置提示，不是对后验逐字校验的消融。§3.5 Fig. 4 中 OCR 合行把发票日期错交给相邻字段，值可定位但角色仍错。保留未决/回读原页路径，不将词面门当成事实验证。实际写入只取逐字支撑与字段角色的分界；数值不入书。

### [Contextualized ASR v1](https://arxiv.org/html/2309.10917v1)

§§3–4.1.2/Tables 2–3：Speech LLaMA 在语音表示外读可选文本前缀。对同一 context-trained 模型，原上下文／无上下文整体 WER 11.22%/11.98%，随机替换至 12.07%；同音近似替换使稀有词 WER 23.88%→28.31%，但保原词另加竞争词为 25.59%。这些反事实支持可用字面提示而不是「理解任何上下文」；给真值词只作诊断，不是上线条件。离线全读已观察的音频/文字只把 WER 小幅改为 11.15%，作者报告定制 mask 训练变慢 10%，不等实时流式或完整链路加速。Ch23 的声学信息与词面提示仍须分别验收。

### [Auto-ACD v1](https://arxiv.org/html/2309.11500v1)

§§2–4.1/Table 3：融合音频标注／描述、视频中帧及现有标签，提示生成器剔除不可听元素，得到约 190 万配对；该提示不保证合成文字中的场景真的能从声音识别。基础 AudioCaps+Clotho 上补入 VGGSound 子集 vs 全 Auto-ACD，音→文 R@1 在 Auto-ACD 测试 39.2→48.1，但在 Clotho 24.2→18.5；再做目标微调是另一行。测试 Auto-ACD 约 1K 样本经人工核查，不能反推训练集合逐对都验证；数据源、规模、训练 tokens 不等，不能把变化唯一归于多用视觉提示或断言跨域更强。只报告这组跨数据反侧，不把配对描述当原始证据。

## 5. 缺口与下一步

- **LMDX Books：** [Ch23 逐字转录与归一化](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#faithful-transcription-与语义归一化是不同输出合同)已补字段提交门：按片段 ID 查原样文字、逐字一致才回填词框；角色不明则回读原页或保留未判。该局部门既不验证 OCR，也不验证抽取值扮演的字段角色；保留 raw/normalized 各自合同。两名独立读者指出多片段的配对约束须写清；已按原始算法修正，Euler 已重新检查落盘正文、链接和相邻职责。
- **本窗终态保留项：** Thu 21 Sep 官方 New/Cross/Replace 缺当期榜、同期分栏邮件/导出；仅收到对应原件才定点重开，不以 DOI 补检作全覆盖。[SCREWS](https://arxiv.org/abs/2309.13075v1)公告组合跨日，作者镜像不定日，09-26 索引也不替原榜；只在该篇当批记录或可核历史公开链到达时重开。EPTQ 已由 Fri 22 Sep #16 证实窗外，不再请求。Self-Predictive 仅在带可核本窗公开时点的正文到达时重开；其它机构按 §2 的具名同期原件重开，混元仍暂停，仅授权后恢复。上述缺件不用于正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Codex 主线程（非日报作者）；Ch23 写后由 Euler 独立验收，Archimedes 另核原图和伪代码

结论：通过

独立局部回执（Codex，非 Hegel 原稿作者）：七项 exact v1 与日期约束可保留，作者新增修正见 §5，不能自签。核 CoVe Factored 只隔离核验作答；DreamLLM 与 Kosmos-2.5 不把生成条件、OCR、结构读出或事实互相代替。核到 Google 5 月/1 月旧稿不重计，EPTQ 不在本窗；DALL·E 3 只采用有时点的预告。仅为旧七项回执。

新增证据回执（Codex 主线程，非作者）：实读 HF 9 项及页尾，CoDyNeRF 的单主体外观先验不扩大到一般世界模型；点验 Meta/Google 联署与 ERNIE 实际分支边界，未把分支空当机构归零。ASR 与 Auto-ACD 两项均核 exact v1、当窗登记区间、各自原对照的反退及仅报告判断。另核 CoVe Factored 的输入边界与 Ch80 主线、OpenChat 早期作者仓和 v1 消融、FreeU 早期规模及 v1 的有限对照、Languini 3090 参考小时不等实测完工时间；LMDX A.2/Alg. 2 各值查片段和字面，Table 4 是位置替换而非验证门消融。
