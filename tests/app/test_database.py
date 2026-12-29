"""A database made by an earlier version keeps its data and gets the new columns."""
import sqlite3

from app.db import LogDetail, TaxCase, open_database


def test_an_older_database_is_brought_up_to_date(tmp_path):
    path = tmp_path / "old.db"
    open_database(f"sqlite:///{path}")
    with sqlite3.connect(path) as c:
        c.executescript("""drop table log_details; create table log_details (log_id integer primary key, case_id integer, data json not null);
            insert into log_details values (1, 7, '{"pan": "x"}'); alter table cases drop column pan_mark; alter table cases drop column income_year;
            insert into cases (id, label, created_at, edits, confirmed) values (7, 'Old case', '2026-01-01 00:00:00', '[]', '[]');""")
    for _ in range(2):  # the second time there is nothing to do
        with open_database(f"sqlite:///{path}")() as s:
            old = s.get(LogDetail, 1)
            assert (old.data, old.sent) == ({"pan": "x"}, False)
            assert (s.get(TaxCase, 7).label, s.get(TaxCase, 7).pan_mark, s.get(TaxCase, 7).income_year) == ("Old case", None, "2025-26")
            s.commit()
