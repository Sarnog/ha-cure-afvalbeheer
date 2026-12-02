"""The Eindhoven page as Cure rewrote it on 1 December 2026.

Two changes at once broke the sensors that day:

- The new hours became the plain "Openingstijden" list, ending in "Zon &
  Feestdagen: Gesloten". The announcement next to it says "zo gesloten",
  and the check comparing the two did not see that one line covers both,
  so the repair notification listed the same complaint three times.
- "Afwijkende openingstijden" moved out of the closing days into a
  heading of its own with one dated line per day, which nothing read: 17
  December would have shown 17:00 instead of 15:00.

The fixture is the heropening page rebuilt with the live text of
2026-12-02, as far as the site could be read from here.
"""

from datetime import date

import pytest

from custom_components.cure_afvalbeheer.parsing.page import CureParser
from custom_components.cure_afvalbeheer.schedule import resolve_day
from tests.hulp import read_fixture

_FIXTURE = "milieustraat_eindhoven_december.html"

_TODAY = date(2026, 12, 2)

_ADDRESSES = (
    "<div><h2>Adres Milieustraten Eindhoven</h2>"
    "<h3>Milieustraat Acht</h3><p>Achtseweg Noord 41</p></div>"
)


def _page(*blocks: str) -> str:
    """Return a minimal page with one address and the given blocks."""

    return (
        "<html><body><main><h1>Milieustraat Eindhoven</h1>"
        f"{_ADDRESSES}{''.join(blocks)}</main></body></html>"
    )


_HOURS = (
    "<div><h2>Openingstijden</h2>"
    "<p>Maandag: 10:00 tot 17:00</p><p>Dinsdag: 10:00 tot 17:00</p>"
    "<p>Woensdag: 10:00 tot 17:00</p><p>Donderdag: 10:00 tot 17:00</p>"
    "<p>Vrijdag: 10:00 tot 17:00</p><p>Zaterdag: 09:00 tot 17:00</p>"
    "<p>Zon &amp; Feestdagen: Gesloten</p></div>"
)


def test_the_december_page_raises_no_warnings():
    assert CureParser(read_fixture(_FIXTURE)).parse(_TODAY).warnings == []


@pytest.mark.parametrize(
    ("day", "closes"),
    [
        (date(2026, 12, 17), "15:00"),
        (date(2026, 12, 24), "16:00"),
        (date(2026, 12, 31), "16:00"),
        (date(2026, 12, 10), "17:00"),
    ],
)
def test_adjusted_hours_under_their_own_heading_are_read(day, closes):
    data = CureParser(read_fixture(_FIXTURE)).parse(_TODAY)

    for location in data.locations:
        resolved = resolve_day(location, day, data.notices)

        assert (resolved.opens, resolved.closes) == ("10:00", closes)


def test_sunday_is_closed_on_the_december_page():
    data = CureParser(read_fixture(_FIXTURE)).parse(_TODAY)

    for location in data.locations:
        assert resolve_day(location, date(2026, 12, 6), data.notices).closed


def test_a_sunday_contradiction_is_still_reported():
    """The fallback on the holidays line must not hide a real conflict."""

    hours = _HOURS.replace("Zon &amp; Feestdagen: Gesloten", "Zondag: 10:00 tot 14:00")
    announcement = (
        "<div><h2>Vanaf 01 december 2026 openingstijden: Ma t/m vr "
        "10:00-17:00, za 09:00-17:00, zo gesloten.</h2></div>"
    )

    warnings = CureParser(_page(announcement, hours)).parse(_TODAY).warnings

    assert warnings == [
        "Aankondiging vanaf 01-12-2026 noemt zondag gesloten, maar de "
        "openingstijden zeggen 10:00-14:00"
    ]


def test_the_same_complaint_is_listed_once():
    """Heading summary and every location's own list say the same."""

    hours = _HOURS.replace("<p>Zon &amp; Feestdagen: Gesloten</p>", "")
    announcement = (
        "<div><h2>Vanaf 01 december 2026 openingstijden: Ma t/m vr "
        "10:00-17:00, za 09:00-17:00, zo gesloten.</h2>"
        "<p>Milieustraat Acht</p><p>Zondag gesloten.</p>"
        "<p>Milieustraat Lodewijkstraat</p><p>Zondag gesloten.</p></div>"
    )

    warnings = CureParser(_page(announcement, hours)).parse(_TODAY).warnings

    assert warnings == [
        "Aankondiging vanaf 01-12-2026 noemt zondag gesloten, maar de "
        "openingstijden zeggen niets"
    ]


def test_dated_hours_under_an_unknown_heading_are_reported():
    """Safety net: a new heading for changed hours must not vanish."""

    block = (
        "<div><h2>Tijdelijke openingstijden</h2>"
        "<ul><li><p>Donderdag 17 december geopend tot 15:00.</p></li></ul></div>"
    )

    warnings = CureParser(_page(_HOURS, block)).parse(_TODAY).warnings

    assert warnings == ["Bericht niet verwerkt: Tijdelijke openingstijden"]


def test_a_news_heading_about_changed_hours_is_not_a_closing_day():
    """The news block is site-wide and archived; never read as closing days."""

    news = (
        '<div data-block="newsBlock"><h2>Gewijzigde openingstijden</h2>'
        "<p>Donderdag 17 december gesloten.</p></div>"
    )

    data = CureParser(_page(_HOURS, news)).parse(_TODAY)

    assert [notice for notice in data.notices if notice.dates] == []
