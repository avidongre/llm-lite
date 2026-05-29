FROM docker.litellm.ai/berriai/litellm:main-latest

# Install AWS CLI + latest boto libs
RUN pip install --no-cache-dir --upgrade \
    boto3 \
    botocore \
    botocore[crt] \
    awscli

# Ensure app directory exists
WORKDIR /app

# Optional sanity checks
RUN python -c "import boto3, botocore; print(boto3.__version__, botocore.__version__)"

EXPOSE 4000

CMD ["--config", "/app/config.yaml", "--detailed_debug"]