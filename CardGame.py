# Codeforces Problem: Card Game
# Problem Link: https://codeforces.com/problemset/problem/106/A
trump_suit = str(input())
card1, card2  = map(str, input().split())

rank = ["6", "7", "8", "9", "T", "J", "Q", "K", "A"]

if card1[1] == trump_suit:
    if card1[1] != card2[1]:
        print("YES")
    else:
        if rank.index(card1[0]) > rank.index(card2[0]):
            print("YES")
        else:
            print("NO")
elif card2[1] == trump_suit:
    print("NO")
else:
    if card1[1] == card2[1]:
        if rank.index(card1[0]) > rank.index(card2[0]):
            print("YES")
        else:
            print("NO")
    else:
        print("NO")
