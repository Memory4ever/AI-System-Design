# 2023-12-07 Daily：机构、Cross 与 Replace 续查

来源窗仅北京时间 2023-12-06，即 UTC `[2023-12-05T16:00Z, 2023-12-06T16:00Z)`。本文件是作者追加准入与排除，不是独立校准或完整覆盖声明。

## 机构恢复尝试

- **OpenAI**：[官方 RSS](https://openai.com/news/rss.xml) XML 实析带时区 1,451 条，本窗无条目；窗前近邻是 11-29 08:00Z 人事稿，窗后是 12-13 08:00Z Axel Springer。同期精确 `/research/` CDX 查询超时；RSS 不能结清选择性 Research 分支。**Anthropic**：同期 `/research`、`/news` 精确 CDX 单次 8 秒均超时；已找到的 Claude 2.1 官文保留，不用迁站目录证零。**Meta**：`ai.meta.com/research/` 精确 CDX 回临时离线 503；[Imagine 官方公告](https://about.fb.com/news/2023/12/meta-ai-updates/)已定窗外，只覆盖一条，不代当期 Research。恢复条件是这些机构可读的当日／近邻齐全索引，或带可信时钟及实际载荷的具名官方材料。
- **DeepMind**：[官方现行研究索引 p.8](https://deepmind.google/research/publications/page/8/)有四个 12-06 日标。MingOfficial 的历史语料任务范围外；SEAHORSE 的[早版 2305.13194](https://arxiv.org/abs/2305.13194)已见六种语言、多轴人工摘要评级，不用月底 [EMNLP 条目](https://aclanthology.org/2023.emnlp-main.584/)重算该机制；[空间介词条目](https://aclanthology.org/2023.emnlp-main.1015/)会议页只标月，未证当窗新版本公开；[Concordia](https://deepmind.google/research/publications/64717/)现链 [2312.03664v1](https://arxiv.org/abs/2312.03664v1)，该 v1 本身到 12-06 18:33:50Z 才提交，单是提交已经超过右界。现行索引的日标不是更早可读制品的时钟；若有确版作者页面、会议稿或可重放发布，定点重判，不移动已有事件。Gemini、AlphaCode 2 和 TPU v5p 仍按原官方事件分别处理。
- **DeepSeek**：官方 [LLM `81cc42c`](https://github.com/deepseek-ai/DeepSeek-LLM/commit/81cc42c68969ef588a323efc4fb7ab307efe03f5)、[Coder `791c8e2`](https://github.com/deepseek-ai/DeepSeek-Coder/commit/791c8e2c2c5f89032041010efa60776eb4306d58) 只改 README 引用署名；[Coder `9227359`](https://github.com/deepseek-ai/DeepSeek-Coder/commit/9227359e3462c21495da3d0a2093c217a7848ef4) 只重排支持语言。三条都是具名仓库的提交元数据，不拿它当官网历史覆盖或模型新发布；官网精确 CDX 超时。
- **Z.ai 正向、待窄校准**：[ChatGLM3 #526](https://github.com/THUDM/ChatGLM3/pull/526/files) 官方合并事件 02:32:30Z（10:32:30 BJT），同窗 [#547](https://github.com/THUDM/ChatGLM3/pull/547/files) 09:05:15Z（17:05:15 BJT）。实查两个 PR 的可见补丁：早稿把普通文本下发和工具分支分开，工具匹配只是基于样例名称的启发式，暂存完成文本再解析，执行之后另外生成流式回复；晚稿去掉内建派发，工具返回为空占位，另让带 prefix checkpoint 的本地演示客户端以新增环境配置替代写死的 128，默认仍 128。拟仅审 **客户端看到的流式答复、工具参数完成、工具执行与终验的边界**，不按两个模型发布计、不证明流式传参、自动授权、正确性或性能；prefix 配置单独只为版本兼容事实，不计贡献。旧 Research 精确 CDX HTTP 200 空数组；具名 CogVLM 同窗仓库接口无记录，均不代表全部智谱来源。
- **Moonshot、MiniMax、文心**：`platform.kimi.com/blog`、`www.minimax.io/blog`、`ernie.baidu.com/blog/zh/` 的同期精确 CDX 各实返 HTTP 200 空数组；具名 Kimi-K2 现仓的同窗查询也为空。只记回放缺口，不当历史全覆盖。千帆历史变更表和 Seed 2023 API 继续按 [先前实际返回](DISCOVERY.md#机构定点续查) 保留；有同期官方历史索引或可定日原件才补足。混元未访问。

## Cross 主题筛选

[实际早榜](https://web.archive.org/web/20231206043253id_/https://arxiv.org/list/cs/new)与[右缘实榜](https://web.archive.org/web/20231206151716id_/https://arxiv.org/list/cs/new)的 Cross #365–407 一致。43 项过题名；再核 #366/374/378/379/381/383/391/394/396/400/401/402/407 的题摘。下表 DOI 时钟是登记阳性对照，不单凭 Cross 栏标题当首发。按工作日常规时刻和各自 v1 历史，名义公告均为 12-06 01:00Z（#374 比周一 14:00 ET 截止晚 7 秒）。不据此宣称站外首发。

| 位置 / 精确版 | v1 投稿 UTC / DataCite 登记 12-06 UTC | 作者追加准入 |
| --- | --- | --- |
| #374 [ALEXR](https://arxiv.org/abs/2312.02277v1) | 12-04 19:00:07 / [02:15:53](https://api.datacite.org/dois/10.48550/arXiv.2312.02277) | 拟窄入：有限和耦合复合目标以块坐标对偶与近端原变量作单环求解；比较凸、不光滑假设内的复杂度，不外推一般非凸 RL。 |
| #381 [Harmonizing Global Voices](https://arxiv.org/abs/2312.02401v1) | 12-05 00:11:09 / [02:18:50](https://api.datacite.org/dois/10.48550/arXiv.2312.02401) | 拟窄入：有跨地区定义时保留人工偏好与判违规的分母；只作防御评价。需核地区数据、政策一致性及对照，不能把地区差异推出系统安全。 |
| #383 [Stochastic ZCBF](https://arxiv.org/abs/2312.02430v1) | 12-05 02:14:51 / [02:19:30](https://api.datacite.org/dois/10.48550/arXiv.2312.02430) | 排除：随机控制模型的概率一证明修复，未连接本项目的模型评价或运行时反馈机制；不把形式反例泛化为部署判断。 |
| #391 [Accelerating Learnt Video Codecs](https://arxiv.org/abs/2312.02605v1) | 12-05 09:26:09 / [02:23:39](https://api.datacite.org/dois/10.48550/arXiv.2312.02605) | 拟窄入：对照零梯度代理和梯度衰减，用自适应逐层蒸馏调学习式视频解码器的稀疏度；详情需分开 MAC、时钟和 BD-PSNR，非 VLM tokenizer/生成 VAE。 |
| #396 [C3](https://arxiv.org/abs/2312.02753v1) | 12-05 13:28:59 / [02:27:06](https://api.datacite.org/dois/10.48550/arXiv.2312.02753) | 拟窄入：逐样本拟合把成本从共享大解码器挪到编码端；需比较率失真、明确实际编码预算及不同工作点，不从 MAC 推延迟。 |
| #400 [Asynchronous SA](https://arxiv.org/abs/2312.02828v1) | 12-05 15:22:39 / [02:28:49](https://api.datacite.org/dois/10.48550/arXiv.2312.02828) | 暂不准入：给含偏/方差无全局上界的异步随机逼近和步长结论；题摘未显示训练系统中的适用条件或特定决策，不能代 Adam、流水线或任意硬件训练稳定性。 |

其它代表排除：#366 旧论文交叉加入；#378 主要解释认知任务状态概念；#379 图网络的稳定性与表达权衡，不广推 Transformer/MoE；#394 为特定语音增强移植 Heun 解算器，当前不见超出任务的独立设计变化；#401 只涉指定变分族的优化，#402、#407 未见可辨的通用模型机制。这里只限定主题，不声称通读其他学科原件。

## Replace 首组确版

Replace #408–627 先过 220 项题名，再核下列父子；父子 PDF 同向差分用于定位，不以相似率或页数作判断。拟有实质差额的送非作者局部校准，不把父版贡献或子版提交日新增为本窗候选。

| 位置 / 父子 | 初步差额及继续条件 |
| --- | --- |
| #441 Balance Sparse [v1](https://arxiv.org/pdf/2301.03573v1) → [v2](https://arxiv.org/pdf/2301.03573v2) | 拟窄入：v1 §6.4 已有对 Adam，v2 不是首次展示该对照；v2 §B.12 明增平滑系数调参，需只核在不同预算/稀疏度下是否改变选择。 |
| #475 Shifted Diffusion Steps [v3](https://arxiv.org/pdf/2305.15583v3) → [v4](https://arxiv.org/pdf/2305.15583v4) | 拟窄入：v4 T7 新 precision/recall 及 §J.2 搜索窗推导；验证压缩步数是否主要改变覆盖而不是精准，原时间步移位算法不重计。 |
| #528 LongLoRA [v1](https://arxiv.org/pdf/2309.12307v1) → [v2](https://arxiv.org/pdf/2309.12307v2) | 拟窄入：v1 已有 8192 的组大小消融，v2 才加入 16384 的同类切片、passkey 的 32K 训练外位置插值对照及训练硬件开销表；不把检索正确率当一般可用上下文。 |
| #602 DMD [v2](https://arxiv.org/pdf/2311.18828v2) → [v3](https://arxiv.org/pdf/2311.18828v3) | 初判只见排版差异，已被[独立 PDF/HTML 对读](FINAL_REVIEW_SAMPLING.md#602-dmd-v2-到-v3实际-eq-8-勘误不能当排版删除)推翻：Eq. 8 的分子分母交换，按重要修订仅报公式勘误。 |
| #605 PipeOptim [v1](https://arxiv.org/pdf/2312.00839v1) → [v2](https://arxiv.org/pdf/2312.00839v2) | 既有 weight prediction、模型组与例示分数不是新增；v2 补 SGD-M/AdamW/Adam 运行设置、复现实验代码与 1F1B 控制叙述。目前仅版本事实；若实际图表差分出现此前测点没有的反侧才重开，不把代码链接作新结果。 |
| #627 Competition-Level [v1](https://arxiv.org/pdf/2312.02143v1) → [v2](https://arxiv.org/pdf/2312.02143v2) | 近邻对照已核差分，无实质；保留前窗 v1 证据，不在本窗重算。 |

明确可续：#497 Statler v2→v3、#526 Multimodal Forgetting v3→v4、#538 LATS v1→v2、#607 Nash LFHF v1→v2 已定位版本，未把同批的其它文章或下一日 v3 判断套过来；补原件与有辨别力的正、反差额，再处理相应准入。第二轮 New 与本轮 Cross、机构需实际非作者校准后再深化，不等待其余独立来源。
