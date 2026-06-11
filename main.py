import os
import time
import requests
from dotenv import load_dotenv

#loads data from .env.example file and can also be used with github workflows
load_dotenv()
API_URL = os.getenv("API_URL")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
TARGET_KEYWORDS = os.getenv("TARGET_KEYWORDS", "explore").lower().split(",")
PLATFORM_NAME = os.getenv("PLATFORM_NAME", "Job Monitor")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/json",
}

POSTED_JOB_IDS = set()


def send_discord_message(title, job_id, keyword_matched=None):
    """Sends a structured, formatted notification payload to a Discord channel webhook."""
    if job_id == -1:
        message_content = f"MONITOR UPDATE: No active listings found matching keywords: {TARGET_KEYWORDS}.\n*Latest checked: {title}*"
    else:
        message_content = (
            f"NEW OPPORTUNITY FOUND!\n"
            f"Platform: {PLATFORM_NAME}\n"
            f"Matched Keyword: `{keyword_matched.upper()}`\n"
            f"Position: {title}\n"
            f"Job ID: {job_id}\n"
            f"Go check the portal immediately!"
        )

    payload = {"content": message_content}

    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        if response.status_code == 204:
            print(f"[SUCCESS] Discord notification sent perfectly for Job ID {job_id}!")
        else:
            print(f"[WARNING] Discord responded with status code: {response.status_code}")
    except Exception as e:
        print(f"[ERROR] Failed to send Discord message: {e}")


def fetch_and_filter_jobs():
    """Hits the targeted endpoint and checks active arrays against search criteria."""
    global POSTED_JOB_IDS
    try:
        print(f"[{time.strftime('%X')}] Requesting endpoint data from REST API...")
        response = requests.get(API_URL, headers=HEADERS, timeout=10)
        response.raise_for_status()

        payload = response.json()
        job_data = payload.get("data", {})
        positions = job_data.get("positions", [])

        if positions:
            match_found_in_this_run = False
            current_run_matches = set()
            first_title = positions[0].get("name", "")

            # Iterate through the returned active positions array
            for position in positions:
                job_title = position.get("name", "")
                job_id = position.get("displayJobId", "Unknown ID")

                # Check if any target keywords are in the job title
                matched_keyword = next((kw for kw in TARGET_KEYWORDS if kw in job_title.lower()), None)

                if matched_keyword:
                    match_found_in_this_run = True
                    current_run_matches.add(job_id)

                    # Trigger alert only for newly indexed Job IDs
                    if job_id not in POSTED_JOB_IDS:
                        print(f"Match found: '{job_title}' (ID: {job_id}). Triggering alert...")
                        send_discord_message(job_title, job_id, keyword_matched=matched_keyword)
                else:
                    print(f"Skipping unrelated listing: '{job_title}'")

            # Reset state for listings that have been closed/removed
            POSTED_JOB_IDS = current_run_matches

            # Send a reset notification if no target roles remain open
            if not match_found_in_this_run:
                print("No relevant keywords matched active positions in this check cycle.")
                send_discord_message(first_title, -1)

        else:
            print("API connected, but positions array was empty.")

    except Exception as e:
        print(f"Backend connection error or parsing exception: {e}")


def monitor():
    print("=========================================")
    print(f"    Automated {PLATFORM_NAME} v1.1       ")
    print("=========================================")
    fetch_and_filter_jobs()


if __name__ == "__main__":
    monitor()