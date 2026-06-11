# Simple Internship Monitor

A Python-based automation 
engine that interfaces directly 
with JSON-based REST APIs to monitor data 
updates in real-time, delivering immediate 
notifications to a Discord channel via webhooks.

## 🚀 Features
- **Direct REST Integration**: Avoids heavy frontend overhead by targeting clean JSON API layers.
- **In-Memory Filtering**: Leverages state tracking with Python sets to evaluate new indices and prevent duplicate alert spam.
- **Multi-Keyword Search**: Supports concurrent array filtering for multiple keyword sets.
- **Abstract Configuration**: Fully decouple your endpoints and application secrets using system environment variables.

## ☁️ Continuous Deployment via GitHub Actions
You can automate this script to run silently in the cloud at regular 
intervals (e.g., every 30 minutes) using GitHub Actions workflows entirely for free.
#### 1. **Add Repository Secrets**
Because your .env file is excluded via .gitignore for security, you must store your credentials safely inside GitHub:
Go to your GitHub repository -> Settings -> Secrets and variables -> Actions.
Click New repository secret and add the following keys:
API_URL (Your target REST API endpoint),
DISCORD_WEBHOOK_URL (Your Discord webhook address)

#### 2. **Modify the Workflow File**
Add the keywords and the platform name, then enter how frequently you want it to run.

## 📦 Installation & Setup (If you don't want to deploy it)

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/universal-job-monitor.git](https://github.com/your-username/universal-job-monitor.git)
   cd universal-job-monitor
2. **Install Dependencies:**
   ```bash
    pip install -r requirements.txt
3. **Configure Environment Variables Locally**
- Create a .env file in the root directory of your project. You can copy the template provided in .env.example:
    ```bash
       cp .env.example .env
    ```
- Open the newly created .env file and populate it with your specific configurations:
    
        API_URL=[https://example.com/api/careers/endpoint](https://example.com/api/careers/endpoint)
        DISCORD_WEBHOOK_URL=[https://discord.com/api/webhooks/your-actual-webhook-id](https://discord.com/api/webhooks/your-actual-webhook-id)
        PLATFORM_NAME=Microsoft Careers
        TARGET_KEYWORDS=explore,intern,software

4. **Run the Monitor**
- Execute the script to run an on-demand check against the target API:

    ```bash
    python monitor.py