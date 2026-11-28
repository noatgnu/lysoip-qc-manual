Title: Automatic bad-run detection

# Automatic bad-run detection

## Build a trusted reference population

1. Score each reference run (see [Scoring and results]({filename}03-scoring-and-results.md)).
2. Mark each as a good example in the review queue (see [Review queue]({filename}05-review-queue.md)).
3. Repeat until 20+ runs are marked trusted.

![20 runs marked as trusted references](images/review-queue-20-trusted-references.png)

## Score a new run

Quality checks table, Run quality row: Hotelling's T² test against the trusted runs.

![A held-out good run, never labeled, consistent with 20 trusted references](images/quality-checks-good-consistent.png)

*Never manually labeled. Consistent with the trusted runs (p=0.967023).*

![A weak IP run flagged as a statistical outlier against 20 trusted references](images/quality-checks-hotelling-outlier.png)

*Not manually rejected. Flagged as an outlier vs. the trusted runs (p=0.000001).*

Fewer than 20 trusted, or 5+ of both trusted and rejected: see [Review queue]({filename}05-review-queue.md).
