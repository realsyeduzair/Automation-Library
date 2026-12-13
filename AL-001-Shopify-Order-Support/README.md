# AI-assisted Shopify order support with Gmail drafts and Slack (AL-001)

An n8n workflow for handling “where is my order?” support emails. A filtered Gmail trigger receives the message, an AI agent assesses the request, and eligible order-status questions can be checked against Shopify. The workflow prepares Gmail drafts for staff to review and can notify a team in Slack.

**Human review is required.** The workflow does not automatically send customer replies by default. A matching email address is not proof of identity. Verify the customer, recipient, order facts and wording before sending.

## Files

- [`AL-001-workflow.json`](AL-001-workflow.json) — sanitized n8n workflow for import.
- [`AL-001-User-Manual.pdf`](AL-001-User-Manual.pdf) — illustrated installation, testing and operations guide.

## Requirements

- An n8n instance, an isolated Gmail test inbox and a separate controlled test sender.
- A Shopify development store and an app in the same organization with `read_orders` and appropriate protected customer-data and email access.
- A compatible AI model and credential. AWS Bedrock Chat is connected in this copy; other model nodes are optional alternatives, not automatic failover.
- A private Slack channel and credentials.

Service, hosting and model charges may apply. Use synthetic data while testing.

## Quick start

1. Import `AL-001-workflow.json` into a new n8n workflow and keep it inactive during setup.
2. In **When Email Received**, replace the example `tester@example.com` filter with your controlled sender. The example is not a working test account.
3. Connect your own Gmail, Shopify, AI model and Slack credentials. No credentials are included.
4. Set your shop subdomain and an API version supported by Shopify in **Set Shopify Parameters**. Replace the channel placeholder in each Slack node with your own private channel.
5. Follow the PDF manual and run the controlled test cases. Verify actual drafts, recipients, order facts and Slack notifications. Keep the optional approval and send nodes disabled.

## Validation and limitations

A related configured development workflow was exercised with test messages, Bedrock, a Shopify development store, Gmail drafts and private Slack. **The exact sanitized JSON in this package has not yet been clean-import tested.** A separate-sender end-to-end test and Gmail failure/recovery test also remain outstanding; complete these before relying on the workflow.

Duplicate detection occurs early, so a later failure may prevent an automatic retry. Monitor the source inbox and establish a safe replay process. Slack failures may not stop the workflow. Draft threading is not guaranteed; fulfilled does not mean delivered. Screenshots in the manual are illustrative, and some node labels changed in this workflow version.

## About

Created by [Syed Uzair](https://syeduzair.dev/). Explore the [Automation Library](https://syeduzair.dev/resources).

[n8n creator profile](https://n8n.io/creators/syeduzair/) (coming soon).
