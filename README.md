# ☁️ Cloud Cost Calculator

A web application that estimates monthly AWS costs (EC2, S3, and data transfer) using **live pricing data** pulled directly from AWS's own Pricing API — not hardcoded estimates.

## 🔍 What It Does

Select an EC2 instance type and enter expected usage (hours/month, storage, data transfer), and the app calculates a real-time cost estimate by querying AWS directly via `boto3`.

## 📸 Screenshots

**The calculator form:**
![Cloud Cost Calculator Form](screenshots/form.png)

**Live pricing result (t2.micro):**
![Result for t2.micro](screenshots/result-t2micro.png)

**Live pricing result (t3.medium) — showing prices update per instance type:**
![Result for t3.medium](screenshots/result-t3medium.png)

## 🛠️ Tech Stack

- **Backend:** Python, Flask, Gunicorn
- **Cloud Integration:** AWS SDK for Python (`boto3`), AWS Pricing API
- **Frontend:** HTML, CSS (Jinja2 templating)
- **Cloud Platform:** AWS (IAM, EC2, Elastic Beanstalk)
- **Containerization:** Docker

## ⚙️ How It Works

1. The form takes instance type, hours, storage, and data transfer
2. The Flask backend calls AWS's `pricing` client (`boto3`) to fetch the current On-Demand hourly rate for the selected EC2 instance type in `us-east-1`
3. Prices are cached in-memory per instance type to avoid redundant API calls
4. Total estimated monthly cost is calculated and displayed, broken down by EC2, S3, and data transfer

## 🚀 Running It Locally

```bash
git clone https://github.com/<your-username>/cloud-cost-calculator.git
cd cloud-cost-calculator
pip install -r requirements.txt
```

Configure AWS credentials (required for live pricing):
```bash
aws configure
```

Run the app:
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

## 🐳 Running with Docker

Build the image:
```bash
docker build -t cost-calculator .
```

Run the container, passing AWS credentials as environment variables:
```bash
docker run -p 8080:8080 -e AWS_ACCESS_KEY_ID=your_key -e AWS_SECRET_ACCESS_KEY=your_secret cost-calculator
```

Visit `http://localhost:8080` in your browser. The container runs on Gunicorn rather than Flask's development server.

## ☁️ Deployment

This project was configured for deployment on **AWS Elastic Beanstalk** (Single Instance mode, `t2.micro`, Free Tier eligible), including:
- IAM role and policy setup (`AWSPriceListServiceFullAccess`, `AWSElasticBeanstalkWebTier`)
- A `Procfile` and `requirements.txt` configured for Beanstalk's Python platform

Deployment testing surfaced several real AWS infrastructure issues — IAM instance profile configuration, CloudFormation stack debugging, and Elastic Beanstalk environment health troubleshooting — going beyond just writing application code into the deployment pipeline itself.

## 📌 Key Learnings from This Project

- Working with AWS's Pricing API and `boto3` for live cloud cost data
- IAM roles, policies, and least-privilege permission setups
- Elastic Beanstalk environment configuration and troubleshooting
- Reading and debugging AWS CloudFormation stacks and environment health logs
- Containerizing a Flask application with Docker, including running it on a production WSGI server (Gunicorn)
- Practicing AWS Free Tier cost safety (budgets, billing alarms, resource cleanup)

## 📄 License

This project is open source and available under the MIT License.