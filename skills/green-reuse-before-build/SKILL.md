---
name: green-reuse-before-build
description: "Search GitHub, GitLab, Codeberg, Bitbucket, and other open-source repository hosts to find existing open-source apps before generating new application code from scratch. Use whenever the user asks to build, scaffold, clone, or create a new app, SaaS, dashboard, MVP, CLI, or tool—or wants to reduce AI compute and energy footprint by customizing mature open-source software instead of vibe-coding boilerplate. Outputs a ranked Top 5 shortlist maximizing requirement coverage with minimal code generation, including pros, cons, and customization gaps."
license: MIT
compatibility: "Requires internet access (Python 3 stdlib, web search, curl, or gh/glab CLI) to query public repository hosts."
metadata:
  author: "Sourour Al-khatib"
  version: "1.0.0"
  category: "sustainability"
  tags: "open-source,green-ai,reuse,discovery"
---

# Reuse Before Build (Eco-Conscious OSS Discovery)

## Mission & Core Rule
Generating entire clone applications from scratch with AI wastes substantial compute, energy, and developer maintenance time—and adds to the flood of redundant repositories.

**HARD GATE:** Do **not** scaffold project directories, initialize frameworks, or generate application code until you have searched for existing open-source alternatives, presented the **Top 5** shortlist below, and received explicit user confirmation on how to proceed.

---

## Energy-Efficient Discovery Guardrails
Keep this research phase itself low-compute and low-token:
1. **Use deterministic search first:** Run `scripts/search_forges.py` (or `gh search repos`) instead of multi-turn web scraping.
2. **Inspect shallowly:** Read only repo metadata, `README.md`, `LICENSE`, top-level directory tree, and dependency manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `docker-compose.yml`).
3. **Never full-clone during discovery:** Do not run `git clone` on candidate repos during evaluation. Fetch raw metadata/files via API or web fetch, capped to the top 10–15 shortlisted candidates.
4. **Defer deep code reading:** Only clone (`--depth 1`) and inspect source internals *after* the user picks an option to customize.

---

## Step-by-Step Workflow

### Step 1: Extract the Requirements Profile
Parse the user's request (and any spec/PRD files already in the workspace) into a concise profile:
- **Domain & Core Problem:** What the app does (e.g., invoicing, Kanban, booking, self-hosted CRM).
- **Must-Have Features (P0):** Core business requirements and non-negotiable workflows.
- **Nice-to-Have Features (P1):** Secondary features, integrations, polish.
- **Target Platform & Deployment:** Web, mobile, desktop, CLI, Docker/self-hosted, serverless.
- **Tech Stack Preference:** Preferred languages/frameworks—or mark *Flexible (prefer lowest customization effort)*.
- **License Constraint:** Commercial SaaS / proprietary fork (prefer MIT, Apache-2.0, BSD, ISC) vs. internal/self-hosted or copyleft-compatible (GPL/AGPL acceptable).

*Clarification rule:* If the request is too vague to search meaningfully (e.g., "build me a business app"), ask at most **2–3 brief questions** before searching. If enough detail is present, proceed directly to Step 2.

---

### Step 2: Multi-Forge Open-Source Search
Search across multiple hosting providers using **2–4 targeted keyword variations** (domain terms, well-known commercial equivalents + `"open source"`, and architectural terms):

1. **Run the bundled multi-forge script** (queries GitHub, GitLab, and Codeberg in parallel):
   ```bash
   python3 scripts/search_forges.py "<query>" --limit 10
   ```
   Optionally pass `--language <lang>` if the user has a strict stack requirement.
2. **Broaden beyond the 3 APIs** using web search or available CLI tools:
   - Other forges: `site:bitbucket.org`, `site:sr.ht` (SourceHut), Forgejo/Gitea public instances.
   - Curated OSS indexes (high signal, low noise): `awesome-selfhosted`, OpenAlternative, AlternativeTo, Selfh.st, F-Droid (for Android).
3. **Collect 10–15 promising candidates** across providers, avoiding duplicate mirrors of the same project.

---

### Step 3: Filter Out Clone Spam & Score Candidates
Read `references/evaluation-rubric.md` for the full scoring weights, anti–AI-slop checklist, and license compatibility matrix.

For each candidate in the pool:
1. **Apply the Anti-Slop Filter:** Eliminate obvious vibe-coded clone dumps (e.g., 1–3 giant commits, no tests/lockfiles, broken/hallucinated READMEs, no license, archived repos, or unmaintained forks with zero original traction).
2. **Verify Real Feature Fit:** Check the repo's README, docs, and manifest files against every P0 and P1 requirement.
3. **Estimate Customization & AI Code Generation Delta:** Classify what it takes to turn the repo into the user's target app:
   - **Config / Theme / Plugin Only (Ideal):** Near-zero code generation (env vars, branding, plugin ecosystem, webhooks).
   - **Light Fork (< 15% delta):** Small targeted edits, custom UI views, or 1–2 add-on modules.
   - **Moderate Modification (15–35% delta):** Extending data models, adding auth/billing/integrations.
   - **Heavy Rewrite (> 35% delta):** Deprioritize unless no closer OSS base exists.
4. **Rank candidates** using the weighted rubric:
   - Requirement Coverage (35%)
   - Minimum Customization / Code-Gen Effort (30%)
   - Project Health & Anti-Slop Quality (20%)
   - License & Stack Fit (15%)

Select the **Top 5** distinct open-source applications. (Only return fewer than 5 if fewer than 5 credible, non-slop open-source apps exist for a highly niche domain—and explicitly state that.)

---

### Step 4: Present the Top 5 Report
Output your findings using this exact structure:

```markdown
## Reuse-First Assessment: <App Name / Domain>

### Requirements Baseline
- **P0 (Must-Have):** <bullet list>
- **P1 (Nice-to-Have):** <bullet list>
- **Constraints:** Stack: <...> | License: <...> | Deployment: <...>

### Top 5 Open-Source Options (Ranked by Coverage & Lowest Customization Effort)

| Rank | Project (Host) | License | Tech Stack | Req. Coverage | Customization Delta | Health |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [Name](url) (`GitHub`) | MIT | TypeScript / Next.js | ~85% | Config + Light Fork | Active |
| 2 | ... | ... | ... | ... | ... | ... |
| 3 | ... | ... | ... | ... | ... | ... |
| 4 | ... | ... | ... | ... | ... | ... |
| 5 | ... | ... | ... | ... | ... | ... |

---

### Detailed Breakdown

#### 1. <Project Name> — <Repo URL>
- **Host / License / Stack:** <Forge> · <SPDX License> · <Primary Stack>
- **Covers Out of the Box:** <Map directly to user's P0 and P1 requirements>
- **Customization Gap (Config vs. Code):**
  - *Configuration / Plugins (0 AI codegen):* <what can be configured>
  - *Custom Code Needed:* <concise scope of missing features/modifications>
- **Avoided Generation Footprint:** <e.g., Avoids generating auth, RBAC, CRUD UI, migrations, and API boilerplate (~15k–25k LOC)>
- **Pros:**
  - <Concrete strength 1>
  - <Concrete strength 2>
- **Cons & Risks:**
  - <Concrete drawback, missing P0, license caveat, or architectural trade-off>

*(Repeat for #2 through #5)*

---

### Recommendation & Next Step
**Recommended Base:** **#<N> (<Project Name>)** — <1–2 sentence rationale explaining why it delivers the highest requirement coverage with the smallest customization footprint>.

How would you like to proceed?
1. **Adopt & Customize Option #<N>** *(lowest environmental & token footprint)* — I will shallow-clone it and draft a minimal modification plan.
2. **Compare 2 Options Deeper** — Inspect specific files/architecture of your top picks before deciding.
3. **Greenfield Build (Last Resort)** — Only if none of the 5 options meet your legal or product constraints (still composing existing OSS libraries/starters rather than generating boilerplate from scratch).
```

---

## Edge Cases
- **Strict Proprietary / Commercial Need:** Highlight copyleft (`AGPL-3.0`, `GPL-3.0`) and source-available (`BSL`, `SSPL`, `Elastic`) licenses prominently under **Cons & Risks** rather than hiding them.
- **No Monolithic Match Exists:** If no single repo covers >50% of P0s, still rank the closest 5 bases—and note where a lightweight composition of 2 mature OSS services (e.g., an existing headless backend + existing admin UI) requires far less code generation than building from scratch.
- **Rate Limits / Offline Errors:** If an API fails or rate-limits, seamlessly fall back to `gh` / `glab` CLI or web search (`site:github.com`, `site:gitlab.com`, `site:codeberg.org`) and note which providers were queried.
