import urllib.parse
import boto3

s3 = boto3.client("s3")
EXPECTED = "op,loan_id,change_ts,outstanding_balance,days_past_due,loan_status"

def lambda_handler(event, context):
    results = []
    for record in event["Records"]:
        bucket = record["s3"]["bucket"]["name"]
        key = urllib.parse.unquote_plus(record["s3"]["object"]["key"])
        name = key.split("/")[-1]
        body = s3.get_object(Bucket=bucket, Key=key)["Body"].read().decode("utf-8")
        lines = body.splitlines()
        if name.startswith("loan_changes_") and len(lines) > 1 and lines[0] == EXPECTED:
            target = "bronze/changes/" + name
        else:
            target = "rejected/" + name
        s3.copy_object(Bucket=bucket, Key=target, CopySource={"Bucket": bucket, "Key": key})
        s3.delete_object(Bucket=bucket, Key=key)
        results.append(target)
    print(results)
    return results
