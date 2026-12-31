
from pathlib import Path

file_name: str = Path(__file__).name
full_path: Path = Path(__file__).resolve()

def main() -> None:
    print("BLE Device Scanner — {full_path}")