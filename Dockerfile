# Use Python 3.11 slim as base
FROM mcr.microsoft.com/playwright/python:v1.42.0-jammy

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright browsers (already in the base image, but just in case)
RUN playwright install chromium

# Copy the rest of the code
COPY . .

# Create user_data directory
RUN mkdir -p /app/user_data

# Set environment variables
ENV USER_DATA_DIR=/app/user_data
ENV HEADLESS=True

# Command to run the bot
CMD ["python", "linkedin_bot.py"]
