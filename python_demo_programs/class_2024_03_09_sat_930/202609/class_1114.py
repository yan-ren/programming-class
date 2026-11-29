# exercise: check valid brackets, check nesting of () [] {}, valid: [(())], invalid : ([)]
s = '[(())]'

def valid_brackets(s):
    pairs = {')': '(', ']': '[', '}':'{'}
    stack = []

    for ch in s:
        if ch in '([{':
            stack.append(ch)
        else:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return len(stack) == 0

from collections import deque

queue = deque()

queue.append('A')
queue.append('B')
queue.append('C')

print(queue[0])
print(queue.popleft())
print(list(queue))

'''
Queue practice

Process commands in order. 'JOIN name' adds a customer at the rear. 'SERVE' removes and reports
the front name, or 'EMPTY' if nobody is waiting. 'FRONT' reports the front name without removing
it, or 'EMPTY'. Return a list containing one response for each SERVE or FRONT command.
def serve_customers(commands):
    pass
Examples
commands = ["JOIN Ana", "JOIN Ben", "FRONT", "SERVE",
"SERVE", "SERVE"]
serve_customers(commands) -> ["Ana", "Ana", "Ben", "EMPTY"]
Constraints: 0 <= number of commands <= 100,000; valid formats; single-word names of 1-20
letters; names may repeat; 'EMPTY' is reserved.
Target: O(m) time, O(m) worst-case auxiliary space for m commands (bounded name length).
Hint: Use deque. Only SERVE changes the front.
'''
def serve_customers(commands):
    queue = deque()
    output = []
    for command in commands:
        parts = command.split(' ')
        if parts[0] == 'JOIN':
            queue.append(parts[1])
        elif parts[0] == 'SERVE':
            if queue:
                output.append(queue.popleft())
            else:
                output.append('EMPTY')
        elif parts[0] == 'FRONT':
            if queue:
                output.append(queue[0])
            else:
                output.append('EMPTY')
    return output

'''
Tasks is a list of (name, required_time) pairs in arrival order. All tasks are available initially. Give
the front task up to quantum units of work. If it finishes, record its name; otherwise place it at the
rear. Return names in completion order.

Examples
finish_order([("A", 3), ("B", 1), ("C", 2)], 1)
-> ["B", "C", "A"]
'''