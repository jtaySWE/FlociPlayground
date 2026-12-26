import boto3

client = boto3.client("bedrock-runtime",
    region_name="us-east-1",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test")


resp = client.converse(
    modelId="anthropic.claude-3-sonnet-20241022-v1:0",
    messages=[{"role": "user", "content": [{"text": "What is coding?"}]}]
)

print(resp["output"]["message"]["content"][0]["text"])