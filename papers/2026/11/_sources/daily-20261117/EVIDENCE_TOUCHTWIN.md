# 2611.17619v1 — standard necessary / Only proposal

TouchTwin: Scaling Human Touch Data via Real-to-Sim-to-Real，exact https://arxiv.org/html/2611.17619v1 / RAW_html_17619.gz，Mon16本日公开。2+1+2=5标准；准入是visiblepose与force不可等同、measuredtouch驱动replay改变监督标签及受控对照，不因“仿真+video”组合名称入。

作者实际§1核心/Fig2–4caption、§3–5全部。TouchScale选定humanrecordings，双camera拟合subjecthand、codingagents建MuJoCo对象、880glovecell，touch让finger越过可见pose以设压合和力；object只由contact作用，非脚本位置。不补未披露详细forcecontroller/校准算法或完整sim参数。真实glove测量、simreplay计算和Wan2.2外观生成三者证据权限分开：新视角/场景video继承的是sim标签，不能说pixel真实证明相同contact/force，未覆盖palm区模拟力更不能冒glove真测。

T1同firstframe/prompt/seed，simcontrolPSNR18.89vsdepth18.55/firsttext15.36，图像一致性非物理正确ness。contact predictor heldoutrecording F1 .778→.890/missed32.2→13.1，仍13%miss、pressduration1.01→.61s；testclips起始已接触不测onset，未报多seedCI。handpolicy N0VTLA mug-only，pose/vision/touch heldout17/20,15/20,20/20、gripratio.31/1.55/.99；“heldoutrecordings”实际policies都simassets/openloopsim，不能把20/20写真实robot成功。simtest26/36,33/36,35/36，slip≤5mm/setdown≤30mm为合成阈值，非安全。

grip原record1.6–3.7×sim最低支撑说明physicsminimum不唯一识别人实际grip，未授真实forcefull恢复。perturbgrasp/mass/friction/shake产生simsuccess/failure支持该sim参数，不把drops阈值当物理margin，one-to-many不是多份新真实capture。twohand仍slip12–23mm、videos可改未控制detail/继承sim错，robottransfer/diversetasksfuture。未核图像像素/视频/代码/realasset复现，hardware/precision/trainingbudget与E2E时间未披于采用证据，不宣规模提效/实机安全，采集标定/重建/全部sim、生成和policy/真实回归都费。

Books拟Only：有限mug/小heldout/模拟openloop验证支持新增触觉重建证据，但未给可迁移force校准/重放误差控制或实机consumer资格，不能由人类力匹配或新video把sim→真实授权闭合。本报告保pose-v-force与simlabel权限的具名反例，不把未披露的标定/controller细节补成长期开采配方；不是因embodied范围或小模型排贡献，未写Books。待same sole实际核。
