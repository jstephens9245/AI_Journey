from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int
    active: bool


Alice = User(name="Alice", age=30, active=True)
Bob = User(name="Bob", age=25, active=False)
Charlie = User(name="Charlie", age=35, active=True)
David = User(name="David", age=28, active=False)
Eve = User(name="Eve", age=22, active=True)

users = [Alice, Bob, Charlie, David, Eve]

def active_users_list(users: list[User]) -> list[User]:
    return [user for user in users if user.active]

def average_age_of_active_users(users: list[User]) -> float:
    active_users = [user for user in users if user.active]
    return sum(user.age for user in active_users) / len(active_users) if active_users else 0

def group_users_by_activity(users: list[User]) -> dict[str, list[User]]:
    return {"active": [user for user in users if user.active],
            "inactive": [user for user in users if not user.active]}

def sort_users_by_age(users: list[User], descending: bool = True) -> list[User]:
    return sorted(users, key=lambda user: user.age, reverse=descending)