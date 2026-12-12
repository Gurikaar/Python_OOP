from abc import ABC, abstractmethod

class Browser(ABC):

    def __init__(self, browser_name):
        self.browser_name = browser_name

    @abstractmethod
    def launch(self):
        pass

    @abstractmethod
    def open_url(self, url):
        pass

    @abstractmethod
    def close(self):
        pass

class ChromeBrowser(Browser):

    def __init__(self, browser_name):
        super().__init__(browser_name)

    def launch(self):
        print(f"Launching {self.browser_name}")

    def open_url(self, url):
        print(f"Opening {url} in {self.browser_name}")

    def close(self):
        print(f"Closing {self.browser_name}")

class FirefoxBrowser(Browser):

    def __init__(self, browser_name):
        super().__init__(browser_name )

    def launch(self):
        print(f"Launching {self.browser_name}")

    def open_url(self, url):
        print(f"Opening {url} in {self.browser_name}")

    def close(self):
        print(f"Closing {self.browser_name}")


chrome = ChromeBrowser("Chrome")
chrome.launch()
chrome.open_url("https://example.com")
chrome.close()

firefox = FirefoxBrowser("FireFox")
firefox.launch()
firefox.open_url("https://example.com")
firefox.close()