# API Security Risk Analysis System

This project provides a framework for performing a **read-only security risk analysis** of public or demo APIs. The goal is to identify common security risks found in modern SaaS applications by inspecting API requests and responses using tools such as Postman, Insomnia, or Browser DevTools.

## Features

- Read-only inspection of API endpoints
- Analysis of authentication and authorization mechanisms
- Header, token, and response data examination
- Detection of common security issues:
  - Open or unauthenticated endpoints
  - Excessive data exposure
  - Weak authentication patterns
  - Authorization flaws
  - Missing rate limiting
  - Input validation gaps
- Risk classification (Low, Medium, High)
- Business-friendly explanation of each risk
- Remediation suggestions for improved API security

## Demo APIs

The system is designed for use with public demo APIs such as [JSONPlaceholder](https://jsonplaceholder.typicode.com/) and [ReqRes](https://reqres.in/).

## Useful References

- [OWASP API Security Top 10](https://github.com/OWASP/API-Security) – official project listing the ten most critical API security risks.
- [API Security Checklist](https://github.com/shieldfy/API-Security-Checklist) – practical checklist by Shieldfy.
- [Public APIs for Testing & Learning](https://github.com/public-apis/public-apis) – curated list of publicly accessible APIs ideal for testing and learning.


## Getting Started

1. **Clone the repository** or copy the `api_security_analysis` folder to your
   workspace.
2. **Install dependencies** by running:
   ```powershell
   pip install -r requirements.txt
   ```
3. **Configure targets** by editing `analysis.py` and modifying the
   `TARGET_APIS` dictionary. Each entry has a `base` URL and a list of
   `endpoints` (including query strings if needed).
4. **Run the analysis**:
   ```powershell
   python analysis.py
   ```
   - The script will make read-only GET requests to each configured URL.
   - Output is printed to the console and a markdown report named
     `analysis_report.md` is generated in the same directory.
5. **Inspect results**:
   - Open `analysis_report.md` to view findings, severity classifications, and
     remediation suggestions.
   - Place screenshots of the requests/responses in a `screenshots/` folder and
     update the markdown file accordingly.
6. **Portfolio website**:
   - A simple static portfolio page is available under `portfolio_site/index.html`.
   - It presents the API Security Analysis System as a project and links to the
     generated report and script.
   - Open the file in a browser to preview your portfolio content.
   - To serve it locally you can run from the `api_security_analysis` directory:
     ```powershell
     python -m http.server 8000
     ```
     then visit `http://localhost:8000/portfolio_site/` in your browser.

6. **Extend or customize**:
   - Add additional heuristic checks in `analyze_response` (authentication
     patterns, header audits, parameter validation, etc.).
   - Modify severity levels or texts to match your organization's risk model.
   - Integrate into CI/CD pipelines or wrap with a CLI/web interface for
     broader use.

> 💡 The tool is intentionally simple and safe; it performs only read-only
> operations and is meant for demo/public APIs. Never point it at production
> services without authorization.

> ⚠️ **Ethical note**: All testing is read-only and avoids exploiting or attacking production systems. Use only public demo or explicitly authorized APIs.
