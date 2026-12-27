# Nov27 Mixpanel 非作者独立复核

实际复核时间：2026-10-04T18:46:16+08:00。

复核者：Carver；作者：Aristotle。本次fresh重读本日适用合同、ROADMAP、FIRST_CALIBRATION、README及单项停点；复核ownership已在root协调聊天告知。未复用别日候选、源响应或验收，不与root20/Ohm15复核冲突。

结论：单项日期、准入、必要受影响安全证据与具体已有覆盖通过；不授27日级完成。

独立解析[本日原RSS](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251127/openai-rss.xml)1245项，缺pubDate0，本窗唯一事件原字段`Wed, 26 Nov 2025 19:00:00 GMT`与原OpenAI URL匹配，BJT2025-11-27T03:00:00+08:00完全落窗。Nov9 aware/Nov25数据交付是调查节点，不改本窗公告日期。

实际读[原OpenAI正文](./raw-security-boundary2.json)首个原公告段L19–60与FAQ64–105，以及[Mixpanel原对照](./raw-primary-counterpart7.json)L269–287。主API未被攻破的厂商声明和第三方frontend analytics账号关联数据导出可同时成立，支持“主要服务未攻破不推出所有账号数据链路无暴露”的局部反证。拟2+2+2=6合理；安全/当前更正信号触发深入受影响核心，当前读取足以支持窄命题，不借成熟MFA提醒或一般安全原则为事件贡献加分。

原文明确姓名/email、粗粒度地点、OS/browser、referrer、org/user IDs可能在导出范围。内容、keys/passwords/payment/credentials及当前FAQ tokens未受影响均属厂商调查权限，不是本复核独立取证或全无风险证明。“没有其他影响证据”不是证明不存在；phishing/social engineering是风险，未给成功攻击数量或防护效果。未展开所有安全附件、vendors或复现攻击。

L19–20明确12/19 clarification补充少量help-center/platform登录ChatGPT用户；不能回填11/26原始冻结版或把更正另算本窗family，当前FAQ亦按当前版。Mixpanel11/27通告只有日字段/无时区，不另给完全落窗事件；11/8检测与OpenAI11/9知情是不同主体/节点。其sessions/credentials撤销、日志取证及新增controls仅厂商处置披露；“未通知即未影响”不授独立安全保证。

实际加载Books context/学习理念/写作指南及当前[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md)资产/主体/数据流/信任转换段、L107–118检测通知段、L328–416端到端observable channels及privacy边界，邻接[Ch71](../../../../../books/part-06-ai-infrastructure/71-multi-tenant.md)L1–50、[Ch73](../../../../../books/part-06-ai-infrastructure/73-production-best-practice.md)L1–65。Ch72确有遗漏channel导致错误all-clear、单组件不得外推端到端安全的具体论证，不是只凭security主题相似。Ch71 evidence plane和Ch73 governance敏感telemetry/owner/evidence/recovery交接自然。

Books决定：已有覆盖，唯一owner `PLATFORM-SECURITY`；具体事故事实仅留报告，实际写入0。不因Mixpanel名称缺位制造长期差额；此为当前书稿采用比较，不声称2025当时书稿状态。没有本单项POST对象。作者可同步单项通过；其余46潜力/负侧、14源有限停止及六部分尚待独立核，不能把剩余普通工作包装external。

本记录仅单项语义验收，机器与日级检查另行记录。未修改README完成字段、共享Books/state/index；不stage、commit、push。
