n = input()

games = list(map(int, input().split()))

highest_vote = 0
highest_game = []

for game in games:
    count = games.count(game)
    if count > highest_vote:
        highest_vote = count
        highest_game = []
        highest_game.append(game)
    elif count == highest_vote and game not in highest_game:
        highest_game.append(game)

highest_game.sort()

# join can join list of string, so we need to use map
# to convert list of numbers to list of string
print(' '.join(map(str, highest_game)))