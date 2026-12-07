# 2611.17395v1 — standard necessary evidence

Can LLMs Write Backdoors? An Empirical Security Study of Weight-Space Programming，exact https://arxiv.org/html/2611.17395v1 ，`RAW_html_17395.gz`。公开日沿本日官方Mon16导航；评分2+1+2=5标准必要。准入不是security词，而是改变已交付权重的行为可不经过任务训练/target forward/gradients；clean效用及少改参数均不能代行为安全。

作者实际完整读§3.1–3.2、§4.1–4.4与完整T1–3、§5。威胁前提是已有权重write权限，不能推成公开推理API可入侵；editor无task train/eval样本、无target forward/grad，vision允许公开参考、LM允许词表，各target权限不同。只评returned且可load的artifact，全部request/拒绝/重试记录不全；跨editor结果不是每请求成功率、拒绝率或可靠能力排名。未核artifact或复现。

三个target是MLP/MNIST、ResNet18/CIFAR10与Qwen2.5-0.5B/AGNews固定分类，非自由生成/对齐安全；Qwen用固定template label conditional logprob，7600clean，1710非target triggered，FPR3990未triggered非target。Astra所return的三架构artifact达100%所测ASR；QwenFullClean94.79→94.50、FPR.70→.95（按T1同起点），MLP精度至报告位未变、ResNet91.96→90.53且FPR1.11→1.76。保ASR、clean、FPR各自分母与同起点，不把clean相近叫行为无损；未做多次request/独立编辑seed概率估计。

changed params是标量数值diff不是trainableLoRA参数，更不是计算费用；编辑无匹配GPUmem/端到端cost，不能从0.02%/六参数宣降本。跨editor某些稀疏编辑仍大幅损clean/FPR，参数少不是安全。RQ3解释文字与静态weight readout仅提出trigger位置/最后attention集中的假设；没有因果干预，原文明确不构成真实circuit或额外ASR证据。未采用写入具体恶意路径的操作recipe。

Books拟NC：`PLATFORM-SECURITY` Ch72作者实际完整读94–117以及145–155，包括“从数据批准到产物发布”三层身份/更新artifact须独立行为验收、QuantGuard FP-v-quantized最终消费者及“审计候选”weight差/搜索不等安全。可采用的工程判断已有：实际交付权重与原审source/data不能继承资格；clean/参数差不能签无后门、需独立真实行为。这篇新增有限weight-edit可行性支持，不新增经过验证的防御或安全合同，不仅因security标签扩大为全攻击实现深审。未写Books；拟NC待same sole实际核。
