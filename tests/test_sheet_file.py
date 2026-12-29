from datetime import date, datetime, time

import pytest

import script
import settings


@pytest.mark.parametrize(
    "day, file, row, column, week_row, printing_3d_row",
    [
        (date(2027, 1, 4), "2027", 3, "B", 2, 26),
        (date(2027, 1, 10), "2027", 9, "H", 2, 26),
        (date(2027, 1, 11), "2027", 10, "I", 3, 26),
        (date(2028, 1, 2), "2027", 366, "NA", 53, 26),  # last day of the 2027 file
    ],
)
def test_cells_of_the_day(monkeypatch, day, file, row, column, week_row, printing_3d_row):
    monkeypatch.setattr(settings, "google_api_auth", lambda name: name)
    monkeypatch.setattr(settings, "daily_actions_data", settings.daily_actions_data)
    monkeypatch.setattr(script, "sheet", None)
    monkeypatch.setattr(script, "sheet_name", None)
    monkeypatch.setattr(script, "chosen_day", datetime.combine(day, time()))

    script.update_day_metadata()

    assert script.sheet == file
    assert script.daily_data_y == row
    assert script.base_10_to_alphabet(script.day_of_the_year + 2) == column
    assert script.weekly_activities_x == week_row
    assert settings.daily_actions_data["Side Projects"][1]["3D printing"] == printing_3d_row


@pytest.mark.parametrize("day", [date(2027, 1, 3), date(2028, 1, 3)])
def test_day_without_file_stops(day):
    with pytest.raises(SystemExit):
        script.sheet_file(day)
