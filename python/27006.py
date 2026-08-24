# 입력 변수 정의
N = int(input())

# N*N 첫 번째 격자판 입력
map1 = [list(map(int, input().split())) for _ in range(N)]

# N*N 두 번째 격자판 입력
map2 = [list(map(int, input().split())) for _ in range(N)]

# 두 정수 