import sys

N = int(sys.stdin.readline())
end = 1
layer = 1

while N > end:
    end += 6 * layer
    layer += 1

print(layer)