# Ch24 第二轮独立语义复核 L：余下正文连续读至末尾

## Ownership 与独立性

延续 K 的同章上下文，root 明确授权独占 Ch24 从当前 `Training / Inference mismatch` 连续推进到真正 Review notes 前的正文末尾。本段不读取其他章审读结论、作者记录、todo 或本章 Review notes，不启动 Research 或子 agent。项目不变量与书稿方法沿用本独立上下文中已完整读取的 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 及 LEARNING_STATE 顶部 Books 授权；不因无新增 diff 而中止正文审读。

本段只新增本 receipt，**不修改章正文**，不触碰共享 todo/state/plan 或 index，不 stage、commit、push。

## 连续实读范围

行号均为 K 代词更正后的当前实盘，连续完整读 **4127–5385**，不是按 100 行抽样，也不是只读标题或 diff。

| 自然大节 | 本段完整阅读范围 |
| --- | --- |
| Training / Inference mismatch | 4127–4329 |
| Cache、rollback 与 exactness | 4330–4568 |
| Scheduling：并行机会也需要被分配 | 4569–4873 |
| 生成后训练：轨迹概率、反馈与信用分配 | 4874–5009 |
| 从一次生成到 Plan → Generate → Validate → Retry | 5010–5125 |
| 长视频：历史身份、连续性与可读范围 | 5126–5189 |
| 失败模式与旧方案适用边界 | 5190–5218 |
| 工程实践（含条件化分支、分布距离、离散编辑与变长） | 5219–5311 |
| 加速不能静默改变生成轨迹 | 5312–5352 |
| 知识树位置、系统设计收束、自检、Outlook 与 Reflection | 5353–5385 |

实际按依赖连续分批读 4127–4214、4215–4333、4334–4469、4470–4589、4590–4719、4720–4819、4820–4904、4905–5009、5010–5109、5110–5217、5218–5319、5320–5385。两次较长输出有截断，已补读 4642–4668（候选 support、动态 scale 与跨步修正）及 4748–4772（相机参考/初态、逐步融合、latent mask、query warp 与立体条件），没有以截断显示代替全文阅读。

## 本段判断

没有发现足以要求新增修补的具体内部推理、前提或因果错误，故不制造正文 diff。以下是本次实读中的语义核对，不是继承旧 review 的通过结论，也不是重新核验所有引用论文：

- **训练—推理接口**：表示目标、梯度消费者、decoder 近似、训练真实历史与部署自产历史没有混成同一变化；head→rate、事件时钟、跨步随机性及有限步误差的成立条件保持分开。解析时间积分、FHS、Picard、缓存外推和目标倾斜没有互相授予未经证明的 exactness。
- **Cache 与 commit**：静态条件、不稳定 response、已提交历史、递归压缩 state 与整步输出近似分别拥有复用身份。预测 credit、warm start、entropy、跨层/跨步稳定只作控制代理，不冒充内容真值或联合正确性；刷新当前近似状态也不被称为恢复原完整轨迹。
- **调度与控制**：queue/deadline 预算先接到实际条件作用点，再讨论时间窗口、activation、guidance、prior、camera/time 与 motion。生成支持、几何消费者与最终输出验收分开；去掉训练期未来条件或让中间 depth 可见，没有被升级成真实观测、动力学或行动安全。
- **后训练与反馈**：局部 rate policy、终态重加权、路径 ratio、不可微反馈的代理梯度与不同 credit 粒度保持各自条件；输出 reward、reference velocity 和训练数据锚没有互证完整终态分布。训练侧捷径与在线少步也没有混为同一费用。
- **计划、验证与重试**：可读计划只是 provisional 条件，诊断、候选选择、保持合同及最终 acceptance 各有边界；同源自评与更高 proxy 没有取得独立真值。局部修订、重新生成和不可撤回播放前缀保留不同 rollback 范围。
- **长视频、变长与收束**：对象持续、可寻址历史、选择遗漏、anchor-bounded span 和 persistent world state 没有混同。长度/插槽/缩槽改变坐标与 logits 身份，EOS/VOID 与语义任务完成保持区分；最后重开 block 仍要求依赖失效、复核及 recommit，和前面的 cache/commit 主线相接。

这些判断支持本段正文在既定 owner 下的可顺读性与条件一致性；不证明来源全部实现正确、benchmark 已独立复现或生产 SLO 已达成。本段没有改变技术结论，因而没有扩展 primary 检索或重读全旧论文。

## 精确终点与未读边界

已读到 5385 的正文末尾；**5386 为 `## Review notes`**，其后内容未在本段阅读，也不是待继续的机制正文。结合本 agent 的 K，当前 agent 连续覆盖的实质正文只从原 3970/当前 3970 开始；此前正文未由本 agent 独立全读，不能据此单独授整章或全书通过。root 可按各独立 ownership 的真实证据汇总，不把此 receipt 的无 diff 当成未读部分通过。

## 实盘与保全验证

- 本段无正文 patch；终点实际读取全章 SHA 与字节数，和 K 更正后完全一致：**2,321,887 bytes**，SHA256 **`20d61ce7791a0900e53ce232938ca2b448dc0dfd7a49ceecfe700963a27daa38`**。
- 延用本 agent 已存在的完整修改前快照 `/private/tmp/books-ch24-k-yQv6jP/24-before.md`（2,320,845 bytes，SHA256 `5542721ae83ae7ce84dce3e2bd7ad045246cce0590dbedb8e79afb6ad445c961`）；终点再次撤去 K 的两段新增并还原其唯一引导句，逐字节恢复该快照。L 没有另加正文差异。
- 再次核完整 HTML comment marker 1,407 条与 URL 1,796 条的序列，均与本 agent 修改前快照一致；K 的条件限定与桥段之外无来源或有效正文丢失。
- 终点限定 `git diff --check` 与 receipt 空白检查实际执行；本 receipt 保存后完整读回。没有用字节或 marker 计数替代上述 1,259 行的独立语义实读。

本 receipt 仅承接本 agent K 后的 L 正文段落，不修饰更早轮次的缺失基线，也不授来源全面复核或整章通过。
