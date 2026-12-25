# in pyproject.toml, we declared a module-name 

from collections.abc import Generator

def main() -> None:
    print("Hello from pico-ble-scanner!")

def orders() -> Generator[str]:
    print("Brewing a latte...")
    yield "latte"

    print("Brewing a mocha...")
    yield "mocha"

line: Generator[str] = orders()
first: str = next(line)
second: str = next(line)

# If there are no more yields, it raises StopIteration