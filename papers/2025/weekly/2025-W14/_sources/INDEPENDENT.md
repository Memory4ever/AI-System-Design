# W14 独立复核

2026-12-08（北京时间），主协调为本周报告和六处 Books 实写的非作者。首批先校准 [KServe、verl、FlashInfer](FIRST_BATCH.md)，再由周作者按确版证据写作；后批不逐篇重读全部附件。窗 03-30～04-05 的七份 Daily 的窗口、最终状态和 §6 独立验收见 [复用账](DAILY_REUSE.md)。实查 [周源账](WEEKLY_SOURCES.md) 中 GLM/Meta 等在窗目录、具名事件/分发时间、页停止依据及缺失段：历史列表不能被当逐篇全文队列，带时原件、正文、不完整目录的处置不互相替代；新增定点不搬移 Daily 归属。

## 候选证据与关键排除

- 工程四项：复核 KServe rc1 的裸 `HasPrefix`、中间 exact-only 和 stable 的路径边界及测试；verl post0 真实步数、actor/critic 与 loader 顺序及 post1 的 Ulysses 合法整除条件；FlashInfer #991 Hopper 路径、#982 `min(num_sms, tiles)` 的派发上限和 #962 opt-in 路径；Accelerate 1.6.0 的 DP 数据所有权、FSDP2 和 DeepSpeed clipping 差别。不将静态代码当集成测量或部署保证。
- 第一批九篇：EAST §3–4 的 SFT 正样本与 DPO pair、AdaMMS §3/Tables 4–5 的共同来源和 OCR 逆向、Command A §3.4/§4.9–10 的训练证据差额、SkyReels-A2 §3.4 表文不一致、Thinking 的无害格式评估、Web-SSL §2–4 的固定图片池/读出口、Trimmed Llama v1 §3–5 的首次分数及后层缓存、SIMS 的追加算力、FreSca §3–4 的等权及反侧。DataCite arXiv 登记与最早公告边界分别复算，不取后版或官宣先验代替 v1。
- 追加十六篇：对照原 `New` 页的 Chapter-Llama #43、JudgeLRM #30、IGPG #27 解决提交与登记跨天；其余 13 项的确版正文和可见登记按 ID 回查。复算北京 04-01 两项、04-02 八项、04-03 两项、04-04 四项。复核帧预算 F1/CIDEr 反侧、judge 换序非全面改善、小网权重迁移、WikiVideo oracle/ranked、YourBench 56 对与聚合样本的冲突、vsGRPO 的 format/accuracy 分账、视觉 SAE 的重建和可控性、ACTalker 的音频分支、Agent S2 无害评估的故障分解、普通查询命中与意图之差、RIG 的虚拟环境与分项、GeometryCrafter 的 KITTI 反向、VideoScene 的同表动态去噪对照、RISEBench 的人评维度、VerifiAgent 的精确/召回及反馈反向、ScholarCopilot 去参考正文后 Coherence 与其他维度不同。纠正 ACTalker §4 用词：w/o MD 只移除 `mask-drop` 策略，不等于移除区域掩码；修订和同表两列已实查。
- 关键排除：Llama 4 官发的两种日期证据不混用；Rethinking Reflection 最早有界公开为 04-08；SkyReels-A2 只采直接负侧而不采矛盾配方；Safeguarding VLMs 和 GPT-ImgEval 只核防御性用途或黑盒证据是否支持部署/内部结构，不采操作、样本或攻击路径。分层回查 [具名最终处置](LEGACY_DATES.md#最终处置与停止点) 的综述无独立对照、AnimeGamer 的有限试验、Any2Caption 未测等价替换、Nova Act 的短定位与长运行不能相代，以及 vLLM 窗外／TensorRT dev 无确版映射。这些排除原因与 §2、§5 一致。

## Books 实际写后

按 [写前及作者回读](BOOKS_PRE.md) 的落点，从磁盘逐处读实际正文、前后原有段和实际末注。Ch61 路径匹配不是 readiness；Ch29 题级熵不改变金标正例与负例用途；Ch35 已把误泛化的共同架构改为**部分模块有可核对的共同预训练来源**，保留目标角色、未对应参数、测试输入依赖和双向不对称，原 dual-matching 与异步恢复不变；Ch23 区分表示目标、下游适配和图像来源；Ch45 保留首层打分与后层投影前裁剪的成本；Ch24 保留等权分支、FFT 与身份/质量分项，不破原扩散推导。六处实际写后通过；未把报告作者回读当独立 POST。
