# AL-002 — Personalized cold email outreach

A free n8n workflow by Syed Uzair that researches prospects with Tavily, writes personalized messages with AWS Bedrock, sends through SMTP and tracks outreach in Google Sheets. Discord provides notifications.

## Free use

This workflow is **100% free of charge from Syed Uzair**. You may use, modify, distribute and sell this package, including for commercial purposes, without paying Syed Uzair. Third-party products and services, including n8n and connected providers, remain subject to their own terms, licenses and fees. This permission does not grant rights to third-party products. The package is provided as-is, without warranty.

## Download the workflow and template

The files are currently stored in parts because of the upload method used. To rebuild the **workflow JSON, lead-sheet XLSX and PDF manual**:

1. Download the repository using **Code → Download ZIP** and extract it.
2. Open a terminal in the `AL-002-Personalized-Cold-Email` folder and run `python3 rebuild_files.py` (on Windows, `py rebuild_files.py`).
3. The script checks the files and creates `AL-002-workflow.json`, `AL-002-Lead-Sheet.xlsx` and `AL-002-User-Manual.pdf` in that folder. Import the JSON into n8n and the XLSX into Google Sheets.

An additional [CSV lead-sheet template](AL-002-Lead-Sheet.csv) is available directly. The XLSX keeps the supplied spreadsheet formatting; both contain headers rather than real leads. The `source` folder holds the pieces used by the reconstruction script.

## Setup and use

Connect your Google Sheets, Tavily, AWS Bedrock, SMTP and Discord credentials. Replace the sender and offer placeholders in the three Brain prompts, choose your spreadsheet and private Discord destinations, and review the schedules. The canvas notes and PDF manual cover the setup and how to switch to a compatible AI model.

**Before activation:** This workflow sends email automatically. The Router’s second output connects to two SMTP senders using the same recipient, subject and body. Correct this route and check it with controlled recipients to avoid duplicate sends. Review the Dispatch Gate condition and confirm it evaluates as intended. Establish reply and opt-out handling, and review applicable outreach rules.

Syed used the original configured workflow for three months without a crash. This shareable copy replaces credentials, account details and business-specific prompts; it needs its own configuration and has not been verified by a clean-import end-to-end test.
