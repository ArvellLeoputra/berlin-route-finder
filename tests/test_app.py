from streamlit.testing.v1 import AppTest

# Two places inside the covered area, so the test doesn't need the internet
PLACES = {
    "Brandenburger Tor, Berlin, Germany": (52.5163, 13.3777),
    "Alexanderplatz, Berlin, Germany": (52.5219, 13.4132),
}


def fake_geocode(query):
    return PLACES[query]


def start_app(monkeypatch):
    monkeypatch.setattr("osmnx.geocode", fake_geocode)
    at = AppTest.from_file("../app.py", default_timeout=60)
    return at.run()


def test_app_starts(monkeypatch):
    at = start_app(monkeypatch)
    assert not at.exception
    assert at.header[0].value == "Plan your walk home"


def test_missing_input_shows_warning(monkeypatch):
    at = start_app(monkeypatch)
    at.sidebar.button[0].click().run()
    assert not at.exception
    assert len(at.warning) == 1


def test_find_route(monkeypatch):
    at = start_app(monkeypatch)
    at.sidebar.text_input[0].input("Brandenburger Tor")
    at.sidebar.text_input[1].input("Alexanderplatz")
    at.sidebar.button[0].click().run()
    assert not at.exception
    assert [m.label for m in at.metric] == ["Distance", "Time", "Errands add", "Stops"]
