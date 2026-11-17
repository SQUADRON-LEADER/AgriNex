# Security Policy

## Supported Versions

The following versions of AgriNex are currently receiving security updates:

| Version | Supported          |
|---------|--------------------|
| 2.x.x   | ✅ Yes             |
| 1.x.x   | ❌ No (EOL)        |

---

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

If you discover a security vulnerability in AgriNex, please report it responsibly:

1. **Email**: Send a detailed report to the project maintainer via GitHub's private messaging.
2. **GitHub Security Advisory**: Use [GitHub's private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing/privately-reporting-a-security-vulnerability) feature on the repository.

### What to Include in Your Report

- A description of the vulnerability and its potential impact
- The affected module(s) and version(s)
- Step-by-step instructions to reproduce the issue
- Any proof-of-concept code (if applicable)
- Suggested mitigation or fix (if you have one)

---

## Response Timeline

| Milestone                      | Timeframe         |
|-------------------------------|-------------------|
| Acknowledgement of report     | Within 48 hours   |
| Initial assessment             | Within 5 days     |
| Fix implementation & release   | Within 30 days    |

---

## Scope

The following are **in scope** for security reports:
- Remote code execution vulnerabilities in model serving endpoints
- Path traversal or file inclusion issues in the Streamlit apps
- Cross-site scripting (XSS) in the AgriSens web application
- Sensitive data exposure (API keys, model weights, user data)

The following are **out of scope**:
- Vulnerabilities in third-party dependencies (report those to the upstream project)
- Denial of service attacks on the public Streamlit Cloud deployments
- Issues that require physical access to the server

---

## Security Best Practices for Deployment

When deploying AgriNex on your own infrastructure:

- Always run the Streamlit apps behind HTTPS with a reverse proxy (e.g., Nginx)
- Do not expose the Streamlit apps directly on public ports without authentication
- Store any API keys or secrets in environment variables, never in source code
- Keep Python dependencies up to date with `pip audit` or `safety check`
- Use a read-only filesystem mount for serving model weights

---

*Thank you for helping keep AgriNex and its users safe!*
