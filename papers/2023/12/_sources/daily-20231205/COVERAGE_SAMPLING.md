# 2023-12-05 Daily：独立机构覆盖抽核

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`，非本日报作者。来源窗 2023-12-04 BJT，右界 12-04 16:00Z。只抽核具名边界，不代替日级签收。

- **Meta / FAIR**：[08:40:08Z](https://web.archive.org/web/20231204084008id_/https://research.facebook.com/) 和 [13:59:14Z](https://web.archive.org/web/20231204135914id_/https://research.facebook.com/) 实际重放均 HTTP 200，分别 79,955 / 80,848 bytes，均为 `Meta Research`。独立解析链接，两次各有 42 个闭合的锚链接，忽略查询串和路径尾斜杠后没有新的具名可见链接，均可见旧 LLaMA 和旧新闻入口；右侧不再是原记录的 429，但仍不是逐日发表档，不能推出本窗全机构零项。[机构原停点](INSTITUTIONS.md#历史入口续查与停点)需写明较晚回放已恢复，而待取得的是可枚举同期 Research 或可确日的具名正文。
- **OpenAI / Anthropic**：[OpenAI 20:13:22Z 重放](https://web.archive.org/web/20231204201322id_/https://openai.com/research) 复现 HTTP 200、331,354 bytes、实际标题 `Research index`，抓取时刻在窗后且不是逐日档。[Anthropic exact CDX 官方旧路径](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20231202&to=20231207&output=json&filter=statuscode%3A200) 复取 200、空数组。两者不足以覆盖历史独立公布通道。
- **Seed**：同一 [2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 分别发送 `x-tt-locale: US`、`CN`，均 HTTP 200。US 有 11 项、`total=12`、无下一页；CN 返回 `total=12`、无下一页，缺整个 `sub_article_list`。这是对象缺口，不是零命中。原件只补 CN 的实际返回形态；PixelLM 日期继续依既有归属证据，不由目录另计。

其余机构及既有定点修订不重复搜。抽核未恢复暂停来源，未修改 Books 或日报。

## 未重计的具名 Replace

[同期榜号](REVISION_DISCOVERY.md)的四对 arXiv 精确 HTML 均实取 200，核页头和正文结构；以下是本窗实际变动，不把提交日当公告日。

- #540 Beta Diffusion [v2](https://arxiv.org/html/2309.07867v2) / [v3](https://arxiv.org/html/2309.07867v3)：去掉版头后，抽取至参考文献前的 129 个标题、段落和可读表/图注块同序。不称图像像素或 PDF 同一。
- #562 Llemma [v1](https://arxiv.org/html/2310.10631v1#S3.T4) / [v2](https://arxiv.org/html/2310.10631v2#S3.T4)：COPRA 行仍 23.36%，`1×60` 改脚注，最多 60 次采样不等同别行的 best-first 次数；保评价口径纠正，不生新成绩或同预算优越结论。
- #563 In-Context Pretraining [v3](https://arxiv.org/html/2310.10638v3#S3) / [v4](https://arxiv.org/html/2310.10638v4#S3)：原有分批与合并流程未重计；新版区分每批 8 GPU、检索合计 32 GPU/6 小时、另 20 CPU/12 小时的遍历。只记作者披露的离线代价，不把异资源阶段拼为净加速。
- #604 TaskWeaver [v1](https://arxiv.org/html/2311.17541v1#S5.SS2) / [v2](https://arxiv.org/html/2311.17541v2#S5.SS2)：主要变化是术语/引文与说明措辞，会话级示例和插件契约仍是原路径。未见新增执行、拒绝或回退证据，不重新入选。

## 七项最终正文核对

回看 [最终 §§3–4](../../05/README.md#4-证据与知识整合) 和[独立准入中的七份 v1 原件](CALIBRATION_SECOND.md)。实际采用仍在原件可证明的范围，七项均仅报告：

- #45 LEAP 区分程序制备和训练消费，§3.2 的条件聚合与子动作展平不教完整程序执行；T2/T3 的三个工作点和识别/预判的不同时间可见性均正确。Ch26 仍区分监督与可执行控制。
- #187 DPLNet 以 [v1 §4.2/T5](https://arxiv.org/html/2312.00360v1#S4.SS2) 为准：`w/o MPG` 用逐阶段相加融合替换且保留 patch embedding，`w/o MFA` 才直接移除模块；两个 57.4 来自不同操作。可训练规模和跨自然数据集反侧保留，不把冻结骨干理解为无 decoder 或缺传感器支持。
- #188 Dancing with Images §4 先静态梯度匹配、后冻结静态并联训动态记忆和组合器；T3 的反向和 T5 的存储上限都保留，不为真实运动或视频生成背书。
- #190 ERR §4.4.1 的去事件同时去输入、事件编码器和交叉注意力；六天 T3 与离线 T1/T2 明确分开，Ch76 不因此获得已测索引新鲜度或延迟要求。
- #307 LightCLIP T4 三项不是相加的因素，训练辅助不伴随新增推理侧交互的结论只约束架构，不是硬件实测；不修改 Ch23 的全局与局部验收。
- #334 ASD 附录 T1 的 CLIP L/14 反侧和 §7 单 A800 的时间一起保留，分任务，不把作者的局部 WGAN 解释当普遍理论或免费优化；不变更 Ch24 的训练/执行边界。
- #346 PK-NCLI 的 BART 默认和搜索分别保留，表 II / III 分清对照，persona 不随 KG 同步上升；测试推理增时与未实测缓存分开。该选择器只支持受测 FoCus 样本，不替代知识事实或用户偏好权限。
