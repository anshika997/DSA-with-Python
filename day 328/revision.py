
class MyQueue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    # Insert element into queue
    def push(self, x: int) -> None:
        self.stack1.append(x)

    # Remove and return front element
    def pop(self) -> int:
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

        return self.stack2.pop()

    # Return front element without removing
    def peek(self) -> int:
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

        return self.stack2[-1]

    # Check whether queue is empty
    def empty(self) -> bool:
        return not self.stack1 and not self.stack2


# Main function for testing
if __name__ == "__main__":
    q = MyQueue()

    q.push(10)
    q.push(20)
    q.push(30)

    print("Front element:", q.peek())
    print("Removed element:", q.pop())
    print("Removed element:", q.pop())

    q.push(40)

    print("Front element:", q.peek())
    print("Removed element:", q.pop())
    print("Removed element:", q.pop())

    print("Is queue empty?", q.empty())
