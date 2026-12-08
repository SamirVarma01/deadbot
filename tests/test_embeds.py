from deadbot.bot.embeds import teammates_embed
from deadbot.services.teammates import TeammateEntry, TeammatesReport


def report(mates: int) -> TeammatesReport:
    entry = TeammateEntry(
        account_id=2,
        name="alpha²",
        discord_id=None,
        games=7,
        wins=6,
        expected_wr=0.414,
        synergy=0.115,
        steam_friends=True,
        last_played=None,
        best_pairing=None,
    )
    return TeammatesReport(
        account_id=1,
        persona_name="OhYa_Buddy",
        baseline_wr=41 / 89,
        total_mates=mates,
        min_games=3,
        entries=[entry],
        linked=[],
    )


def test_teammates_embed_wording():
    text = teammates_embed(report(1), None).description
    assert text.startswith("1 teammate with ≥3 games together · overall WR 46.1%")
    assert (
        "**alpha²**: 7 games · 85.7% WR (+39.6 pts vs your usual) · synergy +11.5% · Steam friends"
    ) in text
    assert "premade" not in text.lower()


def test_teammates_header_plural():
    assert teammates_embed(report(2), None).description.startswith("2 teammates with")
