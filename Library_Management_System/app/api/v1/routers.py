from typing import List

from fastapi import APIRouter

from app.constant import SERVICE_BASE_PATH
from app.schemas.activitylog import ActivityLogResponse
from app.schemas.author import AuthorResponse
from app.schemas.book import BookResponse
from app.schemas.borrow_record import BorrowRecordResponse
from app.schemas.category import CategoryResponse
from app.schemas.member import MemberDetailResponse, MemberResponse
from app.schemas.notification import NotificationResponse
from app.schemas.review import ReviewResponse,ReviewStatsResponse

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


def get_main_router() -> APIRouter:

    router = APIRouter(prefix=SERVICE_BASE_PATH)

    router.post("/authors", tags=["Authors"], response_model=AuthorResponse)(
        create_author
    )
    router.get("/authors", tags=["Authors"], response_model=List[AuthorResponse])(
        list_authors
    )
    router.get("/authors/{author_id}", tags=["Authors"], response_model=AuthorResponse)(
        get_author
    )
    router.put("/authors/{author_id}", tags=["Authors"], response_model=AuthorResponse)(
        update_author
    )
    router.delete("/authors/{author_id}", tags=["Authors"], response_model=dict)(
        delete_author
    )

    router.get("/books/search", tags=["Books"], response_model=List[BookResponse])(
        search_books
    )
    router.get("/books", tags=["Books"], response_model=List[BookResponse])(list_books)
    router.get("/books/{book_id}", tags=["Books"], response_model=BookResponse)(
        get_book
    )
    router.post("/books", tags=["Books"], response_model=BookResponse)(create_book)
    router.put("/books/{book_id}", tags=["Books"], response_model=BookResponse)(
        update_book
    )
    router.delete("/books/{book_id}", tags=["Books"], response_model=dict)(delete_book)

    router.get(
        "/borrows",
        tags=["Borrow_Records"],
        response_model=List[BorrowRecordResponse],
    )(list_borrow_records)
    router.post(
        "/borrows",
        tags=["Borrow_Records"],
        response_model=BorrowRecordResponse,
    )(borrow_book)
    router.get(
        "/borrows/overdue",
        tags=["Borrow_Records"],
        response_model=List[BorrowRecordResponse],
    )(get_overdue_books)
    router.put(
        "/borrows/{borrow_id}/return",
        tags=["Borrow_Records"],
        response_model=BorrowRecordResponse,
    )(return_book)

    router.post("/categories", tags=["Categories"], response_model=CategoryResponse)(
        create_category
    )
    router.get(
        "/categories",
        tags=["Categories"],
        response_model=List[CategoryResponse],
    )(list_categories)
    router.delete(
        "/categories/{category_id}", tags=["Categories"], response_model=dict
    )(delete_category)

    router.get(
        "/logs",
        tags=["Activity_Logs"],
        response_model=List[ActivityLogResponse],
    )(get_activity_logs)
    router.get(
        "/logs/member/{member_id}",
        tags=["Activity_Logs"],
        response_model=List[ActivityLogResponse],
    )(get_member_activity_logs)
    router.get(
        "/logs/book/{book_id}",
        tags=["Activity_Logs"],
        response_model=List[ActivityLogResponse],
    )(get_book_activity_logs)

    router.get("/members", tags=["Members"], response_model=List[MemberResponse])(
        list_members
    )
    router.get(
        "/members/{member_id}", tags=["Members"], response_model=MemberDetailResponse
    )(get_member)
    router.post("/members", tags=["Members"], response_model=MemberResponse)(
        register_member
    )
    router.put("/members/{member_id}", tags=["Members"], response_model=MemberResponse)(
        update_member
    )
    router.patch(
        "/members/{member_id}/deactivate",
        tags=["Members"],
        response_model=dict,
    )(deactivate_member)

    router.get(
        "/notifications/members/{member_id}",
        tags=["Notifications"],
        response_model=List[NotificationResponse],
    )(get_member_notifications)
    router.put(
        "/notifications/{notification_id}/read",
        tags=["Notifications"],
        response_model=NotificationResponse,
    )(mark_notification_as_read)
    router.put(
        "/notifications/members/{member_id}/read_all",
        tags=["Notifications"],
        response_model=List[NotificationResponse],
    )(mark_all_notifications_as_read)
    router.delete(
        "/notifications/{notification_id}",
        tags=["Notifications"],
        response_model=dict,
    )(delete_notification)

    router.get(
        "/reviews/books/{book_id}",
        tags=["Reviews"],
        response_model=List[ReviewResponse],
    )(get_reviews_for_book)
    router.post(
        "/reviews/books/{book_id}",
        tags=["Reviews"],
        response_model=ReviewResponse,
    )(add_review)
    router.put("/reviews/{review_id}", tags=["Reviews"], response_model=ReviewResponse)(
        update_review
    )
    router.delete("/reviews/{review_id}", tags=["Reviews"], response_model=dict)(
        delete_review
    )
    router.get("/reviews/books/{book_id}/stats", tags=["Reviews"], response_model=ReviewStatsResponse)(
        get_review_stats
    )

    return router
