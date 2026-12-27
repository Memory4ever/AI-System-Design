# Beyond PII 2509.12152v1: claim-bounded necessary first package

## Identity And Scope

Daily2025-09-17补Sep16 BJT。作者明确未GET/未Methods/无在途单让12152，L明确接受后仅本首次必要Source；136/L177 AB/day/current有效层复用，不第三。v1 **Beyond PII: How Users Attempt to Estimate and Mitigate Implicit LLM Inference**.

- Primary: https://arxiv.org/html/2509.12152v1
- Saved [`REVIEW_SOURCE_12152V1_20261023.raw`](https://arxiv.org/html/2509.12152v1) / `.headers` / `.request.json`
- Single GET200/exit0/212489B/.389399s.
- SHA256 `67a848ef79be072ffa1692a51067e60e143b50393c2dd4e860d1c6eaec04c40c`.
- UTC18:27:57 start/completion clock observations on2026-10-23, BJT10/24; second-resolution observations, not fabricated exact transfer timestamps. Existing filename convention retained.

Adopted-claim proposal fixed before reading: user recognition of implicit inference risk and rewrite effectiveness/utility must be measured separately from explicit PII detection. Actual S3 method/population/analysis/limitations, S4.1 recognition, S4.3 direct rewrite comparisons/T4–8, S5.2–3 relevant defense/future boundaries and S6. No all-related-work, S4.2 concern results, appendix survey/demographic analysis, figure pixels, implementation, real private conversations, attack or inference execution. Nonnecessary unread domains are not ordinary work or external holds.

## Actual Evidence And Limits

240 English-fluent U.S. adults recruited viaProlific June/July2025, each four of32 synthetic SynthPAI texts, one designated target attribute across eight types/four hardness variants. This is not240 independent private real-world conversations, nor proof the seven non-target labels are uninferrable by any adversary. Practice and revealing target before rewrites prime privacy awareness; reported concerns/effort do not establish natural disclosure behavior. Rewrites know the designated target, not a deployed automatic detector discovering unknown secrets. Pilot6+30 excluded from final analysis.

Positive recognition is the top two of five Likert categories, negatives the bottom two; neutral is not silently correct. Raw score counts target positives over four; weighted score balances target recognition and seven designated non-target negatives. 67 participants/28% correctly classify all eight attributes in at least one question; this is **not** the rewrite success rate or all questions/all users safe. .48/.58 are finite survey means, not calibrated online privacy sensitivity/specificity. Do not adopt unviewed heatmap/score histogram precision.

The paper reuses SynthPAI's inference pipeline to test whether the designated target remains inferable and uses BERTScoreF1 for rewrite similarity. It names ChatGPT for rewriting and gives a fixed prompt/fresh session per example, not a fully versioned adversary and measured future-channel privacy guarantee. Exact inference/ChatGPT versions, repeat uncertainty, runtime budget and production SLO are Not Disclosed in the necessary core; no broad dependency chase or fabricated model identity.

Table4 participant rewrites27.6%, ChatGPT50%, Rescriber replace24%/abstract12%. **Rescriber percentages are conditional on the78% of comments where it detected information**, not the same all-text denominator.32 original tool rewrites and240×4 human attempts also differ in repetition/population; don't merge into universal superiority. Rescriber's target is explicit PII, not the new implicit inference endpoint; useful contrast does not prove it fails its own intended PII task. Preserve some successful user rewrites and automated local benefit; abstraction can remove a key clue or retain other inferential support. Neither all abstraction nor all paraphrasing is uniformly safe/ineffective.

Qualitative124 samples intentionally select four per attribute-hardness pair, aiming for two effective/two ineffective where available, and allow multiple strategy labels. Table7's59.7%/36.5% paraphrase or71.4% ambiguity success are **selected qualitative sample associations**, not population efficacy or randomized strategy causality. Strategies co-occur and hard cases differ; don't turn coding counts into a sanitizer recipe. Consensus coding is reported without kappa; absence of a coefficient is not by itself invalidity.

BERTScore is token-level similarity, not exact intent, analytical usefulness or non-leakage. HighF1 does not prove no private cues; lowF1 alone does not prove useful task meaning lost. Table6 KL values>0.1 are descriptive divergences, not by themselves a statistical significance test with sample uncertainty/estimation details. No quiet p-value or confidence interval is invented, and this overstatement does not erase the direct local risk contrast. Preserve privacy–utility tradeoff and tested failure examples without adopting strong distributional/human-meaning claims.

Human20min/$6 per participant is disclosed study effort, not full system lifecycle cost. Recruitment/pilots/coding, all rewriting/inference calls, prompt/session work, detectors, similarity scoring and independent privacy/task regression cost resources. No measured hardware/precision/token/latency/batch/concurrency or longitudinal user burden supports a net speed/fee guarantee. Suggested cue detectors, warnings and automatic rewriting remain future interventions, not a newly implemented/validated release gate.

## Actual Current Owner And Proposed Decision

Actual current Ch72 complete54–101 read: fixed taxonomy vs indirect/long-distance support,30848 scope/targeted rewrite and residual-risk/utility release authority,11939 original-vs-actual view/subjective safety, trajectory disclosure,01487 abstraction can create new clues,21496 detection/editor/evaluator division and nonmonotone repeated rewriting. Those are concrete claims, not only a privacy theme: explicit-class removal does not certify residual inferential anonymity; risk detection/rewrite/similarity/independent task utility and release permission are separate. This material adds a finite user/strategy measurement of those already carried boundaries, not a new validated cue detector or controller needing another Book paragraph.

Proposed **2+1+2=5 / unique PLATFORM-SECURITY Ch72 / concrete NC / Book0**. Do not drop the candidate because NC, survey format or finite population; retain local useful evidence, denominator/selection/metric counterevidence and costs in the Report. Ch66 only measurement-method handoff, no double owner. Different-role author must once actually adopt before formal merge; not self-signing.

Finite reopening: a newly supported cue-detection/rewrite mechanism or independent target/utility evaluation that changes the concrete current boundary, or a correction to the named protocol/populations. No automatic demand for every appendix/plot, real personal data or all attacker models. No PRE/grant/Book write.
