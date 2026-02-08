from app.models.role import RoleType
from app.models.user import User


def test_user_role_check(db_session):
    admin = db_session.query(User).filter(User.email == "admin@example.com").first()
    assert admin is not None
    assert admin.has_role(RoleType.ADMIN)
