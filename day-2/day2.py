with open("./input.txt") as fp:
    code = fp.read().strip()

COLORS = "roygbv"


def compute(code, colors):
    """Compute the distance for the code, given the color order"""
    roll = current = 0
    base = len(colors)
    for value in (colors.index(i) for i in code):
        if current >= value:
            roll += base
        current = value
    return roll + current


# first problem
print(compute(code, COLORS))  # 3963

# second problem
print(
    compute(sorted(code, key=lambda x: [COLORS[0], *COLORS[-1:0:-1]].index(x)), COLORS)
)  # 6427
