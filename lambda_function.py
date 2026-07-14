import json
import boto3

# Connect to DynamoDB
dynamodb = boto3.resource("dynamodb")

# Table name
table = dynamodb.Table("ChatbotKnowledge")


def lambda_handler(event, context):

    # Read JSON body
    body = json.loads(event["body"])

    # User message
    question = body["message"].lower().strip()

    try:
        # Search DynamoDB
        response = table.get_item(
            Key={
                "question": question
            }
        )

        # Check if answer exists
        if "Item" in response:
            answer = response["Item"]["answer"]
        else:
            answer = "Sorry, I don't know the answer."

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "answer": answer
            })
        }

    except Exception as e:

        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }