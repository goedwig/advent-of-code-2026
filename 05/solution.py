import sys
from functools import partial, cache
from operator import mul

sys.setrecursionlimit(15_000)

with open("input.txt") as f:
    buttons = f.read().split()


def bksp(v):
    v_str = str(v)
    if len(v_str) == 1:
        return 0
    return int(v_str[:-1])


def oct(v):
    return int(format(v, "o"))


def rdiv(b, a):
    return a // b


def replace(v, v_old, v_new):
    if v == 0:
        return int(v_new)
    return int(str(v).replace(v_old, v_new))


def append(v, v_append):
    if v == 0:
        return int(v_append)
    return int(str(v) + v_append)


noaction = lambda v: v
button_actions = {"[noaction]": noaction}
for button in buttons:
    if button == "[bksp]":
        button_actions[button] = bksp
    elif button == "[oct]":
        button_actions[button] = oct
    elif "*" in button:
        multiplier = int(button[2:-1])
        button_actions[button] = partial(mul, multiplier)
    elif "/" in button:
        divisor = int(button[2:-1])
        button_actions[button] = partial(rdiv, divisor)
    elif "->" in button:
        i = button.index("->")
        v_old = button[1:i]
        v_new = button[i + 2:-1]
        button_actions[button] = partial(replace, v_old=v_old, v_new=v_new)
    else:
        v_append = button[1:-1]
        button_actions[button] = partial(append, v_append=v_append)


def run(seen, value=0, action=noaction, it=0, max_it=3):
    if (new_value := action(value)) <= 9999:
        value = new_value

    if it == max_it or value in seen:
        return {value}

    seen.add(value)

    result = set()
    for next_action_name, next_action in button_actions.items():
        result |= run(seen, value, next_action, it + 1, max_it)

    return result


print(sum(run(seen=set())))
print(sum(run(seen=set(), max_it=10_000)))
