# Daily Research — 2025-06-22

**规范：** V3
**窗口：** 2025-06-21 ～ 2025-06-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:24:00+08:00

## 1. 结论

北京时间 6 月 21 日没有 arXiv 公告批次，但仍有权重和工程发布。Kimi-VL-2506 同时放宽了单图预处理的 patch 预算，并在作者的若干多模态任务中以更短的平均思考长度取得更高得分；两笔预算要分开看，不能从生成更短推出服务更快。工程原件表明，执行正确性还取决于模型制品名字与边界 token、设备对象的生命周期、MMA 的有效 dtype，以及编译时识别常量和状态的方法。

本窗纳入九个独立技术事件族（Pallas Fuser 的两件相关改动合列），作者已审全部：六项按兼容性、修订或纠错要求深入核受影响部分，三项完成标准证据核验；不计相邻窗口或未过贡献筛选的线索。均已有覆盖或仅报告，未改 Books；未运行模型、硬件或上游测试。来源停查和独立验收边界见 §5、§6。

## 2. 来源覆盖

日期锚、限定入口和筛选依据见 [来源记录](../_sources/daily-20250622/RESEARCH.md)。以下是实际公开目录/具名原件检查，不是历史文档全量恢复。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) 与 06-18～25 的模型/Agent 定点补检，到 06-21 官方 [Jira↔GitHub Cookbook](https://developers.openai.com/cookbook/examples/codex/jira-github)：既有工具配方，不构成设计贡献 | 已检查 | 未以动态索引声称全量历史目录 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 时间及主题切片，邻近 [Agentic misalignment](https://www.anthropic.com/research/agentic-misalignment) 采用官方 06-20 日期，非本窗 | 已检查 | 无本窗具名缺口 |
| SRC-GOOGLE-AI | [DeepMind 新闻第 7 页](https://deepmind.google/blog/page/7/) 的六月模型/研究段，定点核展开 Gemini 更新与 06-24 Robotics On-Device；[Google Research 06 月官方 Blog](https://research.google/blog/2025/06/) 到 06-23 与 06-06 相邻条目，另看 [Publications](https://research.google/pubs/)；JAX 独立见下 | 已检查 | 不恢复用户已停查的特定原件；不做全目录覆盖断言 |
| SRC-META-AI | [Meta 发布检索第 5 页](https://ai.meta.com/global_search/?page=5) 的 06-18～27 段，Research/FAIR、Llama 训练和系统主题定点查；未见当窗具名贡献 | 已检查 | 索引不等完整历史目录 |
| SRC-QWEN | [Qwen 归档第 2 页](https://qwenlm.github.io/page/2/)，按 06-05 Embedding 到 06-26 VLo、06-27 TTS 停止；GGUF EOS 修复另核实际合并日 | 已检查 | 无本窗具名缺口 |
| SRC-DEEPSEEK | [官方 Research & News](https://www.deepseek.com/en/news/) 与 [API Changelog](https://api-docs.deepseek.com/updates/)，模型/效率切片核 [R1-0528](https://api-docs.deepseek.com/news/news250528/) 与 [V3.1](https://api-docs.deepseek.com/news/news250821/) 发布边界 | 已检查 | 主目录直连限流，官方可读目录及上述具名公告用于限定结果 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[研究目录](https://www.kimi.com/en/blog/) 与 [Kimi-VL 项目](https://github.com/MoonshotAI/Kimi-VL)，把 06-20 Researcher 与 06-21 2506 权重区分；核作者卡及同源权重版本 | 已检查 | 无本窗具名缺口 |
| SRC-TENCENT-HUNYUAN | 按用户指示保持停查（含替代路径），未访问 | 受阻 | 不作为零命中或完整覆盖；仅经授权重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查、[官方发布说明](https://docs.z.ai/release-notes/new-released) 及 [zai-org](https://github.com/zai-org) 具名 GLM/多模态切片；后续 GLM-4.1V、[GLM-4.5](https://z.ai/blog/glm-4.5) 非 06-21 | 受阻 | 未得到 06-21 历史论文目录 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[技术 Blog](https://seed.bytedance.com/en/blog_list/foundation) 与 [项目入口](https://github.com/ByteDance-Seed)，取 06-11 Seedance 技术报告、06-25 Seed1.6 等前后界；核具名主线线索 | 受阻 | 具名发布不代 06-21 的历史论文切片 |
| SRC-BAIDU-ERNIE | [ERNIE 中文 Blog](https://ernie.baidu.com/blog/zh/) 与 [官方发布](https://github.com/PaddlePaddle/ERNIE/releases)，核具名 ERNIE 4.5 技术报告和 06-30 开源，而非 06-21 | 受阻 | 现可定位的技术博客归档未覆盖 06-21 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/) 与 [MiMo-VL 项目归档](https://github.com/XiaomiMiMo/MiMo-VL) 定点核 05-29 到 2508 的明确版本发布，未见本窗具名技术增量 | 已检查 | 官网是当前版本，不从页面更新推历史日期 |
| SRC-MINIMAX | [技术 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[官方新闻](https://www.minimax.io/news) 与近窗具名展演/发布；06-21 Meetup 未增加技术机制，Hailuo Video Agent beta 标 06-20 | 已检查 | 无本窗具名缺口 |
| SRC-ARXIV | [2025 年 Juneteenth 通知](https://blog.arxiv.org/2025/06/17/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays/)＋当时正常排期；核两侧月档 v1 与 UTC 登记边界，覆盖约定分类的公告空窗，不按提交时间补池 | 已检查 | 本窗无排定公告批次；登记仅旁证，不涵盖站外首发 |
| SRC-LLAMA-CPP | [官方主分支 06-20～22](https://github.com/ggml-org/llama.cpp/commits/master/?since=2025-06-20&until=2025-06-22) 作时区切边，只看 CPU/Metal、GGUF、Vulkan 具名线索；纳三件，余见来源记录 | 已检查 | 未复现实机，也不是所有 PR 的无遗漏声明 |
| SRC-JAX | [0.6.2 公告](https://docs.jax.dev/en/latest/changelog.html#jax-0-6-2-june-17-2025) 在窗外；[上游主分支 06-20～22](https://github.com/jax-ml/jax/commits/main/?since=2025-06-20&until=2025-06-22) 定点核 Mosaic、Pallas、CPU collectives 和 `scan` 进入主分支的相关改动（非同窗的新 release） | 已检查 | 上游测试证据不等本地复现，不扫历史全部 PR |
| SRC-TENSORRT-LLM | GPU 执行与兼容线索回到 [v0.20.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0) / [v0.21.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc2)，发布分别在 06-19、06-18，北京时间均不在窗 | 已检查 | 无本窗具名缺口 |

未例行扫描每周来源。Kimi 作者 Cookbook 引用 vLLM，核精确前窗版本与支持清单，只作候选相关 artifact 查证；同窗没有由此获得 vLLM 性能或新 release 的证据。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kimi-VL-A3B-Thinking-2506](https://huggingface.co/blog/moonshotai/kimi-vl-a3b-thinking-2506) | 2025-06-21 | 更新同族 checkpoint 和单图 patch 上限，作者测得部分多模态得分及思考长度同向改善；2 + 2 + 2 = 6 | 深入完成 | 仅报告：模型版本证据，未识别造成变化的训练机制 |
| [llama.cpp Metal device / library 生命周期 #14300](https://github.com/ggml-org/llama.cpp/pull/14300) | 2025-06-21 | 将共享设备的获取和释放从 buffer/backend 路径移至注册与进程退出，共享库惰性加载另加锁；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 状态与并发验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)；Metal 局部实现仅报告 |
| [GGUF 成对模板边界 #14312](https://github.com/ggml-org/llama.cpp/pull/14312) | 2025-06-21 | `TemplateProcessing<pair>` 仅在真实边界 token 存在且匹配时移除端点，避免把内容序列项当成该边界；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 special-token 协议](../../../../books/part-02-model/11-tokenizer.md#special-tokens-是协议不是普通文本)；解析器细节不进 Books |
| [Llama 4 GGUF mmproj 导出 #14311](https://github.com/ggml-org/llama.cpp/pull/14311) | 2025-06-21 | 导出的视觉投影张量名补全 `.weight`，匹配加载方绑定；1 + 2 + 1 = 4 | 深入完成 | 仅报告：受影响的 artifact 兼容纠错，无新算子或表示 |
| [JAX Mosaic GPU SMEM aliasing](https://github.com/jax-ml/jax/commit/25c72d1f8650ef3498e95ecbd70f4afedeaf6ea4) | 2025-06-21 | tcgen05.mma 按视图变换后的 dtype 而不是底层 aval dtype 验证 byte swizzle 对应的元素 tiling；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 model–kernel 接口校验](../../../../books/part-05-inference-system/49-tensorrt-llm.md#kernel-verification-需要从孤立输入扩展到-modelkernel-interface) |
| [JAX Mosaic TPU 扩宽与截窄的布局对称](https://github.com/jax-ml/jax/commit/2958740b42565ff0b2fb7607e9e00597525dcf9b) | 2025-06-21 | 用同一 packing spec 对齐窄化和扩宽的 vreg 布局，保留不支持的 mixed packing 边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：TPU 特定 lowering 适用域，不是通用量化/格式转换定律 |
| [JAX Pallas Fuser：custom VJP 和独立输出判定](https://github.com/jax-ml/jax/commit/0320c354117d8d7e03dcac93c513adc66cec2dde) | 2025-06-21 | 为 `custom_vjp_call` 加子图 block-spec 路径，同日以 partial evaluation 判断输出是否独立于待融合结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有条件的编译器支持，不改训练目标或证明一般融合收益 |
| [JAX CPU collective 拓扑交换超时](https://github.com/jax-ml/jax/commit/f141c3652a2588cfb721570e4589ff15197c3114) | 2025-06-21 | 将每个 CPU 的局部拓扑及全局拓扑汇聚等待分开暴露为初始化前配置；2 + 2 + 1 = 5 | 标准完成 | 仅报告：CPU client/PJRT 启动参数，不是运行中 collective 恢复机制 |
| [JAX Mutable Ref 与 scan VJP 重合入 #29421](https://github.com/jax-ml/jax/pull/29421) | 2025-06-21 | 修正 re-land 中 `scan` residual forwarding 把闭包常量及已知输入混为索引起点的错误，并约束可前置常量；2 + 2 + 2 = 6 | 深入完成 | 仅报告：JAX 变换局部契约，不据有限测试推广到训练吞吐或任意副作用 |

## 4. 证据与知识整合

### [Kimi-VL-A3B-Thinking-2506](https://huggingface.co/blog/moonshotai/kimi-vl-a3b-thinking-2506)

核 [发布精确模型卡](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking-2506/raw/b706c1af5780de316d03abdf8056e2476498281e/README.md) §1–2；权重版本证据见[记录](../_sources/daily-20250622/RESEARCH.md#kimi-vl-2506-精确原件)。[本版处理器](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking-2506/raw/b706c1af5780de316d03abdf8056e2476498281e/preprocessor_config.json) 与 [旧版打包配置](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/raw/acec364d90fd148542272309e0219b42e4db87a0/preprocessor_config.json) 同为 14 像素 patch，`in_token_limit` 由 4096 到 16384。[图像预处理器](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking-2506/raw/b706c1af5780de316d03abdf8056e2476498281e/image_processing_kimi_vl.py) 在预合并的 patch 网格过阈值时按面积比例缩边再 padding；相当于作者举例的单幅约 3.2MP / 方图 1792×1792，不等于图像边长 ×4、LM token ×4 或所有视频/高宽比模式的上限。

作者对旧 Thinking 报告 MATH-Vision Pass@1 36.8→56.9、MathVista_MINI 71.7→80.1、MMMU-Pro 43.2→46.3；同一发布还称平均思考长度约降 20%。初版 MMMU-Pro 的正文增量 +3.3 与表格两端不一致，只引表格原值；不在不同模型卡间合并 MMVet 数字。该对照不是消融：checkpoint 和预处理可一起变，20% 的评测分组、分布、token 计法与逐任务生成协议未充分披露。Cookbook 的 vLLM 0.9.1、`max_model_len=131072`、`max_tokens=32768`、温度 0.8 是使用示例，不是基准全条件。评测硬件、运行精度/量化、批量、并发、具体输入/输出长度分布、SLO 与各指标判分实现均 `Not Disclosed`；模型配置中的 dtype 不证明评测执行精度。可作为局部反例质疑“更准就必然要更长的思考输出”，不能签净 TTFT/P95、训练因果或普遍更强。Ch23 已要求把表示的原生分辨率/高宽比策略和下游容量绑定；本次未增加可分离的表征机制，版本事实只留报告。

### [llama.cpp Metal device / library 生命周期 #14300](https://github.com/ggml-org/llama.cpp/pull/14300)

[精确差异](https://github.com/ggml-org/llama.cpp/pull/14300.diff)（合并 `67ae531`）移去 buffer 和 backend 快路径的 device 引用计数获取/释放，在注册时初始化共享 device context，在 `atexit` 释放；后续在 `NSLock` 内惰性构造共享 `MTLLibrary`。降低参与变更共享生命周期的路径数，不代表全局注册线程安全，`ggml_backend_metal_reg()` 在差异和作者说明均仍有未解决的首次注册并发。没有吞吐/延迟数据，也未运行并发压力测试。Ch49 已区分数值、接口与状态/并发验收，并将常驻 context 的共享状态和恢复边界列为独立验收，局部 Objective-C 生命周期安排不再复制进 Books。

### [GGUF 成对模板边界 #14312](https://github.com/ggml-org/llama.cpp/pull/14312)

[精确差异](https://github.com/ggml-org/llama.cpp/pull/14312.diff)中 `gguf-py/gguf/vocab.py::_try_load_from_tokenizer_json` 在计算成对模板的边界切片前要求 `special_first` / `special_last` 各自存在。旧实现在边界未定义时可能让 `None == None` 把无特殊标记的首/尾 Sequence 项当成匹配而切去；新警告也只针对预期有标记但不匹配的端点。是指定 `TemplateProcessing` 导出解释与验证的纠错，不证明所有 HF tokenizer 和 GGUF 等价，未对整模型回归。Ch11 已把 BOS/EOS 的存在、插入、终止语义及 tokenizer/checkpoint 配置一致性明确列入验证；具体 Python 切片守卫不新增章节机制。

### [Llama 4 GGUF mmproj 导出 #14311](https://github.com/ggml-org/llama.cpp/pull/14311)

[加载失败原报告](https://github.com/ggml-org/llama.cpp/issues/14237) 与 [合并差异](https://github.com/ggml-org/llama.cpp/pull/14311.diff)（`b23fa0b`）对齐：加载器找 `mm.model.fc.weight`，旧 `convert_hf_to_gguf.py` 在给 Llama 4 `multi_modal_projector.linear_1` 取投影名时未加 `.weight`；合并只补后缀，仍是相同单层 FC 张量。不证明别的 GGUF 转换正确，未重新转换或加载模型。因改变已交付制品的可加载性核此处，不从一个名字错误推新表示/量化机制。

### [JAX Mosaic GPU SMEM aliasing](https://github.com/jax-ml/jax/commit/25c72d1f8650ef3498e95ecbd70f4afedeaf6ea4)

[变更](https://github.com/jax-ml/jax/commit/25c72d1f8650ef3498e95ecbd70f4afedeaf6ea4.diff)的 `_tcgen05_mma_lowering` 为 LHS、RHS 从 transforms 取有效 dtype，`swizzle_bytes / effective_itemsize` 才与逻辑 tile 的元素数比较；没有重写 MMA 指令。新增源码测试在 128-byte swizzle 与 FP16 下让不同逻辑形状的 `RefUnion` 共用 SMEM，分别验证 128×128 和 128×64 乘法分支的结果（FP32 TMEM 累加后写回 FP16，与切片参考乘法比较，`rtol=1e-3`；跳过 WG semantics）。该测试依赖 aliasing 的实现位置，本轮未跑；不签 CUDA 全部别名、不同 dtype 或生产吞吐。Ch49 已明确 real shape/stride/alias/buffer 合同先于 kernel 运行且需要参考值和并发验证，不为这一路 swizzle 换算改书。

### [JAX Mosaic TPU 扩宽与截窄的布局对称](https://github.com/jax-ml/jax/commit/2958740b42565ff0b2fb7607e9e00597525dcf9b)

在 `apply_vector_layout.cc` 的 [PackUnpackSpec 与两侧 lowering](https://github.com/jax-ml/jax/commit/2958740b42565ff0b2fb7607e9e00597525dcf9b.diff)，旧扩宽的布局覆盖比截窄更窄；同一 spec 用 unpacked vreg 空间的行列窗口、offset 和 packing format 表示截窄时的打包、扩宽时的拆包。它对受支持 tiling 扩展合法输入，不是任意格式互逆（截窄不可恢复丢失的位）；隐式维度变化、不对齐 offset、复制不匹配及若干混合 packing 仍明确拒绝。原件是代码，未提供模型精度、TPU 型号/运行形状、吞吐或消融数据；保留局部布局兼容边界即可。

### [JAX Pallas Fuser：custom VJP 和独立输出判定](https://github.com/jax-ml/jax/commit/0320c354117d8d7e03dcac93c513adc66cec2dde)

`0320c354` 的 `block_spec.py` 为 `custom_vjp_call_p` 增加 usage 传播、按外围 grid/prefetch 合成内部 kernel 的 eval、及从输出块反推输入块的规则；eval / pull 都拒绝有 closed-over `consts` 的子图。新增用例分别覆盖 block spec 和 TPU matmul forward/backward。后续 [636691bb](https://github.com/jax-ml/jax/commit/636691bba40b936b8b64a4792c1d2158296e9dd4) 的 `fuse_jaxpr` 将候选融合输出视为未知并作 partial evaluation，相比原 DCE 后再检查融合 primitive，仅当外部输出都不依赖待融合值才改用独立 jaxpr。保留原路径给依赖存在或规则不支持的情形；这两件是当窗同一 Fuser 家族的不同改动，不把一个当成另一件的消融，也不宣称覆盖全部 custom VJP、闭包或实际节省 GPU/TPU 整图时间。仅留工程实现线索。

### [JAX CPU collective 拓扑交换超时](https://github.com/jax-ml/jax/commit/f141c3652a2588cfb721570e4589ff15197c3114)

`xla_bridge.py::make_cpu_client` 把取每个 CPU 局部拓扑和取全局拓扑的等待预算分别传入 client。默认 2 分钟与 5 分钟，注册 `_validate_backend_not_initialized`，help 要求全局预算严格大于局部；差异未显示这项大小关系有运行时校验。已有隐式等待和单一外层 watchdog 无法表达这两段，此处让启动期配置能分别承受慢节点及总体交换开销，但调大只改变等待/失败时间，不修复网络、不处理运行中 collective 取消，也没有大模型集群故障对照。版本参数只留报告。

### [JAX Mutable Ref 与 scan VJP 重合入 #29421](https://github.com/jax-ml/jax/pull/29421)

[合并差异 `64736c9b`](https://github.com/jax-ml/jax/commit/64736c9bd655d8da8378da17c45550a2016efa66.diff)与作者复盘说明被撤回的先前实现把 `in_fwd_res` 的索引当成从 known inputs 开始，忘了其空间前段是 `jaxpr.consts`。重合入区分该偏移、禁止错误地 forward carry 和 `numpy.ndarray`，只将实际依赖常量的 residual 提出循环；可变 `AbstractRef` 不当成普通已知值。新测试分别覆盖 scan VJP forwarding 与 JIT/非 JIT 的 mutable-ref custom VJP，作者报告生成用例集能发现旧错，非本轮运行或泛化证明。这里保留具名回滚与修复证据；不从中推出 mutable state 在全部 AD 组合下安全，也不改变训练章的知识边界。

## 5. 缺口与下一步

- **终态保留项**：腾讯混元及 Google 已明确点名停查原件，不访问官方或替代路径，仅在用户解除对应停查时重开。Z.ai、Seed、ERNIE 未恢复本窗历史目录的部分，只在有可定日期的官方历史目录、具名原始发布或公开制品时定点重开。以上不用于正面证据或 Books，不支持无遗漏断言；未披露的基准条件也不等于零成本。
- **窗外，不阻塞本日**：[Qwen3-Embedding GGUF EOS #14314](https://github.com/ggml-org/llama.cpp/pull/14314) 合并落北京时间 06-22，自行归下一份 Daily；此处不审或复算下一天。

## 6. 复核

复核者：主智能体 root（非日报作者，独立首批与日级复核）

结论：通过

核对九个入选家族的原件、版本和北京时间归属，含三件 llama.cpp 差异、六个 JAX 主分支提交及 Kimi 固定模型卡与预处理配置；按官方历史假日公告复核 arXiv 空窗。抽检 GPU REG 导出别名、次日 Qwen EOS 修复、前窗 Kimi-Researcher 和 MiniMax 展演，未将其列为新增。纠正 Kimi 表格与摘要差异的表述，分开具名机构查询与未恢复的目录。检查 Ch11、Ch23 和 Ch49 正文及仅报告的适用范围，无须改 Books。
