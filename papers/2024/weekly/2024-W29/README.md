# Weekly Research — 2024-W29

**规范：** V3
**窗口：** 2024-07-14 ～ 2024-07-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:17:54+08:00

## 1. 结论

07-21 周日汇编。七份已验 Daily 只读复用。独立准入确认三家族：SGLang 预留空闲槽索引、vLLM draft 状态追赶、FlashInfer 的状态合并与分页 KV 表示。FlashInfer 两个发行事件各自保留日期，不重计家族。两个 SGLang 后续包另核确版差额，不倒写成 GitHub Release。无 Books 写入。

## 2. 来源覆盖

从 [七日实际窗口/日报路径](../_sources/DAILY_REUSE.md#2024-w29)、[逐日触发回执](../_sources/DAILY_TRIGGERS.md)只读复用原 §2～6；不重扫原榜或暂停入口。每周源采用[机构实际止点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A 恢复账](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B 对应月份](../_sources/RELEASES_B.md#2024-07)及[首件包记录](../_sources/PYPI.md#2024-w29)；这些是不同的公开时钟，未把共享账户记为本周重拉。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：7 日已检查 | 已检查 | 限当七日原入口与已存回执 |
| SRC-ANTHROPIC | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：4 日已检查、3 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-GOOGLE-AI | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：6 日已检查、1 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-META-AI | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：1 日已检查、6 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-QWEN | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：7 日已检查 | 已检查 | 限当七日原入口与已存回执 |
| SRC-DEEPSEEK | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：4 日已检查、3 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-MOONSHOT | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：4 日已检查、3 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-TENCENT-HUNYUAN | 七日已暂停记录；未访问 | 受阻 | 仅用户明示恢复 |
| SRC-ZAI | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：0 日已检查、7 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-BYTEDANCE-SEED | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：0 日已检查、7 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-BAIDU-ERNIE | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：1 日已检查、6 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-XIAOMI-MIMO | 七日以 2025 起的公开 MiMo 线为界 | 不适用 | 仅限此注册研究线 |
| SRC-MINIMAX | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：0 日已检查、7 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-ARXIV | [七日账](../_sources/DAILY_REUSE.md#2024-w29)：7 日已检查 | 已检查 | 只复用已验原榜或公告，未用 Catchup、未重抓 |
| SRC-MISTRAL | 07-16 MathΣtral/Codestral Mamba 筛选；07-18 NeMo 已验 Daily | 已检查 | 只限实得历史官档 |
| SRC-AI2 | 2024 官方 Papers/Research 切片；MAGNET 只作前窗去重 | 已检查 | 年页收录日期不是首公开 |
| SRC-BLACK-FOREST-LABS | 08-01 官方启动及首个公开模型套件为后窗 | 不适用 | 限已注册公开发布线 |
| SRC-PHYSICAL-INTELLIGENCE | 官方 Research 读至 10-31 π₀ 末项 | 受阻 | 需此前同期官方原件，不按目录末尾推精确起点 |
| SRC-WORLD-LABS | Research/News 历史下界；最早技术研究卡 12-02 | 受阻 | 需同期机构技术原件；个人外链不当机构发布 |
| SRC-SSI | Updates 的 09-04 融资卡及前后可见边界 | 受阻 | 需同期带日期官方技术档；融资非技术 |
| SRC-REFLECTION-AI | Blog/Newsroom 已可见条目的历史下界 | 受阻 | 需 2024 同期官方档 |
| SRC-AMI-LABS | 正式公开启动 2026-03-10 | 不适用 | 限该公开项目 |
| SRC-THINKING-MACHINES | Connectionism 与 News 可见的 2025 下界 | 受阻 | 需同期资料或官方可定日的公开起点 |
| SRC-PRIME-INTELLECT | 07-11 OpenDiLoCo 前窗、10-11 后续夹界 | 已检查 | 限可见公开档；时间相邻不等其他条目不存在 |
| SRC-SAKANA-AI | 官方中英发布档的窗内切片去重 | 已检查 | 只从具名技术入口到原件，不扫描组织仓 |
| SRC-RECURSIVE | 官方研究线 2026 才公开走出 stealth | 不适用 | 限该研究线 |
| SRC-MIND-LAB | 机构公开介绍 2025-12-01 | 不适用 | 限该研究线 |
| SRC-SAND-AI | 官方目录止于 2025-04-21 三卡 | 受阻 | 需同期官方研究或可定公开的发行 |
| SRC-EVERMIND | 官方 Blog 现存下界 2025-11-18 | 受阻 | 缺 2024 自有同期目录/原件 |
| SRC-METR | 只筛官方普通评价切片及可见目录边界 | 已检查 | 风险任务不进入本稿；不声称无其它公开 |
| SRC-PYTORCH | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-MEGATRON-LM | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-DEEPSPEED | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-VERL | Release A 正式对象从 11-01 RC 起；本窗无新增正式对象 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-VLLM | 0.5.2 正式对象与首包同北京 07-16 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-SGLANG | 0.1.20 正式 07-14；0.1.21/22 仅确版包分发（07-16/20） | 已检查 | 确版 wheel 和 tag 已定点核对；不把缺同名 GitHub Release 当正文缺口 |
| SRC-TRITON-LANGUAGE | 3.0.0 包 07-20、确版树；同期正式 GitHub 对象未取得 | 受阻 | 旧裸 tag 的公开时钟仅凭同期正式原档；不从两个入口外推无其他发布 |
| SRC-FLASHINFER | 0.1.0、0.1.1 正式 Release 07-17、07-20 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-NCCL | Release B 的 NCCL 旧档具名查止 | 受阻 | 需精确版本与日期的厂商原件 |
| SRC-HF-TRANSFORMERS | 共享 Release B 的对应月份完整窗口未列该项目正式对象 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-KSERVE | 共享 Release B 的对应月份完整窗口未列该项目正式对象 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-RAY | 共享 Release B 的对应月份完整窗口未列该项目正式对象 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-MCP | 三条登记通道正式发布对象到 10 月前无本窗记录 | 不适用 | 限登记历史公开线，不外推任何早期实现 |
| SRC-OPENREVIEW | [07-18](../../07/18/README.md#2-来源覆盖)、[07-20](../../07/20/README.md#2-来源覆盖)原具名触发；受阻/已查分别沿日账 | 受阻 | 只按原论文审稿记录恢复；未触发日不打开 |
| SRC-STANFORD-CRFM | [07-20 实际触发](../../07/20/README.md#2-来源覆盖) | 已检查 | 仅复用具名 HELM 记录 |

## 3. 候选与判断

正式表只列已获独立准入的唯一家族；同家族的重要修订在 §4 分开记录。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.1.20](https://github.com/sgl-project/sglang/releases/tag/v0.1.20) | 2024-07-14 | 分批保留空闲 KV 槽索引；2+2+2=6；0.1.22 增重置时清除旧预留，同族不重分 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract)已有池容量与安全复用分责；只留确版配置与失败边界。 |
| [vLLM v0.5.2](https://github.com/vllm-project/vllm/releases/tag/v0.5.2) | 2024-07-16 | 辅助序列使 draft KV 接回已接受 bonus；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)已有候选、验证与提交分责；确版辅助 batch 仅报告。 |
| [FlashInfer v0.1.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.0) | 2024-07-17 | 按序列选择原地合并，07-20 的 v0.1.1 补同一家族的分离 KV 容器；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#共享页的状态身份与完整性)已分逻辑页、可读身份和物理容器；无 Books 改写。 |

## 4. 证据与知识整合

### [SGLang v0.1.20](https://github.com/sgl-project/sglang/releases/tag/v0.1.20)

确版 #614 不是预取 K/V 内容：先消费缓冲中的槽索引，缺口才扫描、预留并加引用。目标是 `max(实际差额, 512)`；真正新可用槽不足实际差额就返回 `None`。合入补丁的早期 256 不代替 v0.1.20，额外 dummy row 也不计作可分配真实 token。保留索引减少重复扫描的机会，但占用可复用槽位；未测净收益。[作者证据](_sources/EVIDENCE.md#sglang-空闲槽索引)。

[0.1.21/.22 同窗确版包](_sources/EVIDENCE.md#sglang-两个后续包)分开发布。0.1.21 改空闲表及容量记账，但 `clear()` 未清旧的 `prefetch_buffer`；[#627](https://github.com/sgl-project/sglang/pull/627.diff)在 0.1.22 先把预留置空，再恢复空闲表和计数，避免同一槽同时存在于两个可领取集合。它只修该状态重置，不证明所有并行领取、重启或故障路径正确，也不重复评分。

### [vLLM v0.5.2](https://github.com/vllm-project/vllm/releases/tag/v0.5.2)

v0.5.2 先对上一轮有 bonus 的组加入删去末 bonus 的辅助组，然后正常跑 expanded batch，并按原组索引过滤对外的辅助结果。目的在于补 draft 状态，既不替代 target 验证，也不多提交 token；TP1 与另一条 worker 循环不同，不从多做内部分支推出净速度。[#5765 与确版](_sources/EVIDENCE.md#vllm-的-draft-状态追赶)。

### [FlashInfer v0.1.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.0)

07-17 的原地合并在指定序列 mask 为零时保留旧状态，mask 是合并资格而非通用 token attention mask。[v0.1.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.1) 的 07-20 发行另支持联合 5D 或成对 4D 张量，同页表且同设备检查，不证明跨设备存放、零复制或带宽收益。只收两项局部合同，不把本版全部采样 kernel 另立候选。[两个确版事件](_sources/EVIDENCE.md#flashinfer-两次确版事件)。

**范围与去重：** [07-19 Daily 的 NeMo](../../07/19/README.md#mistral-nemo)已处理 Tekken；MathΣtral 的现有投票方法与 Codestral Mamba 的模型与服务交付不等本窗新算法。 [作者首批依据](_sources/FIRST_PASS.md)和[实审及反侧记录](_sources/EVIDENCE.md)保留原件与待校准边界。未运行历史测试、未写 Books。

## 5. 缺口与下一步

**本窗可执行事项：** 三家族和本窗重要修订已处理，详见 §6。

**本窗终态保留项：** Triton 3.0.0 包钟已证，同期正式 Release 对象/可定公开时钟仍缺；无这类原件不把 tag 当时钟。NCCL 按精确版本、日期与厂商原档恢复。其余日级缺档按七日 §5 只定点重开。 这些限制不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 07-15～07-21 七份日报、OpenReview 与 Stanford CRFM 实际触发、A/B/PyPI 当窗时钟。独立实读 SGLang 空闲索引 512 目标与不足返回，以及两枚官方轮件校验后核 0.1.21 仍保旧预留、.22 #627 清列表再重置；vLLM bonus 辅助序列与过滤和 FlashInfer merge mask、联合/分离 KV 同设备检查。抽查 NeMo 的已验 Tekken、Mamba 既有架构新交付、Triton 分发不等正式时钟。现有 Ch47/48/54 覆盖，不改 Books；未运行历史实现。V3 一致性校验通过。
