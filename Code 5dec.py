class Node:
    def __init__(self, url):
        self.url = url
        self.prev = None
        self.next = None


class BrowserHistory:
    def __init__(self, homepage):
        self.current = Node(homepage)

    def visit(self, url):
        new_node = Node(url)
        self.current.next = new_node
        new_node.prev = self.current
        self.current = new_node

    def back(self, steps):
        while steps > 0 and self.current.prev is not None:
            self.current = self.current.prev
            steps -= 1
        return self.current.url

    def forward(self, steps):
        while steps > 0 and self.current.next is not None:
            self.current = self.current.next
            steps -= 1
        return self.current.url

    def show_history(self):
        temp = self.current
        while temp.prev is not None:
            temp = temp.prev
        
        history = []
        while temp is not None:
            if temp == self.current:
                history.append(f"[{temp.url}]")
            else:
                history.append(temp.url)
            temp = temp.next
        print(" <-> ".join(history))


if __name__ == "__main__":
    browser = BrowserHistory("google.com")
    browser.visit("github.com")
    browser.visit("stackoverflow.com")
    browser.visit("youtube.com")

    print("Initial history:")
    browser.show_history()

    print("\nBack 1 step:", browser.back(1))
    print("Back 1 step:", browser.back(1))
    browser.show_history()

    print("\nForward 1 step:", browser.forward(1))
    browser.show_history()

    print("\nVisiting linkedin.com (clears forward history):")
    browser.visit("linkedin.com")
    browser.show_history()

    print("\nForward 2 steps:", browser.forward(2))
    print("Back 2 steps:", browser.back(2))
    print("Back 7 steps:", browser.back(7))
