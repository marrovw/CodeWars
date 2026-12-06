# https://www.codewars.com/kata/55edaba99da3a9c84000003b
def divisible_by(numbers, divisor):
    result = []
    for number in numbers:
        if number % divisor == 0:
            result.append(number)
    return result