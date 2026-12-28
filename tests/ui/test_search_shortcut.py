import pytest
from playwright.sync_api import expect

# Marks every test in this file as regression (P2 and P3) and not_us: the Markets page
# and the search button's name ("...stocks...") differ for US visitors
pytestmark = [pytest.mark.regression, pytest.mark.not_us]


# Use case testing: a user presses "/" (the hint on the search button) and can type a query at once
def test_slash_key_opens_search(markets_page):
    # Before: the top bar has loaded (it appears later than the page) and the dialog does not exist
    expect(markets_page.top_bar.search_button).to_be_visible()
    expect(markets_page.search.root).to_have_count(0)

    markets_page.page.keyboard.press("/")

    # After: the dialog is open and the cursor is in its search field
    expect(markets_page.search.root).to_be_visible()
    expect(markets_page.search.search_input).to_be_focused()
