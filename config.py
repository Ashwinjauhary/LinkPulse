import os
from dotenv import load_dotenv # type: ignore

load_dotenv()

# Playwright Settings
USER_DATA_DIR = os.path.join(os.getcwd(), "user_data")
HEADLESS = os.getenv("HEADLESS", "True").lower() == "true"

# LinkedIn URLs
LINKEDIN_INVITATIONS_URL = "https://www.linkedin.com/mynetwork/invitation-manager/"

# Bot Behavior
DAILY_LIMIT = int(os.getenv("DAILY_LIMIT", 20))
MIN_DELAY_BETWEEN_ACCEPTS = float(os.getenv("MIN_DELAY", 2)) 
MAX_DELAY_BETWEEN_ACCEPTS = float(os.getenv("MAX_DELAY", 5))

# LangChain Settings (Optional)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
