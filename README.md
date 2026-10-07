# ☁️ Cloud Cost Calculator

A web app that estimates monthly AWS costs (EC2, S3, data transfer) using **live pricing data** pulled directly from AWS's own Pricing API — not hardcoded guesses.

🔗 **Live demo:** [cloud-cost-calculator.onrender.com](https://cloud-cost-calculator.onrender.com/)

> ⚠️ Hosted on Render's free tier — the app sleeps after 15 minutes of inactivity. First load after a while may take 30-60 seconds to wake up. Totally normal, not broken — just refresh if it feels stuck.

## 🔍 What It Does

Pick an EC2 instance type, enter your expected usage (hours/month, storage, data transfer), and the app calculates a real-time cost estimate by querying AWS directly.

## 📸 Screenshots

**The calculator form:**
![Cloud Cost Calculator Form](screenshots/form.png)

**Live pricing result (t2.micro):**
![Result for t2.micro](screenshots/result-t2micro.png)

**Live pricing result (t3.medium) — showing prices update per instance type:**
![Result for t3.medium](screenshots/result-t3medium.png)

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Cloud Integration:** AWS SDK for Python (`boto3`), AWS Pricing API
- **Frontend:** HTML, CSS (Jinja2 templating)
- **Hosting:** Render (free tier)
- **Containerization:** Docker
- **Also explored:** AWS Elastic Beanstalk

## ⚙️ How It Works

1. You submit an instance type, hours, storage, and data transfer through the form
2. Flask calls AWS's Pricing API (`boto3`) to fetch the current On-Demand hourly rate for that EC2 instance type in `us-east-1`
3. Prices are cached in memory per instance type, so repeated lookups don't hit AWS unnecessarily
4. Total estimated monthly cost is shown, broken down by EC2, S3, and data transfer

## 🔐 Security Note

The deployed version runs on an IAM user scoped to a single permission (`pricing:GetProducts`) — nothing else. Even if those credentials were ever exposed, they can only read pricing data, not touch any real AWS resource. Credentials are passed to the app via environment variables on Render, never committed to the repo. A $1 billing alarm is also set on the AWS account as a backstop.

## 🚀 Running It Locally

```bash
git clone https://github.com/kholeshruti/cloud-cost-calculator.git
cd cloud-cost-calculator
pip install -r requirements.txt
```

Configure AWS credentials (needed for live pricing):
```bash
aws configure
```

Run it:
```bash
python app.py
```
Visit `http://127.0.0.1:5000`.

## 🐳 Running with Docker

```bash
docker build -t cloud-cost-calculator .
docker run -p 8080:8080 cloud-cost-calculator
```

## 📌 What I Learned

- Working with AWS's Pricing API and `boto3` for live cloud cost data
- Writing least-privilege IAM policies from scratch — scoping a user down to one single action instead of using broad managed policies
- Deploying on AWS Elastic Beanstalk, including debugging stuck CloudFormation stacks and environment health issues when the automated launch repeatedly failed
- Recognizing when a managed platform (Render) is the more practical choice over raw AWS infrastructure for a small, low-traffic project
- Passing cloud credentials securely via environment variables instead of hardcoding them, so the repo stays safe to make public
- Containerizing the app with Docker and running it as a portable image
- Practicing AWS cost safety end-to-end: billing alarms, scoped permissions, and tearing down unused resources

## 📄 License

MIT License