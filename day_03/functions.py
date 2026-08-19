from operator import itemgetter

users = [
    {"name": "Alice", "age": 30, "active": True},
    {"name": "Bob", "age": 25, "active": False},
    {"name": "Charlie", "age": 35, "active": True},
    {"name": "David", "age": 28, "active": False},
    {"name": "Eve", "age": 22, "active": True},
]

def active_users_list(users: list[dict]) -> list[dict]:
    return [user for user in users if user["active"]]

def average_age_of_active_users(users: list[dict]) -> float:
    active_users = [user for user in users if user["active"]]
    return sum(user["age"] for user in active_users) / len(active_users) if active_users else 0

def group_users_by_activity(users: list[dict]) -> dict[str, list[dict]]:
    return {"active": [user for user in users if user["active"]],
            "inactive": [user for user in users if not user["active"]]}

def sort_users_by_age(users: list[dict], descending: bool = True) -> list[dict]:
    return sorted(users, key=itemgetter("age"), reverse=descending)


print(f"\nActive users: {active_users_list(users)} \n")
print(f"Average age of active users: {average_age_of_active_users(users)} \n")
print(f"User groups: {group_users_by_activity(users)} \n")
print(f"Sorted users by age: {sort_users_by_age(users)} \n")