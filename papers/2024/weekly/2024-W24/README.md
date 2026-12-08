# Weekly Research — 2024-W24

**规范：** V3
**窗口：** 2024-06-09 ～ 2024-06-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:27:07+08:00

## 1. 结论

06-16（周日）汇编。七份 Daily 已独立验收，本周复用，不迁日期。A 清单本窗有三个正式 Release 对象，两个家族均经非作者独立准入。vLLM 的执行器缺省及 post1 输出交付只留报告；DeepSpeed 的 ZeRO-3 取参拼装和补齐反例已按独立 PRE 写入 Ch41，ZeRO-0 梯度修正只留报告。Ch41 非作者 POST 与整周终验均通过；不以发布摘要、包钟或晚版修复替本版背书。

## 2. 来源覆盖

七份[日报、具名处置和独立签收](./_sources/EVIDENCE.md#日级复用)与[公共窗口](../_sources/DAILY_REUSE.md#2024-w24)逐份匹配。七份 §2 均只有 14 个日频源；[触发索引](../_sources/DAILY_TRIGGERS.md)无本周登记，不启动按需全站扫描。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 2 日已有切片，5 日历史范围不闭 | 受阻 | 当期 Research／News 或具名官稿 |
| SRC-ANTHROPIC | 7 日有近档/具名原件 | 受阻 | 当期目录；视频时钟不代同期正文 |
| SRC-GOOGLE-AI | 7 日具名材料与现代目录边界 | 受阻 | 同期日期层，Smart Paste 沿日级停点 |
| SRC-META-AI | 7 日 FAIR 旧档及具名工程稿 | 受阻 | 同期研究目录，不以精选代全量 |
| SRC-QWEN | 7 日实际官方切片和具名记录 | 已检查 | 只闭所列博客和项目范围 |
| SRC-DEEPSEEK | 3 日已查、4 日档案保留 | 受阻 | 可定日的当期研究或项目原件 |
| SRC-MOONSHOT | 7 日可见页和具名档 | 受阻 | 同期作者稿或开发者目录 |
| SRC-TENCENT-HUNYUAN | 维持七份日报的用户暂停 | 受阻 | 仅用户授权后定点重开 |
| SRC-ZAI | 7 日精确提交/PR 等日期判定 | 受阻 | 缺历史 Research 日级切片 |
| SRC-BYTEDANCE-SEED | 7 日年度 API 实体、页尾和个案 | 受阻 | 补同期缺实体或可定日官稿 |
| SRC-BAIDU-ERNIE | 7 日同期具名项与当前入口限界 | 受阻 | 缺每日技术目录，不以产品表补 |
| SRC-XIAOMI-MIMO | 7 日沿该项目公开线起点 | 不适用 | 限 MiMo，不推公司前史 |
| SRC-MINIMAX | 7 日可见近档及具名记录 | 受阻 | 需要同期有日期的原始入口 |
| SRC-ARXIV | 7 日复用历史官榜、原类窗口和周末相邻榜 | 已检查 | 不用 Catchup 或按榜位宣称无遗漏 |
| SRC-MISTRAL | [共享目录](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)与具名 06-05 fine-tuning | 已检查 | 06-05 窗外；限 News、Release Notes 与实际工件 |
| SRC-AI2 | Papers 的具名 OLMES 加 Research 历史切片 | 已检查 | 年索引及提交日不代正式公告 |
| SRC-BLACK-FOREST-LABS | 08-01 公开启动与首套公开模型 | 不适用 | 限所列公开线 |
| SRC-PHYSICAL-INTELLIGENCE | Research 末项为 10-31 π₀ | 受阻 | 同期技术稿或可定日公开起点 |
| SRC-WORLD-LABS | Research 最早 12-02，News 可见 09-20 外链 | 受阻 | 缺当期目录，不接个人演讲作机构发布 |
| SRC-SSI | 官网使命静态页、Updates 可见 09-04 融资 | 受阻 | 缺当期正式研究档 |
| SRC-REFLECTION-AI | 官方卡片最早可见 2025-08-09 | 受阻 | 需同期官方技术原件 |
| SRC-AMI-LABS | 2026-03-10 明示 Official launch | 不适用 | 不代查成员前身 |
| SRC-THINKING-MACHINES | Connectionism 与 News 可见边界均在 2025 | 受阻 | 当期材料或可定日公开入口 |
| SRC-PRIME-INTELLECT | 官方 Blog 04-23→07-01 夹本窗 | 已检查 | 限公开切片，不重列训练路线 |
| SRC-SAKANA-AI | 英日去重的历史目录及 06-13 DiscoPOP | 已检查 | 同日报精确 v1，不另计公开家族 |
| SRC-RECURSIVE | 2026 官方启动与首技术线 | 不适用 | 限所查公开线 |
| SRC-MIND-LAB | 2025-12-01 明示研究公开介绍 | 不适用 | 不裁定母机构前史 |
| SRC-SAND-AI | 2025-04-21 三卡及两个具名官方仓 | 受阻 | 缺同期研究稿或可定日发布 |
| SRC-EVERMIND | 公开 Blogs 最早定位到 2025-11-18 | 受阻 | 待同期具名原件或技术档 |
| SRC-METR | Research 2024-02-29→11-22 一般评价切片 | 已检查 | 不读风险实施，不外推全机构覆盖 |
| SRC-PYTORCH | [A 恢复](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) p1 末页；06-06 v2.3.1 在窗前 | 已检查 | 限正式 Release 对象 |
| SRC-MEGATRON-LM | A p1 末页；06-06 core_v0.7.0 在窗前 | 已检查 | 不推其它 tag、提交或分发 |
| SRC-DEEPSPEED | A p1–2；06-13 v0.14.3，复核 #5420/#5516/#5555 | 已检查 | 取参路径与梯度 fallback 分开 |
| SRC-VERL | A p1 末页，最早正式对象为 11-01 v0.1rc | 已检查 | 只闭登记 Release 列表 |
| SRC-VLLM | A p1–2；06-12 v0.5.0、06-14 post1，按同一发布家族 | 已检查 | 不把 post1 修正回填到 v0.5.0 |
| SRC-SGLANG | A p1 末页；v0.1.17（06-08）到 v0.1.18（07-04） | 已检查 | 包或普通 tag 不替官方时间 |
| SRC-TRITON-LANGUAGE | A p1 末页无 2024 正式对象 | 受阻 | 按具名同版同期发布原件重开裸 tag 边界 |
| SRC-FLASHINFER | [B 6 月切片](../_sources/RELEASES_B.md#2024-06)；v0.0.5（06-20）窗后 | 已检查 | 限登记发布对象 |
| SRC-NCCL | B 正常恢复后八个具名旧正式对象 404；厂商旧技术档与版本时钟分开 | 受阻 | 只接受同版同期公开时钟；不倒填 06-19 分发 |
| SRC-HF-TRANSFORMERS | B p1–3，6 月首项 v4.42.0（06-27）窗后 | 已检查 | 仅 GitHub Release 列表 |
| SRC-KSERVE | B p1；v0.13.0（06-05）窗前，本窗无对象 | 已检查 | RC、stable 和容器日期不可合并 |
| SRC-RAY | B p1/2；2.24.0（06-07）→2.30.0（06-21） | 已检查 | 正式对象，不扫 PR 总表 |
| SRC-MCP | B 规范与两个 SDK 最早可见对象在 10 月 | 不适用 | 限注册协议和 SDK 公开线 |
| 补检：[PyPI](https://pypi.org/) | [本窗三个版本](../_sources/PYPI.md#2024-w24)均与官方名单同家族、同北京日 | 已检查 | 分发不代正式时钟、源码或完整覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.5.0](https://github.com/vllm-project/vllm/releases/tag/v0.5.0) | 2024-06-12 | 改变缺省分布式执行器选择；06-14 同族 post1 修正 FlashAttention 输出交付；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md#从机制演进到系统设计) 的运行器归属与实际执行验收；历史默认和回退只留报告 |
| [DeepSpeed v0.14.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.3) | 2024-06-13 | ZeRO-3 可选 all-reduce 取参及补齐反侧；ZeRO-0 Ulysses 梯度 fallback 的分母变化；3+2+2=7 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41 取参段](../../../../books/part-04-training-system/41-deepspeed.md#stage-3-parameter-lifecycle)已完成独立 PRE、写入、作者自读，非作者 POST 通过；#5555 仅报告 |

## 4. 证据与知识整合

### [vLLM v0.5.0](https://github.com/vllm-project/vllm/releases/tag/v0.5.0)

旧 v0.4.3 在未指定 backend 且 `world_size>1` 时，Ray 能导入就优先 Ray；[#5230 确版](https://github.com/vllm-project/vllm/blob/v0.5.0/vllm/config.py#L595-L626)改为设备数满足且没有 Ray placement group 时缺省多进程。设备不足时选 Ray，无 Ray 则报错；已指定的后端不经过这段推断。改变的是执行器选择，不是删除 Ray 或更换模型 collective，也不证明实际设备可用。

同族 [post1](https://github.com/vllm-project/vllm/releases/tag/v0.5.0.post1) 的 [#5478](https://github.com/vllm-project/vllm/pull/5478.diff)回退直接传入目标输出切片：普通与 prefix prefill 改为消费函数返回值，普通 prefill 有形状断言；decode 也恢复对返回张量的赋值。这不是新 attention 或前缀复用。同版只禁用 FP8 linear 的一条 CUTLASS 分支并保留后备路径，不能用 0.5.0 的预览数字给 post1 背书。[确版原件与代表排除](./_sources/EVIDENCE.md#vllm)。

### [DeepSpeed v0.14.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.3)

[#5420](https://github.com/deepspeedai/DeepSpeed/pull/5420.diff)的取参分支默认关闭，只在合并多个参数、非量化且无次级分片时进入。各 rank 把本地分片写进零初始化的全尺寸缓冲，以 SUM 合成消费视图，句柄完成后才置可用。确版按逻辑长度推进下个参数起点，却复制对齐后的分片；总缓冲够大不保证相邻参数区间正确。后出的 [#8158](https://github.com/deepspeedai/DeepSpeed/pull/8158)只作反证，不给本版补正确性。保留原 all-gather，把通信量、缓冲和对齐分别评估。

[#5555](https://github.com/deepspeedai/DeepSpeed/pull/5555.diff)修 ZeRO-0 的非专家梯度 fallback：非 PP 入口用 sequence-data group size / SP size 作为分母，上层将其交给 dense/sparse bucket，稀疏 helper 不再自行除以 SP。旧 dense 取未校正的组大小，旧 sparse 已在 helper 侧做 SP 缩放。PP 入口仍按对应 DP 组大小；不泛化专家域、ZeRO-3 或收敛。[确版、反侧和旁支](./_sources/EVIDENCE.md#deepspeed)。

### 跨日复用

- [06-13 日报的 FLUX](../../06/13/README.md#4-证据与知识整合)复用 Ch37 的分块通信与消费资格。它不能替 ZeRO-3 核对分片偏移或参数就绪，也不拼两家的性能数字。
- Sakana [DiscoPOP](https://sakana.ai/llm-squared/) 和 Ai2 OLMES 复用 [06-14 日报](../../06/14/README.md#4-证据与知识整合)的确版证据：一项固定搜索与留出人口，一项固定模型评测口径。机构网页或收录不生成第二个技术家族，不改北京 06-13 原分配。

## 5. 缺口与下一步

**本窗终态保留项：** 继承[七份 Daily §5](./_sources/EVIDENCE.md#日级复用)的实际恢复点；收到同身份同期原件或明确恢复授权时仅定点重开。Triton 不拿 tag 的目标提交时钟代正式公开；NCCL 依[同版同期公开时钟](../_sources/RELEASES_B.md#nccl-旧档与受阻)重开，不以当前 404 反推历史。机构缺档需一手同期档；暂停入口不访问。以上不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周和 Ch41 该段作者）

结论：通过

核对 06-10～06-16 七份 Daily、窗口原处置及没有登记的额外按需触发；工程 A 三对象归两家族，vLLM post1 与 0.5.0 不拆评分。独立实核 executor 缺省配置及已显式选项反侧、FlashAttention 结果张量回退、DeepSpeed #5420 的窄区间与异步可用条件、#5555 PP/非 PP 及 dense/sparse 的分母边界。实际 POST 重读 Ch41 13 元素例、旧版第 14 槽对下一参数的侵入、SUM 拼装的非数学平均、等待与保 gather 回退、两侧相邻段和书末注；没有用晚版修复倒推旧版正确。与原 Daily 的 DiscoPOP/OLMES/FLUX 去重，Ch50 仅保现有运行器职责，未做历史运行测试。
