# 2024-01-10 Daily 作者补检与续跑

只记来源日 2024-01-09 北京时间（UTC 01-08 16:00 至 01-09 16:00，右开）。首批未变化的 17 项复用 [Aquinas 回执](INDEPENDENT_FIRST.md)。本文件不替代独立复核。确版 arXiv HTML 和官方读取响应暂在 `/private/tmp/asd-author0110/`；报告保留可复查链接。

## 机构与工程原件

- **Seed：** 见[实际返回列表和替代入口复核](#seed-实际列表与替代入口)。没有返回 `sub_article_list` 的页是欠缺字段，不是有资格判零的空数组。
- **DeepSeek：** [Base 确版 README](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base/raw/5704d63d071b10124a7182e0ccec24906a5660b6/README.md) 01-09 07:47:01Z；[Chat 确版 README](https://huggingface.co/deepseek-ai/deepseek-moe-16b-chat/raw/57706ceb000eb0a6ab2e81ff8f32c9e9a4982941/README.md) 01-09 07:48:26Z，链接现在的 GitHub 主线不能证明主线当时已公开。[GitHub 截止查询](https://api.github.com/repos/deepseek-ai/DeepSeek-MoE/commits?until=2024-01-10T00%3A00%3A00Z) 空；[官方账号推送投影](https://cdn.syndication.twimg.com/tweet-result?id=1745304852211839163&token=0) 给 01-11 04:41:17Z；[论文 v1](https://arxiv.org/abs/2401.06066v1) 01-11 17:31:42Z 是提交。三个时钟不能互换。
- **Qwen：** [PR #934](https://github.com/QwenLM/Qwen/pull/934/files) 的 CUDA 12.1 Docker 可选 `BUNDLE_VLLM=true` 路径把 fschat 0.2.34 固定回 0.2.33，vLLM 固定 0.2.7 不变；没有模型/kernel/调度改动，排除为依赖回退。另 [29fea23](https://github.com/QwenLM/Qwen/commit/29fea23f874e3e021e67312dba1da307a3fb5fee) 把 KV 量化文档中 CUDA 文件名 245/356 的错字修为 256；[01-04 Qwen-7B-Chat 确版](https://huggingface.co/Qwen/Qwen-7B-Chat/tree/8d24619bab456ea5abe2823c1d05fc5edec19174) 有两份 256 文件；[modeling_qwen.py 的加载处](https://huggingface.co/Qwen/Qwen-7B-Chat/blob/8d24619bab456ea5abe2823c1d05fc5edec19174/modeling_qwen.py#L308) 两开关都启用才检查，缺文件或 import 失败时不激活自定义 kernel。纠错不构成新 kernel 或性能结果；此排除需独立复查。
- **ChatGLM3：** [PR #717](https://github.com/zai-org/ChatGLM3/pull/717/files) 在 base/chat 微调 demo 以 `resume_from_checkpoint is not None`（并非真值检测）启用，扫描目录取最大的数字后缀，不校验完整 manifest；Python 中硬拼反斜杠路径且 shell demo 经 POSIX 执行，不能写成 Linux 上可靠恢复。仍需核实 PR 行为是否改变 train state 保证，以及 base/chat 和脚本实际影响，不声称做了恢复测试。
- **日切片边界：** Google Research 博客一月页列 01-08、11、12、18、23、26、31；[DeepMind 第 7 页](https://deepmind.google/research/publications/page/7/) 第 9 条为 01-10 的 Distributional RL，第 10 条为 01-04 AutoRT，到这里停止。第 6 页尾在 01-17、第 8 页首在 12-09，都不含 01-09；Google Research 论文侧仍不能用当期博客替代。OpenAI 已读 01-08 22:30:35Z、01-10 11:05:28Z/21:37:27Z 三版 Research 首屏，各显示 20/168、最新卡 2023-12-14。Anthropic 01-19 Research 日期夹 01-14/12-07，01-17 News 头条 12-19 后接 12-07；只结算挂在两个官方目录的事件。Kimi 当前博客实见下界 05-29、当窗 Cookbook 公共主线空，[01-18 回放](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/) 只见旧 web app shell。Meta 01-02 Research 是主题目录，不是 01-09 日清单。Z.ai 01-19 和 MiniMax 01-12 旧站回放只见壳/ICP备案。百度云 [01-10 端云合作原件](https://cloud.baidu.com/news/news_a0e7f901-32f7-4ff6-adda-3e711ecea673) 为窗外且不披露主要模型/系统机制。小米 2025 Q1 发布只证明 MiMo 来源不适用，非百度、MiniMax 等既有机构无命中的证明。
- **llama.cpp：** [#4742](https://github.com/ggml-org/llama.cpp/pull/4742) 01-09 07:58:55Z 合入；[实际差分](https://github.com/ggml-org/llama.cpp/pull/4742/files) 在 shared-memory 大小满足时缓存中间值，否则用输出缓冲作为临时存储；常规 shape 有专门化，FP16 分支受编译选项约束，AMD HIP 分支保留 FP32。测试把一个 softmax shape 改成确定种子的多尺寸 NMSE 检查。作者 llama 7B Q4_0：局部 kernel 2.4×，RTX 3090 pp512 3462.88→3527.40 t/s，tg128 136.90→136.73；GPU、prefill 和 decode 分开，不外推长序列容差或整体服务收益。另 [#4828](https://github.com/ggml-org/llama.cpp/pull/4828/files) 将 IQ2_XXS/Q8_K 的类型/批向量加载改成已有的 ggml 兼容封装，未更改量化格式。 [#4825](https://github.com/ggml-org/llama.cpp/commit/1fc2f265ff9377a37fd2c61eae9cd813a3491bea.patch) 仅改 usage 的 `-gat`→`-gaw`；不是 group attention 参数处理或 kernel 变化。另两 README 行与取公开散文的脚本无领域设计增量。
- **TensorRT-LLM：** [#848](https://github.com/NVIDIA/TensorRT-LLM/commit/12e82e30) 只为 high-level API 增加 pybind 构建说明，排除。[#846](https://github.com/NVIDIA/TensorRT-LLM/commit/d879430b) 是批量更新，作者实际读 `inferenceRequest.h` 的 context/generation logits 分开请求、`lora_weights` 同 `lora_config` 的模块/层/rank 配对，以及 `llmRequest.h` 对非 GPU 权重的整张 copy；TP/PP 局部复制仍 TODO。只提这两条相邻的请求接口变化，不论证 engine 全路径，也不把编码器/解码器模型样例等其余文件当此次投影已复核。

## Replace 与 Cross

本窗待核（以 01-09 原榜及各精确版历史匹配，当前最新版不代表当时）：

| 原榜 | 精确差分停点 |
| --- | --- |
| R587 CRFM 交互评价 | [v4](https://arxiv.org/abs/2212.09746v4) → [v5](https://arxiv.org/abs/2212.09746v5)；v5 提交 01-05 22:09:26Z，非本窗发布秒 |
| R633 Data Kernels | [v2](https://arxiv.org/abs/2305.05126v2) → [v3](https://arxiv.org/abs/2305.05126v3) |
| R635 self-attention clustering | [v3](https://arxiv.org/abs/2305.05465v3) → [v4](https://arxiv.org/abs/2305.05465v4) |
| R674 Format Consistency | [v1](https://arxiv.org/abs/2307.15504v1) → [v2](https://arxiv.org/abs/2307.15504v2) |
| R705 TextBind | [v3](https://arxiv.org/abs/2309.08637v3) → [v4](https://arxiv.org/abs/2309.08637v4) |
| R707 Complex Instructions | [v1](https://arxiv.org/abs/2309.09150v1) → [v2](https://arxiv.org/abs/2309.09150v2) |
| R721 ResidualTransformer | [v1](https://arxiv.org/abs/2310.02489v1) → [v2](https://arxiv.org/abs/2310.02489v2) |
| R749 GTP-ViT | [v1](https://arxiv.org/abs/2311.03035v1) → [v2](https://arxiv.org/abs/2311.03035v2) |
| R786 LLMind | [v1](https://arxiv.org/abs/2312.09007v1) → [v2](https://arxiv.org/abs/2312.09007v2) |
| R829 SecFormer | [v1](https://arxiv.org/abs/2401.00793v1) → [v2](https://arxiv.org/abs/2401.00793v2) |
| R843 TPC-ViT | [v1](https://arxiv.org/abs/2401.01470v1) → [v2](https://arxiv.org/abs/2401.01470v2) |
| R846 GOAT-Bench | [v1](https://arxiv.org/abs/2401.01523v1) → [v2](https://arxiv.org/abs/2401.01523v2)；只核防御评价协议的非操作变化 |
| R859 BA-SAM | [v1](https://arxiv.org/abs/2401.02317v1) → [v2](https://arxiv.org/abs/2401.02317v2) |
| R864 Sparsity Crafting | [v1](https://arxiv.org/abs/2401.02731v1) → [v2](https://arxiv.org/abs/2401.02731v2) |

C489/EAT v1 与 C490/DiarizationLM v1 复用 [独立回执](INDEPENDENT_FIRST.md) 中的名义发布时刻、当窗原榜与 DOI 登记组合，只记本窗 v1 公开事件，不声称 eess.AS 整栏覆盖或没有任何更早附件。两项技术证据已进日报 §4。

## 具名差分结果与待校准

对 13 对可读 HTML 对照方法段落、图表题注和行；R843 用 v2 PDF 与 v1 HTML 对照定位。以下为作者初判，范围不是素材字节等同证明。明确不收的纠错/设计反证仍进非作者样本。

| 榜位 | 受影响材料与作者初判 |
| --- | --- |
| R587 | v4→v5 的 510 个正文/标题/图题范围仅一段致谢变更；表格行一致。排除：无当窗交互评估协议变化。 |
| R633 | 76 / 76 个正文/标题/题注，受影响的 BERT/基准、neighborhood graph/RDPG 对照是引用排布和表述，未见新评价方法、数据或结果表；排除该修订，不复用 v1 为本窗。 |
| R635 | v4 的 Fig. 2 排版、证明 §6 的 Part 2 将引用改为 Piccoli–Rossi Proposition 4，Part 3 补转引 Theorem 3；稳定性估计编号与参数条件未见新的主结果。排除为证明归引变化，独立核证时关注式 (6.9)/(6.11)，不作新 LLM attention 结论。 |
| R674 | 初步独立校准排除，作者已复对：[v1](https://arxiv.org/html/2307.15504v1) 表 6 的 Flan EM/ROUGE-L 两行与 [v2](https://arxiv.org/html/2307.15504v2) 附录 C 表 7 相同；v1 表 4 到 v2 附录 B 表 6 的五个去噪采样预算数值一致，T5 尺度 v1 图 4 到 v2 图 5 也不是新增。v2 新图重绘旧表，附录 D/E 说明示例与训练参数，未改变主要主张。不纳入当窗候选。 |
| R705 | [v3](https://arxiv.org/html/2309.08637v3) 已有人评、图像生成 CLIP/LPIPS 及 MME/MMBench；[v4](https://arxiv.org/html/2309.08637v4) 增量是 §6 表 5 的三维拆分人评、表 6 新 FID 列及表 7 的 MM-Vet 列。表 5 是抽 100 条的四级标注，TextBind 对 LLaVA 在指令遵循 3.99/3.59、上下文理解 3.82/3.56，但信息量 3.72/3.78；MM-Vet 19.4/23.4 亦非全胜。只核增量及对照条件，不能说首次图像对照或全维度优胜。 |
| R707 | v2 §3 新增 benchmark evaluation 小段及表 1 长度 N/A 标记与统计表述（如 BS(S) 的输入长 0→N/A），四类准则无新增，未见性能结果表新行。作者建议排除：是分母/不适用标注清晰化，独立仍查明无 benchmark 版本替换。 |
| R721 | 同一共享基矩阵加分层低秩残差，§4 ASR Transformer 18 层/k=1,3,6,9,18 与两张结果表相同；Figure 1 图注只改拼写/陈述。排除 ICASSP 接收不等新机制。 |
| R749 | v1/v2 结构化正文、图题和表格行文字相同，WACV oral 接收标注不构成传播机制变化。排除发布标签；不推断图片文件字节一致。 |
| R786 | v2 仍是原有 LLM/设备与场景编排；近半段落重写，已定位一处表内实例显示修正，未见改变任务执行/回滚的工程契约。建议排除当前明示增量，待独立仅核系统接口与评测，不使用身份推断或可执行设备操作场景。 |
| R829 | [v1](https://arxiv.org/html/2401.00793v1#S4.SS2) §4.2.1 在 erf 中段 ±2.5 拟合 7 阶分段多项式，[v2](https://arxiv.org/html/2401.00793v2#S4.SS2) 改为 ±1.7 内 7 项正弦 Fourier 近似；区间外均用饱和值，两版的 LayerNorm/Softmax 小节换序，仍分别使用 Goldschmidt 逆平方根/2Quad 加 Goldschmidt 除法，不说三个算子都换近似族。两版表 3 BERT Base SecFormer total 为 20.462/19.513s，MPCFormer 为 18.617/18.591s；1 个 total 小于另一个不表示同精度预算胜出，GLUE 单独看表 2。表 4 中段测试区间从 ±3 到 ±5；这是测试输入域，和 erf 分段边界不是一回事。§5.1 同报三台 V100、双计算/一辅助半诚实，链路 10 Gb/s→10 GB/s，表 3 的通信列也从 Gb（LayerNorm 列为 Gb/s）写为 GB。真实链路和可比测量须有原始运行配置；不猜单位，不跨版相除，不外推安全或性能。 |
| R843 | [v1](https://arxiv.org/html/2401.01470v1) 合订附录 §2 报告未能复现公开吞吐，主要依赖 FLOPs；[确版 v2 PDF](https://arxiv.org/pdf/2401.01470v2) 的 Experiments 段本身标明一张 A100、只测 forward（PDF 印刷 §4.1 附近，定位在 §4.2 前一段），训练八张 A100 不得混入。作者另链 [补件](https://drive.google.com/file/d/15LhYlBdCXtompA0_TLAp_ZJb4_sq2N5V/view?usp=sharing) 只是数值旁证，不另记首公开；只核前向证据改口，不推整流水线、同 batch/SLO 或全模型提速。 |
| R846 | [v1](https://arxiv.org/html/2401.01523v1)→[v2](https://arxiv.org/html/2401.01523v2) 的结果正文模型数量由 13 修为 11；两版 Results 表 2、3 各有相同的 11 个具名模型行。只校准文字分母纠错，没有新实验，不采“表现未异常高”作为无污染证明，也不采题样或生成恶意内容。 |
| R859 | BA-SAM 两版正文段、图题和表格行一致；当前版本范围未见 attention mask 或对照变化，排除该修订，不重算同家族。 |
| R864 | v2 仅少数引文/署名点变化；Top-2 router 公式文本和结果表行未见实质变化。排除该修订，不移动 dense-to-MoE 母事件。 |

首批 17 个确版已由 [独立回执](INDEPENDENT_EVIDENCE_FIRST.md) 关闭。按 [增量正式准入回执](INDEPENDENT_SECOND_ADMISSION.md)，R705/R829/R843/R846、ChatGLM3 #717 和 llama.cpp #4742 的作者证据已并入日报 §3–4，等非作者核确版与 Books。R674 是具名排除，TensorRT-LLM #846 是归窗隔离，不混作候选。

## 增量工程确版停点

- **ChatGLM3 #717：** [合入确版](https://github.com/zai-org/ChatGLM3/commit/fc2d7e9dae33c9a1abc8d1876fbbfd299301723a) 的 `finetune_basemodel_demo/finetune.py` 和 `finetune_chatmodel_demo/finetune.py` 将旧的显式路径转交改为非 `None` 即进入自动选择，以目录名的数字后缀选最大步数。两处都没有验证选中的 checkpoint 文件完整，还在 POSIX demo 路径用反斜杠拼接；五个 shell 入口将标志默认设为 True。训练状态恢复必须与权重可加载分开；源码只支持这个行为变化和反证，不支持功能标题里的“最后完成点”或可靠续训承诺，未跑恢复测试。
- **llama.cpp #4742：** [合入确版](https://github.com/ggml-org/llama.cpp/commit/8f900abfc09851e281bc9027e0ab2f16bf079b29) 共享内存由每 block 可用容量决定，放不下退回输出 scratch；CUDA 半精度由 `GGML_CUDA_F16` 分支选择，AMD HIP 显式禁用，不能说所有 GPU 统一 FP16。PR 的 2.4× 是 profiler 中 softmax；RTX 3090、llama 7B Q4_0、pp512 3462.88→3527.40 t/s，而 tg128 136.90→136.73 t/s。测试变成多尺寸 NMSE，作者单项困惑度不代表长上下文严格容差，未独立运行。准备按局部访存/数值路径与整请求收益分开核。
- **TensorRT-LLM #846（归窗隔离）：** 现有确版 commit JSON 只有 author/committer time（都为 01-09 13:03:35Z）及签名状态；缓存 PR files 能看差分但没有提交到公开主线的公开时间。主对话报告 PR 元数据 403，本次没有重试。确版只用于材料识别：可见 pybind/LLM request 对 LoRA 参数配对、runtime 按请求 ID、模块、层和 rank 填指针，以及 logits 的双开关；不用于宣称本窗发布、全部引擎消费者或生命周期。仅当带时间的 PR 合并/公开记录、同期提交回放或等价公开事件能绑定这一 commit 后重开。

## 来源重开

对 Google Research `/pubs/`、Meta `/research/` 与 `/blog/`、Kimi 旧站、智谱旧站、Qwen 官博首页、文心旧站跑了 URL 精确 CDX 01-08 至 01-12、状态 200，各无回放记录；MiniMax 只有 01-12 备案壳。空回放不证明无发布。百度另从 [千帆官方模型变更记录](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 实读 2024 年 1 月整个小节 8 条，01-08 的 ERNIE 3.5 参数变更之后跳到 01-11 的 Mixtral/文心一格，和 01-10 的公告/合作日不是一回事。

仍缺历史公开目录的源按各自入口重开：Google Research 论文需 01-09 标签所在的完整官方页或日期可证的搜索回复；Meta 要 FAIR 的当时目录/发布帖，不接受 01-02 首页；Kimi、Z.ai 和 MiniMax 要当时可读取的原站技术清单或作者带时点的发布原件，不接受 app 壳或组织建仓时间；Qwen 要当期博客索引/作者推送，当前提交范围只证明两个具名事件。DeepSeek Chat 的 [CDX 窗边界查询](https://web.archive.org/cdx/search/cdx?url=huggingface.co%2Fdeepseek-ai%2Fdeepseek-moe-16b-chat&from=20240108&to=20240112&output=json&filter=statuscode%3A200) 仅出 01-11 23:31:34Z；当前 API 的仓库 createdAt 和 today public 不能组成历史公开证明。恢复材料到达只重开对应行，不重跑首批与其他日期。

### 终态保留复查

以下标记仅指可用历史入口的作者停止点。它们不是零命中、覆盖通过或候选正面证据。

- **Google Research 论文目录：** 拿现行站点前端的 filter 参数做同站核对，`year=2024` 不选中复选框，实际的 [`category=2024`](https://research.google/pubs/?category=2024&sort=publication__year) 选中，初页 1–15/730、49 页，排序栏只给 Year 而无月日。 [C490 标题查询](https://research.google/pubs/?search=DiarizationLM) 实得 1/1，[详情](https://research.google/pubs/diarizationlm-speaker-diarization-post-processing-with-large-language-models/) 只给年份 2024 和 Interspeech，不给日。保 DeepMind 日期切片与 Research 一月博客的已检查部分；年表不逐页读成日表。当前精确题名另见 C460、R704；技术出处与原榜的 C460 arXiv 事件、R704 替换事件分开。仅在站方 01-09 公开日索引、同期归档页或带可证日期的具名原件恢复时重开论文侧。
- **Meta FAIR：** Blog 精确 URL 的 01-01–16 CDX 只列 01-02 02:16:09Z、01-04 11:00:27Z；[01-04 回放](https://web.archive.org/web/20240104110027id_/https://ai.meta.com/blog/)最新可见 Research 卡是 2023-12-07。旧 Publications 路径无同窗捕获，但已从[具名日卡及原页](#meta-具名摘要及附件)恢复 W4A16 SplitK 官方摘要。只剩历史 Blog 日切片和该附件当日同版全文可见性，不用旧入口失败否定已实见的记录。
- **ByteDance Seed：** [论文和博客页计数差及替代入口](#seed-实际列表与替代入口)使前次目录完成判断降为终态保留；仅实际有日期、名称的记录可结算，不把缺字段作零。
- **Qwen：** 当窗 Qwen/Qwen-VL Git 主线实际边界和 #934/29fea23 的独立排除保留，原 [QwenLM Blog](https://qwenlm.github.io/blog/)重定向说明、[当前 Qwen Blog](https://qwen.ai/blog)以及旧 URL 01-01–16 CDX 都未提供当日历史清单。只重开带日期的早期博客或其他具体作者发布，不重审上述两个 diff。
- **Moonshot/Kimi：** 除当前平台 [Blog](https://platform.kimi.com/blog)和旧站 01-18 壳，[官方更新日志](https://platform.kimi.com/docs/changelog)可读月份实际止于 2024 年 4 月；旧站严格 URL 01-01–16 CDX 空；组织历史与 Cookbook 主线查询不代当日技术发布。需早期带时点且载有可相关技术内容的首发页、官方仓公开 PR 或可证回放。
- **Z.ai：** #717 关闭不证明其余研究目录覆盖。[官方发布日志](https://docs.z.ai/release-notes/new-released) 实见下界到 2025-09-30，替代 GLM-4-V 旧指南入口当前响应 404；旧主页回放是壳、Research 精确 URL 01-01–16 CDX 空。需能重建 01-09 Research 相关时段的目录或被归档的具名原文。
- **MiniMax：** [现行新闻](https://www.minimax.cn/news)与英中 Research、Agent Tech Blog 均无可核旧日清单；公共组织按创建排序的实际首个仓 MiniMax-01 是 2025-01-14，旧站 01-12 回放只有备案壳，旧博客精确 URL 01-01–16 无 200 归档。需可读的同期目录或带日期、实质机制的官方技术正文。
- **DeepSeekMoE 日期隔离：** 新补 [Base CDX 精确查询](https://web.archive.org/cdx/search/cdx?url=huggingface.co%2Fdeepseek-ai%2Fdeepseek-moe-16b-base&from=20240108&to=20240112&output=json&filter=statuscode%3A200) 在所求范围仅 01-11 23:32:18Z；Chat 查询仅 01-11 23:31:34Z；都晚于本窗且不是首次可得证明。窗内仓库 commit 和后到官方推送均不作早期公开证明，仅到手当时公开镜像/发布原件再重开。
- **按需和暂停：** N170 的 OpenReview 论坛和两份公开 Notes 请求（api、api2 的同一 ID）均返回验证提示，API HTTP 403，未得到正文或公开版次。论坛 URL 精确 CDX 01-01–16 无可读快照。同名 [ICLR 出版条目](https://proceedings.iclr.cc/paper_files/paper/2024/hash/03df5246cc78af497940338dd3eacbaa-Abstract-Conference.html) 与 v1 的提交记录各只证自身日期，不把挑战或空 CDX 写作无早稿。TensorRT-LLM #846 维持现有 403 与原件恢复条件，本轮未重试。混元以授权恢复为先决，本轮未访问。

### Meta 具名摘要及附件

- 准确入口：[FAIR Publications 搜索第 20 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20) 的缓存 `/private/tmp/asd-0112-inst-meta-pubs20`，仅作具名引证，不加载其他日报。第 20 页实见一张 01-09 卡片。[FAIR 原页](https://ai.meta.com/research/publications/accelerating-a-triton-fused-kernel-for-w4a16-quantized-inference-with-splitk-work-decomposition/)也标 January 09, 2024：题名与摘要明确瘦激活矩阵、方形权重及 W4A16 反量化与 GEMM 融合，沿 K 分工。只结算官方署期摘要的机制信息；不从摘要采用性能百分比。
- 走原页当次 **Download the Paper** 的正常链接，HTTP 200，`application/pdf`，8 页、1,382,755 字节。原附件 `/private/tmp/asd-20240110-meta-w4a16-official-response`，SHA-256 `1a953bd9b65eb39872a4a9a6dd3c0df2a5a4e98feae1da4f2d9ca0e48df5cc95`。PDFKit 给出 CreationDate / ModDate 均为 2024-01-12 21:33:38Z，晚于报告源窗；这是文件内嵌自述日期，不是发布日志，也不否定另一个更早附件曾存在。
- 与精确 [arXiv 2402.00025v1](https://arxiv.org/pdf/2402.00025v1) 对读：两文件字节不同，八页 PDFKit 文本比较仅首屏 arXiv 版本页眉和文件元数据不同，方法、表、正文引用文字一致；这不认证图像对象逐字节相同。当前附件的 §2.1 原子合并争用、§3 的局部 kernel 与不同硬件/shape 对照只用于识别版本，不写进 01-09 证据分母或 Books。01-05 是 arXiv 提交日，不是同窗公告；两份现在可读的 PDF 都不能反证或补证 01-09 同版全文可得。终态恢复须有同窗官方附件捕获、可定时的同版作者公开副本或能绑定版本/内容的公开记录；如仅证可审的实施制品，只重开对应制品的贡献边界。

### Seed 实际列表与替代入口

论文及博客按 2024 年降序，用 0/20/40 返回页和语言分开结算，日期取 `ArticleMeta.PublishDate` 转北京时间。以下是目录标记，不直接作为外链首发时间：

| 切片 | 实见与具名主题 |
| --- | --- |
| 英文论文 | 19+18+10，共 47 个唯一 ArticleID / 声明 52，所见日期 01-19 至 12-19。最近一项 [Depth Anything](https://arxiv.org/abs/2401.10891)（01-19，视觉深度估计）；[MegaScale](https://arxiv.org/abs/2402.15627)（02-23，训练系统）、[ByteCheckpoint](https://arxiv.org/abs/2407.20143)（07-29，训练检查点）和 [HybridFlow](https://arxiv.org/abs/2410.19256)（10-02，RLHF 执行系统）是后来可见的系统主题，不回填 01-09。 |
| 中文论文 | 0/20/40 三页都声明 52，但都没有 `sub_article_list`；没有可核具名条目，不能将缺字段折成零。 |
| 中文／英文博客 | 分别 2/43、2/31，后续页均未返回列表字段，包含各自 `has_more=false` 的末页。两种语言实际是 [10-11 清华 AIR 联合研究中心](https://seed.bytedance.com/en/blog/bytedance-and-tsinghua-air-establish-joint-research-center-to-advance-industry-academia-research-collaboration-on-large-models)（大模型产学研合作）及 [12-12 北大联合实验室](https://seed.bytedance.com/en/blog/peking-university-bytedance-doubao-large-model-system-software-joint-laboratory-established-focusing-on-key-issues-in-ai-system-software)（智能软件和大模型系统软件合作），非四个事件、非当日技术发布。 |

实际替代入口：官方 [Research](https://seed.bytedance.com/en/research) 与 [Public Papers](https://seed.bytedance.com/en/public_papers) 正常返回现代页，[Frontier Research 博客分类](https://seed.bytedance.com/en/blog_list/frontier-research)当前所见切片是后来条目；[旧 team.doubao.com](https://team.doubao.com/) 正常重定向到现行 Seed 中文首页，不能恢复旧内容。Seed 首页、Research、Public Papers 及旧团队首页各自的 01-01–16 精确 URL CDX 查询均 HTTP 200 空索引；公开 GitHub 组织页面可读但非历史期目录，按仓创建排序的公开 API 回 HTTP 403，不作零结果。默认语言尝试提高 count / 改升序，仍只返回原 20 页游标、缺列表或相同两条合作卡，未补回目录。在 01-09 只可作外部保留，恢复需官方有日期的完整历史技术清单、缺页响应或真正在本窗公开的具名原件；不追未显示记录的假想题名。
