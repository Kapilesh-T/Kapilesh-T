# Kapilesh T

![Kapilesh T — aspiring AI security researcher](assets/aurora-hero.svg)

**CSE undergraduate | Learning AI security and defensive cybersecurity**

SNS College of Technology, Coimbatore · First year  
IIT Madras BS in Data Science and Applications — Qualifier stage (not Foundation admission).

Building foundations in Python, Linux, networking, statistics and machine learning. Interested in adversarial ML, AI red teaming and secure ML pipelines.

[LinkedIn](https://www.linkedin.com/in/kapilesh-t/) · [Google Developer profile](https://g.dev/kapilesht) · [NVIDIA Developer Forums](https://forums.developer.nvidia.com/u/kapilesh)

## Selected projects

| Project | What to inspect | Evidence |
| --- | --- | --- |
| [Linux Projects](https://github.com/Kapilesh-T/Linux-Projects) | Five Bash/Linux learning projects; safe file operations, account administration and regression testing | [v1.2.3](https://github.com/Kapilesh-T/Linux-Projects/releases/tag/v1.2.3) · [Source CI](https://github.com/Kapilesh-T/Linux-Projects/actions/runs/50241330725) · [Release provenance checks](https://github.com/Kapilesh-T/Linux-Projects/actions/runs/50241330984) |
| [JAX Model Inference Benchmark](https://github.com/Kapilesh-T/jax-model-inference-benchmark) | Synthetic dense inference, NumPy/JAX correctness, synchronized CPU timings and local HTTP input validation | [37 passing CPU tests](https://github.com/Kapilesh-T/jax-model-inference-benchmark/actions/runs/50242011806) · [v0.2.0rc5](https://github.com/Kapilesh-T/jax-model-inference-benchmark/releases/tag/v0.2.0rc5) · [Package and GHCR CI](https://github.com/Kapilesh-T/jax-model-inference-benchmark/actions/runs/50242011818) |

### Linux engineering lab

[Account management](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%E2%9A%99%EF%B8%8F%20Applied/05-%20USER%20AND%20GROUP%20MANAGEMENT/README.md) · [File Organizer](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%E2%9A%99%EF%B8%8F%20Applied/04-%20FILE%20ORGANIZER/README.md) · [System Reporter](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%E2%9A%99%EF%B8%8F%20Applied/03-%20SYSTEM%20REPORTER/README.md) · [Password Generator](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%F0%9F%8C%B1%20Foundational/01-Password%20Generator/README.md) · [Linux Cheatsheet](https://github.com/Kapilesh-T/Linux-Projects/blob/main/%F0%9F%8C%B1%20Foundational/02-Linux%20Cheatsheet/README.md)

- File Organizer: dry-run, duplicate-safe moves, undo, regression tests for permissive umask and unsafe paths. Main-branch changes also stop organizing after an undo-journal write failure and report a recovery path ([passing Bash CI](https://github.com/Kapilesh-T/Linux-Projects/actions/runs/50251854369)); this change is newer than v1.2.3.
- Account management: restricted lab operations, fixture tests and [disposable container integration checks](https://github.com/Kapilesh-T/Linux-Projects/actions/runs/50239694755).
- The v1.2.3 source archive has checked SHA-256 and build provenance. See the [security policy](https://github.com/Kapilesh-T/Linux-Projects/blob/main/SECURITY.md) and current CI for scope.

### JAX inference engineering lab

- NumPy, eager JAX and JIT inference comparisons; initialization, placement and compilation timed separately. Five fresh-process runs with 200 samples per backend; raw samples and within-/between-run summaries retained. Local HTTP demo uses bounded workers and a connection deadline.
- [Methodology](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/METHODOLOGY.md) · [Threat model](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/THREAT_MODEL.md) · [Reproducibility](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/REPRODUCIBILITY.md).
- [v0.2.0rc5 package and container validation](https://github.com/Kapilesh-T/jax-model-inference-benchmark/actions/runs/50242011818) (Dec 18, 2026): wheel and source archive tests, SHA-256 checksums, build provenance attestations, successful GHCR publication and zero reported HIGH/CRITICAL findings in the container security gate at that run. [Container provenance](https://github.com/Kapilesh-T/jax-model-inference-benchmark/attestations/83308543). This is point-in-time evidence, not a security guarantee.
- External NVIDIA data and analytical estimates are distinguished from actual CPU results. No measured NVIDIA GPU performance is claimed.

## Learning credentials

| Credential | Evidence |
| --- | --- |
| NVIDIA — AI for All: From Basics to GenAI Practice (Dec 2026) | Course completion certificate; no public verification URL supplied |
| Google — Foundations of Cybersecurity | [Official Coursera course](https://www.coursera.org/learn/foundations-of-cybersecurity); personal verification URL unavailable |
| Google Developers × NVIDIA — Scale and Serve JAX Models on NVIDIA GPUs | Learning badge; [developer profile](https://g.dev/kapilesht), not a verified badge-specific URL |

These are learning credentials, not professional certifications.

## Next learning goals

![Learning path from foundations to AI systems and AI security](assets/research-path.svg)

The current repositories demonstrate foundational engineering and defensive security practices, not original adversarial-ML research. Next steps are independent code walkthroughs, reproducible experiments and AI-security fundamentals.

Development and remediation are AI-assisted. These are educational tools; successful CI is not a guarantee of security or independently demonstrated learner understanding.

Open to student research, cybersecurity and AI/ML internships, and beginner-friendly open-source collaboration.
