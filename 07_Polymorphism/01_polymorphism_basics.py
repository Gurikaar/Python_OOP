class ChromiumBrowser:

    def __init__(self,browser):
        self.browser = browser
        
    def launch(self):
        print(f"Launching {self.browser}")

    def close(self):
        print(f"closing {self.browser}")

class FirefoxBrowser:

    def __init__(self,browser):
        self.browser = browser

    def launch(self):
        print(f"Launching {self.browser}")

    def close(self):
        print(f"closing {self.browser}")

class WebKitBrowser:

    def __init__(self,browser):
        self.browser = browser

    def launch(self):
        print(f"Launching {self.browser}")

    def close(self):
        print(f"closing {self.browser}")

#duck-typing
def execute_test(browser):
    browser.launch()
    browser.close()


type1 = ChromiumBrowser("Chromium")
type2 = FirefoxBrowser("Firefox")
type3 = WebKitBrowser("WebKit")

execute_test(type1)
execute_test(type2)
execute_test(type3)



        

