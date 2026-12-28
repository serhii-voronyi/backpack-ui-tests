from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.components.app_sidebar import AppSidebar


class MarketsPage(BasePage):
    """The Markets page /markets: the "Market Overview" block, the Movers (Gainers / Losers) radio buttons
    and the app sidebar."""

    # The address of the page, added to base_url from pytest.ini
    PATH = "/markets"

    # Describes how to find the page's elements (nothing is searched yet)
    def __init__(self, page: Page):
        super().__init__(page)

        # The left menu: Home, Trade (with its hover menu), Lend, Tools, ...
        self.sidebar = AppSidebar(page)

        # The heading of the overview block. The page's main <h1> is not used:
        # its text ("...US Stock Markets") may differ by region.
        self.overview_heading = page.get_by_role("heading", name="Market Overview", exact=True)

        # Gainers and Losers are radio buttons inside the "Movers" radiogroup.
        # Searched only inside that group: other blocks on the page have radios too
        movers = page.get_by_role("radiogroup", name="Movers", exact=True)
        self.gainers_radio = movers.get_by_role("radio", name="Gainers", exact=True)
        self.losers_radio = movers.get_by_role("radio", name="Losers", exact=True)

    # Shows the markets that fell the most
    def open_losers(self):
        self.losers_radio.click()

    # Shows the markets that rose the most
    def open_gainers(self):
        self.gainers_radio.click()
