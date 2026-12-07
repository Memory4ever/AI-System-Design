# Ch26 第二轮独立语义复核：连续段 B

## 范围与真实停点

本轮仅写 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md` 的指定连续段与本收据。先完整加载 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，以及 LEARNING_STATE 顶部 Books 授权；未读旧作者/其他 reviewer 收据、todo 或 plan 的结论。只读相邻章交接：Ch25 末尾知识归属与收束、Ch27 开头数据生产边界；不写邻章或共享状态，不恢复 Research。

真实连续实读：写前原第267–908行，写后当前第267–935行。不是按 source 注或固定行数停止；逐段读完以下六个完整自然单元，并以后一节开头检查交接：

1. **多执行器共享条件，不等于共享物理时钟**：共享条件、两路生成、梯度 stop 边、跨本体 mask 与实际 base/arm 命令和时钟分别验收；padding 与 attained state 不能替命令。保留单本体/显式协调及控制器回退。
2. **坐标系归一化是 Representation 到 Action Schema 的桥**：从显式坐标和历史 anchor，顺读 pointmap、multi-frame、标定、局部 frame/群变换、观察采样测度、触觉输入/人机输出及相机安装/采集分支。检查几何变换、传感证据、条件生成和执行许可没有互相偷换；旋转噪声、深度/单位与标定限制仍保留。
3. **几何先验如何进入表示、监督与动作读口**：连续读完 learned geometry 融合、辅助深度/teacher、空间瓶颈与读取/剪枝、主动观察/虚拟视图、clutter 的物理/视觉干预、地图/目标接口、接触关系与跨本体 codec、归一统计/联合误差及 expert 路由。比较的是各信息在何处生产、训练/部署由谁消费，不把全部分支写成后一方案必然替代前一方案；原生 RGB、native action、显式几何和目标本体示教仍有成立条件。
4. **Privileged 3D Teacher 可以留在训练期，不能冒充运行时观测**：从训练 target、额外训练输入到部署预测条件逐段核验；future/video latent、risk 图、偏好和 learned source prior 不成为新真实观察。保留额外训练、在线 prior 计算、ground-truth/predicted consumer 失配与各自回退。
5. **闭环中的候选修正与执行交接**：从同 phase 的候选选择、语言干预、导数/残差与 MPC，到 guard prefix/tail、延迟训练/重参数、反演接续、多速率 buffer、异步校正、分层导航与探索约束逐段连续读完。已执行动作、旧候选和新观察分责；均值吞吐/速率不当尾 deadline，平滑不替安全。
6. **Hierarchical Generative Planner 要把 Subgoal 与低层轨迹分权**：从高低层生成、未来 hidden、计划/失败评价、controller-aware 抽象、图像目标/接触代价、多机器人共生成，到 meta-action、latent plan 和 soft-token consumer 连续读完。候选目标、低层轨迹与真实 action commit 仍独立；文字/latent 可读性不作 faithful 推理或物理成功的证明。

**下一实际正文标题：当前第936行 `## 从模块化机器人到 VLA`（写前原909行）。** 只读了其开头作为双侧交接，不将该新单元记作完成。真正的 `## Review notes` 在写后第3837行；本轮没有读到正文末尾，不授全章通过。后续须从该实际标题继续，而不是从章末来源注反推正文完成。

## 具体问题与最小修补

本轮只修两项前置/推导缺口，无整体搬运或删节：

- **位姿与变换方向缺少可操作前置。** 原段直接调用 SE(2)/SE(3)、robot/ego frame 和历史 anchor，却没有解释位姿所含自由度及变换方向。补平面/三维位姿含义，统一 `T_{A←B}` 的方向，给出点变换与复合式；在原历史 waypoint 段后补 anchor→world→current 的齐次变换和“已走0.5米、旧前方1米只剩0.5米”的静态算例。连接了数学、标定、延迟错位与多走 failure mode；明确不更新动态障碍、不消除 odometry 误差、不签可达/安全。
- **协方差结论缺少变量与标量适用域。** 原正/负相关结论方向正确，但 `p/v/H` 未定义，读者可能直接当任意向量关系。补同一轴、正预测时长、估计误差和 `Var(ε_p + Hε_v)` 的交叉项，并明确多维需相应协方差矩阵；原联合校准费用、95% 单模块 coverage 不能推出闭环风险及受控模拟边界全部保留。

新增/改述技术只定点核以下 primary material，没有全面重审旧论文/版本或补完整执行 recipe：

- [Modern Robotics 作者课程 §3.3.1](https://modernrobotics.northwestern.edu/nu-gm-book-resource/3-3-1-homogeneous-transformation-matrices/)：SE(3)、刚体变换、坐标转换与复合约定。
- [AsyncShield exact-v1 §III-A Eq.(1)](https://arxiv.org/html/2604.24086v1#S3.SS1)：历史 anchor 经 world 到当前 ego 的重投影；原文关于漂移/安全的强措辞未提升为本章保证。
- [Marginal Calibration Does Not Compose exact-v1 §II Eq.(1)–(4)](https://arxiv.org/html/2609.23731v1#S2)：同轴恒速预测误差、边际方差与交叉协方差项。

两个 arXiv 新链接的 HTML fragment `S3.SS1`、`S2` 均在原网页中实际核存在；Modern Robotics 页面实际打开。未更改已有来源/语义 binding 标记。

## 保存、保全与 QA

写前快照：`/private/tmp/books-review-ch26b-20261117-iwYNrK/26-before.md`。本轮所有正文改动由 apply_patch 完成；未 stage、commit、push。

- 写前：1,649,366 bytes，SHA256 `a0433239288b5f7eb8c88aa0ef40223650f400db77a809d225bb021e34d5aaf3`。
- 写后：1,651,794 bytes，SHA256 `3cb1e5f7f088783bfa0c4836b030168bb550e1963119dbf2c427ffee54039abc`；净增加2,428 bytes、27行。
- 原267行前 prefix：76,828 bytes，SHA256 `130e48b0f3558f0c3dcdc92f15981e34b9499da4bb8e0c2e125e213e0a8a590e`，写前后逐字节相同。
- 原909行起 suffix（含未审正文与全部 Review notes）：1,345,393 bytes，SHA256 `471629084ffa917d513ab985489fde436136c85d3243db8176908b46a498091d`，写前后逐字节相同。
- `/private/tmp/books-review-ch26b-20261117-iwYNrK/verify.mjs` 实际通过：只移除本轮新增的四组文字/公式并接回被拆开的旧段，即精确重建完整写前文件；不是以行数/字数接近代替保全。原972个 source-family/semantic-body-binding 标记完整同序、零改动。旧机制、反例、数值、来源和适用条件没有删除。
- 实际读回全量本轮 diff，并读回每处新文字/公式及两侧旧正文；末尾新旧单元交接也已读回。Markdown code/math fences 成对检查通过。此机械检查不替代上述语义实读。
- 本章和本收据范围的 `git diff --check` 与 `git diff --cached --check` 均实际通过；仓库已有 MM 状态未清理，不称全仓 clean。原 staged blob 为 `9ee2a7b4efaed11e98a7a4417f29dad1b80023d1`，未操作 index。
- shell 无 `node` 可执行文件，未据失败假称 QA 通过；随后由可用 Node REPL 实际执行同一验证脚本并得到上述精确结果。未安装依赖或扩展到 CI/代码测试。

复核技能仅用于独立问题识别、保守 scope 与验证；Books 语义验收仍由本项目规则决定，不套用代码交付模板。
