from datetime import timedelta

import pandas as pd


class TimeUtils:
    @staticmethod
    def format_lap_time(lap_time: timedelta):
        if pd.isna(lap_time):
            return None

        total_ms = int(lap_time.total_seconds() * 1000)
        minutes = total_ms // 60000
        seconds = (total_ms % 60000) // 1000
        millis = total_ms % 1000

        return f"{minutes}:{seconds:02d}.{millis:03d}"
