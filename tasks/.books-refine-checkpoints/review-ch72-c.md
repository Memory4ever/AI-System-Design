# Ch72 C 段独立实质语义复核（第二轮）

## 独立授权与实际读界

- 仅本章 `PLATFORM-SECURITY` 与本章独有收据；不据 A/B 或旧收据扩大通过结论。每段 fresh 完整重读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅顶部 L1–8 的 Books 授权/Research 暂停路由。未读旧作者/审核结论，未恢复 Research、委派或写共享 State/todo/index/其他章，未 stage/commit/push。
- 先私有全章快照 `/private/tmp/sem-ch72c-20261117-QsUjfH/ch72-baseline.md`，与工作文件 SHA 核同。Baseline SHA-256：`813af72efe0b859aab2846fcb48897eb9b623117ffe9d0592b85a86303a631f0`，7016 行。
- 连续实读本快照 L2005–3006，共 1002 行；输出分段为 L2002–2124、L2125–2244、L2245–2364、L2365–2484、L2485–2604、L2605–2724、L2725–2844、L2845–2964、L2965–3020，全部实际可见、无截断缺口。L2002–2004 与 L3007–3020 仅接缝，不计后段验收。
- 主线从 framing/组合权限、多跳委派与通信传播，推进到 run-centric 评价、CoT/hidden sensor 的观测与干预、供应链、内容归属及执行/形式验证。逐段核权限前提、实际机制、证据对象、失败条件与成本；未将标题/marker 数量当语义验收。真正 Review notes 为本快照 L4978，C 段仍未到正文末尾，不报全章 done。

## 具体问题及最小修订

基线 L2581 的“数据型格式阻止的是加载时执行代码”把一种序列化接口保证写成了整个加载阶段的保证，容易与紧邻的 loader、密钥/装载环境和 runtime 分责冲突。只替换该长行开头：数据型格式避免 pickle 类对象反序列化直接执行任意代码的风险，不等于解析器、装载环境、后续 runtime 全部已验安全；加载后的模型行为仍要独立核验。

原 checkpoint 写权限、MLP down-projection 编译、null-space 校准支集、有限奇异子空间/正则 least-squares 条件和后续发布 gate 原文保留。没有改论文攻击机制、版本、实验结果或声明某个解析器当前存在漏洞，没有为制造 diff 扩写其余分支。

定点 primary：读取 [Safetensors 官方文档](https://huggingface.co/docs/safetensors/index) 及[项目 Security Policy 的 remote artefacts 段](https://github.com/safetensors/safetensors/security/policy)：设计针对 pickle 的 arbitrary-code-execution 风险，仍要求锁定 revision、强制指定安全格式避免静默 fallback，并提示消费远端 artifact 的风险。新增限定是对保证范围的区分，不是已运行解析器漏洞/所有装载路径安全的证明；未扩旧论文全审。

## 保存后真实读回与内容保全

- 实际读取完整 C 快照→最终 unified diff，只有 L2581 一行替换；保存后实际读 L2569–2594，覆盖前侧格式/加密装载限制、整个改段及后侧行为发布/steering/派生链，机制交接保持一致。
- 逐字核：C 范围外基线 L1–2004、L3007–EOF byte-exact；Review notes 全尾逐字相同；全部 HTML/source/semantic markers、fenced blocks、URL 顺序和出现次数原样相同；7015/7016 旧行完全相同，改行其余内容保留，A/B 及运行前修改均保留。
- 围栏成对、全章 Markdown 本地文件链接存在；限定 `git diff --check` 无输出；收据另做 whitespace 检查。未触 index，本章 staged blob 保持 `788938c68dbbfd05d85a78cb86b81008b3650ac3`。
- Final SHA-256：`43cd20912f087e2ea5622940250266de177840de73c1d8572d4f65c3c94c8807`；仍 7016 行。下一正式起点：当前 L3007（`## 从 Scalar Confidence 到 Safe-commit Certificate`），按授权直接进入 D 段。
