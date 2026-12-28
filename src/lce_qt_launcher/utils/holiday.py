from datetime import datetime
from enum import Enum


class MONTH(Enum):
    """_summary_ The 12 Month as Enum (Start from 1 and go to 12) d"""

    JANUARY = 1
    FEBRURAY = 2
    MARCH = 3
    APRIL = 4
    MAY = 5
    JUNE = 6
    JULY = 7
    AUGUST = 8
    SEPTEMBER = 9
    OCTOBER = 10
    NOVEMBER = 11
    DECEMBER = 12


def monthEnumToStr(enum: MONTH) -> str:
    match enum:
        case MONTH.JANUARY:
            return "January"
        case MONTH.FEBRURAY:
            return "February"
        case MONTH.MARCH:
            return "March"
        case MONTH.APRIL:
            return "April"
        case MONTH.MAY:
            return "May"
        case MONTH.JUNE:
            return "June"
        case MONTH.JULY:
            return "July"
        case MONTH.AUGUST:
            return "August"
        case MONTH.SEPTEMBER:
            return "September"
        case MONTH.OCTOBER:
            return "October"
        case MONTH.NOVEMBER:
            return "November"
        case MONTH.DECEMBER:
            return "December"


HOLIDAYS: dict[str, str] = {
    f"{MONTH.JANUARY.value}-1": "new_year",
    f"{MONTH.FEBRURAY.value}-14": "valentine",
    f"{MONTH.APRIL.value}-1": "april_fool",
    f"{MONTH.APRIL.value}-2": "autism_acceptance_day",
    f"{MONTH.APRIL.value}": "autism_acceptance_day",
    f"{MONTH.JUNE.value}": "june_holidays",
    f"{MONTH.MAY.value}-4": "star_wars_day",
    f"{MONTH.MAY.value}-17": "minecraft_anniversary",
    f"{MONTH.OCTOBER.value}-31": "halloween",
    f"{MONTH.DECEMBER.value}-24": "xmas_eve",
    f"{MONTH.DECEMBER.value}-25": "xmas",
    f"{MONTH.DECEMBER.value}-31": "new_year_eve",
}

NO_HOLIDAY = ""


def get_holidays_list() -> str:
    holidays_str: str = ""
    for key, value in HOLIDAYS.items():
        holidays_str = f"{key} - {value}"
    return holidays_str


def get_holiday() -> str:
    """_summary_ Check for a holday and then return it or empty str if there is no holiday

    Returns:
        str: _description_ The current holiday or an empty str
    """
    today: datetime = datetime.now()
    month_key: str = str(today.month)
    day_key: str = f"{month_key}-{today.day}"
    return HOLIDAYS.get(day_key, HOLIDAYS.get(month_key, NO_HOLIDAY))
