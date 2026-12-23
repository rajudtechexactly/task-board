"""Send long lists in small parts (pages) instead of all at once."""
from math import ceil


def paginate(query, page: int, size: int) -> dict:
    """Return one page of a database query.

    Example: page=3, size=20 -> skip the first 40 rows, then take 20.
    """
    total = query.count()
    rows_to_skip = (page - 1) * size
    items = query.offset(rows_to_skip).limit(size).all()

    return {
        "items": items,
        "total": total,
        "page": page,
        "size": size,
        "pages": ceil(total / size),  # ceil rounds up: 2.1 -> 3
    }
