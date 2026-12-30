# Public GitHub Marketing Skill Benchmark

**Review date:** 2026-12-30
**Purpose:** Select methods that can strengthen HOF's customer-first marketing and communication workflow.
**Scope:** Brand strategy, customer research, positioning, content, copy, social communication and measurement.
**Method:** Qualitative review of public skill descriptions, routing architecture, documented quality gates, repository adoption signals and licence declarations. This is not a controlled performance benchmark.

## Executive finding

Two useful source libraries emerged:

1. **coreyhaines31/marketingskills** — a highly adopted, MIT-licensed marketing skill collection covering copywriting, content, SEO, CRO, analytics, attribution and growth. The public GitHub repository displayed roughly 67,500 stars and 10,100 forks in the inspected search result; a later search snapshot showed approximately 69,200 stars and 10,400 forks. These are time-sensitive repository counters, not proof that every skill is effective.
2. **alirezarezvani/claude-skills / marketing-skill** — an MIT-licensed marketing system with 44 specialist skills, a shared marketing context, a routing layer and explicit quality checks. Its strongest architectural lesson is to load the brand context first and route each task to only the relevant specialist.

HOF should not copy either repository wholesale. It should adopt selected methods, rewrite them in HOF's own operating language and add stronger customer-first and real-estate claim controls.

## Ten relevant skills evaluated

The ten below are a curated shortlist for MREN's needs, not a claim that they are the ten most-starred skills on all of GitHub.

| # | Public skill | Main contribution | Pros | Cons / adaptation needed |
|---:|---|---|---|---|
| 1 | [marketing-context](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/marketing-context) | Persistent positioning, audience, brand voice and competitive context | Strong foundation; reduces repeated intake; encourages all specialists to share the same context | Its default context schema is broad product/SaaS marketing; MREN needs a brand-specific profile and capability evidence register |
| 2 | [marketing-strategy-pmm](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/marketing-strategy-pmm) | Positioning, ICP, differentiation and go-to-market strategy | Structured positioning and source/confidence checks | Can over-centre product features and competitor comparisons; MREN must begin with customer needs and interests |
| 3 | [brand-guidelines](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/brand-guidelines) | Voice, tone and consistency audits | Useful for keeping website, social and campaign communication coherent | Brand consistency alone does not establish customer relevance or proof; pair with customer-insight checks |
| 4 | [customer-research](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/customer-research) | Interviews, feedback synthesis and customer insight | Helps ground communication in actual questions, objections and language | Requires real customer evidence; cannot manufacture research from assumptions |
| 5 | [content-strategy](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/content-strategy) | Content pillars, topic selection and editorial calendars | Connects content to audience needs and a sustained editorial plan | Generic calendar volume can become an output metric; MREN should prioritise customer decision usefulness |
| 6 | [copywriting](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/copywriting) | Headlines, value propositions, page copy and CTAs | Practical conversion structure and message clarity | Conversion pressure can encourage overstatement; add MREN's evidence and trust gates |
| 7 | [marketing-psychology](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/marketing-psychology) | Behavioural principles and decision friction | Helps explain uncertainty, trust, perceived risk and decision-making | Persuasion can become manipulative; prohibit fearmongering, artificial urgency and unsupported certainty |
| 8 | [social-content](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/social-content) | Platform-native social formats and hooks | Encourages channel adaptation and explicit hooks | Platform engagement is not the same as customer value; judge by useful understanding and qualified action |
| 9 | [content-production](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/content-production) | Research-to-publication content pipeline | Supports repeatable production, editing and humanisation | Production machinery can scale weak ideas; strategy and claim review must precede volume |
| 10 | [campaign-analytics](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/campaign-analytics) | Campaign measurement and attribution | Encourages outcome measurement rather than publishing alone | Attribution can be incomplete and platform metrics can be misleading; report definitions, data gaps and limits |

## Additional reference: coreyhaines31/marketingskills

Repository: https://github.com/coreyhaines31/marketingskills
Website: https://marketing-skills.com/
Licence displayed by the repository: MIT.

**Strengths**
- Broad coverage of copywriting, content strategy, customer research, attribution, analytics, SEO, conversion and growth.
- Strong public adoption signal and visible community activity.
- Task-specific skill routing makes it possible to use one or two relevant skills rather than loading the entire library.
- Useful specialist depth for execution and measurement.

**Limitations**
- Much of the library is oriented toward SaaS, growth marketing and conversion optimisation.
- High repository popularity does not prove fit for an African real-estate brand.
- HOF should independently verify the current licence and file provenance before any redistribution.
- Do not import claims, scripts, templates or tool assumptions without review.

## Additional reference: alirezarezvani/claude-skills

Repository: https://github.com/alirezarezvani/claude-skills
Marketing directory: https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill
Licence declared in the marketing skill index/plugin metadata: MIT.

**Strengths**
- Shared context is established before specialist work.
- A routing layer maps tasks to relevant specialist skills.
- The documented system separates positioning, content strategy, copywriting, social content and analytics.
- Its quality gates call for context checks, source attribution, confidence/assumption review and actionable handoffs.

**Limitations**
- Several workflows and examples are software/SaaS-oriented.
- Its prescribed product-marketing-context file path is tool-specific; HOF should use its own canonical brand profile.
- A 44-skill library can create unnecessary complexity if agents load too much at once.
- Its conversion-oriented frameworks need stronger safeguards for property, legal, valuation and investment claims.

## What HOF should adopt

1. **Brand context before execution:** every task reads the correct brand profile.
2. **Specialist routing:** select only the specialist needed for the task.
3. **Customer evidence:** use real enquiries, interviews, objections and feedback; label hypotheses.
4. **Positioning discipline:** one customer, one problem, one central value proposition per deliverable.
5. **Platform adaptation:** adapt the communication to the channel without changing the brand promise.
6. **Production QA:** check message, claims, voice, format and accessibility before approval.
7. **Measurement:** distinguish reach, engagement, qualified enquiries, inspections and transactions; never treat vanity metrics as business outcomes.
8. **Human approval:** drafts are not approvals and approvals are not publications.

## What HOF should reject or constrain

- Blind copying of another brand's visual identity or copy.
- Generic SaaS language applied to real estate without translation.
- Persuasion that relies on fear, fabricated scarcity or guaranteed outcomes.
- Unsupported property verification, title, availability, value, projection or return claims.
- Bulk content volume as a substitute for a meaningful customer insight.
- Treating likes, views or impressions as proof of customer value.
- Loading every specialist skill for every task.

## MREN-specific adaptation

MREN's approved communication principle is customer-first. The slogan remains exactly:

**The market always pays someone. Choose yourself.**

The marketing workflow must explain why MREN exists for the customer/investor. Developers, realtors, creators, agents and property managers are supporting participants, not the central reason MREN exists.

The workflow must also keep a strict separation between communication and product implementation. This benchmark does not authorise changes to MREN code, product architecture, features or technical roadmap.

## Recommendation

Build an original HOF skill around customer-first marketing communication. Use the shared-context and routing architecture from the Alireza library, the specialist breadth of the Corey Haines library, and HOF's existing evidence/approval/handoff standard. Add real-estate-specific truth checks and preserve MREN's approved slogan and customer-first positioning.

## Evidence limitations

- Skill descriptions and repository counters can change.
- This review is qualitative; no controlled head-to-head execution test was run.
- Popularity is a discovery signal, not an efficacy score.
- Licence declarations must be rechecked at the time of any redistribution or code/text reuse.
- Public skill text is research input only; HOF's implementation is independently written.
