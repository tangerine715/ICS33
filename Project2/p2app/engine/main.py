# p2app/engine/main.py
#
# ICS 33 Winter 2025
# Project 2: Learning to Fly
#
# An object that represents the engine of the application.
#
# This is the outermost layer of the part of the program that you'll need to build,
# which means that YOU WILL DEFINITELY NEED TO MAKE CHANGES TO THIS FILE.
import p2app.events.app as app
import p2app.events.database as database
import p2app.events.continents as continents
import p2app.events.countries as countries
import p2app.events.regions as regions
import p2app.engine.utilities as utilities
import sqlite3


class Engine:
    """An object that represents the application's engine, whose main role is to
    process events sent to it by the user interface, then generate events that are
    sent back to the user interface in response, allowing the user interface to be
    unaware of any details of how the engine is implemented.
    """

    def __init__(self):
        """Initializes the engine"""
        self._connection = None


    def process_event(self, event):
        """A generator function that processes one event sent from the user interface,
        yielding zero or more events in response."""
        yield from self._application_events(event)
        yield from self._handle_events(event, 'continent')
        yield from self._handle_events(event, 'country')
        yield from self._handle_events(event, 'region')

    def _handle_events(self, event, location_type:str):
        """Event handler that matches given information to stored events to determine
        next value to yield."""
        location_info = self._store_events()
        location_data = location_info[location_type]
        event_types = location_data['event_types']

        for event_type, event_handler in event_types.items():
            if isinstance(event, event_type):
                yield from event_handler(event, location_data['param_names'], location_type)

    def _store_events(self) -> dict:
        """Maps events to corresponding generalized method and parameters based on
        location type (continent, country, or region)."""
        location_info = {
            'continent': {
                'param_names': list(continents.Continent._fields),
                'event_types': {
                    continents.StartContinentSearchEvent: self._search_event,
                    continents.LoadContinentEvent: self._load_event,
                    continents.SaveNewContinentEvent: self._save_new_event,
                    continents.SaveContinentEvent: self._modify_event
                }
            },
            'country': {
                'param_names': list(countries.Country._fields),
                'event_types': {
                    countries.StartCountrySearchEvent: self._search_event,
                    countries.LoadCountryEvent: self._load_event,
                    countries.SaveNewCountryEvent: self._save_new_event,
                    countries.SaveCountryEvent: self._modify_event
                }
            },
            'region': {
                'param_names': list(regions.Region._fields),
                'event_types': {
                    regions.StartRegionSearchEvent: self._search_event,
                    regions.LoadRegionEvent: self._load_event,
                    regions.SaveNewRegionEvent: self._save_new_event,
                    regions.SaveRegionEvent: self._modify_event
                }
            }
        }
        return location_info

    def _application_events(self, event):
        """Address application events such as opening databases and closing
        the application."""
        if isinstance(event, app.QuitInitiatedEvent):
            yield app.EndApplicationEvent()
        elif isinstance(event, database.OpenDatabaseEvent):
            try:
                self._connection = sqlite3.connect(event.path())
                self._connection.execute('SELECT name FROM continent;') #random
                self._connection.execute('PRAGMA foreign_keys = ON;')
                yield database.DatabaseOpenedEvent(event.path())
            except sqlite3.Error as error:
                if str(error).startswith('file is not a database'):
                    yield database.DatabaseOpenFailedEvent('File is not a database, please try a different one.')
                else:
                    yield database.DatabaseOpenFailedEvent('Could not open database. Please check if this '
                                                           'is the correct one.')
        elif isinstance(event, database.CloseDatabaseEvent):
            utilities.check_and_close(self._connection)
            yield database.DatabaseClosedEvent()

    def _search_event(self, event, param_names:list[str], table_type:str):
        """Searches for the relevant location and yields the resulting event
        based on the given event, parameter names, and database table type."""
        events = utilities.retrieve_specific_sql_parameters(event)['search'][table_type]()
        conditions = (''.join([f' AND {(param_names[1:])[i]} = \'{events[i]}\''
                              for i in range(len(events)) if events[i] is not None]))[5:]

        prompt = f'SELECT {param_names[0]} FROM {table_type} WHERE {conditions};'
        cursor, identity_cursor = None, None
        try:
            if conditions != '':
                identity_cursor = self._connection.execute(prompt)
                identity = identity_cursor.fetchone()
                while identity is not None:
                    identity = identity[0]
                    new_prompt = (f'SELECT {(''.join((', ' + entry) for entry in param_names[1:]))[2:]} FROM '
                                  f'{table_type} WHERE {param_names[0]} = {identity};')
                    cursor = self._connection.execute(new_prompt)
                    new_info = cursor.fetchone()
                    yield utilities.all_yielded_events((identity, *new_info))['search'][table_type]()
                    identity = identity_cursor.fetchone()
        except sqlite3.Error:
            yield app.ErrorEvent('Invalid search query. Please try again.')
        finally:
            utilities.check_and_close(cursor)
            utilities.check_and_close(identity_cursor)

    def _load_event(self, event, param_names:list[str], table_type:str):
        """Loads the relevant location and yields the resulting event
        based on the given event, parameter names, and database table type."""
        identity = utilities.retrieve_specific_sql_parameters(event)['load'][table_type]()
        parameters = (''.join([f'{name}, ' for name in param_names[1:]]))[:-2]
        cursor = None
        try:
            cursor = self._connection.execute(f'SELECT {parameters} FROM {table_type} WHERE {param_names[0]} = {identity};')
            info = cursor.fetchone()
            if info is not None:
                yield utilities.all_yielded_events((identity, *info))['load'][table_type]()
        except sqlite3.Error:
            yield app.ErrorEvent('Sorry, we were unable to load this country. Please try another one.')
        finally:
            utilities.check_and_close(cursor)

    def _save_new_event(self, event, param_names:list[str], table_type:str):
        """Saves a new location to the given database type based on the event's parameters
        and given parameter names to fill."""
        location = self._get_location_and_filter_empty(table_type, event)
        params = (''.join([f'{name}, ' for name in param_names]))[:-2]
        questions = (', '.join(['?' for _i in range(len(location) - 1)]))
        prompt = f'INSERT INTO {table_type} ({params}) VALUES (?, {questions});'
        yield from self._save_and_check_errors(prompt, table_type, tuple(location), tuple(location))

    def _modify_event(self, event, param_names:list[str], table_type:str):
        """Modifies a loaded country based on the given information, parameter names, and
        type of database. Namely, all information except the primary key / ID can be modified."""
        location = self._get_location_and_filter_empty(table_type, event)
        params = (''.join([f'{(param_names[1:])[i]} = ?, ' for i in range(len(location) - 1)]))[:-2]
        prompt = f'UPDATE {table_type} SET {params} WHERE {param_names[0]} = {location[0]};'
        yield from self._save_and_check_errors(prompt, table_type, location, tuple(location[1:]))

    def _get_location_and_filter_empty(self, table_type:str, event) -> list[str]:
        """Retrieves location as a tuple of information based on type of database and event.
        Also filters out empty strings and replaces them with None (autocompletes to Null in SQL)
        if the column allows for null values."""
        location = (utilities.retrieve_specific_sql_parameters(event))['save'][table_type]()
        location = list(location)
        cursor = None
        try:
            cursor = self._connection.execute(f'PRAGMA table_info({table_type})')
            for i in range(len(location)):
                cur_data = cursor.fetchone()
                if location[i]=='':
                    if cur_data[3]==0: #if the column allows NULL
                        location[i] = None
        except sqlite3.Error:
            utilities.check_and_close(cursor)
        return location

    def _save_and_check_errors(self, prompt:str, table_type:str, location:tuple, parameters:tuple):
        """Yields save type event and accounts for possible errors."""
        try:
            self._connection.execute(prompt, parameters)
            self._connection.commit()
            yield utilities.all_yielded_events(location)['save'][table_type]()
        except sqlite3.Error as error:
            e = str(error)
            if e.startswith('UNIQUE'):
                val = ' '.join(e.split(':')[1].split('.')[1].split('_'))
                e = f'Entered value already exists. Please enter a unique {val}.'
            elif e.startswith('FOREIGN'):
                e = 'Entered ID does not exist. Please enter an existing ID.'
            yield utilities.all_save_error_events(e)[table_type]()