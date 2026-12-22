import boto3

s3 = boto3.client(
     "s3",
     endpoint_url="http://127.0.0.1:5000",
     region_name="us-east-1",
     aws_access_key_id="testing",
     aws_secret_access_key="testing",
)

s3.create_bucket(Bucket="lab-test-bucket")

response=s3.list_buckets()
print("Buckets:", [b["Name"] for b in response["Buckets"]])
