from enum import StrEnum


class StageName(StrEnum):
    RESOLVE_ISBN = "resolve_isbn"
    METADATA = "metadata"
    SERIES = "series"
    AUTHORS = "authors"
    REVIEWS = "reviews"
    RATINGS = "ratings"


class StageStatus(StrEnum):
    PENDING = "pending"
    DONE = "done"
    FAILED = "failed"
    NOT_FOUND = "not_found"


class TagCategory(StrEnum):
    GENRE = "genre"
    MOOD = "mood"
    CONTENT_WARNING = "content_warning"
    TAG = "tag"


class RecommendationMethod(StrEnum):
    SIMILAR = "similar"


class Role(StrEnum):
    ADMIN = "admin"
