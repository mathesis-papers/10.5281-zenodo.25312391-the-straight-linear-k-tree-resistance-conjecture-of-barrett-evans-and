from fractions import Fraction as F


def solve(matrix, rhs):
    size = len(rhs)
    rows = [[F(value) for value in row] + [F(value_rhs)] for row, value_rhs in zip(matrix, rhs)]
    for column in range(size):
        pivot = next(index for index in range(column, size) if rows[index][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for index in range(column + 1, size):
            factor = rows[index][column] / rows[column][column]
            if factor:
                for pos in range(column, size + 1):
                    rows[index][pos] -= factor * rows[column][pos]
    result = [F(0)] * size
    for index in reversed(range(size)):
        result[index] = (rows[index][-1] - sum(rows[index][pos] * result[pos]
                         for pos in range(index + 1, size))) / rows[index][index]
    return result


def vertex_laplacian(size, width, weights=None):
    weights = weights or [1] * width
    def conductance(distance):
        return weights[distance-1] if 0 < distance <= width else 0
    return [[sum(conductance(abs(i - j)) for j in range(size)) if i == other
             else -conductance(abs(i - other)) for other in range(size - 1)]
            for i in range(size - 1)]


def cut_gram(cuts, width, weights=None):
    weights = weights or [1] * width
    gram = [[0] * cuts for _ in range(cuts)]
    for length in range(1, min(width, cuts) + 1):
        for start in range(cuts - length + 1):
            for first in range(start, start + length):
                for second in range(start, start + length):
                    gram[first][second] += weights[length-1]
    return gram


def defect_formula(index, width, weights=None):
    weights = weights or [1] * width
    return sum(weights[length-1] * length * max(length - 1 - index, 0)
               for length in range(1, width + 1))


def scaled_moment(cuts, width, power, weights=None):
    weights = weights or [1] * width
    bulk = sum(weights[length-1] * length**2 for length in range(1, width + 1))
    gram = cut_gram(cuts, width, weights)
    defect = [bulk - sum(row) for row in gram]
    vector = defect[:]
    for _ in range(power):
        vector = [bulk * value - sum(coef * component for coef, component in zip(row, vector))
                  for value, row in zip(vector, gram)]
    return sum(coef * component for coef, component in zip(defect, vector))


def main():
    electrical_cases = 0
    defect_cases = 0
    for width in range(1, 6):
        bulk = sum(length**2 for length in range(1, width + 1))
        for size in range(2, 26):
            cuts = size - 1
            gram = cut_gram(cuts, width)
            drop = solve(gram, [1] * cuts)
            voltage = solve(vertex_laplacian(size, width), [1] + [0] * (cuts - 1))
            assert sum(drop) == voltage[0], (width, size)
            if width == 1:
                assert voltage[0] == cuts
            electrical_cases += 1
            if cuts >= width:
                defect = [bulk - sum(row) for row in gram]
                assert defect == [defect_formula(index, width) + defect_formula(cuts - 1 - index, width)
                                  for index in range(cuts)]
                correction = sum(coef * value for coef, value in zip(defect, solve(gram, defect)))
                assert voltage[0] == F(cuts, bulk) + (sum(defect) + correction) / bulk**2
                defect_cases += 1
    moment_cases = 0
    for width in range(2, 6):
        for power in range(5):
            threshold = (power + 2) * (width - 1) + 1
            expected = scaled_moment(threshold, width, power)
            for extra in (1, 4):
                assert scaled_moment(threshold + extra, width, power) == expected
                moment_cases += 1
    print(f"{electrical_cases} exact cut/Laplacian equalities (1 <= k <= 5, 2 <= n <= 25).")
    print(f"{defect_cases} exact defect formulas and resistance expansions (n - 1 >= k).")
    print(f"{moment_cases} exact moment comparisons (2 <= k <= 5, 0 <= j <= 4; N0+1 and N0+4 vs. N0).")
    weighted_cases = 0
    weighted_defects = 0
    weighted_moments = 0
    polynomial_bounds = 0
    for weights in ([F(2, 3)], [2, 5], [F(1, 3), 0, F(7, 4)], [3, 1, 0, 2], [F(3, 2), 2, 1, 0, F(1, 5)]):
        width = len(weights)
        bulk = sum(weight * length**2 for length, weight in enumerate(weights, 1))
        for size in range(2, 19):
            cuts = size - 1
            gram = cut_gram(cuts, width, weights)
            drop = solve(gram, [1] * cuts)
            voltage = solve(vertex_laplacian(size, width, weights), [1] + [0] * (cuts - 1))
            assert sum(drop) == voltage[0]
            weighted_cases += 1
            if cuts >= width:
                defect = [bulk - sum(row) for row in gram]
                assert defect == [defect_formula(index, width, weights) + defect_formula(cuts - 1 - index, width, weights)
                                  for index in range(cuts)]
                correction = sum(coef * value for coef, value in zip(defect, solve(gram, defect)))
                assert voltage[0] == F(cuts, bulk) + (sum(defect) + correction) / bulk**2
                weighted_defects += 1
        if width >= 2:
            for power in range(5):
                threshold = (power + 2) * (width - 1) + 1
                expected = scaled_moment(threshold, width, power, weights)
                for extra in (1, 4):
                    assert scaled_moment(threshold + extra, width, power, weights) == expected
                    weighted_moments += 1
            a = F(weights[0])
            bulk = F(bulk)
            for degree in range(1, 5):
                threshold = (degree + 1) * (width - 1) + 1
                corrections = []
                for cuts in (threshold, threshold + 4):
                    gram = cut_gram(cuts, width, weights)
                    defect = [bulk - sum(row) for row in gram]
                    norm = sum(value**2 for value in defect)
                    correction = sum(value * component for value, component in zip(defect, solve(gram, defect)))
                    assert norm / bulk <= correction <= norm / a
                    corrections.append(correction)
                z = (bulk + a) / (bulk - a)
                previous, current = F(1), z
                for _ in range(1, degree):
                    previous, current = current, 2 * z * current - previous
                assert abs(corrections[0] - corrections[1]) <= 2 * norm / a * min((1 - a / bulk)**degree, 1 / current)
                polynomial_bounds += 1
    print(f"{weighted_cases} weighted cut/Laplacian equalities (5 conductance vectors, 2 <= n <= 18).")
    print(f"{weighted_defects} weighted defect formulas and resistance expansions (n - 1 >= k).")
    print(f"{weighted_moments} weighted moment comparisons (0 <= j <= 4; N0+1 and N0+4 vs. N0).")
    print(f"{polynomial_bounds} exact two-size inverse-polynomial error comparisons (1 <= m <= 4).")


if __name__ == '__main__':
    main()
