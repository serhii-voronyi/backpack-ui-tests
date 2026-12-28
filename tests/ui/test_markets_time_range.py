import pytest
from playwright.sync_api import expect

# Marks every test in this file as regression (P2 and P3) and not_us:
# the Markets page differs for US visitors
pytestmark = [pytest.mark.regression, pytest.mark.not_us]


# State transition: one time range selected -> click another -> only the new one is checked.
# Every range is the target once. The test selects the start range itself, because
# the site's default may change, and clicking an already checked radio would prove nothing.
@pytest.mark.parametrize(
    "start, target",
    [("1D", "1W"), ("1W", "1M"), ("1M", "YTD"), ("YTD", "1Y"), ("1Y", "1D")],
)
def test_time_range_becomes_selected(markets_page, start, target):
    # Before: the start range is checked, the target is not
    markets_page.select_time_range(start)
    expect(markets_page.time_range(start)).to_be_checked()
    expect(markets_page.time_range(target)).not_to_be_checked()

    markets_page.select_time_range(target)

    # After: the target is checked, the start range is not
    expect(markets_page.time_range(target)).to_be_checked()
    expect(markets_page.time_range(start)).not_to_be_checked()
