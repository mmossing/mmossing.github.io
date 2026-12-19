#!/bin/bash

# Backup and Restructure Jekyll Site Script
# This script creates a backup branch before restructuring the Jekyll site

# Step 1: Ensure you're in the correct directory
if [ ! -d "_posts" ]; then
    echo "Error: This script must be run from the root of your Jekyll repository."
    exit 1
fi

# Step 2: Create a backup branch
BRANCH_NAME="backup-before-restructure"
echo "Creating backup branch: $BRANCH_NAME..."
git branch $BRANCH_NAME
git checkout $BRANCH_NAME
git push origin $BRANCH_NAME

echo "Backup branch created. Switching back to main branch..."
git checkout main

# Step 3: Move _posts content to new structured directories
mkdir -p _ride_blocks _regions

# Move posts into the appropriate ride_blocks directory (assuming YYYY-MM-DD format)
for file in _posts/*.md; do
    if [[ -f "$file" ]]; then
        ride_block_name=$(basename "$file" | cut -d'-' -f1-3)
        mv "$file" "_ride_blocks/${ride_block_name}.md"
    fi
done

echo "Moved all posts to _ride_blocks/."

# Step 4: Update _config.yml to define collections
CONFIG_FILE="_config.yml"
if ! grep -q "collections:" "$CONFIG_FILE"; then
    echo -e "\ncollections:\n  regions:\n    output: true\n    permalink: /regions/:path/\n  ride_blocks:\n    output: true\n    permalink: /ride_blocks/:path/\n" >> "$CONFIG_FILE"
    echo "Updated _config.yml with collections."
else
    echo "_config.yml already contains collections section. Skipping..."
fi

# Step 5: Commit and push changes
echo "Committing changes..."
git add .
git commit -m "Refactored Jekyll site: moved posts to _ride_blocks and updated config"
git push origin main

echo "Site restructuring complete! Test with: bundle exec jekyll serve"
