# 2023-12-19 Daily：追加主题、早稿和 demo 状态独立校准

复核者：主对话，非日报作者。范围限 12-18 BJT 的 [追加待筛](ADMISSION_HANDOFF.md#主题补筛系统评价与多模态) 与 [智谱状态差异](ADMISSION_HANDOFF.md#智谱当窗日切和示例状态合同)。本记录不是日签，未推进其它已有证据层。

- **N53 chiplets 隔离。** [精确 v1](https://arxiv.org/abs/2312.09401v1) 完整题摘指四 chiplets 的 GPT-2 和 ResNet50 调度，明确 AICS '23 poster abstract。[IBM 同期名单](https://www.zurich.ibm.com/pdf/thinklab/AICS2023_Posters.pdf) 可取回实际 PDF，定位同题展示；缺早版正文不能确认实质差额。只记录当前 arXiv 公告和早期活动，不采用为新的增量，需带日海报/摘要正文或可分辨新的 arXiv 对照才定点复查。不把缺证写零。
- **N163 层次属性 probe，准入。** [原题摘](https://arxiv.org/abs/2312.09670v1) 新增祖先、兄弟等结构性质的评价，不等价于二元 hypernym probe。可核不同层次属性与 taxonomy reconstruction、发现 hypernym、阅读迁移；原摘亦说明迁移不系统，不能从 probe 表现签源模型所有语义可读。
- **N207 DreamTalk，限定准入。** [原题摘](https://arxiv.org/abs/2312.09767v1) 用语音条件承担口型驱动及可选的风格预测，参考视频可省不等于不需训练或音频天然决定唯一表情。只核直接的受控视觉和音视频对齐评价、条件预测失败；不将合成身份用于冒充、不能由分数认物理/真实说话者。
- **N315 Movement Primitive Diffusion，试验范围须窄。** [精确题摘](https://arxiv.org/abs/2312.10008v1)以临床辅助研究为引子，只有在确版非临床桌面任务能独立支持“预测运动基系数再还原、与逐步动作直接生成分开”时列通用机器人机制。不得采用医疗流程、实机操作建议或临床安全；若证据不可分则按项目范围退出，不能借机器人字样收入行业任务。
- **ChatGLM3 #615，限定准入。** [原 PR](https://github.com/zai-org/ChatGLM3/pull/615) 实得网页，`createdTime` 08:12:17Z、当次主线事件 08:13:23Z。直接读 [dc6b8ceb6 diff](https://github.com/zai-org/ChatGLM3/commit/dc6b8ceb6.patch)：三个 Streamlit demo 共用 `st.session_state.chat_history`，但各处仍在空输入且非 retry 时重置；主 `main.py` 此更新只挪导入、把另一个重复惩罚默认值从 1.2 改 1.1。对照保“状态键相同”和“切换后确实不中断”的区别；只审单会话试验入口、刷新/重试上下文与 reset，不授跨用户实况或安全结论，未执行演示或工具。实际两种行为可在同 patch 互相影响，不把参数默认调整归因于同一延续规则。倾向版本信息，不重复书稿的通用 session ownership。

N18/N304 的通用 C dataflow 和 LLVM 配置不据标题扩为模型执行证据；N24/N50 是控制应用特例，N234 是情绪语料，N261 并非 Transformer expert。R455、R534、R581 不从替换段再计首发，此次只消费现有[核对](REVISION_NOTES.md)，不推广其配置或撤回影响到不同家族。
