# W09 周源、触发项及初筛原件

窗口北京时间 02-23 至 03-01，见 [Daily 复用](DAILY_REUSE.md)。这里记录实际入口和初筛，不是独立准入回执；日源未重扫。GitHub release 卡片取 `released this` 后的 `datetime`，不取 `Verified`、tag 或 commit 时间；PyPI JSON 取指定版本的 `urls[].upload_time_iso_8601`，不是同一个发布记录。目录按本周范围和研究主题停止，不扫描全年或每次提交。

## 周源：机构作者目录

| 来源 | 实际入口、界限和判断 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 与 [Saba](https://mistral.ai/news/mistral-saba)（02-17）→[OCR](https://mistral.ai/news/mistral-ocr)（03-06）的官网技术发布边界；未见相应类型的当窗贡献。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 和 [Research 历史切片 o=81](https://allenai.org/research?o=81) 02-11→02-25 olmOCR→03-26；[olmOCR 技术发布](https://allenai.org/blog/olmocr) 与论文 v1 的额外评估分别在 [02-26](../../../02/26/README.md#4-证据与知识整合)及 [02-27 Daily](../../../02/27/README.md#4-证据与知识整合)已审，不重复。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见近期索引中 2025 最早为 05-29；[Blog](https://bfl.ai/blog) 显式旧条目 01-16→05-29，[sitemap](https://bfl.ai/sitemap.xml) 对照现存 Blog/Research 路径（`lastmod` 不是时戳）；未见当窗机制原件，当前索引不能证明所有历史已撤/迁页面无命中。 |
| SRC-PHYSICAL-INTELLIGENCE | [Research](https://www.pi.website/research) 查中 [Hi Robot](https://www.pi.website/research/hirobot) 作者发布，作者日期与 arXiv 归并沿用 [02-28 Daily](../../../02/28/README.md#4-证据与知识整合)，不另立家族。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 当前旧档 2024-12-02→2025-09-16 的可见空档；没有这组官方索引上当窗发布，不覆盖非索引材料。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 与 [主页](https://ssi.inc/) 当期相邻 2024-09-04→2025-07-03；机构更新无本窗技术论文。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) / [News](https://reflection.ai/news) 没有可核的 2025 年 2 月完整旧档；现行条目和官网具名主题检索仅辅助，不能当覆盖。恢复需跨度明确的同期官方目录或可定位的带日期作者正文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) / [主页](https://amilabs.xyz/) 的官方公开启动为 2026-03-10；该来源在本窗不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 旧端最早可见 2025-09-10，结合 [News](https://thinkingmachines.ai/news/) 不把创立/人员公告当研究；不借后来的技术稿补本窗。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 02-20 SYNTHETIC-1→02-28 [融资与路线说明](https://www.primeintellect.ai/blog/fundraise)→04-15 INTELLECT-2。02-28 为说明和回顾，未建立独立技术增量；不采用文中与本项目安全边界不合的材料。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 01-30 [TAID 日文和 TinySwallow](https://sakana.ai/taid-jp/)→[02-25 英文整理](https://sakana.ai/taid/)→[03-03 纠错回顾](https://sakana.ai/ai-cuda-engineer-post-mortem/)→03-04 公司消息；版本和测量排除见下。 |
| SRC-RECURSIVE | [Recent Stories / 主页](https://www.recursive.com/) 的 2026-05 公开启动；历史窗口无该正式来源。 |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 现列最早 2026-05；没有恢复 2025 的带边界研究目录，不凭当前卡片断言机构不存在。 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1](https://github.com/SandAI-org/MAGI-1)、[MagiAttention](https://github.com/SandAI-org/MagiAttention)；现存制品与最早可定位的 2025-04 公开更新在窗后，不将后续版本日期当同名技术首公开。 |
| SRC-EVERMIND | [EverCore / 主页](https://evermind.ai/) 与 [2025-12-12 公司公开 EverMemOS](https://www.prnewswire.com/news-releases/ai-infrastructure-company-evermind-released-evermemos-responding-to-profound-challenges-in-ai-302640548.html) 可证后续公开，未恢复 02 月带时间边界的同源目录。 |
| SRC-METR | [Research](https://metr.org/) 官方 Blog 窗口邻接 02-14、03-05；[02-27 评估说明](https://metr.org/blog/2025-02-27-gpt-4-5-evals/)与 OpenAI 同核心，见下；不是第二个 GPT-4.5 模型或独立实验线。 |

## 周源：实现与发行

以下日期为原 release 卡显示的近邻 UTC 日期，只有实际当窗条目才按原时刻转北京日。`pN` 都是按当次请求的动态分页，另列版本作稳定停点。不用 stable release 排除所有未打标提交。

| 来源 | 实际切片与停止位置 |
| --- | --- |
| SRC-PYTORCH | [releases p2](https://github.com/pytorch/pytorch/releases?page=2)，v2.6.0 (01-29) → v2.7.0 (04-23)，主发行无窗内卡片。 |
| SRC-MEGATRON-LM | [releases p5](https://github.com/NVIDIA/Megatron-LM/releases?page=5)，v0.11.0rc0 (02-20) → v0.11.0 (03-14)；不把日常 commits 当每周候选。 |
| SRC-DEEPSPEED | [releases p4](https://github.com/deepspeedai/DeepSpeed/releases?page=4)，v0.16.4 (02-20) → v0.16.5 (03-27)。 |
| SRC-VERL | [releases p2](https://github.com/verl-project/verl/releases?page=2)，v0.2.0.post2 (02-21) → v0.3.0.post0 (03-30)。 |
| SRC-VLLM | [p7](https://github.com/vllm-project/vllm/releases?page=7) / [p6](https://github.com/vllm-project/vllm/releases?page=6)，v0.7.3 (02-20) → v0.8.0rc1 (03-17)；不同 PyPI stable 上传不作时间替代。 |
| SRC-SGLANG | [p5](https://github.com/sgl-project/sglang/releases?page=5)，v0.4.3 (02-14) → v0.4.4 (03-13)；[0.4.3.post2](https://pypi.org/pypi/sglang/0.4.3.post2/json) (02-17) / [post3](https://pypi.org/pypi/sglang/0.4.3.post3/json) (03-06) 的发行分界无窗内 post。 |
| SRC-TRITON-LANGUAGE | 当前 releases 首页未达窗口；直接核 [v3.2.0](https://github.com/triton-lang/triton/releases/tag/v3.2.0) (01-22) → [v3.3.0](https://github.com/triton-lang/triton/releases/tag/v3.3.0) (04-09)，[3.2.0](https://pypi.org/pypi/triton/3.2.0/json) / [3.3.0](https://pypi.org/pypi/triton/3.3.0/json) 独立查 wheel。范围是语言的命名发行，不是 Triton Inference Server。 |
| SRC-FLASHINFER | [releases p37](https://github.com/flashinfer-ai/flashinfer/releases?page=37) / [p38](https://github.com/flashinfer-ai/flashinfer/releases?page=38)，v0.2.1.post2 (02-17) → v0.2.2 → post1 → v0.2.3 (03-11)；两次事件同家族，见 [确版](#确版与初筛候选)。 |
| SRC-NCCL | release 分页不够老，补 [历史 tag 部分](https://github.com/NVIDIA/nccl/tags?after=v2.27.3-1)：`v2.25.1-1` `01-27T11:33:57Z` → `v2.26.2-1` `03-12T20:46:21Z`，是 tag 界；NVIDIA 文档 [2.25.1](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-25-1.html) / [2.26.2](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-2.html) 指定版及 [2.26.2 PyPI](https://pypi.org/pypi/nvidia-nccl-cu12/2.26.2/json) (03-13) 正交核对。 |
| SRC-HF-TRANSFORMERS | [p11](https://github.com/huggingface/transformers/releases?page=11) / [p12](https://github.com/huggingface/transformers/releases?page=12)，模型版 v4.49.0-SigLIP-2 (02-21) → v4.49.0-AyaVision (03-04)；PyPI 通用 4.49.0 (02-17) → 4.50.0 (03-21)。 |
| SRC-KSERVE | [p3](https://github.com/kserve/kserve/releases?page=3)，v0.15.0-rc0 (01-27) → v0.15.0-rc1 (03-07)。 |
| SRC-RAY | [p4](https://github.com/ray-project/ray/releases?page=4)，2.42.1 (02-11) → 2.43.0 → 2.44.0 (03-21)；另查包上传和精确变更。 |
| SRC-MCP | [MCP Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首页整组：2024-11-05 的版本卡 (01-17 UTC) → 同版 final / 2025-03-26 协议。Python SDK 1.3.0 (02-20) → 1.4.0 (03-13)，SDK 不能冒充协议日期。 |

## 确版与初筛候选

| 材料 | 版本/事件原件 | 拟议增量与校准要点 |
| --- | --- | --- |
| Ray 2.43.0 | [GitHub](https://github.com/ray-project/ray/releases/tag/ray-2.43.0) `744eaa9`, `2025-02-27T19:57:08Z`；[PyPI JSON](https://pypi.org/pypi/ray/2.43.0/json) 首轮 `19:06:27.728114Z`、该批末尾 `19:10:20.488711Z`（20 wheels），均 BJT **02-28**。 | release 的 Ray Data LLM、Ray Serve LLM 两小节明确 α；批量 Processor 的 worker/HTTP 入口和面向在线 service/router 的边界有部署意义。不要从统一 API 推 KV 复用、线上吞吐或两个路径状态一致。Ray Train V2 另有显式启用，不从单一 flag 推认训练容错。 |
| FlashInfer 0.2.2、0.2.2.post1 | [0.2.2 GitHub](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.2) `986e5b1`, `02-23T22:28:46Z`；[PyPI 0.2.2](https://pypi.org/pypi/flashinfer-python/0.2.2/json) 唯一 sdist `02-23T22:34:44.976544Z`, SHA256 `0c3728351aecc04164a3bad64c069cf2bfb7da05c5cacb6e8bbd58c71abe033f`，BJT **02-24**。 [post1 GitHub](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.2.post1) `1c88d65`, `02-27T06:00:02Z`；[PyPI post1](https://pypi.org/pypi/flashinfer-python/0.2.2.post1/json) 唯一 sdist `02-27T06:00:43.962316Z`, SHA256 `a4ad2100c457e9b3e211f6b0ff7bc36d969c708b2fe90541f57ddab2c86aae6f`，BJT **02-27**。 | 基线版新增 [FA3-style paged MLA #887](https://github.com/flashinfer-ai/flashinfer/pull/887)，[空 KV #868](https://github.com/flashinfer-ai/flashinfer/pull/868.patch) 的 diff 增加 `kv_len=0` 入参组合并走初始化/合并约束；post1 的 [split-k #898](https://github.com/flashinfer-ai/flashinfer/pull/898) 与 [FP16 中间结果 #900](https://github.com/flashinfer-ai/flashinfer/pull/900) 分别指向拆分与精度路径。它们不等价于 DeepSeek FlashMLA 发版、不把用例列出称为测试通过。 |
| JAX 0.5.1 | [GitHub release](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.1) `02-24T21:03:58Z`；[PyPI](https://pypi.org/pypi/jax/0.5.1/json) `02-24T17:22:52.558968Z`，均 BJT **02-25**；[现代 changelog](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-1-feb-24-2025) 的标签是 Feb 24。 | 固定 tag CHANGELOG 无该 Breaking changes，故不用回填标签证明版本；[0.5.0/0.5.1 代码和测试](EVIDENCE.md#jax-050--051静态追踪而非现代说明回填) 支持缩窄的默认 Python trace 身份变化，不支持等量编译。Gloo 另核为已有实现的新默认，不为替代而计候选。 |
| IMPRESS | [出版页](https://www.usenix.org/conference/fast25/presentation/chen-weijian-impress) `article:published_time=2025-02-25T00:00:00-08:00`，与 [Technical Sessions](https://www.usenix.org/conference/fast25/technical-sessions) 2 月 25 日开始向所有人开放论文的公告/HTML 注记同日；这是出版日期，非发布实时时钟。[固定 proceedings PDF](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf)。 | 磁盘全前缀命中不一定快于重算；跨 attention heads 的重要索引与分层读预算联动，改变 TTFT 与质量的取舍，不是精确 prefix cache。精确题名在 arXiv 未命中只是辅助；未发现具名早稿。 |
| GeminiFS | [出版页](https://www.usenix.org/conference/fast25/presentation/qiu) 同 `article:published_time`；[固定 proceedings PDF](https://www.usenix.org/system/files/fast25-qiu.pdf)，同一议程开放说明。 | Host 文件系统管理文件，GPU data plane 直达 NVMe，文件内 metadata 协调、CPU/GPU 独立控制面；要与只搬 DMA 的方案区别。直接 I/O 不是写入持久化、训练 checkpoint 或线上 SLO 保证。精确词 arXiv 无结果仅辅助。 |
| Anthropic 层次摘要监控 | [作者原件](https://alignment.anthropic.com/2025/summarization-for-monitoring/)日戳 02-27，不指定时区；[日级交接](DAILY_REUSE.md#具名缺口的周级定点对读)。 | 非操作性候选：长轨迹监控里的摘要准确性与保留监控相关信息需要分别验证，摘要管道不能替代原始日志或强制授权。只校准防御评价和监控边界，不复现有害选例，不采用对抗、规避细节。 |

## 代表性排除、定点保留与未触发

- **METR。** [Blog](https://metr.org/blog/2025-02-27-gpt-4-5-evals/) `datePublished=2025-02-27T00:00:00-08:00`。用 PDFKit 对读 [OpenAI System Card §3.4 / 图 1，印刷页 6–7](https://cdn.openai.com/gpt-4-5-system-card-2272025.pdf#page=7)：早期 checkpoint、o1-oriented scaffold、50% time horizon 定义和图、相同排序均已在该报告同次披露。后发的更完整方法这里只是指向，不把非操作性口径当新的独立实验；如有不同时间窗、版本或完整协议的新受控结果才重开。[原 Daily](../../../03/01/README.md#4-证据与知识整合)的模型事件保持原日。
- **Sakana。** [TAID v3](https://arxiv.org/html/2501.16937v3) / [v4](https://arxiv.org/html/2501.16937v4) 去标签后正文行差只有题头的版本日期和资助致谢；§3–7 方法、评估和模型章节标题未改。02-25 文章链接同一模型与 01-30 论文/制品，没有独立效果重测；ICLR Spotlight 身份不算新机制。[CUDA Engineer 作者复盘](https://sakana.ai/ai-cuda-engineer-post-mortem/)（03-03 JST）及[后来作者修订说明](https://sakana.ai/ai-cuda-engineer-update/)明确首稿测量出了问题；原候选速度结论不能采用，不读取/传播规避手段、不重现。当前官方目录不含可审的原版当窗正文，未经纠错的原稿即使恢复也不能用作性能证据。只有作者固定纠正版和同条件、可验正确性的对照才另按该纠正版的真正公开日评审。
- **FAST’25 定点主题过滤。** 主议程 `Machine Learning and Storage`、`More Machine Learning`、AI storage keynote 及其具名论文，不把整届存储研究当候选。三篇旧稿已实际对读 [固定 camera-ready 与窗前早稿](EVIDENCE.md#fast25camera-ready-与窗前版本逐篇对读)：Mooncake 的缓存等容量对照、FusionANNS 的 GPU-only 对照为明确当窗差异，已提交修订校准；LeapGNN 改名且保留原三联机制及主对照，不重计。3L-Cache 为普通缓存淘汰，通用 GPU hash index 与普通存储/I/O 标题并不自动成为模型系统机制；keynote 不替代具名模型机制及可归因结果。去重不等于已审全会议，也不调查与安全边界冲突的题材。
- **TensorRT-LLM。** [GitHub p9 定界](https://github.com/NVIDIA/TensorRT-LLM/releases?page=9) v0.17.0 (02-07) → v0.18.0 (04-02)。[PyPI 精确 dev](https://pypi.org/pypi/tensorrt-llm/0.18.0.dev2025022500/json) 当窗的 `02-26T02:40:49.698888Z` 为 1453 字节 sdist；tar 只有 `PKG-INFO`、`pyproject.toml`，不是本体。已验 [NVIDIA 官方 wheel 索引](https://pypi.nvidia.com/tensorrt-llm/)有该版三个 wheel，Linux x86_64 cp310 SHA256 `eaaf14746c0a32fc177349f99050a77e22f4dbdb216bd82463fac7b3272637fa`；官方地区 CDN 返回该文件 HEAD `Last-Modified: Wed, 26 Feb 2025 02:47:16 GMT`、`Content-Length: 2032662060`，有界尾部读取超时，未下载整包。CDN 字段不是首公开日志，索引无足以绑定可读源、公开日期与具体重要变化的 manifest。恢复只接受当版 build→固定 Git 提交/开发版改动日志或等价有日期的证据；4 月 stable 不代替。
- **按需实际触发。** `SRC-DEEPEP`、`SRC-DEEPGEMM` 用各自 Daily 与固定入口；`SRC-JAX`、`SRC-USENIX`、`SRC-TENSORRT-LLM` 见上；`SRC-OPENREVIEW`、`SRC-MLSYS` 是具名稿（COMET 及 Daily 缺口），见 [复用缺口](DAILY_REUSE.md#具名缺口的周级定点对读)，另核 TAID 公开同源论文的审阅身份，不把论坛列项作为新机制。不访问暂停项，不全扫会议。
- **按需未触发。** 本周正查及具名 Daily 未给出 MLPerf 新轮次、HELM 新评估口径、LM Evaluation Harness 复现变化、llama.cpp 重要新执行事件（仅历史对照不触发）、TorchTitan、Kubeflow、llm-d、Gateway API Inference、Kueue、A2A 的当窗技术信号；不因此声明这些项目全部无变更，不扫高频 tag。
