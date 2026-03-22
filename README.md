# 🚀 LinkPulse AI: The Intelligent LinkedIn Connector

**LinkPulse AI** is a professional-grade, Playwright-powered automation tool designed to streamline your LinkedIn networking. It safely automates the acceptance of connection invitations with human-mimicking behavior, daily limits, and seamless background execution.

---

## ✨ Features

- **🦾 Intelligent Automation**: Automatically detects and accepts pending LinkedIn invitations.
- **🛡️ Safety First**: Implements customizable daily limits and randomized delays to stay within platform safety boundaries.
- **🔄 Persistent Sessions**: Saves your login state locally in a secure `user_data` directory, eliminating the need for daily 2FA or manual logins.
- **👻 Stealth Mode**: Support for headless execution, allowing the bot to run silently in the background.
- **📅 Set & Forget**: Fully compatible with Windows Task Scheduler for daily automated growth.
- **📝 Detailed Logging**: Maintains a `bot_log.txt` to track every action and milestone.

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Playwright** (Browser Automation)
- **Dotenv** (Environment Management)
- **Windows Task Scheduler** (Automation Orchestration)

---

## 📥 Installation

Follow these steps to get **LinkPulse AI** running on your local machine:

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/LinkPulse-AI.git
cd LinkPulse-AI
```

### 2. Set Up Virtual Environment
It is highly recommended to use a virtual environment to keep your dependencies isolated.
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 4. Configure Environment Variables
Copy the template and adjust the settings:
```bash
copy .env.example .env
```
Open `.env` and configure:
- `DAILY_LIMIT`: Maximum invites to accept per run (Recommended: 20-30).
- `HEADLESS`: Set to `False` for the first run to log in manually.
- `MIN_DELAY` / `MAX_DELAY`: Range of seconds to wait between accepts.

---

## 🚀 Usage

### Step 1: Initial Login (Manual)
Before the bot can run in the background, you must log in once manually to save your session.
1. Ensure `HEADLESS=False` in your `.env`.
2. Run the bot:
   ```bash
   python linkedin_bot.py
   ```
3. A browser window will open. Log in to your LinkedIn account.
4. Once you are on the "Invitations" page, the bot will start working.
5. Close the browser once it finishes. Your session is now saved in `user_data/`.

### Step 2: Background Automation
Change `HEADLESS=True` in your `.env`. Now, whenever you run the bot, it will work silently in the background.

---

## ⏰ Windows Task Scheduler Setup (Zero to Infinity)

Automate LinkPulse AI to run every morning at 9:00 AM without any manual intervention.

### 1. Prepare the Execution Scripts
- **`run_bot.bat`**: This file activates your virtual environment and triggers the bot.
- **`hide_run.vbs`**: This VBScript runs the batch file without showing a command prompt window, keeping your workspace clean.

### 2. Create the Task
1. Press `Win + S` and type **Task Scheduler**, then press Enter.
2. In the right sidebar, click **Create Basic Task...**.
3. **Name**: `LinkPulse AI Daily`
4. **Trigger**: `Daily`
5. **Recurrence**: Set your preferred time (e.g., 09:00 AM).
6. **Action**: `Start a program`
7. **Program/script**: Click **Browse** and select `C:\Windows\System32\wscript.exe`.
8. **Add arguments**: Provide the full path to `hide_run.vbs` in quotes, followed by the path to `run_bot.bat`.
   *Example:* `"C:\Users\YourUser\LinkPulse-AI\hide_run.vbs" "C:\Users\YourUser\LinkPulse-AI\run_bot.bat"`
9. **Finish**.

---

## 🐳 Docker Support (Optional)
If you prefer containerized execution, a `Dockerfile` is included.
```bash
docker build -t linkpulse-ai .
docker run -v $(pwd)/user_data:/app/user_data linkpulse-ai
```

---

## ❓ Troubleshooting

- **Browser Not Found**: Run `playwright install chromium`.
- **Login Expired**: If the bot fails to find the invitation page, run it with `HEADLESS=False` and re-log in.
- **Python Path**: Ensure Python is added to your System PATH.

---

## ⚠️ Disclaimer
This tool is for educational purposes only. Automated use of LinkedIn may violate their Terms of Service. Use responsibly and at your own risk. The authors are not responsible for any account restrictions or bans.

---
*Built with ❤️ for productive networking.*
