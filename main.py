import os

TEXT = "The receipts for the agent economy. Every x402 payment, counted honestly."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
