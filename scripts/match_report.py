"""USAGE:
uv run python scripts/match_report.py [/path/to/housing_rates.csv]

Takes a housing rates CSV and prints which building names matched the seed file, which didn't match
it, and fuzzy suggestions
"""

from csv import DictReader
from pathlib import Path
from sys import argv, exit

from boilercrib_scraper.housing_rates import Fieldnames
from boilercrib_scraper.matching import Matcher

INDENT = " " * 4


def main() -> None:
    matcher = Matcher()
    if len(argv) == 1:
        # Fetch online instead?
        csv_path = (
            Path(__file__).parent.parent
            / "tests"
            / "fixtures"
            / "housing_rates"
            / "room-rates2728.csv"
        )
    elif len(argv) == 2:
        csv_path = Path(argv[1])
    else:
        exit("Incorrect number of arguments\n" + str(__doc__))

    csv_file = csv_path.read_text().splitlines()
    building_names = get_building_names_from_csv(csv_file)
    match_report = matcher.report(building_names)

    print("Matched:")
    for matched in match_report.matched:
        print(INDENT, end="")
        print(matched)
    print("Unmatched:")
    for unmatched in match_report.unmatched:
        print(INDENT, end="")
        print(unmatched)
    print("Suggestions:")
    for suggestion in match_report.suggestions:
        print(INDENT, end="")
        print(suggestion)


def get_building_names_from_csv(
    csvfile: list[str], location: str = "West Lafayette"
) -> list[str]:
    res = []
    reader = DictReader(csvfile)
    for row_dict in reader:
        if row_dict[Fieldnames.LOCATION] == location:
            res.append(row_dict[Fieldnames.BUILDING])

    return res


if __name__ == "__main__":
    main()
