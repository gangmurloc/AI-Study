# Mission 0-1 조각 1: Value 뼈대
# 아직 grad와 backward는 없습니다. "값"과 "그 값이 어디서 왔는지"만 기억합니다.


class Value:
    """스칼라 하나와, 그 값을 만든 재료(부모 노드)를 기억하는 노드."""

    def __init__(self, data, _children=(), _op=''):
        self.data = data              # 실제 숫자
        self._prev = set(_children)   # 이 값을 만든 재료 노드들
        self._op = _op                # 어떤 연산으로 만들어졌는지 ('+', '*' 등)

    def __repr__(self):
        return f"Value(data={self.data})"

    def __add__(self, other):         # self + other
        out = Value(self.data + other.data, (self, other), '+')
        return out

    def __mul__(self, other):         # self * other
        out = Value(self.data * other.data, (self, other), '*')
        return out
