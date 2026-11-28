Title: Scoring and results

# Scoring and results

## Trigger scoring

On the run detail page, under **Run scoring**:

1. Select a scoring method (default: **Automatic (pattern-based)**).
2. Set msqrob2 options if needed: imputation method, minimum per-group completeness.
3. Click **Run scoring**.
4. Reload the page to check progress.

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

![Stage results](images/stage-results-run-a.png)

*One row per stage. Status: pass/flag/halt.*

## Protein results table

Click a column header to sort. Use the filter panel above the table to range-filter any metric or restrict to curated-organelle-list members.

![Protein results table, strong run, filtered to organelle markers](images/protein-table-run-a.png)

![Protein results table, weak run, filtered to organelle markers](images/protein-table-run-c.png)

*Filtered to curated organelle list members, sorted by composite rank. Result: Positive / Negative candidate / Nonsignificant. GO enrichment shows `-` throughout: see [index]({filename}index.md).*

## Quality checks and organelle match

![Organelle match table](images/organelle-match-table-run-a.png)

![Organelle match chart](images/organelle-chart-run-a.png)

*Quality checks: ROAST validity, organelle enrichment, run quality (see [Automatic bad-run detection]({filename}07-automatic-bad-run-detection.md)). Organelle match: every curated list, best match first.*
