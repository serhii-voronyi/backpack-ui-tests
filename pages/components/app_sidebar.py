from playwright.sync_api import Page


class AppSidebar:
    """The left sidebar of the app pages: Home, Trade (Spot, Perps), Lend, Tools, Collapse,
    and the hover menu that opens under Trade."""

    # Describes how to find the sidebar's elements (nothing is searched yet)
    def __init__(self, page: Page):
        # The sidebar is a <nav> without a name; it is the one with the "Home" link
        self.root = page.get_by_role("navigation").filter(has=page.get_by_role("link", name="Home", exact=True))

        # "Spot" under "Trade": opens the spot market (the market can change)
        self.spot_link = self.root.get_by_role("link", name="Spot", exact=True)

        # "Trade" in the sidebar: hovering it opens a menu with Spot, Perps and Stocks
        self.trade_link = self.root.get_by_role("link", name="Trade", exact=True)

        # The collapsed sidebar keeps its own Spot/Perps links in the HTML but switched off (inert).
        # The hover menu's links are the ones NOT inside an inert area
        not_inert = page.locator(":not([inert] *)")
        self.menu_spot_link = self.root.get_by_role("link", name="Spot", exact=True).and_(not_inert)
        self.menu_perps_link = self.root.get_by_role("link", name="Perps", exact=True).and_(not_inert)

        # One button at the bottom; its name tells the state of the sidebar
        self.collapse_button = self.root.get_by_role("button", name="Collapse sidebar", exact=True)
        self.expand_button = self.root.get_by_role("button", name="Expand sidebar", exact=True)

    # Opens the spot market from the sidebar
    def open_spot(self):
        self.spot_link.click()

    # Moves the mouse over "Trade" to open its menu
    def hover_trade(self):
        self.trade_link.hover()

    # Makes the sidebar narrow: icons only
    def collapse(self):
        self.collapse_button.click()

    # Makes the sidebar wide again: icons with labels
    def expand(self):
        self.expand_button.click()
