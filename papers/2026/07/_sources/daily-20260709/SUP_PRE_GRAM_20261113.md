# GRAM 唯一owner窄稿（尚未保存Books）

`TRAIN-PRETRAINING`，Ch28现有SGTM限制段（当前425行）之后、预训练定期安全判断段之前；仅新增下段和章末本人note，不改已有正文。作者已读当前owner段前后及Ch27末/Ch29开篇，非作者R3必要域与具体gap成立，仍须逐字PRE/root写位。

## 拟正文

当一次训练还要交付不同的能力组合时，“某一部分能删除”与“多部分能共同启用”是两项验收。可以让每层MLP保留共享core、另加按数据域分责的小模块：目标域batch同时经过core和对应模块，却只以受控概率允许其梯度更新core；普通batch则偶尔启用一个随机模块，使core学习适应模块在场与缺席。前者放开越多，能力越可能泄漏到共享参数；后者过强也会干扰core和保留域，不能把训练随机启用当作任意组合稳定的证明。[一条受限模块化预训练分支](https://alignment.anthropic.com/2026/modular-pretraining/)在所测profile下近似多份数据过滤模型，却仍需把每个部署profile的保留、移除及有限再学习结果分别验收；其单模块与全部模块组合对照不覆盖所有子集，优于相加LoRA的原因也尚未确立。额外模块容量、域标签、分区optimizer、组合校准和完整训练/回归均付费。较大的compute-normalized忘却差距不表示绝对能力更低，loss代理更不能替下游滥用或安全保证；标签、纠缠能力、后训练或组合质量失配时，保留已核过滤模型/独立adapter与显式输出、工具授权，不因可删除模块取消部署门禁。

## 拟本人note

- `SF-2026-ANTHROPIC-GRAM` — Daily2026-07-09补Jul08；July8官方技术博客与 [arXiv exact-v1](https://arxiv.org/html/2607.08077v1) §2–6/8–9（July9提交，仅补证不移事件归属），2+3+2=7。只多profile训练—部署组合条件差额；保p_as共享泄漏/p_cr过强、图5有限single/all非全子集、CR非绝对能力/吞吐、512条有限恢复预算、2B/5B单run与5B异常、loss非下游/production/posttraining及全费。未读代码/全附录、未复现。实际PRE/窄写/POST以后到事实为准。
