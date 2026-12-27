# 2023-07-26：首批非作者校准

复核者：主协调，非 07-26 作者。核 [前榜](https://web.archive.org/web/20230725000021id_/https://arxiv.org/list/cs/new)、[当期原榜](https://web.archive.org/web/20230725011952id_/https://arxiv.org/list/cs/new) 和 [窗内末榜](https://web.archive.org/web/20230725154720id_/https://arxiv.org/list/cs/new)，实际 433/913/913。下列七项只在当期与末榜同位。已读确版 PDF 的必要页与界；不以登记时间当首发时刻，不代后批或 Books 写前。

- **#76 [BLINDER v1](https://arxiv.org/pdf/2307.11922v1#page=6)，6 分。** 先有环境结构化事实，再按已知任务选择送给 actor 的字段，不是从模糊场景凭空获得真实状态。Fig.3/4 比完整、提示生成与手工信息，局部成功不授权真实环境或一般感知正确性。状态开始已给、训练选择器和 actor 互动有成本。
- **#180 [Rail-only v1](https://arxiv.org/pdf/2307.12169v1#page=4)，7 分。** Fig.3 的跨域演算依目标 DP/MP 流量矩阵，§3.1 将高带宽 domain 内业务与跨域 rail 分开；Fig.7/8 是 GH200 参数的模型分析（例如 16K/32K/64K GPU、模型和 batch/tokens 依设定），并非真实万卡压测。Table 2 的 37–75% 是所列 radix 下交换机/收发器估算，不含整集群成本，不由训练推出 Serving 或故障保证。
- **#263 [ResShift v1](https://arxiv.org/pdf/2307.12348v1#page=7)，6 分。** 扩散状态朝低分辨率端迁移 residual，用路径缩短采样而非只抽掉 baseline 步。Table 2 0.105s / LPIPS .231 / CLIPIQA .592，与 LDM-20 .102s / .269 / .512 或 LDM-1000 4.171s / .248 / .636，排序不是全胜。正文有全优叙述不能盖过 CLIPIQA 表值；注意看运行条件及等质量不存在的边界。
- **#269 [ICL Label Relationships v1](https://arxiv.org/pdf/2307.12375v1#page=5)，6 分。** §4–7 分标签关系、对数似然与熵，翻转不只检验答案准确率。翻转上更低熵不推出更正确，结果限固定模型、任务、示例和提示；不从没有权重更新推出都不学习。
- **#495 [RLCD v1](https://arxiv.org/pdf/2307.12950v1#page=6)，6 分。** 对比条件生成同问题偏好对，把标签赋予与事后排序分开；表中的 7B/30B 指**造数据模型**，被对齐底座都是 LLaMA-7B。只取普通帮助性、故事大纲对照；Table 2 是人工偏好强度归一，非正确率或两边成功率，模型裁判另表。成对生成、偏好训练和独立评价都要计费。
- **#505 [RippleEdits v1](https://arxiv.org/pdf/2307.12976v1#page=8)，6 分。** Table 2 §5.1 的分母只含成功触发编辑的案例，并再筛此前答对的查询；分项后效不能用作整批编辑成功率。图关系约定的是预期变化，不自证参数内部知识图。IKE 输入记忆和参数改动非同执行路径，勿归因到单一模型更新。
- **#508 [3D-LLM v1](https://arxiv.org/pdf/2307.12981v1#page=8)，6 分。** 多视图抽表示、空间位置 token 和语言适配是不同职责。ScanQA Table 1/2 分 validation/test，与其他持内技能再分；BLEU/CIDEr 不是坐标精度，也不是实际动态执行。若采用数字以表内同分割差额为准，不沿用笼统百分比；用户提供的 3D 输入质量和教师数据成本不能省略。

抽验 #44 的 LayoutXLM 具体文档应用、#497 Alignment 调研题摘，排除理由成立，不用身份或难度代判机制。现版本未核任意外挂实现；书稿及整日候选表不在此回执签收范围。
