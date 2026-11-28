Title: Importing a run

# Importing a run

## Step 1: upload SDRF

1. Click **Import analysis**.
2. Select **Source format**: `spectronaut`, `fragpipe`, `generic_tidy`, or `diann`.
3. Enter **Label** and **Batch**.
4. Choose an SDRF file (tab-separated, one row per sample).
5. Click **Import**.

![Import step 1: SDRF upload](images/import-step1-sdrf.png)

## Step 2: map IP vs. WCL

1. Select the SDRF column that encodes the IP/control split.
2. Enter the exact value that means IP.
3. Enter the exact value that means control (WCL).
4. Click **Create run**.

![Import step 2: mapping to IP/WCL groups](images/import-step2-mapping.png)

This creates the run and its samples. No abundance data exists yet.

![Run detail right after creation](images/run-detail-created.png)

## Step 3: upload abundance data

On the run detail page:

1. Choose the **Abundance data file** (required). Sample columns must match the samples created in step 2.
2. Optionally choose a **Peptide-level companion file**. If given, scoring uses msqrob2. If omitted, scoring uses limma.

![Files chosen, before upload](images/run-detail-files-selected.png)

3. Click **Upload**.

The page reloads itself once ingestion finishes. Confirm it worked on the **Proteins** page, filtered to this run:

![Protein list filtered to this run, after upload](images/protein-list-after-upload.png)

Repeat for each run you want to import.
