# Weekly Research — 2024-W02

**规范：** V3
**窗口：** 2024-01-07 ～ 2024-01-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:16:50+08:00

## 1. 结论

三个新增家族均已审阅并独立验收：Triton 2.2.0 标准审阅，Mistral 01-11 和 Mixtral v1 分别就兼容性变更与路由反证定点深入。Triton 2.1.0 已有 CUDA/Torch 调试解释器；2.2.0 所查工件提供不必改变 `@jit` 声明的 CPU 顺序解释路径，不是 GPU kernel 的数值、并发或性能证明。Mistral 的变化是未知参数改为拒绝；Mixtral 的局部性随层而变，不能由 Topic 频率或相邻重合推出领域专家与新调度收益。三项都有实际 Books owner 覆盖，本周无书稿改动。

已核准 01-08～01-14 七份已验收 Daily 的实际窗口；日级已处理事件只作跨日综合，不复制进本周新候选表。

## 2. 来源覆盖

周日汇编日为 01-14，复用[逐日映射及本周原回执](_sources/FIRST_PASS.md#七份日报的复用依据)与[共享 Daily 账](../_sources/DAILY_REUSE.md#2024-w02)。周频工程复用[官方 Release A](../_sources/RELEASES_A.md#1-月先行核查)、[官方 Release B](../_sources/RELEASES_B.md#1-月交接)、[PyPI 时间片](../_sources/PYPI.md#2024-w02)；机构以[共享机构账](../_sources/INSTITUTIONS.md)当前实录为限。没有补扫每日组或其它周。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日 RSS／当期 Research 回放；[01-12 Daily](../../01/12/README.md#2-来源覆盖)的 GPT Store/Team 和 [01-13 Daily](../../01/13/README.md#2-来源覆盖)的 Digital Green | 已检查 | 分发公告和应用案例不等模型或通用系统机制；限所查目录 |
| SRC-ANTHROPIC | 七日 Research/News 同期回放；共享账 3 日有边界、4 日缺 | 受阻 | 旧研究档不全；不重读风险正文 |
| SRC-GOOGLE-AI | 七日官网博客和 DeepMind 具名切片；Cognitive Maps 的 01-11 卡和 01-12 arXiv 已由日报分开 | 受阻 | Google Research Pubs 逐日层未恢复，具名早于 arXiv 的正文未证，不改日 |
| SRC-META-AI | 七日 FAIR/Engineering；[01-10 Daily](../../01/10/README.md#2-来源覆盖)的 W4A16 署期摘要 | 受阻 | 当时可取附件未证，不能将后来 PDF 的性能回填；机构索引亦不全 |
| SRC-QWEN | 七日 Blog／RSS及具名仓；01-09 日报 #922、01-12 日报兼容提交 | 受阻 | 一日旧博客档缺，已处理工程事件不重开 |
| SRC-DEEPSEEK | 七日项目回执；[01-12](../../01/12/README.md#2-来源覆盖)制品和[01-13](../../01/13/README.md#2-来源覆盖)报告修订 | 受阻 | 具名时钟和版本已判，不代全机构历史索引 |
| SRC-MOONSHOT | 七日的当时旧站、博客和具名仓结果 | 受阻 | 壳页和较晚目录不能替代早期技术档 |
| SRC-TENCENT-HUNYUAN | 整窗继承用户暂停；[01-11 日报](../../01/11/README.md#2-来源覆盖)的“不适用”明确为本次豁免，非历史不存在 | 受阻 | 只在用户授权后恢复，不访问替代入口 |
| SRC-ZAI | 七日所见历史入口及 ChatGLM3 具名事件；01-14 日报仅示例修正 | 受阻 | 缺日期完整的 Research 历史目录 |
| SRC-BYTEDANCE-SEED | 七日的技术目录/双 locale 实际项和末页 | 受阻 | 实返与声明计数不同，需当期未返项或具名正文 |
| SRC-BAIDU-ERNIE | 七日的 ERNIE 项目和千帆日期表 | 受阻 | 产品目录和项目切片不等历史研究索引 |
| SRC-XIAOMI-MIMO | 七日复用：指定 MiMo 技术线首次开源阶段晚于本窗 | 不适用 | 不外推小米其他项目 |
| SRC-MINIMAX | 七日复用的现 Blog、回顾和旧域缓存 | 受阻 | 本窗技术目录或当时可定日原件 |
| SRC-ARXIV | 复用七份 Daily 的实际主题切片；01-07 仍见 01-05 榜，01-13 仍见 01-12 榜，均未挪入新候选 | 已检查 | 仅已核公告和主题范围，不推全分类或非例行渠道无遗漏 |
| SRC-MISTRAL | 共享机构账的 12-11 旧 Blog 及 01-16 夹界；作者定读 [Release notes](https://docs.mistral.ai/resources/release-notes)末两条 01-11 正文与 [Mixtral v1](https://arxiv.org/abs/2401.04088v1) | 已检查 | 两项有[实际证据处置](_sources/EVIDENCE.md)；不推其他渠道零 |
| SRC-AI2 | 共享账 Research 82–117 实到 2023-12-31，指向 01-16 easy-to-hard；Papers `year=2024` 页 1–10，语言模型 0/10/20/30 与具名主题 | 已检查 | 仅有界卡片与 Papers 主题，本窗未确认另有公告；出版年份不代日，语言模型还有 next 不扩大 |
| SRC-BLACK-FOREST-LABS | 共享账 Research/Blog、官方 sitemap 与 08-01 公开启动原文 | 不适用 | 只指 BFL 这条公开发布线当时未开，不作注册日判断 |
| SRC-PHYSICAL-INTELLIGENCE | 共享账官方 Research 到 10-31 π₀ 末项 | 受阻 | 末项不证明此前未存在；只接同期官方目录或具名原件 |
| SRC-WORLD-LABS | 共享账 Research 最早可定 12-02 技术卡；News 外链与研究分开 | 受阻 | 缺更早官方技术档；创始人个人演讲不补机构发布 |
| SRC-SSI | 共享账主页未给带日启动，Updates 2024-09-04 公司条目与次年条目相邻 | 受阻 | 待 2024 早期可定日机构原件；不扩大风险主题 |
| SRC-REFLECTION-AI | 共享账 Blog/Newsroom 可见切片为后期，末页指示不代历史 | 受阻 | 缺年初同期官方发布或历史目录 |
| SRC-AMI-LABS | 共享账 Updates 记 2026-03-10 官方上线 | 不适用 | 只限这条公开项目线 |
| SRC-THINKING-MACHINES | 共享账 Blog/News 真实最早卡为 2025，未取得官方带日初始公告 | 受阻 | 后期卡不是未存在证明；待官方起点或同期原件 |
| SRC-PRIME-INTELLECT | 共享账 Blog 读实际 2024 五条，最早 04-23 | 受阻 | Q1 缺可定日同源记录，不宣称本窗零 |
| SRC-SAKANA-AI | 共享账同一 Blog 长页跨 2023-07-07 与 2024-01-16，筛双语同日记录 | 已检查 | 限可见技术博客，不推全组织无代码或公告 |
| SRC-RECURSIVE | 共享账官方 2026 公开走出 stealth 与初期技术原件 | 不适用 | 只指当前公开发布线 |
| SRC-MIND-LAB | 共享账 Publications/Updates 记 2025-12-01 官方介绍 | 不适用 | 只指该公开研究线，不拿母机构作品填档 |
| SRC-SAND-AI | 共享账 Research 三张 2025-04-21 卡及官仓具名 Releases | 受阻 | 缺 2024 可定日子目录或原件，不扫主线 |
| SRC-EVERMIND | 共享账官网/Blogs 最早定位 2025-11-18 技术项 | 受阻 | 缺早期自有研究原件，不推从未存在 |
| SRC-METR | 共享账 Research 的可见日期夹 2023-07-31 与 2024-02-29 | 已检查 | 限可见普通评价目录，不打开风险任务正文 |
| SRC-PYTORCH | Release A `2.1.2` 北京 12-15 至 `2.2.0` 01-31；PyPI 同周无新 | 已检查 | 限公开 Release 与发行 |
| SRC-MEGATRON-LM | Release A `core_v0.4.0` 12-15 → `core_v0.5.0` 03-23；PyPI 本窗无新 | 已检查 | 限公开 Release 与发行 |
| SRC-DEEPSPEED | Release A `0.12.6` 12-21 → `0.13.0` 北京 01-20；PyPI 后者亦在 01-20 | 已检查 | 不把下一周源码、包或功能填回 |
| SRC-VERL | Release A 实读止于最早 `v0.1rc` 北京 11-01；本周 PyPI 无新 | 已检查 | 公开 Release/分发，不推无早期开发 |
| SRC-VLLM | Release A `0.2.7` 01-04 → `0.3.0` 01-31；对应 PyPI 时钟另存，均窗外 | 已检查 | 不从版本差证明无主线提交 |
| SRC-SGLANG | Release A 实读止于最早 `v0.1.5` 北京 01-18；PyPI 首见 `0.1.3` 01-16 | 已检查 | 只限 Release/包及具名 01-17 LMSYS 正文，不断言无更早代码 |
| SRC-TRITON-LANGUAGE | Release A 无历史 v2.2.0 Release 对象/精确 tag；共享 PyPI 确定本窗 2.2.0，作者对读[两个确版 wheel](_sources/EVIDENCE.md) | 已检查 | 按包分发，不用 branch 推 GitHub Release 或首次公开实现时点 |
| SRC-FLASHINFER | Release B 1～4 页至末项，最早可见 Release 北京 02-01；PyPI 此包当年无可见项 | 已检查 | 限正式对象/包和该账具名官博链接，不承诺 01 月主线与旧 URL 内容 |
| SRC-NCCL | Release B 当前列表底在 2025；旧 tag 定点受限；共享 PyPI 本窗无分发 | 受阻 | 需要该窗具名旧版的可信日期原件；列表底不等无发布，不重试受限路径 |
| SRC-HF-TRANSFORMERS | Release B 三页夹 12-19 `4.36.2` → 01-22 `4.37.0`，PyPI 也夹窗 | 已检查 | 限 Release/包，不推 PR 空 |
| SRC-KSERVE | Release B `v0.12.0-rc0` 12-25 → `rc1` 01-27；PyPI 亦夹窗 | 已检查 | 不用稳定版代 RC |
| SRC-RAY | Release B 两页夹 `2.9.0` 12-21 → `2.9.1` 01-19，PyPI 2.9.1 同日 | 已检查 | 限所查对象/包，不推主线没有变化 |
| SRC-MCP | Release B 规范与官方 Python/TypeScript SDK 到各自页尾；早期可见记录始于 2024 秋，PyPI 本窗无 | 已检查 | 只证所查 Release/包，不能由版本名判发布日期 |
| SRC-LLAMA-CPP | 复用 01-08/09/10/12 日报的具名主线、输出计数、GQA、`/health`、ggml 等回执 | 已检查 | 只承诺这些实际触发日和具名补丁 |
| SRC-OPENREVIEW | [01-10](../../01/10/README.md#2-来源覆盖) Tiramisu 与 [01-11](../../01/11/README.md#2-来源覆盖) Chain-of-Table、MAGNeT | 受阻 | 缺能绑定公开时点的早期完整版本；不重试验证页、不扫 ICLR 全会 |
| SRC-STANFORD-CRFM | [01-10 §2](../../01/10/README.md#2-来源覆盖)已对读具名 HELM 修订，只改致谢 | 已检查 | 限该修订，不代 CRFM 目录 |
| SRC-TENSORRT-LLM | [01-10 日报 §2](../../01/10/README.md#2-来源覆盖)和[作者定点回执](../../01/_sources/daily-20240110/AUTHOR_FOLLOWUP.md)的 #846/#848；#846 公开 PR 未能定时 | 受阻 | #848 文档已排；#846 待能绑定 SHA 的公开时钟，不重试受限 API |
| SRC-LM-EVAL-HARNESS | [01-10 日报 §2](../../01/10/README.md#2-来源覆盖)同窗具名主线切片为空 | 已检查 | 限此次触发日和 repo，不外推全周其它依据 |
| 表外：[Mixtral 量化对照](https://github.com/ggml-org/llama.cpp/discussions/4800) | [01-08 日报已验收](../../01/08/README.md#6-复核)，对照与权重发布分开 | 已检查 | 权重首次可取持续隔离 |
| 表外：[ACM-CIKM](https://www.sigweb.hosting.acm.org/toc/cikm23.html) | [01-11 日报 §2/5](../../01/11/README.md#5-缺口与下一步)核 G-Meta 前稿身份 | 受阻 | 待同作者旧版全文比较图 4，不重计首发 |
| 表外：[MERA](https://a-ai.ru/?page_id=2216) | [01-11 日报 §2/5](../../01/11/README.md#5-缺口与下一步)核 AI Alliance 早期发布 | 受阻 | 待有确版的同期任务、脚本或榜单，不重计首发 |

其余按需源无实际触发回执或本轮具名信号，不开通用全站或年份搜索。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Triton 2.2.0](https://pypi.org/project/triton/2.2.0/) | 2024-01-10 | 相比 2.1.0 的 CUDA proxy 调试路径，所查 2.2.0 包可由环境变量将同一 `@jit` 声明导入 host 顺序解释；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 顺序语义与并行计划分责](../../../../books/part-05-inference-system/49-tensorrt-llm.md#顺序程序拥有语义parallel-annotation-拥有-schedule)，轮次差额只留报告 |
| [Mistral 严格 API 参数校验](https://docs.mistral.ai/resources/release-note/2024-01-11-strict-api-parameter-validation) | 2024-01-11 | 未知或不受支持参数从静默忽略改为明确拒绝，旧 wrapper 有兼容性差额；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-GATEWAY` [Ch62 不可降级字段与拒绝](../../../../books/part-06-ai-infrastructure/62-gateway.md#入口状态的归属与协议兼容)，版本史留报告 |
| [Mixtral of Experts v1 路由分析](https://arxiv.org/html/2401.04088v1) | 2024-01-09 | 只收技报按层测相邻 token 专家重合的实证，不重列已公开模型/权重；2+2+2=6 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 路由连续性与驻留分账](../../../../books/part-02-model/21-moe.md#router-连续性必须与-expert-residency-共同设计)，层与分母的原证据留报告 |

## 4. 证据与知识整合

### [Triton 2.2.0](https://pypi.org/project/triton/2.2.0/)

实读同 ABI 两个官方 wheel。旧 2.1.0 已有 `jit(interpret=True)`：CUDA tensor 充当指针，Python 逐个执行打乱后的 program ID。新 2.2.0 以环境变量在装饰时选择 host `InterpretedFunction`，在 CPU 顺序扫描网格并回拷副作用。可以用来定位受支持的索引、掩码与读写问题；缺 NumPy 映射、未实现的原子/屏障、`np.dot` 未消费 GPU TF32 选项以及 host 迁移成本，都禁止把它当 GPU lowering 或并发正确性的 oracle。仅证所查 x86 wheel 的 2.1→2.2 包差，不证明首次公开代码、其它设备/架构、已复现性能或可部署回退。[固定原件、反侧、Books 对照](_sources/EVIDENCE.md)。

### [Mistral 严格 API 参数校验](https://docs.mistral.ai/resources/release-note/2024-01-11-strict-api-parameter-validation)

01-11 官档对照旧静默忽略与新明确拒绝；先前成功不证明参数生效，新行为亦使旧 wrapper 的 payload 可能失效。同日 `safe_prompt` 为文档拼写例，不另算家族、后端改名或防护能力。迁移须核实 endpoint 支持，不能为让请求成功而丢弃不可降级约束；这是设计判断，不是已测部署。不补造 HTTP 状态码、SDK 实际行为或工具授权。见[确版证据与 Ch62 对照](_sources/EVIDENCE.md#mistral-01-11-严格-api-参数校验)。

### [Mixtral of Experts v1 路由分析](https://arxiv.org/html/2401.04088v1)

北京 01-09 原榜 New #443，12 月 Top-2 和权重不重报。§5 表 5 的首选重复率在层 0 约 14%，近朴素均匀 12.5%，在层 15/31 为 19.7–28.4%；`First or second` 统计 Top-2 非空交集。独立均匀的 8 专家参考并未控制所观测的边际频率；弱 topic 差异不排除局部性，也不证明领域专家、EP 均衡、时延或普遍加速。见[确版证据与 Ch21/Ch54 对照](_sources/EVIDENCE.md#mixtral-v1-路由分析)。

### 跨日复用

- 历史信息的两种控制面：[Infinite-LLM](../../01/09/README.md#4-证据与知识整合)按实例放置并从原地 KV 得到可归并部分，[Attendre](../../01/12/README.md#attendre)改变早到 query 的后文消费时点。前者是存储/执行位置，后者是读取资格，并不因同为长上下文而获得同一窗口或成本。两处实际 Books 写后均按原日回执。
- 求值证据要能排除混杂：[视觉特征去噪](../../01/09/README.md#4-证据与知识整合)的密集分割改善并不抹去个别深度结果反退；[污染干预与固定视频池标签替换](../../01/13/README.md#4-证据与知识整合)分别绑定真正暴露与同素材对照。这里不从代理读数推出全部下游或重复更新 Chapters 23/27。

## 5. 缺口与下一步

**本窗终态保留项：** 继续按 [日报复用与恢复点](_sources/FIRST_PASS.md#代表排除与具名保留)隔离 FAIR 当日完整正文、OpenReview 匿名旧版本、TensorRT-LLM #846 公开时钟及 Mixtral 量化权重精确工件（与本表技报不同事件）；NCCL 旧日期只在可合法取得的具名厂商原件到达时重开。日级目录按各日报的实际原件恢复条件，周频目录按[机构账各行](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)重开；混元保持暂停。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

独立对读七日真实窗口与通过回执、到期源与触发的实际停止范围，逐项核三个发布事件、确版证据和 Ch49、Ch62、Ch21/54 的现有承接。Triton 对照 v2.1.0 CUDA proxy 与固定新分支的 CPU 拷贝、`np.dot` 与未实现边界，复核后保留作者 wheel 限定；Mistral 只采用官档确认的 fail-fast 行为；Mixtral 对照登记、原榜具名回执与 v1 §5，保留 top-1 与 top-2 分母及未控制边际频率。不存在本周书稿改动，不签写后。

分层抽检了 8 个负向处置：同期参数拼写文档、12 月 Mixtral 权重发布、FAIR W4A16 署期与可读性、TensorRT #846 与 #848 的时钟/文档差别（合为一组）、NCCL 旧档停点、OpenReview 匿名附件、GitHub Triton 缺 Release 对象、Flux 所属机构的晚出公开线。其余日报排除与已核改书按各自回执复用，不声称重新审过全部原件。V3 结构校验仅作一致性检查。
