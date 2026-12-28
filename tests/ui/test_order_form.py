import pytest
from playwright.sync_api import expect

# Marks every test in this file as regression (P2): kept out of the CI smoke run
pytestmark = pytest.mark.regression

# The tests only switch and fill the form as a guest. No order is ever sent:
# "Sign up to trade" and "Log in to trade" are never clicked.

# A made-up price: only typed into the form
PRICE = "50.5"


# State transition: Buy -> click "Sell" -> Sell checked, Buy not
def test_sell_becomes_selected(spot_trade_page):
    form = spot_trade_page.order_form

    # Before: "Buy" is the site's default side
    expect(form.buy_radio).to_be_checked()
    expect(form.sell_radio).not_to_be_checked()

    form.select_side("Sell")

    # After: only "Sell" is checked
    expect(form.sell_radio).to_be_checked()
    expect(form.buy_radio).not_to_be_checked()


# State transition: Sell (set by the test) -> click "Buy" -> Buy checked, Sell not
def test_buy_becomes_selected_again(spot_trade_page):
    form = spot_trade_page.order_form

    # Before: switch to Sell ourselves
    form.select_side("Sell")
    expect(form.sell_radio).to_be_checked()

    form.select_side("Buy")

    # After: only "Buy" is checked
    expect(form.buy_radio).to_be_checked()
    expect(form.sell_radio).not_to_be_checked()


# State transition: Limit -> click "Market" -> Market selected, and the Price field is gone
# (a market order takes the current price, so the user can't set one)
def test_market_order_type_has_no_price(spot_trade_page):
    form = spot_trade_page.order_form

    # Before: "Limit" is selected and the form has a Price field
    expect(form.limit_tab).to_have_attribute("aria-selected", "true")
    expect(form.price_input).to_be_visible()

    form.select_order_type("Market")

    # After: "Market" is selected and the Price field is not on the page at all
    expect(form.market_tab).to_have_attribute("aria-selected", "true")
    expect(form.limit_tab).to_have_attribute("aria-selected", "false")
    expect(form.price_input).to_have_count(0)


# Equivalence partitioning, valid class (a number): Price accepts it and can be cleared
def test_price_can_be_filled_and_cleared(spot_trade_page):
    price = spot_trade_page.order_form.price_input

    # Wait until the site has put the live price in, so it can't overwrite our value
    expect(price).not_to_have_value("")

    price.fill(PRICE)
    expect(price).to_have_value(PRICE)

    price.clear()
    expect(price).to_have_value("")


# Use case testing: a user types a price key by key, then moves to Quantity with the Tab key
def test_tab_moves_from_price_to_quantity(spot_trade_page):
    form = spot_trade_page.order_form

    # Wait for the site's live price, then remove it: typing adds to the text in the field
    expect(form.price_input).not_to_have_value("")
    form.price_input.clear()

    form.price_input.press_sequentially(PRICE)

    # Before Tab: the cursor is still in Price
    expect(form.price_input).to_be_focused()

    form.price_input.press("Tab")

    # After Tab: Quantity has the cursor, and Price kept its value
    expect(form.quantity_input).to_be_focused()
    expect(form.price_input).to_have_value(PRICE)


# Equivalence partitioning, invalid class (letters): Price ignores them and stays empty.
# Typed key by key, like a user does, because the site filters each key press
def test_price_ignores_letters(spot_trade_page):
    price = spot_trade_page.order_form.price_input

    # Before: wait for the site's live price, then empty the field
    expect(price).not_to_have_value("")
    price.clear()
    expect(price).to_have_value("")

    price.press_sequentially("abc")

    # After: the letters did not get into the field
    expect(price).to_have_value("")
