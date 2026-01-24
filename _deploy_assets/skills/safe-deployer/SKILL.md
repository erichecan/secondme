---
name: safe-deployer
description: Ensures safe deployment by (1) Summarizing features from code changes, (2) Committing to GitHub, and (3) Deploying to GCP. Use this when the user says "deploy", "部署", or wants to ensure all local modifications are correctly tracked and pushed before going live.
---

# Safe Deployer

This skill prevents "lost changes" by enforcing a verification and synchronization workflow before any deployment.

## Mandatory Workflow

### Step 1: Code-Driven Feature Summary
**Do not use the conversation history or implementation plan for this summary.**
1. Run `python3 scripts/summarize_git_changes.py` (if available) or execute `git diff HEAD`.
2. Analyze the actual code diff to identify:
    - **Frontend Changes**: UI updates in `dashboard-v2`, `websites`, etc.
    - **Backend Changes**: Logic updates in `server/`, API changes.
    - **Skill/Workflow Changes**: Updates to global or local skills.
3. Present the user with a "Feature Manifest" and ask for confirmation.

### Step 2: GitHub Synchronization
Once the summary is confirmed:
1. Stage all changes: `git add .`
2. Commit with a descriptive message based on the Step 1 summary.
3. Push to the remote repository: `git push origin main` (or the current branch).

### Step 3: GCP Deployment
Only after successful push:
1. Trigger the deployment.
    - **Default Command**: `gcloud run deploy --source .` (or specific service commands like `gcloud run deploy print-main-backend --source .`).
2. Verify the deployment status.
3. Provide the user with the service URL and a summary of what was deployed.

## Guidelines
- **Strict Evidence**: If a file is in the diff but not mentioned in your summary, you have failed.
- **Atomic Commits**: Ensure all related changes across modules are committed together to avoid partial deployments.
- **Fail Fast**: If `git push` or `git commit` fails, stop and resolve the conflict before deploying.

## Example Deployment Command
For this workspace:
`gcloud run deploy print-main-backend --source . --region us-central1`
