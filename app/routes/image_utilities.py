import os
from uuid import uuid4

import boto3
from werkzeug.utils import secure_filename


def upload_image_to_s3(file, folder):
    """Upload an image to our S3 bucket and return its URL."""
    bucket = os.environ["S3_BUCKET_NAME"]
    region = os.environ["AWS_REGION"]

    # The uuid keeps two files with the same name from overwriting each other
    key = f"{folder}/{uuid4()}-{secure_filename(file.filename)}"

    # boto3 finds AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY in the environment
    s3 = boto3.client("s3", region_name=region)

    # ContentType makes browsers display the image instead of downloading it
    s3.upload_fileobj(file, bucket, key, ExtraArgs={"ContentType": file.mimetype})

    return f"https://{bucket}.s3.{region}.amazonaws.com/{key}"
