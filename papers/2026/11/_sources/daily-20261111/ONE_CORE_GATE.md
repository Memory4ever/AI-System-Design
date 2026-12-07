# 决定准入含糊项：单个核心定点

仅贡献门补读，不称标准Methods完成；拿到决定事实即停止，不因目录/链接额外展开正文。所有仍需日期/notice/必要证据。

## 2611.12732 Sigma-LeWM：拟Y

完整AB原先仅称新增backward/inverse两个loss，不能凭组合准入；[exactv1 §4.3](https://arxiv.org/html/2611.12732v1)给三方向信息约束解释，进一步所需的决定处为§5.7 factorial：同multi-step-forwardbase上，单inverse或backward分别MSE/DCL与联合DCL比较，MSE换DCL会掉performance，联合改善Cube，h5/10与权重扫描还不同。实际机制是latent须同时保留可反推previous state/action的contrastive可辨性，而非仅前向可预测+Gaussian防collapse；故有明确不同约束/局部有效性条件，可进入必要核。信息代数只intuition，不授“严格最大SInformation⇒control最优”；没有由此读其余附件。

## 2611.11499 JoMoHa：拟Y

[exactv1 §4.1 Table3与Case1](https://arxiv.org/html/2611.11499v1)固定保存的同h2，early/later solver加/不加harness四格，later无harness14turn成功，加旧h2则50timeout。具体路径为nested action字段却用literal dotted key查找，环境已clean而harness state没更新；同时no-harness solver也退步，作者把execution interference与solver degradation拆开。故不是“两个模块jointRL分数高”而是保同harness仍因model改变发生执行不兼容的具名反侧，需重审交替训练时的共同identity/反馈；这处足够准入，不默认全算法已核。

## 2611.11365 MG-Cache：拟Y

[exactv1 §3.1 Eq4–5/Table1](https://arxiv.org/html/2611.11365v1)在HunyuanVideo固定probe比较跨prompt normalized drift；modeloutput CV0.1504，15/35/55层CV0.3419/0.3345/0.4195。实际增量是timestep和intermediate layer跨prompt可复用性不对称→offline时间策略与online层策略需分开→不能共用一份静态cachethreshold。统计只local校准证据，不授所有DiT普遍边界/4.18x机制唯一归因。本文在arXiv公开可正常读；不是重试受限Hunyuan机构会话。该单处够贡献门，未审其后算法/评价。CGF45(7)身份后续须轻量核较早公开/出版信号，不直接把v1当全球首次。

## 2611.12311 MNN-Pocket：拟Y（限定）

[exactv1 §2.3 TokenizerDesign](https://arxiv.org/html/2611.12311v1)实际从Qwen3约151K词表按6GiB代表数据频率选64K时，不只删低频项，还保全部special/256bytefallback及每个被选BPE token的完整merge-dependency chain，再作连续ID重映。明确被挑战选择是独立按频率剪枝不保证有效segmentation；模型规模/部署输出层预算必须服从词表依赖。只收这个具体可交付约束，不因fourstage训练、INT4throughput/包发布收全报告，也未默认读其余Methods。root此前具名一处请求至此回应。

## 2611.12122 Agency：拟Y（限定执行成本条件）

[exactv1 §4.2.1 SubtaskStackMachine](https://arxiv.org/html/2611.12122v1)具体按toolcall/args把turn分setup/search/read/edit/test/execute，邻phase成segment、以历史path统计T定义compact时机，保不同phase必要调用/输出后重写context。不是interposition平台存在即准入；关键是同一优化会少cache-read却增加重新input/回找，原§5.3单技术反侧toolbatching少19%steps却加2%cost。准入限“turn数/读缓存与真实priced context重写不是同一成本对象”，不收普遍harness无关或35%无损声明。该find意外同时返回相邻ablation，保实际已读事实但不冒其余完整Methods。

## 2611.12120 SCALE：拟Y（限定内部化接口）

[exactv1 III-C Eq4–5](https://arxiv.org/html/2611.12120v1)把LLM提案限制为observable required/excludedconditions，独立正负例验证后训练neuralparent，leafactivation乘已接受parent/ancestors，并将parentcues交给smallmodelresidualadapter；新parent可与旧parent共存，而非用LLM结论直接覆写模型。决定事实是从外部concept文本到可训练有条件gate的具体表示转换，非泛reflection+pipeline。只收该候选替代设计，不授符号机器人即真实物理、最优知识增长或activecount等于RSS/净省。定点响应提供了相邻III-B/D和IV开头，实际读回，但必要完整评价尚未核，不记Methods完成。

## 2611.12806 LingBot-Touch：拟Y（仅异构表示接口）

精确v1 HTML404、web PDF原18MB超工具长度，正常GET原PDF成功，pypdf读pp1–6到§3.2决定事实（27页未遍Methods/附录）。核心pp5–6不是泛称foundation：不同sensor的几何asset离线对齐/缩放到canonical finger-local空间，固定每sensor/finger的normalization与响应bounds；token地址是time/finger/3D五维，五轴RoPE不依固定taxel数；threephysics浅两层MLP把单taxel两帧6数映射token，sharedHaT再编码。JEPA预测latent而非稀疏近零rawsignal，context/target/predictor角色明确。

决定准入：sensor-local数组索引与幅值无跨硬件语义→显式geometry/address+physics-specific浅接口/共享表示→VLA可消费哪份跨sensor token的新接口。不是因为5000h/成功率或foundation词；对新sensor仍需离线几何/幅值模板，不能写成完全无sensor约束。原PDF Eq1的几何变换为p_i=alpha*tilde_p_i+b，Eq2地址为(t_i,f_i,p_i)，位置仅经Q/K的RoPE进入；这正是决定AB含糊事实的一个核心域。必要完整对照/质量/成本及zero-shot sensor转移尚未审，不记标准完成。
