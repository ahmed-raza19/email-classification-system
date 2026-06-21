"""
Generates a synthetic but realistic labeled email dataset for training.
Categories: Inquiry, Complaint, Feedback, Spam
Run this once to produce data/emails.csv
"""

import csv
import random

random.seed(42)

INQUIRY_TEMPLATES = [
    "Hi, I wanted to ask if the {product} is available in {color}.",
    "Could you tell me more about the pricing for the {product}?",
    "Do you offer international shipping for the {product}?",
    "What is the expected delivery time for orders placed today?",
    "I'm interested in the {product}. Can you share the specifications?",
    "Is there a student discount available on the {product}?",
    "Can I get a quote for bulk orders of the {product}?",
    "What payment methods do you accept for online orders?",
    "Does the {product} come with a warranty?",
    "I would like to know your business hours for customer support.",
    "Can you clarify the return policy for the {product}?",
    "Is the {product} compatible with older devices?",
]

COMPLAINT_TEMPLATES = [
    "I received the {product} damaged and I am extremely disappointed.",
    "My order has been delayed for two weeks now with no update.",
    "The {product} I purchased stopped working after one day.",
    "I was charged twice for the same order, please fix this immediately.",
    "Customer support has not responded to my emails for days.",
    "This is the worst experience I have had with an online store.",
    "The {product} does not match the description on your website.",
    "I am requesting a full refund for the {product} due to poor quality.",
    "Your delivery agent was extremely rude during the handover.",
    "I have been waiting on hold for over an hour, this is unacceptable.",
    "The packaging was completely destroyed and the {product} was broken inside.",
    "I want to escalate this complaint, no one is helping me.",
]

FEEDBACK_TEMPLATES = [
    "Just wanted to say the {product} exceeded my expectations, great job!",
    "Your customer service team was incredibly helpful, thank you.",
    "I love how easy your website is to navigate.",
    "The quality of the {product} is amazing for the price.",
    "Delivery was fast and the packaging was excellent.",
    "I have recommended the {product} to all my friends already.",
    "Great experience overall, will definitely shop here again.",
    "The new update to your app made things much smoother.",
    "Really appreciate the quick response from your support team.",
    "Just a quick note to say thanks for the smooth checkout experience.",
    "The {product} works perfectly and looks even better in person.",
    "Five stars, everything about this purchase was excellent.",
]

SPAM_TEMPLATES = [
    "Congratulations! You have WON a free {product}, click here now!!!",
    "Limited time offer, get rich quick with this one simple trick.",
    "URGENT: Your account will be suspended, verify your password now.",
    "You are our lucky winner of $1,000,000, claim your prize today.",
    "Buy cheap the {product} now, 90% off, click this link immediately.",
    "Hot singles in your area want to meet you, click here.",
    "Free trial, no credit card needed, act now before it's too late!!!",
    "Your package could not be delivered, click here to reschedule and pay a fee.",
    "Make $5000 a week working from home, no experience required.",
    "Dear winner, send your bank details to claim your inheritance.",
    "Lowest prices guaranteed on the {product}, click now, offer ends today!!!",
    "You've been selected for a free gift card, verify your details here.",
]

PRODUCTS = [
    "wireless headphones", "laptop stand", "running shoes",
    "smart watch", "office chair", "coffee maker",
    "backpack", "desk lamp", "bluetooth speaker", "tablet",
]
COLORS = ["black", "white", "blue", "red", "grey", "green"]


def fill(template):
    return template.format(
        product=random.choice(PRODUCTS),
        color=random.choice(COLORS),
    )


def build_rows(templates, label, count):
    rows = []
    for _ in range(count):
        template = random.choice(templates)
        rows.append({"text": fill(template), "category": label})
    return rows


def main():
    rows = []
    rows += build_rows(INQUIRY_TEMPLATES, "Inquiry", 60)
    rows += build_rows(COMPLAINT_TEMPLATES, "Complaint", 60)
    rows += build_rows(FEEDBACK_TEMPLATES, "Feedback", 60)
    rows += build_rows(SPAM_TEMPLATES, "Spam", 60)
    random.shuffle(rows)

    with open("data/emails.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["text", "category"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} labeled emails into data/emails.csv")


if __name__ == "__main__":
    main()
