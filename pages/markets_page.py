from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.components.app_sidebar import AppSidebar
from pages.components.app_top_bar import AppTopBar
from pages.components.market_search import MarketSearch


class MarketsPage(BasePage):
    """The Markets page /markets: the "Market Overview" block with its time range, the Movers (Gainers / Losers)
    radio buttons, the right column (Upcoming Earnings, Macro Calendar), the app sidebar and the top bar."""

    # The address of the page, added to base_url from pytest.ini
    PATH = "/markets"

    # Describes how to find the page's elements (nothing is searched yet)
    def __init__(self, page: Page):
        super().__init__(page)

        # The left menu: Home, Trade (with its hover menu), Lend, Tools, ...
        self.sidebar = AppSidebar(page)

        self.top_bar = AppTopBar(page)  # search, Log in, Sign up
        self.search = MarketSearch(page)  # the dialog the search button (or the "/" key) opens

        # The heading of the overview block. The page's main <h1> is not used:
        # its text ("...US Stock Markets") may differ by region.
        self.overview_heading = page.get_by_role("heading", name="Market Overview", exact=True)

        # Gainers and Losers are radio buttons inside the "Movers" radiogroup.
        # Searched only inside that group: other blocks on the page have radios too
        movers = page.get_by_role("radiogroup", name="Movers", exact=True)
        self.gainers_radio = movers.get_by_role("radio", name="Gainers", exact=True)
        self.losers_radio = movers.get_by_role("radio", name="Losers", exact=True)

        # The group of radio buttons above the overview chart: 1D, 1W, 1M, YTD, 1Y
        self.time_range_group = page.get_by_role("radiogroup", name="Time range", exact=True)

        # Titles of two blocks in the right column. They are plain paragraphs, not headings.
        # "Upcoming Earnings" is on screen at once, "Macro Calendar" is further down
        self.upcoming_earnings_title = page.get_by_role("main").get_by_text("Upcoming Earnings", exact=True)
        self.macro_calendar_title = page.get_by_role("main").get_by_text("Macro Calendar", exact=True)

    # Returns the radio button of one time range, for example "1W"
    def time_range(self, name: str):
        return self.time_range_group.get_by_role("radio", name=name, exact=True)

    # Changes the time range of the overview chart
    def select_time_range(self, name: str):
        self.time_range(name).click()

    # Scrolls exactly as far as needed to bring the "Macro Calendar" title on screen
    def scroll_to_macro_calendar(self):
        self.macro_calendar_title.scroll_into_view_if_needed()

    # Turns the mouse wheel over the right column, the way a user does.
    # The column scrolls separately from the rest of the page, so the mouse must be over it first
    def scroll_right_column(self, pixels: int):
        self.upcoming_earnings_title.hover()
        self.page.mouse.wheel(0, pixels)

    # Shows the markets that fell the most
    def open_losers(self):
        self.losers_radio.click()

    # Shows the markets that rose the most
    def open_gainers(self):
        self.gainers_radio.click()
