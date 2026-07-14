# AWS S3 Backup and Restore

## Objective

Create a simple backup and restore solution using Amazon S3.

---

## Prerequisites

* AWS Account
* AWS CLI Installed
* S3 Bucket Created

Configure AWS CLI:

```bash
aws configure
```

Verify:

```bash
aws sts get-caller-identity
```

---

## Create Sample Files

```bash
echo "app config" > app.conf
echo "database config" > db.conf
echo "sample data" > data.txt
```

---

## Backup Script

`backup.sh`

```bash
#!/bin/bash

DATE=$(date +%Y%m%d-%H%M)

BACKUP_FILE="backup-$DATE.tar.gz"

tar -czf $BACKUP_FILE app.conf db.conf data.txt

aws s3 cp $BACKUP_FILE s3://YOUR_BUCKET_NAME/

echo "Backup uploaded successfully"
```

Run:

```bash
chmod +x backup.sh
./backup.sh
```

---

## Verify Backup

```bash
aws s3 ls s3://YOUR_BUCKET_NAME
```

---

## Restore Script

`restore.sh`

```bash
#!/bin/bash

BUCKET="YOUR_BUCKET_NAME"

LATEST=$(aws s3 ls s3://$BUCKET/ | sort | tail -n 1 | awk '{print $4}')

aws s3 cp s3://$BUCKET/$LATEST .

tar -xzf $LATEST

echo "Restore completed successfully"
```

Run:

```bash
chmod +x restore.sh
./restore.sh
```

---

## Result

* Files successfully backed up to S3 ✅
* Files restored from S3 ✅
* Disaster recovery demonstrated ✅

