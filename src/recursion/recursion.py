class Recursion:

    # store lists as class variables
    numbers = [ 9, 4, 8, 10, 2, 4, 8, 3, 14, 4, 8]

    numb_2 = [  8, 10, 2, 14, 4]

    numb_3 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246
    ]
    numb_4 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246,
                132, 135, 584, 432, 591, 204, 417, 405, 362, 658,
                136, 751, 583, 536, 293, 493, 431, 780, 563, 703,
                400, 618, 397, 320, 513, 708, 319, 317, 685, 347,
                758, 439, 145, 378, 158, 384, 551, 110, 408, 648,
                847, 498,  50,  19,     # 64 numbers
    ]


    def __init__(self):
        """
        Constructor.
        """

    def sum(self, _numbers) -> int:
        """
        Return sum of numbers using recursion.
        Follow steps:
        1. Return 0 for an empty list of numbers.
        2. Split the problem by removing the first number `n1` from the list leaving `r` as remaining list (sub-problem).
        3. Invoke `sum(r)` recursively on the remaining list.
        4. Combine the result for the sub-problem with the first number `n1`: `return n1 + sum(r)`.
        """
        if not _numbers:
            return 0
        n1 = _numbers[0]
        r = _numbers[1:]
        return n1 + self.sum(r)


    def fib(self, _n) -> int:
        """
        Return value of n-th Fibonacci number.
        - input: n=8
        - output: 21
        """
        if _n <= 1:
            return _n
        return self.fib(_n - 1) + self.fib(_n - 2)


    def fib_memo(self, _n, memo=None) -> int:
        """
        Return value of n-th Fibonacci number using memoization.
        - input: n=8
        - output: 21
        """
        if memo is None:
            memo = {}

        if _n <= 0:
            return 0
        if _n == 1:
            return 1
        if _n in memo:
            return memo[_n]

        memo[_n] = self.fib_memo(_n - 1, memo) + self.fib_memo(_n - 2, memo)
        return memo[_n]


    def fib_gen(self, _n):
        """
        Return a generator object that yields two lists, one with n and the
        other with corresponding fib(n).
        input: n=16
        output: generator object that produces:
        .. code-block:: ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16],
        .. code-block::  [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987])
        """
        indices = list(range(_n + 1))
        values = []
        a, b = 0, 1

        for _ in indices:
            values.append(a)
            a, b = b, a + b

        yield (indices, values)


    def perm(self, _numbers) -> list:
        """
        Return permutation (all possible arrangements) for a given input list.
        - input: [1, 2, 3]
        - output: [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        """
        if len(_numbers) == 0:
            return [[]]

        result = []
        for i, num in enumerate(_numbers):
            rest = _numbers[:i] + _numbers[i + 1 :]
            for p in self.perm(rest):
                result.append([num] + p)

        return result


    def pset(self, _numbers) -> list:
        """
        Return powerset (set of all subsets) for a given input list.
        - input: [1, 2, 3]
        - output: powerset, [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        """
        if len(_numbers) == 0:
            return [[]]

        rest_subsets = self.pset(_numbers[1:])
        with_first = [[_numbers[0]] + subset for subset in rest_subsets]
        return rest_subsets + with_first


    def find(self, _numbers, match_func) -> list:
        """
        Return list of elements n for which match_func(n) evaluates True.
        """
        if not _numbers:
            return []

        head = [_numbers[0]] if match_func(_numbers[0]) else []
        return head + self.find(_numbers[1:], match_func)


    def find_adjacent(self, pair, _numbers, _i=0) -> list:
        """
        Return list of indexes of adjacent numbers in _numbers.
        """
        if _i >= len(_numbers) - 1:
            return []

        matches = [_i] if tuple(_numbers[_i : _i + 2]) == tuple(pair) else []
        return matches + self.find_adjacent(pair, _numbers, _i + 1)


    def find_pairs(self, n, _numbers) -> list:
        """
        Return list of pairs from _numbers that add to n,
        any pair, any order, no duplicates.
        """
        if len(_numbers) < 2:
            return []

        first = _numbers[0]
        rest = _numbers[1:]
        pairs = []
        seen = set()

        for x in rest:
            if first + x == n and x not in seen:
                seen.add(x)
                pairs.append((first, x))

        return pairs + self.find_pairs(n, rest)


    def find_all_sums(self, n, _numbers) -> list:
        """
        Return all combinations of numbers in _numbers that add to n,
        (any pair, any order, no duplicates).
        """
        results = []
        seen = set()
        m = len(_numbers)

        suffix_pos = [0] * (m + 1)
        suffix_neg = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            val = _numbers[i]
            suffix_pos[i] = suffix_pos[i + 1] + (val if val > 0 else 0)
            suffix_neg[i] = suffix_neg[i + 1] + (val if val < 0 else 0)

        def backtrack(index, current, remaining):
            if remaining == 0 and len(current) > 0:
                key = tuple(sorted(current))
                if key not in seen:
                    seen.add(key)
                    results.append(list(current))
            if index >= m:
                return
            if remaining > suffix_pos[index] or remaining < suffix_neg[index]:
                return

            current.append(_numbers[index])
            backtrack(index + 1, current, remaining - _numbers[index])
            current.pop()

            backtrack(index + 1, current, remaining)

        backtrack(0, [], n)
        return results