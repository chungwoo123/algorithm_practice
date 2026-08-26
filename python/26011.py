T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):

    N, K = map(int, input().split())

    # 1 이상 N 이하 자연수 a, b, c, d 중 a+b-c=K를 만족하는 정수 쌍 (a,b,c,d) 개수 구하기
    # BFS + DP?
    # a+b-c-d = (a+b)-(c+d) = K
    # 즉 a+b = num1, c+d = num2라고 할 때, 
    # num1 - num2 = K를 만족하는 정수 쌍 (num1, num2)
    # 이를 만족하는 (a,b) , (c,d)
