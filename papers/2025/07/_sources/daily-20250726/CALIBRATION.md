# 2025-07-26 Daily：首批采证与提名

唯一窗口 2025-07-25 北京时间，UTC `2025-07-24T16:00:00Z` 至 `2025-07-25T16:00:00Z` 左闭右开。只打开目标日官方来源，不用 Catchup、不请求停查来源、未查全部机构。本页不是候选最终分母。

[官方 CS 公告回放](https://web.archive.org/web/20250725120452id_/https://arxiv.org/list/cs/new)實取 2,315,526 字节，页头 Friday, 25 July 2025；实际解析 413 New、55 Cross、295 Replacement，763 个不同 ID，末条 `2507.16838`，SHA-256 `1104fad68b03bf5a7bc0a31be974352401124922df1189b61b5d358018b76955`。定位先用 [正常可用性查询](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250725120000)，回放时间不是论文公开时分。初轮在 12 个项目相关分类按训练/部署、量化、语音/视觉、测试时选择等题名路由 20 条；实读下表和相邻代表的完整公告摘要，未扫全栏，后续还有其他同义词与议程。

| 窗内原件 | 首批拟议与必查反侧 |
| --- | --- |
| New #66 [PowerTrip](https://arxiv.org/abs/2507.17904v1) | 多站点增加可用区域供电，也拖慢同步训练；选择站点集合而非只均分 job，比较量是 time-to-accuracy。需核真实供电轨迹与训练性能模型区别、迁移/通信和原拓扑收益反转，不能称实际训练墙钟降幅。拟 6，Ch63/36 划 owner。 |
| New #151 [Squeeze10-LLM](https://arxiv.org/abs/2507.18073v1) | <=2 bits 的权重整体压缩带来跨层误差；分别考察 binarization 后 activation 敏感度和输入监督。名义 1.6 bits 的算术不含 layout/scale；核质量、真实存储与可执行内核，勿直接按位宽宣布速度。拟 6，Ch49。 |
| New #175 [Prefix-Confidence](https://arxiv.org/abs/2507.18122v1) | 等到所有候选跑完再选需要先全量花费；用短 prefix 对候选排序再延续，可能调低采样成本，但要核同预算预测风险、早期误淘汰和分布。拟 5，Ch20/44 划 owner。 |
| New #367 [TTS-VAR](https://arxiv.org/abs/2507.18537v1) | 粗尺度未具备可靠的质量排序证据；先保结构多样性，细层再基于历史按指标缩减候选。需核同候选预算的稀释、分阶段成本、生成偏好是否等同真实质量。拟 6，Ch24。 |
| New #377 [GPTQ 与 Babai](https://arxiv.org/abs/2507.18553v1) | 线性层 GPTQ 的误差残差更新可按格最近平面解释，对列顺序、Hessian/Gram、无 clipping 有条件；需核等价的实际顺序与 scale/damping，误差界不认证整模。拟 6，Ch49。 |
| Cross 中当日本档 #446 [SpecASR](https://arxiv.org/abs/2507.18181v1) | 语音条件让后续转写在中间分歧后重新对齐，动态草稿长度和回用已有 draft 是两种不同改动；核验证是否仍守目标、不同音频/条件的质量分母，以及 WER、RTF 和端到端时延分开。拟 6，先核首次源与待采版本；不把 Cross 行当然作新论文。 |

另有 New #169 [T2VWorldBench](https://arxiv.org/abs/2507.18107v1) 题摘提供世界知识分项与人工/VLM 双读出；准入关键是能否隔离视觉真实感、提示遵循和可判的物理行为，不能只给 1,200 条规模与总榜。New #114 [Cloud Native System](https://arxiv.org/abs/2507.18007v1) 完整题摘仅 Kubernetes/自动扩缩与常见资源组合，临时排除，除非找到新 state/测量对照。New #83 为医疗应用，不引领域部署操作、未据任务成效推通用 RAG；New #140 等主旨为攻击构造，不读复现或操作。其他后批按具体变更信号继续，不以标题近邻替代摘要和正式版本确认。

首批须非作者校准。来源继续定位当前日的官方目录、具名事件与 Replacement；不得以本稿状态代终稿。
