# Candidate Evaluation Rubric & Anti-Slop Filter

## 1. Anti–AI-Slop & Clone-Flood Filter
Public forges are heavily saturated with auto-generated weekend clones. Disqualify or heavily penalize a repo if **2 or more red flags** appear:

### Red Flags (Likely Slop / High Maintenance Risk)
- **Single-dump history:** Created recently with 1–5 massive commits containing thousands of lines and no incremental history.
- **No license file:** Cannot legally be forked or customized safely (treat "All Rights Reserved" / missing license as a blocker).
- **Buzzword/Emoji README with no substance:** Marketing-heavy README lacking real setup instructions, architecture notes, screenshots, or working demo/build steps.
- **Missing engineering hygiene:** No lockfile (`package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `go.sum`, `Cargo.lock`), zero tests, no CI config, or hardcoded placeholder APIs/mock data masquerading as real features.
- **Dead or unmaintained:** Archived repository, unpatched critical dependencies, or no commits/releases in >24 months (exception: stable, finished CLI/utility tools with clean code and zero open security bugs).
- **Clone-of-a-clone fork:** Unmodified or barely reskinned fork of another OSS project (always trace upstream and evaluate the canonical upstream repo instead).

### Platform-Calibrated Traction Signals
Do not bias unfairly toward GitHub star counts:
- **GitHub:** Look for ≥ 50 stars (or ≥ 15 for niche domains), multiple contributors or consistent commit cadence, tagged releases, and active issue resolution.
- **GitLab / Codeberg / SourceHut / Bitbucket:** Star counts are naturally 5–20x lower than GitHub. Weight commit consistency, tagged releases, documentation clarity, clean issue trackers, and packaging (Docker, distro packages, F-Droid, PyPI/npm) above raw stars.

---

## 2. Weighted Scoring Matrix (100 Points)

### A. Requirement Coverage (35 pts)
- **30–35:** Covers 80–100% of P0 requirements and most P1s out of the box.
- **20–29:** Covers 60–79% of P0s; missing items are cleanly additive.
- **10–19:** Covers 40–59% of P0s; provides strong domain core but needs notable feature work.
- **0–9:** < 40% coverage (exclude unless ecosystem is extremely sparse).

### B. Minimum Customization & AI Code-Gen Delta (30 pts)
Evaluate *how easily* the repo adapts to the user's app without rewriting internals:
- **25–30 (Config/Plugin/Theme Only):** Extensible via plugins, webhooks, APIs, env vars, white-label theming, or i18n. Near-zero AI code generation needed.
- **18–24 (Light Fork):** Modular codebase, clear docs, easy local dev setup; missing features fit cleanly into existing patterns (< 15% codebase diff).
- **10–17 (Moderate Fork):** Requires schema changes, auth/billing swaps, or custom frontend screens (15–35% diff).
- **0–9 (High Friction):** Monolithic/tightly coupled, poor docs, complex proprietary build pipeline, or requires ripping out core assumptions.

### C. Project Health & Code Quality (20 pts)
- Active maintenance & recent releases (0–6)
- Automated tests, CI, and reproducible dev setup / Docker Compose (0–6)
- Documentation quality & clear architecture (0–4)
- Organic community / non-slop provenance (0–4)

### D. License & Stack Compatibility (15 pts)
- License fits the user's intended distribution model (0–8)
- Tech stack aligns with user preferences or is mainstream/easy to maintain (0–4)
- Deployment simplicity matches target environment (0–3)

---

## 3. Quick License Compatibility Reference

| License Category | Examples | Proprietary / Closed SaaS Fork? | Self-Hosted / Internal Use? | Key Caution |
| :--- | :--- | :--- | :--- | :--- |
| **Permissive** | MIT, Apache-2.0, BSD-2/3, ISC | Yes | Yes | Retain copyright & license notice (Apache-2.0 includes patent grant). |
| **Weak Copyleft** | LGPL-2.1/3.0, MPL-2.0 | Yes (with conditions) | Yes | Modifications to licensed files/libraries must remain open under same license. |
| **Strong Copyleft** | GPL-2.0/3.0 | Web SaaS: generally yes; Distributed app: no | Yes | Distributing modified binaries requires releasing source under GPL. |
| **Network Copyleft** | AGPL-3.0 | Only if you open-source modifications (or buy commercial license) | Yes (internal only) | Serving modified app over a network triggers source-sharing obligation. |
| **Source-Available** | BSL, SSPL, Elastic, Commons Clause | Restricted (check terms) | Often yes (non-competing) | **Not OSI Open Source.** Flag clearly in Cons & Risks. |
| **No License** | Missing `LICENSE` file | **No** | **No** | Default copyright = All Rights Reserved. Do not recommend as top option. |
