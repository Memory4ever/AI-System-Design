# Ch48 第二轮独立语义复核

2026-11-17，owner `INFER-SPECULATIVE-DECODING`。本章独立重读完整 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅读 Books 授权/路由。必要邻接为 Ch47 正文末与 Ch49 开篇，不以旧作者或旧审读结论授通过，不恢复 Research。

## 实际阅读与判断

私有完整写前快照 `/private/tmp/books-ch48-independent-Z2SIwI/48-before.md`。正文连续实读 1–1356，真正 Review notes 在1357。前段批次1–150、151–258、259–360；恢复后继续361–485（其中首次输出361–403中部截断，随后361–403、404–485重新完整读取）、486–620、621–755、756–895、896–1020、1021–1155、1156–1270、1271–1356。不存在未补齐的正文缺口。旧来源尾只做机械保全，不算新语义审查。

主链从串行生成/已知候选并行验证，推导固定prefix下min(p,q)接受质量及正部残余，随后区分逐条件law、有限精度轨迹和任务质量。q零支持、p=q、EOS/bonus物化、processor与停止状态均有明确边界。成本由accepted progress和完整draft/verify/state费用构成，不把接受率当墙钟。

候选来源按独立/feature/self/MTP/检索及双向block接口分责，再进入条件依赖、训练目标、在线更新、多artifact、树与预算。实际proposal、祖先可达性、事后选择偏差、point-mass与一般q验证不混同；budget controller没有取得提交权。驻留/传输、静态树布局、query-specific softmax统计、recurrent compact因子与pending commit形成同一状态链。

跨轮/云边重叠仍绑定正确prefix、消息epoch和取消/回退；Agent token提交不等工具effect或learner资格。后段把改target、放宽接受、质量仲裁、有限粒子和response cascade单列为不同law，不以更长accepted prefix认证原target exactness。末尾将机制交给Ch49真实执行费用，与前章paging/组批保持正交。

## 两处最小修补

1. L157原称strict replay失败后target-only是“唯一精确fallback”，遗漏串行基线自身数值与RNG身份。改为执行差异无法修复时回到已固定数值/采样/RNG的串行基线，不让任意target-only配置获得轨迹重放保证。
2. L1208称经典接受规则是“唯一合理路径”，与本章已解释的target自行抽样后匹配候选以及target-only冲突。改为列明这些保持原law的路径，并将逐轨迹重放继续交回数值/RNG条件。效用仲裁仍不能替代它们。

这是章内逻辑与充分条件修补，没有新增论文、实现或实验事实，不扩展旧论文全文审查。完整两处diff以及148–163、1202–1215实际上下文已保存后读回。

## 保全与验证

- Before SHA256 `84b5efe98d599d98375434cbcafab2a870579158669f0e3e138ebc854e476813`。
- Final SHA256 `77a8bddd3eb12989871c1c74164be6f89ecf06b1f7ac504c28d128028bbb2d32`。
- 298410→298716 bytes，1735行不变。仅157/1208两行replacement；逆替换后全章逐字节还原写前稿，其余内容无改动。
- 180 HTML comments、217 HTTPS URL、64围栏分隔符顺序与字节不变；Review notes后75805 bytes完全相同。
- 章与共享进度限定 `git diff --check` exit0。未stage/commit/push，不改其他章或Research。

本结论覆盖当前全机制正文与本轮明确差额，不声称全部旧primary已重新核验，也不补签首轮缺失完整基线的无损证明。
