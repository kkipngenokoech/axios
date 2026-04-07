# Security policy

## Reporting a Vulnerability

If you believe you have found a security vulnerability in the project, please report it to us as described below. We take all security vulnerabilities seriously. If you have found a vulnerability in a third-party library, please report it to the maintainers of that library.

## Reporting Process

Please do not report security vulnerabilities through public GitHub issues. Please use the official security channel on GitHub by logging a [security advisory](https://github.com/axios/axios/security).

## Disclosure Policy

When we receive a security vulnerability report, we will assign it a primary handler. This person is responsible for the vulnerability report. The handler will confirm the problem and determine the affected versions. The handler will then evaluate the problem and determine the severity of the issue. The handler will develop a fix for the problem and prepare a release. The handler will notify the reporter when the fix is ready to be announced.

## Security Updates

Security updates will be released as soon as possible after the patch has been developed and tested. We will notify users of the release via the project's GitHub repository. We will also publish the release notes and security advisories on the project's GitHub releases page. We will also deprecate all versions that contain the security vulnerability.

## Supply Chain Security

### Background: The March 2026 Compromise

On March 31, 2026, axios experienced a supply chain attack where malicious versions (1.14.1 and 0.30.4) were published to npm through a compromised maintainer account. These versions injected a dependency called `plain-crypto-js@4.2.1` that installed a remote access trojan on affected systems.

**Key lessons learned:**
- Open source maintainers are active targets for sophisticated social engineering
- Publishing directly from personal accounts creates unnecessary risk
- Automated detection of unauthorized publishes is critical
- Strong account protections and continuous monitoring are essential

### Checking for Compromise

To check if your project was affected by any supply chain compromise:

```bash
# Check for known malicious versions
grep -E "axios@(1\.14\.1|0\.30\.4)|plain-crypto-js" package-lock.json yarn.lock 2>/dev/null

# Check for suspicious network connections in logs
grep -E "sfrclak\[.\]com|142\.11\.206\.73" /var/log/* 2>/dev/null
```

### Immediate Response if Compromised

If you find evidence of compromise:

1. **Immediate containment:**
   - Downgrade to safe versions: `axios@1.14.0` or `0.30.3` for 0.x users
   - Delete `node_modules/plain-crypto-js/` if present
   - Isolate affected systems from the network

2. **Credential rotation:**
   - Rotate ALL secrets, tokens, and credentials on affected machines
   - Include API keys, database passwords, SSH keys, and certificates
   - For CI/CD systems, rotate any secrets injected during affected builds

3. **Forensic analysis:**
   - Check network logs for suspicious outbound connections
   - Review system logs for unauthorized access attempts
   - Scan for additional malware or persistence mechanisms

4. **Recovery:**
   - Rebuild affected systems from clean images when possible
   - Update all dependencies to latest secure versions
   - Implement additional monitoring

### Prevention Measures

#### For Package Maintainers

1. **Secure Publishing:**
   - Use OIDC (OpenID Connect) flow for npm publishing
   - Implement immutable release setups
   - Never publish directly from personal development machines
   - Use dedicated CI/CD systems for releases

2. **Account Security:**
   - Enable 2FA on all accounts (npm, GitHub, etc.)
   - Use hardware security keys when possible
   - Regularly audit account access and permissions
   - Implement principle of least privilege

3. **Monitoring:**
   - Set up automated alerts for package publishes
   - Monitor for unauthorized changes to package metadata
   - Implement automated security scanning in CI/CD
   - Use tools like Socket, Snyk, or GitHub Dependabot

#### For Package Consumers

1. **Dependency Management:**
   - Pin exact versions in production
   - Use lock files (`package-lock.json`, `yarn.lock`)
   - Regularly audit dependencies with `npm audit`
   - Consider using tools like `npm ci` for reproducible installs

2. **Supply Chain Monitoring:**
   - Monitor for new releases and security advisories
   - Use automated dependency update tools with security scanning
   - Implement Software Bill of Materials (SBOM) tracking
   - Set up alerts for dependency changes

3. **Runtime Protection:**
   - Use Content Security Policy (CSP) in web applications
   - Implement network monitoring and egress filtering
   - Use container scanning and runtime security tools
   - Monitor for suspicious network connections

### Detection Strategies

#### Automated Detection

```bash
# Monitor for suspicious dependencies
npm ls --depth=0 | grep -E "crypto-js|plain-crypto"

# Check for unexpected network connections
netstat -an | grep -E "8000|sfrclak"

# Audit all dependencies
npm audit --audit-level=moderate
```

#### Continuous Monitoring

- Implement dependency scanning in CI/CD pipelines
- Use tools like GitHub Security Advisories
- Monitor security feeds and vulnerability databases
- Set up automated alerts for new CVEs affecting your dependencies

### Incident Response Plan

1. **Detection Phase:**
   - Automated monitoring alerts
   - Community reports
   - Security researcher notifications

2. **Assessment Phase:**
   - Confirm the compromise
   - Identify affected versions
   - Assess impact scope

3. **Containment Phase:**
   - Remove malicious versions from registry
   - Publish security advisories
   - Coordinate with registry operators

4. **Recovery Phase:**
   - Release clean versions
   - Provide remediation guidance
   - Support affected users

5. **Lessons Learned:**
   - Conduct post-incident review
   - Update security measures
   - Share findings with community

### Security Tools and Resources

#### Recommended Tools

- **Socket.dev**: Real-time supply chain protection
- **Snyk**: Vulnerability scanning and monitoring
- **GitHub Dependabot**: Automated dependency updates
- **npm audit**: Built-in vulnerability scanning
- **StepSecurity**: CI/CD security hardening

#### Security Resources

- [OpenJS Security Working Group](https://github.com/openjs-foundation/security-wg)
- [NIST Secure Software Development Framework](https://csrc.nist.gov/Projects/ssdf)
- [SLSA (Supply-chain Levels for Software Artifacts)](https://slsa.dev/)
- [OWASP Top 10 for CI/CD Security](https://owasp.org/www-project-top-10-ci-cd-security-risks/)

### Best Practices Summary

1. **Never trust, always verify**: Validate all dependencies and their sources
2. **Defense in depth**: Implement multiple layers of security controls
3. **Continuous monitoring**: Actively monitor for threats and vulnerabilities
4. **Rapid response**: Have incident response plans ready and tested
5. **Community collaboration**: Work with the security community and share threat intelligence
6. **Regular updates**: Keep all systems and dependencies up to date
7. **Principle of least privilege**: Limit access and permissions to minimum necessary

## Security Partners and Acknowledgements

We would like to thank the following security researchers and organizations for working with us to help make the project safe for everyone:

- [Socket Dev](https://socket.dev/)
- [GitHub Security Lab](https://securitylab.github.com/)
- [StepSecurity](https://www.stepsecurity.io/)
- [Snyk](https://snyk.io/)
- [Datadog Security Labs](https://securitylabs.datadoghq.com/)
- [OpenJS Foundation Security Working Group](https://github.com/openjs-foundation/security-wg)

Special thanks to @DigitalBrainJS for the rapid response during the March 2026 incident and to the npm security team for their swift action in removing malicious packages.

### Reporting Security Issues in Dependencies

If you discover security vulnerabilities in axios dependencies:

1. Report to the upstream maintainer first
2. If no response within 90 days, report to us via our security advisory process
3. We will coordinate disclosure with upstream maintainers
4. Critical vulnerabilities may warrant immediate public disclosure

For supply chain security concerns or suspicious package behavior, please contact us immediately through our security advisory channel.