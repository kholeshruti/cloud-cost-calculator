from flask import Flask, render_template, request
import boto3
import json

app = Flask(__name__)

pricing_client = boto3.client('pricing', region_name='us-east-1')

INSTANCE_TYPES = ["t2.micro", "t2.small", "t3.micro", "t3.medium"]
REGION_DISPLAY_NAME = "US East (N. Virginia)"  # matches region code us-east-1

S3_PRICE_PER_GB = 0.023
DATA_TRANSFER_PRICE_PER_GB = 0.09

# Simple cache so we don't call AWS every single time for the same instance type
price_cache = {}

def get_ec2_price(instance_type):
    if instance_type in price_cache:
        return price_cache[instance_type]

    try:
        response = pricing_client.get_products(
            ServiceCode='AmazonEC2',
            Filters=[
                {'Type': 'TERM_MATCH', 'Field': 'instanceType', 'Value': instance_type},
                {'Type': 'TERM_MATCH', 'Field': 'location', 'Value': REGION_DISPLAY_NAME},
                {'Type': 'TERM_MATCH', 'Field': 'operatingSystem', 'Value': 'Linux'},
                {'Type': 'TERM_MATCH', 'Field': 'tenancy', 'Value': 'Shared'},
                {'Type': 'TERM_MATCH', 'Field': 'preInstalledSw', 'Value': 'NA'},
                {'Type': 'TERM_MATCH', 'Field': 'capacitystatus', 'Value': 'Used'},
            ],
            MaxResults=1
        )

        price_list = response['PriceList']
        if not price_list:
            return None

        product = json.loads(price_list[0])
        terms = product['terms']['OnDemand']
        term_key = list(terms.keys())[0]
        price_dimensions = terms[term_key]['priceDimensions']
        price_key = list(price_dimensions.keys())[0]
        price_per_hour = float(price_dimensions[price_key]['pricePerUnit']['USD'])

        price_cache[instance_type] = price_per_hour
        return price_per_hour

    except Exception as e:
        print(f"Pricing API error: {e}")
        return None


@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    error = None

    if request.method == 'POST':
        instance_type = request.form['instance_type']
        hours = float(request.form['hours'])
        storage_gb = float(request.form['storage_gb'])
        data_transfer_gb = float(request.form['data_transfer_gb'])

        ec2_hourly_price = get_ec2_price(instance_type)

        if ec2_hourly_price is None:
            error = "Couldn't fetch live pricing right now. Try again in a moment."
        else:
            ec2_cost = ec2_hourly_price * hours
            s3_cost = S3_PRICE_PER_GB * storage_gb
            transfer_cost = DATA_TRANSFER_PRICE_PER_GB * data_transfer_gb
            total_cost = ec2_cost + s3_cost + transfer_cost

            result = {
                "ec2_hourly_price": round(ec2_hourly_price, 4),
                "ec2_cost": round(ec2_cost, 2),
                "s3_cost": round(s3_cost, 2),
                "transfer_cost": round(transfer_cost, 2),
                "total_cost": round(total_cost, 2),
            }

    return render_template('index.html', instance_types=INSTANCE_TYPES, result=result, error=error)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=8080)