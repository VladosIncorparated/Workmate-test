from src.models.dictAggregatedStorage import DictAggregatedStorage

def test_dict_aggregated_storage():
    storage = DictAggregatedStorage()
    storage.createStorage("employees", {"name": str, "department": str, "salary": float})

    storage.add("employees", "IT", {"name": "Alice", "department": "IT", "salary": 70000})
    storage.add("employees", "IT", {"name": "Bob", "department": "IT", "salary": 80000})
    storage.add("employees", "HR", {"name": "Charlie", "department": "HR", "salary": 60000})

    it_employees = list(storage.get("employees", "IT"))
    hr_employees = list(storage.get("employees", "HR"))
    all_keys = list(storage.keys("employees"))

    assert len(it_employees) == 2
    assert len(hr_employees) == 1
    assert all_keys == ["IT", "HR"]

    assert it_employees[0] == {"name": "Alice", "department": "IT", "salary": 70000}
    assert it_employees[1] == {"name": "Bob", "department": "IT", "salary": 80000}
    assert hr_employees[0] == {"name": "Charlie", "department": "HR", "salary": 60000}

    storage.delletStorage("employees")
    assert list(storage.get("employees", "IT")) == []
    assert list(storage.get("employees", "HR")) == []