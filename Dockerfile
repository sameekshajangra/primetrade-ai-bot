# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Environment variables (to be overridden at runtime)
ENV BINANCE_API_KEY=""
ENV BINANCE_API_SECRET=""
ENV TELEGRAM_BOT_TOKEN=""
ENV TELEGRAM_CHAT_ID=""

# Command to run the bot
ENTRYPOINT ["python", "main.py"]
CMD ["--help"]
