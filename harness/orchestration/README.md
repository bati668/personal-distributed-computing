# Research orchestration

- [Canonical research loop](research_loop.md)
- [Iteration and user-report template](report_template.md)
- [Repository checker](check_repository.py)

The active scheduler is an hourly ChatGPT automation, with a separate daily human-review report. The schedule does not imply a dedicated continuously running process. This directory contains a protocol and repository checks, not a deployed orchestration service.

Run the repository checker before recording a completed maintenance or research iteration. Its success covers only the checks it actually performs. Failures require investigation and an accurate progress report; never update protected reference hashes to make unexplained changes pass.
