class Member:
    def __init__(self, member_id, name, phone):
        self.member_id = member_id
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"[{self.member_id}] {self.name} (Phone: {self.phone})"
