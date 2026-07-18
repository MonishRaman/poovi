from app.repositories.user_profile_repository import UserProfileRepository


class ProfileService:

    @staticmethod
    def create_profile(db, user, profile):

        existing = UserProfileRepository.get_by_user_id(
            db,
            user.id
        )

        if existing:
            raise ValueError(
                "Profile already exists"
            )

        return UserProfileRepository.create(
            db,
            user.id,
            profile
        )

    @staticmethod
    def get_profile(db, user):

        return UserProfileRepository.get_by_user_id(
            db,
            user.id
        )

    @staticmethod
    def update_profile(
        db,
        user,
        profile_data,
    ):

        profile = UserProfileRepository.get_by_user_id(
            db,
            user.id,
        )

        if profile is None:
            raise ValueError(
                "Profile not found"
            )

        return UserProfileRepository.update(
            db,
            profile,
            profile_data,
        )