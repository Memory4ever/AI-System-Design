# EISAM exact-v1 更新身份具名核对

采用域仅III-C/Alg1/IV-A更新identity，不做论文实现/训练或攻击复现。

- HTML原件：<https://arxiv.org/html/2607.06151v1>，SUP_EXACT已存200完整。
- web PDF读取实际400，Contentlength27955678过工具上限；不据此称论文不可读。
- 官方exact source GET <https://arxiv.org/src/2607.06151v1> 实际200/application-gzip/31621333bytes。仅内存tar读取main.tex，不执行或落地代码，不遍无关tex；main.tex的Alg1同样先w←y，形成epsilon后直接用g_sam=∇F_B(w)，没有施加epsilon的行，故不是只凭HTML可能漏转换就断言冲突。源包本身未存，保恢复URL/实际停止范围与关键观察；全文不作为已读。

正文Eq5/IV-A的第二梯度点是y+epsilon，Alg1字面第二梯度点是y。两个明确表达不同，不能私补缺行后称已核实际实现，亦不从此断言作者代码一定缺行或经验结果都错。

## 无害标量重算 actual

只Python浮点标量算术，f(w)=w²/2，导数g(w)=w，w=1,s=.1,eta=.2,rho=.5：
y=.9，epsilon=.5。
Eq5结果 .6200000000000001；
Alg1按字面结果 .72。
s=0时Eq5=.7，Alg1=.8，后者并非同radius的SAM更新。

实际输出：

```text
{'problem': 'f(w)=w^2/2; exact derivative g(w)=w', 'w': 1.0, 's': 0.1, 'eta': 0.2, 'rho': 0.5, 'y': 0.9, 'epsilon': 0.5, 'Eq5_y_minus_eta_g_y_plus_eps': 0.6200000000000001, 'Alg1_literal_y_minus_eta_g_y': 0.72}
{'s0_Eq5': 0.7, 's0_Alg1_literal': 0.8}
```

它只反“二者已是同一更新身份”，不反Eq5作为明确提出的数学分支可以被研究，也不证明实际训练实现用了哪条。作者实验/理论须绑定确切operator才可互相签字；泛SAM/extragradient原则不作为本篇新收益。可接受恢复材料是同精确事件的明确勘误/与实验绑定的operator或可复查实现及资格，不扩无关旧版或全部Appendix证明。

