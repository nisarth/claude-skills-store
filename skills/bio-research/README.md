# Bio Research

Skills for biological and life sciences research including single-cell analysis, bioinformatics pipelines, scientific writing, and laboratory data management.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [instrument-data-to-allotrope](instrument-data-to-allotrope/) | Convert laboratory instrument output files to Allotrope Simple Model JSON or flattened CSV | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [nextflow-development](nextflow-development/) | Run nf-core bioinformatics pipelines for RNA-seq, WGS/WES, and ATAC-seq analysis | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [scientific-problem-selection](scientific-problem-selection/) | Guide research problem selection, project ideation, and strategic scientific decisions | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [scvi-tools](scvi-tools/) | Deep learning for single-cell analysis using scVI, scANVI, PeakVI, and totalVI | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [single-cell-rna-qc](single-cell-rna-qc/) | Perform quality control on single-cell RNA-seq data with MAD-based filtering and visualizations | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [literature-review](literature-review/) | Conduct systematic literature reviews across PubMed, bioRxiv, and medRxiv databases | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all bio-research skills:
```bash
./scripts/install.sh --category bio-research
```

Or install individual skills:
```bash
cp skills/bio-research/single-cell-rna-qc/SKILL.md ~/.claude/commands/single-cell-rna-qc.md
```

<!-- skills-index:start -->
## Full Skill Index (6)

| Skill | What it does | Source |
|---|---|---|
| [instrument-data-to-allotrope](instrument-data-to-allotrope/SKILL.md) | Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM) JSON format or flattened 2D CSV. Use this skill when scient... | store original |
| [literature-review](literature-review/SKILL.md) | Conduct systematic literature reviews using PubMed, bioRxiv, and other scientific databases. Use this skill when researchers need to develop a search strateg... | store original |
| [nextflow-development](nextflow-development/SKILL.md) | Run nf-core bioinformatics pipelines (rnaseq, sarek, atacseq) on sequencing data. Use when analyzing RNA-seq, WGS/WES, or ATAC-seq data with local FASTQs or ... | store original |
| [scientific-problem-selection](scientific-problem-selection/SKILL.md) | Help scientists select research problems by evaluating novelty, feasibility, and impact. Use this skill when researchers need to pitch new ideas, choose betw... | store original |
| [scvi-tools](scvi-tools/SKILL.md) | Deep learning for single-cell analysis using scvi-tools. Use this skill when users need data integration and batch correction with scVI/scANVI, ATAC-seq anal... | store original |
| [single-cell-rna-qc](single-cell-rna-qc/SKILL.md) | Perform quality control on single-cell RNA-seq data (.h5ad or .h5 files) using scverse best practices with MAD-based filtering and comprehensive visualizatio... | store original |
