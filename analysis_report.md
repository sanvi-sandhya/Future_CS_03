# API Security Analysis Report

## Executive Summary

This report contains an ethical, read-only security review of public/demo APIs (JSONPlaceholder and ReqRes). Testing was limited to non-destructive GET requests to publicly documented endpoints. The goal is to identify common API security risks (unauthenticated endpoints, excessive data exposure, missing rate limits, information disclosure, missing security headers) and provide clear, business-friendly remediation recommendations.

## Methodology and Tools

- Scope: Only public/demo APIs listed in the project configuration. No attacks, fuzzing, or authenticated requests were performed.
- Tools used: Python `requests` (scripted checks), the included `analysis.py`, Browser Developer Tools (recommended for live inspection), and Postman/Insomnia for manual verification (recommended). The script generated this markdown and an HTML view at `analysis_report.html`.
- Approach: For each endpoint the script performed a GET request and checked HTTP status, response size, JSON content, headers (rate limiting, security headers, CORS), and query-parameter patterns that may contain tokens.
- Evidence: The report embeds links to response captures in the `screenshots/` folder and the HTML version `analysis_report.html`.

## Findings (by endpoint)

## https://jsonplaceholder.typicode.com/posts
**Status:** 200
**Status:** 200

**Evidence:** [Request/Response (text)](screenshots/jsonplaceholder.typicode.com_posts.txt) · [Response JSON](screenshots/jsonplaceholder.typicode.com_posts.json)

<div class="finding severity-Low">
- **Low**: Open endpoint  
  - Explanation: Endpoint accessible without authentication.
  - Remediation: Require proper authentication mechanisms for sensitive endpoints.
</div>
<div class="finding severity-Medium">
- **Medium**: Excessive data exposure  
  - Explanation: Response returns a large list of items that may include sensitive data.
  - Remediation: Implement pagination, filtering, or reduce fields returned.
</div>
<div class="finding severity-Low">
- **Low**: Server information disclosure  
  - Explanation: Response includes `server` header revealing platform details.
  - Remediation: Remove or obfuscate server/technology headers.
</div>
<div class="finding severity-Low">
- **Low**: Server information disclosure  
  - Explanation: Response includes `x-powered-by` header revealing platform details.
  - Remediation: Remove or obfuscate server/technology headers.
</div>
<div class="finding severity-Low">
- **Low**: Missing security header  
  - Explanation: Response lacks `x-frame-options` header which helps prevent common attacks.
  - Remediation: Add the appropriate security header to responses.
</div>
<div class="finding severity-Low">
- **Low**: Missing security header  
  - Explanation: Response lacks `strict-transport-security` header which helps prevent common attacks.
  - Remediation: Add the appropriate security header to responses.
</div>

## https://jsonplaceholder.typicode.com/comments
**Status:** 200

**Evidence:** [Request/Response (text)](screenshots/jsonplaceholder.typicode.com_comments.txt) · [Response JSON](screenshots/jsonplaceholder.typicode.com_comments.json)

<div class="finding severity-Low">
- **Low**: Open endpoint  
  - Explanation: Endpoint accessible without authentication.
  - Remediation: Require proper authentication mechanisms for sensitive endpoints.
</div>
<div class="finding severity-Medium">
- **Medium**: Excessive data exposure  
  - Explanation: Response returns a large list of items that may include sensitive data.
  - Remediation: Implement pagination, filtering, or reduce fields returned.
</div>
<div class="finding severity-Low">
- **Low**: Server information disclosure  
  - Explanation: Response includes `server` header revealing platform details.
  - Remediation: Remove or obfuscate server/technology headers.
</div>
<div class="finding severity-Low">
- **Low**: Server information disclosure  
  - Explanation: Response includes `x-powered-by` header revealing platform details.
  - Remediation: Remove or obfuscate server/technology headers.
</div>
<div class="finding severity-Low">
- **Low**: Missing security header  
  - Explanation: Response lacks `x-frame-options` header which helps prevent common attacks.
  - Remediation: Add the appropriate security header to responses.
</div>
<div class="finding severity-Low">
- **Low**: Missing security header  
  - Explanation: Response lacks `strict-transport-security` header which helps prevent common attacks.
  - Remediation: Add the appropriate security header to responses.
</div>

## https://jsonplaceholder.typicode.com/users/1
**Status:** 200

**Evidence:** [Request/Response (text)](screenshots/jsonplaceholder.typicode.com_users_1.txt) · [Response JSON](screenshots/jsonplaceholder.typicode.com_users_1.json)

<div class="finding severity-Low">
- **Low**: Open endpoint  
  - Explanation: Endpoint accessible without authentication.
  - Remediation: Require proper authentication mechanisms for sensitive endpoints.
</div>
<div class="finding severity-Low">
- **Low**: Server information disclosure  
  - Explanation: Response includes `server` header revealing platform details.
  - Remediation: Remove or obfuscate server/technology headers.
</div>
<div class="finding severity-Low">
- **Low**: Server information disclosure  
  - Explanation: Response includes `x-powered-by` header revealing platform details.
  - Remediation: Remove or obfuscate server/technology headers.
</div>
<div class="finding severity-Low">
- **Low**: Missing security header  
  - Explanation: Response lacks `x-frame-options` header which helps prevent common attacks.
  - Remediation: Add the appropriate security header to responses.
</div>
<div class="finding severity-Low">
- **Low**: Missing security header  
  - Explanation: Response lacks `strict-transport-security` header which helps prevent common attacks.
  - Remediation: Add the appropriate security header to responses.
</div>

## https://reqres.in/api/users?page=2
**Status:** 403

**Evidence:** [Request/Response (text)](screenshots/reqres.in_api_users_page_2.txt)

<div class="finding severity-Medium">
- **Medium**: Missing rate limiting  
  - Explanation: API response does not include rate limit headers.
  - Remediation: Implement and expose rate limiting to prevent abuse.
</div>
<div class="finding severity-Low">
- **Low**: Server information disclosure  
  - Explanation: Response includes `server` header revealing platform details.
  - Remediation: Remove or obfuscate server/technology headers.
</div>
<div class="finding severity-Low">
- **Low**: Missing security header  
  - Explanation: Response lacks `strict-transport-security` header which helps prevent common attacks.
  - Remediation: Add the appropriate security header to responses.
</div>

## https://reqres.in/api/unknown
**Status:** 403

**Evidence:** [Request/Response (text)](screenshots/reqres.in_api_unknown.txt)

<div class="finding severity-Medium">
- **Medium**: Missing rate limiting  
  - Explanation: API response does not include rate limit headers.
  - Remediation: Implement and expose rate limiting to prevent abuse.
</div>
<div class="finding severity-Low">
- **Low**: Server information disclosure  
  - Explanation: Response includes `server` header revealing platform details.
  - Remediation: Remove or obfuscate server/technology headers.
</div>
<div class="finding severity-Low">
- **Low**: Missing security header  
  - Explanation: Response lacks `strict-transport-security` header which helps prevent common attacks.
  - Remediation: Add the appropriate security header to responses.
</div>

## Business Impact

The issues identified are common in publicly exposed APIs and vary in business impact:

- **Open/Unauthenticated Endpoints (Low/Medium):** Public demo APIs commonly allow unauthenticated reads. In production, this could expose user data or internal information leading to reputational damage and privacy violations.
- **Excessive Data Exposure (Medium):** Returning large collections without pagination increases data leakage risk and can expose sensitive fields; it may also cause higher hosting costs and slower client performance.
- **Missing Rate Limiting (Medium):** Without rate limits, attackers can abuse endpoints for scraping or create denial-of-service conditions, impacting availability and incurring operational costs.
- **Information Disclosure via Headers (Low):** Server and framework headers give attackers reconnaissance information that may simplify targeted attacks.
- **Missing Security Headers (Low):** Absence of headers like `Strict-Transport-Security` or `X-Frame-Options` can increase the chance of downgrade, clickjacking, or similar web-level risks.

## Remediation Summary (Actionable)

- **Require authentication/authorization** for any endpoint that returns user or business-sensitive data. Use token-based auth (OAuth2, JWT) and enforce least-privilege scopes.
- **Limit returned fields and paginate** collection endpoints. Adopt field filtering and server-side pagination with reasonable defaults (e.g., 25–100 items per page).
- **Implement rate limiting and quotas** (e.g., 1000 requests/hour per API key) and expose standard rate limit headers (`X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`).
- **Remove or mask server technology headers** in production responses to reduce attack surface.
- **Add recommended security headers** such as `Strict-Transport-Security`, `X-Frame-Options`, and `X-Content-Type-Options`.
- **Avoid transmitting secrets in URLs**; require tokens in headers (e.g., `Authorization`) and disallow sensitive query parameters.
- **Perform input validation and adopt positive allow-lists** on all accepting endpoints, even for read-only parameters, to reduce injection risk.

## Conclusion & Next Steps

This review demonstrates how lightweight, ethical checks uncover practical API security gaps. Suggested next steps:

1. Prioritize and patch high-impact items (authentication, rate limiting, pagination).
2. Re-run the automated checks and perform targeted manual verification with Postman/Insomnia.
3. Integrate API security checks into CI (e.g., automated scripts or security scanning) and schedule periodic reviews.

Appendix: All captured request/response snapshots and generated PNGs are included in the `screenshots/` folder; the HTML report (`analysis_report.html`) is present alongside this markdown. A download bundle is available as `api_security_analysis_report_bundle.zip` in the workspace root.
