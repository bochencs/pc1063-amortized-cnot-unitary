"""Small exact checks, not a formal verification of the synthesis theorem."""

from fractions import Fraction
from itertools import product


def check_markers(words):
    size = len(words)
    records = [(key, 0) for key in range(size)] + [(key, 1) for key in words]
    initial = records.copy()
    swaps = []
    for end in range(2 * size - 1, 0, -1):
        for left in range(end):
            right = left + 1
            if records[left] > records[right]:
                records[left], records[right] = records[right], records[left]
                swaps.append((left, right))
    fields = list(range(2 * size))
    for left, right in reversed(swaps):
        fields[left], fields[right] = fields[right], fields[left]
    positions = fields[:size] + [2 * size]
    for key in range(size):
        assert positions[key + 1] - positions[key] - 1 == words.count(key)
    for left, right in swaps:
        fields[left], fields[right] = fields[right], fields[left]
    for left, right in reversed(swaps):
        records[left], records[right] = records[right], records[left]
    assert fields == list(range(2 * size)) and records == initial


def transpose(matrix):
    return list(zip(*matrix))


def multiply(first, *others):
    result = first
    for other in others:
        columns = transpose(other)
        result = [[sum(left * right for left, right in zip(row, column))
                   for column in columns] for row in result]
    return result


def check_amplification():
    target = [[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]]
    identity = [[int(row == col) for col in range(8)] for row in range(8)]
    prepare = [[Fraction((-1) ** ((row // 2 & col // 2).bit_count()), 2)
                if row % 2 == col % 2 else 0 for col in range(8)] for row in range(8)]
    select = [[(1 if row < 6 else -1) * target[row % 2][col % 2]
               if row // 2 == col // 2 else 0 for col in range(8)] for row in range(8)]
    block = multiply(transpose(prepare), select, prepare)
    assert multiply(transpose(block), block) == identity
    assert [[2 * value for value in row[:2]] for row in block[:2]] == target
    reflection = [[(-1 if index < 2 else 1) * value for value in row]
                  for index, row in enumerate(identity)]
    result = multiply(block, reflection, transpose(block), reflection, block)
    assert [[-value for value in row[:2]] for row in result] == target + [[0, 0]] * 6


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without optimization so assertions are enabled.')
    for size in (2, 4):
        for words in product(range(size), repeat=size):
            check_markers(words)
    for words in (tuple(range(8)), (7,) * 8, (0,) * 8, (7, 2, 2, 0, 4, 7, 2, 1)):
        check_markers(words)
    check_amplification()
    print('PASS: 264 marker-routing cases; rational block amplification and cleanup')
