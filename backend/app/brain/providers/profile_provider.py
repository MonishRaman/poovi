from app.repositories.user_profile_repository import UserProfileRepository


class ProfileProvider:

    @staticmethod
    def load(
        db,
        user,
    ):

        return UserProfileRepository.get_by_user_id(
            db,
            user.id,
        )