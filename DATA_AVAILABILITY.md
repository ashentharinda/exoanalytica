# Data Availability Statement

- **Project:** ExoAnalytica
- **Repository:** https://github.com/ashentharinda/exoanalytica
## 1. Overview

ExoAnalytica is an independent research software project focused on AI-assisted exoplanet discovery, vetting, and characterization. Its research scope includes transit photometry, radial velocity (RV), and gravitational microlensing.

This document describes the availability, origin, provenance, and reuse conditions of astronomical data associated with the project.

## 2. Publicly Available Data Sources

### 2.1 Transit Photometry

The project uses or is designed to work with publicly available Kepler and Transiting Exoplanet Survey Satellite (TESS) photometric observations.

Relevant observations can be accessed through the Mikulski Archive for Space Telescopes (MAST), subject to the applicable archive access conditions and data policies.

The project supports light-curve retrieval and/or user-provided light-curve files through its existing application workflow.

### 2.2 Radial Velocity Observations

The project uses the ESO HARPS radial-velocity catalogue as an important source for its RV research and provenance investigations.

- **Source:** ESO HARPS Radial Velocity Catalogue (HARPS DR1)
- **Archive:** European Southern Observatory (ESO)
- **DOI:** https://doi.org/10.18727/archive/33

Additional reference resources investigated or considered include the NASA Exoplanet Archive, DACE, and HARPS RVBank. Their inclusion as references does not imply that all records from these resources have been downloaded or incorporated into the project.

### 2.3 Gravitational Microlensing

Gravitational microlensing is part of the project's broader research scope. Potential public data sources include OGLE and future NASA Roman Space Telescope observations.

These sources are identified as research directions; this statement does not claim that a complete microlensing dataset or operational microlensing analysis pipeline is currently available.

## 3. Project Research Data

### 3.1 HARPS Provenance Research Dataset

The project's Stage 6 research records document an 18-target HARPS dataset containing **37,442 radial-velocity observations**.

According to the Stage 6 progress report, the local observation records were cross-matched against the ESO HARPS RV catalogue using target identifiers and observation timestamps. The report records successful matching for all 37,442 observations, with no unmatched or duplicate observation keys reported in that audit.

This result documents observation-level provenance matching. It does not, by itself, establish independent planet confirmation, final benchmark eligibility, or validated positive and negative machine-learning labels.

The Stage 6 work remains subject to the outstanding validation activities documented in its progress report.

### 3.2 Other Research Data

Project-specific research materials may include:

- Data-processing outputs and intermediate datasets.
- Target-level research and provenance records.
- Radial-velocity analysis outputs.
- Validation and benchmarking reports.
- Model-related datasets and experiment records.

Availability varies by research stage and file. The presence of a research record in the repository does not necessarily mean that the complete underlying archive dataset is redistributed with it.

## 4. Data Access and Repository Availability

Project documentation, source code, and selected research records are maintained in the ExoAnalytica GitHub repository:

https://github.com/ashentharinda/exoanalytica

Some research materials are available within the repository's research directories. The availability of individual files should be checked directly in the repository.

No separate public research-data repository or project DOI is currently declared in this statement.

## 5. Data Licensing and Reuse

Astronomical observations obtained from external archives remain subject to the terms, attribution requirements, and reuse policies of their original providers.

Users should consult the relevant archive documentation and cite the original data source when reusing observations.

This document does not grant redistribution rights over third-party datasets. Raw observations should not be redistributed unless the original provider's terms permit it.

The project software is distributed under the Apache License, Version 2.0 (Apache-2.0), subject to the rights held by the project owner and applicable third-party licences. This software licence does not automatically apply to third-party astronomical datasets or derived research data. No blanket licence is declared for those datasets or research outputs; their individual source terms and applicable restrictions must be reviewed before reuse or redistribution.

## 6. Processed and Derived Data

Derived datasets, processed observations, model inputs, and analysis outputs should retain sufficient provenance information to identify:

- The original archive or publication.
- Target identifiers and observation identifiers, where available.
- Instrument and observation metadata.
- Data units and time standards.
- Processing and transformation steps.
- Relevant software versions and analysis parameters.

Where practical, future dataset releases should include machine-readable manifests, schema documentation, and checksums to support verification and reproducibility.

## 7. Data Limitations and Scientific Transparency

The availability of observations does not automatically establish the scientific validity of an inferred planetary signal.

In particular:

- A catalogue non-match must not be treated as proof that a target is planet-free.
- Known-planet validation cases must be distinguished from blind discovery tests.
- Provenance matching must not be presented as independent scientific confirmation.
- Synthetic and real observational data must be clearly distinguished.
- Unvalidated labels and incomplete benchmark datasets must be identified as such.

## 8. Future Data Releases

Future releases may include:

- Versioned research datasets.
- Completed source manifests.
- Data dictionaries and machine-readable schemas.
- Processing and provenance metadata.
- Reproducibility instructions.
- Checksums and persistent identifiers.

A DOI or external preservation record will be added only after a corresponding public release has been created and verified.

## 9. Contact and Updates

For questions about project data, provenance, or research reproducibility, please use the contact and issue mechanisms provided by the ExoAnalytica GitHub repository.

This statement will be updated as datasets, documentation, licensing decisions, and public releases mature.
