# Basic Mean, Median, and Range Calculation
data = [12, 18, 25, 30, 35, 42, 50]

mean_val = sum(data) / len(data)
sorted_data = sorted(data)
median_val = sorted_data[len(data) // 2]
data_range = max(data) - min(data)

print("Mean:", round(mean_val, 2))
print("Median:", median_val)
print("Range:", data_range)
