from pathlib import Path


class Helpers:
    @staticmethod
    def get_resource(filepath: str) -> Path:
        resources_path = Path(__file__).parent.parent.resolve() / "resources"
        return resources_path / filepath