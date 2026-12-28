import re

import pytest
from playwright.sync_api import expect

# Marks every test in this file as regression (P2 and P3) and not_us:
# the Markets page differs for US visitors
pytestmark = [pytest.mark.regression, pytest.mark.not_us]


# State transition: menu closed -> hover "Trade" -> menu open -> mouse away -> menu closed
def test_trade_menu_opens_and_closes_on_hover(markets_page):
    # Before: the menu is not open, so its "Spot" link does not exist yet
    expect(markets_page.sidebar.menu_spot_link).to_have_count(0)

    # Action: open the menu by hovering "Trade"
    markets_page.sidebar.hover_trade()

    # Check: the menu is open and shows its links
    expect(markets_page.sidebar.menu_spot_link).to_be_visible()
    expect(markets_page.sidebar.menu_perps_link).to_be_visible()

    # Action: move the mouse away from the menu, onto the Movers block (lower on the page).
    # Not the overview heading: the open menu covers it, so Playwright can't hover it
    markets_page.losers_radio.hover()

    # Check: the menu is closed again
    expect(markets_page.sidebar.menu_spot_link).to_be_hidden()


# Use case testing: a user opens the spot market from the "Trade" hover menu
def test_trade_menu_spot_opens_spot_market(markets_page):
    # Action: open the menu, then click its "Spot" link
    markets_page.sidebar.hover_trade()
    markets_page.sidebar.menu_spot_link.click()

    # Check: the spot market page opened
    expect(markets_page.page).to_have_url(re.compile(r"/trade/SOL_USD$"))
