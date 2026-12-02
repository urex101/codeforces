#136A

friend_count = int(input())
gift_receivers = list(map(int, input().split()))
gift_givers = [0] * friend_count
for giver in range(1, friend_count + 1):
    receiver = gift_receivers[giver - 1]
    gift_givers[receiver - 1] = giver
print(*gift_givers)