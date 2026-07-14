#!/bin/bash

aws s3 cp \
s3://s3-demo-jun19/backup.tar.gz .

tar -xzf backup.tar.gz

echo "Restore completed"
