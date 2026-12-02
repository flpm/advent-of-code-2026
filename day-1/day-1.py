from collections import Counter
from functools import reduce

with open("./input.txt", "r") as fp:
    c = Counter(i for i in fp)

    # first problem: 134626765
    print(reduce(lambda x, y: x * y, [int(i) for i, _ in c.most_common(3)]))

    # second problem: 220355787
    print(reduce(lambda x, y: x * y, [int(i) for i, _ in c.most_common()[-3::]]))
