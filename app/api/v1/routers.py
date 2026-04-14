"""API v1 router configuration for the library management system."""

from typing import List

from fastapi import APIRouter

from app.api.v1.endpoints.authors import (
    create_author,
    delete_author,
    get_author,
    list_authors,
    update_author,
)
from app.api.v1.endpoints.books import (
    create_book,
    delete_book,
    get_book,
    list_books,
    search_books,
    update_book,
)
from app.api.v1.endpoints.borrows import (
    borrow_book,
    get_overdue_books,
    list_borrow_records,
    return_book,
)
from app.api.v1.endpoints.category import (
    create_category,
    delete_category,
    list_categories,
)
from app.api.v1.endpoints.logs import (
    get_activity_logs,
    get_book_activity_logs,
    get_member_activity_logs,
)
from app.api.v1.endpoints.members import (
    deactivate_member,
    get_member,
    list_members,
    register_member,
    update_member,
)
from app.api.v1.endpoints.notifications import (
    delete_notification,
    get_member_notifications,
    mark_all_notifications_as_read,
    mark_notification_as_read,
)
from app.api.v1.endpoints.reviews import (
    add_review,
    delete_review,
    get_review_stats,
    get_reviews_for_book,
    update_review,
)
from app.constant import SERVICE_BASE_PATH
from app.schemas.activitylog import ActivityLogResponse
from app.schemas.author import AuthorResponse
from app.schemas.book import BookResponse
from app.schemas.borrow_record import BorrowRecordResponse
from app.schemas.category import CategoryResponse
from app.schemas.member import MemberDetailResponse, MemberResponse
from app.schemas.notification import NotificationResponse
from app.schemas.review import ReviewResponse, ReviewStatsResponse


def get_main_router() -> APIRouter:
    """Create and configure the main API v1 router with all endpoints."""
    router = APIRouter(prefix=SERVICE_BASE_PATH)

    router.add_api_route(
        "/authors",
        create_author,
        methods=["POST"],
        tags=["Authors"],
        response_model=AuthorResponse,
    )
    router.add_api_route(
        "/authors",
        list_authors,
        methods=["GET"],
        tags=["Authors"],
        response_model=List[AuthorResponse],
    )
    router.add_api_route(
        "/authors/{author_id}",
        get_author,
        methods=["GET"],
        tags=["Authors"],
        response_model=AuthorResponse,
    )
    router.add_api_route(
        "/authors/{author_id}",
        update_author,
        methods=["PUT"],
        tags=["Authors"],
        response_model=AuthorResponse,
    )
    router.add_api_route(
        "/authors/{author_id}",
        delete_author,
        methods=["DELETE"],
        tags=["Authors"],
        response_model=dict,
    )

    router.add_api_route(
        "/books/search",
        search_books,
        methods=["GET"],
        tags=["Books"],
        response_model=List[BookResponse],
    )
    router.add_api_route(
        "/books",
        list_books,
        methods=["GET"],
        tags=["Books"],
        response_model=List[BookResponse],
    )
    router.add_api_route(
        "/books/{book_id}",
        get_book,
        methods=["GET"],
        tags=["Books"],
        response_model=BookResponse,
    )
    router.add_api_route(
        "/books",
        create_book,
        methods=["POST"],
        tags=["Books"],
        response_model=BookResponse,
    )
    router.add_api_route(
        "/books/{book_id}",
        update_book,
        methods=["PUT"],
        tags=["Books"],
        response_model=BookResponse,
    )
    router.add_api_route(
        "/books/{book_id}",
        delete_book,
        methods=["DELETE"],
        tags=["Books"],
        response_model=dict,
    )

    router.add_api_route(
        "/borrows",
        list_borrow_records,
        methods=["GET"],
        tags=["Borrow_Records"],
        response_model=List[BorrowRecordResponse],
    )
    router.add_api_route(
        "/borrows",
        borrow_book,
        methods=["POST"],
        tags=["Borrow_Records"],
        response_model=BorrowRecordResponse,
    )
    router.add_api_route(
        "/borrows/overdue",
        get_overdue_books,
        methods=["GET"],
        tags=["Borrow_Records"],
        response_model=List[BorrowRecordResponse],
    )
    router.add_api_route(
        "/borrows/{borrow_id}/return",
        return_book,
        methods=["PUT"],
        tags=["Borrow_Records"],
        response_model=BorrowRecordResponse,
    )

    router.add_api_route(
        "/categories",
        create_category,
        methods=["POST"],
        tags=["Categories"],
        response_model=CategoryResponse,
    )
    router.add_api_route(
        "/categories",
        list_categories,
        methods=["GET"],
        tags=["Categories"],
        response_model=List[CategoryResponse],
    )
    router.add_api_route(
        "/categories/{category_id}",
        delete_category,
        methods=["DELETE"],
        tags=["Categories"],
        response_model=dict,
    )

    router.add_api_route(
        "/logs",
        get_activity_logs,
        methods=["GET"],
        tags=["Activity_Logs"],
        response_model=List[ActivityLogResponse],
    )
    router.add_api_route(
        "/logs/member/{member_id}",
        get_member_activity_logs,
        methods=["GET"],
        tags=["Activity_Logs"],
        response_model=List[ActivityLogResponse],
    )
    router.add_api_route(
        "/logs/book/{book_id}",
        get_book_activity_logs,
        methods=["GET"],
        tags=["Activity_Logs"],
        response_model=List[ActivityLogResponse],
    )

    router.add_api_route(
        "/members",
        list_members,
        methods=["GET"],
        tags=["Members"],
        response_model=List[MemberResponse],
    )
    router.add_api_route(
        "/members/{member_id}",
        get_member,
        methods=["GET"],
        tags=["Members"],
        response_model=MemberDetailResponse,
    )
    router.add_api_route(
        "/members",
        register_member,
        methods=["POST"],
        tags=["Members"],
        response_model=MemberResponse,
    )
    router.add_api_route(
        "/members/{member_id}",
        update_member,
        methods=["PUT"],
        tags=["Members"],
        response_model=MemberResponse,
    )
    router.add_api_route(
        "/members/{member_id}/deactivate",
        deactivate_member,
        methods=["PATCH"],
        tags=["Members"],
        response_model=dict,
    )

    router.add_api_route(
        "/notifications/members/{member_id}",
        get_member_notifications,
        methods=["GET"],
        tags=["Notifications"],
        response_model=List[NotificationResponse],
    )
    router.add_api_route(
        "/notifications/{notification_id}/read",
        mark_notification_as_read,
        methods=["PUT"],
        tags=["Notifications"],
        response_model=NotificationResponse,
    )
    router.add_api_route(
        "/notifications/members/{member_id}/read_all",
        mark_all_notifications_as_read,
        methods=["PUT"],
        tags=["Notifications"],
        response_model=List[NotificationResponse],
    )
    router.add_api_route(
        "/notifications/{notification_id}",
        delete_notification,
        methods=["DELETE"],
        tags=["Notifications"],
        response_model=dict,
    )

    router.add_api_route(
        "/reviews/books/{book_id}",
        get_reviews_for_book,
        methods=["GET"],
        tags=["Reviews"],
        response_model=List[ReviewResponse],
    )
    router.add_api_route(
        "/reviews/books/{book_id}",
        add_review,
        methods=["POST"],
        tags=["Reviews"],
        response_model=ReviewResponse,
    )
    router.add_api_route(
        "/reviews/{review_id}",
        update_review,
        methods=["PUT"],
        tags=["Reviews"],
        response_model=ReviewResponse,
    )
    router.add_api_route(
        "/reviews/{review_id}",
        delete_review,
        methods=["DELETE"],
        tags=["Reviews"],
        response_model=dict,
    )
    router.add_api_route(
        "/reviews/books/{book_id}/stats",
        get_review_stats,
        methods=["GET"],
        tags=["Reviews"],
        response_model=ReviewStatsResponse,
    )

    return router
