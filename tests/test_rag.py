
from main import ask_question


def test_sick_leave():
    answer, sources = ask_question(
        "How many days of sick leave are employees entitled to?"
    )
    assert "12" in answer


def test_annual_leave():
    answer, sources = ask_question(
        "How many days of annual leave are provided?"
    )
    assert "24" in answer


def test_password_policy():
    answer, sources = ask_question(
        "How often must employees change passwords?"
    )
    assert "90" in answer


def test_maternity_leave():
    answer, sources = ask_question(
        "How long is maternity leave?"
    )
    assert "26" in answer


def test_missing_information():
    answer, sources = ask_question(
        "Does the company provide health insurance?"
    )
    assert not sources
