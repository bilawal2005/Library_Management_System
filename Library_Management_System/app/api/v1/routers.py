
from fastapi import APIRouter

from .endpoints.authors import router as authors_router
from .endpoints.books import router as books_router
from .endpoints.borrows import router as borrows_router
from .endpoints.logs import router as logs_router
from .endpoints.members import router as members_router
from .endpoints.notifications import router as notifications_router
from .endpoints.reviews import router as reviews_router


router=APIRouter()

router.include_router(authors_router,prefix="/authors",tags=["Authors"])
router.include_router(books_router,prefix="/books",tags=["Books"])
router.include_router(borrows_router,prefix="/borrows",tags=["Borrows"])
router.include_router(logs_router,prefix="/logs",tags=["Activity Logs"])
router.include_router(members_router,prefix="/members",tags=["members"])
router.include_router(notifications_router,prefix="/notifications",tags=["Notifications"])
router.include_router(reviews_router,prefix="/reviews",tags=["Reviews"])



