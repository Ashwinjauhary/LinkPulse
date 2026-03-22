import asyncio
import random
import os
import sys
from playwright.async_api import async_playwright # type: ignore
import config # type: ignore

async def random_delay(min_s=config.MIN_DELAY_BETWEEN_ACCEPTS, max_s=config.MAX_DELAY_BETWEEN_ACCEPTS):
    delay = random.uniform(min_s, max_s)
    log_message(f"Waiting for {delay:.2f} seconds...")
    await asyncio.sleep(delay)

import re
from datetime import datetime

def log_message(msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_msg = f"[{timestamp}] {msg}"
    print(full_msg)
    with open("bot_log.txt", "a", encoding="utf-8") as f:
        f.write(full_msg + "\n")

async def check_login(page):
    """Checks if the user is already logged in by looking for a profile icon or similar."""
    try:
        log_message(f"Checking if already logged in... Current URL: {page.url}")
        # Use a more relaxed wait and a generous initial sleep for dynamic content
        await page.goto("https://www.linkedin.com/feed/", wait_until="domcontentloaded", timeout=60000)
        await page.wait_for_timeout(7000) 

        # We look for the 'Me' button or common nav elements
        if await page.get_by_role("button", name=re.compile(r"Me|profile", re.IGNORECASE)).count() > 0:
            log_message("Login detected via 'Me' button role.")
            return True
            
        if await page.get_by_text("Me", exact=True).count() > 0:
            print("Login detected via 'Me' text.")
            return True

        # Check common URL substrings for feed or home
        if "/feed/" in page.url:
             log_message("Login assumed via /feed/ URL.")
             return True

        indicators = [
            ".global-nav__me", 
            "#global-nav-typeahead",
            ".share-box-feed-entry__trigger",
            "a[href='/feed/']"
        ]
        
        for selector in indicators:
            if await page.query_selector(selector):
                print(f"Login detected via selector: {selector}")
                return True
        
        print(f"No login indicators found. Final URL was {page.url}")
        return False
    except Exception as e:
        print(f"Login check skipped due to timeout/error: {e}")
        return False

async def run_bot():
    async with async_playwright() as p:
        # Create user data directory if it doesn't exist
        if not os.path.exists(config.USER_DATA_DIR):
            os.makedirs(config.USER_DATA_DIR)

        browser = await p.chromium.launch_persistent_context(
            user_data_dir=config.USER_DATA_DIR,
            headless=config.HEADLESS,
            slow_mo=500  # For stability
        )

        page = await browser.new_page()
        
        if not await check_login(page):
            if not config.HEADLESS:
                log_message("Waiting for manual login... Please log in in the opened browser window.")
                print("The bot will continue once it detects you are logged in.")
                
                # Loop until one of the indicators is found
                while True:
                    await page.wait_for_timeout(2000)
                    indicators = [".global-nav__me", ".share-box-feed-entry__trigger", "input[aria-label='Search']", "a[href='/feed/']"]
                    found = False
                    for selector in indicators:
                        if await page.query_selector(selector):
                            print(f"Login detected! Resuming...")
                            found = True
                            break
                    if found:
                        break
            else:
                print("Not logged in and running in headless mode. Please run with HEADLESS=False once to log in.")
                await browser.close()
                return

        log_message("Logged in successfully. Navigating to Invitations page...")
        # Increased timeout and changed wait condition
        await page.goto(config.LINKEDIN_INVITATIONS_URL, wait_until="domcontentloaded", timeout=60000)
        
        # Explicitly wait for the list of invitations to ensure buttons are loaded
        # The container for invitations usually has a specific class or role
        log_message("Waiting for page elements to load...")
        await page.wait_for_timeout(5000) # Give it 5 generous seconds for dynamic content

        accept_count: int = 0
        while accept_count < config.DAILY_LIMIT:
            # Re-fetch buttons in case of page refresh/update
            locators = await page.get_by_role("button", name="Accept").all()
            
            if not locators:
                log_message("No more invitations found.")
                break

            print(f"Found {len(locators)} invitations. Accepting one...")
            
            # Click the first available accept button without using index to avoid IDE error
            button = None
            for loc in locators: # type: ignore
                button = loc
                break
            
            if button is None:
                break

            try:
                # Ensure it's visible and clickable
                await button.scroll_into_view_if_needed()
                await button.click()
                accept_count = accept_count + 1 # type: ignore
                print(f"Accepted invitation {accept_count}/{config.DAILY_LIMIT}")
                
                # Randomized delay to mimic human behavior
                await random_delay()
                
            except Exception as e:
                print(f"Failed to click accept button: {e}")
                break

        log_message(f"Task completed. Total accepted today: {accept_count}")
        await browser.close()

if __name__ == "__main__":
    try:
        asyncio.run(run_bot())
    except KeyboardInterrupt:
        print("Bot stopped by user.")
