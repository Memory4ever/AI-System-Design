# 2026-09-10 Daily — 09-09 增量查漏

北京时间 2026-11-21T22:01:59+08:00 保存首轮正文。只补北京 09-09 自然日，原 09-09 09:00 至
09-10 09:00 滚动窗和 16 个原候选保持。[原报告快照](./baseline-before-supplement-20261121.md)只作保护
（仅规范字段去掉一处 Markdown 硬换行空格，使校验器能识别 V3；候选和有效证据不动），
不是把原报告的已验结论套给补查。[发现记录](./DISCOVERY_20261121.md)保存 12 个分类原入口及分组停止点。

## 来源、日期与去重

- SRC-ARXIV：北京 09-09 的官方批次见 [CL](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-09)、
  [AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-09)、
  [LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-09)、
  [DC](https://arxiv.org/catchup?subject=cs.DC&date=2026-09-09)、
  [AR](https://arxiv.org/catchup?subject=cs.AR&date=2026-09-09)、
  [RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-09-09)和
  [CV](https://arxiv.org/catchup?subject=cs.CV&date=2026-09-09)等；作者回看了这些目标材料实在当批的 ID，
  并按精确 v1 而非当前版本读取必要证据段。公告用 [官方日程](https://info.arxiv.org/help/availability.html#announcement-schedule)
  和实际 Catchup 日批确定日期，不把 submission date 当首公开；另有
  [DFlow 的 DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2609.06498) UTC 09-09T04:48:04
  作同日旁证。标题与摘要只针对 LLM block/verify、预训练并行/通信、端侧执行与缓存、OPD、闭环与多模态状态、
  Agent harness 的窄线索，不按分类身份全扫全文；不把 New/Cross/Replacement 三个宽列表计成独立论文。
- 精确身份：CL 的 `06498`；AI 的 `05461/05736/07299`；LG 的 `08337/08341`；DC 的
  `06086/06551/06940`；AR 的 `05764`；RO 的 `07126`；CV 的 `08230`。其中 `08337` 也见 CL，
  `06551` 也见 LG/AR，`05461` 也见 LG/RO；均只算一次。v2 与 v1 身份核对不等实质修订审阅，
  不以较新版本覆盖本日证据。已有候选及邻日报只定点查这些 ID；无同 ID。DFlow 与既有 draft co-training 的
  主张不同：前者是同模型的拒绝隐状态下一轮如何使用，后者是 RL policy 演化时的跨 PP/CP draft feature 路径。
  Poseidon 与旧 parallelism strategy chaining 分别回答一次异构拓扑的 layout 搜索和训练过程中何时换布局。
- SRC-OPENAI：[RSS](https://openai.com/news/rss.xml)实查当日北京时间政策文章 21:00、[Astra Work](https://openai.com/index/gpt-6-astra-next-generation-work/)
  19:00、量子实验 01:00；董事变更 UTC 09-09 17:00 已是北京时间 09-10，不属补窗。
  政策/量子不进入当前技术范围；Astra Work 明确模型已于前一周介绍，本次是产品与既有模型包装。企业默认关闭、
  管理员应用/站点限制和审批/自动审阅为公开产品边界，不是全新模型训练/推理机制，也没有公开足以归因的对照
  证明新插件或安全配置具有通用净收益。system card 的实质性说明单独保留日期缺口，不用 RSS 日期代替。
- SRC-GOOGLE-AI：[DeepMind RSS](https://deepmind.google/blog/rss.xml)和[Google Research RSS](https://research.google/blog/rss/)
  各检查最近 100 项中的当日日字段；当日无命中。RSS 不是整站档案，原月级卡片的限制仍在。
- SRC-QWEN：[v0.23.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1)的 GitHub release 原始
  UTC `2026-09-08T15:56:16Z`，北京 09-08 23:56:16 在窗外；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)
  的同版 09-09 00:17:55 是晚到的包制品，不能搬运原 release 的重要兼容变更；`0.23.2-preview.0` 02:20:26
  没有独立本窗机制。正式 [v0.23.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.2)的公开
  GitHub release UTC `2026-09-09T10:51:34Z`（北京 18:51:34），npm 19:08:10；一项发布家族。
  具名 [#11196](https://github.com/QwenLM/qwen-code/pull/11196)的范围、测试计划及 migration notes
  是 failure settlement 的直接依据，归属是该功能进入正式版的日期，不声称 PR 首次可见就是发布。作者称
  macOS 的测试通过，Windows/Linux 不同等验证；本轮未安装或复跑。普通界面调整、依赖升级及试验制品名称不入选。
- SRC-MOONSHOT：[npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)的 `0.42.0` 北京 14:24:39。
  [发布说明 0.42.0](https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/release-notes/changelog.md#0420-2026-09-09)
  中 Remote Control、secondary-model pool、minidb 派生索引与全局搜索 worker 是由试验项转常开，
  不能冒充 state owner 已变更；侧 agent 限读是局部能力集合变化。它们不新增运行时唯一状态权威的证据；
  原 #3662/#3678/#3691 事件保留，npm 制品不算第二个状态迁移家族。默认开关与插件启用不能推知无限权限。
- SRC-ANTHROPIC：只定点查 [Research](https://www.anthropic.com/research) 中本报已收的 09-09 合规性评估；
  财经情景/公众预期是范围外，10 月报告引用较早材料不制造第二次发布。补查不展开原安全文章的事件实施细节。
- SRC-META-AI、SRC-XIAOMI-MIMO：原滚动窗的目录空壳与 Blog 无日级日期保留为外部限制。
  SRC-TENCENT-HUNYUAN 动态 Research 已有停止，不重新访问、不走替代路径；原有效 UniRL 证据保留。
  SRC-DEEPSEEK、SRC-ZAI、SRC-BYTEDANCE-SEED、SRC-BAIDU-ERNIE、SRC-MINIMAX 的同窗重叠公开机构
  检查复用原日报；新增自然日前段补检没有获得新具名技术材料，检索没有可验证的完整历史列表，不据此作零项断言。
  没有触发新按需入口；未检查周频来源。

## 代表性排除与保留

- [Unified AI Gateway，2609.06940v1](https://arxiv.org/html/2609.06940v1)：初看是路由与缓存共同优化，
  原文 §III–V 却以既有 KV 压缩、共享、映射、搬运路径和工作负载参数作分析性模拟；未证明新一致性协议或
  联合控制的独立因果增量，没有直接可采的执行结果。不能照录模拟速度为持久设计收益。
- [MetaKV，2609.07966v1](https://arxiv.org/html/2609.07966v1)：同模型上比较固定配置与基于输入特征
  预测延迟、占用、正确率的选择，方法是对既有 KVQuant、H2O、RocketKV 和精度档位作局部 profile/选择；
  没有改变 cache 数值、保留/驱逐身份或在线 admission 机制，暂不足以独立改变资源/质量验收。
- 不能用「同章节已经有」关闭 ARC-Bench、传感阶段诊断或两篇 OPD：前两者分别干预重规划间隔与观测信息，
  有具体反证；后两者分别改变替代 token 的更新去向与已采样 token 的幅度控制，已有书稿只是比较时的基线。
  日报每项保留 v1 的代表性非证明阅读位置；未审阅各分类未触发的所有替换与所有附件。

## Books 写前差额与实际写入

独立写前审核允许以下两个窄位。实际正文、Review note 和前后已有段落均已回读；不将公开论文实测当作本轮复现。
非作者 `/root` 核验两处保存后的正文、注释、邻接段落与证据边界，写后均通过；本日整体复核另记日报 §6。

- **EStream → `INFER-TENSORRT-LLM` Ch49，「从 Routed Activation Materialization 到 Indexed
  Execution」**。前肩：静态容量等级与 padding 的成立条件；后肩：已有常驻、集成 GPU 的同形 expert 图复用。
  拟新增：「若同形专家共享固定的算子依赖与 buffer 基址，也可只在调用时绑定真实路由、有效行数和已就绪的
  权重槽位；这样编译图不用认识整套专家，路由又不必为静态容量做 padding 或丢 token。权重可以从闪存成组
  进入有界 arena，但 gate/up/down 的完整数据到位才发布槽位，计算未消费完不能覆盖；越过单次 descriptor
  容量就拆为多次调用。收益受 I/O 与 NPU 消费速率、布局和同步费用约束。端侧 [EStream v1 §3.2–3.4
  与 §5](https://arxiv.org/html/2609.06551v1) 仅覆盖定制 Hexagon/UFS 的 prefill，非动态通用 NPU、
  Decode 或尾延迟实证；绑定身份、I/O 隐藏或真实数值不合时保留常驻图、较保守的静态组或可验证的动态后端。」
  实际存入 [Ch49 正文](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2954)，
  保留 Apple 静态容量左肩与 CPU–集成 GPU 常驻右肩。
- **异步 World Model → `MULTIMODAL-WORLD-MODELS` Ch25，「Runtime：时钟、Checkpoint 与共同适配」**。
  前肩：生成 chunk 中途改轨迹会失效与晚到 observation 的时间身份；后肩：Session checkpoint。
  拟新增：「通道上次采样的时间说明观察有多旧，不代表下一次采样会改变环境。先保留真实读数、各自采样时钟和
  年龄，不把插值当事实；只有未来 refresh 会触发命令 latch 等物理转移、且它的时点不能由已知步数或实际
  更新恢复时，time-to-refresh 才为 transition 额外提供信号。[受限异步对照 §2–3](https://arxiv.org/html/2609.07299v1)
  中该差额出现在有抖动且未来观测不可用的线性 latch 任务；主动更新可让该优势消失，单纯观察与受测闭环无稳定
  收益。若时钟无可信来源、动作提交和读数时刻失配，保留带年龄的最近观测、显式动作/控制协议与真实回观，
  不由未来采样表批准实体动作。」
  实际存入 [Ch25 正文](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L2015)，
  保留分块生成反馈时钟、checkpoint 与独立动作提交的邻接边界。

## 日期保留与重开条件

- [GPT-6 Astra System Card](https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf) p.4 Changelog
  与现版 §8/§8.7 标示 2026-09-09 的实质澄清：增加训练后建评测的边界、无观察到的失败不等泛化可靠，
  区分口述判断与可见的实际行为，并去掉旧的指标比较。当日公司 Work 文章的 RSS 时间不是该 PDF revision
  的时间。当前 PDF 含 09-22、09-29 后续追加，原标注没有时区且没有当日版可得；保持具名保留，不能把美国
  日期当北京日期、排序到一定是本窗、采更新中进一步细节或重计模型。获得官方带时区的日期或当时版本的可审计
  发版快照后，只重新核 Changelog 与受影响 §8/§8.7。首次公开模型材料和本次是否落窗是两件事。
- Meta/MiMo：原 §5 缺口未解，需能覆盖该日的官方日级目录/存档。腾讯混元动态 Research 延续已有停止；
  不作为当日已检查零项，也不重试。其余机构发布前段定点检索不能证明不存在窗口命中，不以推定新 family 补齐数字。
