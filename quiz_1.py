#Implements decorator to cache func
from functools import lru_cache
import time



def memoize(f):
    cache = {}
    def _wrapper(n):
        if n not in cache:
            cache[n] = f(n)
        return cache[n]
    return _wrapper

#데코레이터는 함수나 메서드의 앞뒤에 추가적인 기능을 넣어주는 도구입니다.
#원래 함수의 기능은 그대로 유지하면서, 그 주위에 추가적인 동작을 덧붙일 수 있습니다.


#lru_cache는 기본적으로 메모리 캐시를 사용하여 
# 함수의 결과를 저장하고, 같은 입력값이 있을 경우 
# 캐시된 결과를 반환합니다.
@lru_cache
def long_func(num: int) -> int:
    r = 0
    for i in range(1000000):
        r += num * i
    return r

if __name__ == '__main__':
    # 첫 번째 실행 시간 측정
    start1 = time.time()
    for i in range(10):
        print(long_func(i))
    end1 = time.time()
    print("첫 번째 실행 시간:", end1 - start1)

    # 캐시 정보 확인
    print(f"첫 번째 실행 후 캐시 상태: {long_func.cache_info()}")

    # 두 번째 실행 시간 측정
    start2 = time.time()
    for i in range(10):
        print(long_func(i))
    end2 = time.time()
    print("두 번째 실행 시간:", end2 - start2)

    # 두 번째 실행 후 캐시 정보 확인
    print(f"두 번째 실행 후 캐시 상태: {long_func.cache_info()}")

"""

0
499999500000
999999000000
1499998500000
1999998000000
2499997500000
2999997000000
3499996500000
3999996000000
4499995500000
첫 번째 실행 시간: 0.6872701644897461
첫 번째 실행 후 캐시 상태: CacheInfo(hits=0, misses=10, maxsize=128, currsize=10)
0
499999500000
999999000000
1499998500000
1999998000000
2499997500000
2999997000000
3499996500000
3999996000000
4499995500000
두 번째 실행 시간: 0.00024509429931640625
두 번째 실행 후 캐시 상태: CacheInfo(hits=10, misses=10, maxsize=128, currsize=10)
"""