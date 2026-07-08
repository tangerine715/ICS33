import p2app.events.continents as continents
import p2app.events.countries as countries
import p2app.events.regions as regions

def check_and_close(obj):
    """Checks and closes given object (presumably connection
    or cursor, but would work for any generic object that can be
    closed)."""
    if obj is not None:
        obj.close()

def retrieve_specific_sql_parameters(event) -> dict:
    """Retrieves specific SQL parameters based on type of methods and location
    type."""
    sql_parameters = {
        'search': {
            'continent': lambda: (event.continent_code(), event.name()),
            'country': lambda: (event.country_code(), event.name()),
            'region': lambda: (event.region_code(), event.local_code(), event.name())
        },
        'load': {
            'continent': lambda: event.continent_id(),
            'country': lambda: event.country_id(),
            'region': lambda: event.region_id()
        },
        'save': {
            'continent': lambda: event.continent(),
            'country': lambda: event.country(),
            'region': lambda: event.region()
        }
    }
    return sql_parameters


def all_yielded_events(parameter:tuple) -> dict:
    """Stores all possible yielded events."""
    yielded_events = {
        'search': {
            'continent': lambda: continents.ContinentSearchResultEvent(continents.Continent(*parameter)),
            'country': lambda: countries.CountrySearchResultEvent(countries.Country(*parameter)),
            'region': lambda: regions.RegionSearchResultEvent(regions.Region(*parameter))
        },
        'load': {
            'continent': lambda: continents.ContinentLoadedEvent(continents.Continent(*parameter)),
            'country': lambda: countries.CountryLoadedEvent(countries.Country(*parameter)),
            'region': lambda: regions.RegionLoadedEvent(regions.Region(*parameter))
        },
        'save': {
            'continent': lambda: continents.ContinentSavedEvent(continents.Continent(*parameter)),
            'country': lambda: countries.CountrySavedEvent(countries.Country(*parameter)),
            'region': lambda: regions.RegionSavedEvent(regions.Region(*parameter))
        }
    }
    return yielded_events

def all_save_error_events(error:str) -> dict:
    """Stores all possible error events."""
    error_events = {
        'continent': lambda: continents.SaveContinentFailedEvent(f'Invalid continent - {error}'),
        'country': lambda: countries.SaveCountryFailedEvent(f'Invalid country - {error}'),
        'region': lambda: regions.SaveRegionFailedEvent(f'Invalid region - {error}')
    }
    return error_events