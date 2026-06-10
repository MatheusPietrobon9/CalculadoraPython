"""Simple calculator operations and command-line interface."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a: float, operator: str, b: float) -> float:
    try:
        operation = OPERATIONS[operator]
    except KeyError as exc:
        raise ValueError(f"Unsupported operator: {operator}") from exc

    return operation(a, b)


def main() -> None:
    print("Calculadora Python")
    first_number = float(input("Digite o primeiro numero: "))
    operator = input("Digite a operacao (+, -, *, /): ").strip()
    second_number = float(input("Digite o segundo numero: "))

    result = calculate(first_number, operator, second_number)
    print(f"Resultado: {result}")


if __name__ == "__main__":
    main()
