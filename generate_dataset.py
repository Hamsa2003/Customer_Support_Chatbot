import pandas as pd

data = [
["Where is my order?", "You can track your order using the tracking link sent to your email."],
["How can I track my order?", "You can track your order using the tracking link sent to your email."],
["Track my order", "You can track your order using the tracking link sent to your email."],
["Order status", "You can track your order using the tracking link sent to your email."],

["What payment methods do you accept?", "We accept credit cards, debit cards and UPI."],
["Can I pay using card?", "We accept credit cards, debit cards and UPI."],
["Do you accept UPI?", "We accept credit cards, debit cards and UPI."],

["What is your refund policy?", "Refunds are processed within 5 working days."],
["How do I get a refund?", "Refunds are processed within 5 working days."],

["How do I return a product?", "Products can be returned within 7 days of delivery."],
["Can I return my order?", "Products can be returned within 7 days of delivery."],
["Return process", "Products can be returned within 7 days of delivery."],

["What is the delivery time?", "Delivery usually takes 3-5 business days."],
["How long does shipping take?", "Delivery usually takes 3-5 business days."],
["When will my order arrive?", "Delivery usually takes 3-5 business days."]
]

df = pd.DataFrame(data, columns=["question","answer"])

df.to_csv("data/faq_dataset.csv", index=False)

print("Dataset created successfully")