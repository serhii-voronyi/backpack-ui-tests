import pytest
from playwright.sync_api import expect

# Marks every test in this file as regression (P2): kept out of the CI smoke run
pytestmark = pytest.mark.regression


# State transition: one chart panel tab selected -> click another -> only the new one is selected.
# Each tab is the target once. The test selects the start tab itself, so no default is assumed.
# The chart itself is not checked: it is a canvas, locators can't see inside it.
@pytest.mark.parametrize(
    "start, target",
    [("Depth", "Chart"), ("Chart", "Depth"), ("Chart", "Market Info")],
)
def test_chart_tab_becomes_selected(spot_trade_page, start, target):
    panel = spot_trade_page.chart_panel

    # Before: the start tab is selected, the target is not
    panel.select_tab(start)
    expect(panel.tab(start)).to_have_attribute("aria-selected", "true")
    expect(panel.tab(target)).to_have_attribute("aria-selected", "false")

    panel.select_tab(target)

    # After: the target is selected, and it is the only selected tab
    expect(panel.tab(target)).to_have_attribute("aria-selected", "true")
    expect(panel.selected_tabs).to_have_count(1)
