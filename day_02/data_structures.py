from operator import itemgetter

users = [
    {"name": "Alice", "age": 30, "active": True},
    {"name": "Bob", "age": 25, "active": False},
    {"name": "Charlie", "age": 35, "active": True},
    {"name": "David", "age": 28, "active": False},
    {"name": "Eve", "age": 22, "active": True},
]

active_users = [user for user in users if user["active"]]
average_age = sum(user["age"] for user in active_users) / len(active_users) if active_users else 0
user_groups = {"active": [user for user in users if user["active"]],
               "inactive": [user for user in users if not user["active"]]}

sorted_users = sorted(users, key=itemgetter("age"), reverse=True)

print(f"Active users: {active_users}")
print(f"Average age of active users: {average_age}")
print(f"User groups: {user_groups}")
print(f"Sorted users by age: {sorted_users}")

