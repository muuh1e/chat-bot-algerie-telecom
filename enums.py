# enums.py
from enum import Enum

class CategoryEnum(str, Enum):
    OFFERS = "offers"
    CONVENTIONS = "conventions"
    GUIDE = "guide"
    DEPOT = "depot"
    UNKNOWN = "unknown"

# A simple dictionary to map the ID from JSON to the Enum
# You can change these IDs to match your actual database/logic
CATEGORY_MAP = {
    "1": CategoryEnum.OFFERS,
    "2": CategoryEnum.CONVENTIONS,
    "3": CategoryEnum.GUIDE,
    "4": CategoryEnum.DEPOT
}