from pathlib import Path
from simulation import Simulation

def _read_input_file_path() -> Path:
    """Reads the input file path from the standard input"""
    return Path(input())

def getting_data(path:Path) -> list[str]:
    """Extracts the given file path's contents and returns a
    list of its lines."""
    if path.exists():
        with open(path, 'r', encoding='UTF-8') as file:
            return file.readlines()
    else:
        print('FILE NOT FOUND')
        return []

def main() -> None:
    """Runs the simulation program in its entirety"""
    s = Simulation()
    s.set_data(getting_data(_read_input_file_path()))
    s.pass_time()

#I do not want to mess with Python's built-ins to test this line.
if __name__ == '__main__':
    main()