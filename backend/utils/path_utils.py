from slugify import slugify


class PathUtils:
    @staticmethod
    def get_circuit_image_url(name: str) -> str:
        slugify_name = slugify(name)

        result = f"/static/circuit/{slugify_name}.jpg"

        return result
