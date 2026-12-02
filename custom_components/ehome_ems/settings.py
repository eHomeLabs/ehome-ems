"""Scoped configuration writes, never equipment commands or arbitrary entry writes."""
from copy import deepcopy
from math import isfinite
from uuid import uuid4
import voluptuous as vol

from .const import SOURCES, HOME_SETTINGS, DAILY_SOURCES
from .config_flow import PowerWizard, battery_schema, usage_schema, positive_capacity, photovoltaic_schema, PV_FIELDS, has_router_target
from .home_balance import home_sources


class SettingsError(ValueError):
    def __init__(self, reason, fields=None):
        super().__init__(reason)
        self.fields = fields or {}


def update_settings(hass, entry, section, action, values, identifier, revision):
    """Validate a whole scoped edit and preserve all unrelated settings and IDs."""
    if entry.modified_at.isoformat() != revision:
        raise SettingsError("conflict")
    if not isinstance(values, dict) or action not in ("save", "remove"):
        raise SettingsError("invalid_settings")
    original = dict(entry.options or entry.data)
    candidate = deepcopy(original)
    try:
        if section in ("batteries", "usages", "appliances", "photovoltaic"):
            collection = "batteries" if section == "batteries" else "photovoltaic" if section == "photovoltaic" else "usages"
            items = candidate.setdefault(collection, {})
            if identifier and identifier not in items:
                raise SettingsError("target_missing")
            if identifier and collection == "usages" and (items[identifier].get("kind") == "appliance") != (section == "appliances"):
                raise SettingsError("invalid_target")
            if action == "remove":
                if not identifier:
                    raise SettingsError("target_missing")
                del items[identifier]
            else:
                if collection == "photovoltaic":
                    if isinstance(values.get("nominal_power_w"),bool):raise SettingsError("invalid_settings")
                    clean = photovoltaic_schema(items.get(identifier, {}))(values)
                    sources = tuple(PV_FIELDS)
                elif collection == "batteries":
                    if any(isinstance(values.get(field), bool) for field in ("backup_reserve_percent", "minimum_soc_percent")):
                        raise SettingsError("invalid_settings")
                    clean = battery_schema(items.get(identifier, {}))(values)
                    if clean.get("capacity_kwh") is not None:
                        clean["capacity_kwh"] = positive_capacity(clean["capacity_kwh"])
                    sources = ("charge_power", "discharge_power", "soc", "remaining_energy")
                else:
                    values = dict(values)
                    for field in ("negative_power_tolerance_w", "daily_energy_goal_kwh", "nominal_power_w"):
                        if field in values and isinstance(values[field], bool):
                            raise SettingsError("invalid_settings")
                    if section == "appliances":
                        values["kind"] = "appliance"
                    elif values.get("kind") == "appliance":
                        raise SettingsError("invalid_target")
                    clean = usage_schema(items.get(identifier, {}))(values)
                    if not clean.get("included_in_home"):
                        raise SettingsError("outside_home")
                    sources = ("power", "energy", "status", "temperature")
                if not any(clean.get(key) for key in sources) and not (collection=="usages" and has_router_target(clean)):
                    raise SettingsError("select_source")
                identifier = identifier or uuid4().hex
                items[identifier] = clean
        elif action == "save" and section in ("grid", "solar", "home", "daily"):
            allowed = {"grid": {"grid_power", "grid_import", "grid_export"}, "solar": {"solar_power"},
                       "home": {"home_power", *HOME_SETTINGS}, "daily": {*DAILY_SOURCES, "tariff_eur_kwh", "weather_entity"}}[section]
            if set(values) - allowed:
                raise SettingsError("invalid_settings")
            if section == "daily":
                tariff = values.get("tariff_eur_kwh")
                if tariff is not None and (isinstance(tariff, bool) or not isinstance(tariff, (int, float)) or not isfinite(tariff) or not 0 <= tariff <= 10):
                    raise SettingsError("invalid_tariff")
                candidate["daily"] = {key: values[key] for key in DAILY_SOURCES if values.get(key)}
                candidate["tariff_eur_kwh"] = tariff
                weather = values.get("weather_entity")
                if weather and (not isinstance(weather,str) or not weather.startswith("weather.") or not hass.states.get(weather)):
                    raise SettingsError("invalid_weather")
                candidate["weather_entity"] = weather
            else:
                for key in allowed:
                    candidate[key] = values.get(key)
                if section == "home":
                    mode = values.get("home_power_mode", "existing")
                    if mode not in ("existing", "calculated"):
                        raise SettingsError("invalid_settings")
                    candidate["home_power_mode"] = mode
                    if mode == "calculated":
                        candidate["home_power"] = None
                    for key in HOME_SETTINGS[1:4]:
                        if type(values.get(key, False)) is not bool:
                            raise SettingsError("invalid_settings")
                        candidate[key] = values.get(key, False)
                    policy = values.get("home_freshness_policy", "warn")
                    if policy not in ("warn", "strict"):
                        raise SettingsError("invalid_settings")
                    candidate["home_freshness_policy"] = policy
                    grid_mode = values.get("home_grid_mode", "auto")
                    if grid_mode not in ("auto", "signed", "separate"):
                        raise SettingsError("grid_configuration")
                    candidate["home_grid_mode"] = grid_mode
                    age = values.get("home_max_age_seconds", 300)
                    if type(age) is not int or not (age == 0 or 30 <= age <= 3600):
                        raise SettingsError("invalid_settings")
                    candidate["home_max_age_seconds"] = age
        else:
            raise SettingsError("invalid_settings")
    except (vol.Invalid, TypeError, KeyError, OverflowError) as error:
        raise SettingsError("invalid_settings") from error
    # Only entity strings or empty slots can reach the registry.
    from .config_flow import source_items
    for _, source, role in source_items(candidate):
        domains = ("sensor.", "binary_sensor.", "switch.", "select.") + (("input_number.",) if role == "usage_temperature" else ())
        if source is not None and (not isinstance(source, str) or not source.startswith(domains)):
            raise SettingsError("invalid_source")
    validator = PowerWizard()
    validator.hass = hass
    errors = validator._errors(candidate)
    # Ignore only pre-existing missing sources outside the edited scope.
    # New errors (including duplicate sources) and all target errors still block.
    previous_errors = validator._errors(original)
    if section in ("batteries", "usages", "appliances", "photovoltaic"):
        prefix = f"{collection}.{identifier}."
        in_scope = lambda field: field.startswith(prefix)
    else:
        in_scope = lambda field: field in allowed or (section == "daily" and field.startswith("daily."))
    errors = {field: reason for field, reason in errors.items()
              if in_scope(field) or reason != "missing_source" or previous_errors.get(field) != reason}
    if errors:
        raise SettingsError("invalid_sources", errors)
    if candidate.get("home_power_mode") == "calculated":
        _, reason = home_sources(candidate)
        if reason:
            raise SettingsError(reason)
    if not any(source for _, source, _ in source_items(candidate)) and not any(item.get(key) for item in candidate.get("photovoltaic",{}).values() for key in PV_FIELDS) and not any(has_router_target(item) for item in candidate.get("usages",{}).values()):
        raise SettingsError("select_source")
    hass.config_entries.async_update_entry(entry, options=candidate)
    return {"updated": True, "identifier": identifier}
