import sys

word = sys.stdin.readline().strip().upper()

unique = list(set(word))
counts = [word.count(ch) for ch in unique]

max_cnt = max(counts)
if counts.count(max_cnt) > 1:
    print("?")
else:
    print(unique[counts.index(max_cnt)])