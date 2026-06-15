import random

phishing_examples = [
    {
        "subject": "Urgent: Verify Your Account",
        "sender": "security@example-training.com",
        "message": """
Dear User,

Your account requires immediate verification.
Please update your information to avoid service interruption.

This is a TRAINING EXAMPLE.
"""
    },
    {
        "subject": "Congratulations! You Won a Prize",
        "sender": "promo@example-training.com",
        "message": """
Hello,

You have been selected to receive a special reward.

This is a TRAINING EXAMPLE.
Never trust unexpected prize messages without verification.
"""
    },
    {
        "subject": "Password Expiration Notice",
        "sender": "it-support@example-training.com",
        "message": """
Dear Employee,

Your password will expire soon.
Please contact your IT department if you receive suspicious requests.

This is a TRAINING EXAMPLE.
"""
    }
]

email = random.choice(phishing_examples)

print("=" * 50)
print("PHISHING AWARENESS TRAINING SIMULATION")
print("=" * 50)
print("From   :", email["sender"])
print("Subject:", email["subject"])
print(email["message"])

print("\nWarning Signs to Look For:")
print("- Unexpected urgency")
print("- Requests for personal information")
print("- Suspicious sender address")
print("- Too-good-to-be-true offers")
print("- Spelling or grammar mistakes")
print("- Requests to click unknown links")