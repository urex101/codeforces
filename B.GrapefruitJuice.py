#2292B

numberoftests = int(input())
for test in range(numberoftests):
    numberofgrape, fruitperglass, joyperglass = map(int, input().split())
    grapeseq = list(map(int, input().split()))
    grapeseq.sort(reverse=True)

    totaljoy = 0

    while len(grapeseq) >= fruitperglass and sum(grapeseq[-fruitperglass:]) <= joyperglass:
        for fruit in range(fruitperglass):
            grapeseq.pop()
        totaljoy += joyperglass

    totaljoy += sum(grapeseq)
    print(totaljoy)