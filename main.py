"""Voting ballot application built with PyQt6."""

import sys
from pathlib import Path

from PyQt6 import QtWidgets

from gui import Ui_MainWindow
from vote_storage import VoteStorage

VOTES_FILE: Path = Path(__file__).parent / "votes.csv"
ID_HINT: str = "ID MUST be 8 digits!"


def validate_voter_id(text: str) -> str:
    """Check that the voter ID is exactly 8 digits."""
    voter_id: str = text.strip()
    if not (voter_id.isdigit() and len(voter_id) == 8):
        raise ValueError(ID_HINT)
    return voter_id


class BallotWindow(QtWidgets.QMainWindow):
    """Window where a voter enters an ID, picks a candidate and votes."""

    def __init__(self, storage: VoteStorage) -> None:
        """Set up the window."""
        super().__init__()
        self._storage: VoteStorage = storage
        self._ui: Ui_MainWindow = Ui_MainWindow()
        self._ui.setupUi(self)

        self._ui.validateButton.clicked.connect(self._on_confirm_clicked)
        self._show_totals()

    def _selected_candidate(self) -> str | None:
        """Return the chosen candidate's name, or None if nothing is selected."""
        if self._ui.johnButton.isChecked():
            return "John"
        if self._ui.janeButton.isChecked():
            return "Jane"
        return None

    def _show_totals(self) -> None:
        """Show the current vote totals in the status bar."""
        totals = self._storage.get_totals()
        summary: str = ", ".join(f"{name}: {count}" for name, count in totals.items())
        self._ui.statusbar.showMessage(f"{summary}, Total: {sum(totals.values())}")

    def _on_confirm_clicked(self) -> None:
        """Validate the input, save the vote and show the result."""
        self._ui.idEightLabel.setText(ID_HINT)
        self._ui.youVotedFor_Label.setText("")
        try:
            voter_id: str = validate_voter_id(self._ui.idnumber.text())
            candidate: str | None = self._selected_candidate()
            if candidate is None:
                raise ValueError("Please select a candidate.")
            if self._storage.has_voted(voter_id):
                raise ValueError("This ID has already voted!")
            self._storage.add_vote(voter_id, candidate)
        except ValueError as error:
            self._ui.idEightLabel.setText(str(error))
        else:
            self._ui.youVotedFor_Label.setText(f"You voted for {candidate}")
            self._ui.idnumber.clear()
            self._show_totals()


def main() -> None:
    """Start the application."""
    app = QtWidgets.QApplication(sys.argv)
    storage = VoteStorage(VOTES_FILE)
    window = BallotWindow(storage)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
