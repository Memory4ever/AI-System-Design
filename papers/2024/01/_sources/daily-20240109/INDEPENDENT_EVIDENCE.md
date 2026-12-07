# 2024-01-09 Daily：候选证据、Books 与来源停止

复核者：本对话主协调者，非日报和 Books 改动作者。来源窗是北京时间 01-08。复用了[独立首批准入](INDEPENDENT_FIRST.md)中已核的榜位、版本、合入时钟、[当日作者的检索范围](DISCOVERY.md#作者接续与首批交接)及未变化的排除证据；再读全部 20 项的具名确版和实际书稿。仅核合同要求的证据，未运行模型、内核或工具。

## 证据与处置

| 项目 | 实际核对及取舍 |
| --- | --- |
| N14 / 3DGS 压缩，深入 | [§§4–6/Tables 2–3](https://arxiv.org/html/2401.02436v1#S6.T3)核敏感度量化、近似质量和最终载荷。Garden 1379.99→46.57 MB 时 LPIPS .115→.144；Bicycle 同作者 renderer 用原/压缩表示的 215/321 FPS，93 FPS 来自另一 renderer。不得把文件比写成运行内存捷径，保场景和质量条件；仅报告。 |
| N26 / 描述袋，标准 | [§3/Tables 1、3](https://arxiv.org/html/2401.02460v1#S3.T3)检查只在测试写属性、训练描述袋和训练类名的区别。CUB 的 visual 53.36、habitat 53.69 是同域不同文字条件，不证明每图可见，也不外推跨域。仅报告。 |
| N59 / CoCoT，标准 | [§4 Tables 1–2](https://arxiv.org/html/2401.02582v1#S4.T1)的 GPT-4V Raven-50 30→45，Winoground Group 37.75→44.50；Factify-V 的 Gemini CoCoT 77.80 低于 CCoT 80.20。Group 是双向匹配，不是逐句有出处或同输出预算，保原始基线；仅报告。 |
| N86 / HD，标准 | [§4/Tables 1、3](https://arxiv.org/html/2401.02644v1#S4.T4)的粗规划与条件细化；Maze2D 119.5/133.4/139.9 三路数同时出现于 Table 3，Table 1 是长规划实验，100 seeds 明用于作者 HD。分数不是成功率；只采用普通仿真，不外推物理路径。仅报告。 |
| N104 / Infinite-LLM，深入 | [§4.2、§6.2/6.5](https://arxiv.org/html/2401.02669v1#S6.SS5)核分段统计、远端运算与先拉 KV 对照；分解报告相对 TP8 attention 多 5–10% 延迟，不等整个服务变慢同幅。吞吐按长请求 1%/10%/30% 的具名配置回落；不同基线 GPU 资源不能混用，容量与吞吐两题。具体版式未给通用 SLO。**已实施并写后通过**，见 [Ch45 POST](INDEPENDENT_BOOKS_POST.md)。 |
| N108 / SDXL 蒸馏，标准 | [§§3–5/Tables 1–2](https://arxiv.org/html/2401.02677v1#S5.T1)的 25 步、A100、batch 1、guidance 9 条件及 3.135/2.169/1.616 s。盲评 SSD-1B 528/1000 不代表 Vega 或显著差异；新技术报告不重计旧卡、旧权重，梯度成本在训练端。仅报告。 |
| N134 / PESC，标准 | [§3 与 Tables 1–2](https://arxiv.org/html/2401.02731v1#S4.T2)为冻结共享 FFN 原权重、专家 adapter、top-2 routing；34B→39B 是总参数，58.0→59.3 是汇总评价，HellaSwag 对另一 MoE 有反向。未孤立专化、未实测 all-to-all 与驻留峰值；仅报告。 |
| N164 / OCI，标准 | [§§3–4 Tables I–II](https://arxiv.org/html/2401.02814v1#S4.T1)核对象绝对/相对位置与表征对照；Franka Kitchen 61.7 对去绝对 54.2、去相对 49.6。外部感知、示范、人群是额外条件，不是目标普遍能落地；只记录常规仿真任务。 |
| N204 / ASR 词网，标准 | [§§2–3/Table 3](https://arxiv.org/html/2401.02921v1#S3.T3)为词槽候选直接进入 LLM。固定 NMSQA one-shot，GPT-3.5 EM 43.0→44.7，BLOOMZ-3B 27.1→24.3；passage 为真值文本，不能把后级最佳设置代线上 ASR 的质量/时延，保 1-best。仅报告。 |
| N209 / ADMM，标准 | [§§2–3/Table 1](https://arxiv.org/html/2401.02938v1#S3.T1)区分固定 mask 子问题与外层重选；LLaMA-7B 2:4 的三方法 PPL 11.00/10.38/9.90，80% 固定 mask 202.04 反差于 154.75，不能由收敛或 PPL 推稀疏运行 kernel。仅报告。 |
| N216 / DeepSeek LLM，深入 | [§3.2–3.3/Table 4、App. A Table 17](https://arxiv.org/html/2401.02954v1#S3.T4)实际核 model axis 是 FLOPs/token、验证是 bits-per-byte。三语料模型轴 .450/.524/.578；67B Chat 的局部 DPO 有 GSM8K 上升但 MATH 与 HumanEval 下滑，不能合并到不同主表或说语料某单维度致因。早权重与本窗新增对照分开；Ch7 已有配平和外推条件，旧点值仅报告。 |
| N218 / DVT，深入 | [§4、§5 Tables 2/4](https://arxiv.org/html/2401.02957v1#S5.T2)的离线 per-image teacher 和冻住主干后的学生块；DeiT-III 的 ADE20K mIoU 32.73→36.57，而 NYUd RMSE .5880→.5891；带/不带显式位置的小差额也不是机制证明。**已实施并写后通过**，见 [Ch23 POST](INDEPENDENT_BOOKS_POST.md)。 |
| llama.cpp #4809，纠错深入 | [d5a410e 补丁](https://github.com/ggml-org/llama.cpp/commit/d5a410e8556191672465f7ff58682ea2474038b0.patch)核单值转换的尾部单位与保留量化路径的分派，非测得内存安全或吞吐，不记录触发或利用数据。仅报告。 |
| llama.cpp #4812，标准 | [226460c 补丁](https://github.com/ggml-org/llama.cpp/commit/226460cc0d5b185bc6685fb76f418fd9418d7add.patch)独立公开 no-kv-offload 参数，赋值取反进入 context，两个负载配置与输出有维度；不能把它解释为关闭缓存或实测数据。仅报告。 |
| llama.cpp #3856/#4815，深入 | [原语 b0034d9](https://github.com/ggml-org/llama.cpp/commit/b0034d93ce2949ce7d9c098ca02e56f66cd484e2.patch)按序列和位置范围修正已有 cell 的逻辑位置/差量；[52531fd](https://github.com/ggml-org/llama.cpp/commit/52531fdff88764282c1b233174721aab8347252d.patch)连到分组移动而非默认丢弃路径。位置缩短没减少相同 token 的驻留，合成诊断不是长文检回保证；Ch13、Ch45 不重复写历史 CLI。 |
| llama.cpp #4773，深入 | [dd5ae06 补丁](https://github.com/ggml-org/llama.cpp/commit/dd5ae06405c5565b99889bdb3f168f4351252cfb.patch)的 IQ2_XXS FP16 标度与 32×16-bit，在 256 元素布局为 66 bytes；源码枚举与文件类型分开，CUDA 的 Q8_1 消费路径与 CPU 的 Q8_K 分开，Metal 有专用分支不意味所有 shape 支持。仅报告实现边界。 |
| R295 / DDPO，重要修订 | [v4 Table 1/Fig. 8](https://arxiv.org/html/2305.13301v4#A1.T1)相对 [v3](https://arxiv.org/html/2305.13301v3)新增推理引导和训练目标的比较。单提示 50 样本的 6.14±.05 / 6.63±.03 是旧实验报告的标准误；20K 的引用点不配平梯度、采样支付时机或曲线，不能替外部评价。仅报告。 |
| R354 / FlashDecoding++，重要修订 | [v3](https://arxiv.org/html/2311.01282v3#S6) 与 [v4](https://arxiv.org/html/2311.01282v4#S6)的相对 Hugging Face 最大倍数 RX7900XTX 2.08→2.27、MI210 2.18→3.93；NVIDIA OpenPPL 平均 1.34→1.24，A100 FlashDecoding 1.37 不变。表述与峰值/平均属于不同分母，不推重新运行、新 kernel 或 SLO。仅报告。 |
| R372 / KwaiAgents，重要修订 | [v1](https://arxiv.org/html/2312.04889v1#A2.E8) 对 [v2](https://arxiv.org/html/2312.04889v2#A2.E8)式 8 变换候选与参照分差的方向，并从 max 改 min；旧版无法由该 max 符合文字的封顶意图。未能由公式确定哪个版本生成主表；只做评价纠错，不迁评估结果。仅报告。 |
| Qwen #922，纠错深入 | [69a7eeb 净补丁](https://github.com/QwenLM/Qwen/commit/69a7eebbf5cc898d64c04df7b224c2ed033b8f16.diff)核默认 device_map、ZeRO-3 与低 CPU 内存加载守卫、普通 LoRA 的路径名约定、shell 默认值与 cu121 构建说明。未实测当前依赖/镜像/内存，不写成 Ch39 通则。仅报告。 |

## 排除、来源及日级复核剩余

- R376 的 [v1](https://arxiv.org/html/2312.07910v1) / [v2 比较附录](https://arxiv.org/html/2312.07910v2#A1.T1)核到库能力描述与增加枚举，并没有增加受控防御效果；不采用攻击方法。R380 用 [v3 PDF](https://arxiv.org/pdf/2312.10997v3)/[v4 PDF](https://arxiv.org/pdf/2312.10997v4)比正文（HTML 只出了摘要与参考），6.4 引导段改位置、图表移页、模块改名，没有新增受控证据。R382 用 [v1 §2–4](https://arxiv.org/html/2312.11514v1#S2)/[v2 §2–4](https://arxiv.org/html/2312.11514v2#S2)核原稿已报告不依赖 OS cache 的设备测量，v2 进一步说实际系统可以用 cache，未做实际端侧比较或新策略。三个都不作为新贡献；未增日期或 Books。
- 正常排除复用首批 N85 系统综述、C222 意识类比及工具包 #4822；N152 的常规评测未单独操纵双记忆，不能由整框架对照归因。“更安全”范围的排除只保留不包含操作的聚合判断。OpenAI 窗内新闻是官方政策与合作说明，不是模型/API 的技术变化；Google UX 官方原件为研究实践/既有案例介绍，未给当窗可配平新机制。Qwen 和 DeepSeek 文件用同日实际工件与变更范围，不以仓库通报替同期机构覆盖。
- 重新核来源边界：arXiv 为同期 cs/new 三栏目首尾、注册主题到末项、确切相关版本，不用历史 Catchup 或把整榜数字当候选分母。常规机构 RSS/博客、主题触发的官方仓/补充版本均按[作者实际到期入口](DISCOVERY.md#机构切片补核)校对。同期历史清单不可用的项保留 §2 和 §5 的逐源恢复条件；无成功的实际覆盖就不写“无遗漏”，不让仅显示后期页、壳页、部分 Git 历史或 Seed 少返回的响应担保完整性。混元保持暂停。
- 待作者把 [POST](INDEPENDENT_BOOKS_POST.md) 的确切位置和以上校改写回报告，再核实际 README 与结构验证。此回执不代最终 §6 签收。
