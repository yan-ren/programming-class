# s = 'a b c d e f'
#
# t = s.split() # saparate the string by space
# print(t)

# days = int(input())
#
# for _ in range(days):
#     reports = input().split()
#     coldest_station = ''
#     coldest_temperature = None
#
#     for report in reports:
#         station = report[0:2]
#         temperature_text = report[2:]
#
#         if not station.isupper():
#             continue
#
#         digits = temperature_text
#         if temperature_text.startswith('-'):
#             digits = temperature_text[1:]
#
#         if not digits.isdigit():
#             continue
#
#         temperature = int(temperature_text)
#         if coldest_temperature is None or temperature < coldest_temperature:
#             coldest_temperature = temperature
#             coldest_station = station
#
#     if coldest_temperature is None:
#         print("NONE")
#     else:
#         print(coldest_station, coldest_temperature)


# numbers = [1, 2, 1, 2, 4]

# if 4 in numbers:

# change list original order
# numbers.sort(reverse=True)
# new_numbers = sorted(numbers, reverse=True)
#
# print(new_numbers)
# print(numbers)
#
# print(numbers.count(4))

# numbers = [10, 5, 1, 2, 3, 1, 2, 4, 2, 5]
# new_numbers = []
#
# for number in numbers:
#     if number not in new_numbers:
#         new_numbers.append(number)
#
# print(new_numbers)

# 2024 J3

n = int(input())
scores = []

for _ in range(n):
    scores.append(int(input()))

non_duplicate_scores = []

for score in scores:
    if score not in non_duplicate_scores:
        non_duplicate_scores.append(score)

non_duplicate_scores.sort(reverse=True)
bronze = non_duplicate_scores[2]

print(bronze, scores.count(bronze))
