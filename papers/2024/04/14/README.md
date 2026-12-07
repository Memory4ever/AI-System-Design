# Daily Research — 2024-04-14

**规范：** V3
**窗口：** 2024-04-13 ～ 2024-04-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:30:23+08:00

## 1. 结论

4 月 13 日（北京时间）没有 arXiv 常规公告批次，但不等于没有工程进展。围绕量化模型服务的具名线索定点核了 llama.cpp 的五个合入，三个位于窗外，窗内两项均入选并完成精确版本的静态审阅：

- **结构化生成：** 对有界重复改变文法表示，可以减少同一输出长度对应的重复解析路径；同一提交也收紧数字长度并加入字符串长度约束。前者应验合法集合是否保持，后者应验接口接受边界，两者不能用一个“更快”的结论概括。
- **模型兼容：** DBRX 接入不是原模型发布，也不只注册一个 GGUF 名称。转换器需重排特定专家权重并保存配置，运行时需保留 QKV 截断和 LayerNorm，再调用已有的 MoE 计算路径。未验证与源模型的逐层或生成等价。

唯一候选家族 2，深入审阅 2；#6555 已落到 Ch44，#6515 仅报告。机构历史切片的保留项见 §5。

## 2. 来源覆盖

原始日期、到达的入口、停止点与代表性判断见 [Discovery](../_sources/daily-20240414/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按北京时间过滤相邻 04-09～04-17；唯一日期条目是 04-14 的 [OpenAI Japan](https://openai.com/index/introducing-openai-japan/)。[API Changelog](https://developers.openai.com/api/docs/changelog) 的 GPT-4 Turbo with Vision 04-09、Batch 04-15 也均窗外 | 已检查 | 无；只覆盖 RSS 与所查官方技术发布，不把论坛中的产品 rollout 当技术证据 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 News/Alignment 切片未呈现本窗，按 04-12～04-14 定点搜索回到 [04-09 原文](https://www.anthropic.com/research/measuring-model-persuasiveness)，未找到当日原件 | 受阻 | 缺跨 04-13 的官方 Research 条目切片 |
| SRC-GOOGLE-AI | [Google Research 四月 Blog](https://research.google/blog/2024/04/) 完整可见八张卡，窗界附近 04-12 音频分离、04-16 最小割；DeepMind 新闻第 9 页跨春季，四月唯一可见的 [AI assistants 原文](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/) 为 04-19；Google Research Publications 本窗课题定点补检无新增原件 | 已检查 | 月档和定点主题边界内无窗内候选 |
| SRC-META-AI | [AI Blog 第 8 页](https://ai.meta.com/blog/?page=8) 的相邻日为 OpenEQA 04-11、MathGPT 应用案例 04-15，04-18 Llama 3 原发布也窗外 | 已检查 | 无 |
| SRC-QWEN | [旧博客第 8 页](https://qwenlm.github.io/blog/page/8/) 检查 [Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/) 04-02 到 [CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/) 04-16 的相邻卡及原页 | 已检查 | 无 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 未返回可用历史正文；[DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release) 03-11～03-14 与 [DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news) 05-06/05-16 是可核的窗外原版 | 受阻 | 官方历史 Research 切片未恢复；两个仓库不是全站发布流水 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 下界为 05-29；[MoonshotAI GitHub](https://github.com/MoonshotAI) 检查长上下文/Agent 具名入口，未恢复本窗发布原件 | 受阻 | 04-13 平台或项目历史目录未恢复 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不请求官方页、仓库或等效入口 | 受阻 | 按暂停约束隔离，不作为覆盖完成证据 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released) 与 [GLM-4 Project Updates](https://github.com/zai-org/GLM-4#project-updates)；04-14 命名条目是 2025 年，2024 开源条目从 06-05 可核 | 受阻 | 没有跨本窗的官方 Research 历史目录 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers) 和官方目录返回的 papers/blog 切片按北京时间过滤；可见的 Magic-Boost（04-09）和 HQ-Edit（04-15）均窗外 | 受阻 | 可见切片终页有返回总数差，不能据此称该目录零命中 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 现行研究页和 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 的模型发布记录不覆盖 2024-04-13 | 受阻 | 缺文心当期官方技术目录或同窗原文 |
| SRC-XIAOMI-MIMO | 定点核对 [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo) 与首份 [MiMo-7B 技术报告](https://arxiv.org/abs/2505.07608)；MiMo 系列为 2025 年项目 | 不适用 | 目标窗口无该来源实体 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 及 [MiniMax-AI](https://github.com/MiniMax-AI) 的相关发布入口未提供有效本窗归档；官方 [abab6.5 公告](https://www.minimax.io/news/abab65-series) 为 04-17 | 受阻 | 缺跨 04-13 的官方技术历史切片 |
| SRC-ARXIV | [官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule) 加 [周五列表](https://web.archive.org/web/20240412193638id_/https://arxiv.org/list/cs/new) / [周一列表](https://web.archive.org/web/20240415045515id_/https://arxiv.org/list/cs/new) 的源页日期，闭合无周末公告窗口；不把相邻列表的工作日条目当筛选队列 | 已检查 | 本窗没有 New、Cross 或 Replacement 常规公告 |
| SRC-LLAMA-CPP | 04-13 量化并发文章触发具名 server 核查；GitHub Search API 只取 `repo:ggml-org/llama.cpp is:pr merged:2024-04-12..2024-04-13 server` 的 5 项，逐项用 Pull 原件 `merged_at` 换算北京时间，窗内 2 项 | 已检查 | 仅核触发的服务/兼容切片，不是项目所有 PR 或性能复验 |
| 表外：[Isaac Chung](https://isaac-chung.github.io/blog/concurrent-requests) | 04-13 具名作者页面全文，检查并发 GGUF 服务、现有 continuous batching 和 KV 调度的证据 | 已检查 | 说明性文章排除；未把转述当作实验 |

没有触发其他按需来源；未扫描每周组。暂停的 OpenReview 条目及等效入口未访问。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #6555：JSON Schema conversion](https://github.com/ggml-org/llama.cpp/pull/6555) | 2024-04-13 | 将一部分有界重复改成连续可选尾部，并改变字符串和数字的实际可接受边界，要求分验表示等价与接口语义；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-DECODE` [Ch44 约束生成](../../../../books/part-05-inference-system/44-decode.md#约束生成还要维护parser与未来支持) |
| [llama.cpp #6515：`DbrxForCausalLM` support](https://github.com/ggml-org/llama.cpp/pull/6515) | 2024-04-13 | 在 GGUF 转换、张量布局与运行时图间落实 DBRX 兼容，不能由 MoE 家族名推断支持；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本相关的移植接线，未发现通用 MoE 机制变化或独立等价证据 |

## 4. 证据与知识整合

### [llama.cpp #6555：JSON Schema conversion](https://github.com/ggml-org/llama.cpp/pull/6555)

- **本次事件：** [合入提交 `ab9a3240`](https://github.com/ggml-org/llama.cpp/commit/ab9a3240a9da941fdef5cd4a25f2b97c2f5a67aa) 进入主支；[Pull API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/6555) 的 `merged_at=2024-04-12T18:43:38Z` 对应北京时间 04-13。审的是合入的实现合同，与 04-08 公开草案不同，不迟移草案或声称二进制同日发布。
- **表示层：** [C++ 转换器](https://github.com/ggml-org/llama.cpp/blob/ab9a3240a9da941fdef5cd4a25f2b97c2f5a67aa/common/json-schema-to-grammar.cpp#L19) 将必须重复的前缀与有界可选尾部分开，让后继的可选项嵌在前一项之后。对于这个受支持构造，连续选择仍表达相同的次数上下界，却可减少等价前缀上的重复解析路径；不是改变模型 forward，也不是换一个模型来满足 schema。对数组，首次项与后续项的分隔符位置亦要保真。
- **接口层：** 同一提交让字符串 `minLength`/`maxLength` 进入转换路径；[数值原语](https://github.com/ggml-org/llama.cpp/blob/ab9a3240a9da941fdef5cd4a25f2b97c2f5a67aa/common/json-schema-to-grammar.cpp#L81) 对数字的整数、分数、指数段通过各自的语法边界限长，不能概括成“统一 15 位有效数字”或任意 JSON Schema 完整实现。绝不能仅由合法字符形状推出业务语义、任意 Unicode 长度口径或终止保证。
- **证据与 Books 边界：** [转换测试](https://github.com/ggml-org/llama.cpp/blob/ab9a3240a9da941fdef5cd4a25f2b97c2f5a67aa/tests/test-json-schema-to-grammar.cpp#L165) 随提交增加或更新预期文法；PR 中作者的示范并非控制变量的服务对照，完整 workload、硬件、并发、SLO 和评估配置未披露，本次未运行其实现。Ch44 [约束生成还要维护 Parser 与未来支持](../../../../books/part-05-inference-system/44-decode.md#约束生成还要维护parser与未来支持) 在设备放置与合法未来之间补入约束编译边界：能保持合法集合的表示改写，和有意改变接受域的接口约束，应分别验证；不把任何局部变化外推到整个请求延迟。

### [llama.cpp #6515：`DbrxForCausalLM` support](https://github.com/ggml-org/llama.cpp/pull/6515)

- **本次事件：** [合入提交 `4bd0f93e`](https://github.com/ggml-org/llama.cpp/commit/4bd0f93e4ab4fe6682e7d0241c1bdec1397e954a)；[Pull API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/6515) `merged_at=2024-04-13T09:33:52Z`，不是草案日期，也不是此前 [Databricks DBRX](https://www.databricks.com/blog/introducing-dbrx-new-state-art-open-llm) 的原发布。
- **实现接缝：** 合入 diff 的 `DbrxModel.set_gguf_parameters` 和 `write_tensors` 保存 KV heads、QKV clip、专家数及 top-k，按 GGML 约定表示 fused expert tensors；其中 down projection 要调换相应轴，并写出后端能识别的量化权重名。`build_dbrx` 使用 LayerNorm、在切 Q/K/V 前对融合投影做 clamp，并调用复用的 `build_moe_ffn`。项目原文明确此前 [#6387](https://github.com/ggml-org/llama.cpp/pull/6387) 和 [#6505](https://github.com/ggml-org/llama.cpp/pull/6505) 提供 fused experts 支撑；不把这些旧操作当成这日的新发明。
- **证据与 Books 边界：** 代码能确认被接入的路径；PR 提供 F16 和若干 GGUF 量化样例，PPL/HellaSwag 部分仍标待测，没有完整输入长度、GPU 配置、并发和质量/性能对照，不足以证明与 HF 参考图一致或量化无损。本次未编译或运行 DBRX。这里只记录此版本兼容，既不把打通格式写成新的 MoE 原理，也不把样例输出写成验证通过，不改 Books。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。当前可执行的本窗工作已收尾。

- **Anthropic Research、DeepSeek Research：** 前者当前 Research/News 列表没有 04-13 历史切片，后者 Research 当前响应未给历史正文，绕到具名官方原件分别只证 04-09 或 03/05 月事件。获得两家各自覆盖 04-13 的可分页研究原档，或有原始日期及技术正文的本窗公告，才分别重开对应行。
- **Moonshot/Kimi、Z.ai：** Kimi Blog 只回到 05-29，GLM 可定位的项目历史/发布说明不覆盖 04-13。需要各方当期平台/研究目录的有效一页，或具有落窗依据的长上下文、Agent、架构/训练技术公告；只重开各自 04-13，不接受当前首页或后续型号代证。
- **ByteDance Seed：** 已到返回的 end token，但 52/31 的声明总数与在手 47/2 条不齐，无法区分目录未披露、切片筛选还是归档缺行。恢复两个类型的覆盖本窗的原始分页及齐全证明，或具名 Seed 窗内原件，再只重开 Seed 发现。
- **Baidu ERNIE、MiniMax：** 现行技术页与后来上线的工程仓库不能恢复各自 04-13 发布流；MiniMax 的 04-17 公告只证该事件窗外。需各自当期官方技术目录或可归日的同窗技术正文，才分别恢复对应行。
- **腾讯混元：** 用户暂停，不用于全覆盖判断；只在用户另行明确恢复时定点重开。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

重核官方日程及相邻原榜的日期、行数和时区，两侧的常规公告不归北京 04-13。两项工程候选均复查最终 SHA、GitHub 网页合入时间元数据与精确差分；读取 API 限流不改变网页可核的合入记录。定点抽查三项窗外合入、既有并发教程、Google 音频例、Seed HQ-Edit 日期、OpenAI Japan 与 GLM 跨年线索，不把这些抽检当成历史目录无遗漏。#6555 的书稿写入已由未写入该处的 `apr14_v3` 对照原实现、转换测试与前后论证核实；#6515 仅静态确认移植边界，不声称数值或吞吐。V3、相对链接、Markdown 与空白检查通过。
