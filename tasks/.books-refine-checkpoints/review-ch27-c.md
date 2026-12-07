# Ch27 独立语义复核：Synthetic data 自然大节

## 范围与停点

- 本轮唯一写入 owner：`books/part-04-training-system/27-data.md` 的 `## Synthetic data：从“先生成再打分”到 Specification Compilation` 完整自然大节，以及本收据。未读取其他作者、review、todo、plan 的通过结论，不继承首轮判断。
- 连续实读原行 849～1258；修改后对应行 849～1262。包括 Synthetic API State、可执行环境及组合、in-flight rejection、Corpus/Parameter Recursion、真实绝对注入量全部子节，没有只按标题或抽样阅读。
- 前置实读：AGENTS、完整 ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE、LEARNING_STATE 顶部 Books 授权；本章入口与直接前文“从删除坏监督到尝试纠正监督”；Ch26 正文结尾至 Part III→IV 交接、Ch28 开篇及 next-token objective 入口。未改 849 前、邻章或共享状态。
- 下一未读自然大节：当前行 1263 `## 从可验证样本到课程与覆盖`。仅看过该标题和入口以确认边界，未完成该节语义复核；没有到本章真正 `Review notes`，不授 Ch27 整章完成。

## 独立发现与修正

1. **阅读前置不足。** 开篇建立编译式生成后，正文连续切换标签生产、覆盖、当前学习者、种子联合分布、生成器选择与工具事实；容易把同 owner 下的条件分支读成依次替代。仅补一段“生成条件—标签/执行资格—覆盖/训练效用”的阅读路标；不重排、不删任何已有例子、来源或有效限制。
2. **环境升级写成无条件要求。** 原“当任务需要多步读写、rollback 与结果验证时……必须继续演进为可执行环境”与紧前一节允许 synthetic response 作待验训练提案的分支冲突。改为需要实际执行支撑这些状态判断时落实可执行环境，并保留模拟提案的适用边界；原 pipeline、identity、共同盲点、静态数据回退全保留。
3. **早停只有收益标签，缺计算与分布的同一条推理。** 原“它节省 compute”混同每候选后续 token 与等合格数据量总费用。定点核 primary [2605.14062v1 §3](https://arxiv.org/html/2605.14062v1#S3)：阶段 validator、最终接纳门、token 成本命题及 stopping-time 质量估计是不同对象。正文限定 token 节省，补 validator/补足留存量成本；以两类各半、留存率 1 与 1/2 得最终 2/3 与 1/3 的条件抽样例子，解释 selection shift 与数据权重/长尾的联系。该例是直接条件概率推算，不冒论文实测或生产数值；不采用停止估计的无条件均值身份去证明保留人口不变。
4. **实验分账误写成部署选择禁令。** 原“生产系统不能二选一”紧接 clean-base reset 与继承参数，容易误读为生产必须同时跑两类训练。改为可以选重置/继承，但不能混记语料链与参数链；原六类 lineage、真实流水线验证与所有递归风险证据保留。

## 连续阅读结论边界

本节已经把生成意图、代理标签、可执行结果、语义支持和真实覆盖分开；逐段检查了程序/观测可见性、同源 judge、当前 policy-relative 难度、同题轨迹/独立题数、seed 联合依赖、生成器与学生两个 consumer、环境版本/权限、corpus/parameter/query/sampler 多个递归轴，以及有限理论假设和失败回退。正文保留了真实数据、人工 gold、独立 oracle、固定配方和较窄支持域的成立条件，不把新机制当旧方案的普遍替代。

本次只为早停修正定点打开上述 primary；未进行全部旧论文、版本、代码或 benchmark 的再审计，未声称实现复现、全来源已核、语义风险归零或全章验收。原有较密的逐来源段落保全，阅读路标不是已完成全章结构重构的证明。

## 保存、保全与 QA

- 写前 `mktemp -d` 全章快照：`/private/tmp/books-sem-ch27c-1luT9V/27-data.before.md`；653555 bytes；SHA-256 `56009ab4818454a5943c2eeeb7e39b140aa1e6b96747282075d986f936d40230`，复制后与在场文件逐 SHA 核同。运行前本章为既有 `MM`，没有 reset、stage、commit 或 push。
- 本轮只用 `apply_patch` 修改 4 个局部位置。已实际读回相对该快照的完整 unified diff，并读回每处改动双侧上下文；不是只看 patch 成功回执。
- 精确保全检查：Synthetic 标题之前全前缀 byte-exact；下一大节标题起全部后缀 byte-exact；本节 94 个 source-family/semantic-body-binding 标记的完整顺序 byte-exact；原 74 个 URL 含重复次数全部保留，新增 1 个定点 primary URL。比对结果均通过。
- 本次保存后全章：655094 bytes；SHA-256 `63838a5622bfad7294f00363cf8387e5983a4f1eb78b0604acfedc4cb4a98ecb`。这些数值是本次保存快照身份，不覆盖其他 agent 后续合法改动。
- 条件概率例子实际算得 `0.5/0.75=0.666666666666667` 与 `0.25/0.75=0.333333333333333`。新增外链已打开原件并核 §3；无新增本地链接或标题变更，Markdown 代码 fence 未改。
- 限定 `git diff --check -- books/part-04-training-system/27-data.md` 通过；本收据写完后再检查本章与本收据。CLI `node` 不存在，未安装依赖，改用现有 Perl 执行只读 byte/标记/URL 保全检查并实际通过。
- Research 队列继续暂停；不改 LEARNING_STATE、todo、plan 或报告，不把机械保全与 Markdown 检查当独立语义验收的替代品。
