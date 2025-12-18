#!/bin/bash
set -e

############################
# CONFIG
############################
MYSQL_HOST="172.20.60.241"
MYSQL_USER="peter"
MYSQL_PASS="xara5463"
MYSQL_DB="nads25db"

BACKUP_ROOT="/home/apps/nads25/backups/mysql"
DATE=$(date +"%Y-%m-%d_%H%M%S")
BACKUP_DIR="$BACKUP_ROOT/$DATE"

RETENTION_DAYS=14
LOG_FILE="$BACKUP_ROOT/backup.log"

############################
# START
############################
mkdir -p "$BACKUP_DIR"

echo "[$(date '+%F %T')] Start backup $MYSQL_DB" >> "$LOG_FILE"

mysqldump \
  -h "$MYSQL_HOST" \
  -u "$MYSQL_USER" \
  -p"$MYSQL_PASS" \
  --single-transaction \
  --routines \
  --triggers \
  --events \
  --default-character-set=utf8mb4 \
  "$MYSQL_DB" \
  | gzip > "$BACKUP_DIR/${MYSQL_DB}.sql.gz"

echo "[$(date '+%F %T')] Backup done: $BACKUP_DIR/${MYSQL_DB}.sql.gz" >> "$LOG_FILE"

############################
# CLEAN OLD BACKUPS
############################
find "$BACKUP_ROOT" -mindepth 1 -maxdepth 1 -type d -mtime +$RETENTION_DAYS -exec rm -rf {} \;

echo "[$(date '+%F %T')] Old backups cleaned" >> "$LOG_FILE"
