FROM python:3.12-slim

WORKDIR /workspace

# Copy all scripts and .env into image (adjust paths as needed)
COPY . /workspace

# Install required dependencies
RUN pip install --upgrade pip && \
pip install requests python-dotenv

# Ensure .env permissions for all processes
RUN chmod 777 /workspace/.env

# Optional: Set environment variables for API keys
ENV FIRECRAWL_API_KEY=your_firecrawl_key
ENV TAVILY_API_KEY=your_tavily_key

# Default user is root (can use a non-root user if preferred)
USER root

# Entrypoint runs watcher script automatically
ENTRYPOINT ["bash", "./command_watcher.sh"]
