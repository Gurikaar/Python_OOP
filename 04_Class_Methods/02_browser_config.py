class BrowserConfig:

    browser = "Chrome"

    @classmethod
    def set_browser(cls, new_browser):
        cls.browser = new_browser

    @classmethod
    def get_browser(cls):
        return cls.browser


print(f"Current browser: {BrowserConfig.get_browser()}")
BrowserConfig.set_browser("Firefox")
print(f"Updated browser: {BrowserConfig.get_browser()}")

