import boto3
from botocore.client import Config

# Paste your Access Key and Secret Key from MinIO console
s3 = boto3.client(
    "s3",
    endpoint_url       = "http://localhost:9000",  # your docker port
    aws_access_key_id  = "CRRW7b3F2tkPtB50On54",       # from Access Keys page
    aws_secret_access_key = "YgCqvWEtCSQglNozwdCI4FLw0Ob9Bgr25VxZl75s",    # shown once at creation
    region_name        = "us-east-1",            # matches MINIO_REGION
    config             = Config(signature_version="s3v4")
)


# test connection by listing buckets
response = s3.list_buckets()
for bucket in response['Buckets']:
    print(bucket['Name'])



#upload file to bucket
# s3.upload_file('/home/blacky/working/github-workspace/python/pyspark/datascience/data/employee.csv', 'spark-data', 'employee.csv')

# list objects in bucket
# response = s3.list_objects_v2(Bucket='spark-data')
# for obj in response.get('Contents', []):
#     print(obj['Key'])

# # get presigned URL for an object
# url = s3.generate_presigned_url('get_object', Params={'Bucket': 'spark-data', 'Key': 'employee.csv'}, ExpiresIn=3600)
# print(url)