# API Security Risk Analysis Report

## Executive Summary

This report presents a read-only security assessment of selected public demo
APIs (JSONPlaceholder and ReqRes) to illustrate common API security risks
observed across mobile apps, SaaS platforms, dashboards, and service
integrations. All testing was ethical and limited to publicly available demo
APIs; no exploitation or destructive actions were performed.

Key findings (high level):
- Multiple demo endpoints are openly accessible without authentication (Low).
- Collection endpoints return full datasets without pagination (Medium).
- Server and framework information returned in headers (Low).
- Missing common security headers and rate-limit headers (Low–Medium).

## Scope and Objectives

Scope: Public/demo APIs used for training and safe testing: JSONPlaceholder
(https://jsonplaceholder.typicode.com) and ReqRes (https://reqres.in).

Objectives:
- Demonstrate a safe, read-only methodology to analyze API surface.
- Identify common API security risks and classify them (Low/Medium/High).
- Provide business-friendly explanations, impact statements, and clear
  remediation guidance.

## Methodology

1. Documentation review: Inspect public API docs to identify endpoints,
   parameters, and any stated authentication requirements.
2. Manual testing: Use Postman / Insomnia and Browser DevTools to issue
   read-only requests and capture request/response details and screenshots.
3. Automated scanning: Run `analysis.py` to perform heuristic checks and
   gather structured findings (headers, payloads, status codes).
4. Classification: Map detected issues to Low/Medium/High severity tiers with
   business-oriented descriptions.
5. Reporting: Produce a professional report with evidence placeholders and
   a small portfolio website for presentation.

## Tools Used

- Python 3.x (`requests`, `markdown`) — automated checks and report generation
- Postman / Insomnia — manual request crafting and screenshot capture
- Browser DevTools (Network tab) — header and cookie inspection
- Local HTTP server for demo portfolio: `python -m http.server`

## Tested Endpoints (read-only)

- JSONPlaceholder
  - `GET https://jsonplaceholder.typicode.com/posts`
  - `GET https://jsonplaceholder.typicode.com/comments`
  - `GET https://jsonplaceholder.typicode.com/users/1`
- ReqRes
  - `GET https://reqres.in/api/users?page=2`
  - `GET https://reqres.in/api/unknown`

All requests were GET only and targeted demo endpoints intended for learning.

## Detailed Findings

Each finding below lists: issue, severity, plain-language explanation, business
impact, and remediation steps.

### https://jsonplaceholder.typicode.com/posts  — Status: 200

- Open endpoint (no authentication)
  - Severity: Low
  - Explanation: Public access returns posts without authentication.
  - Business impact: In real systems, unauthenticated endpoints may expose
    content or metadata leading to privacy concerns or data leakage.
  - Remediation: Protect endpoints with authentication and authorize
    appropriate user roles.

- Excessive data exposure (returns full collection)
  - Severity: Medium
  - Explanation: Large responses may include unnecessary fields and increase
    risk of exposing sensitive data.
  - Business impact: Increased surface area for data leakage and performance
    degradation for clients.
  - Remediation: Implement pagination, filtering, and field selection.

- Server information disclosure (`Server`, `X-Powered-By`)
  - Severity: Low
  - Explanation: Headers reveal platform/stack information useful to attackers.
  - Business impact: Easier targeting of known vulnerabilities for disclosed
    versions.
  - Remediation: Strip or obfuscate such headers at the web server/load
    balancer.

- Missing security headers (`X-Frame-Options`, `Strict-Transport-Security`)
  - Severity: Low
  - Explanation: These headers harden browsers against UI-based attacks and
    decrease risk.
  - Business impact: Without these, there's increased risk of clickjacking or
    downgrade attacks in production.
  - Remediation: Add recommended security headers at the application or
    proxy layer.

### https://jsonplaceholder.typicode.com/comments — Status: 200

(Findings mirror `/posts`: open access, large collections, header disclosures,
missing security headers. Same severity and remediations apply.)

### https://jsonplaceholder.typicode.com/users/1 — Status: 200

- Open user data endpoint
  - Severity: Low
  - Explanation: Returns user profile data without authentication.
  - Business impact: In production, this could violate privacy and regulatory
    constraints.
  - Remediation: Enforce authentication and strict authorization checks.

### https://reqres.in/api/users?page=2 — Status: 403 (demo behavior)

- Missing rate limiting headers
  - Severity: Medium
  - Explanation: Responses do not expose standard rate limit headers.
  - Business impact: Absence of rate limiting increases risk of automated
    abuse, scraping and potential denial-of-service from abusive clients.
  - Remediation: Implement per-client rate limiting and include standard
    `X-RateLimit-*` headers.

### https://reqres.in/api/unknown — Status: 403 (demo behavior)

(Similar concerns about rate limiting and header disclosures as above.)

## Severity Definition (business terms)

- Low: Informational or hygiene issues that should be fixed but are not
  immediately exploitable in the context of read-only testing.
- Medium: Issues that could lead to data exposure or service abuse if present
  in production.
- High: Issues that enable unauthorized access, credential leakage, or data
  exfiltration. (None found during read-only testing of demo APIs.)

## Remediation Summary (recommended roadmap)

1. Protect any endpoint exposing user or sensitive data with proper
   authentication and role-based authorization (High priority in prod).
2. Add rate limiting and return standard rate limit headers (Medium).
3. Implement pagination, field filtering, and minimize returned fields
   (Medium).
4. Remove server/framework identifying headers (Low).
5. Add common security headers and enable HSTS in production (Low).

## Evidence and Screenshots

The `analysis.py` script generated a markdown and HTML report. Save manual
request/response screenshots from Postman or DevTools to the `screenshots/`
folder. Recommended filenames (match those used by the auto report generator):

- `screenshots/jsonplaceholder.typicode.com_posts.png`
- `screenshots/jsonplaceholder.typicode.com_comments.png`
- `screenshots/jsonplaceholder.typicode.com_users_1.png`
- `screenshots/reqres.in_api_users?page=2.png`
- `screenshots/reqres.in_api_unknown.png`

Replace the placeholders in the generated HTML or include images in this
document for presentation.

## How to Reproduce (quick)

1. Install dependencies:

```powershell
cd api_security_analysis
pip install -r requirements.txt
```

2. Run the analyzer (generates `analysis_report.md` and `analysis_report.html`):

```powershell
python analysis.py
```

3. Capture screenshots in Postman or DevTools and copy them to
   `screenshots/` with the names above to include them in the report.

## Ethics & Legal

All work is strictly read-only and limited to public demo APIs intended for
testing and learning. Do not run the tool against production systems without
explicit authorization.

---

*End of professional API Security Risk Analysis Report.*
