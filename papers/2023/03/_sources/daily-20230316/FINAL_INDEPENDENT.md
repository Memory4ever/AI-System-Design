# 2023-03-16 Daily：日级独立终审

复核者：主线程，非本日报作者。按北京时间 03-15 的[实际报告](../../16/README.md)、[发现与源端停止位置](DISCOVERY.md)，复用[独立准入](ADMISSION_OPENAI_NEW_INDEPENDENT.md)与[确版修订和撤回](ADMISSION_REPLACE_INDEPENDENT.md)。只展开普通模型机制、系统取舍和受控评价。

- 历史 GPT-4 确版资料只消费 §3：小尺度独立代码损失拟合不消费主运行中途数据，但预测不一律是在启动前；HumanEval 的 23 道第三易组与 `-mean log pass rate` 分母正确，最容易组低于预测，不把最后程序成功率等同可预测损失。Ch7 現有可检验外推边界足够；不读受限评估。
- CKTF v1 Table 1 的三列聚合对应同教师/同学生，75.89 是复合而非仅原 KD。Query2doc v1 Table 4 三种词面输入 51.2、48.7、66.2，Table 6 的检索计时另分生成开销；Ch76 不把合成 query 当事实来源。3D-aware Text-to-3D v1 Tables 1–2 的 COLMAP 代理与 102 人偏好分开；Sparse Latent Point Diffusion v1 §§3/5 的 1-NN/MMD/COV 依基于相同 2048 点取样，不验证网格闭合或成本。
- MetaMixer v1 Table 4 的 77.94/77.88 是集成反侧，单网均值趋势各自保留。教育代码选择题 v1 Table 2 的 134/172、53/110 均是作者聚合且人口不同；不推运行正确。TIME v1 Table 2 的三类评价方向与实表一致且没有忽略 specificity 受损。LayoutDM v1 Table 4 的 FID 恶化而 alignment 反向、DAM-VP v1 Table 3 的两类任务幅度均保留；不从有限结果宣称直接可部署。
- SUREALM v2 的 50K Table 3 对父版 30K 是不同工作点，采用同初始化的反侧且另报模型大小。SuS-X v2 Table 12 与 14 分开固定配置质量、支持集准备和线上读出。ToM v5 只消费作者对一处输入空格导致的原结论纠正，不复写输入或做通用能力判断。eDiff-I、LLM-GROP 所列确版原表和正文未新增，不能因版号回报；#289 撤回不提供正面证据。
- 实际 Wed arXiv 三段共 589，为发现边界；DataCite 791 只作登记补证。首批准入已分层核宽榜排除及重要取舍；另对旧 Blog 的病理和 Newsroom 应用宣传只采用排除身份。FAIR 同窗捕获显示未来日期，下一页又早于本窗，不能扩大 coverage；OpenAI 两份实际首屏与历史正文无矛盾。Claude 同窗产品发布排除不等不存在；Google/机构无法还原的目录列作外部保留，Hunyuan 未访问。未有待落 Books 改动。

结论：通过。将实际源端停止位置同步到日报 §2，将 §5 仅保留具名、无证据权限且可定点恢复的外部缺口，状态可改为完成；不能以本回执证明来源无遗漏。
