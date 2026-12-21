#!/usr/bin/env bash
# Generic BIDS deposit workflow template.
#
# This template validates a prepared BIDS tree, records a reviewable status,
# and leaves the final transfer to the repository-specific release process.
# It performs no publication request, visibility change, or deletion.
# Usage: fnirs_deposit.sh <dataset-id> <snapshot-directory>
set -euo pipefail

ID=${1:?dataset id is required}
SNAP=${2:?snapshot directory is required}
ROOT=${BIDS_DEPOSIT_ROOT:-.}
WORK=${BIDS_DEPOSIT_WORK:-"$ROOT/work/$ID"}
TREE=${BIDS_TREE:-"$WORK/bids"}
STATUS_DIR="$WORK/deposit"
STATUS="$STATUS_DIR/deposit.status"

mkdir -p "$STATUS_DIR"
say() { printf '%s %s\n' "$(date -u +%FT%TZ)" "$*" | tee -a "$STATUS"; }
hold() { say "DEP_HOLD $*"; exit 4; }

[ -d "$SNAP" ] || hold "snapshot directory is missing: $SNAP"
[ -d "$TREE" ] || hold "BIDS tree is missing: $TREE"

say "START $ID generic BIDS deposit"
say "snapshot=$SNAP tree=$TREE"

if command -v bids-validator >/dev/null 2>&1; then
  bids-validator "$TREE" >/dev/null || hold "BIDS validation failed"
else
  [ -f "$TREE/dataset_description.json" ] || hold "dataset_description.json is missing"
  say "BIDS validator unavailable; basic metadata check passed"
fi

find "$TREE" -type f -print0 | sort -z >/dev/null
printf 'validated_at=%s\ndataset_id=%s\n' "$(date -u +%FT%TZ)" "$ID" > "$STATUS_DIR/validation.txt"

if [ "${DRYRUN:-0}" = 1 ]; then
  say "DRYRUN complete; no transfer performed"
  exit 0
fi

say "READY for repository-specific review and transfer"
say "DEP_DONE $ID"
