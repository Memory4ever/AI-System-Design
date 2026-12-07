# Ch08 独立语义复核（2026-11-17）

Owner：`WORLDVIEW-LLM-INTELLIGENCE`。仅修改本章与本收据；未读取首轮作者收据或 todo 的旧通过结论。

## 实读范围与判断

完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只用于确认顶部 Books 授权与研究暂停。逐段实读本章本轮基线全部 549 行，含全部机制正文、自检、小结和 Review notes；核对 Ch07 的小结与 Ch09 开篇至系统形态引入，未修改邻章。

主线依次由预测目标和表示，推进到组合/因果的证据边界、ICL 的条件计算、显式与连续工作状态、post-training、emergence、工具、可靠性与自知。已逐段检查而非凭标题验收：两跳原子事实与组合电路、可解码性与干预/原生路径、ICL lookup 与数值估计分支、comparator 存在与训练可达、CoT 表达/学习/执行、latent 收敛与真值、指标跳变与机制跃迁均有实质区别。论文材料已有机制动作、适用条件、直接反侧和成本/回退，不仅是结论与限制，本轮不为改而重写。

## 具体修复及读回

1. 开篇“预测迫使形成世界结构”、正文“数据本身决定”、知识树单向链及小结有确定性过强风险，与正文的非因果保证和多来源能力边界不一致。统一为训练激励、数据/架构/优化的条件性，并保留 post-training 与工具的独立贡献。
2. 原文从工作空间直接进入受限树模型与 softmax-CoT 构造，尚未解释 CoT 的基本执行接口。补定义和 `17+25` 的纯说明例子，把生成 token→后续读取→额外步数/状态/错误传播接在同一链中；未新增 benchmark 或模型能力断言。
3. 连续工作状态直接进入 attractor/frozen-loop，缺少与普通 hidden state 的区别。补连续向量跨轮反馈、消费与最终解码的入口，明确这是可与显式 CoT 组合的分支，不是必然替代，少文字不代表少总成本。

实际读回全部改动段及完整直接前后文，另核收尾与 Ch09 的生产/交付责任交接。未新增论文事实，未全审旧论文、运行实验或恢复研究。

## 保全与 QA

- 本轮基线：`/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-01-worldview/08-why-llms-show-intelligence.md`，SHA256 `63c7183b28a41da58912de652eccac8e300a5051a6340e6943800b38c79ab2c3`。持久归档中本章解包字节同 SHA；归档整体 SHA256 `cec7ec1fb064f68c010900d59a69f015ba62808b7f83309dfe38095cd29301e8`。
- 基线对比仅四处条件措辞修正与两段概念入口；所有既有论文机制段、来源/语义绑定注释、Review notes 原字节保留。已核本轮 diff、注释序列同一及 Review notes 后缀同字节；这只证明本轮保全，不能证明已丢失的首轮完整原稿无损。Git index 只是有限旧稿，不冒充首轮基线。
- `git diff --check -- books/part-01-worldview/08-why-llms-show-intelligence.md` 通过；本章无相对 Markdown 链接，20 个代码围栏成对。外链未逐一联网验活；本次没有增加外链。
- 最终本章 SHA256：`d52c1ed79a2194f3c31f98f3dd4d1f416d568e945a668776f5dfa60b198f0ad2`。未 stage、commit、push，未修改共享状态或邻章。
