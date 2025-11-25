from src.models.listArrayStorage import ListArrayStorage

def test_list_array_storage():
    storage = ListArrayStorage()
    storage.createStorage("employees", {"name": str, "age": int, "salary": float})

    storage.add("employees", {"name": "Alice", "age": 30, "salary": 70000})
    storage.add("employees", {"name": "Bob", "age": 25, "salary": 80000})
    storage.add("employees", {"name": "Charlie", "age": 35, "salary": 60000})

    all_employees = list(storage.get("employees"))
    sorted_by_age_asc = list(storage.getSorted("employees", "age", "ASC"))
    sorted_by_salary_desc = list(storage.getSorted("employees", "salary", "DESC"))

    assert len(all_employees) == 3
    assert all_employees[0] == {"name": "Alice", "age": 30, "salary": 70000}
    assert all_employees[1] == {"name": "Bob", "age": 25, "salary": 80000}
    assert all_employees[2] == {"name": "Charlie", "age": 35, "salary": 60000}

    assert sorted_by_age_asc[0] == {"name": "Bob", "age": 25, "salary": 80000}
    assert sorted_by_age_asc[1] == {"name": "Alice", "age": 30, "salary": 70000}
    assert sorted_by_age_asc[2] == {"name": "Charlie", "age": 35, "salary": 60000}

    assert sorted_by_salary_desc[0] == {"name": "Bob", "age": 25, "salary": 80000}
    assert sorted_by_salary_desc[1] == {"name": "Alice", "age": 30, "salary": 70000}
    assert sorted_by_salary_desc[2] == {"name": "Charlie", "age": 35, "salary": 60000}