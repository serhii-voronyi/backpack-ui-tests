import re

import pytest
from playwright.sync_api import expect

# Marks every test in this file as regression (P2 and P3) and not_us:
# the weekly CI run from US servers (Dec 2026) showed the Markets page differs for US visitors
pytestmark = [pytest.mark.regression, pytest.mark.not_us]

# Only the radio state (checked) is checked, never the list rows: they hold live
# prices and can mix stocks and crypto depending on the region.
# The default (Gainers or Losers) changes day to day, so the tests set the state themselves


# Basic check that the page opens (no test design technique: one address, nothing to vary).
# Checks the address and the "Market Overview" heading.
def test_markets_page_opens(markets_page):
    expect(markets_page.page).to_have_url(re.compile(r"/markets$"))
    expect(markets_page.overview_heading).to_be_visible()


# State transition: any default -> click "Losers" -> Losers checked, Gainers not
def test_losers_radio_becomes_selected(markets_page):
    # ← removed the "Before" block: the default is not fixed anymore
    markets_page.open_losers()

    # After: "Losers" is checked, "Gainers" is not
    expect(markets_page.losers_radio).to_be_checked()
    expect(markets_page.gainers_radio).not_to_be_checked()


# State transition: Losers (set by the test) -> click "Gainers" -> Gainers checked, Losers not
def test_gainers_radio_becomes_selected(markets_page):
    # Before: switch to Losers ourselves, so the start state is known
    markets_page.open_losers()
    expect(markets_page.losers_radio).to_be_checked()

    markets_page.open_gainers()

    # After: "Gainers" is checked, "Losers" is not
    expect(markets_page.gainers_radio).to_be_checked()
    expect(markets_page.losers_radio).not_to_be_checked()
