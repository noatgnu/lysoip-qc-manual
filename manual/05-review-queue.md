Title: Review queue

# Review queue

1. Click **Run quality**.
2. Find the run in the list.
3. Click **Mark as good example** to trust it as a reference, or **Flag as bad example** to reject it.
4. Click **Revoke decision** or **Un-reject** to undo either action.

![Review queue, nothing labeled yet](images/review-queue-unlabeled.png)

![Run marked as a good example](images/review-queue-run-a-marked-good.png)

![Run flagged as a bad example](images/review-queue-run-c-flagged-bad.png)

## Run quality

Every run's **Quality checks** table shows a **Run quality** row, judged against other runs' trust/reject labels:

- With 5+ trusted and 5+ rejected runs: a trained model's probability that this is a good IP.
- With 20+ trusted runs (fewer than 5 rejected): a statistical outlier test against the trusted runs. See [Automatic bad-run detection]({filename}07-automatic-bad-run-detection.md) for a full walkthrough.
- Below both thresholds: not enough labeled runs yet.
