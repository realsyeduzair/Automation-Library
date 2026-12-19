# AL-002 — Personalized cold email outreach

A free n8n workflow by Syed Uzair that researches prospects with Tavily, writes personalized messages with AWS Bedrock, sends through SMTP and tracks outreach in Google Sheets. Discord provides notifications.

## Download

[Download the complete AL-002 package](AL-002-workflow-package.zip)

The ZIP includes the n8n workflow JSON, formatted lead-sheet XLSX, PDF user manual and free-use notice. Extract it, import the JSON into n8n and import the XLSX into Google Sheets. The [CSV lead-sheet template](AL-002-Lead-Sheet.csv) is also available separately.

## Free use

This workflow is **100% free of charge from Syed Uzair**. You may use, modify, distribute and sell this package, including for commercial purposes, without paying Syed Uzair. Third-party products and services, including n8n and connected providers, remain subject to their own terms, licenses and fees. This permission does not grant rights to third-party products. The package is provided as-is, without warranty.

## Setup and use

Connect your Google Sheets, Tavily, AWS Bedrock, SMTP and Discord credentials. Replace the sender and offer placeholders in the three Brain prompts, choose your spreadsheet and private Discord destinations, and review the schedules. The canvas notes and PDF manual cover the setup and how to switch to a compatible AI model.

**Before activation:** This workflow sends email automatically. The Router randomly picks one of three sender paths (output 0 to Sender 1, 1 to Sender 2, 2 to Sender 3), so each email goes out once; review the routing and test with controlled recipients. Review the Dispatch Gate condition and confirm it evaluates as intended. Establish reply and opt-out handling, and review applicable outreach rules.

Syed used the original configured workflow for three months without a crash. This shareable copy replaces credentials, account details and business-specific prompts; it needs its own configuration and has not been verified by a clean-import end-to-end test.
