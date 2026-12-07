
import re
from fractions import Fraction


def parse_input(filename):
    equations = []

    with open(filename) as f:
        for line in f:
            line = line.strip()

            # A is at 10,20
            match = re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line)
            if match:
                name, x, y = match.groups()
                equations.append(("absolute", name, int(x), int(y)))
                continue

            # A is +10,-20 from B
            match = re.fullmatch(
                r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line
            )
            if match:
                name, dx, dy, other = match.groups()
                equations.append(("offset", name, other, int(dx), int(dy)))
                continue

            # A is between B and C
            match = re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line)
            if match:
                name, a, b = match.groups()
                equations.append(("midpoint", name, a, b))

    return equations


def build_system(equations, axis):
    rows = []

    for equation in equations:
        kind = equation[0]

        if kind == "absolute":
            _, name, x, y = equation
            value = x if axis == 0 else y

            # name = value
            rows.append(({name: Fraction(1)}, Fraction(value)))

        elif kind == "offset":
            _, name, other, dx, dy = equation
            value = dx if axis == 0 else dy

            # name - other = offset
            rows.append((
                {name: Fraction(1), other: Fraction(-1)},
                Fraction(value)
            ))

        elif kind == "midpoint":
            _, name, a, b = equation

            # 2 * name - a - b = 0
            rows.append((
                {
                    name: Fraction(2),
                    a: Fraction(-1),
                    b: Fraction(-1)
                },
                Fraction(0)
            ))

    return rows


def gaussian_elimination(rows):
    # Collect all variables
    variables = sorted({
        variable
        for coefficients, _ in rows
        for variable in coefficients
    })

    pivot_row = 0
    pivots = {}

    for variable in variables:
        # Find a row with a non-zero coefficient for this variable
        selected = None

        for i in range(pivot_row, len(rows)):
            if rows[i][0].get(variable, 0) != 0:
                selected = i
                break

        if selected is None:
            continue

        # Swap selected row into position
        rows[pivot_row], rows[selected] = rows[selected], rows[pivot_row]

        coefficients, rhs = rows[pivot_row]
        pivot = coefficients[variable]

        # Normalize pivot to 1
        coefficients = {
            k: v / pivot
            for k, v in coefficients.items()
            if v != 0
        }
        rhs /= pivot
        rows[pivot_row] = (coefficients, rhs)

        # Eliminate this variable from every other row
        for i in range(len(rows)):
            if i == pivot_row:
                continue

            other_coefficients, other_rhs = rows[i]
            factor = other_coefficients.get(variable, 0)

            if factor == 0:
                continue

            new_coefficients = other_coefficients.copy()

            for k, v in coefficients.items():
                new_coefficients[k] = (
                    new_coefficients.get(k, 0) - factor * v
                )

                if new_coefficients[k] == 0:
                    del new_coefficients[k]

            new_rhs = other_rhs - factor * rhs
            rows[i] = (new_coefficients, new_rhs)

        pivots[variable] = pivot_row
        pivot_row += 1

        if pivot_row == len(rows):
            break

    return rows, pivots


def get_coordinate(rows, pivots, target):
    if target not in pivots:
        raise ValueError(f"{target} is not uniquely determined")

    coefficients, rhs = rows[pivots[target]]

    # If any other variable remains in this equation,
    # the target depends on an unknown variable.
    if any(variable != target for variable in coefficients):
        raise ValueError(f"{target} depends on an unknown variable")

    return rhs


def solve(filename):
    equations = parse_input(filename)

    answers = []

    for axis in (0, 1):
        rows = build_system(equations, axis)
        rows, pivots = gaussian_elimination(rows)

        answers.append(get_coordinate(rows, pivots, "X"))

    x, y = answers

    print(f"X = {x},{y}")


solve("input.txt")
