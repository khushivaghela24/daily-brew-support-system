"""Run with python -m scripts.init_database from the project root."""
import argparse
import csv
import sqlite3
from pathlib import Path

from services.database import DATA, initialize


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=DATA)
    try:
        print("Demo database ready:", initialize(parser.parse_args().directory))
    except (OSError, ValueError, sqlite3.Error, csv.Error) as error:
        parser.error(str(error))
