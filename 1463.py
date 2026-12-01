import sys

n = int(sys.stdin.readline())

# dp[i]: 정수 i를 1로 만드는 최소 연산 횟수
dp = [0] * (n + 1)

# 1은 이미 1이므로 dp[1] = 0, 2부터 n까지 순회
for i in range(2, n + 1):
    # 1. 기본적으로 1을 빼는 경우를 먼저 대입
    dp[i] = dp[i - 1] + 1
    
    # 2. 2로 나누어 떨어지면 비교 후 갱신 (elif가 아닌 독립된 if문 사용!)
    if i % 2 == 0:
        dp[i] = min(dp[i], dp[i // 2] + 1)
        
    # 3. 3으로 나누어 떨어지면 비교 후 갱신
    if i % 3 == 0:
        dp[i] = min(dp[i], dp[i // 3] + 1)

print(dp[n])
