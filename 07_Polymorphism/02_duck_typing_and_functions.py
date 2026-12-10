class ChromiumBrowser:

    def __init__(self,browser):
        self.browser = browser
        
    def launch(self):
        print(f"Launching {self.browser}")

    def close(self):
        print(f"closing {self.browser}")

    def execute(self):
        print(f"Executing UI tests on {self.browser}")

class FirefoxBrowser:

    def __init__(self,browser):
        self.browser = browser

    def launch(self):
        print(f"Launching {self.browser}")

    def close(self):
        print(f"closing {self.browser}")

    def execute(self):
        print(f"Executing Regression tests on {self.browser}")

class WebKitBrowser:

    def __init__(self,browser):
        self.browser = browser

    def launch(self):
        print(f"Launching {self.browser}")

    def close(self):
        print(f"closing {self.browser}")

    def execute(self):
        print(f"Executing Smoke tests on {self.browser}")

def run_automation(browser):
    browser.launch()
    browser.execute()
    browser.close()


type1 = ChromiumBrowser("Chromium")
type2 = FirefoxBrowser("Firefox")
type3 = WebKitBrowser("WebKit")

run_automation(type1)
run_automation(type2)
run_automation(type3)



        

