def calculate_sums(number):
	limit = abs(number)
	positive_sum = sum(range(1, limit + 1))
	negative_sum = sum(range(-1, -limit - 1, -1))
	return positive_sum, negative_sum


try:
	integer = int(input("Enter an integer: "))
	positive, negative = calculate_sums(integer)
	print("Sum of positive integers:", positive)
	print("Sum of negative integers:", negative)
except ValueError:
	print("Please enter a valid integer.")
