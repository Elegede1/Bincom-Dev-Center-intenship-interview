import pandas as pd
from collections import Counter
import statistics

# Data from the table
data = {
    'day': ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY'],
    'colors': [
        'GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN',
        'ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE',
        'GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE',
        'BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN',
        'GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE'
    ]
}

df = pd.DataFrame(data)

# Combine all colors into a single list
all_colors = ', '.join(df['colors']).split(', ')

# Correcting a typo
all_colors = [color if color != 'BLEW' else 'BLUE' for color in all_colors]

# Frequency of each color
color_counts = Counter(all_colors)

# 1. Mean color
# The mean of a categorical variable is the mode
mean_color = statistics.mode(all_colors)
print(f"1. The mean color is: {mean_color}")

# 2. Most worn color
most_worn_color = color_counts.most_common(1)[0][0]
print(f"2. The most worn color is: {most_worn_color}")

# 3. Median color
sorted_colors = sorted(all_colors)
median_color = sorted_colors[len(sorted_colors) // 2]
print(f"3. The median color is: {median_color}")

# 4. Variance of the colors
# Variance is not well-defined for categorical data.
# We can, however, calculate the variance of the frequencies.
frequencies = list(color_counts.values())
variance_of_frequencies = statistics.variance(frequencies)
print(f"4. The variance of the color frequencies is: {variance_of_frequencies}")

# 5. Probability of choosing red
probability_of_red = color_counts['RED'] / len(all_colors)
print(f"5. The probability of choosing red is: {probability_of_red}")

# 7. Recursive search algorithm
def recursive_search(arr, target, index=0):
    if index >= len(arr):
        return -1
    if arr[index] == target:
        return index
    return recursive_search(arr, target, index + 1)

# Example usage:
numbers = [1, 5, 8, 10, 12, 15]
target_number = 10
result = recursive_search(numbers, target_number)
print(f"7. The index of {target_number} is: {result}")


# 8. Random 4-digit binary number to decimal
import random

binary_number = ''.join(random.choice('01') for _ in range(4))
decimal_number = int(binary_number, 2)
print(f"8. The random binary number is {binary_number}, which is {decimal_number} in decimal.")


# 9. Sum of the first 50 Fibonacci sequence
def fibonacci_sum(n):
    a, b = 0, 1
    sum = 0
    for _ in range(n):
        sum += a
        a, b = b, a + b
    return sum

print(f"9. The sum of the first 50 Fibonacci numbers is: {fibonacci_sum(50)}")

# 10. Process the binary sequence
input_sequence = "0101101011101011011101101000111"
output_sequence = ""
one_count = 0
for bit in input_sequence:
    if bit == '1':
        one_count += 1
        if one_count % 3 == 0:
            output_sequence += '1'
        else:
            output_sequence += '0'
    else:
        output_sequence += '0'

print(f"10. The output for the given sequence is: {output_sequence}")
