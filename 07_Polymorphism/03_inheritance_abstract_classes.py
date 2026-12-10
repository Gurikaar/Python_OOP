from abc import ABC, abstractmethod

class BrowserManager(ABC):

    def __init__(self, browser, headless):
        self.browser = browser
        self.headless = headless

    def browser_config(self):
        print(f"Browser: {self.browser}")
        print(f"Headless: {self.headless}")

    @abstractmethod
    def start_browser(self):
        pass

    @abstractmethod
    def create_context(self):
        pass

    def close(self):
        print(f"Closing browser {self.browser}")


class ChromiumBrowser(BrowserManager):

    def __init__(self,browser, headless):
        super().__init__(browser,headless)

    def start_browser(self):
        print(f"Starting browser {self.browser}")

    def create_context(self):
        print(f"Creating context for {self.browser}")   

        
class FirefoxBrowser(BrowserManager):

    def __init__(self,browser, headless):
        super().__init__(browser,headless)

    def start_browser(self):
        print(f"Starting browser {self.browser}")

    def create_context(self):
        print(f"Creating context for {self.browser}") 
   

class WebKitBrowser(BrowserManager):

    def __init__(self,browser, headless):
        super().__init__(browser,headless)

    def start_browser(self):
        print(f"Starting browser {self.browser}")

    def create_context(self):
        print(f"Creating context for {self.browser}")  


chrome = ChromiumBrowser("Chromium", True)
firefox = FirefoxBrowser("Firefox", False)
webKit = WebKitBrowser("WebKit", True)



chrome.browser_config()
chrome.start_browser()
chrome.create_context()
chrome.close()

firefox.browser_config()
firefox.start_browser()
firefox.create_context()
firefox.close()

webKit.browser_config()
webKit.start_browser()
webKit.create_context()
webKit.close()