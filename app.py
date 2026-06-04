import boto3
import os

SOURCE_BUCKET = os.environ.get("source-data-bucket-shubham")
DEST_BUCKET = os.environ.get("destination-data-bucket-shubham")

s3 = boto3.client("s3")

response = s3.list_objects_v2(Bucket=SOURCE_BUCKET)

for obj in response.get("Contents", []):
    key = obj["Key"]

    copy_source = {
        "Bucket": SOURCE_BUCKET,
        "Key": key
    }

    s3.copy_object(
        Bucket=DEST_BUCKET,
        Key=key,
        CopySource=copy_source
    )

    print(f"Copied {key}")

print("Transfer completed")