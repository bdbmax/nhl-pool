import pytest

from nhlpool.fetch import dailyfaceoff


@pytest.mark.parametrize("team_list, team, extra", [
    ("sortedTeams", {"slug": "edmonton-oilers", "shortName": "EDM"}, {}),
    ("nhlTeams", {"slug": "edmonton-oilers", "name": "Edmonton Oilers"}, {"teamAbbreviation": "EDM"}),
])
def test_lineups_use_the_team_abbreviation_in_each_page_format(monkeypatch, team_list, team, extra):
    page = {
        team_list: [team],
        "combinations": {
            **extra,
            "players": [
                {"name": "Connor McDavid", "groupIdentifier": "f1", "positionIdentifier": "c"},
            ],
        },
    }
    monkeypatch.setattr(dailyfaceoff, "_page", lambda slug, refresh: page)

    assert dailyfaceoff.lines()[["team", "name", "df_line"]].to_dict("records") == [
        {"team": "EDM", "name": "Connor McDavid", "df_line": "f1"},
    ]
