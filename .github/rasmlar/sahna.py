import time, datetime as dt
from telefon import *

begin('uz.mros.calendar', 'ilova.apk')
sync = '?caller_is_syncadapter=true&account_name=namuna&account_type=LOCAL'
cal = 'content://com.android.calendar/calendars' + sync
for i, (n, c) in enumerate([('Shaxsiy', -16745729), ('Ish', -27392), ('Oila', -13318311)]):
    insert(cal, account_name='namuna', account_type='LOCAL', name=n, calendar_displayName=n, calendar_color=c,
           calendar_access_level=700, ownerAccount='namuna', visible=1, sync_events=1)
ids = re.findall(r'_id=(\d+)', sh('content', 'query', '--uri', 'content://com.android.calendar/calendars', '--projection', '_id'))[-3:]
print('kalendarlar', ids)
base = dt.datetime.now(dt.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
tz = sh('getprop', 'persist.sys.timezone') or 'UTC'
for c, t, d, h, dur, loc in [(1, 'Jamoa yig‘ilishi', 0, 10, 60, 'Ofis, 3-qavat'), (1, 'Dizayn ko‘rib chiqish', 0, 14, 90, ''), (0, 'Sport zal', 0, 18, 75, ''),
                             (0, 'Tushlik', 1, 13, 60, 'Toshkent'), (1, 'Loyiha taqdimoti', 2, 11, 90, ''), (2, 'Oilaviy kechki ovqat', 3, 19, 120, ''),
                             (0, 'Kino', -2, 20, 120, ''), (1, 'Rejalashtirish', -4, 9, 90, '')]:
    s = int((base + dt.timedelta(days=d, hours=h)).timestamp() * 1000)
    insert('content://com.android.calendar/events', calendar_id=int(ids[c]), title=t, dtstart=s, dtend=s + dur * 60000, eventTimezone=tz, eventLocation=loc or ' ')
start(wait=8)
tap('Hozircha yo‘q', tries=1)
shot('01-oy')
tap('toYear', '2026', '2027', wait=3)
shot('02-yil')
start('uz.mros.calendar/.MainActivity', wait=1)
back()
tap('Bugun', wait=3)
sh('am', 'force-stop', PKG)
start(wait=7)
day = str(dt.datetime.now().day)
tap(day, wait=3)
shot('03-kun')
tap('Yangi', wait=3)
shot('04-yangi-tadbir')
sh('am', 'force-stop', PKG)
start(wait=7)
tap('Sozlamalar', wait=3)
shot('05-sozlamalar')
dark(True)
sh('am', 'force-stop', PKG)
start(wait=7)
shot('06-qora-rejim')
