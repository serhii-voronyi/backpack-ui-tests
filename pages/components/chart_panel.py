from playwright.sync_api import Page


class ChartPanel:
    """The chart panel on the trade page: the Chart / Depth / Market Info tabs above the price chart."""

    # Describes how to find the panel's tabs (nothing is searched yet)
    def __init__(self, page: Page):
        # The tab list has no name, so we describe it by what it contains: the "Depth" tab.
        # Other tab lists on the page (order book, order type) don't have it
        self.root = page.get_by_role("tablist").filter(has=page.get_by_role("tab", name="Depth", exact=True))

        self.chart_tab = self.tab("Chart")
        self.depth_tab = self.tab("Depth")
        self.market_info_tab = self.tab("Market Info")

        # Every tab of this panel that is selected now; there must always be exactly one
        self.selected_tabs = self.root.get_by_role("tab", selected=True)

    # Returns one tab of the panel by its name
    def tab(self, name: str):
        return self.root.get_by_role("tab", name=name, exact=True)

    # Switches the panel to another tab
    def select_tab(self, name: str):
        self.tab(name).click()
