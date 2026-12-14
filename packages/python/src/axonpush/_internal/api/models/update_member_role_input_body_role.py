from enum import Enum


class UpdateMemberRoleInputBodyRole(str, Enum):
    ADMIN = "admin"
    CLIENT = "client"
    OWNER = "owner"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
