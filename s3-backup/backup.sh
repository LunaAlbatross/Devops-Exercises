#!/bin/bash

BACKUP_FILE="backup.tar.gz"

tar -czf $BACKUP_FILE app.conf

aws s3 cp $BACKUP_FILE s3://s3-demo-jun19/

echo "Backup uploaded successfully"
