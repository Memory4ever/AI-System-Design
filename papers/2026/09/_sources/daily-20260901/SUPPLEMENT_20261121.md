# 2026-09-01 Daily：08-31 自然日补查依据

只补 2026-08-31 北京时间自然日。[补查前原稿](baseline-before-supplement-20261121.md)与运行前文件字节一致，Git blob 为 `f69b611954058ce1910cade48366ec2f01f6a739`。只按 ID、事件与版本核对 59 条冻结行、邻近已有日报和必要历史归属；不重审原候选、窗口、结论或已写 Books。清单到期 14 个日频来源；不扫每周来源。下列仅记录实际查看的入口及处置，不主张历史互联网全量召回。

## 日频入口与停点

| 来源 | 入口、日期切片及判断 |
| --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,421 条按 `pubDate` 切出本日 3 项。[青少年安全立法支持](https://openai.com/index/supporting-california-bill-advance-ai-youth-safety/)复述既有产品防护并陈述政策，无新技术核验；[Polimill](https://openai.com/index/polimill/)公开跨市政元数据检索和管理员查看使用历史/限制模型，未公开新的隔离/权限机制或足以归因的对照；[广告扩展](https://openai.com/index/expanding-access-to-ai-with-chatgpt-ads/)为商业及既有设计承诺。 |
| SRC-ANTHROPIC | [News 切片](https://www.anthropic.com/news?s=08) 跨 09-01 → 08-31 → 08-27。[08-31 安全更新](https://www.anthropic.com/news/improving-alignment-security-efforts)是冻结表同一事件，不重开；[EFS 公告](https://www.anthropic.com/news/enterprise-frontier-safeguards)作者页 `datePublished=2026-09-01T00:00:00.000Z`，不属补窗。既有 companion 日期缺口不以同页链接推断首次公开，不查看攻击方法。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/blog/rss.xml)与 [Google Research](https://research.google/blog/rss/)各 100 条，复用目标日 RSS 查验，按北京时间无当日文章；不拿两条 RSS 代替论文目录，原两条具名出版时钟仍隔离。 |
| SRC-META-AI | 复用原稿 Research 已读两页，前一读次 08-04、07-29、07-17 后到第 2 页 05-12，后一读次在 09-06 与 08-04 间跨过本窗；当前 [Research](https://ai.meta.com/research/) 请求超时，按官方域名＋当日日期、模型/训练主题的窄补检无可核信号，不外推当前完整目录。 |
| SRC-QWEN | 原稿英/中模型目录各 37 条日期字段，08-26 → 09-03 夹住本日。[作者 npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) `08-29T01:03:41.065Z` → `08-31T15:45:02.365Z`；相邻精确 tag 限交互应答的改动，不扩扫所有夜版提交。 |
| SRC-DEEPSEEK | [旧 API 公告](https://api-docs.deepseek.com/news/news260821/)与[原作者仓的版本历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp/commits/main)按 08-21 服务、08-31 制品、09-01 部署说明三分；真实制品及首日正文入选。 |
| SRC-MOONSHOT | 复用原稿可见平台博客与 CLI release 日期带，[Kimi Code 版本说明](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)和 [npm 精确日期](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)夹住本日（0.39.1 08-28 10:01:03Z、0.40.0 09-02 05:58:56Z）；原稿已核 kimi-cli 下一项 09-01 16:53:20Z。另见[官方模型表](https://platform.kimi.com/docs/models)仅列旧 ID 已退役，当前页未保留精确日期或新接口机制，不用后来的迁移信息重计模型发布。 |
| SRC-TENCENT-HUNYUAN | 动态 Research 的已生效停止边界。不访问、不换渠道绕行；未取得目标历史日目录，不能写零。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)可见前两日期 08-26／08-14，[发布说明](https://docs.z.ai/release-notes/new-released)08-26／08-18；本日无新具名事件，不检查窗外模型能力细节。 |
| SRC-BYTEDANCE-SEED | [Research 精选](https://seed.bytedance.com/en/research)和 [Publications 第 1 页](https://seed.bytedance.com/en/public_papers) 日字段 09-01 → 08-31 两项 → 08-26。S³Gym 与 Aspire 精确 arXiv 的 v1 提交 08-31 17:05:41Z／17:14:59Z（北京已是 09-01），同在 [09-01 cs.CL New](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-01)，[作者联合项目页](https://self-developing-agents.github.io/)亦标 09-01；本日目录日期不能证明有更早可读正文。 |
| SRC-BAIDU-ERNIE | [官方博客](https://ernie.baidu.com/blog/zh/)与[Research](https://ernie.baidu.com/research/)复用原与共享记录，公开日期近界 05-09／11-05；当前博客渲染不提供可复查的历史日字段，不凭空渲染判定全渠道无事件。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)复用原稿可读日期 06-29、六月及更早；按官方站点加当日日期与模型／推理主题未定位具名发布，未取得历史日期截面。原稿 09-03 Code 不是当日，首页 NEW 不给日期。 |
| SRC-MINIMAX | 复用原稿共享检查及邻近同一官方目录日期字段：[英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)的 08-13 → 10-19 近界夹住本日；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)只按已有可读条目，不声称历史全量。 |

## arXiv：精确身份与公告

复用[十二类官方定日发现记录](DISCOVERY_20261121.md)，按目标主线看 agent RAG 记忆与规划、在线蒸馏、视频生成 KV、可执行 world model、VLA 监督。下表是主分类 New 命中的完整题摘线索，不是分类条目总数；提交时间只校对版本，不替代官方公告日标签。晚交叉上架与同一事件只计一次。明确范围外的单语言翻译变体、SNN 专用数值算法和图像取证按领域问题关闭，不扩大收集，不涉攻击和规避研究方法。

| exact v1 | 主类 New | 官方提交字段（UTC） |
| --- | --- | --- |
| [2608.27924](https://arxiv.org/abs/2608.27924v1) | [cs.CL](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-31) | 08-28 05:00:28 |
| [2608.28306](https://arxiv.org/abs/2608.28306v1) | [cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-08-31) | 08-28 13:10:34 |
| [2608.28541](https://arxiv.org/abs/2608.28541v1) | cs.LG | 08-28 17:14:58 |
| [2608.27508](https://arxiv.org/abs/2608.27508v1) | [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-08-31) | 08-27 07:09:28 |
| [2608.27960](https://arxiv.org/abs/2608.27960v1) | cs.AI | 08-28 06:05:50 |
| [2608.28491](https://arxiv.org/abs/2608.28491v1) | cs.AI | 08-28 16:19:24 |
| [2608.27922](https://arxiv.org/abs/2608.27922v1) | [cs.CV](https://arxiv.org/catchup?subject=cs.CV&date=2026-08-31) | 08-28 04:57:57 |
| [2608.27550](https://arxiv.org/abs/2608.27550v1) | [cs.RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-08-31) | 08-27 17:59:40 |
| [2608.27609](https://arxiv.org/abs/2608.27609v1) | cs.RO | 08-27 18:42:35 |

Replacement 止于八条具名信号。按原日期页分组和该日可用版本，对读相邻版的中心方法、直接评价与结论差分；仅存段落差分不是原始图/表比较的替代。未把迟来的新版本结果倒填到本日：

| 精确事件 | 处置 |
| --- | --- |
| [2608.26112v2](https://arxiv.org/html/2608.26112v2) | v1 已在 [08-28](../../../08/28/README.md)；修订说明与 §3–5、表 1 源显示共同树、非破坏 graft、在线呼叫判据与实验结论不变；术语和引用修订，不重复。 |
| [2608.25553v3](https://arxiv.org/html/2608.25553v3) | v2 已在 [08-29](../../../08/29/README.md)；与已验收的更正复跑不同，v3 §4.6 与 A/B/X/C 的前瞻性补证改变定额核验的对照：新增无内容日期提示、目标未知的约束优先与控制带宽；入选重要修订，不重复评分。 |
| [2608.24696v2](https://arxiv.org/html/2608.24696v2) | v1 已在 [08-26](../../../08/26/README.md)；新增相邻方法背景，核心 outcome gate/实验未改变，不以更晚 v3/v4 替代。 |
| [2608.13574v2](https://arxiv.org/html/2608.13574v2) | 定点差分为框架定位比较表、三类示例和既有宿主权限机制的说明；明确不是定量比较，未见新的 policy / side-effect contract 或失效验证。只看授权与执行防护语义。 |
| [2608.14940v3](https://arxiv.org/html/2608.14940v3) | core outcome finality / separation、回放计数与表 1–3 相对 v2 无实质变化，段落文本及表题对照同；不从版本号重启。 |
| [2608.24024v2](https://arxiv.org/html/2608.24024v2) | v1 已在 [08-27](../../../08/27/README.md)；copy-inflation 对照、外部 retrieval log 评分与限制段落未变；不是独立真值。 |
| [2608.27345v2](https://arxiv.org/html/2608.27345v2) | v1 已在 [08-28](../../../08/28/README.md)；固定 action 的重复 rollout 与分布指标未变，不将版本号当新协议。 |
| [2608.26612v2](https://arxiv.org/html/2608.26612v2) | [cs.PF Replacement](https://arxiv.org/catchup?subject=cs.PF&date=2026-08-31)；v1 已在 [08-28](../../../08/28/README.md)。摘要有轻微改写，方法与主要性能归因段落相同，不重计。 |

机构与来源记录只在本日边界内生效；没有触发来源清单中其他按需入口。日期级目标只记北京自然日，不为无法从列表取得的时分秒编值。对具体论文、候选与 Books 的最终处置回到日报 §3–5。
