from playwright.sync_api import Page


class OrderForm:
    """The order form panel on the trade page (right side)."""

    # Describes how to find the order form's elements (nothing is searched yet)
    def __init__(self, page: Page):
        # What a guest (not logged in) sees instead of an order button
        self.sign_up_link = page.get_by_role("link", name="Sign up to trade")
        self.log_in_link = page.get_by_role("link", name="Log in to trade")

        # Buy and Sell are radio buttons inside the "Order side" radiogroup
        self.side_group = page.get_by_role("radiogroup", name="Order side", exact=True)
        self.buy_radio = self.side_group.get_by_role("radio", name="Buy", exact=True)
        self.sell_radio = self.side_group.get_by_role("radio", name="Sell", exact=True)

        # The order type tabs. Their tablist has no name, so we describe it by its "Limit" tab.
        # exact=True: skip the "Market Info" tab of the chart panel
        self.limit_tab = page.get_by_role("tab", name="Limit", exact=True)
        self.type_tabs = page.get_by_role("tablist").filter(has=self.limit_tab)
        self.market_tab = self.type_tabs.get_by_role("tab", name="Market", exact=True)

        # Fields, found by their labels. A "Market" order has no Price field.
        # The site fills Price with the live price after loading
        self.price_input = page.get_by_label("Price", exact=True)
        self.quantity_input = page.get_by_label("Quantity", exact=True)

    # Chooses the order side: "Buy" or "Sell" (only switches the form, sends nothing)
    def select_side(self, name: str):
        self.side_group.get_by_role("radio", name=name, exact=True).click()

    # Chooses the order type: "Limit" or "Market" (only switches the form, sends nothing)
    def select_order_type(self, name: str):
        self.type_tabs.get_by_role("tab", name=name, exact=True).click()
