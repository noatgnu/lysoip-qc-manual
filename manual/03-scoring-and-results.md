Title: Scoring and results

# Scoring and results

## Trigger scoring

On the run detail page, under **Run scoring**:

1. Select a scoring method (default: **Automatic (pattern-based)**).
2. Set msqrob2 options if needed: imputation method, minimum per-group completeness.
3. Click **Run scoring**.

A flash message confirms the task was enqueued. Scoring runs in the background; reload the page to check progress.

![Scoring enqueued](images/run-detail-scoring-triggered.png)

Metrics and the tool behind each one:

| Metric | Tool |
|---|---|
| `fold_change`, `significance` | msqrob2 or limma |
| `compass` | cRomppass |
| `crapome` | SAINTexpress |
| `reproducibility` | replicate CV |
| `go_evidence` | goatools + GO annotation file |
| `organelle_specificity` | your curated organelle marker lists |

## Stage results

Once scoring finishes, check **Stage results**: one row per pipeline stage, with status (pass/flag/halt) and a detail blob.

![Stage results](images/stage-results-run-a.png)

## Protein results table

One row per protein: every metric column, composite rank, and a Result classification (Positive / Negative candidate / Nonsignificant). Click a column header to sort. Use the filter panel above the table to range-filter any metric or restrict to curated-organelle-list members.

![Protein results table, strong run](images/protein-table-run-a.png)

![Protein results table, weak run](images/protein-table-run-c.png)

## Quality checks and organelle match

**Quality checks**: the ROAST whole-run validity test and an organelle-marker enrichment summary.

**Organelle match, all curated lists**: tests Positive/Negative candidates against every imported organelle list, BH-FDR corrected, best match first.

![Organelle match table](images/organelle-match-table-run-a.png)

![Organelle match chart](images/organelle-chart-run-a.png)
