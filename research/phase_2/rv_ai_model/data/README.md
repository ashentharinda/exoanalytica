# Research Data Directory — Radial Velocity

## 1. Purpose

This directory contains research data associated with the ExoAnalytica radial-velocity (RV) research workflow.

ExoAnalytica is being developed as a multi-method exoplanet research system covering:

- Transit photometry
- Radial velocity
- Gravitational microlensing

This directory specifically manages data associated with the RV research workflow. Data organization for other detection methods should be documented separately according to their respective research workflows.

The directory supports transparent data management, provenance tracking, reproducibility, and the ongoing implementation of FAIR data practices.

## 2. Directory Structure

```text
data/
├── raw/
├── interim/
├── processed/
└── manifests/
    └── source_manifest.csv
```

### raw/

Intended for original or minimally modified RV observations obtained from external astronomical archives and research sources.

Original observations should be preserved wherever practical. Source identifiers, acquisition dates, instrument information, and applicable reuse conditions should be documented.

### interim/

Intended for temporary or intermediate datasets generated during RV data preparation, extraction, validation, and processing.

Intermediate data should retain sufficient information to identify their inputs and relevant processing steps.

### processed/

Intended for cleaned, transformed, normalized, or analysis-ready RV datasets.

Processed data should be traceable to their original sources and documented processing procedures.

### manifests/

Contains machine-readable metadata describing RV research data sources and their provenance.

The existing `source_manifest.csv` provides a structured template for recording source and observation metadata.

## 3. RV Data Sources and Provenance

Relevant RV research sources include:

- ESO HARPS data archives and catalogues.
- NASA Exoplanet Archive resources.
- Other verified astronomical RV datasets where applicable.

Where available and relevant, records should document:

- Source archive or publication.
- Target identifier.
- Instrument and observing mode.
- Original filename or archive identifier.
- Download or access date.
- Observation count.
- Measurement units.
- Time format and time standard.
- Measurement uncertainties.
- Relevant stellar activity indicators.
- Licensing and access conditions.
- Validation status.

## 4. Source Manifest

The file `manifests/source_manifest.csv` defines fields for documenting RV data-source provenance.

It is currently a metadata template. The presence of its header does not indicate that all research datasets have been registered.

Future records should be added only after the relevant source information has been verified.

## 5. Data Integrity

Research data should not be silently overwritten or modified.

Where practical:

- Preserve original source files.
- Record processing operations.
- Document data transformations.
- Maintain distinctions between raw and derived observations.
- Use checksums for future versioned dataset releases.
- Retain relevant validation and audit records.

## 6. Scientific Transparency

Data availability does not automatically establish scientific validity.

The following categories should be clearly distinguished:

- Real astronomical observations.
- Known-planet validation datasets.
- Blind discovery datasets.
- Synthetic observations and injected signals.
- Derived and processed datasets.

Observation-level provenance matching must not be interpreted as independent confirmation of a planetary discovery.

Known-signal validation must also remain distinct from blind discovery and independent benchmark evaluation.

## 7. FAIR Data Principles

This directory supports the ongoing implementation of the FAIR principles:

- **Findable:** Consistent organization and machine-readable metadata.
- **Accessible:** Clear identification of original archive sources and access conditions.
- **Interoperable:** Documented measurement units, timestamps, and metadata fields.
- **Reusable:** Source attribution, processing information, and validation records.

These are ongoing documentation and implementation objectives, not a claim of complete FAIR compliance.

## 8. Relationship to Other ExoAnalytica Research Methods

The RV data directory is one component of the broader ExoAnalytica research system.

### Transit Photometry

The existing transit model is intended to undergo future retraining using real Kepler and TESS observational data.

This work is planned for a later development stage, following the current RV model research and training activities.

### Gravitational Microlensing

Microlensing research is a future development direction, with potential observational sources including OGLE and NASA's Roman Space Telescope mission when suitable data become available.

These methods have separate data requirements and should maintain their own provenance and validation records.

## 9. Related Documentation

Additional RV research documentation is maintained in:

- `research/phase_2/rv_ai_model/docs/data_sources.md`
- `research/phase_2/rv_ai_model/docs/dataset_strategy.md`
- `research/phase_2/rv_ai_model/docs/harps_dr1_schema.md`

Project-wide research data availability and management are described in the root-level documentation.

## 10. Maintenance

This document should be updated as the RV research workflow, data structure, metadata standards, and provenance practices evolve.

Changes to scientific datasets should be documented separately from changes to this directory guide.

No scientific dataset or model should be modified solely as a consequence of updating this documentation.
