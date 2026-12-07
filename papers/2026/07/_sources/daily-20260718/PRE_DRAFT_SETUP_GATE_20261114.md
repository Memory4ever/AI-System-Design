# Setup gate 15143 完整 PRE

Owner `PLATFORM-SECURITY` / Ch72，原2+2+2=6，具名供应链安全域深入。作者已本人读§3.1–3.2/4/5/6.1/7–8/9.3/10/AppI，same sole R23及后到必要原件独读有效，不执行安装/攻击。已读Ch72管理资产/扩展权限31–45及1927 MICRYSCOPE；same sole实际对照24–55/1924–1936确认当前未承载dependency install即执行代码和resolved identity/config绑定。拟在第二个ComfyUI迁移段SF-COMFYUI-GHSA marker后→“常驻 Agent 的扩展还可能直接继承 runtime…”前插一短段+本人唯一note；前后段与其他notes不改。Ch71租户隔离/Ch73上线责任交接已在本日上下文读取，实施前再定点核实际交接。

## 完整拟正文

为项目建立环境时，依赖安装本身就可能执行第三方代码，不能把后续import或post-install audit当作仍来得及拒绝的第一道门。[受限setup研究](https://arxiv.org/html/2607.15143v1#S3)说明README中的包名、registry及版本会进入执行链；文档能供读取，不等它有权选择新的代码来源。允许安装前，应将请求名称与实际对象、来源/版本、requirements中的隐藏指令及环境配置共同交给可信policy核验，来源须按规范化identity判断而非域名substring；CVE检查只覆盖已知受影响版本，不认证无恶意或完全安全。对已装后的警告与执行前拒绝应分别计数，模型/harness组合的有限反转也不由单一checkpoint解释。原pip命令hook只支持所测路径，uv sync/run、构建后端或间接配置未被调停时不能冒完整gate，未注册名称造成安装失败也不等安全识别。查询包信息、配置展开、已知漏洞与正常项目误拒回归均付费；实际路径、来源许可或核验服务不明时，保隔离环境、已批准依赖集和人工确认，拒绝受影响安装，不先执行再用成功或告警补签许可。<!-- source-family:SF-2026-ARXIV-2607-15143 -->

## 唯一拟末注

- `SF-2026-ARXIV-2607-15143` — Daily2026-07-18补Jul17BJT；exact-v1 §3.1–3.2/4/5/6.1/7–10/AppI必要安全域，原2+2+2=6。仅dependency install已执行代码/名称来源版本与配置的pre-install资格交接。保N30 sweep-vN10单实例、harness/systemprompt混杂、postflag非prevention、pip字符串hook构造内10/11非全路径与substring缺口、正常name/source5/1000非全FPR；不采完整安全resolver/全CVE防护。未执行安装攻击/代码或复现，完整PRE/SAVE/actualPOST按本日真实后到层。

尚未改Books；请same sole完整PRE，不由已读原件预授写入。
