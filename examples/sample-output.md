# Sample Skill Output

**User Prompt:**
> *"Build me a self-hosted invoicing and expense tracker web app for my freelance design studio. I need PDF invoice export, recurring invoices, client portal, multi-currency support, and Docker deployment."*

---

## Reuse-First Assessment: Self-Hosted Freelance Invoicing & Expense Tracker

### Requirements Baseline
- **P0 (Must-Have):** PDF invoice generation, recurring invoices, client portal, expense tracking, multi-currency, Docker deployment.
- **P1 (Nice-to-Have):** Branded invoice templates, payment gateway links (Stripe/PayPal), time tracking.
- **Constraints:** Stack: Flexible | License: Self-hosted / internal studio use | Deployment: Docker Compose.

### Top 5 Open-Source Options (Ranked by Coverage & Lowest Customization Effort)

| Rank | Project (Host) | License | Tech Stack | Req. Coverage | Customization Delta | Health |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [Invoice Ninja](https://github.com/invoiceninja/invoiceninja) (`GitHub`) | Elastic-2.0 *(source-available)* | PHP / Laravel / Flutter | ~98% | Config / Theme Only | Very Active |
| 2 | [Crater](https://github.com/crater-invoice-inc/crater) (`GitHub`) | AGPL-3.0 | PHP / Laravel / Vue | ~90% | Config Only | Active |
| 3 | [InvoiceShelf](https://github.com/InvoiceShelf/InvoiceShelf) (`GitHub`) | AGPL-3.0 | PHP / Laravel / Vue | ~90% | Config Only | Active |
| 4 | [SolidInvoice](https://github.com/SolidInvoice/SolidInvoice) (`GitHub`) | MIT | PHP / Symfony | ~80% | Config + Light Fork | Active |
| 5 | [Kimai](https://github.com/kimai/kimai) (`GitHub`) | AGPL-3.0 | PHP / Symfony | ~75% | Config + Plugins | Very Active |

---

### Detailed Breakdown *(Abbreviated Sample)*

#### 1. Invoice Ninja — `https://github.com/invoiceninja/invoiceninja`
- **Host / License / Stack:** GitHub · Elastic-2.0 · PHP (Laravel) + Flutter Web
- **Covers Out of the Box:** All P0s (PDF invoices, recurring billing, client portal, expenses, multi-currency, official Docker Compose) + P1 payment gateways & templates.
- **Customization Gap (Config vs. Code):**
  - *Configuration / Plugins (0 AI codegen):* Studio branding, custom invoice HTML/CSS templates, currencies, SMTP, and Stripe/PayPal keys via UI + `.env`.
  - *Custom Code Needed:* None.
- **Avoided Generation Footprint:** Avoids generating ~100k+ LOC of billing logic, PDF rendering, tax rules, recurring cron jobs, auth, and client portal UI.
- **Pros:**
  - Zero code generation required; official Docker Compose stack works immediately.
  - Battle-tested PDF templates, tax handling, and payment integrations.
- **Cons & Risks:**
  - Uses Elastic-2.0 (source-available, not OSI open source); self-hosting for your own studio is permitted, but reselling as a hosted SaaS is restricted.

*(Entries #2–#5 follow the exact same structure, noting MIT permissiveness on SolidInvoice if strict OSI permissive licensing is preferred.)*

---

### Recommendation & Next Step
**Recommended Base:** **#3 (InvoiceShelf)** for strict OSI open-source (`AGPL-3.0`) with zero customization needed, or **#4 (SolidInvoice)** if you ever plan to commercialize a proprietary fork (`MIT`).

How would you like to proceed?
1. **Adopt & Configure Option #3 or #4** *(lowest environmental & token footprint)*
2. **Compare 2 Options Deeper**
3. **Greenfield Build (Last Resort)**
