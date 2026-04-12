---
name: security-audit
description: >
  Audit code and infrastructure for security vulnerabilities.
  OWASP top 10, dependency vulnerabilities, secrets scanning,
  authentication and authorization review, input validation.
  Trigger with "security audit", "is this secure", "check for
  vulnerabilities", "review auth", "find secrets in code",
  or when the user needs help with application security, compliance,
  or penetration testing preparation.
tags:
  - engineering
  - security
  - audit
  - owasp
  - vulnerabilities
arguments:
  - name: scope
    description: "What to audit: a file path, directory, endpoint, auth-flow, dependencies, or 'full' for complete audit"
    required: false
  - name: focus
    description: "Focus area: owasp-top-10, secrets, auth, input-validation, dependencies, or all"
    required: false
---

# Security Audit

Perform a comprehensive security review of application code, dependencies, and infrastructure configuration. Covers OWASP Top 10, secrets detection, authentication/authorization review, input validation, and dependency vulnerabilities.

## Workflow

### Step 1: Define Audit Scope

Determine what to audit and gather context:

- **Full application audit**: Walk the directory tree, identify entry points (routes, controllers, API handlers).
- **Specific file/module**: Focus on the target code and its dependencies.
- **Auth flow review**: Trace authentication and authorization from login through protected resources.
- **Dependency audit**: Run `npm audit`, `pip-audit`, `cargo audit`, or equivalent.
- **Secrets scan**: Search the entire repo for hardcoded credentials.

Gather context about the stack:
- Read framework config files to understand middleware, auth setup, CORS policy.
- Check for security-related packages (helmet, csurf, bcrypt, jose).
- Look at the deployment configuration for environment variable handling.

### Step 2: OWASP Top 10 Review

Check for each OWASP Top 10 (2021) vulnerability class:

**A01: Broken Access Control**
- Check that every endpoint enforces authentication.
- Verify role-based access control on sensitive operations.
- Look for IDOR (Insecure Direct Object Reference): can user A access user B's data by changing an ID?
- Check for path traversal in file operations.
- Verify CORS configuration is restrictive, not `Access-Control-Allow-Origin: *`.

**A02: Cryptographic Failures**
- Check password hashing uses bcrypt/scrypt/argon2, not MD5/SHA1.
- Verify sensitive data is encrypted at rest and in transit (TLS).
- Look for hardcoded encryption keys or weak key generation.
- Check JWT implementation: algorithm confusion, missing expiration, weak secrets.

**A03: Injection**
- **SQL Injection**: Look for string concatenation in queries instead of parameterized queries.
- **NoSQL Injection**: Check for unsanitized user input in MongoDB queries (`$gt`, `$ne` operators).
- **Command Injection**: Look for `exec()`, `system()`, `child_process.exec()` with user input.
- **XSS**: Check for `innerHTML`, `dangerouslySetInnerHTML`, or unescaped template output.
- **LDAP/XPath/Template Injection**: Check for user input in structured queries.

**A04: Insecure Design**
- Review business logic for abuse scenarios (rate limiting, account enumeration).
- Check for missing anti-automation controls on sensitive endpoints.
- Verify password reset flows do not leak user existence.

**A05: Security Misconfiguration**
- Check for debug mode enabled in production configs.
- Verify error messages do not leak stack traces or internal details.
- Check HTTP security headers (CSP, HSTS, X-Frame-Options, X-Content-Type-Options).
- Review default credentials or accounts.

**A06: Vulnerable Components**
- Run dependency audit tools (`npm audit`, `pip-audit`, `snyk test`).
- Check for outdated frameworks with known CVEs.
- Review transitive dependencies, not just direct ones.

**A07: Authentication Failures**
- Check for brute force protection (rate limiting, account lockout).
- Verify password complexity requirements.
- Check session management (secure cookies, proper expiration, regeneration after login).
- Review MFA implementation if present.

**A08: Software and Data Integrity Failures**
- Check CI/CD pipeline for unsigned dependencies or insecure plugin sources.
- Verify deserialization of untrusted data uses safe methods.
- Check for auto-update mechanisms without signature verification.

**A09: Logging and Monitoring Failures**
- Verify authentication events are logged (login, logout, failed attempts).
- Check that sensitive data (passwords, tokens) is NOT logged.
- Verify logs are tamper-resistant and include timestamps, user IDs, IP addresses.

**A10: Server-Side Request Forgery (SSRF)**
- Look for user-controlled URLs in server-side HTTP requests.
- Check for URL validation and allowlisting.
- Verify internal network access is blocked for user-supplied URLs.

### Step 3: Secrets Scanning

Search the codebase for hardcoded secrets:

- **API keys**: Search for patterns like `api_key`, `apiKey`, `API_KEY`, `sk-`, `pk_`.
- **Passwords**: Search for `password`, `passwd`, `secret`, `token` in assignments.
- **Connection strings**: Search for `mongodb://`, `postgres://`, `mysql://`, `redis://`.
- **Private keys**: Search for `BEGIN RSA PRIVATE KEY`, `BEGIN OPENSSH PRIVATE KEY`.
- **AWS credentials**: Search for `AKIA`, `aws_access_key_id`, `aws_secret_access_key`.
- **JWT secrets**: Search for `jwt_secret`, `JWT_SECRET`, `signing_key`.

Check `.env` files are in `.gitignore`. Check that `.env.example` does not contain real values.

### Step 4: Input Validation Review

For every user-facing input:

- Verify server-side validation exists (client-side only is insufficient).
- Check for type coercion issues (string where number expected).
- Verify file upload validation: file type, size limits, content-type verification, storage location.
- Check for ReDoS (Regular Expression Denial of Service) in validation patterns.
- Verify URL parameters, headers, and cookies are validated, not just request bodies.

### Step 5: Produce the Report

Organize findings by severity with clear remediation guidance.

## Output Format

```
## Security Audit Report

**Scope**: <what was audited>
**Date**: <date>
**Risk Rating**: CRITICAL / HIGH / MEDIUM / LOW

### Summary
- Critical: <count>
- High: <count>
- Medium: <count>
- Low: <count>
- Informational: <count>

### Critical Findings

#### [SEC-001] <Title>
**OWASP Category**: <A01-A10>
**Location**: <file:line>
**Risk**: <what an attacker could do>
**Evidence**:
```<language>
// vulnerable code
```
**Remediation**:
```<language>
// fixed code
```
**References**: <CWE ID, relevant documentation>

### High Findings
<same format>

### Medium Findings
<same format>

### Low / Informational
<same format>

### Dependency Vulnerabilities
| Package | Current | Severity | CVE | Fix Version |
|---------|---------|----------|-----|-------------|

### Security Headers Checklist
- [ ] Content-Security-Policy
- [ ] Strict-Transport-Security
- [ ] X-Content-Type-Options: nosniff
- [ ] X-Frame-Options: DENY
- [ ] Referrer-Policy

### Recommendations
1. <highest priority remediation>
2. <next priority>
```

## Examples

**User**: "Run a security audit on my Express.js API"
**Action**: Read all route handlers, check middleware stack (helmet, cors, rate-limit), scan for injection points, review auth implementation, run `npm audit`, produce a categorized report.

**User**: "Is my authentication flow secure?"
**Action**: Trace the login flow from request to session creation, check password hashing, session management, token handling, brute force protection, and account enumeration.

**User**: "Check if there are any secrets in the codebase"
**Action**: Search for API keys, passwords, connection strings, and private keys across all files. Check `.gitignore` for `.env` exclusion. Report findings with file locations.

**User**: "Review this endpoint for security"
**Action**: Read the endpoint code, check input validation, authentication, authorization, database queries (injection), and output encoding (XSS). Report findings.

## Best Practices

- Always check both the happy path and error paths for security issues. Error handlers that leak stack traces are a common finding.
- Do not just find issues; provide working remediation code. A finding without a fix is only half useful.
- Check transitive dependencies, not just direct ones. Most vulnerabilities are in deep dependency chains.
- Review the entire authentication flow end-to-end, not just the login endpoint. Token refresh, session invalidation, and password reset are equally important.
- Look for security issues in tests and development tools too. Test fixtures with real credentials or dev servers with debug mode enabled can be deployed accidentally.
- Consider the principle of least privilege: every component should have the minimum permissions necessary.
- Rate limiting is a security control, not just a performance one. Apply it to login, registration, password reset, and API endpoints.
- Check that logging does not capture sensitive data. PII, passwords, and tokens in logs are a data breach waiting to happen.
- Security is not a one-time audit. Recommend integrating SAST, DAST, and dependency scanning into the CI/CD pipeline.
