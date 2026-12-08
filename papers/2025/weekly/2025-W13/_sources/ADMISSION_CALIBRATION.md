# W13 独立首批准入转录

主线复核者在当前聊天实际查的原件：两版 MCP transport exact、FlashInfer POD 0.2.4 raw 和官方 tag（非 current docs）、FFN Fusion v1 §§3/5、CFG-Zero v1 §§3–5 表 1/2、Ai2 Paper Finder 的 bandit 链，以及 vLLM 0.8.2 和 MCP Python SDK 1.6.0 的 Release。该批按拟入继续，以下修改计入报告作者回读：

- MCP：一 endpoint 的 POST/GET；GET 可 405，断连 SHOULD NOT 视为取消，通知显式取消，可选恢复不等副作用 exactly-once；SDK release 不能替 Transport revision 签字。
- POD：只以 v0.2.4 tag 静态源码与 Release 对读，保持源码、AOT、PyPI 三件事分开。
- FFN Fusion：不是原串行函数等价。保 §5.3 表 5 的末层反侧，§4.2 的 253B 受单 GPU 显存限制分组，未蒸馏与额外蒸馏分别报告。
- CFG-Zero：表 1 在 epoch 160 已反退，正文 “up to” 不得覆盖表。用 Eq.10 独立推导，Eq.11 印式冲突，不说 exact runtime 已用推导公式。不把速度置零解释成起始噪声置零。
- Paper Finder：多路候选与昂贵判断预算的设计可用；没有独立 bandit 消融，不新立机制 owner。

不涵盖其它候选、vLLM 与 SDK 的所有源码、实际 Books PRE/POST 或最终 §6。CaMeL 只接受非操作性防御边界，不读攻击复现；其余未独立读项保持原最低深度。Ch24/Ch83 主线 W08 写入中、Ch56 有先行写入；不并发改书。Ch17 可提交逐字 PRE，请外部 writer 协调。
