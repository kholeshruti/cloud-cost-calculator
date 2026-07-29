import boto3

client = boto3.client('pricing', region_name='us-east-1')

response = client.describe_services(ServiceCode='AmazonEC2', MaxResults=1)
print(response)