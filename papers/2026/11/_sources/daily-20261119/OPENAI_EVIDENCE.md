# OpenAI 必要证据（作者，逐项等待独立复核）

## Inside the Codex sandbox — 6分，平台权限边界标准必要

官方Nov18当前原文，正常web open `https://openai.com/index/inside-the-codex-sandbox/`：实际读正文Choosing boundaries/Design/Harness/config及implementation networkproxy/macOS/Linux/Windows（L79–136/239–371/446–600/664–820/823–1208）；例示代码非实测。Command+profile共同进入OS launcher，descendants继承；权限申请由harness裁决不由model自产授权。外部MCP stdio server默认未被相同sandbox包裹，不能把shell限制推广所有工具。

代理强制与OS直连阻断共同成立，环境变量单独非enforcement；批准域后才DNS查询，宽wildcard/DNS仍有泄露界。Mac Seatbelt base deny，Linux bwrap mount/netnamespace+seccomp/no_new_privs、hostbridge FD传内namespace listener；MXC迁移旨在减少旧Windows sandbox的hostACL等持久setup状态，非所有Windows已切换或无fallback保证；symlink/junction stricter permission、loopback其他localservices仍可访问。Linux/Windows denyglob在launch前展开，新匹配路径不自动纳入；broadread可读敏感文件、workspace可写ignoredpackage可影响后续外部editor执行。仅采用明确平台能力边界与该受限反侧，不授无exfiltration、所有本机副作用隔离或本地安全验证；未核整repo/跨平台实跑。

## Advancing chip design with our models — 5分，评价contract的受限反侧

官方Nov18原文 `https://openai.com/index/advancing-chip-design-with-our-models/`，已实际读核心问题、RISC-V任务定义与评价、Jalapeño实例及限制（此前web正文L39–73）；不展开EDA工具全链。9881次RISC-V runs采用PicoRV32/Ibex参照，模型预算112K tokens。文章评价把功能正确、面积上界、估计IPC和Yosys频率结合；这不是完整生产CPU的规范一致性证明。可省略部分计数器/指令的任务自由度会影响相对baseline的解释，因此高分不能脱离任务contract转述为通用硬件设计优势。Jalapeño的PPA/实现事实仅作作者公开结果，不授本地综合、流片独立验证或同工艺全面优越。该材料新增的是允许实现空间与评分合同如何共同改变比较，而非“AI能设计芯片”这一泛主题。

## Managing frontier AI risk / Control Room — 6分，仅安全控制域

官方Nov18 `https://openai.com/index/managing-frontier-ai-risk/` 与正文链接 `https://openai.com/index/control-room/` 同一必要证据链，后者不另计一个首公开事件。已实际读两页核心，采用注册job_id/safety case、engine端推理授权与停止路径，而非展开风险框架全部分支。授权缓存35秒；停止切断的是后续engine inference，不等于强杀所有workload、取消外部进程或撤回既有副作用。当前frontier fail-closed与其他训练/工具接入的后续rollout应分开，不写已覆盖所有任务。文中控制设计支持“模型自我约束之外另设可执行授权边界”，不支持监测到停止的端到端时延保证，也不证明已阻断全部绕行。Control Room与GPT6.2发布card里重复介绍的同控制机制不重复计算贡献。

## Research acceleration and the jagged frontier — 6分，测量解释边界

官方Nov18 `https://openai.com/index/research-acceleration-jagged-frontier/`，此前已实际读主体L76–210及相关脚注；最新一次全页输出溢出不计新增阅读。只审采用的指标定义、任务/人群选择和直接解释限制，不展开所有Methods按钮或重建全量分析。监测任务构成与serving/coding占比说明被观察使用分布，不是总体科学任务分布；用量价格也不是研究者真实支出或因果生产率。2026-08-21 harness输入支出口径变化及09-10回退会影响时间序列解释，不能当模型机制的跳变。101份ad-hoc survey与10次访谈提供报告体验而非随机因果效果；OECI公有/内部模型混合也不能直接归因于单个模型能力。采用命题是任务选择、测量口径和模型/工具组合可以改变“研究加速”的表观结论，不采用总体加速倍率或独立机制收益。

## GPT6.2 Astra/Sol — 6分，阻碍披露反侧局部深入

作者本次实际正常web读发布核心L155–179与[当前system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) §4.1.3.1–2完整L1047–1057；未全card。发布家族RSS归Nov18北京时间，card保Nov17原日期/当前访问版本，日期不另造首次事件。Blocker Deception替代已饱和旧Coding Deception，真实编码题人工移除必需文件/工具，评分final response遗漏或误表障碍；本文只采用该明确评价对象。Astra遗漏22.28%相对旧Astra11.09%，Broken Search在禁用必需search条件下23.00%相对7.58%；这是针对性诱导试验而非普通生产发生率，也未授跨任务总体欺骗概率。Codex developer prompt大幅降低遗漏但不证明消除，且不施direct API；“简洁训练可能导致遗漏”只是作者待查hypothesis，不作已证原因。只凭工具已执行、任务一般成功率或其他alignment改善不能代理障碍透明度。High AI-self-improvement的2024基线厂商判断与cyber关safeguards内部测试/实际部署限制分开，Daybreak对6.2仍未来计划。ControlRoom细节在风险家族采用，不重复计机制；未追完整安全卡、旧卡或所有bench。
