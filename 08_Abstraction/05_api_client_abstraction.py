from abc import ABC,abstractmethod

class APIClient(ABC):

    def __init__(self, base_url):
        self.base_url = base_url

    @abstractmethod
    def send_request(self, endpoint, payload):
        pass

    def get_base_url(self):
        return self.base_url


class RestClient(APIClient):

    def send_request(self, endpoint, payload):
        print(f"REST request sent to {self.base_url}{endpoint}")
        print(f"Payload: {payload}")

class GraphQLClient(APIClient):

    def send_request(self, endpoint, payload):
        print(f"Graph request sent to {self.base_url}{endpoint}")
        print(f"Payload: {payload}")


rest = RestClient("https://api.example.com")
graphql = GraphQLClient("https://graphql.example.com")

rest.send_request("/users", {'username': 'admin'})
graphql.send_request("/graphql", {'query': 'GetUsers'})

print(rest.get_base_url())
print(graphql.get_base_url())

