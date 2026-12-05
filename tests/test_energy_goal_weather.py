"""Legacy daytime settings no longer depend on a weather entity."""
from types import SimpleNamespace
from test_energy_goal import goal, settings


def test_daytime_settings_accept_missing_weather_entity():
    states={'sensor.demo_water_total':SimpleNamespace(attributes={'unit_of_measurement':'kWh'})}
    mapping={'usages':{'h':{'kind':'water_heater'}}}
    saved=goal.validate_goal(mapping,'h',settings(weather_enabled=True,weather_entity='weather.removed'),states)
    assert saved['weather_enabled'] is True
    assert saved['weather_fraction']==.5
    assert saved['weather_window_start']=='12:30'
    assert saved['weather_window_end']=='14:30'
