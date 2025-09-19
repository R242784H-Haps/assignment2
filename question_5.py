from abc import ABC, abstractmethod

# Abstract Base Class
class FileHandler(ABC):
    @abstractmethod
    def read(self):
        """Read data from a file"""
        pass

    @abstractmethod
    def write(self, data):
        """Write data to a file"""
        pass


# Concrete class for text files
class TextFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        with open(self.filename, "r", encoding="utf-8") as f:
            return f.read()

    def write(self, data):
        with open(self.filename, "w", encoding="utf-8") as f:
            f.write(data)


# Concrete class for binary files
class BinaryFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        with open(self.filename, "rb") as f:
            return f.read()

    def write(self, data):
        with open(self.filename, "wb") as f:
            f.write(data)


# Example usage
if __name__ == "__main__":
    # Text file example
    text_handler = TextFileHandler("example.txt")
    text_handler.write("Hello, world!")
    print("Text file content:", text_handler.read())

    # Binary file example
    binary_handler = BinaryFileHandler("example.bin")
    binary_handler.write(b"Hello in bytes")
    print("Binary file content:", binary_handler.read())
