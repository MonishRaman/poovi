from app.engines.identity.extractor import IdentityExtractor
from app.services.identity.identity_service import IdentityService


class IdentityEngine:

    def __init__(self):
        self.extractor = IdentityExtractor()

    async def process(
        self,
        db,
        user,
        message,
    ):

        analysis = await self.extractor.extract(
            message
        )

        IdentityService.update_identity(
            db=db,
            user=user,
            analysis=analysis,
        )