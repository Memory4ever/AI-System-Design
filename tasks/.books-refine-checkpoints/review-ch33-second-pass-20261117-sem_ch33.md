# Ch33 第二轮独立实质语义复核

完成时间：2026-11-17 17:23+08:00。Reviewer：`sem_ch33`。Owner：`TRAIN-GRPO`。

## 范围与实际阅读

本轮先完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，以及 LEARNING_STATE 顶部 Books 授权；未用旧 review 报告或作者收据继承通过结论。

目标为 `books/part-04-training-system/33-grpo.md`。已连续实读正文第1–3946行，末段为“如果问题的主要约束是在线组采样昂贵……”到“不是 GRPO 的下一版本”；真正 `## Review notes` 始于3947行。早期300行/111行两次输出截断，已用190–300及235–255切片补齐缺口，后续小段均无截断，不把目录、链接或脚本当语义实读。章末3947–5270行仅作字节保全，不将其中审阅声明当语义证明。相邻章只核 Ch32、Ch34 的必要开篇、知识交接与小结；早期 tail 命令带出部分邻章来源注，未用作本章通过依据。

正文沿 group baseline/尺度与更新约束 → verifier/measurement/阶段训练 → artifact/teacher/数值身份 → rollout service/staleness → typed trajectory 与部署 controller 推进。核心公式、有限组限制、loss reduction、采样支持和 policy identity 的前置衔接可成立；本轮未为章节长度或名称密度强造结构问题，也未删除有效分支。

## 发现与最小修补

1. 终奖广播的共同系数不等于“各 denoising step 因果贡献相同”，也不意味着早期动作完全得不到信用；同理，团队终奖是合法共同目标，而不是一概不能复制。本轮在900、1997–1998、3226–3227行纠正这条混淆，保留局部 credit 的方差/可分辨性动机。
2. 1234行不再无条件称原 GRPO“更无偏”，而只声明避免新增 prior 失配，保留有限组/std 的原有偏差边界。1940行把正 multiplier 的不翻号限定到 advantage 系数，不承诺共享参数后的实际 token 概率方向。
3. 1561行首次介绍 GSPO 时明确其 ratio 是长度归一的 token-ratio 几何均值，不冒整串 joint importance ratio。3118行把长动作隐式重权限定在 token 等权聚合，保留 action 归约的替代口径。
4. 2086行把 episode 丢失限定为打散时丢 lineage 或在跨步 reward 形成前只留孤立 step；固定 history/advantage/mask/归约下，同一 logical update 的加性 loss 可重排求和。仍保留来源的 episode-preserving sampler；改变 optimizer 边界不获等价保证。
5. 3244、3246行修正 ReMind：训练流中被判掌握的题先入 FIFO 定期 fresh rollout，保留者移出、退化者回队尾；不是先等失败再延迟确认，更不能把 held-out 失败送回训练。3252行相邻 DPH-RL 交接改为“训练前静态支集”与“训练中逐步形成队列”的实际区别。
6. 3804行修正 GoLongRL 的论证对象：逐题 std 会重写难度权，去掉 std 后才暴露高 variance task 的尺度支配；task RMS 是同 task 各题 std 的 RMS，而非原句暗示逐题标准化完全不消尺度。

## 定点 primary 核验及推导边界

- [DIA exact-v1 §IV-B Eqs7–14](https://arxiv.org/html/2609.12245v1)：同一终奖乘各 denoising score 项可得到理想 policy-gradient 表达，并不要求相同因果贡献。
- [DeepSeekMath exact-v1 §4.1.1–4.1.3](https://arxiv.org/html/2402.03300v1)：outcome 模式给所有 token 相同 normalized reward，保留所声明 reduction；没有从这里承诺实际神经概率逐 token 单调。
- [GSPO exact-v1 §4.1 Eq8](https://arxiv.org/html/2507.18071v1)：长度根/平均 log-ratio 的定义。
- [ODYSSE exact-v1 Alg1、§4.2.3–4.3.2](https://arxiv.org/html/2607.25369v1)：先有完整 episode reward/advantage，来源实现保持 episode sampler；本书对固定加性 loss 重排的判断是实现边界推导，不冒来源已运行的优化。
- [Correct-Set Turnover / ReMind exact-v1 §3.3.1–3.3.3](https://arxiv.org/html/2606.03087v1)：queue 明确取 training stream，保存题 ID，fresh rollout；不取最终 holdout。
- [GoLongRL exact-v1 §4.2–4.3 Eqs5–8](https://arxiv.org/html/2605.19577v1)：去逐题分母后的尺度问题、task 内 std RMS 与难度重权分责。

只核这次变更依赖的必要域；未重新研究全章旧论文、遍历全部证明或运行 GPU/RL benchmark，不授实现/收敛/生产性能证明。

## 磁盘基线、实际读回与保全

修改前完整 `cp` 快照：`/private/tmp/ch33-semantic-review.ydrGil/33-grpo.before.md`。

- Before SHA256：`186265a7c5be5278c1dcc8096d339e2425a598c0f655477487cffab44ffc8402`，1,224,031 bytes。
- After SHA256：`ae65c573568e72c9f2457e51fcc8e4a7a572ef258c3b37a23ef78ea8e7e21cbb`，1,225,471 bytes。
- 前后均5270行；只替换14个物理行：900、1234、1561、1940、1997、1998、2086、3118、3226、3227、3244、3246、3252、3804；其余每行完全一致。
- 已实际双侧读取完整 diff、所有受改自然段与前后肩；第二次窄修后重新读取 GSPO 和 ReMind/DPH-RL 连续交接。
- 完整 Review notes 含标题323,081 bytes逐字节相同；所有 HTML evidence markers、标题、Markdown links 和116个围栏边界均保持；14个本地路径引用缺失0，未增加或移除链接。
- `git diff --check -- books/part-04-training-system/33-grpo.md` 通过。未用 Report validator 冒充 Books 语义证明。环境无 `node`，保全机械检查改用只读 Python 比较，未据运行脚本宣布语义通过。

接手时目标已有工作树/索引差额，本轮按实际快照保护，没有重置、stage、commit、push；只改目标章及本记录。没有写共享进度文件、其他章节或恢复 Research。章节复核及本轮差额已完成，可交回目标文件 ownership。
