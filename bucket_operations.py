import boto3

# AWS Credentials
access_key = "YOUR_ACCESS_KEY"
secret_key = "YOUR_SECRET_KEY"
region = "ap-south-1"

# Create S3 Client
s3 = boto3.client(
    "s3",
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    region_name=region
)

# Function to check bucket
def check_bucket(bucket_name):

    try:
        s3.head_bucket(Bucket=bucket_name)
        return True

    except:
        return False


# Bucket Name
bucket = "ujjawal-data-engineering-670467382177-ap-south-1-an"

# Calling Function
result = check_bucket(bucket)

# Print Output
if result == True:
    print("Bucket is Present")
else:
    print("Bucket is Not Present")

# Ques 2
# Function to create bucket
def create_bucket(bucket_name):

    if check_bucket(bucket_name):
        print("Bucket already exists")

    else:
        s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={
                "LocationConstraint": region
            }
        )
        print("Bucket created successfully")
create_bucket(bucket)

# Ques 3
# Function to upload CSV file

def upload_csv(bucket_name, file_name):

    try:
        s3.upload_file(file_name, bucket_name, file_name)
        print("CSV File Uploaded Successfully")

    except Exception as e:
        print("File Upload Failed")
        print(e)


# Function Call
upload_csv(bucket, "On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2008_11.csv")