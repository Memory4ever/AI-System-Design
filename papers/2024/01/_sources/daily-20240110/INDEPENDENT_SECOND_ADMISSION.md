# 2024-01-10 Daily：具名修订与工程变更独立准入

复核者：本对话主协调者，非日报作者。北京时间来源日 01-09，重放[同期原榜](https://web.archive.org/web/20240109050745id_/https://arxiv.org/list/cs/new)确认 867 个唯一对象和下列位置。读取精确版的受影响证据及实际 GitHub 补丁；不会用提交/更新时间冒充公开事件或把修订前论文重收。不代本批作者证据和 §6。

## 可按具名增量继续

| 对象 | 独立准入及证据界限 |
| --- | --- |
| R705 TextBind | [v3](https://arxiv.org/html/2309.08637v3#S6.T5) 已有图像生成与逐轮 CLIP/LPIPS；[v4 Tables 5–7](https://arxiv.org/html/2309.08637v4#S6.T5) 增细分人评、同既有图像表的 FID 列与独立 MM-Vet 列，不是生成机制首次公开。人评指令理解、上下文理解两项有改善，但 informativeness 3.72 低于 LLaVA 3.78；TextBind 与混合训练非同分母。**重要修订**，不重复评分，保评价维度冲突。提交 2024-01-08 13:02:04Z 非发表秒。 |
| R829 SecFormer | [v1 §5/Table 3](https://arxiv.org/html/2401.00793v1#S5.T3) 对 [v2 §4–5/Tables 3–4](https://arxiv.org/html/2401.00793v2#S5.T3)：三台 V100/CrypTen 的链路从 `10Gb/s` 改为 `10GB/s`，通信列从 Gb 改 GB，诸单元又未统一乘常数。近似族确实改变（多项式→截断区间内的正弦级数），误差比较的中间输入区间由 ±3 改 ±5，既不是只改单位也不是同台架重跑已证。BERT Base 两版 SecFormer 20.462/19.513 s，Puma 69.661/69.661，MPCFormer 18.617/18.591；相对哪条路径与近似误差须分开。**重要修订**，只取防御聚合，不转述操作或从数字决定真实单位。只在取得作者原始运行链路条件后重开单位争议。提交 01-06 10:05:23Z。 |
| R843 TPC-ViT | [v1 附录 §2](https://arxiv.org/html/2401.01470v1)认为未能复现旧公开 benchmark 条件，把 FLOPs 当主要依据；[v2 确版 PDF](https://arxiv.org/pdf/2401.01470v2) 自身已改为在单 A100 仅测 forward。确版说明的[配套补充件](https://drive.google.com/file/d/15LhYlBdCXtompA0_TLAp_ZJb4_sq2N5V/view?usp=sharing)的 Table 1 给 DeiT-T 原/本法 36,814/80,604 img/s（72.2/73.0 Top-1）；B 23,474/41,903（均 81.8），对比同表 AViT-B 30,831 与 EViT-B 25,062。固定来源是 v2 的公告与正文，不猜添附件的时刻、精度、batch 或含图像 I/O 的整链，旧版选择机制不重计。**重要修订**。v2 提交 01-08 17:03:15Z。 |
| R846 GOAT-Bench | [v1/结果表](https://arxiv.org/html/2401.01523v1#S4.T2)与 [v2/结果表](https://arxiv.org/html/2401.01523v2#S4.T2) 逐列都是 11 个命名模型，v1 正文称 13，v2 改 11；静态对照 34 个含数字行无变。不把“分数没有异常高”当未污染的证据。**重要修订只限防御评价报告分母纠错**，无新增实验、偏差指标、操作性任务、题样或行为复现。提交 01-07 07:23:06Z。 |
| ChatGLM3 #717 | [主线公开 PR 合入元数据](https://api.github.com/repos/zai-org/ChatGLM3/pulls/717) `2024-01-09T06:36:28Z`，`fc2d7e9`；[base/chat 两个 diff](https://github.com/zai-org/ChatGLM3/pull/717/files) 将“显式把传入 checkpoint 交 Trainer”改为“参数不是 None 就尝试取 output_dir 内数字最大项”。无 manifest/完整性判断，目录扫描在开关判断前；硬拼路径不可视为跨平台恢复，不能复述 PR 标题声称“最后完整”。**2+2+1=5，纠错/恢复语义深入**；此前 Ch35 的 checkpoint 提交与发现已有设计，不拿历史 demo 改推荐。 |
| llama.cpp #4742 | [主线公开 PR](https://api.github.com/repos/ggml-org/llama.cpp/pulls/4742) `2024-01-09T07:58:55Z` 合入 `8f900ab`。[固定补丁](https://github.com/ggml-org/llama.cpp/pull/4742/files)在 shared-memory 预算容纳时留中间值，否则用输出缓冲作临时存储；FP16 受构建开关与目标导出所限、AMD HIP 调用 FP32，不根据 PR 概述推所有 NVIDIA 设备启用。PR 的局部 profiling 约 2.4×，RTX 3090 llama7B Q4_0 pp512 3462.88→3527.40 t/s，tg128 136.90→136.73；不是相同倍率或服务 SLO。**3+2+2=7，深入**；需比较 Ch54 在块容量/布局的现有覆盖再决定书稿，不外推跨设备容差。 |

## 排除与一项时间待证

- **R674 不入选。** [v1 Flan Table 6](https://arxiv.org/html/2307.15504v1#S7.T6)即有 18.4/28.3 与 29.3/43.0，比 [v2 App. C Table 7](https://arxiv.org/html/2307.15504v2#A3.T7)数值未变；v1 Table 4 的训练/测试去噪行就是 v2 App. B Table 6。规模图 v1 Fig. 4 已有，v2 Fig. 4 与 Fig. 6 将旧表可视化；App. E 多披露参数，不形成当窗新模型/新对照。不把目录位置变化当贡献。
- **R587/R633/R635/R707/R721/R749/R786/R859/R864 的已具名差异不足重收。** 对照[准确版号](AUTHOR_FOLLOWUP.md#replace-与-cross)的数字表、受影响方法或设计边界。R635 改证明引据，不证稳定界变动；R707 把缺少输入的长度从 0 改 N/A，并新增说明而未更改评测结果，因此保勘误不重收；R786 改汇报实例，不证明实际控制契约或性能新对照。其余分别为致谢/引用、结构说明、会议标签或无方法差额。只复核必要位置，不保留非本项目的身份/设备执行示例。
- **Qwen / llama.cpp 静态排除。** [Qwen #934](https://github.com/QwenLM/Qwen/pull/934/files)是可选容器依赖 fschat 版本回退，不改变既有 vLLM 基准；[29fea23](https://github.com/QwenLM/Qwen/commit/29fea23f874e3e021e67312dba1da307a3fb5fee)只将文档错名改与 [HF 公开确版](https://huggingface.co/Qwen/Qwen-7B-Chat/tree/8d24619bab456ea5abe2823c1d05fc5edec19174)一致，非新 CUDA kernel。[#4828](https://github.com/ggml-org/llama.cpp/pull/4828/files)换 target 类型/读封装，不改变 IQ2_XXS 块格式；[#4825](https://github.com/ggml-org/llama.cpp/commit/1fc2f265ff9377a37fd2c61eae9cd813a3491bea.patch)是 CLI 帮助纠字，不当参数语义更新。TensorRT-LLM #848 可见文档差异无研究增量。
- **TensorRT-LLM #846 先隔离公开日。** [确切 d879430b](https://github.com/NVIDIA/TensorRT-LLM/commit/d879430b040ea30c65220c9171a8a70607398748) 及已存补丁支持分 context/generation logits 的请求参数，和配对的 LoRA 权重/配置及非 GPU 权重整 tensor 复制；TP/PP 局部权重搬运仍没在该函数实现。当前官网 commit 对象给 13:03:35Z，未明确何时进公开主线，新请求 PR 元数据返回 HTTP 403，未重复请求或换通道规避。仅在恢复既有可审计的公开合入、发布时间、同期主线页或公开 push 事件时定点重开；不能用现今可读 commit 的 committer 字段代公开，不进入候选、Books 或覆盖断言。
