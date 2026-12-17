# Mission 0-1 조각 1 예측 실습
# 규칙: 각 셀을 실행하기 전에 PREDICT 답을 README 예측 로그(또는 종이)에 먼저 적습니다.
# VS Code에서 '# %%' 위의 Run Cell을 누르면 한 칸씩 실행됩니다.

# %%
from engine import Value

a = Value(2.0)
b = Value(-3.0)
c = Value(10.0)

# %%
e = a * b
# PREDICT 1: e.data 는?
# PREDICT 2: e._op 는?
# PREDICT 3: e._prev 안에는 무엇이 몇 개?
print(e.data, e._op, e._prev)

# %%
d = e + c
# PREDICT 4: d._prev 안에 a와 b가 직접 들어 있을까?
print(d._prev)

# %%
s = a * a
# PREDICT 5: s.data 는? s._prev 의 원소는 몇 개?
print(s.data, len(s._prev))

# %%
# PREDICT 6: 이 줄은 결과가 나올까, 에러가 날까? 에러라면 어떤 에러, 왜?
x = a + 1
