# Hi, I'm Kapilesh T

I'm a first-year Computer Science and Engineering student at SNS College of Technology, Coimbatore, specializing in Internet of Things, Cyber Security and Blockchain Technology, and interested in AI security and how machine learning systems fail. I'm learning Python, Linux, statistics and machine learning to build the foundations for AI security research.

I'm also preparing for the IIT Madras BS in Data Science and Applications qualifier (not yet admitted to the Foundation level).

[Professional portfolio website](https://kapilesh-t.github.io/Kapilesh-T/) · [LinkedIn](https://www.linkedin.com/in/kapilesh-t/) · [Google Developer profile](https://g.dev/kapilesht) · [NVIDIA Developer Forums](https://forums.developer.nvidia.com/u/kapilesh) · [DEV Community](https://dev.to/kapilesh) · [GitLab](https://gitlab.com/tkapilesh2008) · [ORCID](https://orcid.org/0009-0007-7786-8739)

[Featured projects](#projects) · [Learning credentials](#certificates-and-credentials) · [Hands-on notes](#hands-on-learning-notes) · [Current goals](#current-learning-goals)

<p>
  <a href="https://github.com/Kapilesh-T/Linux-Projects"><img src="https://img.shields.io/github/stars/Kapilesh-T/Linux-Projects?style=flat&label=Linux%20Projects" alt="Linux Projects stars"></a>
  <a href="https://github.com/Kapilesh-T/jax-model-inference-benchmark"><img src="https://img.shields.io/github/stars/Kapilesh-T/jax-model-inference-benchmark?style=flat&label=JAX%20Benchmark" alt="JAX benchmark stars"></a>
  <a href="https://github.com/Kapilesh-T"><img src="https://img.shields.io/badge/GitHub-Kapilesh--T-181717?logo=github" alt="GitHub profile"></a>
</p>

## NVIDIA Developer community and AI learning

I participate in the NVIDIA Developer Forums as a student learning AI deployment and GPU inference. On December 9, 2026, I completed NVIDIA's **AI for All: From Basics to GenAI Practice** course. My Google Developer Program learning badge for **Scale and Serve JAX Models on NVIDIA GPUs** is a separate credential. I also earned the **Google Cloud & NVIDIA community member** badge on November 10, 2026, which recognizes community membership, not a course or professional certification.

- [Kapilesh T's NVIDIA Developer Forums profile](https://forums.developer.nvidia.com/u/kapilesh)
- [My JAX GPU benchmarking discussion](https://forums.developer.nvidia.com/t/how-should-i-benchmark-jax-dense-inference-on-nvidia-gpus-after-a-cpu-baseline/392964) — seeking guidance on synchronized timing, precision and reproducibility before conducting a controlled GPU benchmark.
- [NVIDIA course certificate on LinkedIn](https://www.linkedin.com/in/kapilesh-t/details/certifications/) · [Google learning badge](https://me.developers.google.com/badges/playlists/scale-and-serve-jax-models-on-nvidia-gpus?u=kapilesht)
- [Google Cloud & NVIDIA community member badge](https://me.developers.google.com/badges/nvidia-developer?u=kapilesht) — community participation.

My connection to NVIDIA is through learning and developer-community participation, not employment or professional certification. Actual NVIDIA GPU benchmark measurements remain pending.

## Projects\n\nThe repositories below are the main public engineering workspaces. Each project README links to its own setup, architecture, testing and security documentation.

### [JAX Model Inference Benchmark](https://github.com/Kapilesh-T/jax-model-inference-benchmark)

**Python · JAX · NumPy · ML security**

[Project website](https://kapilesh-t.github.io/jax-model-inference-benchmark/) · [Project wiki](https://github.com/Kapilesh-T/jax-model-inference-benchmark/wiki)

[Released software v0.3.0 (December 20, 2026)](https://github.com/Kapilesh-T/jax-model-inference-benchmark/releases/tag/v0.3.0) · [Featured software work on my ORCID record](https://orcid.org/0009-0007-7786-8739) (self-asserted educational software, not a peer-reviewed publication).

An educational CPU benchmark and a small, offline experiment testing how changes to an image affect a handwritten-digit classifier.

- **Benchmark:** compare NumPy, eager JAX and compiled JAX against a reference calculation; record CPU latency and throughput.
- **ML security:** evaluate two adversarial methods (FGSM and PGD) on a toy classifier across five seeds.
- **Defensive engineering:** validate inputs, load model weights without pickle, and use hash-verified dependencies and regression tests.

The classifier uses 8×8 grayscale images from the digits dataset. The experiment measures accuracy on held-out data before and after bounded pixel changes.

| Recorded condition | Mean accuracy |
| --- | ---: |
| Clean images | 93.89% |
| PGD, epsilon = 0.10 | 60.00% |
| PGD, epsilon = 0.20 | 5.22% |

These are documented five-seed CPU results on this small educational model; epsilon is the maximum pixel change on a normalized 0–1 scale. They are not a general security assessment.

[Architecture](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/ARCHITECTURE.md) · [Accuracy graph and raw results](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/ROBUSTNESS.md) · [CPU benchmark results](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/CPU_RESULTS.md) · [Threat model](https://github.com/Kapilesh-T/jax-model-inference-benchmark/blob/main/docs/THREAT_MODEL.md)

[Tests](https://github.com/Kapilesh-T/jax-model-inference-benchmark/actions) · [Latest release](https://github.com/Kapilesh-T/jax-model-inference-benchmark/releases/latest) · [Source ZIP](https://github.com/Kapilesh-T/jax-model-inference-benchmark/archive/refs/heads/main.zip)

### [Linux Projects](https://github.com/Kapilesh-T/Linux-Projects)

**Bash · Linux · Defensive automation**

[Visual project gallery](https://kapilesh-t.github.io/Linux-Projects/) · [Project wiki](https://github.com/Kapilesh-T/Linux-Projects/wiki)

Five educational projects for everyday Linux tasks.

| Project | Focus |
| --- | --- |
| Password Generator | Generate configurable passwords |
| Linux Cheatsheet | Reference commands and concepts |
| System Reporter | Inspect system and resource information |
| File Organizer | Categorize files safely, with dry-run and undo |
| User and Group Management | Validate and manage local accounts in a lab |

The scripts use safeguards such as dry-run previews, duplicate-safe moves, undo journals and account validation. Four tools include regression tests; the account-management project also defines isolated lifecycle checks.

[Project index and usage](https://github.com/Kapilesh-T/Linux-Projects#project-index) · [Architecture](https://github.com/Kapilesh-T/Linux-Projects/blob/main/docs/architecture.md) · [Tests](https://github.com/Kapilesh-T/Linux-Projects/actions) · [Latest release](https://github.com/Kapilesh-T/Linux-Projects/releases/latest) · [Source ZIP](https://github.com/Kapilesh-T/Linux-Projects/archive/refs/heads/main.zip)

## Certificates and credentials

| Credential | Issuing organization | Evidence |
| --- | --- | --- |
| AI for All: From Basics to GenAI Practice | NVIDIA | Certificate of Completion, December 9, 2026; [LinkedIn certifications](https://www.linkedin.com/in/kapilesh-t/details/certifications/) |
| Foundations of Cybersecurity | Google (Coursera) | [Credential verification](https://www.coursera.org/verify/FJLXEW1Q1BS0) |
| Scale and Serve JAX Models on NVIDIA GPUs | Google Developer Program | [Learning badge](https://me.developers.google.com/badges/playlists/scale-and-serve-jax-models-on-nvidia-gpus?u=kapilesht) |

These are learning credentials; they do not imply a professional licence or measured GPU benchmark.

## Hands-on learning notes

- [Testing Bash file organizer dry-run mode in Termux](https://dev.to/kapilesh/testing-bash-file-organizer-dry-run-mode-in-termux-462n) — two sample files were classified correctly, with zero reported errors; both remained in the original temporary directory.
- [JAX JIT on a CPU: first-call vs second-call timing experiment](https://dev.to/kapilesh/jax-jit-on-a-cpu-my-first-call-vs-second-call-timing-experiment-4mmf) — a small Google Colab exercise (13.26 ms first timed call, 1.33 ms second). This is not a full repository benchmark or a universal speedup claim.

The articles were AI-drafted from my own documented practical tests and contain explicit AI disclosure. Wider independent review and experiment reproduction remain ongoing.

## Current learning goals

- Strengthen Python, mathematics and machine learning fundamentals.
- Walk through, test and debug the existing code independently.
- Reproduce the classifier robustness experiment and understand its limitations.

Development and remediation have been AI-assisted. These are learning projects, not independent research, production security tools or measured GPU benchmarks. Personal code review and experiment reproduction are still learning milestones.

I'm open to student research opportunities, AI security, cybersecurity and AI/ML internships, and beginner-friendly open-source contributions.
