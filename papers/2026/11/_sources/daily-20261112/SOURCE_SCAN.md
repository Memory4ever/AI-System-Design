# Nov12来源扫描实际边界

执行于2026-11-12上午（Asia/Shanghai），窗口仅2026-11-11自然日。以下保存root与独立reader实际HTTP/web读取的范围，不代表所有入口完整；不扫描Weekly组。有界发现和候选必要已结束；日级状态以本日Report最终验收为准，保留的外部目录不授无遗漏。

| ID | 实际入口/停止位置 | 结果及限制 |
| --- | --- | --- |
| SRC-OPENAI | https://openai.com/research/ 转 /research/index/；当前8张dated cards，最新Nov06，往后Nov04/03/02、Oct29/26 | 此有序可见段无Nov11；不授全站无遗漏 |
| SRC-ANTHROPIC | https://www.anthropic.com/research Most recent，最新Nov09，随后Nov06/05/04/02、Oct27 | 可见最新段无Nov11，不扩历年 |
| SRC-GOOGLE-AI | DeepMind blog首34项至Sep；三条模型相关新页各核datePublished：Carbon、Robotics2.5、AlphaProof Code均Nov10；https://research.google/pubs/ 只有year/标题降序 | 三条非本窗，不重开旧日；Google Pubs日级发布无法由2026列表确认，隔离该覆盖断言。science条目范围前关闭 |
| SRC-META-AI | research web返回0行、publications普通HTTP仅45chars；官方[Nov11 Intelligent Delivery](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)核心13,773chars及独立§3分层抽检 | 主增量ads局部资源分配；§3另有Agent读source/design/logs、提案/实验/工程师批准，但未披露新执行/评价/权限机制；CPU→GPU/LLM迁移仍Next Frontiers。具体理由前关闭，不再误写仅LLM类比；Research日目录缺隔离 |
| SRC-QWEN | qwenlm转qwen.ai/research；CSR/IAB不可用后，从页面实际脚本取得公开GET https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US ，success，articles40项全部标题/extra.date及正文datePublished元数据已读 | 当前暴露40项无Nov11；顺序非日期序，未在首个旧项停止。多项extra.date与内嵌日期冲突，未据此改旧日报；API未给total/cursor，不宣全站。未访问私有git链接、不需Chrome |
| SRC-DEEPSEEK | 首页/harness核心、官方[release首5](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=5)，Nov11[dsh-v0.2.2-rc.2](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.2-rc.2)中文核心已读，至Nov04等旧项停止 | 原统一前关闭经R54纠正：Office主进程/LiveShare越目录/Windows按工具授权/PTC超限side-effect是实际版本权限边界，单家族6分，只受影响声明深入；仅报告厂商版本事实，不授新实现安全，不扩PR |
| SRC-MOONSHOT | platform blog当前旧2025段不证明2026无发布；官方 kimi-code releases API per_page=10，读两个Nov11 canary正文，至Nov10 stable及更早停止；具体PR4822八patch及三组测试 | 窄正确性候选1，不扩45个PR；PR Nov11创建/合并、后续当天canary包含均已核。未运行测试/桌面E2E |
| SRC-TENCENT-HUNYUAN | 既有CUA Stop未解除 | 未重试/改浏览器/API绕行，不授目录覆盖或零命中；精确限制及恢复条件沿既有Stop |
| SRC-ZAI | https://www.zhipuai.cn/zh/research 全部/time order可见15项，最新Aug26→Aug14→Jun16→May20，至Dec2025 | 可见最新段无Nov11，不把旧目录重发当新论文 |
| SRC-BYTEDANCE-SEED | /en/public_papers 可见20项最新Oct25→Sep28→May26；/en/research最新Nov09 | 两可见最新段无Nov11，止旧日期 |
| SRC-BAIDU-ERNIE | /blog/zh有Nov11 ERNIE5.5FlashPreview，读 https://ernie.baidu.com/release/ernie-5-5-flash-preview/ 核心 | API可用/280B总14B活跃1M与未来放权重是厂商版本事实；没有足以归因的新机制/受控评价，不进候选/评分/Books，未采SOTA及规模宣传 |
| SRC-XIAOMI-MIMO | 首页Paper8项最新Jun29；从公开前端manifest提取15个实际英文blog route，逐项普通HTTP核time/datePublished及日期行；6项明确June10/8、May30、Sep27或Dec22,2025，另9未给可确认公开日期 | 无已核Nov11匹配；9无日期项不能签窗外或零，隔离日期覆盖缺额，待官方可用带日期目录/公告。未执行网站JS或遍历往年仓库 |
| SRC-MINIMAX | /blog当前15个dated项，最新Nov11 H3-Image，再Oct22/19、Aug；读 https://www.minimax.io/blog/minimax-h3-image 核心 | 开权重/生成编辑/采样优化为版本说明，机制与对照条件未披露，不采4K速度/5倍/价格普遍结论，前关闭。未核模型artifact，不下载权重 |
| SRC-OPENREVIEW | [MOAI exact-title search](https://api2.openreview.net/notes/search?term=MOAI&limit=5)，仅按需身份恢复，limit5结果中精确forum qJn4HtTzhH及ICLR2026Poster/date metadata | 明确早公开，不重收本窗first-public；未识别具名重要修订，不全站/会议扫描或读旧Methods |
| SRC-ARXIV | 12分类pastweek?show=2000，仅Wed11Nov组；625去重标题导航，实际浏览CL112/系统39/另157主题标题；57完整题摘（16+21+14+6），R1/R8/R25/R53准入校准后53准入/3N/1旧 | 有界主题发现于末6systems查漏后冻结，不声称625逐项语义审完或全部有贡献，不将NAV变队列；初解析0经正控修复后重取。必要证据状态另见Report/REVIEW |

arXiv主题涵盖模型表示/优化、训练与后训练、推理状态/调度、GPU kernel/编译、Agent执行/记忆/评价、多模态生成/World Model/VLA；通用预测、EEG、医学/材料应用、一般分布式和AI for Science不因分类或关键词入选。最后6个systems查漏题摘已实际校准，不把余下宽导航转逐项队列或冒称全部摘要已筛。

辅助搜索只作发现：不以媒体摘要、索引或误命中的非项目领域作为技术证据；Google3、Meta原文均回官方。所有访问发生于2026-11-12，原始论文列表与题摘身份分别在ARXIV_TITLE_NAV/FIRST_AB/SECOND_AB/THIRD_AB。无需复制全部网页或给每个标题造关闭任务。
