import pycountry


class CountryUtils:
    @staticmethod
    def convert_country_name_to_iso(country_name: str):
        result = ""

        for country in pycountry.countries:
            if country_name == country.name:
                result = country.alpha_2
                break

        return result
