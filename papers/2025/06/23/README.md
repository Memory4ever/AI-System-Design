# Daily Research — 2025-06-23

**规范：** V3
**窗口：** 2025-06-22 ～ 2025-06-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:19:00+08:00

## 1. 结论

本窗是北京时间 06-22，自美东周六 12:00 至周日 12:00，无例行 arXiv 公告。06-19 美东假日延到周日夜间的批次在本窗之外。五个工程家族包含分词终止语义、图像输入容量、硬件内核资格和分片执行边界；按兼容性与纠错信号定点审阅，不把合并写成版号发布。既有 Books 已涵盖其中两项稳定原则，其余是固定版本下的兼容证据，不修改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research、产品官方发布域定点查训练/推理/Agent 与 [2025-06 API Changelog](https://developers.openai.com/api/docs/changelog) 的 06-13 → 06-24 条带，并查历史 help 发布 | 已检查 | 只用窗口内具名证据与可见目录，不把当代首页当 2025 年全集 |
| SRC-ANTHROPIC | [Engineering](https://www.anthropic.com/engineering)的 06-18 → 06-26 条带与模型、Agent、评估官域检索 | 已检查 | 不把现有页面推为历史全集 |
| SRC-GOOGLE-AI | [Research 六月目录](https://research.google/blog/2025/06/)从 06-23 跨至 06-06，[DeepMind](https://deepmind.google/blog/page/6/)与当月官方模型发布窄检 | 已检查 | 指定停查单件与替代入口隔离；不用博客证明论文全集 |
| SRC-META-AI | [FAIR 日期条带](https://ai.meta.com/global_search/?page=5)及官域模型与训练窄检，见 06-18 与 06-27 相邻项 | 已检查 | 只核目标主题及历史可见条带 |
| SRC-QWEN | [作者 Qwen3-Embedding 公告](https://qwenlm.github.io/blog/qwen3-embedding/)在 06-05，本窗只确认 llama.cpp converter 纠错 | 已检查 | 本窗实现补丁不重计模型发布 |
| SRC-DEEPSEEK | [官网 API 声明](https://api-docs.deepseek.com/news/news250528/)05-28→08-21 段及官域模型、推理窄检 | 已检查 | 只限可见历史项目和目标主题 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)07-11→05-06；[Kimi-VL 作者 News](https://github.com/MoonshotAI/Kimi-VL#news)明确相关 Kimi-VL-Thinking-2506 在 06-21 | 已检查 | 工件 README 署明的前一发布不当本窗发现；不以平台索引代论文全集 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停整源及替代查找 | 受阻 | 不计覆盖；仅明确解除后核 |
| SRC-ZAI | [Research 页末](https://www.zhipuai.cn/zh/research?page=2)与发布说明、GLM 同期具名查找，旧论文目录未抵 2025-06 | 受阻 | 只接受可按日期查的原档或实质同窗具名原始材料 |
| SRC-BYTEDANCE-SEED | [Foundation 历史条带](https://seed.bytedance.com/en/blog_list/foundation)06-25↔05-19，本窗模型/生成训练主题；论文入口检查 | 受阻 | 论文列表无法按 06-22 恢复，不由博客证明论文无命中 |
| SRC-BAIDU-ERNIE | [旧技术博客](https://ernie.baidu.com/blog/zh/)与官方模型/训练发布窄检；旧档近邻最早可定位 [06-30](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/) | 受阻 | 没有本日历史技术博客切片 |
| SRC-XIAOMI-MIMO | [Research](https://mimo.xiaomi.com/)与 [MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL)相邻发布、官域模型/推理研究窄检 | 已检查 | 只限可访问发布、作者报告与实际查询 |
| SRC-MINIMAX | [Hailuo Video Agent](https://www.minimax.io/news/video-agent)窗外 06-20，Blog／News de-dup 查模型与 Agent | 已检查 | 只据正式报道其发布日期，不认后续相同活动为新技术 |
| SRC-ARXIV | [当年假日与窗口日程](../_sources/daily-20250623/DISCOVERY.md#arxiv) | 已检查 | 最近直接快照不可重放，不据此排除站外首公开 |
| SRC-LLAMA-CPP | Qwen3-Embedding EOS、Pixtral 图像尺寸与 RDNA4 path 修正 | 已检查 | 实际合并不表示每种硬件或发行包已验 |
| SRC-JAX | 具名 reshard 接口、本地拓扑与 cuDNN 硬件资格 | 已检查 | 记录 PR 合并，不代公共发布或跨进程测试 |
| SRC-TENSORRT-LLM | 同次限定查询所得 #5355 修改 MPI 大小时的测试 fixture | 未触发 | 无部署执行/兼容研究增量 |
| SRC-LLM-D | 同次具名查询中无机制合并 | 未触发 | 不推断未调查的所有发布或分支 |

见[来源记录](../_sources/daily-20250623/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：Qwen3-Embedding 的 EOS 转换](https://github.com/ggml-org/llama.cpp/pull/14314) | 2025-06-22 | TemplateProcessing 实际附加的末尾 token 与静态配置不一致，导出必须保终止语义；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 Special tokens](../../../../books/part-02-model/11-tokenizer.md#special-tokens-是协议不是普通文本)；局部实现只留报告 |
| [llama.cpp：Pixtral 大图输入容量修正](https://github.com/ggml-org/llama.cpp/pull/14326) | 2025-06-22 | 视觉 projector 加载成功不等任意输入大小均满足运行容量；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 分辨率与容量合同](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#representation-artifact-必须携带分辨率与下游容量合同) |
| [llama.cpp：HIP RDNA4 恢复可选 attention 路径](https://github.com/ggml-org/llama.cpp/pull/14323) | 2025-06-22 | 编译支持和运行时 kernel 选择不一致时可能没有可用路径；2 + 2 + 2 = 6 | 深入完成 | 仅报告：特定 HIP 编译条件下的回归修复，不给通用硬件规则 |
| [JAX：reshard 公共接口及单进程分支](https://github.com/jax-ml/jax/pull/29632) | 2025-06-22 | 公开 API 暴露与本地可用 mesh 下 device_put 路由是不同责任；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch36 的 layout 和通信分工不因一个本地 predicate 改写 |
| [JAX：cuDNN SDPA 的 compute capability 限制](https://github.com/jax-ml/jax/pull/29565) | 2025-06-22 | 限定 capability 条件下，存在兼容 kernel 不等此调用侧路径应启用；2 + 1 + 2 = 5 | 深入完成 | 仅报告：局部支持边界，不从测试跳过推所有 fallback |

## 4. 证据与知识整合

### [llama.cpp：Qwen3-Embedding 的 EOS 转换](https://github.com/ggml-org/llama.cpp/pull/14314)

[差异](https://github.com/ggml-org/llama.cpp/pull/14314.diff)的 SpecialVocab 读取 tokenizer.json 的 TemplateProcessing single 模板，检查其尾端是否为 SpecialToken 并与配置 EOS 相比；不是新增 Jinja 比较。若不同则写入模板尾标记，原配置 EOS 只在缺一项时保留作 EOT 或 EOM，两者已有则告警。Ch11 已说明特殊 token 属于序列协议，必须与实际模板和权重一致；不存在可泛化至所有 Qwen 的改码保证，不在书稿新增版本分支。

### [llama.cpp：Pixtral 大图输入容量修正](https://github.com/ggml-org/llama.cpp/pull/14326)

[差异](https://github.com/ggml-org/llama.cpp/pull/14326.diff)在 Pixtral projector 的模型加载分支把 image_size 设为 1024；作者说为避免 Mistral Small 2506 的大图 OOM。实际按比例 resize 后还会按 patch 粒度向上对齐，1024 是对齐前的目标尺寸，不硬性限制最终网格，也不是峰值字节或 token 上限。没有等图像质量、同输入分布、不同设备压力的对照。Ch23 已要求 representation artifact 声明有效分辨率和后续容量预算；数字仅属该版本。

### [llama.cpp：HIP RDNA4 恢复可选 attention 路径](https://github.com/ggml-org/llama.cpp/pull/14323)

[差异](https://github.com/ggml-org/llama.cpp/pull/14323.diff)让 RDNA4 的 FP16 MMA 能力判据同时配对 ROCWMMA_FATTN 与 GFX12 编译条件，避免没有相应 MMA 构建的目标被挡在 vector 路径之外。作者说明是此前回归，非全面启用／关闭 Flash Attention；不是硬件泛化和吞吐证据。

### [JAX：reshard 公共接口及单进程分支](https://github.com/jax-ml/jax/pull/29632)

同窗 [#29631](https://github.com/jax-ml/jax/pull/29631)将 reshard、auto_axes、explicit_axes 导到 jax.sharding。[#29632 差异](https://github.com/jax-ml/jax/pull/29632.diff)在当前 concrete mesh 存在且非多进程时按目标 spec 调 device_put；其他条件保留既有分派，不能把本地条件继承给跨进程，或保证副本不会搬运。合并不等于发行，不由公开命名担保 API 已全部迁移。

### [JAX：cuDNN SDPA 的 compute capability 限制](https://github.com/jax-ml/jax/pull/29565)

[差异](https://github.com/jax-ml/jax/pull/29565.diff)恰在 compute capability 10.3 的 Flash Attention 判据抛不支持，位置在 FP8 分支之前，同时两处相关测试 setup 跳过。维护者注释说 cuDNN 会回退到 Ampere kernel；这里不从注释推全 Blackwell、其他 API、校验已跑过或替代路径有优势。

## 5. 缺口与下一步

本窗终态保留项：腾讯混元整源与 OpenReview FDruZlKWUb 不查同身份及替代路径，仅在明确解除停查后重开。Z.ai／Seed／ERNIE 旧目录缺本窗切片，只在有具名原始发布、带日期官方历史目录或可证明历史可见的原始制品时定点补查。以上不用于正面证据，不进入 Books，不支持无遗漏断言。

## 6. 复核

复核者：`audit_20250623`（独立日级复核）

结论：通过

核对全部五个家族、六件原始 PR、历史假日日程和北京时间归属；抽检 JAX #29633/#29634、TensorRT-LLM #5355 与相邻发布的排除依据。复核两处 Books 已有覆盖和三项仅报告判断，无需改书。限定查询与外部缺口按原范围记录，不作为完整历史目录。
