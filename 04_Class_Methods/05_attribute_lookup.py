class Browser:
    name = "Chrome"

    @classmethod
    def change_name(cls, new_name):
        cls.name = new_name


b1 = Browser()
b2 = Browser()

b1.name = "Firefox"

Browser.change_name("Edge")

del b1.name

print(b1.name)
print(b2.name)
print(Browser.name)