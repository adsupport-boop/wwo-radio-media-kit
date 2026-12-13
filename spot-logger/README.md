# WWO Radio spot logger

Every 15 minutes this reads Live365's public feed for WWO Radio (station a08505)
and adds each new play to `data/plays.csv` (start and end time in UTC, length,
title, artist). It's the proof-of-play log behind the monthly sponsor reports.

For a sponsor's spots to be counted, upload their commercial to Live365 as its
own track with the sponsor's name in the title, for example
`AD - Joe's Tires - 30s`. Spots mixed into a longer show file aren't listed
as separate plays and can't be counted.

The feed and this log are public information, so no sponsor details are kept here.
