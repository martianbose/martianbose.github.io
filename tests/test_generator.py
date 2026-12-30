from site_builder.generator import ProjectCard, build_html


def test_build_html_contains_project() -> None:
    html = build_html(
        "Rajarshi Bose",
        [ProjectCard("AirQualityAssignment", "AQI tool", "https://github.com/martianbose/AirQualityAssignment")],
    )
    assert "Rajarshi Bose" in html
    assert "AirQualityAssignment" in html
