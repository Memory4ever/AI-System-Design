# Ch27 独立语义实读 receipt：课程与覆盖

## 范围与真实停点

- Owner：`TRAIN-DATA`；只写 `books/part-04-training-system/27-data.md` 与本 receipt，不写共享索引、todo、plan、LEARNING_STATE 或 Research。
- 已完整加载 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 和 LEARNING_STATE 顶部 Books 授权；Research 仍暂停。
- 连续完整实读：修改前第1263–1580行，`从可验证样本到课程与覆盖` 全部自然大节；修改后第1263–1593行。包含解答分解、监督粒度、失败驱动、真实设备与仓库环境、policy-relative 难度、coverage/数据压缩、机器人轨迹与双重权威。
- 必要交接：Ch27 开篇及紧邻前节/后节入口、Ch26 正文收尾、Ch28 开篇。下一个尚未完整语义实读的自然大节是当前第1594行 `去重为什么改变梯度而不只是节省磁盘`；读取其开头作交接不授该节通过。
- 未读取 todo、作者记录或其他本轮语义复核 receipt。曾误用 Ch26 `tail` 读到该章旧 Daily Review notes；立即改为正文定位，未采用其中的任何通过结论。本段结论来自本章正文实读，不继承首轮通过。
- 本 receipt 只覆盖上述连续区间，不授 Ch27 全章、全书或全旧论文重新审计通过。

## 推理与保全检查

正文由“样本可验证不等于当前可学”进入课程，再由失败诊断扩大到可重放环境，继而区分内容/表示/环境覆盖，最后回到任务提案与 verifier/curriculum 的分责。解题分解与直接分配、固定课程与在线反馈、静态数据与真实设备、真实轨迹与派生轨迹均保留共存条件，没有把后者写成全面替代。

逐段检查了机制的输入/输出、代理与真值、生成/选择/更新/验收权限、成本与 failure mode。原有强弱 teacher、错误代理、源代码 reference、环境测试、joint geometry、primitive/transition、retarget 与 terminal verifier 的受限论证仍保留；未把末端成功、覆盖计数或小文件提升为全链路正确性。未新增 benchmark、训练结果或论文普遍性结论。

具体修补：

1. 将“同组 reward 相同则没有训练信号”限定到终局对错奖励的组相对估计，说明中心化差为零与分母退化；不推出 SFT/过程监督无价值，也不推出 KL 等其它项不更新，并交接 Ch33 owner。
2. 将配额“保持输入边际”收窄为分桶后、受取整与支持约束的近似匹配，不许读成连续分布保证。
3. 为真实 coreset 选择与合成 dataset distillation 补必要概念前置，并以小标题明确压缩预算分支及返回采集前覆盖反馈的交接；保留原全部案例与限定。
4. 区分图文检索 pair 总预算与分类 IPC（每类图像数），修正原“IPC个样本”的计量误导；原 hard/soft teacher 协议与反侧证据未删。

## 定点 primary 核验

- [DeepSeekMath exact-v1 §4.1.1–4.1.3](https://arxiv.org/html/2402.03300v1#S4.SS1.SSS2)：终局奖励按同题组均值/标准差归一，过程监督为不同消费路径；本次只用以收窄组相对信号的适用域，不复核全部 RL 实验。
- [CRAFT exact-v1 §3.1–3.2，Eq.3–6](https://arxiv.org/html/2604.22693v1#S3)：离散 source bucket 配额与取整近似，不据此追认连续 KL 的完整证明或原完整执行 recipe。
- [Multimodal Distribution Matching exact-v1 §2、§4、S3.5](https://arxiv.org/html/2605.23482v1#S2)：真实子集与合成集分支，检索比较按100/200/500 pairs预算；没有为该检索设置添加分类 IPC。
- [Rethinking Dataset Distillation exact-v1 §2](https://arxiv.org/html/2606.18209v1#S2)：IPC 为 images per class；仅核定义和评价资产分责，不重审全部旧实验。

## 实际保存、双侧读回与机械 QA

- 修改前全章快照：`/private/tmp/ch27-d-semantic-W7tnAv/27-data.md`，655094 bytes，SHA256 `63838a5622bfad7294f00363cf8387e5983a4f1eb78b0604acfedc4cb4a98ecb`，复制后与磁盘原稿核同。
- 当前全章：656644 bytes，SHA256 `1964eade59239f4141d5a030a54ee9721f116eb5e41ee6022f7835cab83505f5`（仅此时刻磁盘身份，后续其他授权修改会变化）。
- 完整区间修改前55332 bytes，SHA256 `ee98f8586f5cae3941de281d6f715bdf95ae56aaf103f30e99beea2ae67af2cd`；修改后56882 bytes，SHA256 `ceff718beb1be74cc55d14a63556ccb5f0e637978ea3a71f66d531663719b8cc`。
- 已实际读取 snapshot→磁盘全部 diff 的删除侧和新增侧，再读保存后的改动及前后连续正文；确认修补保留全部机制案例、限制、反侧与费用，仅收窄边界/补前置，未靠 marker 数量冒称语义无损。
- 区间外前缀339990 bytes、后缀259772 bytes 与快照逐字节一致。
- 全章416条 HTML comments（含 source-family/semantic-body-binding）内容与顺序完全相同；旧 Markdown links 无缺失，新增2条 primary 链接及 Ch33 本地链接，Ch33 文件实际存在；新增 primary 页面均已打开核正文。
- 全章代码围栏配对；限定 `git diff --check -- books/part-04-training-system/27-data.md` exit0。新 receipt 的 no-index whitespace check 另在保存后执行。
- 启动时 Ch27 已为 `MM`，保留既有 worktree/index；未 stage、commit、push，不进行破坏性 Git 操作。
