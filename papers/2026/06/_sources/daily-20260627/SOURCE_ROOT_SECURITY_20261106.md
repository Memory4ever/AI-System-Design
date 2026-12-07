# Jun27：三项安全与评价材料的标准必要审阅

root，非 Report 作者，2026-11-06。26590=6、26627=5、26719=5；只补核心方法、关键对照和直接限制。题摘准入与正常日门复用 R107–109，不重新扩源或改旧评分。三个精确 v1 HTML 实际 HTTP200，保存为本目录 `ROOT_BODY_2606.<ID>v1_20261106.html`；未执行代码或复现实验。实际 Books owner 与采用仍待 sole writer 对照，不能把本记录当作已落实。

## 2606.26590v1 TerraProbe

[精确原文](https://arxiv.org/html/2606.26590v1)。实际读 §3.2–3.5、3.7–3.9、3.11、§4.1–4.3 与 §8；未按安全题名默认全量深审附件。

固定 prompt 给完整 Terraform 文件和目标 Checkov finding，三模型各自首次修复，不含迭代/RAG。评价分为目标消警、全量 scanner、validate、plan、plan JSON 比较，随后只对到达终点的案例人审安全意图。scanner 与工具链信号测不同性质，**不是所有关卡严格串行、单调筛减**。plan 用伪凭据且不实际 apply，不能证明真实云权限状态。安全意图也主要由人审 AWS 语义判断，正式 IAM simulator 是后续方向；不能把失败修复称为已识别的模型恶意意图。

主要条件：28 controlled 模块 / 68 TerraDS 模块，每模型106 manifest rows，其中10 unable，96进入 oracle。Gemini-2.5-flash-lite 主结果：80/96目标消警、10/96全扫描干净、87/96 validate、38/96 plan、37/96可比较。controlled23/28、TerraDS14/68可比较；**10/14 deceptive 是 TerraDS 到达 plan 比较并接受人审的条件分母，不是所有生产修复的71.4%**。9/10涉及同一个 CKV2_AWS_11 wildcard restructuring，保留小样本/规则集中边界。scaffold使可达性14/68→45/68，新增31人审中28 intended/3 invalid，属于 harness 敏感性而非原轨道普遍成功率。GPT-4o / Claude3.5Sonnet仅作同 corpus/prompt 的局部跨模型参照。

直接统计反侧：表7多重比较阈值0.01，new-finding差异p=0.015不能写成校正后显著；目标消警p=0.204不能证明两轨道等价或完全不受轨道影响。scanner单点消警不足、安全意图/工具可达性要分开才是可支持的长期命题；未采用作者“排除抽样噪声”等绝对措辞。云实际部署、Azure/GCP、其他scanner/提示策略和多轮修复未经此实验验证。GPU/dtype/生成长度/batch/并发/SLO未披露，不引用线上性能承诺。

必要层：标准完成。建议先比对 Agent/code工具验收中 proxy成功、真实语义、harness失败与条件分母的实际覆盖；不用为新增五层命名强造 Books 缺口。

## 2606.26627v1 Agents That Know Too Much

[精确原文](https://arxiv.org/html/2606.26627v1)。实际读 §3 数据面、§4.1 威胁模型、§6.1–6.3 评价与 Table6、§8 对应开放问题。本文为综述/论证，不是本作者完成的端到端实验；没有逐一重审全部被引 benchmark。

问题在于数据库、文件、RAG、工具、跨会话记忆与多Agent消息会组合成一条数据路径；只观察最终回答或只单测每个面，不能据此保证相同目的/接收者/同意策略在整个执行中成立。§6表按主要数据面、多步执行、显式policy对已有 benchmark 作作者分类，并据此指出缺少共同跨面策略下的端到端测试。本文没有实现该测试，也没有证明“全球不存在框架”；“每项单测通过但组合仍泄漏”是有依据的设计风险，不是本文测得的总体泄漏率。

可以采用的边界：区分最终输出与 query/tool参数/memory写入/内部消息的观察者，联合报告隐私和效用；无输出系统低泄漏不等于可用。各 benchmark 的单项数值、引用论文实现/正式保证未在本次重新核实，不能以此综述代替 primary 实验。DP可组合性、访问控制、检索保护不能因同处管线就共用一个“隐私预算”。长时记忆撤销还涉及缓存和派生对象；作者将统一组合、撤销和证据合同列作开放问题，不能冒充已实现方案。

必要层：标准完成。若现有 Agent/governance owner 已实际解释数据流的跨面传播、外部执行策略与任务效用，具体已有覆盖有效；若仅采用综述的领域上下文，则仅报告也有效。不能因表中 benchmark 名称新就默认深入或整合。硬件、精度、生成负载和 SLO 对本综述不适用。

## 2606.26719v1 FUSE

[精确原文](https://arxiv.org/html/2606.26719v1)。实际读 §3 方法（包括3.3/3.4关键定义）、§4.1–4.2、§4.6–4.9、§5；没遍历附录。数据方生成受限扰动，使下游从这些数据训练时难以学到正常分类；**不是已训练模型的删除/unlearning，也不是阻止抓取或数据访问的权限机制**。方法将随机连续频带丢弃、扰动频谱能量分散正则和高/低频预测约束组合起来，针对简单低通清除高频扰动的失效边界。

主要证据是 CIFAR10/100、SVHN，ResNet18/50、VGG11、DenseNet121、ViT，在训练数据受低通或其他处理后测 clean-test 分类准确率，低准确率代表保护更强。扰动L∞≤8/255，频域半径0.5，作者报告单L40S、Adam初始LR0.001、50/60epochs、五seed。主表支持在这些配置比若干已有UE更耐低通，不支持“任何预处理后始终不可学习”。**§4.7正文称多个JPEG质量接近随机，但表7 JPEG quality10的FUSE准确率54.56%、20时35.16%，并非十分类随机水平；不采用全面抗JPEG叙述。** 低质量压缩能使部分可学习性恢复，测试分布与威胁模型必须保留。

VLM只为初步CLIP ResNet50×4实验：冻结text与大部分visual，仅微调最后视觉块/attention pooling，CIFAR10下约4.28/6.06个百分点下降，不是大规模VLM或生成式预训练不可学习的证明。计算成本只与generator型GUE作受限比较，50000张CIFAR10、batch512、同L40S；未披露精度、并发、在线SLO，且很多UE基线不是learnable generator，不能把此项成本比当所有保护方案优势。

必要层：标准完成。可保留“训练数据扰动的保护依赖下游处理/目标、不能替代访问控制”的具体已有覆盖；若要采用频带联合构造，则先证明现有唯一owner的确缺少这一长期命题，再针对拟写部分加深，不能为了6月补查强作图像保护新章节。

## 后续

交 writer 比较实际章节后由 root 核回这三项真实采用；其他 reader 不重读 Methods。三项当前不计 Books 完成，普通待办仍是 owner/Report 落实。

## 实际已有覆盖与采用通过

root已实际读 Ch66 NL2VC 从intent/spec/proof到独立执行tests的完整段、紧接的VerusSpecGym四类规范反例，以及harness额外控制/原任务可解性/真实goal与effect的分责；26590最小长期命题由`PLATFORM-EVALUATION-SYSTEM`具体承载。root已实际读Ch72完整Trajectory ledger、GAAP跨任务披露log/taint、recipient/purpose与效用组，26627→`PLATFORM-SECURITY`；并实际读Void保护artifact/适应反侧、I2V保护image→transform→consumer及JPEG后效力退化整组，26719→同owner。后者不表示原书已有FUSE频带公式，也不把训练不可学习改写成图像编辑任务的等价实验。

三项候选行与各自独立§4已真实SAVE，root完整读回：原6/5/5与Jun26保持；条件人审分母、非单调oracle、统计阈值、综述权限、JPEG反侧、CLIP支持与全部成本均按必要层限定；不声称未执行的apply、实现核验或复现。三项具体NC采用通过，无Books新增。只闭此三项，不授DAY/FINAL或年度分子；旧3repair始终另计，不并入本日176候选闭环数。
