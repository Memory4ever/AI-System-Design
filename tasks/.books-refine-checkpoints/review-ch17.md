# Ch17 独立语义实读与窄修

## 范围与独立性

- Owner：`MODEL-TRANSFORMER-LAYER`；仅修改 `books/part-02-model/17-transformer-layer.md` 与本记录，不写相邻章、共享 State、todo 或 plan。
- 已完整读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；仅以 LEARNING_STATE 顶部的 Books 独立复核授权路由本任务，不继承既往作者/复核结论。
- 本轮实际从章首连续读到末行：修改前 1–1408 行，机制正文全部段落、公式、代码示意及章末 Review notes 均读到；notes 仅作来源与边界保全对象，不作为本轮语义通过证据。
- 定点读 Ch16“本章在知识树中的位置”收束、自检与小结，以及 Ch18 章首至 causal objective/词表接口。Ch16 的 `[B,T,d_model]` 回投与本章 Layer 组合、Ch18 的信息可见性/预测目标接手相容；未改相邻章。
- 使用 `using-agent-skills` 的范围/验证纪律与 `documentation-and-adrs` 的 why/边界记录原则；没有引入新结构或 ADR。

## 本轮判断与实际修复

标准链由简单串联的问题进入恒等 residual、逐 token Norm，再到 Post/Pre-Norm、完整 shape 与跨层 Jacobian。原文已经解释 residual 的抵消反例、epsilon、方向性梯度、诊断分工，以及训练/推理状态费用，未为“更现代”删除旧方案。后续层序、跨层读写、多流、执行深度与停止协议已有条件和回退，不重写成架构目录。

实际只修三处机制缺口，并同步开头/小结的措辞：

1. **Norm 计算与训练/推理状态**：补 RMSNorm 的 `sqrt(mean(x²)+epsilon)` 与逐坐标 scale，明确省略减均值不等 LayerNorm；逐 token LN/RMS 的统计由本次输入产生，不因 eval/dropout 关闭而冻结为 running statistics。开头/小结改为“读取或写回状态的尺度”，兼容已讲清的 Pre/Post 放置。
2. **梯度裁剪不直接裁参数位移**：原表把 clipping 写成限制一次 update 的 global norm，改为限制送入 optimizer 的梯度 norm；补 global clipping 公式、普通无动量无 decay SGD 的位移界，以及 Adam moments/预条件/decay 不能直接继承该界。这与原有梯度和 update-to-weight 两类诊断重新闭合。
3. **优化解释补原理而非只列结论/免责声明**：在已有 normalized-gradient 段内补分类样本带标签特征、指数 loss、softmax 加权和 residual 更新之间的代数桥梁；说明此处除以 loss 而非梯度范数/LayerNorm，更新的是 activation 中的任务向量估计，不是前向中改 checkpoint 权重。原受限构造/实际机制的证据边界保留。

## 必要 primary 核验

仅对新增说明定点核验，没有全论文、全版本重审或启动 Research：

- [RMSNorm v1 §4 / Eq4](https://arxiv.org/html/1910.07467v1#S4)：省去均值中心化与 RMS/scale。
- [Layer Normalization 原论文摘要](https://arxiv.org/abs/1607.06450)：同一训练/测试计算与逐时间步统计。
- [PyTorch clipping 官方定义](https://docs.pytorch.org/docs/stable/generated/torch.nn.utils.clip_grad_norm_.html)：裁剪梯度的拼接 norm，并非 optimizer 后的位移；未声称项目使用任何特定版本。
- [2605.06609v1 §3–4.2 / Eq3.1–4.2](https://arxiv.org/html/2605.06609v1#S4.SS2)：context 槽与 theta 槽、特定 attention 参数化、指数 loss 归一更新。未采用其全部训练/泛化证明或重新评价实验。

## 写后实读与验证

- 保存后实际顺读了 Norm 前后、Post/Pre 交接、clipping 表与诊断交接、优化解释及其下一分支，以及章末收束；root 的两处措辞意见已落实并再次读回。
- 与本轮冻结快照相比仅新增必要说明和修改上述三处旧段落（开头判断、控制层表、小结）；其他旧段落仍逐段字节存在。原 31 个 fenced 示例全部保留，158 个 HTML source/semantic markers 全部保留；整段 `## Review notes` 到文件尾字节相同。
- 新增两个 fenced 示例后共有 66 条 fence 边界，配对闭合；8 个本地 Markdown 文件链接缺失 0。新增 primary 链接已实际打开。未把这些机械检查替代前述语义实读。
- `git diff --check -- books/part-02-model/17-transformer-layer.md tasks/.books-refine-checkpoints/review-ch17.md` 通过。
- 数值小核验以三组二维带标签样本比较 `sum p_i*y_i*x_i` 与 `-grad(E)/E`，最大差 `0.0`；`g=[3,4], c=2` 裁剪后 norm `2.0`，普通 SGD 学习率 `0.1` 位移 norm `0.2`。这只是新增代数的检查，不是训练、稳定性或 benchmark 证据。
- 当前环境无 `node`；首次只读校验命令未执行，随后以 Ruby 完成同一检查，没有更改运行环境。

## 保全边界与最终身份

修改前磁盘与本轮快照 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/17-transformer-layer.md` 字节核同，SHA256 为 `1f06988c294043ef44e136eb16c58b216bab03fb049d9d070d34d6c2c6411e31`。本章当前 1430 行，最终 SHA256 为 `e6fa003989452c8c8fbdd3dc9833b1c3c56aa146a42c6f43e3a4322eb093a0ec`。

这是对本轮开始时磁盘内容的窄差额保全：首轮重构前完整原稿已失，不能由现有快照、index 或来源数量声称跨首轮全历史无损。本轮没有删研究段落、来源、notes 或示意代码；未 stage、commit、push，未运行模型训练或部署实验。

本章本轮语义实读及必要窄修完成，没有未读正文停点；不据此宣称全书或全部 primary 事实已重新验收。
