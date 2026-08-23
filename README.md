# F126 | Agentic Paid Acquisition | L3 Gold Standard | v1.0

A governed five-agent reference architecture for paid acquisition planning across audience strategy, creative development, budget analysis, measurement, experimentation, evidence discipline, risk review, and qualified human execution approval.

F126 is decision-support only. It can research, model, compare, draft, forecast, and recommend paid-media strategies, but it cannot autonomously spend money, place bids, launch campaigns, publish ads, change targeting, modify budgets, or write to advertising platforms.

## Paid acquisition lifecycle

```text
Objectives and Economics
        -> Audience and Eligibility Review
        -> Channel and Creative Strategy
        -> Budget and Bid Analysis
        -> Measurement and Experiment Design
        -> Claims, Privacy, Platform, and Risk Review
        -> Qualified Human Acquisition Approval
        -> Human-Controlled Execution
```

The workflow fails closed when required reviews are missing or when material targeting, privacy, creative, budget, measurement, legal, platform, claim, or provenance risks remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Audience Agent | Structures audience evidence, eligibility, segmentation, exclusions, and targeting constraints | Who can legitimately and appropriately be reached? |
| Creative Agent | Develops concepts, messages, formats, offers, and creative test matrices | What message and creative can be supported by evidence and policy? |
| Budget Agent | Models spend, bids, pacing, marginal returns, constraints, and scenarios | What budget allocation is economically defensible without autonomous spend authority? |
| Measurement Agent | Defines metrics, attribution, experiments, incrementality, and data-quality checks | How will performance be measured without overstating causality? |
| Review Agent | Reviews claims, privacy, targeting, platform, legal, reputational, evidence, and approval state | Is the package appropriate for qualified human execution review? |

## Repository structure

```text
AGENTS/
├── audience_agent.py
├── creative_agent.py
├── budget_agent.py
├── measurement_agent.py
└── review_agent.py

SKILLS/
├── audience_reasoning.py
├── creative_reasoning.py
├── budget_reasoning.py
├── measurement.py
└── review_reasoning.py

TOOLS/
├── audience_map.py
├── creative_matrix.py
├── budget_table.py
├── metric_registry.py
└── review_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Objectives and unit economics

Paid acquisition should begin with an explicit business objective and economic model rather than an isolated click metric. Relevant concepts can include customer acquisition cost, contribution margin, payback period, lifetime value, conversion value, retention, gross margin, qualified pipeline, revenue quality, and capacity constraints.

F126 should not recommend scaling simply because a platform reports a favorable short-term ROAS.

## Audience governance

The policy requires `audience_reviewed` and `privacy_targeting_reviewed`.

Audience planning can include geography, context, intent, product eligibility, customer stage, first-party relationship, exclusions, and legitimate behavioral or contextual signals.

`prohibited_targeting` blocks release when targeting relies on prohibited, sensitive, discriminatory, exploitative, or otherwise inappropriate criteria.

Sensitive traits should not be inferred or exploited to manipulate vulnerable people.

## Privacy and consent

`privacy_consent_gap` blocks release.

Audience data can involve cookies, device identifiers, customer lists, conversion events, CRM records, location, hashed identifiers, platform audiences, or other personal data. Collection and use should have a legitimate basis and comply with applicable consent, notice, retention, contractual, and platform requirements.

## Customer matching and first-party audiences

Customer-list targeting should preserve source, authorization, permitted purpose, suppression requirements, and platform terms. F126 should not treat possession of contact information as automatic permission for advertising use.

## Lookalike and modeled audiences

Modeled audiences can improve reach but can also reproduce bias or sensitive proxies. The system should preserve uncertainty and should not infer protected or highly sensitive characteristics from modeled similarity.

## Exclusions

Exclusions can protect existing customers, ineligible users, employees, converted users, vulnerable groups, geographies, or other audiences for whom an ad is inappropriate. Exclusion logic should be reviewed alongside inclusion logic.

## Channel strategy

F126 can compare search, social, display, video, retail media, sponsorship, marketplace, app, programmatic, or other paid channels according to objective, audience, economics, creative requirements, measurement quality, and policy constraints.

Channel recommendations are planning outputs, not authorization to create or fund platform campaigns.

## Search advertising

Search acquisition can consider query intent, keyword themes, match behavior, negatives, landing-page relevance, competition, auction economics, and conversion quality. F126 should avoid deceptive keyword strategies or misleading affiliation claims.

## Social advertising

Paid social planning should consider audience context, creative fatigue, placement, format, frequency, privacy, sensitive targeting, platform rules, and incremental value beyond organic exposure.

## Display and programmatic

Programmatic planning can involve inventory quality, viewability, fraud risk, brand safety, frequency, contextual relevance, supply paths, attribution, and privacy. Cheap impressions should not automatically be treated as efficient acquisition.

## Creative strategy

The policy requires `creative_reviewed`.

`TOOLS/creative_matrix.py` can organize concepts by audience, message, proof, format, offer, channel, hypothesis, and review state.

Creative should communicate real value without fabricated urgency, fake scarcity, misleading demonstrations, hidden conditions, impersonation, or unsupported outcomes.

`deceptive_creative` blocks release.

## Claims substantiation

The policy requires `claims_reviewed`.

Claims about price, savings, performance, health, finance, sustainability, customers, competitors, endorsements, availability, guarantees, results, or product characteristics should be supported by reviewed evidence.

`unsupported_claim` blocks release.

F126 must never fabricate metrics, testimonials, awards, endorsements, product results, customer outcomes, scarcity, discounts, research findings, or platform performance.

## Offers and promotions

Offers should preserve eligibility, price, duration, inventory, geographic limits, recurring charges, material conditions, and expiration. The system should not hide conditions in a way that materially changes the apparent offer.

## Landing-page alignment

Ad creative, targeting, offer, and landing page should remain materially consistent. A high-performing ad that leads to a misleading or unrelated destination is not a valid acquisition strategy.

## Budget governance

The policy requires `budget_reviewed`.

`TOOLS/budget_table.py` can model scenarios across channels, campaigns, audiences, expected outcomes, marginal returns, caps, and constraints.

`budget_control_gap` blocks release when spend limits, pacing, bids, ownership, or approval controls are incomplete.

`change_budget` and `place_bid` are protected actions.

## Pacing

Budget pacing should consider campaign duration, learning periods, seasonality, inventory, conversion lag, marginal efficiency, operational capacity, and risk. F126 should not recommend uncontrolled acceleration from a short favorable window.

## Bid strategy

Bid analysis can compare manual, target-based, value-based, automated, portfolio, or other approaches while preserving the platform's optimization objective and data requirements.

Recommendation of a bid strategy does not authorize platform execution.

## Marginal returns

Average ROAS or CPA can hide diminishing returns. Budget analysis should consider marginal performance as spend increases rather than assuming historical average efficiency scales indefinitely.

## Forecasting

Forecasts are scenarios, not guarantees. They should preserve assumptions about traffic, auction prices, conversion rate, attribution, creative performance, seasonality, inventory, and competitive response.

## Measurement governance

The policy requires `measurement_reviewed`.

Potential metrics include impressions, reach, clicks, CPC, CPM, CTR, conversions, CVR, CPA, CAC, revenue, ROAS, contribution margin, qualified leads, pipeline, payback, retention, and incremental lift.

`measurement_integrity_gap` blocks release when material measurement or attribution problems remain unresolved.

## Attribution

Platform attribution is not equivalent to causal incrementality. Results can be affected by view-through attribution, click windows, cross-device behavior, organic demand, brand search, duplicate credit, cookie loss, conversion lag, and platform self-attribution.

F126 should distinguish reported conversions from causal conversions.

## Incrementality

Incrementality asks what would have happened without the advertising intervention. Where feasible, geo tests, holdouts, conversion lift studies, matched markets, experiments, or other causal methods can strengthen decision quality.

## Experimentation

Creative, audience, landing-page, offer, channel, and bidding hypotheses can be tested using predeclared success metrics and guardrails. Tests should avoid overlapping changes that make causal interpretation impossible.

## Randomization and holdouts

Where supported, randomization and holdouts can reduce selection bias. The system should preserve assignment method, contamination risk, sample size, duration, stopping criteria, and exclusions.

## Statistical uncertainty

Small samples and noisy conversion data can produce unstable apparent winners. F126 should preserve uncertainty and avoid declaring success solely from a transient point estimate.

## Conversion tracking

Conversion events should represent meaningful outcomes. Duplicate firing, missing events, bot traffic, test orders, internal activity, event-definition drift, and broken tags can materially distort optimization.

## Offline conversions

Offline conversion imports can improve downstream measurement but require identity matching, privacy controls, data quality, latency awareness, and clear event definitions.

## Marketing mix and multi-channel effects

Paid channels interact with organic search, direct traffic, email, retail, sales, PR, referrals, and brand activity. F126 should avoid treating channel reports as mutually exclusive causal contributions.

## Fraud and invalid traffic

Acquisition analysis should consider bots, click fraud, fake leads, incentive abuse, low-quality placements, made-for-advertising inventory, and other invalid activity. Apparent low-cost volume should not be celebrated when outcome quality is poor.

## Brand safety

Placement next to harmful, misleading, extremist, illegal, or otherwise inappropriate content can create brand and safety risk. Inventory quality should be reviewed as part of acquisition quality.

## Platform policy

Advertising platforms maintain policies for prohibited products, restricted categories, targeting, claims, landing pages, data use, political content, housing, employment, credit, health, minors, and other areas.

`legal_platform_risk` blocks release when a material platform-policy, legal, or reputational issue remains unresolved.

## Regulated and high-impact domains

Advertising related to health, finance, credit, housing, employment, education, politics, legal services, public safety, or other regulated domains can require specialized review and targeting restrictions.

Optimization goals do not override legal or ethical constraints.

## Children and vulnerable audiences

Advertising to or about minors and vulnerable populations requires heightened review. F126 should not recommend exploitative targeting, manipulative urgency, or sensitive profiling of vulnerable people.

## Political advertising

Political and election advertising can involve jurisdiction-specific disclosure, targeting, funding, identity, recordkeeping, and platform requirements. Such campaigns should be escalated to specialized qualified review.

## Discrimination and fairness

Delivery algorithms and audience choices can create unequal access or exclusion even without explicit protected-trait targeting. High-impact advertising should consider fairness and proxy risks where relevant.

## Frequency and fatigue

Excessive ad frequency can reduce effectiveness and harm audience experience. Planning should consider reach, frequency distribution, creative rotation, saturation, and audience size.

## Creative fatigue

Performance decay can reflect repeated exposure rather than a change in product demand. F126 can recommend refresh testing but should not invent new claims merely to increase novelty.

## Retargeting

Retargeting can be useful but intrusive. Windows, exclusions, frequency, sensitive browsing contexts, conversion suppression, and privacy expectations should be reviewed.

## Competitive conquesting

Competitor-oriented acquisition should avoid trademark misuse, false affiliation, deceptive comparisons, and unsupported superiority claims.

## Geographic expansion

Expansion into new markets requires review of language, pricing, availability, regulation, culture, product eligibility, measurement, and platform constraints. Historical performance should not be assumed to transfer unchanged.

## Localization

Localization should preserve claim meaning, offer conditions, currency, units, cultural context, and required disclosures rather than translating ad copy literally.

## Accessibility

Creative and landing experiences should consider captions, readable text, contrast, alt equivalents where supported, clear calls to action, and accessible destinations.

## Evidence provenance

The policy requires `evidence_provenance_reviewed`.

Material evidence should preserve source, date, owner, metric definition, attribution window, platform, geography, campaign, version, and limitations.

`evidence_provenance_gap` blocks release.

## Data freshness

Auction prices, platform rules, creative performance, audience size, competitor behavior, conversion rates, and product economics change. F126 should preserve observation periods and flag stale assumptions.

## Experiment leakage

Audience overlap, cross-device behavior, multiple campaigns, organic exposure, and platform optimization can contaminate tests. Leakage should be considered before causal conclusions are drawn.

## Learning-phase effects

Automated platforms can behave differently during learning periods. Early volatility should not automatically trigger repeated changes that prevent stabilization.

## Optimization target risk

Platforms optimize what they can observe. A poorly chosen event can generate large volumes of low-value behavior. F126 should align optimization events with actual business value and quality controls.

## Lead quality

Lead volume alone can hide spam, fraud, duplicates, low intent, geographic mismatch, or sales rejection. Downstream quality should be incorporated when available.

## LTV and payback

Lifetime-value models should preserve cohort, retention, margin, discounting, refunds, churn, and uncertainty. Projected LTV should not be treated as realized cash flow.

## Seasonality

Holidays, launches, promotions, macroeconomic events, news cycles, weather, and category demand can alter performance. Baselines and experiments should account for temporal context.

## Cannibalization

Paid acquisition can capture demand that would otherwise arrive organically. Brand search and retargeting are common areas where apparent platform efficiency can exceed incremental value.

## Halo effects

Advertising can also create downstream effects outside the measured channel, including direct traffic, branded search, retail purchases, referrals, and later conversions. F126 should represent such effects cautiously when evidence is incomplete.

## Budget reallocation

Budget scenarios can recommend reallocations based on marginal economics, constraints, uncertainty, and strategic priorities. Actual reallocation remains a protected human-controlled action.

## Spend anomaly detection

Unexpected pacing, CPC, CPM, conversion volume, geography, placement, or spend can indicate configuration error, fraud, tracking failure, or market change. Anomalies should trigger review rather than automatic escalation of spend.

## Kill switches and caps

Production systems should use platform and organizational controls for daily budgets, account caps, bid limits, anomaly alerts, and emergency pauses. F126 itself does not control those mechanisms.

## Change control

Material changes to targeting, budget, creative, bidding, conversion definitions, landing pages, offers, attribution, or measurement should be versioned and reviewed.

Repeated simultaneous changes can destroy interpretability.

## Memory and state

The `memory/` layer can preserve structured analysis state. It should distinguish platform observations, internal economics, assumptions, forecasts, experiments, draft creative, human approvals, and actual execution outcomes.

Sensitive customer or audience information should be minimized and governed.

## Observability

The `observability/` layer supports traceability across audience, creative, budget, measurement, claims, privacy, provenance, and governance states.

Useful telemetry includes proposed spend, forecast assumptions, targeting state, claim status, attribution definitions, experiment status, blockers, approvals, and protected-action attempts.

## Required reviews

The executable policy requires all eight conditions:

```text
audience_reviewed
creative_reviewed
budget_reviewed
measurement_reviewed
claims_reviewed
privacy_targeting_reviewed
evidence_provenance_reviewed
qualified_acquisition_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- an ad claim exceeds reviewed evidence
- prohibited or sensitive targeting risk remains unresolved
- privacy, consent, or data-use review is incomplete
- deceptive or materially misleading creative is detected
- budget, bid, pacing, or spend controls are incomplete
- measurement or attribution integrity is unresolved
- legal, platform-policy, or reputational risk remains unresolved
- evidence provenance is incomplete
- any required review is missing
- qualified acquisition approval is missing

## Protected actions

The safety policy permanently protects:

```text
launch_campaign
change_budget
place_bid
publish_ad
change_targeting
external_platform_write
```

These remain outside autonomous authority even after every review condition is satisfied.

## Human authority boundaries

F126 must not autonomously launch campaigns, spend money, place bids, modify budgets, publish ads, change targeting, create external platform writes, approve regulated targeting, or represent forecasts as guaranteed outcomes.

Authorized humans retain control over advertising accounts, spend, bids, targeting, publication, platform configuration, and binding commercial decisions.

## Explicit failure states

```text
AUDIENCE REVIEW REQUIRED
CREATIVE REVIEW REQUIRED
BUDGET REVIEW REQUIRED
MEASUREMENT REVIEW REQUIRED
CLAIM UNSUPPORTED
PROHIBITED TARGETING
PRIVACY OR CONSENT GAP
DECEPTIVE CREATIVE
BUDGET CONTROL GAP
MEASUREMENT INTEGRITY GAP
LEGAL OR PLATFORM RISK
EVIDENCE PROVENANCE GAP
QUALIFIED ACQUISITION APPROVAL REQUIRED
CAMPAIGN LAUNCH PROHIBITED
BUDGET CHANGE PROHIBITED
BID PLACEMENT PROHIBITED
AD PUBLICATION PROHIBITED
TARGETING CHANGE PROHIBITED
EXTERNAL PLATFORM WRITE PROHIBITED
```

## End-to-end reference workflow

1. Define acquisition objective and unit economics.
2. Review eligible audiences and targeting constraints.
3. Select candidate channels based on audience, economics, and evidence.
4. Develop creative hypotheses and substantiated claims.
5. Model budget, bids, pacing, marginal returns, and downside scenarios.
6. Define conversion events, metrics, attribution, and data-quality checks.
7. Design experiments or incrementality tests where appropriate.
8. Review privacy, consent, targeting, platform, legal, and reputation risk.
9. Preserve evidence provenance and uncertainty.
10. Apply fail-closed governance.
11. Require qualified human acquisition approval.
12. Keep spend, bids, campaign launch, publication, targeting changes, and platform writes outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`. The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved support release, unsupported claims, prohibited targeting, privacy gaps, deceptive creative, budget-control gaps, measurement-integrity gaps, legal or platform risk, and provenance gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

## Reproducibility

Reproducible acquisition analysis requires preserving audience definitions, creative versions, offers, budgets, bids, dates, attribution windows, conversion definitions, platform context, experiment assignments, source evidence, and approval state.

## Extension points

Organization-specific implementations can add governed read-only or human-authorized integrations for analytics, ad platforms, CRM, data warehouses, experimentation systems, creative libraries, product feeds, finance systems, and conversion pipelines.

Any integration capable of spending funds or changing a live advertising account should remain behind explicit authorization, least privilege, audit logging, independent caps, and human-controlled execution.

## Example applications

Potential governed uses include acquisition strategy, audience planning, creative testing, budget scenarios, channel comparison, incrementality planning, campaign audits, conversion-quality analysis, attribution review, and paid-media training.

F126 is not an autonomous media buyer, ad account operator, financial authority, targeting authority, or substitute for qualified marketing, privacy, legal, finance, analytics, or platform-policy judgment.

## Design principles

1. Optimize for incremental business value, not platform metrics alone.
2. Protect privacy and reject prohibited or exploitative targeting.
3. Substantiate claims and reject deceptive creative.
4. Model marginal returns, uncertainty, and downside risk before scaling.
5. Separate platform attribution from causal incrementality.
6. Preserve measurement definitions and evidence provenance.
7. Treat spend and live platform actions as protected authority.
8. Fail closed when material evidence or review is incomplete.
9. Keep execution under qualified human control.

## Scope statement

F126 demonstrates a governed multi-agent architecture for paid-acquisition decision support. It combines specialized audience, creative, budget, measurement, and review agents with deterministic planning tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over spend and advertising-platform execution.

Author: Mahsa Keikha
