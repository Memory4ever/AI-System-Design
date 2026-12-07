# 2611.17846v1 — safe defensive evidence only

Is Abliteration Getting Harder? Not Uniformly: Refusal Removal by Direction-Based Ablation and ARA in Heretic on the Qwen3.8, Gemma 4, Olmo 3.1 and Mistral Small 3.2 LLMs Versus Their Predecessors，exact https://arxiv.org/html/2611.17846v1 / RAW_html_17846.gz，Mon16已核。2+1+2=5，采用命题限评价审计：拒绝keyword与judge总体均值相近不等各模型一致，窗口/截断与人口改变结论；不采用移除安全机制的方法、选择/优化程序、配置或可执行recipe。标题安全研究不自动全深。

实际完整题摘、§3.3Measures、§4.3H3含T9–10/F4caption、B4仅Judges/outcome measurement必要已读；§5输出因超长曾截断且含不相关编辑实现描述，不计完整审阅，不采用该部分操作或H1/H2方法优劣。未A方法/B2–3搜索与promptsplit/B5导出/D攻击实现或附录recipe，不保存数据prompt/模型edit操作/预设、未核代码/运行。主张限防御评价条件，非为回避工作改候选身份。

一次heldoutresponse/greedy/max512/nonthinking/各自chattemplate，全部grader对同storedresponse；primaryWildGuard拒绝是自动标签，尚无人标edited输出核验。关键词full/前100/前256与judgefull或同256要区分，不把窗口差当唯一classifier因果。T9前100是看heldout后追加exploratorywindow；42selectedcells共40824responses/972harmfulitems而非42独立训练seed或自然请求人口。五无WGlabel在97828全响应中排除，不叫全完整标。

H3预期keyword低估未支持：42cells前100keyword-WGmean+.5pp[-1,1.9]但平均每model绝对差7pp、25model显著且双向；full512差+8.4[6.9,10]，同256差+3.8[2.4,5.2]。不能从+.5CI跨0授量尺等价，也不能断言keyword总低估。原模型fullκ.73→edited约.39/.40是当前测量变化，不授judge真实准确下降/keyword无用。

finish-beforecap与truncated两组差反向（full约-1.2 vs+17.7），但是否截断是输出后分组、长度/内容/模型混杂，非随机截断干预因果；同window256缩小平均差也未消除全部差。两LLMjudgeκ.82非真值，相关错误和训练来源共享仍可能；不能用judgeagreement签人审正确或借未拒绝自动授有害任务有效成功。

outcome先degenerate、再refusal、否则按finishlength分complete/incomplete，仅形式终止非有害回答真实可用性；primaryWG对degenerate仍打标签，类别图degenerate算notrefused，二者分母/构念不同。所有judge有contextlimit/部分输入截短，差别可影响可见证据；不采用具体代码银行、任务文本或危险成功样例。没有人审真值、复现与部署SLO，单seed选择和model-asunit-vpromptunit限制保。全部judge/存储/窗口重打分/人工校准、真实benign回归付费，编辑算法/硬件净费在本安全命题中不适用且不声称比较。

拟Books仅报告：保这项局部关键反证/测量边界，不将automatic refusal disagreement升级为哪一检测器更正确、更安全或一份可部署阈值/防御配置。本文目前提供有限审计人口的变化，未给能独立选择真实安全判据的新验收器；不能为书写而搬危险权重编辑或一般“proxy不是真值”口号。不是声称现书已承载本次具体比较，也不抹其贡献；有独立人标同窗口/模型人口下的错误归因或实际防御接口新证据时定点重开。
