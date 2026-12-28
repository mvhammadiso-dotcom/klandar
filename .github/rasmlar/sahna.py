import time, datetime as dt
from telefon import *

PKG = begin('uz.mros.calendar', 'ilova.apk')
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
# Oyna WebView: matn bo'yicha topilmaydi, tugmalar joyi bo'yicha bosiladi


def ochish(w=14):
    sh('am', 'force-stop', PKG)
    start(wait=w)
    settle(90)


start(wait=30)
ochish()
shot('01-oy')
at(.14, .088, 9)
shot('04-yil')
ochish()
d = red_dot()
print('bugun:', d)
if d:
    at(*d, 9)
    shot('02-kun')
    ochish()
at(.91, .937, 9)
shot('05-sozlamalar')
dark(True)
ochish()
shot('06-qora-rejim')
dark(False)
ochish()
at(.91, .088, 12)
shot('03-yangi-tadbir')


# Eslatma haqiqatan bildirishnoma bo'lib chiqishi kerak
sana = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=6))
s = int(sana.timestamp() * 1000)
insert('content://com.android.calendar/events', calendar_id=int(ids[0]), title='Eslatma sinovi', dtstart=s, dtend=s + 1800000, eventTimezone=tz, hasAlarm=1)
eid = re.findall(r'_id=(\d+)', sh('content', 'query', '--uri', 'content://com.android.calendar/events', '--projection', '_id', '--where', "title='Eslatma sinovi'"))[-1]
insert('content://com.android.calendar/reminders', event_id=int(eid), minutes=4, method=1)
ochish()
sh('input', 'keyevent', 'HOME')
for _ in range(30):
    if 'Eslatma sinovi' in sh('dumpsys', 'notification', '--noredact'):
        print('ESLATMA CHIQDI')
        break
    time.sleep(8)
else:
    print(sh('sh', '-c', 'dumpsys alarm | grep -A6 uz.mros.calendar | head -30'))
    raise SystemExit('Eslatma bildirishnomasi chiqmadi')
sh('cmd', 'statusbar', 'expand-notifications')
time.sleep(4)
shot('07-eslatma')
