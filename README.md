# Atmos self-evolution experiment evidence package

This repository organizes and reviews records from 21 Atmos evolution runs conducted from December 5–14, 2026. It is a research and provenance package: it contains the evolution skill, run plans and results, selected verification scripts and logs, and editorial analysis. It is not a runnable copy of the Atmos application.

## What the records cover

The runs document work around conversation titles and chat cancellation, Stop-control presentation, activity and progress UI, local Whisper dictation planning, an image-generation skill, theme and layout refinements, and a working indicator. Some runs are planning-only or incomplete; others report scoped changes or recovery checks. The package distinguishes reported evidence from work that can be independently attributed to a run.

The available records do not establish autonomous authorship of every feature, full acceptance of every plan, or production readiness. Verification claims refer only to the checks described in each run. Browser checks were often not run, and the original materials do not include a complete Atmos source checkout, final source tree, or Git history.

[GitHub](https://github.com/tuhindutta/atmos_evolutions)

## Start here

- [Experiment overview and run index](atmos-self-evolution-experiment/README.md)
- [Cross-run experiment analysis](atmos-self-evolution-experiment/experiment-analysis.md)
- [Architecture and evolution workflow](atmos-self-evolution-experiment/architecture.md)
- [Reproducibility limits and recorded checks](atmos-self-evolution-experiment/reproducibility.md)
- [Publication and provenance review](atmos-self-evolution-experiment/PUBLICATION_REVIEW.md)
- [Original evolution skill](atmos-self-evolution-experiment/raw-artifacts/SKILL.md)

## Repository layout

- `atmos-self-evolution-experiment/evolution-runs/` contains 21 reader-facing run records with consistent entry points, objectives, plans, evidence summaries, and results or explicit notes when a final result is absent.
- `atmos-self-evolution-experiment/raw-artifacts/` preserves the original five-run ZIP and skill, plus the supplied later run records. See its [provenance notes](atmos-self-evolution-experiment/raw-artifacts/README.md) for checksums and packaging details.
- The experiment directory's overview links to each run and explains how to inspect its evidence.

## Interpreting results

A run's status is based on its archived records. A reported PASS applies to the named script or check; it does not imply broader browser, integration, or production validation. Recovery runs may verify changes that were already present before the recovery began. Their results should not be read as proof that the recovery authored those changes. See the [experiment analysis](atmos-self-evolution-experiment/experiment-analysis.md) and [publication review](atmos-self-evolution-experiment/PUBLICATION_REVIEW.md) for the detailed qualifications.

## Reproduction

The included scripts are narrow checks that expect a compatible Atmos checkout and its dependencies. This package does not provide the full application source or a complete environment setup, so the archived checks cannot generally be run from this repository alone. The [reproducibility guide](atmos-self-evolution-experiment/reproducibility.md) lists the recorded commands, requirements, and what those checks do and do not establish.
