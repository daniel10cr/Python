import pandas as pd

# creating initial series 

temperatures = [70, 72, 68, 65, 75, 80, 78]
temp_series = pd.Series(temperatures)

# print("Basic Series: ")
# print("temp_series: ")
# print()


# Enhanced Series with temporal indices
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 
			'Friday', 'Saturday', 'Sunday']

# temp_series = pd.Series(temperatures, index=days)

print(temp_series)
# print("temp_series: ")
# print()