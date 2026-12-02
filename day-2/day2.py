with open("./input.txt") as fp:
    code = fp.read().strip()


colors = "roygbv"


def compute(code, colors):
    roll = current = 0
    base = len(colors)
    for value in (colors.index(i) for i in code):
        if current >= value:
            roll += base
        current = value
    return roll + current


# first problem
print(compute(code, colors))  # 3963

# second problem
print(
    compute(sorted(code, key=lambda x: [colors[0], *colors[-1:0:-1]].index(x)), colors)
)  # 6427
