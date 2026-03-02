"""Simple API Security Risk Analyzer

This script fetches a set of endpoints from configured API servers and performs
basic heuristic checks to identify potential security risks such as
- unauthenticated/open endpoints
- excessive data in responses
- missing rate limit headers
- presence of authentication tokens in query strings
- simple content-based heuristics for injection or validation gaps

The results are classified with severity and simple explanations.

Note: This is a demonstration and should not be used against production APIs
without authorization.
"""

import requests
from urllib.parse import urlparse, parse_qs

# Configuration: list of demo base URLs and endpoints to test
TARGET_APIS = {
    "JSONPlaceholder": {
        "base": "https://jsonplaceholder.typicode.com",
        "endpoints": [
            "/posts",
            "/comments",
            "/users/1",
        ],
    },
    "ReqRes": {
        "base": "https://reqres.in/api",
        "endpoints": [
            "/users?page=2",
            "/unknown",
        ],
    },
}

# Severity levels
SEVERITY = ("Low", "Medium", "High")


def analyze_response(url, resp):
    """Perform basic checks on a response object and return a list of findings."""
    findings = []
    # 1. Check for unauthenticated/open access (status code 200 but no auth headers)
    if resp.status_code == 200:
        # if this site normally requires auth, but since these are public demos we treat as open
        findings.append({
            "title": "Open endpoint",
            "severity": "Low",
            "explanation": "Endpoint accessible without authentication.",
            "remediation": "Require proper authentication mechanisms for sensitive endpoints.",
        })
    # 2. Excessive data exposure (large JSON payloads)
    try:
        data = resp.json()
        if isinstance(data, list) and len(data) > 50:
            findings.append({
                "title": "Excessive data exposure",
                "severity": "Medium",
                "explanation": "Response returns a large list of items that may include sensitive data.",
                "remediation": "Implement pagination, filtering, or reduce fields returned.",
            })
    except ValueError:
        pass
    # 3. Rate limiting headers
    rate_headers = [h for h in resp.headers if "rate" in h.lower()]
    if not rate_headers:
        findings.append({
            "title": "Missing rate limiting",
            "severity": "Medium",
            "explanation": "API response does not include rate limit headers.",
            "remediation": "Implement and expose rate limiting to prevent abuse.",
        })

    # 4. Check for information-disclosing headers (Server, X-Powered-By)
    for hdr in ("server", "x-powered-by"):
        if hdr in resp.headers:
            findings.append({
                "title": "Server information disclosure",
                "severity": "Low",
                "explanation": f"Response includes `{hdr}` header revealing platform details.",
                "remediation": "Remove or obfuscate server/technology headers.",
            })

    # 5. CORS wildcard
    if resp.headers.get("Access-Control-Allow-Origin") == "*":
        findings.append({
            "title": "Broad CORS policy",
            "severity": "Medium",
            "explanation": "CORS header allows any origin which can expose API to cross-site abuse.",
            "remediation": "Restrict CORS to trusted domains or implement proper authentication."
        })

    # 6. Check for missing security headers
    for hdr in ("x-content-type-options", "x-frame-options", "strict-transport-security"):
        if hdr not in resp.headers:
            findings.append({
                "title": "Missing security header",
                "severity": "Low",
                "explanation": f"Response lacks `{hdr}` header which helps prevent common attacks.",
                "remediation": "Add the appropriate security header to responses."
            })

    # 7. Check query string for tokens
    parsed = urlparse(url)
    q = parse_qs(parsed.query)
    for k, v in q.items():
        if any(tok in k.lower() for tok in ("token", "auth", "apikey")):
            findings.append({
                "title": "Authentication token in query string",
                "severity": "High",
                "explanation": "Sensitive tokens should not be passed in query parameters.",
                "remediation": "Use headers or POST body to transmit credentials securely.",
            })

    # 8. Inspect JSON body for sensitive field names
    try:
        data = resp.json()
        if isinstance(data, dict):
            for field in data.keys():
                if any(s in field.lower() for s in ("password", "secret", "token")):
                    findings.append({
                        "title": "Potential sensitive field returned",
                        "severity": "High",
                        "explanation": f"Response data contains field `{field}` which may include sensitive information.",
                        "remediation": "Avoid returning credentials or tokens in API responses."
                    })
    except ValueError:
        pass

    return findings


def run_analysis():
    report = []
    for name, info in TARGET_APIS.items():
        base = info["base"]
        for ep in info["endpoints"]:
            url = base + ep
            try:
                resp = requests.get(url, timeout=10)
            except Exception as e:
                report.append({
                    "url": url,
                    "error": str(e),
                })
                continue
            findings = analyze_response(url, resp)
            report.append({
                "url": url,
                "status": resp.status_code,
                "headers": dict(resp.headers),
                "findings": findings,
            })
    return report


def print_report(report):
    for entry in report:
        print("URL:", entry.get("url"))
        if "error" in entry:
            print("  error:", entry["error"])
            continue
        print("  status:", entry.get("status"))
        if entry.get("findings"):
            for f in entry["findings"]:
                print(f"  - [{f['severity']}] {f['title']}: {f['explanation']}")
                print(f"      Remediation: {f['remediation']}")
        else:
            print("  No issues detected.")
        print()


def generate_markdown_report(report, file_path="analysis_report.md"):
    """Create a simple markdown report from analysis results."""
    lines = []
    lines.append("# API Security Analysis Report")
    lines.append("")
    for entry in report:
        url = entry.get("url")
        lines.append(f"## {url}")
        if "error" in entry:
            lines.append(f"Error: {entry['error']}")
            lines.append("")
            continue
        lines.append(f"**Status:** {entry.get('status')}")
        lines.append("")
        # placeholder for screenshot
        lines.append(f"![Request/Response for {url}](screenshots/{url.replace('https://','').replace('/','_')}.png)")
        lines.append("")
        if entry.get("findings"):
            for f in entry["findings"]:
                # wrap in div for styling
                lines.append(f"<div class=\"finding severity-{f['severity']}\">" )
                lines.append(f"- **{f['severity']}**: {f['title']}  ")
                lines.append(f"  - Explanation: {f['explanation']}")
                lines.append(f"  - Remediation: {f['remediation']}")
                lines.append("</div>")
            lines.append("")
        else:
            lines.append("No issues detected.\n")
    # ensure screenshots folder exists (placeholder for user captures)
    import os
    folder = os.path.join(os.path.dirname(file_path), "screenshots")
    os.makedirs(folder, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Markdown report generated at {file_path} (screenshots folder: {folder})")
    # convert markdown to HTML and open in browser
    try:
        convert_md_to_html(file_path)
    except Exception as e:
        print(f"Unable to convert or open HTML: {e}")
    # also open portfolio site
    try:
        import webbrowser, os
        port_path = os.path.join(os.path.dirname(file_path), "portfolio_site", "index.html")
        if os.path.exists(port_path):
            webbrowser.open('file://' + os.path.abspath(port_path))
    except Exception:
        pass




def convert_md_to_html(md_path, html_path=None):
    """Convert a markdown file to HTML and open it in the default browser."""
    import os, webbrowser
    try:
        import markdown as mdlib
    except ImportError:
        print("markdown package not installed; skipping HTML conversion")
        return
    if html_path is None:
        base = os.path.splitext(md_path)[0]
        html_path = base + ".html"
    with open(md_path, "r", encoding="utf-8") as f:
        text = f.read()
    html_content = mdlib.markdown(text, extensions=["tables"])
    # add simple animated gradient background via CSS
    style = """
    <style>
    body {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        margin: 0;
        padding: 0;
        background: linear-gradient(270deg, #1e3c72, #2a5298);
        background-size: 600% 600%;
        animation: GradientBackground 15s ease infinite;
        color: #333;
    }
    @keyframes GradientBackground {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    header {
        background: rgba(255,255,255,0.8);
        padding: 1rem 2rem;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
    }
    section {
        max-width: 900px;
        margin: 2rem auto;
        background: rgba(255,255,255,0.9);
        border-radius: 8px;
        padding: 1.5rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    h2 { color: #1e3c72; }
    .finding {
        border: 1px solid #ccc;
        border-radius: 6px;
        padding: 0.8rem;
        margin-bottom: 0.8rem;
        background: #fff;
    }
    .severity-Low { border-left: 5px solid #4caf50; }
    .severity-Medium { border-left: 5px solid #ff9800; }
    .severity-High { border-left: 5px solid #f44336; }
    footer {
        text-align: center;
        padding: 1rem;
        font-size: 0.9rem;
        background: rgba(255,255,255,0.8);
    }
    table { border-collapse: collapse; width: 100%; }
    th, td { border: 1px solid #ccc; padding: 0.5rem; }
    </style>
    """
    # wrap content
    html = f"<html><head><meta charset=\"utf-8\">{style}</head><body>"
    html += "<header>API Security Analysis Report</header>"
    html += "<section>" + html_content + "</section>"
    html += "<footer>Generated by API Security Risk Analyzer</footer>"
    html += "</body></html>"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"HTML report written to {html_path}")
    webbrowser.open('file://' + os.path.abspath(html_path))

if __name__ == "__main__":
    # display ascii art header
    print(r"""
  ___   ____  _   _ ___ _   _ _____ ____  _   _ ___ _   _  ____ 
 / _ \ / ___|| | | |_ _| \ | | ____/ ___|| | | |_ _| \ | |/ ___|
| | | | |    | | | || ||  \| |  _| \___ \| | | || ||  \| | |  _ 
| |_| | |___ | |_| || || |\  | |___ ___) | |_| || || |\  | |_| |
 \__\_\\____| \___/|___|_| \_|_____|____/ \___/|___|_| \_|\____|
"""
)
    rep = run_analysis()
    print_report(rep)
    # also emit markdown file
    try:
        mdfile = "analysis_report.md"
        generate_markdown_report(rep, file_path=mdfile)
    except Exception as e:
        print(f"Failed to write markdown report: {e}")
