# 2611.17644v1 — standard necessary

Cottage: An Explainable Judge for Text-to-Audio Generation，exact https://arxiv.org/html/2611.17644v1 / RAW_html_17644.gz；Mon16本日公开已核。2+2+2=6标准：MOS点监督→多reasoningdraw的score分布→batch内Thurstone pairprobability reward，改变训练目标/比较对象；REL语义匹配不等OVL感知质量是独立支持，不能以“可解释judge”宣传入选。

实际完整§3–5/Conclusion/Limitations/Ethics、AppB hypersearch及C annotation必要，未逐D例/全部prompt或代码/听音复现。10,362trainclip=2862RELATE+7500XACLE，每clip五validMTurk ratings，OVL不读caption，REL读caption。五人不同不等全样本worker独立；anchor偏差≥2拒、按历史信任/异常分布人为review/reannotate改变有效人口，Masters/US不自动保质量/全英语文化。ICCsingle~.32/k~.70与α~.32，平均有局部reliability不授真实客观gold。$0.40/11clipHIT无时长不能核最低时薪。

SFT teacher Gemini3.1Pro先见MOS再生成理由，OVL不给caption，REL给；理由是知标签的事后蒸馏，不证明忠实内部因果。Qwen2.5Omni7B LoRA64/α128、SFT5epoch、RL KL.04/K8，三seed取median不是CI/每例校准。由Kdraw估μ/σ²，单trajectoryscore对other samplemean，经合并variance+epsilon作GaussianCDF偏好，再对MOS严格大小/tie .5 target的BC求batch均值，外加formatreward等权。Reasoningdraw variance是policy不一致性而非humanMOS uncertainty/校准epistemic真值；高variance软化概率但hardpreference仍可奖更极端方向，不称已证明uncertainty降低/所有score尺度正确。此rankreward不单独识别MOS绝对尺度，SFT与scale约定仍需保。

RELATE/XACLE官方test作ID、PAM/Clotho OOD标注/协议不同，REL原0–10线映1–5与OVL不混分母。表1/2 correlations full高于w/oRL与baseline是有限域；新增监督、SFT/RL额外预算、formatreward/teacher与pairreward未逐项等费/同构消融，不把一切收益唯一归Thurstone/CoT。LCC/SRCC接近不证明无outlier/nonlinearity。美学预测不是原aesthetic人类label且真实录音训练域不同，不能作目标差额单因果。模型/底座及teacher关系保，6bench是4REL+2OVL而非6独立域。

50PAMexamples×3rater blindpair/reorder，55.1REL/57.8OVL胜SFT是排tie winrate、无所采CI不能判稳定优势；偏好解释更贴audio不等faithfulness，未做intervention检理由因果/时间定位。表3仅作者选例，未听音不能独立认证。短<30s，长音/音乐/语音/非英语未验，无exacttimestamps。Sweep SFT/RL5learningrate×rank16/32/64、RLtemp3，选择预算/全部teacher/annotation/采样K8/RL与独立评测均付费；HW/precision/wall/SLO在已读证据未披露，不补吞吐。自动metric仍可被生成优化过拟合，不替人评。

same sole R56标准通过。拟Only：保训练比较对象由pointMOS到distribution-pairprobability的有限变化，与REL/OVL维度及理由偏好分账；不授解释faithfulness/通用音频质量代理。现比较为SFT-v额外RL+format/pair目标/搜索预算，不含同额外预算的point目标、固定variance/无variance或其他pair目标控制，因此不把相关性提高写成“policydraw方差作为偏好uncertainty能稳定改善”的长期训练选择。不是泛“音频局部无价值”，而是具体新目标的控制不足以得出可迁移采用边界；局部新配置与反证值得报告，不再找未披露算法/全附件补贡献。

作者实际Ch31 466–497的score差/胜率识别与训练人口、Ch66 200–210音频proxy次序/量尺/人评权限段作为归属对照，既有总体原则不冒已载本文Thurstone reward；故不签“已有覆盖”整篇，也不为搬单一奖励公式造Books gap。无Books写入，待same sole具体Only核。
