class QueryBuilder:
    def __init__(self):
        self.query = {"select": "*", "where": []}

    def select(self, fields: list[str]):
        self.query["select"] = ", ".join(fields)
        return self

    def where(self, condition: str):
        self.query["where"].append(condition)
        return self

    def build(self) -> str:
        where_clause = " AND ".join(self.query["where"])
        if where_clause:
            return f"SELECT {self.query['select']} WHERE {where_clause}"
        return f"SELECT {self.query['select']}"

# Chaining methods
sql = QueryBuilder().select(["id", "name"]).where("status = 'active'").build()