from pathlib import Path

from site_builder.generator import ProjectCard, write_site


def main() -> None:
    projects = [
        ProjectCard(
            name="AirQualityAssignment",
            summary="Python AQI classification and testing utilities.",
            repo_url="https://github.com/martianbose/AirQualityAssignment",
        ),
        ProjectCard(
            name="air-quality-python",
            summary="Standalone Python air quality repository.",
            repo_url="https://github.com/martianbose/air-quality-python",
        ),
    ]
    write_site(Path("dist"), "Rajarshi Bose", projects)


if __name__ == "__main__":
    main()
