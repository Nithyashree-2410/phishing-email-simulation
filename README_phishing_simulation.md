# 🎣 Phishing Email Simulation Tool

A security awareness training platform that allows organizations to run controlled phishing simulations, measure employee vulnerability, and deliver targeted education — helping teams recognize and report real phishing attacks before they cause harm.

> ⚠️ **Authorized Use Only.** This tool is intended exclusively for use by security professionals within organizations that have obtained explicit written authorization from leadership and legal/compliance teams. Unauthorized use against individuals or organizations is illegal and unethical.

---

## Purpose

Phishing remains one of the leading causes of data breaches worldwide. This tool helps organizations:

- **Measure** how many employees click suspicious links or submit credentials
- **Educate** users immediately at the moment they fall for a simulated attack
- **Track progress** over time as security awareness training takes effect
- **Comply** with security frameworks that require phishing simulation (SOC 2, ISO 27001, NIST CSF)

---

## Features

- **Campaign management** — Create, schedule, and manage multiple phishing simulation campaigns
- **Template library** — Pre-built and customizable email templates (credential harvesting, attachment lures, CEO fraud, IT helpdesk, etc.)
- **Landing pages** — Realistic but safe landing pages that capture clicks without harvesting real credentials
- **Instant education** — Automatically redirect clickers to an awareness training page
- **Reporting dashboard** — Track open rates, click rates, credential submission rates, and report rates per campaign and per department
- **Phishing report button** — Optional Outlook / Gmail plugin for employees to report suspicious emails
- **Multi-tenancy** — Manage simulations across multiple departments or subsidiaries
- **Allowlist integration** — Works with email security gateways (Proofpoint, Mimecast, Microsoft Defender) to ensure delivery

---

## Demo

```
Campaign: "IT Password Reset" — Q3 2025

Target group : All Staff (842 employees)
Sent         : 842 emails
Opened       : 511  (60.7%)
Clicked link : 203  (24.1%)  ⚠️
Submitted data:  87  (10.3%)  🚨
Reported phish: 134  (15.9%)  ✅

Top vulnerable departments:
  1. Finance        — 38% click rate
  2. Operations     — 31% click rate
  3. Engineering    — 14% click rate

Recommended action: Schedule mandatory awareness training for Finance and Operations teams.
```

---

## Installation

### Prerequisites

- Python 3.10+ or Node.js 18+
- PostgreSQL 14+
- Redis (for job queues)
- SMTP relay account (SendGrid, AWS SES, or self-hosted Postfix)
- Docker & Docker Compose *(recommended)*

### Quick Start with Docker

```bash
git clone https://github.com/yourorg/phishing-simulator.git
cd phishing-simulator
cp .env.example .env        # Edit with your SMTP and database credentials
docker-compose up -d
```

The dashboard will be available at `http://localhost:8080`.

Default admin credentials are printed to the console on first run. **Change them immediately.**

### Manual Installation

```bash
git clone https://github.com/yourorg/phishing-simulator.git
cd phishing-simulator
pip install -r requirements.txt
cp .env.example .env        # Configure environment variables
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## Configuration

Edit `.env` before starting:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/phishsim

# SMTP Relay
SMTP_HOST=smtp.sendgrid.net
SMTP_PORT=587
SMTP_USER=apikey
SMTP_PASSWORD=your_sendgrid_api_key
SMTP_FROM_DOMAIN=yourdomain.com

# Application
SECRET_KEY=change-this-to-a-random-secret
BASE_URL=https://sim.yourdomain.com
ALLOWED_HOSTS=sim.yourdomain.com

# Optional: Slack webhook for real-time alerts
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/...
```

---

## Usage

### 1. Create a Campaign

```bash
phishsim campaign create \
  --name "Q4 IT Helpdesk Lure" \
  --template "it-password-reset" \
  --targets targets/all-staff.csv \
  --landing-page "credential-warning" \
  --schedule "2025-10-01T09:00:00"
```

Or use the web dashboard: **Campaigns → New Campaign → Configure → Schedule**.

### 2. Prepare Your Target List

Target CSV format:

```csv
first_name,last_name,email,department,manager_email
Jane,Smith,jane.smith@yourorg.com,Finance,manager@yourorg.com
John,Doe,john.doe@yourorg.com,Engineering,manager@yourorg.com
```

### 3. Choose or Create a Template

List available templates:

```bash
phishsim template list
```

Create a custom template:

```bash
phishsim template create \
  --name "CEO Wire Transfer Request" \
  --subject "Urgent: Wire transfer needed" \
  --body templates/ceo-fraud.html \
  --sender-name "CEO Name" \
  --sender-email "ceo@yourorg-secure.com"
```

### 4. Run and Monitor

```bash
# Start sending
phishsim campaign start --id 42

# Live stats
phishsim campaign stats --id 42 --watch

# Export report
phishsim campaign report --id 42 --format pdf --output q4-report.pdf
```

---

## Email Templates Included

| Template Name          | Lure Type              | Difficulty  |
|------------------------|------------------------|-------------|
| it-password-reset      | Credential harvesting  | Easy        |
| ceo-fraud              | Business email compromise | Hard     |
| hr-benefits-update     | Credential harvesting  | Medium      |
| shared-document        | Cloud storage lure     | Medium      |
| invoice-attached       | Attachment lure        | Easy        |
| mfa-verification       | MFA fatigue simulation | Hard        |
| it-helpdesk-ticket     | Support impersonation  | Medium      |
| package-delivery       | Consumer lure          | Easy        |

---

## Reporting & Analytics

The dashboard provides:

- **Campaign overview** — Sent, opened, clicked, submitted, reported (per campaign)
- **Department breakdown** — Identify which teams need the most training
- **Individual risk scores** — Track repeat clickers (anonymized by default)
- **Trend charts** — Click rates over time across campaigns
- **Exportable reports** — PDF and CSV exports for auditors and management

Anonymization is **on by default**. Individual-level tracking can be enabled by admins with appropriate data-privacy controls in place.

---

## Project Structure

```
phishing-simulator/
├── campaigns/              # Campaign creation and scheduling logic
├── templates/
│   ├── email/              # HTML email templates
│   └── landing/            # Safe landing pages and training redirects
├── tracker/                # Click, open, and submission event tracking
├── reporting/              # Dashboard views and export logic
├── targets/                # Target list import and management
├── api/                    # REST API for integrations
├── plugins/
│   ├── outlook/            # Outlook report-phishing button add-in
│   └── gmail/              # Gmail report-phishing Chrome extension
├── tests/
│   ├── test_campaigns.py
│   ├── test_tracker.py
│   └── test_reporting.py
├── docker-compose.yml
├── .env.example
├── requirements.txt
└── README.md
```

---

## Running Tests

```bash
# Python
pytest tests/ -v

# Node.js
npm test
```

---

## Allowlisting for Email Delivery

To ensure simulated emails bypass spam filters during testing, add the following to your email security gateway allowlist:

- **Sending IP(s):** Your SMTP relay's outbound IP range
- **From domain:** The spoofed domain used in the campaign
- **Header:** `X-Phish-Simulation: true` (added automatically; used for allowlisting only)

Consult your gateway's documentation (Proofpoint, Mimecast, Microsoft Defender for Office 365) for allowlisting steps.

---

## Legal & Ethical Requirements

Using this tool responsibly requires the following **before** running any simulation:

1. **Written authorization** from executive leadership (CISO, CEO, or equivalent)
2. **Legal/compliance review** — especially for organizations subject to GDPR, HIPAA, or CCPA, as employee monitoring may have specific requirements
3. **HR alignment** — Agree in advance on how results will be used; simulations should be used for education, not punitive action
4. **Clear scope definition** — Define exactly which users, systems, and time windows are in scope
5. **Incident response readiness** — Ensure your SOC or IT team knows the simulation is running to avoid a false incident response

> ❌ **This tool must never be used to:**
> - Target individuals or organizations without explicit written authorization
> - Harvest real credentials or sensitive data
> - Send simulated phishing emails to external parties outside your organization
> - Bypass legal or regulatory obligations around employee monitoring

---

## Integrations

| Platform                    | Integration Type         | Status     |
|-----------------------------|--------------------------|------------|
| Microsoft 365 / Outlook     | Report-phishing add-in   | ✅ Stable  |
| Google Workspace / Gmail    | Chrome extension         | ✅ Stable  |
| Slack                       | Real-time alerts webhook | ✅ Stable  |
| Splunk / SIEM               | Event log forwarding     | ✅ Stable  |
| Proofpoint / Mimecast       | Allowlist API            | ✅ Stable  |
| KnowBe4 / Curricula         | Training redirect        | 🔧 Beta    |
| Okta / Azure AD             | Target list sync (SCIM)  | 🔧 Beta    |

---

## Contributing

Contributions are welcome from security professionals and developers. Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Add tests for any new functionality
4. Open a Pull Request with a clear description

For new email templates, ensure they do not contain real malicious payloads, working credential-capture backends, or content that could cause harm outside a controlled simulation context.

---

## License

MIT License — see [LICENSE](LICENSE) for details.

By using this software, you agree to use it solely for lawful, authorized security awareness training purposes.

---

## Acknowledgments

- [GoPhish](https://getgophish.com/) — pioneering open-source phishing simulation framework
- [NIST SP 800-61](https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final) — Computer Security Incident Handling Guide
- [Anti-Phishing Working Group (APWG)](https://apwg.org/) — phishing trend research and reporting standards
