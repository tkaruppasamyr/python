import copy

class DatabaseConfig:
    def __init__(self, host, port, credentials):
        self.host = host
        self.port = port
        self.credentials = credentials # complex object

    def clone(self):
        # Deep copy ensures nested objects are also cloned, not referenced
        return copy.deepcopy(self)

base_config = DatabaseConfig("localhost", 5432, {"user": "admin", "pass": "secret"})

# Clone and modify without running complex initialization again
test_config = base_config.clone()
test_config.host = "test-db.internal"