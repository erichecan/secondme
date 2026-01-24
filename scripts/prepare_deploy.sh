#!/bin/bash
set -e

# Define source and dest
GLOBAL_SKILLS_DIR="$HOME/.agent/skills"
GLOBAL_WORKFLOWS_DIR="$HOME/.agent/workflows"
DEPLOY_ASSETS_DIR="_deploy_assets"

# Clean
rm -rf "$DEPLOY_ASSETS_DIR"
mkdir -p "$DEPLOY_ASSETS_DIR/skills"
mkdir -p "$DEPLOY_ASSETS_DIR/workflows"

# Copy Skills
if [ -d "$GLOBAL_SKILLS_DIR" ]; then
    echo "Copying global skills..."
    cp -RL "$GLOBAL_SKILLS_DIR/"* "$DEPLOY_ASSETS_DIR/skills/"
fi

# Copy Workflows (Aliases)
# Check global and local
if [ -d "$GLOBAL_WORKFLOWS_DIR" ]; then
    echo "Copying global workflows (aliases)..."
    cp -R "$GLOBAL_WORKFLOWS_DIR/"* "$DEPLOY_ASSETS_DIR/workflows/"
fi

LOCAL_WORKFLOWS_DIR=".agent/workflows"
if [ -d "$LOCAL_WORKFLOWS_DIR" ]; then
    echo "Copying local workflows (aliases) from $LOCAL_WORKFLOWS_DIR..."
    cp -R "$LOCAL_WORKFLOWS_DIR/"* "$DEPLOY_ASSETS_DIR/workflows/"
fi

echo "Deployment assets prepared in $DEPLOY_ASSETS_DIR"
