# 2025-05-01 增量补查：独立恢复差异复核

**复核者：** Archimedes，Codex 独立恢复复核者；非 root 报告作者，非人类 reviewer。
**检查时间：** 2026-10-07 16:46（Asia/Shanghai）。
**写入范围：** 仅本文件；不修改 Report、Books、State、合同、旧两份 review 或 Git。
**补充窗口：** 2025-04-30 ～ 2025-04-30；旧 22 项身份、日期、评分及有效审阅冻结。
**最新裁决：** 2026-10-07 17:46，DAY通过，见§12；下述早期结论及中途等待仅为历史停点，不代表当前状态。
**结论：** 普通修正按下述证据局部认可；Seed 差额措辞尚需限定。**DAY 未通过，未收到 root 的 authorREADY，新 Advanced 补查尚未交付验收。** 本记录不是全源 Coverage、全部候选重新审阅或年度验收。

## 1. 当前合同与复用边界

已重新读取 main 工作区 AGENTS、研究合同、Report 合同、来源清单使用说明/每日组/arXiv 范围、Prompt、ROADMAP 与 LEARNING_STATE 本轮停点；读取 [当前 Report](../../01/README.md)、[来源补查](supplement-20261007.md)、[首批 review](supplement-first-review-20261007.md)及[最终停点 review](supplement-final-review-20261007.md)。当前合同优先于历史流程和记忆中的旧门限。

用户禁止 catchup；本轮未调用该入口。旧失败记录仅为历史执行事实，90 天限制不能结束新的 Advanced/API/有界月表发现工作。截图 `2508.00005` 不构成修改合同或解除公开日期核验的授权。公告年月、提交日期与首次公开日仍须区分；不新增秒级追索要求。

复用 OpenAI 初报与 Ch66 No Change：标准 XML 解析现存 RSS 仍为 1251 项，目标 URL/guid 与 `Tue, 29 Apr 2025 18:00:00 GMT` 未变；Report §3/§4 仍采用同一受限生产反例、3+2+2=7 和唯一 owner `PLATFORM-EVALUATION-SYSTEM`，没有回填 May2 后续细节。本轮未重新回源读取初报正文，正文审阅沿用两份已通过的独立局部结果；不声称新增一次全文审阅。重新读取 Ch66 第33～58及3208～3227行，当前仍承载非随机点赞、短期满意/正确性/风险区别，以及 offline/replay/shadow/canary/online 不可互替的边界；无需本项改书，不授整章正确性。

机械检查 [baseline](baseline-before-supplement-20261007.md) 的 22 行 ledger 与当前23行表：每个 exact-v1 唯一匹配，旧日期全部 May1，三维/总分、18深入/4标准、Stable Node、已有覆盖及家族复用指向均保留，未发现差额。只核保留，不重新证明旧公开日、实验或22项 Books 语义。baseline SHA256 仍为 `029608d49080f6b04c16c5141871fe444e1acb8b827ed8616c0161e58d059507`；本轮未运行 Git 或重新比较 HEAD。

## 2. 已独立检查的普通修正

| 修正 | 实际检查及裁决 | 不扩大到 |
| --- | --- | --- |
| Bullet PREFILL/DECODE | 从 [systems Atom 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-20250501/supplement-20261007/arxiv-topic-systems.raw)标准 XML 解析并完整读取 `2504.19516v4` 的题摘；确为 prefill/decode 空间时间并发、动态资源分配和 SLO-aware 调度。作者补查表已去掉“在线离线任务”误读，修正通过。 | v4 不回填 v1；摘要宣传数字不授 matched 实验、首公开日、实现或 Books 通过。其余7项未在本轮重读，复用此前题摘校准。 |
| ERNIE Jun30 | 读取两页现存原件/显示文本，页1十项、页2六项，尾项“ERNIE 4.5 模型系列正式开源”日期为2025-06-30，页2回链页1。当前 Report/来源表不再混写 May9，修正通过。 | 当前 Blog 终页不证明 Apr30 无发布或全部仓库覆盖；未扩大为年度论文审核。 |
| Seed locale 合并 | 标准 JSON 解析默认 Blog p0/20/40为15+18+8=41，US为18+18+4=40，去重 ID 合并46。US新5 ID为1504/2171/672/2156/702，对应BJT Dec2/Feb25/Jan23/Jan20/Jan6，均非Apr30。论文US五页18+20+19+15+13=85，终页 `has_more=false`，total94。合并与返回切片阴性通过，差额权限见§3。 | 不宣称未知条目均窗外，不以 PublishDate 代替论文首次公告日，不授全年题摘/正文筛选完成。 |
| Seed 合法客户端 | 实读 [client](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-20250501/supplement-20261007/seed-client.raw)实际 `get_article_list_v2` 参数构造与 `ce` 调用：`article_type=1`强制US header，offset转page_token，读取has_more/total，短数组且has_more=true时继续offset。CN p40确实只有total94/next60，无数组。 | 代码未证明total过滤含义；不能猜造p100补齐库存，也不把CN空数组称全局不可取。 |
| DeepMind 真分页 | 本轮独立打开 [Publications p2](https://deepmind.google/research/publications/page/2/) 与 [p3](https://deepmind.google/research/publications/page/3/)，各30目录项；p2有真实p3链接且p3回链p2。p2显示Oct30～Mar28，May1与Apr29邻接，无Apr30卡；p3始于Mar24。实际恢复及有限目录判断通过。 | 页面明确是精选研究；目录日期不独立授权论文首公开日，不外推全机构召回。未重读p9的25个2023条目。 |
| Google pubs / MiniMax | 本轮打开 [Google pubs](https://research.google/pubs/) 见2025 facet678，不是678篇本日论文；[MiniMax EN Blog](https://www.minimax.io/blog)仍为76行当前切片，卡片Read More非列表分页。当前限缩表述可接受。 | 未操作Google年份控件、未取得Apr30完整切片；MiniMax本轮未检验浏览器隐藏控件，不能以抽取文本证明所有分页接口不存在。 |
| MiMo 历史 README | [contents API 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-20250501/supplement-20261007/mimo-apr30-content.raw)的ref为`0f485cc820d855f38a7878fad338f02f4a2f38da`；标准base64解码12230字节，独立计算blob SHA1为`ac0e4ef8936bf1f3a7a5aa4d8935e95d98cf4419`，与响应匹配。完整读到预训练、MTP、代码奖励、rollout及评价/部署说明，恢复修正通过。 | README没有明确首发日期，commit时间不是当时公开证明；其中链接仍指main的PDF/图/代码，不能把这些目标当冻结同commit附件。未核其性能因果、复现或Books采用。 |

Anthropic政策与Google全球健康两项代表关闭复用 Gibbs 已读核心的具体裁决，无新身份/采用命题变化；本轮未重读其正文，不称新增排除项全审。其他未变化14源停点沿用最终review的实际范围；Hunyuan浏览器超时/重置与Meta回源失败属于作者执行记录，本轮没有亲自操作UI或独立重现这些失败，不据此升级覆盖。

## 3. 具体问题与有界可执行路线

1. **Seed“仍缺3 Blog身份”必须限定口径。** 默认返回41/total49，US返回40/total45，合并46属两个locale；不能把46当作49所属同一全集的已覆盖子集，从而断言恰好3个未知ID。`49-46=3`是相对较大声明total的算术差额；total与locale/状态过滤含义未证。建议Report/来源记录写“合并46；相对声明total49仍有3的数值差额，未知身份数量/归属未证”，论文保留“返回85/total94、9的数值差额”而非已知9项漏读队列。无需重扫全年、再猜cursor或额外附件；确需恢复时仅请求官方Apr30切片/具名缺差及过滤说明。
2. **Advanced仍是普通可执行工作，不能先置外部终态。** 等 root 提供真实主题/分类、日期字段、查询URL、分页或结果限制、已读标题/完整题摘及停点后再核。可沿当前主线分主题的Advanced查询与API查漏，并用已取得月表作相关标题有界补检；不把退化2979月池或241提交线索自动变成全量逐项关闭队列。没有当日公开证据的相关身份保留待证；这与发现路线尚未执行完是不同问题。
3. **MiMo恢复了内容，不等于关闭潜在贡献。** 当前不能再写“全文不可得”，也不能因日期待证把README揭示的预训练/后训练/rollout潜力排除。继续路线只需原作者明确首公开记录/当期存档；若落窗，再围绕拟采用命题核精确正文、必要评价与反侧，不要求追读全部main链接或年度release。当前未入候选、未采用数值是合适隔离。

Report §5“新Advanced尚在执行”及§6“尚待差异复核”正确保留进行中。本来源补查停点若继续更新，应区分旧catchup失败、新发现普通待办、必要日归属受阻；不能只引用此前90天限制声称已穷尽当前路线。

## 4. 等待 authorREADY 后的差异验收

尚未收到 authorREADY。目录中出现 `advanced-resume-*` 文件本身不等于作者交付，本轮未解析它们、未授新查询或筛选通过。也不把本文件的普通修正认可当作READY或DAY。

root交付后，仅定点读取其声明的新来源材料与Report差额：核真实查询/停止范围，全部拟新增项的日期/准入/相应深度证据与Books处置，以及有纠错/安全/设计反证/重要修订信号的排除项；其他明确排除项按新增来源、主题和理由分层抽检，记样本/数量/未查范围。若有共同错误，只扩查受影响集合。必要Books实际写入另做写后检查，未变OpenAI/Ch66/旧22不重开。

等待不等于外部阻塞裁决。当前日级未通过的具体原因：authorREADY未到、新Advanced尚未验收、Seed差额措辞待限定；其余具名历史缺口仍不支持零发布、无遗漏、性能/安全保证或Coverage/Evidence通过。没有年度替代授权，不重跑其他日期。

## 5. 检查对象与写入纪律

本轮普通差异快照：Report SHA256 `f3d7f846a8b04aa84031f7ab767a171ed68deee1e1d13b890d5a80a74a48fd92`；来源补查 SHA256 `dd86f6724b0091be9827b182398c2d27e0e6f53c77b262e23d5b6ae9bc8b2e07`。指纹仅标明对象，不增设合同字段或另建完成分母。

只写本文件，未运行Git命令，未stage/commit/push，未改Report/Books/State/合同。写后检查：H1为1、H2为5、表格列数一致，本地链接缺失0、围栏及行尾空白无异常；未运行`git diff --check`，遵守本轮不操作Git的限制。不把这些格式检查当语义或DAY验收。16:50再次读取本日Report/来源停点，仍未出现authorREADY或新Advanced交付说明，维持上述等待状态。

## 6. 17:23 新批次交付与实际复核范围

主任务已交付 [Advanced 新批次](advanced-resume-20261007.md)，本节起是后续增量，取代§3～5有关“尚未交付/未解析”的当时停点，保留原记录而不倒写历史。重新加载当前适用合同及本日停点；Seed 的 `49−46` 数值差措辞已在来源记录与 Report §2 修正，§3第1项普通措辞问题关闭。仍不把未知身份数或日期猜造出来。

独立解析 [主题响应](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-20250501/supplement-20261007/advanced-resume-inference.raw)及 headers：HTTP200，262841字节与Content-Length一致，完整HTML结尾，实际50个结果、显示1～50/446。SHA256为`cb4895f1b726a808481e27d421c04dc768eaf9ff3b389eec89ed6f156fa17134`。复核者也按每批10项读完全部50份题名、完整展开摘要及可见Comments/日期字段；不是以作者“已读”替代独立读取。实际查询是全分类的 `language model AND inference`、`announced_date_first`、Apr～May月范围、size50，不是Apr30日公告或仅cs分类。其余396结果未逐项读取，不纳入关闭分母，不扩大为全月队列；不以这一个查询证明全部主题召回。

两份日粒度响应分别HTTP200、12106/12204字节，均与各自Content-Length一致，正文确为零结果提示；与月范围结果不一致，仅作入口/日期粒度异常。[官方表单原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-20250501/supplement-20261007/advanced-resume-form.raw)明确说明announcement只支持年/月，且区分最近提交、原始提交和announcement。没有阴性权限，也没有据此证明内部日期计算实现。全50行的v1提交范围实际包含旧重复WebEvolver的Apr22；“Apr30～Apr23”只适用于去掉旧6重复后的新44行，不适用于整屏50行，建议作者限定该句。

独立按材料家族核6个旧重复：21668、21463、21318、21303、21036、21024；不重计分、不改冻结日期、不以后版替换旧精确v1审阅。其余44行均读完整题摘：全部34潜在/待判逐项校准；原10拟关闭也全部读题摘，覆盖一般逻辑/程序理论、认知建模、医疗与科学应用、综述、新闻与截图评价各层。方法定点补读仅针对下节具名含糊项及两项评价负侧。**50题摘全读、44准入判断完成，不等于44方法/实验/附件全审。**

## 7. 全部34潜在项的独立准入校准

本表题摘依据统一绑定§6保留的完整响应；链接用于身份定位，不把动态abs当冻结正文。下表“保留”仅指贡献筛选成立、保留待核公开日的线索，不是本日正式候选、评分或证据审阅完成。定点正文的精确版本/位置见§8。

| 身份 | 独立判断：原约束 → 实际增量 → 需重考的选择及边界 |
| --- | --- |
| [2504.21831](https://arxiv.org/abs/2504.21831) DEEVISum | 保留：视频摘要VLM推理预算有限 → 多阶段蒸馏加早退 → 重考固定完整网络的质量/成本选择；只保留局部负载潜力，不采用题摘加速数字。 |
| [2504.21659](https://arxiv.org/abs/2504.21659) Ada-R1 | 保留：长CoT收益随问题变化 → 长短模型合并、组级风格与组内实例偏好分层优化 → 重考统一长推理策略；不声称长短风格标签天然正确。 |
| [2504.21553](https://arxiv.org/abs/2504.21553) spike-aware quantization | 保留：部分LLaMA投影层激活尖峰集中 → 对这些层保留较高精度、其他层更低精度 → 重考统一outlier处理；模型/层专属条件不能外推。 |
| [2504.21538](https://arxiv.org/abs/2504.21538) Coyote v2 | 保留，直接连接已确认：神经网络FPGA内核的接入/数据搬运成本 → 实际hls4ml编译后端与host流式路径 → 重考shell和模型编译接口，不仅是系统类比；基线复制路径和控制语言不同，未授普遍性能优势。 |
| [2504.21380](https://arxiv.org/abs/2504.21380) Sparse-to-Sparse | 保留：推理后剪枝仍支付稠密训练成本 → 从头静态/动态稀疏扩散训练 → 重考训练与推理预算的联动；未审各稀疏算法可比性。 |
| [2504.21330](https://arxiv.org/abs/2504.21330) essay bias | 保留评价反侧：评分可能推断语言/人口属性 → 属性可识别性与评分误差关联 → 重考评价代理及混杂控制；不能把相关性写成属性推断导致偏差的因果证明。 |
| [2504.21266](https://arxiv.org/abs/2504.21266) CoCoDiff | 保留，收窄到表示训练：少量动作数据的类语义与细节生成约束不同 → coarse类约束与fine描述逐步去噪分路、生成GCN潜特征 → 重考增强条件路径；扩散只用于训练增强，不称推理架构收益。 |
| [2504.21239](https://arxiv.org/abs/2504.21239) MEGa | 保留：连续知识注入有覆盖/遗忘压力 → 每记忆LoRA与查询embedding门控路由 → 重考隔离、复用与RAG替代边界；路由正确性未证。 |
| [2504.21174](https://arxiv.org/abs/2504.21174) AMP | 保留：结构剪枝需跨attention/MLP处理 → 输入投影重要性驱动head与MLP联合剪枝 → 重考统一组件粒度；不把两组件名称并列当已验证因果。 |
| [2504.21043](https://arxiv.org/abs/2504.21043) CodeBC | 保留安全机制：安全训练依赖脆弱/安全成对代码 → 安全标签、分阶段对比训练与标签引导生成 → 重考标签供给和生成约束；智能合约实验不证明其他语言安全。 |
| [2504.20922](https://arxiv.org/abs/2504.20922) DYNAMAX | 保留：不同架构固定深度支付冗余计算 → 早退及Mamba分类路径 → 重考停止判据、质量与计算预算；尚未验证置信度校准。 |
| [2504.20835](https://arxiv.org/abs/2504.20835) XSCoT | 保留：语音模型非核心语言指令能力弱 → 区分语言/指令/响应token并压缩跨语言中间表示 → 重考显式翻译推理链与半隐式迁移；不外推所有语言。 |
| [2504.20752](https://arxiv.org/abs/2504.20752) Grokking in the Wild | 保留学习反侧：多跳泛化与事实记忆混合 → 调节推断/原子事实比例并测试合成关联 → 重考数据结构与真实性各自作用；错误合成事实不等于安全训练策略。 |
| [2504.20493](https://arxiv.org/abs/2504.20493) reasoning interruption | 保留安全失效：推理服务除错误答案还可能被诱导停止 → 压缩注入触发空响应/终止 → 重考availability与攻击token成本；不把题摘攻击成功率普遍化。 |
| [2504.20432](https://arxiv.org/abs/2504.20432) IFC | **改判关闭范围**：定点正文实际是Viaduct一般信息流标签推断、非对称委派与半诚实MPC/区块链principal；没有模型、LLM Agent执行或其数据权限机制的直接连接。正文中的agent不是LLM Agent；不是因形式理论而排除。日期未核，不再为本次追日期。 |
| [2504.20414](https://arxiv.org/abs/2504.20414) SSE leakage | 保留安全反侧：泄漏攻击通常需较多真实先验 → 用少量先验加LLM合成语料构建token/volume攻击辅助信息 → 重考攻击者数据能力假设；不把通用文本生成本身当贡献。 |
| [2504.20271](https://arxiv.org/abs/2504.20271) activation monitoring | 保留：监控训练/推理预算与OOD可靠性牵制 → task-specific probe、SAE与zero-shot路径比较 → 重考低成本监控选择；无通用异常检测保证。 |
| [2504.20196](https://arxiv.org/abs/2504.20196) AutoPrompter | 保留，输入/评价协议已确认：缺上下文编辑请求 → 分类识别缺失信息、无把握时请求补充 → 重考直接执行与澄清的边界；33个已选不满意样例中9个改善，不是普遍代码正确率提高27%。 |
| [2504.20039](https://arxiv.org/abs/2504.20039) AutoJudge | 保留：exact speculative decoding必须逐token匹配 → judge跳过部分不重要差异、半贪心标签训练 → 重考放宽目标分布的质量/速度取舍；不能仍称exact采样等价。 |
| [2504.19898](https://arxiv.org/abs/2504.19898) GenCLS++ | 保留负面结果：分类未必需要显式长思考 → SFT/RL及策略维度比较出现thinking不利结果 → 重考分类推理预算；限于对应任务与评价条件。 |
| [2504.19739](https://arxiv.org/abs/2504.19739) AffectVLM | 保留但收窄：跨视角同语义对齐及margin选择 → 共享embedding上联合多视角对比/三元组损失、可学习margin → 重考独立视角和固定margin训练。实际目标函数已确认；“gradient-friendly”、更快收敛与DDP扩展性不因此成立，不因实验可信度未核而关闭已明确的训练机制。 |
| [2504.19724](https://arxiv.org/abs/2504.19724) RepText | 保留：文字渲染与语言理解被混为必要条件 → glyph复制、感知约束、带噪glyph latent及局部注入 → 重考语言无关渲染路径；不是所有文字语义生成都可免语言理解。 |
| [2504.19483](https://arxiv.org/abs/2504.19483) representation engineering | 保留：reasoning状态的相关性未必可控制 → 从正确任务残差状态提取向量并干预 → 重考表示干预选择；正确状态提取、准确率与概率估计仍需区分。 |
| [2504.19457](https://arxiv.org/abs/2504.19457) long-context hallucination | 保留：短encoder评估器不能直接承接长输入 → 分解/聚合及长上下文检测数据 → 重考评估器可行性；聚合漏证据和标签有效性未核。 |
| [2504.19449](https://arxiv.org/abs/2504.19449) R-Sparse | 保留：稀疏激活预测本身有训练/执行成本 → rank与输入通道近似、无需active-channel predictor → 重考训练free稀疏线性层及kernel成本；不授无损近似。 |
| [2504.19342](https://arxiv.org/abs/2504.19342) contextual preference | 保留理论：context变化、相关偏好样本使独立估计假设失效 → regret与估计/不确定性结果 → 重考在线偏好更新条件；医疗解剖仅例子，不是本次采用的医疗应用切片。 |
| [2504.19327](https://arxiv.org/abs/2504.19327) DeepInsert | 保留：早层未必发生有效跨模态交互 → 多模态token从中层插入并绕过早层 → 重考计算位置/对齐；只保留视觉/语音机制，分子应用不引入。 |
| [2504.19146](https://arxiv.org/abs/2504.19146) Muyan-TTS | 保留，改为明确边界：SoVITS/G2P解码需整段phoneme → 非流式限制；speaker SFT提高音色指标同时WER恶化且依赖文本格式 → 重考延迟/可懂度与适配的取舍。预算、开放pipeline和现成vLLM不单独准入；速度表禁用了句子并行，不归因于拆句。 |
| [2504.19023](https://arxiv.org/abs/2504.19023) GLaMoR | 保留，非仅OWL应用：局部单axiom感受野 → 三axiom循环与复杂量词模式上global/local对照 → 重考结构长程依赖和模式泛化；预测准确率不是sound checker，合成反模式与本体库限制不消失。 |
| [2504.18884](https://arxiv.org/abs/2504.18884) ensemble classification | 保留反例：单次大模型未必最稳定 → 中模型多次多数投票与大模型单次比较 → 重考采样预算/方差；先核等成本，不先授中模型优越。 |
| [2504.18839](https://arxiv.org/abs/2504.18839) Detect Explain Escalate | 保留：持续大模型监控成本高 → 小模型breakdown检测/解释、分级升级与校准/迁移条件 → 重考monitor成本和升级边界；不以三个模块名证明可靠性。 |
| [2504.18715](https://arxiv.org/abs/2504.18715) spatial speech | 保留：普通语音翻译丢方向/说话人线索 → 分离、定位、翻译并保留双耳空间信息的实时链路 → 重考多模态时空约束；未验证生产实时能力。 |
| [2504.18673](https://arxiv.org/abs/2504.18673) third-party emotions | 保留评价反侧：第三方标签被当作第一方情绪真值 → 人与LLM外部判断系统性错位及人口属性关联 → 重考标签代理；不是模型必然无法识别所有情绪。 |
| [2504.18583](https://arxiv.org/abs/2504.18583) PARD | 保留：独立draft训练成本和并行依赖 → 共享draft适配/并行预测、COD依赖prefix KV完整性 → 重考draft训练及验证状态；当前后版题摘不能授权2025初版的方法/数字。 |

## 8. 决定性定点阅读与负侧改判

仅补读足以决定贡献关系的段落；没有先对44项全面深审。以下均为本轮实际打开的primary source精确HTML/PDF，不把作者记录当替代正文。

| 材料 | 实际位置与决定性事实 | 裁决限度 |
| --- | --- | --- |
| [Coyote 2504.21538v1](https://arxiv.org/html/2504.21538v1) | §2.2、§3及§9.7：hls4ml支持的神经网络IP实际接入vFPGA，host直接流式输入；对照存在host→HBM复制及Python/C++控制差异。 | 直接模型编译/执行关系成立；不把基线差异后的倍数归因于shell单一机制，也不把未来collectives当已实现。 |
| [IFC 2504.20432v2](https://arxiv.org/html/2504.20432v2) | §1～2实际定义confidentiality/integrity非对称delegation，Viaduct静态标签推断；例子为MPC与principal权限。 | 关闭本次范围；v2只支持此次关系判定，不回填v1、也不重审全部证明。 |
| [CoCoDiff 2504.21266v1](https://arxiv.org/html/2504.21266v1) | §IV-A～D：GCN latent、fine描述参与每步去噪，coarse类/同义标签对比约束，先训练生成器再用生成特征训练新GCN。 | 条件分路与训练表示选择明确，保留；未核损失收益消融和动作数据质量。 |
| [AutoPrompter 2504.20196v2](https://arxiv.org/html/2504.20196v2) | §6.1～6.3：识别缺失信息、不能确信时要求澄清；评估以33个不满意请求及人工判断为基础，9个改善，部分推断需要原编辑/目标上下文。 | 保留缺上下文协议反侧；不授自选样本的普遍27%收益或无需目标信息的真实工作流能力。 |
| [AffectVLM 2504.19739v1](https://arxiv.org/html/2504.19739v1) | §II-A～E、式1～2：CLIP共享多视角embedding，同情绪相似/异情绪margin项加跨视角triplet，alpha为可学习参数；DDP/NCCL为现成执行路径。 | 保留具体目标函数设计，不把smooth convergence、部署就绪及DDP本身算新增系统机制；本轮未审Fig3消融。 |
| [Muyan 2504.19146v1](https://arxiv.org/html/2504.19146v1) | §3.1、§4.2.2～3、§6：SFT音色/可懂度tradeoff与格式依赖；速度测试关闭sentence parallelization；G2P需完整文本phoneme序列而不能stream。 | 保留明确适用/失效边界，未授训练预算可比性或端到端加速因果。 |
| [GLaMoR 2504.19023v2](https://arxiv.org/html/2504.19023v2) | §III-A、§VI-A～C及对应local/global对照说明：局部注意力错过三axiom cycle；删复杂量词模式后迁移恶化，synthetic反模式与数据来源限制仍在。 | 保留结构感受野/泛化证据线索；未确认泛化因果或OWL2完备性，不授95%为正确性证明。 |
| [Manicod 2504.21165v1](https://arxiv.org/html/2504.21165v1) | §3及§7：默认可信检索知识为真，但作者观察原新闻真值也可能错误、证据网页彼此冲突、同URL内容随时间更新；模拟历史搜索日不能冻结历史证据。 | **原拟关闭改为保留评价反侧**：需重考RAG证据内容/版本与ground truth冻结，非因为“新闻安全”标签。未授该检测器可靠。 |
| [Programming screenshots 2504.18912v1](https://arxiv.org/pdf/2504.18912v1) | §IV-A/B、§VI-A～D：原问题作baseline，但图与原问题本身可能不对应；独立Q3相关性与Q2原问题匹配有局部相关，Q1图相关与Q2问题匹配不同。 | **原拟关闭改为保留评价反侧**：仅图输入欠定时，匹配原问题不能直接诊断视觉模型错误；需重考输入可识别性与评价目标。不是代码修复正确率证据，未将局部相关推因果。 |

后两项体现同一可受影响理由：不能只因现成模型/流水线、应用场景或任务指标关闭包含实际评价混杂的材料。对原10项其余8项完整题摘已再次检查；没有据此扩成无界附件重读。原34中的essay bias、CodeBC、reasoning interruption、SSE、monitoring、GenCLS++、ensemble及third-party labels等安全/评价负侧均已逐项保留，未因小样本、简单方法或已有Books主题而删去。

## 9. 原10拟关闭的分层结果及数量

| 身份/层 | 复核结果与实际依据 |
| --- | --- |
| [2504.21522](https://arxiv.org/abs/2504.21522)，逻辑/测度理论 | 关闭：完整题摘是一般概率原则，无直接学习、模型表示或系统机制连接；不是理论一律范围外。 |
| [2504.21390](https://arxiv.org/abs/2504.21390)，过程发现 | 关闭：一般事件日志与statistical model checking，未提供模型/Agent运行连接。 |
| [2504.21344](https://arxiv.org/abs/2504.21344)，医疗应用 | 关闭：肺结节影像特征/恶性预测应用，暂缓医疗切片；未以榜单替代通用机制。 |
| [2504.21165](https://arxiv.org/abs/2504.21165)，新闻评价 | 改判保留：决定性§7历史证据漂移与真值冲突见§8。 |
| [2504.20732](https://arxiv.org/abs/2504.20732)，量子程序 | 关闭：一般量子程序Bayesian语义，无模型学习/运行直接连接，当前暂缓。 |
| [2504.20628](https://arxiv.org/abs/2504.20628)，人类认知 | 关闭：用LLM生成程序解释人的认知地图/心理实验，未显示模型形成world model或Agent闭环的新机制。 |
| [2504.19720](https://arxiv.org/abs/2504.19720)，Serving综述 | 关闭：完整题摘为实例放置、请求调度、长度预测、存储/PD及cluster负载平衡分类，未指明新评价盲点或反证；作者“训练/量化”概括应改为Serving优化分类，不改变关闭理由。 |
| [2504.19467](https://arxiv.org/abs/2504.19467)，医疗benchmark | 关闭：临床文本benchmark应用切片，题摘未建立可脱离该暂缓切片的通用机制/评价反证。 |
| [2504.19021](https://arxiv.org/abs/2504.19021)，科学文本应用 | 关闭：PLM、数据扩充与hard voting改善领域分类；未明示新机制/可靠性边界，不是见“scientific”就排除。 |
| [2504.18912](https://arxiv.org/abs/2504.18912)，截图评价 | 改判保留：决定性输入欠定与评价混杂见§8；不是因为截图任务本身准入。 |

独立校准后：**44新线索 = 35保留潜在贡献（原34中33 + 重开2）+ 9关闭（原10中8 + IFC）**；加6旧重复仍为50。题摘筛选覆盖44/44，决定性方法只覆盖§8所列9项，剩余项方法/实验未在本轮深审。关闭9项的日期均未核，因已明确关闭贡献而不再追索；保留35项的首公开日仍未确认，不能叫35篇Apr30新论文，不能评分、进入Books或支持性能/安全结论。原子原件与上述改判依据保留，后续不因审阅费时倒改准入。

## 10. RWKV、外部隔离与日级最新裁决

本轮已轻量打开 [RWKV-X当前官方abs](https://arxiv.org/abs/2504.21463)，完整题摘与Comments未给出影响原采用的机制、公式、复杂度、KV状态或评价修正；标签只有“12 pages, typos corrected”。主任务补充说明root于17:15读history确认v2 May9、检索页May8，两者日期不一致，不作为新公开日。复核者不重复遍历history，不证明“所有版本处处无变化”；没有具体实质影响信号，复用冻结v1，不触发全版本重审。未来只有影响已有采用命题的具名勘误才定点重开。

复用此前OpenAI初报/Ch66 No Change、Bullet、ERNIE、Seed、DeepMind和MiMo内容恢复的局部结果；本批次未新增Books采用或写入。root三项具名日期搜索仅返回第三方日报/后续综述的结果，作为作者执行记录保留，本轮没有声称独立重跑；HF/GitHub托管不授原作者首公开日期。

外部终态可以精确隔离：本批35项逐项身份见§7/§8；需求是官方当期日公告/目录或原作者明确首公开日，必要时同事件历史版本内容。月份、提交日、当前题摘均不授权Apr30。来源补查的其他具名系统项与MiMo保持原隔离，恢复只针对到达材料对应身份；来源历史切片与Seed库存差仍不证明无发布/无遗漏。没有日期材料，不先要求35项深审；若日归属恢复，再审本窗需要的精确事件与评分对应证据，不替换旧22，也不顺带重开整月/全年。

**当前裁决：首批准入校准完成；DAY仍未通过最终交付验收。** 普通待办已收敛为作者同步本次三项身份改判、35/9数量、具名窄化理由及两处事实概括（50行提交范围、Serving综述），并提交authorREADY最终Report差额供核。17:23所读Report仍为34潜在/10拟关闭、准入待复核及DAY未通过，不能把尚未同步的作者稿当最终稿通过。不是因外部日期缺口永久卡住日报，不要求额外全月、全版本或无界附件重读。同步后仅核上述差额和正式Report §2/5/6是否自包含停止范围、实际复核/复用边界与外部隔离；未变23候选及Books结果不重复深审。此处未授DAY条件通过或整体Coverage/Evidence通过。

追加后检查：§7恰34身份、§9恰10身份，合并44个唯一ID精确等于raw50减旧6，重复/漏列0；H1=1、H2=10，各连续表内列数一致，本地链接缺失0、行尾空白0、无代码围栏。实际运行Report校验器，1份V3通过；只确认格式/可判定一致性，不代替语义。随后再读Report §5/6仍为上述未同步停点。此批核对快照SHA256：Report `743d071334cb6ae3cae9772690f4a2a033115f49d0979a5c86731ecd3e2137ca`，原来源补查 `a4c9303d837a874bc46ced2d6881febe0d14fe1668af96880949f0a508151e63`，Advanced增量 `6468f84c7c1b7e7a3e41c3d346e4d4b9291ff40e1cd41f95376a6fe11f221578`。只追加本review，未改README/Books/State/合同、未运行Git命令、未使用catchup。

## 11. CS 探测参数权限纠正

收到主任务补充后，定点核对已更正的[Advanced记录](advanced-resume-20261007.md)、[表单原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-20250501/supplement-20261007/advanced-resume-form.raw)与[CS-probe原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/05/_sources/daily-20250501/supplement-20261007/advanced-resume-april-cs-inference.raw)：表单CS勾选实际为`classification-computer_science=y`；探测URL附加的是`classification-computer_science_archives=all`，未证明其分类过滤生效。文件名中的`cs`不授成功CS检查，不能由响应推断未知参数被忽略或网站内部实现。作者已明确修正该权限，认可此项纠正。

主50行查询原本就是全分类主题搜索，未宣称CS过滤；其完整题摘与首批35/9准入校准权限不变。两个零响应仍仅保留实际HTTP/正文和入口异常，不授当日/月内阴性，不作分类覆盖或实现结论。无需为诊断该未知参数另发查询、扩大结果池或重审首50；本轮没有执行这些动作。§10指纹是纠正前读取快照，不代表此后作者文件不变；本节仅追加review，不改变既有DAY等待最终差额验收的停点。

## 12. 17:46 authorREADY 写回验收与 DAY 最终裁决

**复核者：Archimedes，非root作者。结论：通过。DAY最终裁决已给出，不是条件通过。** 本节是最新裁决，取代页首及§10/11当时的等待/未通过停点；历史检查范围与限制不改写。已收到主任务17:34 authorREADY并核实际写回，只检查指定差额、六部分自包含与隔离，没有重读23个已有效候选、44份题摘或附件，没有新增检索或catchup。

主任务的CS/RWKV发现与READY交付是作者提供的执行事实/材料，不是人类授权。已将§6/10/11相应“用户”措辞改为“主任务”；真实用户的禁catchup和旧日期冻结仍有效，不以工具消息的`role=user`信封解除它们或改合同。这一身份修正不改变准入校准。

写回差额逐项通过：Advanced保留表恰35身份、关闭表恰9身份，集合精确等于§7/9经校准的结果；IFC进入关闭，Manicod与Programming screenshots进入保留，无混列或新增候选。九处决定性core均落实原版本/位置与最小采用边界：Coyote基线归因限制、IFC一般语言范围、CoCoDiff训练增强非推理、AutoPrompter9/33非普遍27%、AffectVLM训练目标非收敛/DDP证明、Muyan非stream及WER/格式取舍与速度归因、GLaMoR感受野非sound checker，以及两项评价反侧的具体混杂。后版不回填2025初版。首50包含WebEvolver Apr22、新44提交Apr30～Apr23的口径已区分，Serving综述已纠正为Serving分类。Seed差额只授数值差，CS未知参数不授滤镜生效，两个零响应不授阴性/实现结论；Report/source/Advanced三处写回没有扩大这些权限。

| 正式Report部分 | 本次验收及复用范围 |
| --- | --- |
| §1 结论 | 旧22冻结、新增OpenAI初报1项、合计23家族及有限生产反例边界自包含；没有把来源实查等同全部历史补齐或23篇本轮重新全审。待最终裁决措辞由本节裁决结束。 |
| §2 来源覆盖 | 14个Daily来源均有实际范围、结果与限制；沿用已完成的局部来源复核，不重现作者失败记录。arXiv写明50/446、6重复、44新线索校准35/9、9处core与日期/CS限制；未读396及其他宽列表不变成强制全文队列，也不称全量召回。 |
| §3 候选判断 | 23行结构数量与本轮有效采用范围一致；旧22日期/评分/有效证据及新增OpenAI评分/事故家族处理复用此前验证，不重复语义审阅。35潜在未混入当日候选或评分。 |
| §4 证据与知识整合 | 23项证据小节及既有精确档案引用保留；采用结果沿用有效审阅。OpenAI受限生产命题与Ch66实际已有覆盖/No Change复用，无新增Books写入需验收；不把9项core准入阅读升级为完整方法/性能审阅。 |
| §5 缺口与下一步 | 35身份明确为日期终态保留，其他具名系统/MiMo/历史来源/Seed限制有恢复需求；不用于正面证据、Books、零命中或无遗漏。日归属恢复才定点审对应事件；无须清空月池、全版本或附件。列出的最后普通待办是本次差额裁决，现已完成。 |
| §6 复核 | Gibbs既有局部范围与Archimedes增量校准/写回验收可累积复用，独立作者身份明确，没有抽检冒充全部方法验证。17:34 READY的最终裁决等待现由本节通过解除。 |

**本窗研究与独立验收已达安全终态，没有新普通研究差额。** root可据本裁决同步Report“完成”、§1最终结论、§5“普通待办：无”及§6“通过”，并更新来源记录的裁决停点；这些是落实已给出的裁决，不是再等一轮无差别review。不能同时删除外部隔离、把受阻来源改称全覆盖，或把35线索写成当日正式候选。若以后原始日期/必要证据到达或有具体实质变化，只重开受影响身份及真实归属日；不重跑旧22、整月或全年。

DAY通过表示2025-05-01本轮授权补查（新增窗口仅Apr30、旧22日期冻结）处理至上述安全终态，不表示全部外部来源、全部未确认日期或论文性能主张获证。外部材料不齐本身不再将日报留作进行中。Books既有处置/No Change已经处理，未声称新增书稿整合产出；本轮仍只写此review，不改Report/Books/State/合同/Git。

最终验收快照SHA256：Report `1e40ffc524c5e98718730ef36d9afbf02773498dc66c943e89a89d2e5e382efb`，source `72fa55ad448e9bc90f68bc9bc026fbaefe5601132d3908be3968007a071deb0b`，Advanced `cc0b7f28e28c421d6a42774612528ffff8dc417d2d02b5a85408f23e4ad4e21b`。实际Report校验1份V3通过，六节/23候选/23证据小节齐全；上述三文件本地链接缺失0、行尾空白0、连续表列数异常0。格式结果只作辅助，不代替本节语义裁决；未运行Git命令。
