# Weekly Research — 2024-W15

**规范：** V3
**窗口：** 2024-04-07 ～ 2024-04-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:47:04+08:00

## 1. 结论

本周于 2024-04-14 汇编。七份已验 Daily 里的多主机 Serving、JetStream、RecurrentGemma 和 llama.cpp 原有证据继续有效。已处理来源未产生周级新增家族：Mixtral 8x22B 社区权重是已处理的制品事件，后续官发不改变本周归属；Ai2 具名论文的 04-12 是提交日，不是 arXiv 公告日。恢复后的工程 A 正式对象当窗为零，不改变筛选或 Books 判断；外部缺口保留，交非作者终验。

## 2. 来源覆盖

逐份核对实际报告标题、前一完整北京时间自然日、状态及独立 §6：[04-08](../../04/08/README.md)、[04-09](../../04/09/README.md)、[04-10](../../04/10/README.md)、[04-11](../../04/11/README.md)、[04-12](../../04/12/README.md)、[04-13](../../04/13/README.md)、[04-14](../../04/14/README.md)。复用其来源、证据和 Books，不重抓。分组与停点见 [Daily 复用账](../_sources/DAILY_REUSE.md#2024-w15)、[实际触发](../_sources/DAILY_TRIGGERS.md)、[机构账](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A](../_sources/RELEASES_A.md)、[Release B](../_sources/RELEASES_B.md#2024-04) 和 [PyPI 窗记录](../_sources/PYPI.md#窗内分发清单)。周级原件和排除详见 [定点记录](_sources/SCREENING.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7/7 日级官方公开档和具名事件 | 已检查 | 限日报实际范围 |
| SRC-ANTHROPIC | 5/7 已查，另 2 日（源日 04-11、04-13）缺 Research/Alignment 当日档 | 受阻 | 同一机构带日技术正文或同期档 |
| SRC-GOOGLE-AI | 7/7 日级 Google Research、DeepMind 旧档及具名差分 | 已检查 | Cloud Next 的托管组管理和实际推理对照不混作一项机制 |
| SRC-META-AI | 7/7 日级 FAIR/工程目录与当窗官方具名材料 | 已检查 | 限原报告范围 |
| SRC-QWEN | 7/7 日级官博、项目与确版 | 已检查 | 不作全仓无遗漏断言 |
| SRC-DEEPSEEK | 7 日限旧端及 VL/V2 具名时间边界 | 受阻 | 缺当日官方技术档 |
| SRC-MOONSHOT | 7 日旧平台与研究项目定点 | 受阻 | 缺同期机构/作者资料 |
| SRC-TENCENT-HUNYUAN | 暂停，继承 7 日原停点；本周未访问 | 受阻 | 只在用户明确恢复后定点重开 |
| SRC-ZAI | 7 日现有 Research、项目与版本的可见切片 | 受阻 | 缺同期官方日期或原件 |
| SRC-BYTEDANCE-SEED | 7 日原分页响应与具名核对；论文/博客返回量不等声明 | 受阻 | 只补有当窗身份的缺页或一手技术稿 |
| SRC-BAIDU-ERNIE | 7 日可见旧技术页和正式仓 | 受阻 | 缺同期有日期的技术档 |
| SRC-XIAOMI-MIMO | 7 日沿用日报对该公开入口起点的结论 | 不适用 | 限这条发布线 |
| SRC-MINIMAX | 7 日可见中英文站与历史项目 | 受阻 | 缺同期技术原件 |
| SRC-ARXIV | 7 日原公告窗、主题检索和最终处置；04-07/13 无常规公告按实际日记录 | 已检查 | 不使用 Catchup；Ai2 的提交和公告分开 |
| SRC-MISTRAL | News 与发布档；04-10 社区确版、04-17 官方确版和官文定点对照 | 已检查 | 04-10 不是同日作者系统说明；参数规模不升格路由机制 |
| SRC-AI2 | 机构账 Research 跨界，Papers 仅有主题过滤范围；单点 2404.08819v1 日期 | 已检查 | 发表年不定公开日；该 arXiv v1 属窗外 |
| SRC-BLACK-FOREST-LABS | 机构账的 08-01 官网发布为公开启动与首模型 | 不适用 | 限公开发布线 |
| SRC-PHYSICAL-INTELLIGENCE | 官网 Research 下界为 10-31 π₀ | 受阻 | 缺当期可定日研究原件；不以最旧可见条目判组织此前不存在 |
| SRC-WORLD-LABS | 机构账官研最早技术稿 12-02，个人消息不代机构原件 | 受阻 | 缺同期可枚举技术档 |
| SRC-SSI | 官网使命页和 Updates 可见早端 09-04 融资 | 受阻 | 缺有当期日签的普通技术资料，不扩风险主题 |
| SRC-REFLECTION-AI | Blog 公开卡片实际下界 2025-08-09，Newsroom 更晚 | 受阻 | 缺同期原件 |
| SRC-AMI-LABS | 明示 2026-03-10 Official launch | 不适用 | 不以成员前身填档 |
| SRC-THINKING-MACHINES | Connectionism、News 可见下界为 2025-09/10 | 受阻 | 缺当期档或可审公开起点 |
| SRC-PRIME-INTELLECT | Blog 2024 五项至 04-23；该稿不在本窗 | 受阻 | 不能以最早可见稿证明更早没有公开 |
| SRC-SAKANA-AI | 机构账官 Blog 夹住 2024、英日去重；03-21 与 04-22 具名技术稿夹窗 | 已检查 | 不把融资或暂缓主题当技术命中 |
| SRC-RECURSIVE | 可核的官方公开发布线在 2026 | 不适用 | 不推私人工作起始 |
| SRC-MIND-LAB | Updates 向下止于 2025-12-01 机构公开介绍 | 不适用 | 不以其他团队作品补档 |
| SRC-SAND-AI | Research 最早可见卡片 2025-04-21，另复用项目 Release 停点 | 受阻 | 缺同期技术原件或制品 |
| SRC-EVERMIND | 官 Blog 卡片可定位至 2025-11-18 | 受阻 | 缺同期原件 |
| SRC-METR | 机构账的 Research 跨界目录，仅一般评价主题 | 已检查 | 不扫描风险域或采用后出稿 |
| SRC-PYTORCH | A p1 末页，W15 正式对象 0；v2.2.2 03-28、v2.3.0 04-25 夹窗 | 已检查 | 限正式对象及已核包 |
| SRC-MEGATRON-LM | A p1 末页，W15 正式对象 0；core_v0.5.0 03-23 与 core_v0.6.0 04-20 夹窗 | 已检查 | 不移动已核 wheel 时钟 |
| SRC-DEEPSPEED | A p1–p2 末页，W15 正式对象 0；v0.14.0 03-08 和 v0.14.1 04-16 均窗外 | 已检查 | 限正式对象及已核包 |
| SRC-VERL | A p1 末页，W15 正式对象 0；PyPI 当窗未见件 | 已检查 | 限正式对象和已核分发 |
| SRC-VLLM | A p1–p2 末页，W15 正式对象 0；v0.4.0.post1 的 04-03 GitHub 与 04-04 包分开，v0.4.1 04-24 | 已检查 | 限正式对象及已核包 |
| SRC-SGLANG | A p1 末页，W15 正式对象 0；PyPI 0.1.14 03-23 / 0.1.15 05-13 | 已检查 | 不扫未发布提交 |
| SRC-TRITON-LANGUAGE | A p1 末页，无 2024 正式 Release 对象；2.3.0 包 04-05 窗外 | 受阻 | 旧 tag 公开时钟未取得，不能由 PyPI 或 target commit 代替 |
| SRC-FLASHINFER | B 正式 03-08 v0.0.3 与此后最近对象夹窗，W15 无条目 | 已检查 | 只限 GitHub Release，不扫无发布时钟的提交 |
| SRC-NCCL | B 的旧档具名对象 403 不重开；PyPI 当窗无核到新件 | 受阻 | 需 NVIDIA 同期可定日公告或 Release 对象原件 |
| SRC-HF-TRANSFORMERS | B：04-02 4.39.3、04-18 4.40.0 夹窗；PyPI 对照 | 已检查 | 官方 Release/包范围 |
| SRC-KSERVE | B：02-26 0.12.0、04-23 0.12.1 夹窗 | 已检查 | 正式对象和 PyPI；不扫未发布主支 |
| SRC-RAY | B：03-22 2.10、04-18 2.11 夹窗；PyPI 对照 | 已检查 | 无本周正式对象 |
| SRC-MCP | B 的公开规范、Python/TS SDK 正式发布均晚于本窗 | 不适用 | 限注册协议，不代判旧 tool calling |
| SRC-JAX | 04-10 Daily 具名 Cloud 触发，0.4.26 04-03 / 0.4.27 05-07 | 已检查 | 不把 Cloud 集成当 JAX 当窗版本 |
| SRC-LLAMA-CPP | 04-08、04-09、04-14 Daily 固定合入、差分与 Books 记录 | 已检查 | 限原触发，未编译、运行或扩扫 |
| SRC-OPENREVIEW | 04-09 Daily 定点 DPFM 早版与 Oxford 出版时钟 | 已检查 | 暂停的其他具名身份不访问、不计覆盖 |
| SRC-TENSORRT-LLM | 04-08 Daily 定点 #1413 单个用户容器报告；正式 0.9 邻近在 04-16 | 已检查 | 不将报告日改为发布日 |
| 表外：[Google Cloud](https://cloud.google.com/blog/) | 04-10/11 Daily 的 GKE 组管理、April 9/10 JetStream 与 Gemma 效能 | 已检查 | 复用原条件，不把厂商栈差额归给单一机制 |
| 表外：[Intel Vision](https://www.intel.com/content/www/us/en/newsroom/resources/intel-vision-2024.html) | 04-10 Daily 的 Gaudi 3 发布与架构数据 | 已检查 | 厂商 projection 与 OEM 交付不同，不复验性能 |

## 3. 候选与判断

上述实际覆盖与定点筛选未见尚需处理的周级新增候选。日级已审家族不重复入表；零候选不用于否定外部保留项。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

### 权重、运行时和发布说的是不同事件

[04-11 Daily 的 Mixtral 记录](../../04/11/README.md#2-来源覆盖)已把社区固定镜像与 04-17 官发分开。本周复核两份 config，八个 expert/每 token 选二、56 层、48 Q heads / 8 KV heads 和声明 65,536 position 相同；两份配置若干字段相同，不证明完整权重、tokenizer、模型训练或服务结果等价。社区 artifact 证明文件可见，不把成熟 Top-K 在更大 checkpoint 上重列为新路由；官方 Instruct/API/许可与分析可在真实归属窗另核。[固定版本与处置](_sources/SCREENING.md#机构具名线索)。

### 可接受的输入、实际能执行和端到端验收应分开

[04-08 Daily](../../04/08/README.md#4-证据与知识整合)显示某个低比特文件可读不等于后端能对指定形状派发对应算子；[04-09 Daily](../../04/09/README.md#4-证据与知识整合)又区分请求中的逻辑 index 与已产出的稀疏 logits 行；[04-14 Daily](../../04/14/README.md#4-证据与知识整合)的 JSON Schema→grammar 修改则区分重复的解析表示与实际接受域，已整合 Ch44。三者说明同一个“兼容”标签不能替代 staging、执行或消费边界的定点验收。不重复已有 Ch44/Ch49 结论，不把语法接受当业务真值。

### 组级服务身份与硬件规格分证

[04-10 Daily](../../04/10/README.md#4-证据与知识整合)分别记录 GKE 按组管理多 host model server、RecurrentGemma 可取工件和 Gaudi 3 架构发布。[04-11 Daily](../../04/11/README.md#4-证据与知识整合)的 JetStream 则是 Gemma 7B、v5e-8、1024/1024 与组合栈的条件对照，不替代真实 grouping/recovery 验收，更不能与厂商 projection 拼成跨平台 SLO。本周不改 Books：独立复用原落点，不从跨日叙述制造额外知识结论。

## 5. 缺口与下一步

**本窗终态保留项：** 逐日官档缺口以对应 Daily §5 的机构/日期/恢复条件为准，尤其 Anthropic 04-11、04-13 与 Seed 实返人数/文档差额；只接受可归日的同期技术档或具名原件。NCCL 旧版八个具名对象正常取得响应均为 404，仍需 [B 原件恢复条件](../_sources/RELEASES_B.md#nccl-旧档与受阻)，Triton 旧 tag 需真实正式发布或同版原始可定日公告，均不以旧手册、PyPI 或 target commit 代替。混元及用户暂停的 OpenReview 身份（含等价入口）只有明确解禁才可定点重开，不计成功覆盖。 保留项不用于正面证据、Books 或无遗漏断言。

**窗外：** [Ai2 2404.08819v1](_sources/SCREENING.md#机构具名线索)的 arXiv 公告联合约束落北京时间 04-16；早期演讲与公开正文分开，不在本周评分，也不改 Daily。[Mixtral 8x22B 04-17 官发](https://mistral.ai/news/mixtral-8x22b/)与 [TensorRT-LLM 0.9 正式对象](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.9.0)均交原真实窗，不回填本表。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

逐份核 04-08～04-14 的原日窗、通过回执、实际 JAX/llama.cpp/OpenReview/TensorRT-LLM 触发及排除。A 七源九页正式对象在 W15 无命中；B 的正式对象、已核机构目录和 PyPI 各自有界。零新增只适用于实际筛完的范围。独立检查 Mixtral 固定社区树含真实 shard、官方 04-17 另属 W16，Ai2 周五截止后提交与 04-16 DataCite 查得注册，共同不支持 W15 论文全文；区分 JetStream、Intel 规格和已验 llama.cpp 语法机制，未实测推理、不重复 Books。复核 §5 的具体档案恢复边界，未访问暂停源。
