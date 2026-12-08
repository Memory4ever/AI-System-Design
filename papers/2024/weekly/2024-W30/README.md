# Weekly Research — 2024-W30

**规范：** V3
**窗口：** 2024-07-21 ～ 2024-07-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:39:49+08:00

## 1. 结论

07-28 汇编，七份 Daily 复用已验窗口及实际触发。两个周源清单共十个正式发行对象，归五个已审候选家族。PyTorch 的启动 Store 与监听 FD 边界已整合 Ch36 并通过独立 POST。vLLM 的本机 worker/模型配置、SGLang 的逐行采样回退、Transformers 的位置写入、Ray 的配置迁移只作确版实例。包的分发时钟、维护补版和模型注册不另算机制。待整周独立签署。

## 2. 来源覆盖

[七份 Daily 实际回执](./_sources/EVIDENCE.md#日级定点及作者交接)与 [公共切片](../_sources/DAILY_REUSE.md#2024-w30)核对，不重抓或移日。正式发行分别取恢复后的 A 和 B；包分发为第三种时钟，不替发行或精确实现。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7 日官方可见切片 | 已检查 | 不外推历史网页全域 |
| SRC-ANTHROPIC | 检查 3，另 4 日保留 | 受阻 | 同期带日期技术档 |
| SRC-GOOGLE-AI | 7 日按前日窗复用已验结果 | 已检查 | 不恢复已暂停的具名论坛对象 |
| SRC-META-AI | 检查 6；X-CLR 的目录和正文日期分开 | 受阻 | 精确同期公开稿；Llama 3.1 沿原 07-23 |
| SRC-QWEN | 7 日官方 feed 及定点版本 | 已检查 | 限可核范围 |
| SRC-DEEPSEEK | 6 日检查，1 日历史边界不闭 | 受阻 | 当日具名原件、历史日期目录 |
| SRC-MOONSHOT | 5 日检查，2 日旧目录保留 | 受阻 | 缺早期研究或开发者一手档 |
| SRC-TENCENT-HUNYUAN | 6 日受阻、1 日日报列不适用；周级不访问 | 受阻 | 仅接受用户恢复授权 |
| SRC-ZAI | 7 日现有入口与具名记录 | 受阻 | 同期历史技术目录或带日原稿 |
| SRC-BYTEDANCE-SEED | 7 日有查询边界，缺实体 | 受阻 | 带日期的同期实体或官稿 |
| SRC-BAIDU-ERNIE | 7 日具名及现代入口有界 | 受阻 | 同期技术列表，不以产品表替代 |
| SRC-XIAOMI-MIMO | 七份日报皆按该项目公开线起点 | 不适用 | 限注册 MiMo |
| SRC-MINIMAX | 7 日实际来源、月级或现代切片 | 受阻 | 当日可确定的同期技术原件 |
| SRC-ARXIV | 7 日官榜和原候选、旧版定点回执 | 已检查 | 不用 Catchup，不泛化整站 |
| SRC-MISTRAL | [机构切片](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)与 Large 2 07-24 原稿；Nemo/MathΣtral 此窗之前 | 已检查 | 123B/128K 工件与授权可证，未隔离新的训练或执行机制 |
| SRC-AI2 | Papers 具名过滤及 Research 历史分段 | 已检查 | 不以收录年份判断首公开 |
| SRC-BLACK-FOREST-LABS | 08-01 公开启动和首个公开技术套件 | 不适用 | 只限注册公开线 |
| SRC-PHYSICAL-INTELLIGENCE | 官研最旧可见 10-31 π₀ | 受阻 | 同期一方原件或可定日起点 |
| SRC-WORLD-LABS | 可见 News 的 09-20 与 Research 的 12-02 | 受阻 | 缺同期研究档，不以成员外部作品替代 |
| SRC-SSI | 可见 09-04 官方更新及静态使命页 | 受阻 | 同期技术原件 |
| SRC-REFLECTION-AI | 官档最早可见卡片为 2025-08-09 | 受阻 | 目标窗同期原件，不倒推不存在 |
| SRC-AMI-LABS | 2026-03-10 明示公开启动 | 不适用 | 不查成员前身 |
| SRC-THINKING-MACHINES | 官研/新闻边界在 2025 | 受阻 | 同期研究档或可定日实际公开起点 |
| SRC-PRIME-INTELLECT | 官档 07-11 至下一可见技术条目 10-11 | 已检查 | 只按已取得条目，不重列 OpenDiLoCo |
| SRC-SAKANA-AI | 官方长页实际历史切片及英日去重 | 已检查 | 暂缓的科学应用不读正文 |
| SRC-RECURSIVE | 2026 原始公开启动与首技术线 | 不适用 | 限所列机构线 |
| SRC-MIND-LAB | 2025-12-01 官版公开研究介绍 | 不适用 | 不推母机构前史 |
| SRC-SAND-AI | 2025-04-21 研究三项与具名官方仓 | 受阻 | 缺同期带日原件 |
| SRC-EVERMIND | 可见博客最早 2025-11-18 | 受阻 | 缺当期自有研究/发布 |
| SRC-METR | 复用共享 Research 一般评价范围 | 已检查 | 仅一般评测，风险条目不取实施 |
| SRC-PYTORCH | [A p1 末页](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)：v2.4.0（07-25） | 已检查 | 同版 PyPI 与官博早到 07-24；分别标时钟 |
| SRC-MEGATRON-LM | A p1 末页，core_v0.7.0→core_r0.8.0 夹界 | 已检查 | 正式 Release 范围，不扫 Git 主线 |
| SRC-DEEPSPEED | A p1–2；v0.14.4（06-22）到 v0.14.5（08-16） | 已检查 | 不把窗外公式或包复用成新对象 |
| SRC-VERL | A p1 末页，11-01 v0.1rc 最早可见 | 已检查 | 限公共 Release 清单 |
| SRC-VLLM | A p1–2：v0.5.3 到 post1 两个确版对象 | 已检查 | 同一周发布家族，分别核受影响路径 |
| SRC-SGLANG | A p1：0.2.0 与 0.2.5，另查本窗九个 wheel | 已检查 | 同机制可在较早分发中已存在；不补造失落 GitHub 对象 |
| SRC-TRITON-LANGUAGE | A 无当年正式对象；已知裸 tag 与包时间分开 | 受阻 | 需同版可归窗的公开时钟 |
| SRC-FLASHINFER | [共享 B](../_sources/RELEASES_B.md#2024-07) p1–4，0.0.9 07-12 窗前 | 已检查 | SGLang 消费已可用 API 不另算 FlashInfer 发布 |
| SRC-NCCL | B 正常恢复后八个精确旧对象均 404；技术档另存 | 受阻 | 仅同版厂商同期公开时钟可重开 |
| SRC-HF-TRANSFORMERS | B p1–3；4.43.0/1/2/3，四对象一族 | 已检查 | 不以维护版日期重置原机制 |
| SRC-KSERVE | B p1 末页，正式对象本窗无命中 | 已检查 | 不把 RC/镜像或外窗日期倒填 |
| SRC-RAY | B p1/2，07-26 2.33.0，前一版为比较基线 | 已检查 | 字段生命周期不代伸缩行为 |
| SRC-MCP | 官方所查协议/SDK 公开线至少到 10 月才有对象 | 不适用 | 不推此前其他工具协议 |
| SRC-OPENREVIEW | 报告日 07-23～28：5 受阻、1 已检查 | 受阻 | 只继承具名日期/正文缺口，停查对象不恢复 |
| SRC-STANFORD-CRFM | 报告日 07-26，AIR-Bench 官方版本页 | 已检查 | 不扫其他轮次或执行样本 |
| SRC-USENIX | 报告日 07-27，ServerlessLLM 同稿出版原件 | 已检查 | 不重计或扫描整届 |
| SRC-LLAMA-CPP | 报告日 07-28，b3472 与 #8676 确版 | 已检查 | 本是另一个 RoPE 消费者，不重复收录 |
| 补检：[PyPI](https://pypi.org/) | [本窗 17 项分发](../_sources/PYPI.md#2024-w30) | 已检查 | 分发记录不代正式对象 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.5.3](https://github.com/vllm-project/vllm/releases/tag/v0.5.3) | 2024-07-23 | 单机 PP 分组、同族 post1 公版 RoPE 消费；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md) 的设备/拓扑与 `INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) 的驻留分责；仅保确版实例 |
| [PyTorch v2.4.0](https://github.com/pytorch/pytorch/releases/tag/v2.4.0) | 2024-07-25 | 缺省 libuv TCPStore 及原型 FSDP2 每参数分片；3+2+2=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理) 的建组协同与监听 FD；独立 POST 通过。FSDP2 保原型，沿 `TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md) 既有覆盖 |
| [SGLang v0.2.0](https://github.com/sgl-project/sglang/releases/tag/v0.2.0) | 2024-07-25 | 调用 FlashInfer 后按行回退，早于同日正式对象的 0.1.24 分发已可证；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#random-seed-与确定性边界) 的 RNG 与逐行失败责任；仅保确版实例 |
| [Transformers v4.43.0](https://github.com/huggingface/transformers/releases/tag/v4.43.0) | 2024-07-23 | Static/Sliding Window cache 定位写入及 backend 反侧；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的 cache slot 与位置身份；仅保确版回退与设备反例 |
| [Ray 2.33.0](https://github.com/ray-project/ray/releases/tag/ray-2.33.0) | 2024-07-26 | 移除两类旧配置别名，准入上限与伸缩目标独立；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 的准入和伸缩分责；仅保版本迁移实例 |

## 4. 证据与知识整合

### [vLLM v0.5.3](https://github.com/vllm-project/vllm/releases/tag/v0.5.3)

[#6130](https://github.com/vllm-project/vllm/pull/6130.diff)让同机多进程 executor 按完整 world 创建 worker，再按 TP 组选择 PP 各阶段 driver；仍受本机可见卡数约束，不是跨机 MP。post1 [#6693](https://github.com/vllm-project/vllm/pull/6693.diff)去掉按 131072 注入旧 scaling 的推断，正式配置的 `llama3` 既决定旋转分派，也避免把已声明长度再乘通用缩放。只证本版兼容，不推任意 128K 延迟或所有模型等价。CPU offload 是 host 权重驻留和 forward 临时上载，不是 CPU 算层、KV offload 或硬内存限额。

### [PyTorch v2.4.0](https://github.com/pytorch/pytorch/releases/tag/v2.4.0)

确版在 `tcp://` / `env://` rendezvous 中按 URL `use_libuv`、环境变量 `USE_LIBUV`、默认启用的顺序取值；复用 agent store 的 worker 不据此重启服务端。直接用 `master_listen_fd` 构造 `TCPStore` 是另一条入口：libuv 会拒绝该 FD，应显式选 `use_libuv=False` 回到旧后端，不会自动回退。这是建组协同，不是 NCCL 的数据路径；不能用初始化收益代替训练 step 性能。FSDP2 则把 dim-0 参数分片的 DTensor 身份与模块通信组分开，仍需在对应组 unshard/归约；原型不等全配置都已迁移。高阶 custom-op 有 mutation、fake 和 autograd 各自的注册边界，不保证任意后端或梯度正确性。

**Books 写后回执。** 主协调实读确版 [rendezvous 取值](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/distributed/rendezvous.py#L62-L65)、[agent 分支](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/distributed/rendezvous.py#L179-L187)、[libuv 拒绝 FD](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/TCPStore.cpp#L285-L305)、[Python 参数](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/init.cpp#L1434-L1446)及[旧后端接管 FD](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/TCPStoreBackend.cpp#L605-L611)后批准 PRE。作者只在 [Ch36「拓扑映射」](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)补一个自然段和一条末注，实盘回读新增、两侧完整原段与末注。主协调独立回读同一范围并确认 W14 同章原文仍在，POST 通过。未运行历史版本。详见[作者交接回执](./_sources/EVIDENCE.md#ch36-落盘与独立写后)。

### [SGLang v0.2.0](https://github.com/sgl-project/sglang/releases/tag/v0.2.0)

[#678](https://github.com/sgl-project/sglang/pull/678.diff)不再依据返回 token 是否越界决定整批改为 argmax：已通过的行保留抽样，失败行 NaN→0 再走 argmax。早于正式发布的同窗 0.1.24 有相同精确实现，窗前 0.1.22 则仍用旧路径。0.2.5 的发布自动化不重新引入该机制；0.2.1 后相邻 wheels 在本包 Python 路径只变版本。不能从逐行回退承诺跨请求重放或失败行分布不变。

### [Transformers v4.43.0](https://github.com/huggingface/transformers/releases/tag/v4.43.0)

[#31857](https://github.com/huggingface/transformers/pull/31857.diff)把位置写入换为缓存序列轴上的 `index_copy_`，未实现时保原 indexed assignment；sliding 分支仍有重排/写回。确版两处 `.to()` 未接收返回值，不从注释断言现已解决跨设备位置张量。4.43.2 的 ZeRO-3 embedding resize gather、4.43.3 的 Whisper/BigBird 修补是该发布族的不同受影响入口，不补写成 cache 新能力。

### [Ray 2.33.0](https://github.com/ray-project/ray/releases/tag/ray-2.33.0)

[#46392](https://github.com/ray-project/ray/pull/46392.diff)和 [#46427](https://github.com/ray-project/ray/pull/46427.diff)移除两类旧名兼容：`target_ongoing_requests` 是伸缩目标，`max_ongoing_requests` 是每副本同时在途上限，替换关系不可交叉。上一版和本版常量都是 2 和 5。这是配置迁移，不是 W18 的历史指标回收，也不推所有旧入口同一报错或伸缩响应有变。

### 跨日复用

Llama 3.1 的首发模型与受测部署条件沿[07-24 日报](../../07/24/README.md#4-证据与知识整合)，llama.cpp 的 [b3472](../../07/28/README.md#4-证据与知识整合)是 GGUF 转换和运行时消费的另一个已验对象，不拿这些事实给 vLLM 加族或背书。Large 2 仅有确定工件与许可和榜单，未取到隔离的新机制；USENIX、OpenReview 与 Stanford 各继承具名来源，不重复计同稿。

## 5. 缺口与下一步

**本窗可执行事项：** 五家族及 Ch36 已处理，整周独立复核见 §6。

**本窗终态保留项：** 日级具名论坛与档案只按其原 §5 所列身份、时钟和原件定点重开；暂停的混元/指定论坛和替代渠道不访问。Triton/NCCL 只收本版同期一手公开时钟；机构历史页缺失只由可定日的原始材料恢复。不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者、非写入者）
结论：通过

核 07-22～07-28 七份日报窗与 OpenReview、Stanford CRFM、USENIX、llama.cpp 实际触发；A/B 和 PyPI 具名时钟各自核对，不改变旧归属。实读 vLLM #6130/#6693 的同机 PP 和公版 RoPE、SGL #678，独立重取 0.1.22、0.1.24、0.2.0、0.2.5 官方 wheel 核 SHA 及逐行回退首次可见分支；核 HF #31857 的位置写入与 `.to()` 反侧、Ray #46392/#46427 的实际迁移边界。读 PyTorch 2.4.0 的 rendezvous、agent 与构造器原件；独立回读 Ch36 新段、完整相邻正文和末注，旧监听 FD 资格不等拓扑或 NCCL 数据面。抽检 llama.cpp 已审 Llama 3.1 RoPE/权重处置、Large 2 与当期论坛归属，未扩被限制入口。V3 校验通过，未执行历史制品。
