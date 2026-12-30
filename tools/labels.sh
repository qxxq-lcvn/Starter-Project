#!/usr/bin/env bash
# Add the label set in .github/labels.json to a repository. It creates or recolours labels, and deletes none.
# Needs the GitHub command line tool (gh), signed in, and jq.
#   bash tools/labels.sh YOUR-USERNAME/YOUR-REPO
set -euo pipefail
repo="${1:?Give the repository, such as YOUR-USERNAME/YOUR-REPO}"
file="$(dirname "$0")/../.github/labels.json"
jq -r '.[] | [.name, .color, .description] | @tsv' "$file" | while IFS=$'\t' read -r name color description; do
  gh label create "$name" --repo "$repo" --color "$color" --description "$description" --force < /dev/null
done
