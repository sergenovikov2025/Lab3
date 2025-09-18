# Serge Novikov 9/15/2025 Lab 3

import matplotlib.pyplot as plt
import numpy as np
import re

# Results path
file_path = r"C:\Users\hetze\Desktop\CSC216\Labs\Repo\Lab3\build\catch_g_results.txt"

# Convert units
def convert_to_ns(value, unit):
    if unit == 'ns':
        return value
    elif unit == 'us':
        return value * 1e3
    elif unit == 'ms':
        return value * 1e6
    else:
        raise ValueError(f"Unknown unit: {unit}")

# Lists
naive_n, naive_mean, naive_low, naive_high = [], [], [], []
memory_n, memory_mean, memory_low, memory_high = [], [], [], []

# File read
with open(file_path, 'r') as f:
    lines = f.readlines()

current_func = None

for line in lines:
    line = line.strip()
    if line.startswith("naiveG"):
        current_func = "naive"
        match = re.search(r'n=(\d+)', line)
        if match:
            n_val = int(match.group(1))
    elif line.startswith("memoryG"):
        current_func = "memory"
        match = re.search(r'n=(\d+)', line)
        if match:
            n_val = int(match.group(1))
    elif current_func and re.match(r'\d', line):
        tokens = line.split()
        nums = []
        for j in range(0, len(tokens), 2):
            try:
                num = float(tokens[j].replace(',', ''))
                unit = tokens[j+1]
                nums.append(convert_to_ns(num, unit))
            except:
                continue
            if len(nums) == 3:
                break
        if len(nums) == 3:
            mean_val, low_val, high_val = nums
            if current_func == "naive":
                naive_n.append(n_val)
                naive_mean.append(mean_val)
                naive_low.append(low_val)
                naive_high.append(high_val)
            else:
                memory_n.append(n_val)
                memory_mean.append(mean_val)
                memory_low.append(low_val)
                memory_high.append(high_val)
        current_func = None

# Graph
plt.figure(figsize=(8,6))

# naiveG scatter
plt.scatter(naive_n, naive_low, color='lightblue', marker='x', label='naiveG low mean')
plt.scatter(naive_n, naive_mean, color='blue', marker='o', label='naiveG mean')
plt.scatter(naive_n, naive_high, color='cyan', marker='x', label='naiveG high mean')

# memoryG scatter
plt.scatter(memory_n, memory_low, color='orange', marker='x', label='memoryG low mean')
plt.scatter(memory_n, memory_mean, color='red', marker='o', label='memoryG mean')
plt.scatter(memory_n, memory_high, color='gold', marker='x', label='memoryG high mean')

# Best fit curves and R^2 values
coeffs_naive = np.polyfit(naive_n, naive_mean, 2)
p_naive = np.poly1d(coeffs_naive)
r2_naive = 1 - (np.sum((naive_mean - p_naive(naive_n))**2) / np.sum((naive_mean - np.mean(naive_mean))**2))
plt.plot(naive_n, p_naive(naive_n), color='blue', linestyle='--', 
         label=f'naiveG fit: {coeffs_naive[0]:.2f}x² + {coeffs_naive[1]:.2f}x + {coeffs_naive[2]:.2f}, R²={r2_naive:.4f}')

coeffs_memory = np.polyfit(memory_n, memory_mean, 1)
p_memory = np.poly1d(coeffs_memory)
r2_memory = 1 - (np.sum((memory_mean - p_memory(memory_n))**2) / np.sum((memory_mean - np.mean(memory_mean))**2))
plt.plot(memory_n, p_memory(memory_n), color='red', linestyle='--',
         label=f'memoryG fit: {coeffs_memory[0]:.2f}x + {coeffs_memory[1]:.2f}, R²={r2_memory:.4f}')

# Settings
plt.xlabel('n')
plt.ylabel('Time (ns)')
plt.title('Hofstadter G Benchmark')
plt.grid(True)
plt.legend(loc='upper left', fontsize=10)
plt.show()