# 2023-03-25 Daily：实际报告独立复核

复核者：本对话协调者，非报告作者。读回 §2–5、[原榜、替代路线和分层排除](DISCOVERY.md)、[独立准入与父版校准](ADMISSION_COORDINATOR.md)。核对 23 个首版、5 个意义修订及 1 个开发者公告（29 条）。实际 Fri 24 Mar 三段合计 552 是榜单范围，DataCite 725 是补检母集，都不是候选数量或全网覆盖。

## 实际候选与知识处置

- [TRON §3–4](https://arxiv.org/pdf/2303.12914v1#page=5)的 352× 是特定三模型相对 FPGA_Acc2 的估算 GOPS，非 GPU 部署；[UnAV-100 表1–3](https://arxiv.org/pdf/2303.12930v1#page=7)的 A/V 平均 mAP 和 audio-only tIoU=.9 反转是两个明确切片，Ch23 已按实际消费者区分时间边界；[PTQ reliability 表1](https://arxiv.org/pdf/2303.13003v1#page=6)的浮动收窄与 Class 0 均值下滑同时存在，Ch49 已覆盖逐例与漂移；[MELTR](https://arxiv.org/pdf/2303.13009v1#page=6)消融 33.4 与 33.7 均在配方内，不能冒充固定权重下全差额或免费二阶训练。
- [解耦检索分类 §2.2/表1](https://arxiv.org/pdf/2303.13065v1#page=3)的确版 PDF 确认共享 PLM＋分开读口，数值为解耦、纯 kNN、最佳插值不同列；Ch23 已有各读口的独立验证，不扩大到通用生成检索。[CORA 表1–3](https://arxiv.org/pdf/2303.13076v1#page=7)的开放类与已见类对照有 CC3M 数据差异；[MagicFusion](https://arxiv.org/pdf/2303.13126v1#page=5)合并去噪输出，不混参数或用有限图样证明同预算优势；[GROOD 表2/3](https://arxiv.org/pdf/2303.13148v1#page=7)分纯语义和混合域移，OSCR 与 FPR95 方向不能合并。Ch23/24/66 已覆盖各自局部消费者、写入支持和评价人口职责。
- [提示选择](https://arxiv.org/pdf/2303.13217v1#page=8)TREC 改善与 SST-2 的反侧不推广成群体公平；[合成检测](https://arxiv.org/pdf/2303.13221v1#page=8)的 CLIP 阈值效益非单调且需分开合成训练样本与推断筛查；[CrOC](https://arxiv.org/pdf/2303.13245v1#page=8)改位置权时无监督/线性结果异向，Ch23 的实读责任不重复；[KgCoOp](https://arxiv.org/pdf/2303.13283v1#page=6)新类均值和 base 退步并存，固定模板目标不能推广。
- [越语拒答表1–2](https://arxiv.org/pdf/2303.13355v1#page=4)分别核全组不可答与小难题复核，不从 F1 代理可靠拒答；[合作叙事表4/5](https://arxiv.org/pdf/2303.13360v1#page=7)的人与合成条件分母、修订流程不同，不由通过率比较一般生成能力。Ch66 的完整评价对象和阈值切片已覆盖。[Text2Video-Zero §4.3.1](https://arxiv.org/pdf/2303.13439v1#page=8)的 25 对匹配提示只测文字匹配，不测持久正确性；[ReVersion 表1/2](https://arxiv.org/pdf/2303.13495v1#page=7)三路票份额与组件消融分开，不能称准确率。Ch24 已分离时间参考、关系与外观消费。
- [MAE 前置预训练](https://arxiv.org/pdf/2303.13496v1#page=5)不能把 IG-3B 对 IG-3.6B 归因同训练人口；[BEAR 表2](https://arxiv.org/pdf/2303.13505v1#page=4)的监督/自监督不仅改预训也改读出，比较只揭示排序不稳，已归 Ch66。[Scaling 长尾推导](https://arxiv.org/html/2303.13506v1#S2)以可学习独立块、频率和损失收益假设为前提，Ch7 无须靠此反推任意真实模型学习顺序。[MV-JAR 表1](https://arxiv.org/pdf/2303.13510v1#page=6)的 5% 是下游训练分割，不能说整流水线只见 5%，Ch27 已覆盖采样范围与多样性。
- [Persistent Nature 表1](https://arxiv.org/pdf/2303.13515v1#page=6)确认视角回访与中途单步结果不同向，维持 Ch25 的渲染/物理区分。[概念抑制 表1](https://arxiv.org/pdf/2303.13516v1#page=8)的阈值下聚合与改变/删除原数据不同，不扩大到邻域或所有提示；[VideoTaskformer 表1](https://arxiv.org/pdf/2303.13519v1#page=7)的 56.5/47.0/54.8 区分弱标签、无监督及不同的预训练遮蔽目标，Ch23 已有监督来源与实际任务边界。
- [OpenAI 社区第一帖](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json)的北京时间 03-24 可定，公告只确认受限初期能力、选择和接口披露；不代博客、仓、产品可用时刻。读 Ch78 的合同及授权边界已覆盖，不另立产品节点。
- [BBDM v2](https://arxiv.org/pdf/2205.07680v2#page=8)、[gDDIM v2](https://arxiv.org/pdf/2206.05564v2#page=26)、[Masked Visual Modeling v3](https://arxiv.org/pdf/2209.01540v3#page=10)对父版审新增，分别保 f4/f16 质量反侧、同步数不同 NFE 与 q=3 反侧、5→16 帧非所有指标增。Ch24 与 Ch23 是正确 owner，无须变动。[Versatile Diffusion v3](https://arxiv.org/pdf/2211.08332v3#page=20)的全零图经 CLIP 不等于全零 embedding，只有定性边界，不选通用默认；[Wavelet Diffusion v2](https://arxiv.org/pdf/2211.16152v2#page=7)仅新收 1024 的相关质量和 25 张计时配置，0.59 秒旧版已在 512 出现，移除 attention 与 patch 改动需同时保留，不归因一次小波变换。

## 排除及来源边界

复用首次准入回执所列按理由抽检 #41、#93、#127、#153 与五项父版定位；按风险看 #131 标题与 ID 中摘要冲突已落实为只证确版 PDF，Google VLMaps 旧根稿/仓不重复，OpenAI outage 日期不足不采用。另抽核发现记录的文书包装和纯作者修订时只取差额，不重启全部 Replace；这不是对广义 CS 的逐篇证据审查。机构缺同窗原目录/发布的，按 §5 定点重开，不拿搜索、失败调用或近邻作全覆盖。未见未决书稿或尚可执行的整日工作。

结论：通过。覆盖 29 条实际证据及 Books 决定、来源与日期、具影响的排除和抽样边界；没有 Books 写入需要写后验收。
