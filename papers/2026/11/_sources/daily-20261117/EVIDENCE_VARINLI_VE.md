# 2611.17954v1 — same annotator, changed evidence

In the Eye of the Beholder: Human Label Variation in Textual and Visual Entailment；exact https://arxiv.org/html/2611.17954v1 / RAW_html_17954.gz，Mon16资格既有。2+1+2=5：图像比caption信息更多常被推定减歧义→同hypothesis/同annotator配对换证据，分歧可双向变化且标签不变理由仍变，neutral子集模型gap仍在→不能以多数标签/图像额外信息推确定人类理解或模型uncertainty校准。

实际完整题摘/§3–8与Limitations、D的LAC完整定义、F完整稳定性、I全部配对CI/J完整实现；未全A/C/G/H/代码或复现。225原SNLI neutral、按既有VE label平衡挑样，每个版本5同人，2250annotation不是2250独立items；21annotator三作者，非自然任务分布。NLI总先VE，防imagepriming但固定顺序仍可能carryover，不是随机交叉因果。多数标签本身与原gold可变，tie也需单列，不当无争议真值。

平均entropy VE−NLI .07CI[−.01,.15]未分辨不是同等歧义/视觉无用；63下降/85上升/22同entropy换组成，27一致转label、28不变，170/225重构按作者定义不等普遍人类人口概率。850理由pair取170重构子集，一作者全判/第二只101pair，κ.74；157same-label-different-rationale是口头说明变化，不证内部实际因果推理。confidence自报即使split仍高，不等校准或真实正确率。

F配对leaveonevote平均仅本item稳定性非移除一个人全局影响；剔作者剩3–5票不同人数，entropy差变.002CI[−.08,.09]，仍不签视觉一定增加/减少。pool多非母语/允许查词、少人多item相关性，itembootstrap10000不涵全部annotator人口。

13VLM五家族2–27B，zero-shot随机answerletter mapping，一次forward的三optionlogits softmax，不是生成回答/多次采样分布；A100本地，precision/latency/完整预算NotDisclosed。全部VE accuracy更低，I配对CI及neutral81子集仍正gap12.2–41.9pp，说明labelshift非全部解释；neutral-only按VE label筛不等双条件完全匹配，captionshortcut/不同证据/难度/vision读出混杂仍在，不归独一视觉推理弱因果。

TVD/JSD相对五人分布非真实Bayesianlabel人口，entropy一般更高但2模型方向反，11/13高其中10显著；不能说全部uncertainty升。LAC calibration988disjoint原singlegold、alpha.1；与所选225新多标签人口不同，不能自动授该域90%实际coverage或risk控制。APS饱和才选LAC，setsize与人类分歧弱相关不等统一不确定性可靠/不可靠，相关显著比例有多模型多指标选择，不做因果断言。

拟Only：保same-person evidence shift的具体局部反证与标签/理由/信心三个对象，不将neutral精选样本升通用模态必增/减歧义规律或现成生产uncertainty controller。当前无校准到具名consumer的稳定新门槛，不以一般多模态/评价主题映射冒NC；不是因小数据/benchmark本身拒贡献。
