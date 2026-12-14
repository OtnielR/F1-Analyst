from datetime import datetime


class DateUtils:
    @staticmethod
    def convert_date_to_string(date: datetime) -> str:
        return date.strftime("%Y-%m-%d %H:%M:%S")
