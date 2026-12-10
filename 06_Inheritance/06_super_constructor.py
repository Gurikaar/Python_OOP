class BasePage:

    def __init__(self, browser, url):
        self.browser = browser
        self.url = url 
        print("BasePage initialized")

class LoginPage(BasePage):

    def __init__(self, browser, url, username):
        super().__init__(browser, url)
        self.username = username 
        print("LoginPage initialized")


login = LoginPage("Chrome", "https://example.com", "Rahul")
print(login.browser)
print(login.username)
print(login.url)   

        