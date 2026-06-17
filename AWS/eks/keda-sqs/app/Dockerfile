FROM public.ecr.aws/docker/library/python:3.8-alpine

WORKDIR /app

# Install boto3 globally so it's in the system path
RUN pip3 install boto3

# Copy your script
COPY sqs-consumer.py .

# Give execution permission just in case
RUN chmod +x sqs-consumer.py

# Run the script directly
ENTRYPOINT ["python3", "/app/sqs-consumer.py"]