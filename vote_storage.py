"""Saves and counts votes using a CSV file."""
import csv
from pathlib import Path

CANDIDATES: list[str] = ["John", "Jane"]

class VoteStorage:
    """Stores votes in a CSV file with the columns voter_id,candidate."""

    def __init__(self, file_path: Path) -> None:
        """Create the CSV file with a header row if it does not exist."""
        self._file_path: Path = file_path
        if not self._file_path.exists():
            self._append_row(["voter_id", "candidate"])

    def _append_row(self, row: list[str]) -> None:
        """Add one row to the end of the CSV file."""
        with self._file_path.open("a", newline="") as file:
            csv.writer(file).writerow(row)

    def _read_votes(self) -> list[dict[str, str]]:
        """Return every saved vote as a dictionary."""
        with self._file_path.open("r", newline="") as file:
            return list(csv.DictReader(file))

    def has_voted(self, voter_id: str) -> bool:
        """Return True if this voter ID has already voted."""
        return any(vote["voter_id"] == voter_id for vote in self._read_votes())

    def add_vote(self, voter_id: str, candidate: str) -> None:
        """Save a vote for a candidate."""
        self._append_row([voter_id, candidate])

    def get_totals(self) -> dict[str, int]:
        """Return the number of votes each candidate has received."""
        totals: dict[str, int] = {name: 0 for name in CANDIDATES}
        for vote in self._read_votes():
            if vote["candidate"] in totals:
                totals[vote["candidate"]] += 1
        return totals
