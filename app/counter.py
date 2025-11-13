class Counter:
    MAX_COUNT = 10000  # 最大カウント
    DIGITS = len(str(MAX_COUNT - 1))  # 表示桁数

    def __init__(self):
        self._count = 0

    def count_up(self):
        self._count = (self._count + 1) % self.MAX_COUNT

    def reset(self):
        self._count = 0

    def format_count(self):
        return f"カウント: [{self._count:0{self.DIGITS}d}]"
