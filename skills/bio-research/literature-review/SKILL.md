---
name: literature-review
description: >
  Conduct systematic literature reviews using PubMed, bioRxiv, and other
  scientific databases. Use this skill when researchers need to develop a search
  strategy, define inclusion criteria, extract data from papers, synthesize findings,
  or identify gaps in the literature. Trigger with "literature review", "search the
  literature", "what papers exist on", "systematic review", "find studies about",
  or "gap analysis".
tags:
  - bio-research
  - literature
  - systematic-review
  - pubmed
  - research-synthesis
arguments:
  - name: topic
    description: "Research topic or question to review"
    required: true
  - name: scope
    description: "Review scope: rapid (10-20 papers, 1 hour), standard (30-50 papers), comprehensive (100+ papers, systematic)"
    required: false
  - name: databases
    description: "Databases to search: pubmed, biorxiv, medrxiv, or all"
    required: false
---

# Systematic Literature Review

Conduct structured literature reviews from search strategy development through synthesis and gap analysis. Use PubMed and bioRxiv tools to search, retrieve, and analyze scientific publications systematically.

## Workflow

### Step 1: Define the Review Question

Structure the research question using the PICO(S) framework:

- **P** (Population): What organism, cell type, patient group, or system?
- **I** (Intervention/Exposure): What treatment, gene, pathway, or variable?
- **C** (Comparison): What is the control or alternative condition?
- **O** (Outcome): What is measured or observed?
- **S** (Study design): What types of studies are relevant (RCT, cohort, in vitro)?

Convert the PICO elements into search terms with synonyms and MeSH terms.

### Step 2: Develop the Search Strategy

Build a structured search query for PubMed:

```
(term1 OR synonym1 OR "MeSH term"[MeSH]) AND
(term2 OR synonym2) AND
(outcome_term OR outcome_synonym) AND
("2020/01/01"[Date - Publication] : "3000"[Date - Publication])
```

Search execution plan:
1. **PubMed**: Use `search_articles` with the constructed query. Apply date filters as needed.
2. **bioRxiv/medRxiv**: Use `search_preprints` to capture recent work not yet indexed in PubMed.
3. **Citation chasing**: Use `find_related_articles` on key papers to find additional relevant work.
4. **Full text retrieval**: Use `convert_article_ids` to find PMCIDs, then `get_full_text_article` for open-access full text.

### Step 3: Screen and Select Papers

Apply inclusion/exclusion criteria to search results:

**Inclusion criteria** (define before screening):
- Relevant population/model system
- Addresses the research question
- Published within the date range
- Acceptable study design
- English language (or specified languages)

**Exclusion criteria**:
- Reviews, editorials, letters (unless specifically sought)
- Retracted publications
- Insufficient methodological detail
- Duplicate publications from the same dataset

Screen in two passes:
1. **Title/abstract screen**: Use `get_article_metadata` to retrieve abstracts. Apply inclusion/exclusion criteria.
2. **Full-text screen**: For papers passing abstract screening, retrieve full text when available. Assess methodological quality.

### Step 4: Extract Data

For each included paper, extract structured information:

| Field                | Description                                      |
|----------------------|--------------------------------------------------|
| Citation             | Authors, year, journal, DOI                      |
| Study design         | RCT, cohort, case-control, in vitro, etc.        |
| Population/model     | Species, cell type, patient cohort details        |
| Sample size          | N per group, replicates                          |
| Key methods          | Assays, techniques, statistical approaches       |
| Main findings        | Primary outcomes with effect sizes               |
| Limitations          | As reported by authors and as assessed            |
| Relevance to question| How this paper addresses the review question      |

### Step 5: Synthesize Findings

Organize extracted data into a narrative synthesis:

1. **Thematic grouping**: Cluster papers by sub-topic, methodology, or finding direction.
2. **Consensus assessment**: Identify where studies agree (strong evidence) and disagree (contested areas).
3. **Methodological comparison**: Note differences in experimental design that may explain conflicting results.
4. **Temporal trends**: Track how understanding has evolved over time.
5. **Gap identification**: Explicitly state what has NOT been studied or remains unresolved.

### Step 6: Produce the Review Report

Assemble findings into a structured report with proper citations.

## Output Format

```
## Literature Review: <Topic>

**Question**: <PICO-formatted question>
**Scope**: <rapid/standard/comprehensive>
**Databases searched**: <list>
**Date range**: <start> to <end>
**Search date**: <date conducted>

### Search Strategy
<Query used for each database>
**Results**: <n> papers found, <n> after deduplication, <n> included after screening

### PRISMA Flow
- Identified: <n>
- Duplicates removed: <n>
- Title/abstract screened: <n>
- Excluded at screening: <n> (reasons: ...)
- Full-text assessed: <n>
- Excluded at full-text: <n> (reasons: ...)
- **Included**: <n>

### Key Findings

#### Theme 1: <Title>
<Narrative synthesis of 3-10 papers with citations>

#### Theme 2: <Title>
<Narrative synthesis>

### Evidence Summary Table
| Study        | Design  | N    | Key Finding        | Effect Size |
|--------------|---------|------|--------------------|-------------|
| Author 2024  | RCT     | 200  | <finding>          | <value>     |

### Gaps and Future Directions
1. <Gap identified> -- Suggested approach: <recommendation>
2. <Gap identified> -- Suggested approach: <recommendation>

### Limitations of This Review
- <limitation of the review methodology>

### References
<Numbered reference list with DOIs>
```

## Examples

**User**: "What do we know about CRISPR base editing efficiency in primary T cells?"
**Action**: Define PICO (P: primary T cells, I: base editing, O: efficiency), search PubMed and bioRxiv, screen results, extract editing efficiency data across studies, synthesize findings by editor type (ABE vs CBE).

**User**: "Do a rapid literature review on GLP-1 agonists and neurodegeneration"
**Action**: Rapid scope (10-20 papers), search PubMed for recent reviews and key primary studies, focus on clinical and preclinical evidence, produce a concise synthesis with gap analysis.

**User**: "I need a comprehensive review for my grant introduction on tumor microenvironment and immunotherapy resistance"
**Action**: Comprehensive scope, search PubMed with MeSH terms, include bioRxiv preprints, extract mechanistic data from 50+ papers, organize by resistance mechanism, identify underexplored areas suitable for grant aims.

## Best Practices

- Always document the search strategy completely. Another researcher should be able to reproduce your search exactly.
- Define inclusion/exclusion criteria BEFORE screening to avoid bias. Do not adjust criteria to include or exclude specific papers after seeing results.
- For rapid reviews, prioritize recent reviews and meta-analyses to get an overview, then read key primary studies they cite.
- Use the PRISMA flow diagram framework even for non-systematic reviews. It provides transparency about how papers were selected.
- When synthesizing, focus on the weight of evidence rather than individual studies. One paper with a surprising result does not override 10 papers showing the opposite.
- Always note the limitations of the review itself: search database coverage, language restrictions, date range, single-reviewer screening.
- Distinguish between preprints (not peer-reviewed) and published papers when citing. Note this distinction explicitly.
- For topics with extensive literature (>500 results), narrow the search with additional terms or date restrictions rather than trying to screen everything.
- Check for retracted papers using PubMed's retraction notices before including studies.
