# region events
elif isinstance(event, p2app.events.regions.StartRegionSearchEvent):

cursor = self._connection.execute('SELECT region_code, name, continent_id, wikipedia_link, '
                                  'keywords FROM region;')
info = cursor.fetchone()
while info is not None:
    code, name = info[0], info[1]
    if event.region_code() == code or event.name() == name:
        if event.region_code() == code and event.name() == name:
            cursor = self._connection.execute(f'SELECT region_id FROM '
                                              f'region WHERE region_code = \'{code}\' AND '
                                              f'name = \'{name}\'')
        elif event.region_code() == code:
            cursor = self._connection.execute(f'SELECT region_id FROM '
                                              f'region WHERE region_code = \'{code}\'')
        elif event.name() == name:
            cursor = self._connection.execute(f'SELECT region_id FROM '
                                              f'region WHERE name = \'{name}\'')
        identity = cursor.fetchone()[0]
        region = p2app.events.regions.Region(identity, *info)
        yield p2app.events.regions.RegionSearchResultEvent(region)
    info = cursor.fetchone()

elif isinstance(event, p2app.events.regions.LoadRegionEvent):
identity = event.region_id()
cursor = self._connection.execute(f'SELECT region_code, name, continent_id, wikipedia_link, '
                                  f'keywords FROM region WHERE region_id = {identity};')
region_data = cursor.fetchone()
if region_data is not None:
    region = p2app.events.regions.Region(identity, *region_data)
    yield p2app.events.regions.RegionLoadedEvent(region)

elif isinstance(event, p2app.events.regions.SaveNewRegionEvent):
    region = event.region()

# Finding maximum ID
cursor = self._connection.execute('SELECT region_id FROM region;')
iden = cursor.fetchone()
cur_max = -1
while iden is not None:
    if iden[0] > cur_max:
        cur_max = iden[0]
    iden = cursor.fetchone()
cur_max = cur_max + 1
if not cur_max:
    cur_max = 1

try:
    self._connection.execute(f'INSERT INTO region (region_id, region_code, name, '
                             f'continent_id, wikipedia_link, keywords) '
                             f'VALUES (\'{cur_max}\', \'{region[1]}\', \'{region[2]}\', \'{region[3]}\', '
                             f'\'{region[4]}\', \'{region[5]}\', \'{region[6]}\')')
    yield p2app.events.regions.RegionSavedEvent(region)
except sqlite3.Error as error:
    yield p2app.events.regions.SaveRegionFailedEvent('Error: ' + str(error))

elif isinstance(event, p2app.events.regions.SaveRegionEvent):
region = event.region()
try:
    self._connection.execute(f'UPDATE region SET name = \'{region[2]}\', region_code = \'{region[1]}\', '
                             f'continent_id = \'{region[3]}\', wikipedia_link = \'{region[4]}\', '
                             f'keywords = \'{region[5]}\' WHERE '
                             f'region_id = {region[0]}')
    yield p2app.events.regions.RegionSavedEvent(event.region())
except sqlite3.Error as error:
    yield p2app.events.regions.SaveRegionFailedEvent('Region not found - ' + str(error))