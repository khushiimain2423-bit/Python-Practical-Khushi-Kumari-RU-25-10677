import numpy as np

rng = np.random.default_rng(42)
flat = rng.integers(20, 100, size=120).astype(float)    # 1D array of 120 values
data = flat.reshape(30, 4)                              # 30 days x 4 stores
weekly = data.reshape(3, 10, 4)                         # 3 blocks of 10 days
print("Shape:", flat.shape, "->", data.shape, "->", weekly.shape)

print("\nRow-wise (per day) sum, first 5:", data.sum(axis=1)[:5])
print("Column-wise (per store) sum :", data.sum(axis=0))
print("Column mean :", data.mean(axis=0).round(2))
print("Column std  :", data.std(axis=0).round(2))
print("Best day per store (argmax) :", data.argmax(axis=0))
print("Best store per day, first 5 :", data.argmax(axis=1)[:5])

print("\nBlock 2, store 3 values:", weekly[1, :, 2])
print("Days 1-7, all stores:\n", data[:7])

threshold = np.percentile(data, 90)
outliers = data[data > threshold]
print(f"\n90th percentile = {threshold:.2f}; outliers: {outliers}")

# Broadcasting: percentage share of each store per day, and 18% tax
share = data / data.sum(axis=1, keepdims=True) * 100
print("\nPercentage share (first 3 days):\n", share[:3].round(2))
with_tax = data * 1.18
print("Values with 18% tax (first 3 days):\n", with_tax[:3].round(2))

# Invalid values -> replace with masked column medians
dirty = data.copy()
dirty[2, 1] = -1
dirty[15, 3] = -1
dirty[27, 0] = -1
masked = np.ma.masked_less(dirty, 0)
col_median = np.ma.median(masked, axis=0)
clean = np.where(dirty < 0, col_median, dirty)
print("\nColumn medians (ignoring invalid):", col_median)
print("Invalid cells after cleaning:", int((clean < 0).sum()))