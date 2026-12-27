# 本日浏览器观察

执行日：2026-11-15，Asia/Shanghai。以下是实际渲染目录的定点摘录与停止位置，不是历史网页快照，也不证明目录从未删项。

## 腾讯混元

- URL：<https://hunyuan.tencent.com/research?page=1>，从官方 Research 进入，实际“全部”列表。
- 渲染成功；最早可见 `2026-02-03 Learning from context is harder than we thought`，列表末尾即页脚，没有可见下一页/历史年份入口。
- 原始 HTML 见 [hunyuan-research.html](../../../07/05/_sources/source-hunyuan.html)；它是前端壳，不能单独证明列表内容。
- 一次原生滚动返回不支持后台可见性操作，未绕行或改变设置；改用 DOM 读取，仍见同一全部列表边界。没有把该工具问题当整源外部失败。
- 目标2025历史段未恢复；官方 HunyuanWorld-1.0 README 定点补查另见来源记录。当前首页成功不等于2025-08-02覆盖。

## 智谱

- URL：<https://www.zhipuai.cn/zh/research>，全部、时间排序。
- 初始15项；实际点击一次 `查看更多`，异步完成后末端显示“没有更多...”。
- 最末两项：`2025/12/09 AutoGLM开源：每台手机，都可以成为AI手机`、`2025/12/08 GLM-4.6V：支持原生工具调用的开源多模态模型`；没有2025年8月段。
- Web文本提取初始日期与浏览器本地呈现部分差一天，本日只用来识别目录截断，不据此推算目标日事件。

## Anthropic

- URL：<https://www.anthropic.com/research>。
- 首屏24卡；依次真实点击 `See more` 五次，并逐次检查新增 `article time`。
- 各次页尾：48卡 Jun03 2026；72卡 Mar18 2026；96卡 Jan08 2026；120卡 Sep15 2025；144卡 Apr03 2025。
- 窗口附近连续目录：`Aug 9, 2025 Claude is competitive with humans in (some) cyber competitions`；`Aug 1, 2025 Persona vectors: Monitoring and controlling character traits in language models`；`Jul 15, 2025 Detailed cyber evaluations of Claude 4`。
- 目标日期没有卡片。止于首次越过目标日期的分页，不继续更早页面；这些卡片只作日期导航，未作为144篇研究队列。
- 初始原始响应 [anthropic-research.html](../../../07/05/_sources/source-anthropic.html) 不含后来异步页，不能冒称已保存144卡原始响应；上面是实际UI观察记录。

## ByteDance Seed

- URL：<https://seed.bytedance.com/en/public_papers>。
- 初始 Page1/13，1-20 of247，止2026年；实际 Year 下拉选择2025。
- 筛选后 `Page 1 of 5`、`1-20 of 94`；日期范围 Dec15 2025 至 Jun26 2025，目标落在这一页。
- 窗口附近：`Aug 13, 2025 Seeing, Listening, Remembering, and Reasoning: A Multimodal Agent with Long-Term Memory`；`Aug 4, 2025 Seed Diffusion: A Large-Scale Diffusion Language Model with High-Speed Inference`；`Jul 31, 2025 Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving`；`Jul 24, 2025 Seed LiveInterpret 2.0`。
- 无Aug02项，止当前页，不读其余四页，不把94项当本窗命中数或题摘数。

## Meta

- URL：<https://ai.meta.com/research/>。
- 浏览器渲染成功，为当前2026年模型/研究展示页，不提供目标历史日期段。网页抓取的“无可读行”不是网站不存在。
- 目录恢复与检索权限在来源记录分别说明，不以该页推出目标日零论文。
- 随后实际打开旧 `/research/publications/`，页面明确显示 `Sorry, this content isn't available right now`；不是把首页抓取空响应当论文目录。
- 后续由实际Blog页面的 Publications 链接恢复到 `/results/?content_types%5B0%5D=publication`；它并非旧路径，当前正文混合2026与2019等非单调日期，不能据此跳页推导目标日完整性。

## 小米 MiMo

- URL：<https://mimo.xiaomi.com/>；实际 Paper 8项覆盖2025年，Jun04 MiMo-VL→Sep19 MiMo-Audio。
- Blog 初始8项；实际点击 `More` 后展开15项，按钮变为 `Show less`，没有继续加载入口。末项 `MiMo Humanities and Social Sciences Capability Assessment`，目录不显示这些博客日期；不能把15项作为2025历史Blog完整目录。
- 本日不逐篇打开2026/无日期博客来反推历史；Paper段与Blog段的证据权限分开。

## GLM-4.5 官方旧Blog

- URL：<https://z.ai/blog/glm-4.5>；网页抓取无可读行，浏览器实际渲染成功。
- 页首 `2025-07-28 · Research`，标题 `GLM-4.5: Reasoning, Coding, and Agentic Abililties`；核心说明355B/32B active与106B/12B active的两个模型、thinking/non-thinking模式。
- 只据此确认窗前官方发布，未对其benchmark做本日证据审阅或采用；不因Tech Report链接后来指向2508.06471而把Jul28事件搬到Aug02。
- 取得这个具体旧Blog不等于已恢复智谱Research整个Aug02日片。`glm45-blog.html`只是抓取到的598bytes页面壳；本节保留真实UI观察，不冒称壳中保存完整正文。
