from app.models.users import User


def get_user_role(user: User) -> str:
    """return the role with the help of back_populate from the user instance

    Args:
        user (User): user instance

    Returns:
        str: role of the user
    """
    return user.user_role[0].role.name

def get_role_permission(user: User) -> str:
    """return the permission with the help of back_populate from the user instance

    Args:
        user (User): user instance

    Returns:
        str: permission of the user
    """
    return user.user_role[0].role.role_permission[0].permission.name