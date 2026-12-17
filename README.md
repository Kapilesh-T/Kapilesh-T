# Kapilesh T

![Aurora Intelligence — Kapilesh T, aspiring AI security researcher](assets/aurora-hero.svg)

**Computer Science and Engineering undergraduate | Aspiring AI Security Researcher**

SNS College of Technology · Coimbatore, India · First-year undergraduate

IIT Madras BS in Data Science and Applications — Qualifier stage (not yet admitted to the Foundation level).

I am building foundations in Linux, programming, mathematics and cybersecurity, with a long-term focus on AI security research and secure, trustworthy machine learning systems.

## Selected work

| Project | Engineering focus | Evidence |
| --- | --- | --- |
| [Linux Projects](https://github.com/Kapilesh-T/Linux-Projects) | Bash automation, defensive administration, regression testing | [CI](https://github.com/Kapilesh-T/Linux-Projects/actions/runs/50000969360) · [v1.2.0 release](https://github.com/Kapilesh-T/Linux-Projects/releases/tag/v1.2.0) |
| [JAX Model Inference Benchmark](https://github.com/Kapilesh-T/jax-model-inference-benchmark) | Numerical correctness, CPU benchmarking, local HTTP input validation | [CI](https://github.com/Kapilesh-T/jax-model-inference-benchmark/actions/runs/50002020147) · [Python prerelease](https://github.com/Kapilesh-T/jax-model-inference-benchmark/releases/tag/v0.2.0rc2) · [GHCR publication](https://github.com/Kapilesh-T/jax-model-inference-benchmark/actions/runs/50002020151) |

[LinkedIn](https://www.linkedin.com/in/kapilesh-t/) · [Google Developer profile](https://g.dev/kapilesht) · [NVIDIA Developer Forums](https://forums.developer.nvidia.com/u/kapilesh)

## 01 · Linux engineering lab

![Five educational Linux projects, Bash tooling and CI evidence](assets/linux-lab.svg)

My [Linux Projects portfolio](https://github.com/Kapilesh-T/Linux-Projects) contains documented Bash utilities and Linux reference material.

- **[User and Group Management](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%E2%9A%99%EF%B8%8F%20Applied/05-%20USER%20AND%20GROUP%20MANAGEMENT/README.md)** — Lab-scoped Bash account administration with dry-run safeguards, local-record validation and isolated lifecycle tests on Debian, Ubuntu and Kali.
- **[File Organizer](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%E2%9A%99%EF%B8%8F%20Applied/04-%20FILE%20ORGANIZER/README.md)** — Modular Bash utility with dry-run, logging, undo and a regression test suite.
- **[System Reporter](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%E2%9A%99%EF%B8%8F%20Applied/03-%20SYSTEM%20REPORTER/README.md)** — System information reporting across hardware, storage, networking and processes.
- **[Password Generator](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%F0%9F%8C%B1%20Foundational/01-Password%20Generator/README.md)** — Educational Bash utility with configurable length, random generation and strength indication. Recent changes improve numeric input validation and closed-input handling, with added regression tests; the [Bash quality workflow](https://github.com/Kapilesh-T/Linux-Projects/actions/runs/49801502834) passed.
- **[Linux Cheatsheet](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%F0%9F%8C%B1%20Foundational/02-Linux%20Cheatsheet/README.md)** — Reference notes covering Linux commands, permissions, networking and security.

[Project 05 CI evidence](https://github.com/Kapilesh-T/Linux-Projects/actions/runs/50000969442) — account-management validation passed. [Linux v1.2.0](https://github.com/Kapilesh-T/Linux-Projects/releases/tag/v1.2.0) includes a source archive and SHA-256 checksum; all four release validation workflows passed. [File Organizer regression evidence](https://github.com/Kapilesh-T/Linux-Projects/actions/runs/50000214571) includes rejection of unsafe destination permissions in both preview and real execution.

These are educational projects, some developed with AI assistance. They are not production security tools. See the individual project documentation for implementation scope and test evidence.

[Repository CI history](https://github.com/Kapilesh-T/Linux-Projects/actions) · [Security policy](https://github.com/Kapilesh-T/Linux-Projects/blob/main/SECURITY.md)

## 02 · JAX inference engineering lab

[JAX Model Inference Benchmark](https://github.com/Kapilesh-T/jax-model-inference-benchmark) — AI-assisted educational implementation comparing NumPy, eager JAX and JIT-compiled inference on synthetic inputs. Includes numerical correctness tests, JSON/CSV reports, and a local synthetic HTTP inference demo with request validation.

- [CPU validation](https://github.com/Kapilesh-T/jax-model-inference-benchmark/actions/runs/50002020147) — passing tests and dependency audit; earlier verified CI reported 25 tests and 94% combined branch coverage.
- [Python v0.2.0rc2 prerelease](https://github.com/Kapilesh-T/jax-model-inference-benchmark/releases/tag/v0.2.0rc2) — validated wheel, source distribution and SHA-256 checksum file.
- [GHCR container publication](https://github.com/Kapilesh-T/jax-model-inference-benchmark/actions/runs/50002020151) — successful build, non-root smoke test, strict Trivy gate (zero reported HIGH/CRITICAL findings in that scan), and registry push. Image: `ghcr.io/kapilesh-t/jax-model-inference-benchmark:sha-c083f456955403cef20dcef0a5a47ccc96ae4ba9`.
- [Threat model](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/THREAT_MODEL.md) · [Methodology](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/METHODOLOGY.md) · [Reproducibility](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/REPRODUCIBILITY.md) — hash-locked dependencies, CycloneDX SBOM and CI artifact checksums.

The scan is point-in-time evidence, not a security guarantee. Public container visibility, independent learner validation and GPU experiments are not claimed.

## Engineering practices and evidence

Both engineering repositories include security policies, contribution guidelines and weekly Dependabot configuration. Changes are tracked through version control and CI; configuration alone does not establish successful execution or production readiness.

[Linux contribution guidelines](https://github.com/Kapilesh-T/Linux-Projects/blob/main/CONTRIBUTING.md) · [JAX contribution guidelines](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/CONTRIBUTING.md)

### Reproducibility and scope

- [JAX reproducibility guide](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/REPRODUCIBILITY.md) — environment setup and benchmark reproduction.
- [JAX HTTP hardening](https://github.com/Kapilesh-T/jax-model-inference-benchmark/commit/88de5e53ad04eda70a317e421f38d8ee674a2688) — request framing and malformed input handling.
- [Linux password generator regression changes](https://github.com/Kapilesh-T/Linux-Projects/commit/054f71cd3110e88cb20d99f8b22f8e4acbdad9dc) — invalid length and end-of-input test cases.

These links identify implementation evidence, not independent security certification. Current research interests are learning objectives; no original research publication or measured GPU acceleration is claimed.

## 03 · Practical learning

- Configured a Kali Linux installation on an external SSD and troubleshot boot, wireless networking and the desktop environment.
- Practiced security log analysis using sample web access logs, focusing on suspicious request patterns, IP activity and evidence-based findings.

## 04 · Research learning dashboard

![Learning path: foundations, AI systems and long-term AI security research](assets/research-path.svg)

### Currently learning

- Linux administration, Bash scripting, Git and GitHub
- Python programming, computer networking and cybersecurity fundamentals
- Mathematics, statistics and data science
- Introductory machine learning, JAX and AI infrastructure concepts

### Research interests

AI security, machine learning security, adversarial machine learning, AI red teaming and ethical penetration testing. These are areas of interest, not claims of professional research experience.

## 05 · Learning credentials

- NVIDIA — AI for All: From Basics to GenAI Practice (certificate of completion, December 2026)
- Google — Foundations of Cybersecurity (Coursera course completion)
- Google Developers × NVIDIA — Scale and Serve JAX Models on NVIDIA GPUs (learning badge) — [associated practical project](https://github.com/Kapilesh-T/jax-model-inference-benchmark)

[Google Developer profile](https://g.dev/kapilesht) · [NVIDIA Developer Forums profile](https://forums.developer.nvidia.com/u/kapilesh)

## 06 · Opportunities and contact

Open to student research opportunities, AI/ML security and cybersecurity internships, and beginner-friendly open-source collaboration.

[LinkedIn](https://www.linkedin.com/in/kapilesh-t/) · [GitHub portfolio](https://github.com/Kapilesh-T/Linux-Projects)

---

<sub>· Custom repository-hosted vector artwork</sub>
