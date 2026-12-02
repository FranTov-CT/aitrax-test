#!/bin/bash
set -euo pipefail

SOURCE_DIR="${1:-.}"
BACKUP_DIR="${2:-./backups}"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

mkdir -p "$BACKUP_DIR"
ARCHIVE="$BACKUP_DIR/backup_$TIMESTAMP.tar.gz"

tar -czf "$ARCHIVE" -C "$SOURCE_DIR" .
echo "Backup created at $ARCHIVE"
