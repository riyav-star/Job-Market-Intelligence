"""Run the named queries in database/queries.sql and save each result."""
import re

from database import ROOT, execute_query


def main():
    output = ROOT / "reports" / "query_results"
    output.mkdir(parents=True, exist_ok=True)
    sql = (ROOT / "database" / "queries.sql").read_text()
    for name, query in re.findall(r"-- name: (\w+)\n(.*?;)", sql, flags=re.S):
        result = execute_query(query.rstrip(";"))
        result.to_csv(output / f"{name}.csv", index=False)
        print(f"\n{name}\n{result.to_string(index=False)}")


if __name__ == "__main__":
    main()
