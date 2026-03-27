import numpy as np

temp_list = [28, 32, 30, 37, 36, 38]

temp_array = np.array(temp_list)

max_temp = np.max(temp_array)
min_temp = np.min(temp_array)

print(f"Maximum Temperature: {max_temp}°C")
print(f"Minimum Temperature: {min_temp}°C")

avg_temp = np.mean(temp_array)
print(f"Average Temperature: {avg_temp:.2f}°C")

last_three_days = temp_array[-3:]
print(f"Last 3 days temperatures: {last_three_days}")
