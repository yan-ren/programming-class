t, _ = map(int, input().split())

def is_heavy_light(s):
    frequency = {}

    for ch in s:
        frequency[ch] = frequency.get(ch, 0) + 1
        # if ch not in frequency:
        #     frequency[ch] = 1
        # else:
        #     frequency[ch] += 1

    previous_heavy = frequency[s[0]] > 1

    for i in range(1, len(s)):
        current_heavy = frequency[s[i]] > 1
        if current_heavy == previous_heavy:
            return False
        else:
            previous_heavy = current_heavy

    return True


for _ in range(t):
    if is_heavy_light(input()):
        print('T')
    else:
        print('F')