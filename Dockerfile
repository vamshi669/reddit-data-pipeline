# Use a newer, more secure Airflow image with Python 3.11
FROM apache/airflow:2.10.2-python3.11

# Set working directory
WORKDIR /opt/airflow

# Copy requirements file
COPY requirements.txt .

# Switch to root for installing system dependencies
USER root

# Update system packages and install required build tools
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        gcc \
        python3-dev \
        build-essential \
        libssl-dev \
        libffi-dev \
        libpq-dev \
        curl && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Switch back to the airflow user
USER airflow

# Upgrade pip and install dependencies safely
RUN pip install --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt

# Default Airflow command
CMD ["bash"]
