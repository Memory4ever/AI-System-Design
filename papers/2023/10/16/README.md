# Daily Research — 2023-10-16

**规范：** V3
**窗口：** 2023-10-15 ～ 2023-10-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T18:36:38+08:00

## 1. 结论

本窗有 1 个入选家族、完成必要证据审阅 1 个、Books 新写入 0 处。LLaMA-Factory `v0.2.0` 的迁移不是只改选项名：源与答各自的上限换成共同长度预算，模板和标签开关又独立决定哪些保留位置参加监督。应比较实际导出的样本 token 与 labels，不能只对照总长或训练 loss。这个判断限发布制品，不主张新训练原理或模型质量提升。

arXiv 常规公告没有落在北京 10-15。两个窗内快照仍是 10-13 组，窗后快照已到 10-16 组；独立 DOI 登记查询为 0。ICLR 2024 具名公开 note 样本落在北京 10-14，不因本窗重发现而移入。机构历史目录与一条作者早发线索的缺口见 §5，不能以候选数证无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 条对 UTC 窗过滤，0 命中；相邻可见事件 10-11 三条应用案例与 10-19 DALL·E 3 上线；10-19 Research 回放只作复核。 | 已检查 | RSS 与可见 Research 切片，不证明已删或站外材料。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、10-12 最近回放和 [10-05 确认文章](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)，未恢复 10-15 同期目录。 | 受阻 | 当窗 Research 发布/修订记录。 |
| SRC-GOOGLE-AI | [Google Research 2023-10 月表](https://research.google/blog/2023/10/)至其列表末尾；邻近 Batch calibration（10-13）、交通案例（10-16，领域应用）。[DeepMind Publication 路径](https://deepmind.google/research/publications/page/9/)不具备该日原榜；作者 10-15 的两条 RLHF 线索逐篇核，Demo-RL 已有 10-14 北京公开 note，IPO 未绑定同期正文。 | 受阻 | 独立 DeepMind 历史发布面和 IPO 的早发身份/时钟；不影响 Google Research 月表结论。 |
| SRC-META-AI | [10-16 Research 回放](https://web.archive.org/web/20231016175912id_/https://ai.meta.com/research/)没有可用日期索引；[Blog 切片](https://ai.meta.com/blog/?page=14)为精选混排，10-18 可见项目不属本窗。 | 受阻 | 当日 FAIR 研究发布/修改清单。 |
| SRC-QWEN | [团队发布年表](https://qwenlm.github.io/blog/qwen/)、Qwen/Qwen-VL 两主支窗内查询为空；官方 Qwen-VL-Chat 制品历史夹在 10-12、10-23 UTC。窗内第三方 Cog 封装确版读过，不是 Qwen 新权重或服务机制。 | 已检查 | 只覆盖具名公告、主支和确版制品；不外推站点归档。 |
| SRC-DEEPSEEK | [研究首页](https://www.deepseek.com/)附近最早恢复到 11-07；目标模型 Coder 和 LLM 官方仓分别建于 10-20、11-29，主体分支当窗查询为空。 | 受阻 | 已排除这两个仓当窗发行；早期官网目录/其他原件不可还原。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)现存面之后起，Cookbook 主支窗内为空；同期 10-10 投资方发布已展示 Kimi Chat，未发现绑定 10-15 的技术增量。 | 受阻 | 10-15 官方技术公告或制品历史；10-10 的初次公开展示不能补本窗。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，不访问或恢复。 | 受阻 | 本窗未覆盖；仅在用户明确解除暂停后恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)近期页面；ChatGLM2、CogVLM 主支窗内为空，CogVLM README 的 10-05 与 10-27 发布分列。 | 受阻 | 2023 同期 Research 目录及其它当窗 release，不用主支空替代。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)对应 API 2023 英文论文 11 条、博客 0；中文两类均 0，均无下一页；当窗无目录命中。 | 受阻 | 现存回填目录不覆盖团队全部同期；缺当窗发布/修订原件。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)当前只显示后年条目，ERNIE `release/v1.5` 主支范围为空；百度署名 4.0 正式发布日期为 10-17。 | 受阻 | 只排除所核分支/4.0 正式发布，尚缺当窗历史技术发布面。 |
| SRC-XIAOMI-MIMO | [小米港交所文件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记录 MiMo 首个开源推理模型 2025-04 推出。 | 不适用 | 仅本注册研究线，不判断早期小米其它 AI 工作。 |
| SRC-MINIMAX | 英/中机构 Blog、Agent 技术博客及官方 GitHub 最早公开库切片均不能给出 2023-10-15 原榜；abab6.5 官方原件更晚。 | 受阻 | 10-15 早期 abab 技术报告或同期公告目录。 |
| SRC-ARXIV | [当窗早段原榜](https://web.archive.org/web/20231014160304id_/https://arxiv.org/list/cs/new)、[当窗后段原榜](https://web.archive.org/web/20231015043242/https://arxiv.org/list/cs/new)皆为 Fri 13 三组，窗口后才是 Mon 16；同期日程、DataCite 目标与正控、OAI 定点交叉检查。 | 已检查 | 仅常规公告；不认证无独立站外首发或任何单篇在本窗的公开时刻。 |
| 补检：[ICLR 2024/OpenReview](https://openreview.net/group?id=ICLR.cc/2024/Conference) | 对 Self-RAG、ToolLLM、FlashAttention-2、Demonstration-Regularized RL 等具名原始 note 核 `odate`；会议公开批次不落本窗；按需，不扫历届/全稿。 | 检索受限 | 公开批次访问受限于所核 note；整批日期排序入口返回 403。缺具名本窗例外才重开，不推断不存在例外。 |
| 表外：[LLaMA-Factory](https://github.com/hiyouga/LlamaFactory/releases/tag/v0.2.0) | 只查支持 Qwen-14B 的当窗 `v0.2.0` 单一发布与前一 tag 的受影响 SFT 数据路径，非项目其他版本的扫描。 | 已检查 | 无本次判定所需代码缺口，未运行训练。 |

具体查询、筛选落点和原件见 [同日来源](../_sources/daily-20231016/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LLaMA-Factory v0.2.0](https://github.com/hiyouga/LlamaFactory/releases/tag/v0.2.0) | 2023-10-15 | 固定发布由 source/target 独立上限迁到按比例分配的总长预算，prompt 标签开关另立；旧配置只对齐总长不能保训练信号。2 + 2 + 1 = 5 | 标准完成 | 仅报告：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#是否应该对-prompt-也计算-loss)已定义监督位置与模板、mask 可复现。按轮比例裁剪和尾部截断是此版实现；没有跨实现或同质量证据支持把它写成长期推荐。 |

## 4. 证据与知识整合

### [LLaMA-Factory v0.2.0](https://github.com/hiyouga/LlamaFactory/releases/tag/v0.2.0)

[发布 API](https://api.github.com/repos/hiyouga/LlamaFactory/releases/tags/v0.2.0) 的 `published_at=2023-10-15T13:06:38Z`，不是 tag 创建、issue 或论文首发。对照 `v0.1.8` 同一 [预处理](https://github.com/hiyouga/LlamaFactory/blob/f3e638ac6af77fd4b541231ef4024818f8ef8d88/src/llmtuner/dsets/preprocess.py#L58-L92)，旧版各裁各的上限；[`d627ab4` 非 packing SFT](https://github.com/hiyouga/LlamaFactory/blob/d627ab4855e9d00508dadfffb689c8ab20435ea6/src/llmtuner/dsets/preprocess.py#L59-L95)先按每轮 source/target 原长度比例整数分配共同上限，再裁整个对话拼接的 `input_ids` 与 `labels`。同样的总长，短 prompt 的回答可能不再受旧预分配上限，长 prompt 或多轮尾部也可能失去回答标签。`train_on_prompt` 默认关，打开后非 packing 分支把保留的 source token 纳入 labels；`efficient_eos` 模板与开关同开会被拒绝，默认关也须注意该模板的 EOS 例外，不能直接说所有非答位置绝对无监督。迁移时比对模板、每轮裁剪边界和有效 labels，别只记录一个 `cutoff_len`。这是代码静态对照，不是训练复现、质量提升或所有 stage 与 packing 共用同一语义的证据。[Ch29 的相邻监督对照](../../../../books/part-04-training-system/29-sft.md#一个-loss-mask-小例子)已解释可读 token 与监督位置的区别；本实现不重复写 Books。

## 5. 缺口与下一步

- **本窗终态保留项：机构当窗目录。** 只按 §2 所列受阻入口隔离：Anthropic Research、DeepMind 研究公告、Meta/FAIR Publications、DeepSeek 早期研究面、Kimi 技术发布、Z.ai Research、Seed 当时发布面、ERNIE 旧技术发布面、MiniMax abab。已核当前入口、具名原件/指定仓及最近归档（详见 [机构记录](../_sources/daily-20231016/DISCOVERY.md#机构发布切片)）；它们不能排除缺失的同期记录。拿到覆盖北京 10-15 的有日期的官方目录或存档、当时版本和发布凭证，仅定点重开受影响来源。缺口不用于正面证据、Books 或无遗漏保证。暂停源继续不访问，只有用户解除后重开。
- **本窗终态保留项：[IPO 作者早发信号](https://misovalko.github.io/news.html)。** 作者索引标 10-15，但现链指向 [10-18 UTC 才提交的 arXiv v1](https://arxiv.org/abs/2310.12036v1)，无法证明索引在该日已上线或当时已链接正文。需同期快照、带可信时区/时间的发布记录与当时确版附件（或等价的可复查作者原件），只定点重开此家族与日期身份，不用于正面证据、Books 或无遗漏保证。不移动已入选材料。Demo-RL 的 ICLR 早 note 不因相邻作者条目或后 arXiv 更晚而移进本窗。
- **按需边界：ICLR。** 具名可查原件已处理；非整会覆盖，未获公开 API 的 `odate` 排序视图。只有能证明在本窗公开的具名例外、或可限定模型/系统主题的日期切片与绑定原始附件时才重开该切片，不用接受日/修改日猜测。

## 6. 复核

复核者：主会话独立复核（非日报作者 Pascal）

结论：通过

- 重新取得周末期内与窗后 arXiv 三段，分别是 Fri 13、Mon 16；目标 DataCite `total=0`，OAI 当日四条不是常规批次；再从同期原 API 导出逐一确认四个具名 ICLR note 同为 `everyone` 且北京时间 10-14 公开。IPO 的当前作者索引确有 10-15 条目，当前链只能核到 10-18 UTC 已提交的 arXiv 版本，保留 §5 原件缺口，不借之推断无其他发布。
- 独立核了唯一候选的 release `published_at`、两版实际 SFT 裁剪和 labels、Ch29 的小例与现有监督责任；按 5 分记标准审阅，不需增写书稿。对两个具名排除核到 Cog 的 `history=None` 和 ALMA GGUF 提交的实际时间与制品性质。复得 RSS `1481/0`、Google Research 月表相邻条目与 Meta 可取回放，机构范围按 §2 和原停止点隔离，不把抽检称全量历史扫描。
