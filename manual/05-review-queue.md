Title: Review queue

# Review queue

1. Click **Run quality**.
2. Find the run in the list.
3. Click **Mark as good example** to trust it as a reference, or **Flag as bad example** to reject it.
4. Click **Revoke decision** or **Un-reject** to undo either action.

![Review queue, nothing labeled yet](images/review-queue-unlabeled.png)

![Run marked as a good example](images/review-queue-run-a-marked-good.png)

![Run flagged as a bad example](images/review-queue-run-c-flagged-bad.png)

## Run-quality test

Each run's Stage results table includes a `run_quality` field, computed from trust/reject labels on other runs:

- With 5+ trusted and 5+ rejected runs, it fits a supervised model and reports `good_ip_probability`.
- With 20+ trusted runs (and fewer than 5 rejected), it runs a Hotelling's T² test against the trusted runs and reports `outlier_pvalue` and `is_outlier`.
- Below both thresholds, it reports `insufficient_training_data`.

![Hotelling's T2 outlier result](images/run-detail-hotelling-outlier-result.png)

In the screenshot above, the cryopreserved (weak IP) run is flagged `is_outlier: true` against a reference population of 20 trusted runs.
