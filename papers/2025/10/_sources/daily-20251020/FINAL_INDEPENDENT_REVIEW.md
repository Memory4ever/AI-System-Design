# 2025-10-20 日级独立复核

复核者：root / Codex，非作者 Cicero，未切换模型。重新加载本日适用合同与 checkpoint；实际读取日报、筛选、原响应、首批校准及必要原件。窗口 `[2025-10-19T09:00:00+08:00,2025-10-20T09:00:00+08:00)`。

**日级语义结论：通过。** 2026-10-05T06:04:39+08:00实际读回作者同步的日报、SCREENING及CURRENT_STOP：六v1/首次公开权限分开，后续日期标签不再称确定窗外，CodeCRDT必要反侧和ROOT本日两来源已落实。原源、贡献筛选、必要反侧、日期隔离与No Change有限判断通过；完成态和最终文件检查另执行，不重读已通过附件。

## 已落实的窄同步

1. 首批六项精确 v1 题摘已经本复核者实际核实，见 [FIRST](FIRST_INDEPENDENT_REVIEW.md)；不能继续将 More with Less、Visual AR 写成只有 v2 可得或首批尚未收到。首次公开仍未核实，v1 可读不授落窗。
2. §5 中四条“窗外线索”只有后续目录日期标签。请写为后续日期标签/实际归属待核的路由线索，不把其全网首次公开判成确定窗外。CodeCRDT 新核范围与反侧也并入本日筛选及必要说明。

## 必要核心实际审阅

实际解析作者保存的精确 v1 HTML，下列各位置不是仅检查文件存在；未运行攻击、复现实验或读完全部附件。

| 原件 | 实际必要位置与收窄判断 |
| --- | --- |
| [ATA](https://arxiv.org/html/2510.16381v1) | §4.5、4.7：规则/证明器隔离不保护输入事实真实，NER/RE 偏差仍在；云端轻量 Gemini 比较不能证明端侧隐私。 |
| [DistilLock](https://arxiv.org/html/2510.16716v1) | §2、Appendix A/C：TEE 不可攻破是前提；SGX/A100、两组小模型蒸馏与三 seed，侧信道和更强蒸馏仍开放；不授所有白盒攻击防御。 |
| [Auditing](https://arxiv.org/html/2510.16255v1) | §5.2、5.3：低 FPR 阈值下非零检测不等完备检测；良性微调退化与审计者能诱出有害输出会混淆攻击判断。 |
| [Unlearning backdoor](https://arxiv.org/html/2510.17021v1) | §3、8：white-box 训练/数据/目标访问，把触发样本放入 retain 目标；固定位置文本、小规模开放权重与 MUSE/WMDP，非所有正常遗忘可被同样绕过。 |
| [SentinelNet](https://arxiv.org/html/2510.16219v1) | §3.2、6：通信可见但内部不可改；模拟攻击、监督标签和平方开销；恶意多数超出假设，自适应攻击讨论不等实证保证。 |
| [MCP security](https://arxiv.org/html/2510.16558v1) | §3.1、3.2、6.2：安全连接前提下 registry 与集成后元数据分别威胁；四 host/三模型且 Claude Desktop 例外、五次运行；GitHub API 404 不证明名字可注册，212 不作真实劫持成功数。 |
| [Toxicity](https://arxiv.org/html/2510.15007v1) | §2、3：单标签会漏监督/误罚多标签；训练部分标签与验证测试十人多数标注分开，PCA 重叠不证明完整语义。 |
| [DeceptionBench](https://arxiv.org/html/2510.15501v1) | §2.3、2.4、4：L3 是诱导多轮输入，不是 RL 更新；GPT-4o 给显式 thought/response 打标签，文字 thought 不揭示真实内部心理或部署欺骗率。 |
| [CORE](https://arxiv.org/html/2510.15455v1) | §2、3.2、4.1：以任务质量约束 UI 元素上传，摘要/历史仍传云；暴露度是元素计数且敏感度由模型标注，同屏同决策才比较，不是 DP 或不泄露证明。 |
| [GuessBench](https://arxiv.org/html/2510.15421v1) | §5.1、5.3、Limitations：passive 对照有完整目标信息；QA 过滤器使候选池剩一项后离线重算停止，不能推广为任意推理预算缩减；提示迁移和 guess agent 仍可出错。 |

另实际打开 [CodeCRDT v1](https://arxiv.org/html/2510.18893v1) §4.3、5.2–5.4、6 与 Appendix A.5。实验只有六个 UI 任务、最多五 Agent；语义冲突是 60/600 人工抽样初步观察，评分没有人类 baseline，端到端延迟混合代码长度、网络与协调成本。没有证明 CRDT 比其他 substrate 更优。其单 winner 论证依赖验证时已经收敛；固定 50ms 等待本身不能保证任意网络已收敛或全程只有一人执行。文本最终一致性不能替代执行互斥、语义正确性或任务完成。以上是必要反侧，不作本窗正面 Evidence。

实际打开 Google [相册原文](https://research.google/blog/a-pictures-worth-a-thousand-private-words-hierarchical-generation-of-coherent-synthetic-photo-albums/) How/Why、Evaluation：双模型分层文本中介、按用户/小时成组、每用户每训练集一个样本；非 DP 对比图、有损文本与 DP 训练保证不同。仅 10/20 日名，不能确认截止前首次公开；日期隔离通过，不授 DP 完整证明或性能效果。

上述实际范围是必要纠错/安全/设计反侧阅读，不是十一家族标准或深入审阅完成，也不把缺日期当贡献排除。

## 来源、有限停止与非采用

实际读 [FETCH](FETCH.json)、[FOCUS_FETCH](FOCUS_FETCH.json) 请求，结构化解码的 UTC 提交带为 10/17 00:00 至 10/20 00:59；22/44/20 的三主题结果与系统组只做有界发现，12 项月目录补检不是全月库存队列。六项拟入选潜力与分层排除/撤回原件复用本人 FIRST；没有独立逐项重读 112 完整题摘或所有排除项，不把抽检称全量验收。

十四来源的本日原件/失败回执与有限边界实际核查：

- OpenAI 原 Research 403/搜索不足仍保留历史缺口。本复核者另实际请求 [ROOT-openai-rss.xml](ROOT-openai-rss.xml)，1245 条按本窗解析得 0 条；仅 RSS 切片没有记录，不是全站零事件。
- Anthropic 本日原 HTML 内嵌 publishedOn，10/14 与 10/29 邻接；当前公开目录不作全站召回。Google 真正月归档页1有限邻接与相册 core 已核，pubs 超时/不可得单独保留，未用 Blog 替代。
- Meta 原入口连接重置、无原正文；Qwen 旧五卡截至 09/23、迁移后历史缺失；Kimi 本日日期卡 11/07、11/06 至 09/16，组织页超时。未把缺历史目录写零事件。
- DeepSeek /news 本日原件确有十研究项，10/21 与 05/14 邻接，动态是另一列表；Z.ai 自身 LoadMore/page2 累计18条至12/07，hasMore=false，但 10 月历史段仍缺。
- Hunyuan 原动态壳及真实 publicList 页1共9条最早2026段，保持历史缺口，不伪称浏览器完整列表已读。Seed 正确 article_type/US 头论文与 Blog 各18条，置顶识别、相邻论文10/22、10/21至10/09与 Blog10/23至09/09；total94/45非本窗数量，跨目标带即停止，不遍历全年。
- ERNIE 两页末页与10/16、09/12邻接；MiniMax 中文单页10/27与01/15、独立 Agent 入口2026段及英文超时各保留有限权限。
- MiMo 原首页不能单独证明 Paper 八项。本复核者实际请求并读 [ROOT-mimo-paper-data.js](../daily-20251015/SUP_MIMO_BLOG.raw) 原官方6159 bundle，八 Paper 日期09/19至10/21邻接；Blog More 不当历史分页，历史缺口不变。

原始来源访问与有界恢复已经实际处理；不授十四来源完整历史 Coverage。日期、访问失败和具体正文未取得部分可以按合同隔离，不继续所有归档。源码/目录日期用于导航，不自动成为首公开时刻。

## Books、文件与后续

确定落窗候选0、正面 Evidence完成0、Books提案/本任务写入0。No Change 由没有可采用的本窗结论得出，不是“所有 owner 已有覆盖”；不需要制造书稿差异，也没有未发生的整合可验收。

已实际运行本日报 V3 通过；机器结果不替代语义判断。完成态尚未同步，最终本地引用/完成态及限定 diff 检查由 root 在写后执行。外部保留项须明确不用于正面证据/Books/无遗漏断言，并留原身份和定点重开条件。

完成上述窄同步后，只回核正文、停点、筛选的变化即可；未修改 Books、共享索引或进度，不 stage/commit/push。此复核只涉及 10/20，不授权其他日期完成。
