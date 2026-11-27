# ExoAnalytica — Open Science and Data Management Plan (OSDMP)

- **Document version:** 0.1
- **Status:** Initial Draft — Project Owner Approved
- **Project:** ExoAnalytica
- **Repository:** https://github.com/ashentharinda/exoanalytica
- **Primary branch:** main
**Last updated:** 27 November 2026

---

## 1. Project Overview

ExoAnalytica is an independent research and software development project focused on artificial intelligence-assisted exoplanet discovery, detection, vetting, and characterization.

The long-term research vision is to investigate and integrate multiple observational techniques:

- Transit photometry
- Radial velocity (RV)
- Gravitational microlensing

The project aims to develop reproducible scientific workflows and AI-assisted methods while maintaining clear distinctions between observational evidence, statistical detection, candidate validation, and confirmed planetary discoveries.

This project follows open science principles and seeks alignment with NASA Open Science practices and the FAIR principles. This document does not represent NASA approval, certification, funding, or institutional affiliation.

## 2. Research Objectives and Scope

The primary objectives are to:

1. Develop reproducible workflows for exoplanet-related observational data.
2. Investigate AI-assisted detection and candidate vetting methods.
3. Evaluate the reliability of detection results against appropriate scientific evidence.
4. Maintain traceable data provenance and processing histories.
5. Document limitations, uncertainties, and potential sources of bias.
6. Encourage transparent research and responsible sharing of software and data.

The three observational approaches are part of the project's research vision. Their implementation and validation may progress at different stages. A technique must not be described as fully operational or scientifically validated until supporting evidence is available.

## 3. Research Data Description

The project may manage the following categories of data:

### 3.1 Observational data

- Transit light curves from relevant astronomical archives, including NASA Kepler and TESS sources.
- Radial velocity observations, including ESO HARPS archival data.
- Future gravitational microlensing datasets from appropriate research archives and surveys.

### 3.2 Derived and processed data

- Cleaned and normalized time-series data.
- Periodograms and candidate detection outputs.
- Radial velocity residuals and diagnostic measurements.
- Derived planetary and stellar parameters.
- Quality-control and validation reports.

### 3.3 AI and machine-learning data

- Training, validation, and test datasets.
- Synthetic or simulated observations.
- Model configurations and trained model artifacts.
- Prediction scores, evaluation metrics, and model performance reports.

Synthetic data must be explicitly distinguished from real astronomical observations.

### 3.4 Research documentation

- Research reports and technical notes.
- Dataset manifests and schemas.
- Experimental configurations.
- Scientific validation and provenance records.

## 4. Data Sources and Provenance

All external datasets must retain their original source attribution.

Where applicable, the project should record:

- Archive or data-provider name.
- Dataset identifier and original filename.
- DOI or permanent archive identifier.
- Target identifier and aliases.
- Instrument and observing programme.
- Retrieval date.
- Observation count.
- Measurement units.
- Time format and time scale.
- Available uncertainty and activity indicators.
- Licence, access conditions, and redistribution restrictions.
- Validation status and processing history.

The existing research documentation includes data-source descriptions, dataset strategy documents, a HARPS DR1 schema document, and a source manifest.

The source manifest should be progressively populated as datasets are verified. An empty or incomplete manifest must not be interpreted as proof that all data provenance has been established.

Original observational data must be preserved separately from processed outputs. Corrections, conversions, filtering, and exclusions must be documented rather than silently applied to source files.

## 5. FAIR Data Principles

ExoAnalytica aims to implement the four FAIR principles.

### 5.1 Findable

- Assign stable identifiers to research datasets and releases where possible.
- Maintain descriptive metadata.
- Preserve source archive identifiers and DOIs.
- Use structured manifests and consistent naming conventions.

### 5.2 Accessible

- Provide public access to project-owned research outputs where legally and technically possible.
- Document access procedures for externally hosted datasets.
- Retain references to original archives when redistribution is restricted.
- Document any access limitations.

### 5.3 Interoperable

- Prefer documented, widely used scientific formats such as CSV, JSON, FITS, and other appropriate astronomical formats.
- Define measurement units, time formats, and time scales explicitly.
- Maintain machine-readable metadata and data schemas.
- Document transformations between formats.

### 5.4 Reusable

- Include provenance, processing methods, and quality-control information.
- Document dataset versions and applicable licences.
- Preserve experimental configurations.
- Describe known limitations and uncertainties.
- Provide sufficient information for independent evaluation and reuse.

FAIR alignment will be assessed progressively. The existence of documentation alone does not establish complete FAIR compliance.

## 6. Data Storage, Preservation, and Security

The project should maintain separate locations or clearly distinguish:

1. Original external observational data.
2. Locally cached source data.
3. Processed and derived datasets.
4. Experimental outputs.
5. AI model artifacts.
6. Documentation and metadata.

Data preservation practices should include:

- Regular backups of important project files.
- Checksums such as SHA-256 for released datasets and important artifacts.
- Version-controlled metadata and configuration files.
- Documented recovery procedures.
- Preservation of original source files whenever permitted.

Access credentials, API keys, private tokens, and other secrets must not be committed to public repositories.

Large datasets and generated model artifacts should be managed separately from ordinary source code when appropriate.

## 7. Software and Open-Source Management

The project source code is maintained in the ExoAnalytica GitHub repository.

Software management practices should include:

- Git-based version control.
- Meaningful commit messages.
- Documented releases and version tags.
- Clear contribution instructions.
- Dependency documentation.
- Appropriate automated testing.
- Documentation of major architectural changes.

The project currently includes a root-level Apache License, Version 2.0 (Apache-2.0), for project software. Ownership rights and compatibility with third-party components must continue to be reviewed.

The project must not claim ownership of external datasets, scientific publications, software libraries, or other third-party materials.

## 8. Reproducibility and Computational Environment

The project aims to make computational research reproducible.

Future improvements should include:

- Documented Python and dependency versions.
- A reproducible environment specification or dependency lockfile.
- Centralized random seed configuration for stochastic experiments.
- Documented deterministic execution settings and hardware-related limitations.
- Version-controlled experiment configurations.
- Recorded Git commit identifiers for research runs.
- Input dataset identifiers and checksums.
- Commands or procedures required to reproduce outputs.
- Automated tests for data integrity and scientific regression.

Each important experiment should ideally record:

- Experiment identifier.
- Execution date.
- Software version or Git commit.
- Input dataset references.
- Configuration and parameter values.
- Random seed, where applicable.
- Output files.
- Evaluation metrics.
- Known limitations.

Reproducibility claims must reflect the actual level of verification achieved.

## 9. AI Models and Training Data Documentation

AI-assisted scientific results must be traceable to their training and evaluation processes.

For each significant model, the project should document:

- Model name and version.
- Intended scientific task.
- Training data sources.
- Training, validation, and test data separation.
- Preprocessing methods.
- Model architecture and configuration.
- Training parameters and random seeds.
- Evaluation metrics.
- Known biases and limitations.
- Model artifact identifiers and checksums.

Data leakage between training and evaluation sets must be considered, especially where multiple observations originate from the same target, instrument, or observing campaign.

A model prediction or confidence score must not independently establish an exoplanet discovery.

Scientific claims require appropriate observational evidence and validation.

## 10. Licensing, Ethics, and Responsible Data Use

The project will respect:

- Third-party dataset licences and archive conditions.
- Software dependency licences.
- Publication copyright and citation requirements.
- Data-provider attribution requirements.
- Restrictions on redistribution.

The project software is currently distributed under Apache-2.0. The project owner should continue reviewing ownership rights, contributor permissions, and third-party licensing compatibility.

Data licensing decisions must be made separately from software licensing decisions.

Where third-party data cannot legally be redistributed, the project should provide source references, access instructions, and permitted derived metadata instead.

## 11. Publication, Sharing, and Citation

The project aims to make eligible research outputs publicly discoverable and citable.

Planned practices include:

- Maintaining a CITATION.cff file.
- Providing software version information.
- Citing original scientific publications and data archives.
- Creating versioned research releases.
- Exploring Zenodo integration for archival preservation and DOI assignment.
- Publishing dataset descriptions and availability statements.

A DOI must only be reported after it has actually been issued.

Research publications, software, datasets, and model artifacts should receive appropriate and distinct citations.

## 12. Research Quality and Scientific Transparency

ExoAnalytica will distinguish between:

- Observational measurements.
- Processed measurements.
- Statistical signals.
- Candidate detections.
- Validated planetary evidence.
- Confirmed exoplanets.

The absence of a catalogue match does not establish that a target is planet-free.

Reprocessed observations from the same underlying exposures must not be presented as independent observations without evidence of independence.

Benchmark eligibility must be supported by documented provenance and scientifically appropriate reference evidence.

Unresolved discrepancies, uncertain identities, incomplete metadata, and negative-control limitations must be explicitly reported.

Existing scientific results and original observational records should be preserved when documentation and governance improvements are introduced.

## 13. Roles and Responsibilities

**Project Owner / Research Developer**

Responsible for:

- Research direction and project decisions.
- Data-source selection and attribution.
- Software maintenance.
- Scientific validation and interpretation.
- Documentation accuracy.
- Licensing decisions.
- Approval of public releases.

**Contributors**

Contributors should:

- Follow repository contribution guidelines.
- Preserve data provenance.
- Document code and methodological changes.
- Respect licences and access conditions.
- Avoid unsupported scientific claims.

Roles may evolve as the project develops.

## 14. Review and Maintenance

This document should be reviewed when significant changes occur in:

- Research objectives.
- Data sources.
- Data-processing methods.
- AI model development.
- Software architecture.
- Licensing and publication arrangements.
- Data preservation practices.

The OSDMP should be maintained as a version-controlled document.

The current version is an initial draft and must be reviewed against the actual repository structure and project practices before being treated as an approved policy.

## 15. Outstanding Decisions and Implementation Tasks

The following items remain subject to project-owner review or implementation:

1. Review software ownership and third-party licensing compatibility; the root-level Apache-2.0 LICENSE file has been added.
2. CITATION.cff has been added; validate its metadata before a formal software release.
3. DATA_AVAILABILITY.md has been added and should be maintained as data sources and availability change.
4. Populate and validate the existing source manifest.
5. Define machine-readable data schemas.
6. Establish a reproducible dependency specification.
7. Document random seed and deterministic execution practices.
8. Introduce experiment-level provenance records.
9. Review repository hygiene and tracked environment artifacts before any cleanup.
10. Configure versioned releases and investigate Zenodo DOI integration.
11. Complete a FAIR implementation review using actual project evidence.

---

**Document status:** Initial Draft — Project Owner Approved.

**Open Science commitment:** ExoAnalytica aims to promote transparent, reproducible, traceable, and responsibly shared exoplanet research through practices aligned with FAIR data principles and NASA Open Science guidance.
