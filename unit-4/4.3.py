# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(7)
stores = ["Store A", "Store B", "Store C", "Store D"]

flat = np.random.randint(1000, 5000, size=120).astype(float)
flat[[5, 47, 99]] = -1
data = flat.reshape(30, 4)
weekly = flat[:120].reshape(3, 10, 4)
print("1D shape:", flat.shape, "| Matrix shape:", data.shape, "| Weekly view shape:", weekly.shape)

masked = np.ma.masked_less(data, 0)
medians = np.ma.median(masked, axis=0).filled()
clean = np.where(data < 0, medians, data)
print("\nInvalid values replaced with column medians:", np.round(medians, 1))

print("\n--- Column-wise (per store) statistics ---")
for i, s in enumerate(stores):
    col = clean[:, i]
    print(f"{s}: sum={col.sum():.0f}, mean={col.mean():.1f}, std={col.std():.1f}, best day={col.argmax() + 1}")

print("\n--- Row-wise (per day) statistics (first 5 days) ---")
print("Daily totals:", clean.sum(axis=1)[:5])
print("Daily means :", np.round(clean.mean(axis=1)[:5], 1))
print("Best store per day:", [stores[i] for i in clean.argmax(axis=1)[:5]])

print("\n--- Slicing ---")
print("Days 1-7 for Store B:", clean[0:7, 1])
print("Block 2 (days 11-20) mean per store:", np.round(clean[10:20].mean(axis=0), 1))
print("Last 3 days, stores C & D:\n", clean[-3:, 2:])

threshold = np.percentile(clean, 90)
outliers = clean[clean > threshold]
print(f"\n90th percentile = {threshold:.1f}; outliers above it ({outliers.size}): {np.sort(outliers)}")

share = clean / clean.sum(axis=1, keepdims=True) * 100
print("\nPercentage share of each store (first 3 days):\n", np.round(share[:3], 2))
with_gst = clean * 1.18
print("\nDay-1 sales with 18% GST:", np.round(with_gst[0], 2))
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0)
print("Normalized (z-score) first 3 days:\n", np.round(normalized[:3], 3))