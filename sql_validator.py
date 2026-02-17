def validate_sql(sql: str):
    sql_lower = sql.lower()

    if not sql_lower.startswith("select"):
        raise Exception("Only SELECT queries allowed")

    forbidden = ["delete", "update", "insert", "drop", "alter"]

    for word in forbidden:
        if word in sql_lower:
            raise Exception("Dangerous SQL detected")
