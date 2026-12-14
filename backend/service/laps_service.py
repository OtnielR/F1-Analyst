from fastf1.core import Laps as FastF1Laps
from pandas import DataFrame

from models.drivers import Drivers
from models.laps import Laps
from utils.time_utils import TimeUtils


class LapsService:
    @staticmethod
    def get_best_lap(session_id: int, laps: DataFrame, driver: Drivers):
        completed_laps = LapsService.filter_laps_by_completed_laps(laps)

        valid_laps = LapsService.filter_laps_by_valid(completed_laps)

        driver_laps = LapsService.filter_laps_by_driver(valid_laps, driver)

        personal_best_laps = LapsService.filter_laps_by_is_personal_best(driver_laps)

        fastest_laps: FastF1Laps = None
        is_sector_1_fastest: bool = False
        is_sector_2_fastest: bool = False
        is_sector_3_fastest: bool = False

        for index, row in personal_best_laps.iterrows():
            if fastest_laps is None:
                fastest_laps = personal_best_laps.loc[index]
                continue

            if row.LapTime < fastest_laps.LapTime:
                fastest_laps = personal_best_laps.loc[index]

        if fastest_laps is None:
            return None

        is_sector_1_fastest = LapsService.is_fastest_sector(valid_laps, fastest_laps, 1)
        is_sector_2_fastest = LapsService.is_fastest_sector(valid_laps, fastest_laps, 2)
        is_sector_3_fastest = LapsService.is_fastest_sector(valid_laps, fastest_laps, 3)

        laps = Laps(
            session_id=session_id,
            driver_id=driver.id,
            sector_1=TimeUtils.format_lap_time(fastest_laps.Sector1Time),
            is_sector_1_fastest=is_sector_1_fastest,
            sector_2=TimeUtils.format_lap_time(fastest_laps.Sector2Time),
            is_sector_2_fastest=is_sector_2_fastest,
            sector_3=TimeUtils.format_lap_time(fastest_laps.Sector3Time),
            is_sector_3_fastest=is_sector_3_fastest,
            lap_time=TimeUtils.format_lap_time(fastest_laps.LapTime),
            lap_number=fastest_laps.LapNumber,
            tyre_compound=fastest_laps.Compound,
            tyre_life=fastest_laps.TyreLife,
            is_fresh_tyre=fastest_laps.FreshTyre,
        )

        return laps

    @staticmethod
    def is_fastest_sector(
        valid_laps: DataFrame,
        driver_fastest_lap: DataFrame,
        sector: int,
    ) -> bool:
        fastest_sector_laps = None

        for index, row in valid_laps.iterrows():
            if fastest_sector_laps is None:
                fastest_sector_laps = valid_laps.loc[index]
                continue

            if sector == 1:
                if row.Sector1Time < fastest_sector_laps.Sector1Time:
                    fastest_sector_laps = valid_laps.loc[index]
            elif sector == 2:
                if row.Sector2Time < fastest_sector_laps.Sector2Time:
                    fastest_sector_laps = valid_laps.loc[index]
            elif sector == 3:
                if row.Sector3Time < fastest_sector_laps.Sector3Time:
                    fastest_sector_laps = valid_laps.loc[index]

        if fastest_sector_laps.name == driver_fastest_lap.name:
            return True

        print(f"Sector {sector}: {fastest_sector_laps} : {driver_fastest_lap}")

        return False

    @staticmethod
    def filter_laps_by_completed_laps(laps: DataFrame):
        filtered_laps: DataFrame = laps.loc[
            laps["LapTime"].notna()
            & laps["Sector1Time"].notna()
            & laps["Sector2Time"].notna()
            & laps["Sector3Time"].notna()
        ]

        return filtered_laps

    @staticmethod
    def filter_laps_by_valid(laps: DataFrame):
        filtered_laps: DataFrame = laps.loc[laps["Deleted"] == False]

        return filtered_laps

    @staticmethod
    def filter_laps_by_driver(laps: DataFrame, driver: Drivers):
        filtered_laps: DataFrame = laps.loc[laps["Driver"] == driver.code]

        return filtered_laps

    @staticmethod
    def filter_laps_by_is_personal_best(laps: DataFrame):
        filtered_laps: DataFrame = laps.loc[laps["IsPersonalBest"]]

        return filtered_laps
