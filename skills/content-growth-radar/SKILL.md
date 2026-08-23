---
name: content-growth-radar
description: Analyze public or user-authorized short videos from links or local files, separate caption, transcript, OCR and inference evidence, explain hooks and viral signals, preserve samples, compare own work with benchmarks, and generate non-copying topic directions or a Codex learning package. Use when the user asks for 爆点雷达、短视频拆解、对标分析、爆款逻辑、爆点证据、内容增长、拿它想选题、学习这套方法 or 深挖视频观点.
---

# 爆点雷达

Turn the complete workflow from the “提升” chat into a repeatable evidence-based content loop. Do not treat one successful video as a universal growth law and do not copy the source topic or wording.

## Start

1. Accept a public video link, a local file, or user-supplied transcript and screenshots. Do not bypass private, paid, login, or regional access controls.
2. Read [references/workflow.md](references/workflow.md).
3. Inspect available ingestion, transcription, OCR, and optional language-model capabilities before use. A missing API key must degrade to conservative evidence-based analysis rather than produce invented conclusions.
4. Keep source material, analysis evidence, user-authored work, benchmarks, and derived recommendations distinguishable.

## Analyze

1. Label the source as `own` or `benchmark`; record the source URL or file identity and any public performance data.
2. Choose a mode:
   - **Fast scan** for batches: prioritize public metadata and speech; sample key frames only when needed.
   - **Deep analysis** for selected videos: retain the full transcript and inspect more key frames and OCR evidence.
3. Extract caption, transcript, on-screen text, public metrics, and visual observations separately. Preserve uncertainty and conflicts.
4. Return: faithful summary, opening hook, content structure, viral signals with exact evidence, visual/expression signals, transferable methods, risks, confidence, and suggested next topics.
5. When performance numbers exist, compute interaction rates using views as the denominator. Missing or hidden data is unknown, never zero.
6. Save the result as a reusable sample without silently turning an inference into a fact.

## Continue

Offer the route that matches the user's goal:

- **拿它想选题**: combine transferable structure with the user's positioning, history, and real experiences. Ask at most three necessary questions when positioning is unknown; create distinct topics instead of rewriting the source title.
- **学习这套方法 / 深挖我**: package the author's argument, evidence, assumptions, transcript uncertainty, and open questions for Codex. Help the user test hypotheses about their own situation through one or two concrete questions per round, then propose a small observable experiment.
- **账号建议**: compare multiple own-work samples and benchmarks. State sample size and data gaps before claiming a stable pattern.

## Evidence rules

- Keep `caption`, `direct`, `uncertain_transcript`, `uncertain_ocr`, `author_opinion`, `public_metric`, and `inference` distinct.
- Every viral signal needs a source-specific piece of evidence and a separate transfer rule.
- OCR supports what was visible; it does not prove the claim on screen is true.
- A score, recommendation, or predicted topic is an estimate until publishing data validates it.
- Never promise virality, followers, sales, or revenue.
- Never auto-publish, upload, or message third parties without separate explicit authorization.

## Default output

1. 视频结论与证据完整度
2. 开头钩子及其作用
3. 内容结构
4. 爆点逻辑、具体证据、可迁移方法
5. 画面与表达信号
6. 风险与不确定性
7. 五个差异化候选选题，含前3秒、角度和依据
8. 下一步：想选题、学习方法或继续积累样本

When the user wants to produce one selected topic, append a compact `production_handoff` block:

```yaml
production_handoff:
  topic: ""
  opening_hook: ""
  intended_audience: ""
  narrative_beats: []
  direct_evidence: []
  required_assets: []
  uncertainties: []
  prohibited_claims: []
  target_length_seconds: null
```

This is an input contract for `produce-douyin-video`, not proof that the topic will perform. Keep unknown fields empty or explicit; never fabricate assets, metrics, or user experience to complete the block.

Read [references/workflow.md](references/workflow.md) for the evidence schema, metrics, sample loop, and prompt contracts.
