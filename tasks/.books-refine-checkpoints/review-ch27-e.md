# Ch27 独立语义实读 receipt：去重至正文末尾

## Ownership、连续范围与停点

- Owner：`TRAIN-DATA`。本次只修改 Ch27 和本 receipt；不写 todo、plan、LEARNING_STATE、Research、其他章节或 index。
- 按续跑要求重新完整读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，重读 LEARNING_STATE 顶部 Books 授权；不从旧 Research 恢复授权推断新权限。
- 完整逐段连续实读修改前第1594–2129行：从 `去重为什么改变梯度而不只是节省磁盘` 经 contamination、packing、lineage、attribution、事件历史/发布、unlearning、streaming/输入流水与时间边界，到 `小结` 的最后一段；保存后为第1594–2133行。中间没有跳过小节，也没有以只查标题/marker 代替正文阅读。
- 必要接缝为 Ch27 前一节 construction artifact/terminal verifier、Ch26 正文收尾至 Data 的交接、Ch28 开篇的实际曝光→loss/update 接手。不读取其他本轮审阅 receipt、作者记录或 todo 来形成结论。定位 Ch26 收尾时工具多回显了一条该章旧来源注，未采用其审阅结论。
- 本批已到真实正文末尾；当前第2134行为 `Review notes`，本批不重审其来源审计历史。第1–1593行不在本批重新实读范围，不能由本 receipt 单独授全章或全书通过；全章整体验收仍由 root 汇合各连续批次。

## 内部推理与内容保全

本段的推理链是：去重先改变实际频率与保留集合，污染治理再区分训练支持与验收数据；packing 将这些选择落实成可见上下文和 loss-bearing tokens；lineage 记录声明的输入、变换与实际消费，而 attribution 只是带 specification 的诊断，不能反过来编造来源或签发删除权。事件读取和 batch/pipeline commit 接手在线可见性，来源撤回再引出参数/optimizer 反事实与近似审计；streaming 最后把混合质量、顺序、吞吐和时间可见边界分开验收，并交给 Ch28 的更新机制。

逐段核了旧方案何时合理、机制消费的对象、数学/代理前提、工程状态、成本、反侧与 fallback：离线/local dedup、固定 manifest、真实使用记录、直接匹配重训、静态 fat-row、顺序读取、固定配额与普通 shuffle 都仍保留成立条件。没有把 graph 完整性、曲率/sketch 排名、行为 probe、分支停用、manifest 或 deterministic 顺序提升为完整因果/隐私/恢复证明。已有 AI for Science 段只做本批语义保全，未展开领域研究。

### 四处实际修补

1. **Dedup 相邻重复论证合并。** 原 h3 的两段和 h4 的重复段折叠为 h3 下两段；保留稳定跨 shard 内容身份、处理顺序、频率/长度/质量/来源权重/provenance/污染风险、dataset revision、通信/shuffle/索引/lineage/治理费、两类 local 条件、不可冒充全局 exact dedup、group/policy identity 与原 source-family comment。仅删除重复表述和重复标题，未删独有机制或成本条件。
2. **可执行测试的证明边界。** 将 code memorization 的“验证行为等价”收窄为“所测输入上的功能一致”，明确有限 tests 不证明全输入域等价；target/reference 对照、可执行证据、test incompleteness、judge 校准与全部限制保留。
3. **低成本遗忘审计的机制与适用域。** 原单行将无需 scratch retrain/shadow fleet 的 proof-of-ignorance 审计写成普遍必需。改为预算受限时的补充分支，说明 retain 子集→另训 verification model→forget 输入输出一致率→按协议调整验证子集；保存随机性、阈值、provider 合规构造、攻击面/误判与费用。明确样本不交不等于语义无共享、有限输出相同不等于参数/optimizer 或所有攻击面反事实等价，保留匹配重训与近似标记回退。
4. **时间过滤不交付零内容泄漏。** 将“不会借用未来证据”收窄到降低未来证据经工具路径进入监督的机会，保留原成本、旧路径与适用设置；补明旧时间戳页面可含较新内容，cutoff 不改写 teacher 参数知识，原 exact-v1 的 content leakage 反侧仍在。

其余 attribution、细粒度 lineage、event time、batch/整次 pipeline commit、optimizer-state unlearning、streaming、输入调度、pass@k 和章末交接无具体新增问题，不为产生差额而改动。

## 仅针对修补的 primary 核验

- [Functional memorization exact-v1 §3 与 Appendix B.2](https://arxiv.org/html/2606.12764v1)：核 target/reference 及执行式测试接口，执行环境为近似且存在不可执行人口；只支持所测输入的功能相似，不授全域程序等价。
- [Unlearning auditing exact-v1 §II–III，Eq.1 与构造/比较/调整步骤](https://arxiv.org/html/2606.16110v1#S3)：verification model 消费 retain 子集，比较 forget set 的输出一致率，并会继续训练/重训。这里只吸收具体审计机制与前提，不照录“输出一致即完整无知”的强结论，不重审全部理论/实验或认证生产删除。
- [Time-truncation harness exact-v1 §4.2、§6.1 与 §7.3](https://arxiv.org/html/2607.25554v1#S6.SS1)：逐轮 timestamp gate 与 fail-closed；内容审计仍有泄漏，限制明确是缓解而非完全消除。未添加新 benchmark 数字，也未重跑旧研究流程。
- Dedup 合并只折叠本章已有的相同论证，没有引入新技术事实或重审其全部旧论文。

## Snapshot、双侧 diff 与写后核验

- 修改前 `mktemp` 全章快照：`/private/tmp/ch27-e-semantic-fl879D/27-data.md`；复制后与当时磁盘核同，656644 bytes，SHA256 `1964eade59239f4141d5a030a54ee9721f116eb5e41ee6022f7835cab83505f5`。
- 保存后全章657575 bytes，SHA256 `65f2c417ffd7f0dceab7f4d5c5d02ed11243d246e9ccea33d1ba2d0386e5b590`。这是本批保存时刻身份，之后其他授权修改可改变全章 SHA。
- 本批范围前80353 bytes，SHA256 `a2012288e62d0fc3ecbfa69ab06acf54b003c28b62fde7b52c972a4c1b90001c`；范围后81284 bytes，SHA256 `4bd5529d221ca8633b9aadbb17f7133f5e44845bcd7f85f127ff516284a16c00`。
- 已实际读 snapshot→保存正文全部 diff 的删除侧/新增侧，逐项对照合并段的独有信息；再读保存后的全部改动段及前后论证，并重读最终章节位置/系统设计/自检/小结至最后交接。保全判断来自这些语义对读，不由 marker 数量替代。
- 区间外前缀396872 bytes 与 `Review notes` 起完整后缀179419 bytes 均与本批快照逐字节相同；前序 A–D 和来源审计记录未改。
- 全章416条 HTML comments 内容与顺序核同；旧 Markdown links 无缺失，新加2条已打开核正文的 primary 链接；本批本地链接1条，目标存在。代码围栏成对。
- 删除的重复 h4 anchor 在全仓 Markdown 中无引用匹配，`rg -l` exit1/无结果；未读取命中的其他审阅结论。
- 本章限定 `git diff --check` exit0；本 receipt 保存后另做 no-index whitespace check 与实际读回。No-index 有差异时 exit1 不当作空白错误。
- 本章启动即 `MM`，保护已有工作区/index，不 stage、commit、push 或运行破坏性 Git 命令。
