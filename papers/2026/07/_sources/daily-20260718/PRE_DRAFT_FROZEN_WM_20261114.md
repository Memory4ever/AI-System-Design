# 15142 冻结World Model完整PRE草稿

唯一owner `MULTIMODAL-WORLD-MODELS` / Ch25。精确v1作者已读§2–6/Fig1–4及必要反证，原2+2+2=6；具名设计反证域深化足止，不追加全项目实现/完整附件。Ch24 owns生成路径，Ch26 owns真实action/controller，均已读相关交接。本项不改两章。

现Ch25“Latent World Model可以绕过像素重建，但不能绕过环境验证”第二段已说明latent自洽不等真实、online model-based RL不外推开放世界；没有明确区分同一个训练流程的高agent return与抽出冻结模型后重新训练policy的standalone资格。拟只在该第二段后→现“为latent predictor提供浅层出口时”前插一段，保两肩不改；另仅本人唯一末注。

## 全部拟插正文

环境验证还须分清被交付的是联合学习的Agent，还是可独立复用的冻结模型。Dyna式训练允许policy与model共同更新、不断补入真实transition；同一流程中的高return因而不自动批准抽出model后作为新policy的训练环境。可以冻结同一checkpoint、重置policy/value，记录仅在imagined环境中学习后回到真实环境的结果，再用独立controller检查model的action响应和关键对象，而不只回放原policy。[受限Pong诊断](https://arxiv.org/html/2607.15142v1#S2)展示了这种资格差额；另在固定replay与相同model-update预算下提高人工指定ball区域的重构权重，可改善部分架构，却不能恢复STORM的action响应，Simulus的return改善也不等rollout明显更真。它不证明所有world model都弱或关键概念是唯一原因，手选失败片更不是频率估计。冻结副本、新policy训练、真实重验与mask制备都付费；standalone检查失败时仍可保留已验的联合训练用途、短想象与真实采样，不由原Agent分数或局部重构改善批准通用simulator。<!-- source-family:SF-2026-ARXIV-2607-15142 -->

## 唯一拟追加末注

- `SF-2026-ARXIV-2607-15142` — Daily2026-07-18补Jul17BJT，exact-v1 §2–6/Fig1–4，原2+2+2=6，设计反证仅采用域深入；只strong-Dyna-v-frozen-new-policy资格差额及controlled offline对照。保20reset/highSD、人工SAM2 ball、手选片非频率、STORM/Simulus负反侧及全部mask/重训/真实重验费；不授全World Model失败或概念唯一因果，未运行artifact。PRE/实际POST以后到事实为准。

未写Books；请same sole完整PRE，若现有正文已承载差额可具体NC，不强求I。
