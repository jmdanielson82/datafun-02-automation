"""app_danielson.py - Project script.

Author:  Jennifer Danielson
Date: 2026-01

Practice key Python skills:
- docstring comments used at the start of each module and function
- pathlib for cross-platform file paths
- creating and writing files
- type hints (explicit types)
- logging (preferred over print)
- repetition patterns:
  - for year in range(...)
  - for item in list
  - list comprehension
  - while loop
- standard Python entry point pattern (if __name__ == "__main__":)

OBS:
  This is your file to practice and customize.
  Find the TODO comments, and as you complete each task, remove the TODO note.
  TODO: Make all your files start with your name or alias in the filename

TODO: Change the Author line of the docstring above to your name or alias.

TODO: RENAME this file from app_yourname.py to something
      that includes your name or alias, e.g., app_stellar_analytics.py.

TODO: Update the opening line of the docstring above to match the new file name.

TODO: Update the associated `uv run python` command in the README.md file.
"""


# === DECLARE IMPORTS (BRING IN FREE CODE) ===

import logging
from pathlib import Path
import time
from typing import Final

# External (must be listed in pyproject.toml)
from datafun_toolkit.logger import get_logger, log_header

# === CONFIGURE LOGGER ONCE PER MODULE (FILE) ===

LOG: logging.Logger = get_logger("P02", level="DEBUG")

# === DECLARE SOME GLOBAL VARIABLES ===

# Find the current working directory (cwd) using pathlib.
# Use UPPER_SNAKE_CASE for constant names.
# Use `type hints` with Final for constants.

ROOT_DIR: Final[Path] = Path.cwd()

REGIONS: Final[list[str]] = [
    "North America",
    "South America",
    "Europe",
    "Asia",
    "Africa",
    "Oceania",
    "Middle East",
]

# === HERE IS A HELPER FUNCTION THAT WRITES A FILE AND LOGS IT ===


def write_text_file(path: Path, content: str) -> None:
    """Write content to a text file (overwriting if it exists).

    Arguments:
        path: Full path to the file to create/write.
        content: Text content to write.

    Returns:
        None
    """
    path.write_text(content, encoding="utf-8")
    LOG.info(f"WROTE file: {path.name}")


# === DECLARE REPETITION FUNCTION 1: FOR EACH IN NUMERIC RANGE ===


def create_files_from_numeric_range() -> None:
    """Create a yearly report file for each year from 2023 to 2026."""

    # TODO: Create a file for each year in the range 2023 to 2026 inclusive.
    for year in range(2023, 2027):
        report_filename = f"Danielson_{year}.txt"
        with open(report_filename, "w") as report_file:
            report_file.write(
            f"DataFun Automation Project\n"
            f"Author: Danielson\n"
            f"Yearly Progress Report for {year}\n"
        )
        print(f"Created file: {report_filename}")
    # TODO: Change the docstring, variable names, code, and log messages accordingly.
    # TODO: Change the filename format to start with your name or alias.
    # TODO: Customize the content of each created file.


# === DECLARE REPETITION FUNCTION 2: FOR ITEM IN LIST ===


def create_files_from_list() -> None:
    """Create one text file for each math course and label it as final scores."""

    math_courses = ["Algebra 1", "Algebra 2", "Geometry", "Pre Calculus", "Calculus", "Statistics"]

    for course in math_courses:
        course_filename = f"Danielson_{course}.txt"
        with open(course_filename, "w") as course_file:
            course_file.write(
                f"DataFun Automation Project\n"
                f"Math Course Final Score Report: {course}\n"
            )
        print(f"Math Course Final Score Report: {course_filename}")

    # TODO: Create a file for each item in a list (do not use pets).
    # TODO: Change the docstring, variable names, code, and log messages accordingly.
    # TODO: Change the filename format to start with your name or alias.
    # TODO: Customize the content of each created file.



# === DECLARE REPETITION FUNCTION 3: USING LIST COMPREHENSION ===


def create_files_using_list_comprehension() -> None:
    """Generate yearly math course summary files using a list comprehension for data transformation."""

    original_courses = ["Algebra 1", "Algebra 2", "Geometry", "Pre-Calculus", "Calculus", "Statistics"]

    # List comprehension to transform course names into safe filenames
    transformed_courses = [f"Honors_{course}" for course in original_courses]

    for course in transformed_courses:
        report_filename = f"Danielson_{course}.txt"
        with open(report_filename, "w") as report_file:
            report_file.write(
                f"Instructor: Danielson\n"
                f"Course: {course}\n"
            )

        print(f"Created Honors Course report file: {report_filename}")

    # TODO: Create a file for each item in a new list you transformed USING A LIST COMPREHENSION (do not use pets).
    # TODO: Change the docstring, variable names, code, and log messages accordingly.
    # TODO: Change the filename format to start with your name or alias.
    # TODO: Customize the content of each created file.



# === DECLARE REPETITION FUNCTION 4: WHILE LOOP (PERIODIC) ===

import time

def create_files_periodically() -> None:
    """Create a series of tutoring session files with a short delay between each creation."""

    for tutoring_session in range(1, 20):  # 19 files (between 5 and 25)
        filename = f"Danielson_Tutoring_Session_{tutoring_session}.txt"
        path: Path = ROOT_DIR / filename

        content: str = (
            f"Instructor: Danielson\n"
            f"Tutoring Session: {tutoring_session}\n"
            f"Topic: Math Support\n"
            f"Notes: Created with a time delay between files.\n"
        )

        write_text_file(path, content)
        LOG.info(f"Waiting 10 seconds...")
        time.sleep(10)


    # TODO: Create at least 5 files and less than 25 files with a delay between each creation.
    # TODO: Change the filename format to start with your name or alias.
    # TODO: Customize the content of each created file.


# === DEFINE THE MAIN FUNCTION ===


def main() -> None:
    """Entry point for the script.

    Creates files as visible artifacts which will be committed to Git.

    Arguments: None
    Returns:   None
    """
    LOG.info("RUNNING: app_danielson.py")

    log_header(LOG, "Automation: Creating Files with Repetition Patterns")

    LOG.info("START main()")

    # Task 1. Create one file for each number in a range
    create_files_from_numeric_range()

    # Task 2. Create one file for each item in a list
    create_files_from_list()

    # Task 3. Use a list comprehension to make a list from a list - then create a file for each
    create_files_using_list_comprehension()

    # Task 4. Create files periodically
    create_files_periodically()

    # To Delete these text files while working, run this command in terminal:
    # rm *.txt

    LOG.info("END main()")


# === CONDITIONAL EXECUTION GUARD ===

if __name__ == "__main__":
    main()
