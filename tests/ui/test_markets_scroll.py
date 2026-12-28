import pytest
from playwright.sync_api import expect

# Marks every test in this file as regression (P2 and P3) and not_us:
# the Markets page differs for US visitors
pytestmark = [pytest.mark.regression, pytest.mark.not_us]

# to_be_visible() is true for elements below the screen too, so on its own it can't prove scrolling.
# to_be_in_viewport() checks that the element is really on screen


# No test design technique fits: one action, nothing to vary.
# Checks that Playwright's own scrolling brings the "Macro Calendar" block on screen
def test_scroll_to_macro_calendar(markets_page):
    # Before: the block has loaded, but it is below the screen
    expect(markets_page.macro_calendar_title).to_be_visible()
    expect(markets_page.macro_calendar_title).not_to_be_in_viewport()

    markets_page.scroll_to_macro_calendar()

    # After: the block's title is on screen
    expect(markets_page.macro_calendar_title).to_be_in_viewport()


# No test design technique fits: one action, nothing to vary.
# Checks the same with the mouse wheel: the right column must react to a real user's scrolling
def test_mouse_wheel_scrolls_to_macro_calendar(markets_page):
    # Before: the block has loaded, but it is below the screen
    expect(markets_page.macro_calendar_title).to_be_visible()
    expect(markets_page.macro_calendar_title).not_to_be_in_viewport()

    # 600 px: the title is about 220-400 px below the screen, and the column is about 650 px high
    markets_page.scroll_right_column(600)

    # After: the block's title is on screen
    expect(markets_page.macro_calendar_title).to_be_in_viewport()
