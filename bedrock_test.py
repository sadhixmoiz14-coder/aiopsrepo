import boto3
import os

client = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)

model_id = os.environ["BEDROCK_MODEL_ID"]

print("Testing Amazon Nova Micro...")

try:
    response = client.converse(
        modelId=model_id,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "text": "Reply with exactly: AI WORKING"
                    }
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 256,
            "temperature": 0
        }
    )

    answer = response["output"]["message"]["content"][0]["text"]

    print("SUCCESS!")
    print(answer)

except Exception as e:
    print("BEDROCK ERROR:")
    print(str(e))
