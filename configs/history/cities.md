# City timelines — policy

Rules for `configs/history/cities/`, for every city in "City list" below. Procedure: `city-timeline` skill.
Check: `deck-history-check`. Everything in `policy.md` applies (entry format, confidence, date conversion,
peg digits, scene method) except what this file changes. All text in ASD-STE100 style.

## Cell = city × era

- File: `cities/<city>/<era>.yaml`, e.g. `cities/london/43_409.yaml`. City slug = lowercase English name,
  underscores for spaces (`new_york`, `mexico_city`, `sao_paulo`).
- Eras are the city's own, listed in the city's section below. Era slug = first and last year included;
  BCE years take a `bce` suffix (`52bce_485`, `pre52bce`), never a minus sign; `pre<year>` for prehistory; `<year>_present` for the last era.
- A city with no section: before its first era, propose 6–10 eras (each about 50–300 events) and the area
  (see "Area"), get the user's yes, then add the section.
- Group entries by theme with `# <theme>` comments, in date order inside each group. Themes and their scope
  are the grid's six (`grid.md`): politics (here: city government, sieges, riots against the city order),
  science, religion, arts, economy, society. "Theme of each subject" below says which theme a city
  subject goes in.

## Scope

### Area

- The area is the whole metropolitan area as it is today, as ONE named unit in the city's section
  (London: Greater London, all 32 boroughs and the City). An event in a place now inside the area counts,
  also before that place joined the city.
- Choose a unit that the city's own statistics or government use. When two units are possible and the
  choice moves a major old site in or out of the city (Cairo: Memphis and Giza; Osaka: Kyoto and Nara;
  Tokyo: Kamakura), ask the user and write the decision in the city's section.
- An earlier city on the same site, or inside the area, is part of the timeline (Delhi: Lal Kot, Siri,
  Tughlaqabad, Shahjahanabad; Istanbul: Byzantion and Chalcedon; Mexico City: Tenochtitlan and Tlatelolco).

### IN

The event happens in the area AND the city is its subject or main stage. This includes:

- **Transport**: roads and streets, railways and railway stations, Underground and other mass transit
  lines, tram and bus networks, mass transit companies, canals, airports.
- **River and port**: docks, quays, dockyards and shipbuilding, shipping events (wrecks, first sailings).
- **Engineering works**: bridges, tunnels, embankments and other hydraulic works (flood barriers,
  reservoirs, river diversions), sewers, fresh water supply, energy supply (gas, electricity).
- **Buildings**: palaces, prisons, government buildings, city walls and forts, religious buildings,
  theatres, opera houses, concert halls, art galleries, museums, hotels, banks, markets and other
  commercial buildings. Building a palace is IN; royal ceremonies in it are OUT (national).
- **Monuments and statues**.
- **Growth**: the founding of a neighbourhood, suburb or estate; a village joins the built-up area.
- **Disasters**: fires, floods, plagues and other epidemics, earthquakes, famines, attacks on the city
  (Boudica in London, the Blitz, the 1923 Kantō earthquake in Tokyo).
- **City order**: riots, crimes, local government and each change to its structure (London: Metropolis
  Management Act, London Government Act; New York: the 1898 consolidation of the five boroughs).
- **Foundings of institutions in the city**: hospitals, schools, universities, museums, societies,
  banks, companies.
- **Culture and sport**: premieres and first performances in the city's theatres, first exhibitions,
  sports clubs and events.

### OUT — events of a higher government seated in the city

- Many cities are, or were, the seat of a government above the city: a country, an empire, a state or
  province, a church. Leave out events that only happen in the city because that government sits there:
  laws for the whole country or province, coronations, royal or imperial births, marriages and funerals,
  national and state elections, treaties signed in the city, cabinet decisions, national court cases.
  Examples: Acts of Parliament in London, Ottoman sultans' accessions in Istanbul, papal elections in Rome,
  Mughal court events in Delhi, Maharashtra state laws in Mumbai.
- Exception: the city is the subject (an Act about London, a trial for a London riot, a sultan's decree
  that rebuilds an Istanbul quarter, a pope's water supply for Rome). Then the event is IN.
- The rule applies only while the city is the seat (Kyoto before 1869, Rio de Janeiro to 1960).
- A city-state (Singapore after 1965) has no higher government: its national events are IN.
- City as main stage (user rule 2026-11-19): a national event whose stage is the city's streets, buildings
  and people is IN as a card, even when a higher government acts: occupations, public executions and
  burnings, mass protests and riots, assassinations and attacks in the city, sieges. The London and Paris
  borderline cards are the examples.
- When unsure whether the city is the subject, leave the event out and list it in the report.
- Record each notable event that this rule leaves out under `out_refs:`, after `world_refs:`, in date
  order. Reference only: no peg, no scene, no card. `reason` = a short phrase for the rule (imperial visit,
  provincial government, national army). `deck-history-check` fails when a field is missing or the same
  `(year, event)` is also a card.

```yaml
out_refs:
  - {year: 122, event: "Hadrian visits London", reason: "imperial visit"}
```

### Legendary dates

Legendary dates are left out, as policy.md says for king lists (Brutus founding London, Romulus founding
Rome in 753 BCE).

## Theme of each subject

Use this table to put a city event in a theme. It follows the grid's theme scopes (`grid.md`):
engineering is science, architecture is arts, companies are economy, disasters and education are society.
An event that fits two rows goes in the row of its main purpose (a flood is society; the embankment
built after it is science).

| theme | subjects |
|---|---|
| politics | local government and changes to its structure, government buildings, prisons, city walls and forts, sieges, attacks on the city, riots against the city order |
| science | roads, railways and stations, Underground and other mass transit lines, canals, airports, bridges, tunnels, embankments and hydraulic works, sewers, fresh water supply, energy supply, hospitals, scientific societies |
| religion | religious buildings, religious foundations and communities |
| arts | palaces, theatres, opera houses, concert halls, art galleries, museums, monuments and statues, other buildings notable for their architecture, premieres, first exhibitions |
| economy | docks, quays, dockyards and shipbuilding, shipping events, markets, banks, hotels and other commercial buildings, companies (mass transit companies included), mints, guilds |
| society | neighbourhood foundings and growth, fires, floods, plagues and epidemics, earthquakes, famines, crimes, schools and universities, sport, burials and cemeteries |

## Events the world grid already holds → `world_refs`, not cards

The user will not study world-grid events a second time. An event that any world cell
(`configs/history/cells/*.yaml`) already holds is NOT a card in the city file. List it under
`world_refs:` instead:

```yaml
world_refs:
  - {year: 1666, event: "Great Fire of London", cell: western_europe_society_1500_1800}
```

- `year` = the year in the world cell (never a different year; if the city sources disagree, say so in the
  report, do not change the world cell). `event` = a short label. `cell` = the world cell's slug.
- `deck-history-check` fails when the cell does not exist, holds no date of that year, or the same
  `(year, event)` is also a card.
- The city's region is its `grid.md` region (Istanbul: eastern_europe, by the boundary rule). Grep every
  world cell of that region, and `world_dates.yaml`, for the city's names (old names too: Londinium,
  Byzantion, Constantinople, Edo, Tenochtitlan, New Amsterdam, Bombay), its districts, rivers and landmarks
  BEFORE the memory pass, so the agent knows which events are taken.
- A world event holds a city event when it is the same event, also when the city is only one of the
  event's places (a council that a London bishop attends at Arles; an emperor's visit to Britain that
  includes London) → world_ref, not card.
- `world_refs` sit after `dates:`, in date order. They carry no peg and no scene.
- Capitals lose many events to world_refs and to the OUT rule. A thin era is correct; do not pad it.
- After each wave of city eras, the main session runs the duplicate scan
  `.venv/bin/deck-history-dups configs/history/cities/<city>/*.yaml` and decides each candidate pair
  (reworded duplicate → world_ref; different aspect → keep). The `deck-history-check` world_ref check
  finds only an exact `(year, event)` match; a reworded duplicate card passes it. The scan compares
  each card with world dates and other city eras' cards of a near year (TF-IDF cosine ≥ 0.35, or two
  shared rare words). It misses paraphrases that share no word and dates that differ by more than
  its window (±2 years after 1000, ±5 before, wider BCE; doubled for approximate dates).

## Archaeological dates

- Card the event itself in its own era (a burial, a written tablet, a building), not its modern discovery.
  The discovery is a separate event in the era of the discovery, only when the discovery itself is a city
  event (the London Mithraeum found in 1954 → `1945_present`).
- Tree-ring felling year (winter X/X+1): use the year that the source names. Coin-dated deposits and
  pottery-dated phases are ranges: conventional c. date, else midpoint (policy.md).
- Radiocarbon: calibrated date first; a card with only an uncalibrated BP date is `disputed` (policy.md, 2026-11-19).

## Sources and search budget

- Do not use unauthorised copies of books (erenow.org and similar full-text mirrors). Cite a book by
  name only from a legitimate page: publisher or Google Books preview, a review, a museum or
  archaeology-unit page that quotes it.
- Search budget per era: 25 searches for a thin early era (prehistory, ancient, early medieval: about 50–80
  expected cards), 45 for a dense era. The city's era table can set another number. Do not spend the
  budget on low-value searches only to use it up.

## Scenes — the city as a memory palace

- Set each scene at the real place of the event (the street, building, bridge or ward), named in the scene.
  Optional field `place:` (short, e.g. `"Pudding Lane"`) when the event text does not name it.
- A peg with many dates in one era: each scene in a different real place AND a different role.

## City list (2026-11-12)

Major cities today with enough own history for several eras. Work order: finish London, then Tier 1 one
city at a time, then Tier 2, then Tier 3. Each city gets its section (area + eras) below when it starts.

| tier | city (slug) | region | area note for the user's decision |
|---|---|---|---|
| 1 | London (`london`) | western_europe | Greater London (decided) |
| 1 | Paris (`paris`) | western_europe | Île-de-France (decided) |
| 1 | Rome (`rome`) | western_europe | Metropolitan City of Rome Capital (decided) |
| 1 | Istanbul (`istanbul`) | eastern_europe | Istanbul Province, both shores (decided) |
| 1 | Moscow (`moscow`) | eastern_europe | Moscow city + Moscow Oblast (Trinity Lavra, New Jerusalem, Borodino) (decided 2026-11-19) |
| 1 | Cairo (`cairo`) | north_africa | Greater Cairo (Cairo + Giza governorates) with Memphis, Saqqara, Dahshur (decided 2026-11-19) |
| 1 | Beijing (`beijing`) | east_asia | Beijing Municipality (Zhoukoudian, Ming Tombs, Great Wall sections) (decided 2026-11-19) |
| 1 | Tokyo (`tokyo`) | east_asia | Tokyo Metropolis (23 wards, Tama, islands); Kamakura and Yokohama out (decided 2026-11-19) |
| 1 | Delhi (`delhi`) | south_asia | National Capital Region (NCT + Gurgaon, Noida, Faridabad, Ghaziabad) (decided 2026-11-19) |
| 1 | New York (`new_york`) | north_america | metropolitan area (five boroughs, Long Island, Westchester, northern New Jersey) (decided 2026-11-19) |
| 1 | Mexico City (`mexico_city`) | latin_america | Valley of Mexico metro (CDMX + State of Mexico metro: Teotihuacan, Texcoco, Tenayuca) (decided 2026-11-19) |
| 2 | Shanghai (`shanghai`) | east_asia | Shanghai Municipality (decided 2026-11-19) |
| 2 | Seoul (`seoul`) | east_asia | Seoul Capital Area (Seoul, Incheon, Gyeonggi: Suwon, Ganghwa, Namhansanseong) (decided 2026-11-19) |
| 2 | Osaka (`osaka`) | east_asia | Osaka Prefecture (Sakai, Mozu-Furuichi); Kyoto, Nara, Kobe out (decided 2026-11-19) |
| 2 | Mumbai (`mumbai`) | south_asia | Mumbai Metropolitan Region (Elephanta, Kanheri, Thane, Sopara, Vasai) (decided 2026-11-19) |
| 2 | Kolkata (`kolkata`) | south_asia | Kolkata Metropolitan Area (Howrah, Serampore, Chandannagar, Chinsurah, Barrackpore) (decided 2026-11-19) |
| 2 | Bangkok (`bangkok`) | southeast_asia | Bangkok Metropolitan Region (with Thonburi and the ring provinces); Ayutthaya out (decided 2026-11-19) |
| 2 | Jakarta (`jakarta`) | southeast_asia | Jabodetabek (Bogor, Tangerang, Bekasi) (decided 2026-11-19) |
| 2 | Tehran (`tehran`) | west_asia | Tehran Province (Rey, Varamin, Damavand) (decided 2026-11-19) |
| 2 | Berlin (`berlin`) | western_europe | Berlin + Potsdam, with Sachsenhausen and Schönefeld/BER (decided 2026-11-19; exceptions 2026-11-25) |
| 2 | Madrid (`madrid`) | western_europe | Community of Madrid (Alcalá de Henares, El Escorial, Aranjuez) (decided 2026-11-19) |
| 2 | Chicago (`chicago`) | north_america | metropolitan area (Cook and collar counties, northwest Indiana) (decided 2026-11-19) |
| 2 | São Paulo (`sao_paulo`) | latin_america | metropolitan region + Santos and São Vicente (decided 2026-11-19) |
| 3 | Lagos (`lagos`) | subsaharan_africa | Lagos State (Badagry, Epe, Ikorodu) (decided 2026-11-19) |
| 3 | Johannesburg (`johannesburg`) | subsaharan_africa | Gauteng Province (Pretoria, Soweto, Sharpeville, Cradle of Humankind) (decided 2026-11-19) |
| 3 | Buenos Aires (`buenos_aires`) | latin_america | Greater Buenos Aires (CABA + conurbation) (decided 2026-11-19) |
| 3 | Los Angeles (`los_angeles`) | north_america | metropolitan area (LA, Orange and Inland Empire counties) (decided 2026-11-19) |
| 3 | Sydney (`sydney`) | oceania | Greater Sydney + Blue Mountains + Wollongong (decided 2026-11-19) |
| 3 | Singapore (`singapore`) | southeast_asia | Singapore island + Johor Bahru (city-state rule for Singapore from 1965; Johor state seat rule) (decided 2026-11-19) |
| 3 | Baghdad (`baghdad`) | west_asia | Baghdad Governorate + Ctesiphon and Seleucia on the Tigris (decided 2026-11-19) |

Not on the list: historic cities that are not major today (Jerusalem, Kyoto, Xi'an, Athens, Venice,
Samarkand); megacities with little old history (Karachi, Dhaka, Kinshasa, Shenzhen). Central Asia has no
city here; Tashkent is the best one if the user wants the region.

### Moscow (2026-11-19)

Area: Moscow city and Moscow Oblast (user's choice): the city in its 2012 borders, Kolomenskoye,
Tsaritsyno, and the Oblast: Sergiyev Posad (Trinity Lavra), Istra (New Jerusalem), Borodino, Abramtsevo,
Kolomna, Zvenigorod, Dmitrov, Dubna, Korolyov, Zelenograd. Region: eastern_europe.

- The OUT rule covers the grand princes' and tsars' court while Moscow is the seat (about 1328–1712, and
  1728–1730 when Peter II's court returns) and the Soviet and Russian governments from March 1918:
  accessions, coronations, court weddings and funerals, decrees and laws for the whole state, Party
  congresses, national elections, treaties. Coronations in the Kremlin stay OUT also while St Petersburg
  is the capital. A ruler's building, walls, fire relief, city plan or Metro is IN.
- The Metropolitan and later Patriarch of Moscow is treated like the Holy See: councils, synods,
  elections and church-wide reforms are OUT unless the city is the subject. Building a church or
  monastery (the Trinity Lavra, New Jerusalem) is IN; a ceremony in it is OUT.
- Main stage (IN as cards): sacks and sieges (1382, 1571, 1610–1612), the Salt, Copper and Plague riots,
  the Streltsy risings, the 1812 fire and the Battle of Borodino (inside the area), 1905, the October
  fighting of 1917, the 1941 battle for Moscow, purges and show trials as city events only when the
  city is the subject, the 1991 coup and the 1993 crisis in the streets, attacks in the city.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1147` | prehistory, Fatyanovo and Dyakovo cultures, the Vyatichi | 25 | ~50 |
| `1147_1460` | first mention to the eve of Ivan III | 45 | ~150 |
| `1461_1612` | Ivan III to the end of the Time of Troubles | 45 | ~200 |
| `1613_1711` | early Romanovs to the capital's move | 45 | ~200 |
| `1712_1812` | the old capital to the fire of 1812 | 45 | ~180 |
| `1813_1917` | rebuilding to the revolution | 45 | ~250 |
| `1918_1940` | Soviet capital to the eve of war | 45 | ~180 |
| `1941_1991` | the war to the end of the Soviet Union | 45 | ~220 |
| `1992_present` | post-Soviet | 45 | ~200 |

Expected cards are a guide, not a target.

## Planned eras for the remaining cities (approved 2026-11-19)

Area for each city: City list. Each era runs from its start to the year before the next one. Budgets:
the first era (prehistory and early sites) 25 searches, every later era 45. Expected cards: about 50 for
the first era and 150–250 for later eras (London, Paris and Rome yields); a guide, not a target. When a
city starts, its full section (area notes, OUT rules for its seats of government) is added above.

- **Moscow (`moscow`)**: `pre1147`, `1147_1460`, `1461_1612`, `1613_1711`, `1712_1812`, `1813_1917`, `1918_1940`, `1941_1991`, `1992_present`
- **Cairo (`cairo`)**: `pre3100bce`, `3100bce_2181bce`, `2180bce_332bce`, `331bce_640`, `641_968`, `969_1249`, `1250_1516`, `1517_1797`, `1798_1922`, `1923_present`
- **Beijing (`beijing`)**: `pre1045bce`, `1045bce_937`, `938_1271`, `1272_1420`, `1421_1643`, `1644_1860`, `1861_1927`, `1928_1948`, `1949_1976`, `1977_present`
- **Tokyo (`tokyo`)**: `pre1457`, `1457_1602`, `1603_1715`, `1716_1867`, `1868_1922`, `1923_1945`, `1946_1989`, `1990_present`
- **Delhi (`delhi`)**: `pre1060`, `1060_1205`, `1206_1525`, `1526_1707`, `1708_1857`, `1858_1946`, `1947_1983`, `1984_present`
- **New York (`new_york`)**: `pre1609`, `1609_1782`, `1783_1860`, `1861_1897`, `1898_1929`, `1930_1964`, `1965_2000`, `2001_present`
- **Mexico City (`mexico_city`)**: `pre100bce`, `100bce_1324`, `1325_1520`, `1521_1699`, `1700_1820`, `1821_1910`, `1911_1967`, `1968_present`
- **Shanghai (`shanghai`)**: `pre1292`, `1292_1842`, `1843_1926`, `1927_1949`, `1950_1990`, `1991_present`
- **Seoul (`seoul`)**: `pre1392`, `1392_1591`, `1592_1875`, `1876_1909`, `1910_1945`, `1946_1987`, `1988_present`
- **Osaka (`osaka`)**: `pre645`, `645_1495`, `1496_1614`, `1615_1867`, `1868_1944`, `1945_present`
- **Mumbai (`mumbai`)**: `pre1534`, `1534_1667`, `1668_1856`, `1857_1946`, `1947_1991`, `1992_present`
- **Kolkata (`kolkata`)**: `pre1690`, `1690_1856`, `1857_1910`, `1911_1946`, `1947_present`
- **Bangkok (`bangkok`)**: `pre1767`, `1767_1867`, `1868_1931`, `1932_1972`, `1973_present`
- **Jakarta (`jakarta`)**: `pre1527`, `1527_1799`, `1800_1941`, `1942_1965`, `1966_present`
- **Tehran (`tehran`)**: `pre1220`, `1220_1785`, `1786_1924`, `1925_1978`, `1979_present`
- **Berlin (`berlin`)**: `pre1237`, `1237_1700`, `1701_1870`, `1871_1918`, `1919_1945`, `1946_1989`, `1990_present`
- **Madrid (`madrid`)**: `pre1561`, `1561_1807`, `1808_1930`, `1931_1975`, `1976_present`
- **Chicago (`chicago`)**: `pre1833`, `1833_1871`, `1872_1918`, `1919_1955`, `1956_present`
- **São Paulo (`sao_paulo`)**: `pre1554`, `1554_1821`, `1822_1929`, `1930_1984`, `1985_present`
- **Lagos (`lagos`)**: `pre1861`, `1861_1959`, `1960_1990`, `1991_present`
- **Johannesburg (`johannesburg`)**: `pre1886`, `1886_1947`, `1948_1993`, `1994_present`
- **Buenos Aires (`buenos_aires`)**: `pre1810`, `1810_1879`, `1880_1945`, `1946_1983`, `1984_present`
- **Los Angeles (`los_angeles`)**: `pre1781`, `1781_1849`, `1850_1919`, `1920_1964`, `1965_present`
- **Sydney (`sydney`)**: `pre1788`, `1788_1850`, `1851_1913`, `1914_1969`, `1970_present`
- **Singapore (`singapore`)**: `pre1819`, `1819_1941`, `1942_1964`, `1965_present`
- **Baghdad (`baghdad`)**: `pre762`, `762_1257`, `1258_1916`, `1917_1978`, `1979_present`

## Further cities after the 30 (proposed 2026-11-19, areas and eras not yet chosen)

Order: Group A first (Kano and Marrakech before the rest: the user's city-history volumes exist), then
Group B, then Group C. Historic cities give many world_refs and fewer cards (Rome ~2/3 of expected).

- **A, historic cities, not major today**: Kano, Marrakech, Jerusalem, Athens, Kyoto, Xi'an, Venice,
  Vienna, St Petersburg, Isfahan, Samarkand, Damascus.
- **B, regional gaps**: Addis Ababa, Timbuktu, Kinshasa, Lima (Cusco separate, in C), Havana, Hanoi,
  Manila, Lahore, Varanasi, Boston, Quebec City.
- **C, more depth**: Florence, Amsterdam, Prague, Lisbon, Kyiv, Edinburgh, Kraków, Budapest, Barcelona;
  Alexandria, Carthage–Tunis, Cape Town, Zanzibar or Mombasa; Rio de Janeiro, Philadelphia, Cusco,
  Montreal, Washington; Nanjing, Hangzhou, Hong Kong, Kathmandu, Yangon; Melbourne.
- **D, GaWC 2024 Alpha tier and former giants** (user 2026-11-19: add the full Alpha tier): every Alpha++,
  Alpha+, Alpha and Alpha− city not already listed: Dubai, Milan, Toronto, Frankfurt, Warsaw, Guangzhou,
  Kuala Lumpur, Luxembourg, Taipei, Shenzhen, Brussels, Zurich, San Francisco, Riyadh, Santiago,
  Düsseldorf, Stockholm, Munich, Dublin, Houston; plus Dhaka (UN #2 by population), Kaifeng, Córdoba,
  Patna (Pataliputra). Several Alpha business hubs have thin city history: expect few eras.

### Group A areas (decided 2026-11-26)

Kano and Marrakech were drafted de novo (user choice): the user's own city-history volumes are not a source
for their areas, eras or cards.

| City | Area | Region |
|---|---|---|
| Kano (`kano`) | the eight metropolitan LGAs (Kano Municipal with the walled city, Gidan Rumfa and Kurmi market; Dala with Dala Hill; Gwale; Fagge with Sabon Gari; Nassarawa; Tarauni; Ungogo; Kumbotso) and the airport; the rest of Kano State OUT | subsaharan_africa |
| Marrakech (`marrakech`) | Marrakech prefecture (medina, Kasbah, Agdal, Menara, Guéliz, Hivernage, Palmeraie) + Aghmat; Tinmel and the Ourika valley OUT | north_africa |
| Jerusalem (`jerusalem`) | the municipality on both sides of the 1949 line (Old City, Mount Zion, Mount of Olives, Kidron, Ein Karem, Ramat Rachel) + Bethany + Bethlehem; Qumran and Jericho OUT | west_asia |
| Athens (`athens`) | Attica (Athens, Piraeus, Eleusis, Marathon, Laurion, Sounion, Salamis, Phyle); Aegina and Megara OUT | eastern_europe |
| Kyoto (`kyoto`) | Kyoto city (11 wards) + Uji + Nagaokakyō and Mukō + Mount Hiei with Enryaku-ji; the rest of Ōtsu and Lake Biwa OUT | east_asia |
| Xi'an (`xian`) | Xi'an prefecture-level city (incl. Lintong, Banpo, Hu county) + Xianyang prefecture-level city (Qin Xianyang, Han tombs, Qianling); Baoji and Famen Temple OUT | east_asia |
| Venice (`venice`) | the comune of Venice (historic city, Mestre, Marghera, Murano, Burano, Torcello, Lido) + the whole lagoon with Chioggia and Malamocco; Padua and Treviso OUT | western_europe |
| Vienna (`vienna`) | the city of Vienna + Klosterneuburg + Carnuntum + Deutsch-Wagram; Mayerling and Laxenburg OUT | western_europe |
| St Petersburg (`st_petersburg`) | the federal city (incl. Peterhof, Kronstadt, Pushkin, Pavlovsk, Lomonosov) + Gatchina + Shlisselburg (Oreshek); the rest of Leningrad Oblast OUT | eastern_europe |
| Isfahan (`isfahan`) | Isfahan county + Khomeyni Shahr, Najafabad, Shahin Shahr, Falavarjan (incl. Jay, the Atashgah, the bridges); Kashan and Natanz OUT | west_asia |
| Samarkand (`samarkand`) | Samarkand city with Afrasiyab + Samarkand, Tayloq and Urgut districts + the Imam al-Bukhari complex; Shahrisabz and Panjakent OUT | central_asia |
| Damascus (`damascus`) | Damascus governorate + Eastern and Western Ghouta (Douma, Darayya, Jobar, Sayyidah Zaynab, Mount Qasioun) + Saydnaya; Maaloula and Zabadani OUT | west_asia |

### Group A eras (approved 2026-11-26)

Budgets as for the 30: first era 25–35 searches, later eras 45. Expected cards per era: about 55 for the
first era, 90–140 before 1800 (lower where the world grid holds much of the city), 150–225 for modern eras.

- **Kano (`kano`)**: `pre1463`, `1463_1806`, `1807_1902`, `1903_1959`, `1960_present`
- **Marrakech (`marrakech`)**: `pre1070`, `1070_1268`, `1269_1523`, `1524_1912`, `1913_1955`, `1956_present`
- **Jerusalem (`jerusalem`)**: `pre1000bce`, `1000bce_587bce`, `586bce_64bce`, `63bce_324`, `325_637`, `638_1098`, `1099_1516`, `1517_1916`, `1917_1966`, `1967_present`
- **Athens (`athens`)**: `pre508bce`, `508bce_404bce`, `403bce_322bce`, `321bce_529`, `530_1455`, `1456_1832`, `1833_1944`, `1945_present`
- **Kyoto (`kyoto`)**: `pre794`, `794_1184`, `1185_1466`, `1467_1602`, `1603_1867`, `1868_1945`, `1946_present`
- **Xi'an (`xian`)**: `pre1046bce`, `1046bce_207bce`, `206bce_220`, `221_617`, `618_907`, `908_1911`, `1912_1948`, `1949_present`
- **Venice (`venice`)**: `pre810`, `810_1203`, `1204_1453`, `1454_1796`, `1797_1918`, `1919_present`
- **Vienna (`vienna`)**: `pre1155`, `1155_1528`, `1529_1683`, `1684_1814`, `1815_1918`, `1919_1945`, `1946_present`
- **St Petersburg (`st_petersburg`)**: `pre1703`, `1703_1761`, `1762_1855`, `1856_1916`, `1917_1940`, `1941_1991`, `1992_present`
- **Isfahan (`isfahan`)**: `pre1051`, `1051_1597`, `1598_1721`, `1722_1925`, `1926_1978`, `1979_present`
- **Samarkand (`samarkand`)**: `pre329bce`, `329bce_711`, `712_1219`, `1220_1369`, `1370_1499`, `1500_1867`, `1868_1924`, `1925_present`
- **Damascus (`damascus`)**: `pre333bce`, `333bce_633`, `634_1075`, `1076_1515`, `1516_1917`, `1918_1970`, `1971_present`

Venice to 1797 is a city-state (the doges' acts IN; wars and treaties abroad OUT). The court OUT rule applies
to the other seats of government.

### Group B areas (decided 2026-12-02)

User choices 2026-12-02: Lahore and Varanasi both in Group B; Boston with Lexington and Concord; Lima without
Cusco (Cusco stays in Group C); Timbuktu in four eras.

| City | Area | Region |
|---|---|---|
| Addis Ababa (`addis_ababa`) | the chartered city (the 11 sub-cities incl. Entoto) + Sululta and Burayu; Debre Libanos OUT | subsaharan_africa |
| Timbuktu (`timbuktu`) | Timbuktu town + Kabara port + the Djinguereber, Sankore and Sidi Yahya mosques; the rest of the Niger bend OUT | subsaharan_africa |
| Kinshasa (`kinshasa`) | Kinshasa province (24 communes incl. Kintambo, N'djili, N'sele, Maluku); Brazzaville OUT | subsaharan_africa |
| Lima (`lima`) | Lima Metropolitan + Callao + Pachacamac; Cusco OUT (Group C) | latin_america |
| Havana (`havana`) | Havana province (15 municipalities incl. Regla, Guanabacoa, Marianao, Habana del Este) | latin_america |
| Hanoi (`hanoi`) | Hanoi municipality, post-2008 borders (incl. Co Loa, Son Tay, Ha Dong) | southeast_asia |
| Manila (`manila`) | Metro Manila (17 LGUs incl. Intramuros, Quezon City, Makati); Cavite naval base OUT | southeast_asia |
| Lahore (`lahore`) | Lahore district + Shahdara (Jahangir's tomb) + the Wagah border post | south_asia |
| Varanasi (`varanasi`) | Varanasi city (ghats, Kashi Vishwanath, Gyanvapi, BHU) + Sarnath + Ramnagar; Chunar and Mirzapur OUT | south_asia |
| Boston (`boston`) | Boston (with annexed towns) + Cambridge + Brookline + Boston Harbor Islands + Lexington + Concord + the Battle Road in Lincoln | north_america |
| Quebec City (`quebec_city`) | Quebec City (incl. Sainte-Foy, Beauport, Montmorency Falls) + Wendake + Lévis + Île d'Orléans | north_america |

### Group B eras (approved 2026-12-02; Varanasi eras proposed by Claude)

Budgets as before: first era 25–35 searches, later eras 45.

- **Addis Ababa (`addis_ababa`)**: `pre1886`, `1886_1935`, `1936_1974`, `1975_present`
- **Timbuktu (`timbuktu`)**: `pre1468`, `1468_1590`, `1591_1893`, `1894_present`
- **Kinshasa (`kinshasa`)**: `pre1881`, `1881_1959`, `1960_1996`, `1997_present`
- **Lima (`lima`)**: `pre1535`, `1535_1820`, `1821_1918`, `1919_1979`, `1980_present`
- **Havana (`havana`)**: `pre1607`, `1607_1761`, `1762_1898`, `1899_1958`, `1959_present`
- **Hanoi (`hanoi`)**: `pre1010`, `1010_1427`, `1428_1872`, `1873_1954`, `1955_present`
- **Manila (`manila`)**: `pre1571`, `1571_1761`, `1762_1897`, `1898_1945`, `1946_present`
- **Lahore (`lahore`)**: `pre1186`, `1186_1524`, `1525_1798`, `1799_1946`, `1947_present`
- **Varanasi (`varanasi`)**: `pre1194`, `1194_1737`, `1738_1856`, `1857_1946`, `1947_present`
- **Boston (`boston`)**: `pre1630`, `1630_1774`, `1775_1865`, `1866_1945`, `1946_present`
- **Quebec City (`quebec_city`)**: `pre1608`, `1608_1759`, `1760_1866`, `1867_present`

### Group C areas (decided 2026-12-03)

User choices 2026-12-03: both Zanzibar and Mombasa; Kyiv with Bucha, Irpin and Hostomel; Cusco with the Sacred
Valley and Machu Picchu; Washington with Arlington and Alexandria; Lisbon with Sintra; Kathmandu as the whole valley.

| City | Area | Region |
|---|---|---|
| Florence (`florence`) | the comune of Florence + Fiesole + the Medici villas at Careggi, Castello, La Petraia and Poggio a Caiano; Prato and Pisa OUT | western_europe |
| Amsterdam (`amsterdam`) | the municipality (incl. Noord, Zuidoost, IJburg, the Westpoort harbour) + Zaanstad (Zaanse Schans, Peter the Great's house) + Schiphol; Haarlem OUT | western_europe |
| Prague (`prague`) | the capital city (Hradčany, Malá Strana, Old and New Town, Josefov, Vyšehrad, Žižkov, Bílá Hora, Zbraslav); Karlštejn and Kutná Hora OUT | eastern_europe |
| Lisbon (`lisbon`) | Lisbon municipality (incl. Belém, Alfama, Ajuda) + Almada (Cristo Rei) + Sintra (Pena, the National Palace, the Moorish castle); Cascais and Setúbal OUT | western_europe |
| Kyiv (`kyiv`) | the city of Kyiv (incl. the Lavra, Babyn Yar, Podil) + Vyshhorod + Bucha, Irpin and Hostomel (the 2022 battle of Kyiv); Chernihiv OUT | eastern_europe |
| Edinburgh (`edinburgh`) | the City of Edinburgh council area (Old and New Town, Leith, Holyrood, Cramond, Portobello, Queensferry) + Rosslyn Chapel + Musselburgh (Pinkie, 1547); Linlithgow OUT | western_europe |
| Kraków (`krakow`) | the city (Wawel, Kazimierz, Podgórze, Płaszów, Nowa Huta, Tyniec) + Wieliczka salt mine; Auschwitz (Oświęcim) OUT | eastern_europe |
| Budapest (`budapest`) | the capital (Buda, Pest, Óbuda with Aquincum, Csepel, Margaret Island) + Gödöllő palace; Szentendre and Visegrád OUT | eastern_europe |
| Barcelona (`barcelona`) | the municipality (incl. Montjuïc, Sarrià, Gràcia, Sant Andreu) + L'Hospitalet + Badalona (Baetulo) + the Colònia Güell; Montserrat OUT | western_europe |
| Alexandria (`alexandria`) | Alexandria governorate (Pharos and Qaitbay, Kom el-Dikka, Montaza, Abu Qir/Canopus, Borg El Arab with Abu Mena); El Alamein OUT | north_africa |
| Carthage–Tunis (`tunis`) | Greater Tunis: Tunis, Ariana, Ben Arous and Manouba governorates (Carthage, La Goulette, Sidi Bou Said, La Marsa, Le Bardo); Utica and Kairouan OUT | north_africa |
| Cape Town (`cape_town`) | the City of Cape Town metro (Table Mountain, the Castle, Bo-Kaap, District Six, Robben Island, Simon's Town, Khayelitsha, Cape Point); Stellenbosch and Paarl OUT | subsaharan_africa |
| Zanzibar (`zanzibar`) | Unguja island (Stone Town, Ng'ambo, Mtoni and Maruhubi palaces, Kizimkazi); Pemba OUT | subsaharan_africa |
| Mombasa (`mombasa`) | Mombasa county (the island with Old Town and Fort Jesus, Kilindini, Kisauni, Likoni, Changamwe); Malindi and Gedi OUT | subsaharan_africa |
| Rio de Janeiro (`rio_de_janeiro`) | the municipality + Niterói; Petrópolis OUT | latin_america |
| Philadelphia (`philadelphia`) | Philadelphia city-county (incl. Germantown, the Navy Yard, Fairmount Park); Camden, Valley Forge and Brandywine OUT | north_america |
| Cusco (`cusco`) | Cusco province (city, Sacsayhuamán, Qenqo, Tambomachay) + the Sacred Valley (Pisac, Ollantaytambo, Chinchero, Moray) and Machu Picchu | latin_america |
| Montreal (`montreal`) | the Island of Montreal (all its municipalities) + Laval + Longueuil + Kahnawake (Mercier bridge, 1990); Oka OUT | north_america |
| Washington (`washington`) | the District of Columbia + Arlington County (Pentagon, the National Cemetery) and Alexandria, Virginia; Mount Vernon and Annapolis OUT | north_america |
| Nanjing (`nanjing`) | Nanjing prefecture-level city (Purple Mountain, the Ming tomb, Sun Yat-sen Mausoleum, Qixia, Jiangning) | east_asia |
| Hangzhou (`hangzhou`) | Hangzhou prefecture-level city (West Lake, Lingyin, the Liangzhu site in Yuhang, Xiaoshan, the Grand Canal terminus) | east_asia |
| Hong Kong (`hong_kong`) | the SAR (Hong Kong Island, Kowloon, the New Territories, Lantau); Macau and Shenzhen OUT | east_asia |
| Kathmandu (`kathmandu`) | the whole Kathmandu Valley: Kathmandu, Patan, Bhaktapur, Kirtipur, Swayambhu, Boudhanath, Pashupatinath, Changu Narayan | south_asia |
| Yangon (`yangon`) | Yangon city (Shwedagon, Sule, Botataung, Insein) + Thanlyin (Syriam) + Dala; Bago OUT | southeast_asia |
| Melbourne (`melbourne`) | Greater Melbourne (31 LGAs, Port Phillip shore, Williamstown, the Dandenongs); Geelong and Ballarat OUT | oceania |

Group C rules added 2026-12-03 (Claude, from the Group B picks): treaty signings, summits and church councils
held in the area are cards (what they decided is OUT); the arrival of a seat of government is a card (Kyiv
1934); coups and uprisings fought in the city are cards (Lisbon 1974–75); proclamations and laws for the
nation are OUT (Kyiv's Universals).

Court OUT rule: Washington is the US federal seat (acts for the nation OUT, the city IN); likewise the seats of
Prague, Lisbon, Kyiv, Edinburgh (to 1707), Kraków (to 1596), Budapest, Nanjing, Hangzhou (1127–1276), Rio
(1763–1960), Philadelphia (1790–1800), Kathmandu, Yangon (to 2005) and Melbourne (1901–1927).

### Group C eras (approved 2026-12-03)

Budgets as before: first era 25–35 searches, later eras 45. 25 cities, 158 eras.

- **Florence (`florence`)**: `pre1115`, `1115_1433`, `1434_1569`, `1570_1864`, `1865_1944`, `1945_present`
- **Amsterdam (`amsterdam`)**: `pre1275`, `1275_1577`, `1578_1794`, `1795_1944`, `1945_present`
- **Prague (`prague`)**: `pre1306`, `1306_1436`, `1437_1619`, `1620_1847`, `1848_1938`, `1939_1989`, `1990_present`
- **Lisbon (`lisbon`)**: `pre1147`, `1147_1414`, `1415_1579`, `1580_1754`, `1755_1909`, `1910_1973`, `1974_present`
- **Kyiv (`kyiv`)**: `pre882`, `882_1239`, `1240_1666`, `1667_1916`, `1917_1940`, `1941_1990`, `1991_present`
- **Edinburgh (`edinburgh`)**: `pre1124`, `1124_1436`, `1437_1602`, `1603_1706`, `1707_1832`, `1833_1945`, `1946_present`
- **Kraków (`krakow`)**: `pre1038`, `1038_1385`, `1386_1595`, `1596_1845`, `1846_1938`, `1939_1989`, `1990_present`
- **Budapest (`budapest`)**: `pre896`, `896_1540`, `1541_1685`, `1686_1872`, `1873_1944`, `1945_1989`, `1990_present`
- **Barcelona (`barcelona`)**: `pre801`, `801_1136`, `1137_1713`, `1714_1887`, `1888_1939`, `1940_1975`, `1976_present`
- **Alexandria (`alexandria`)**: `pre331bce`, `331bce_31bce`, `30bce_640`, `641_1797`, `1798_1881`, `1882_1951`, `1952_present`
- **Carthage–Tunis (`tunis`)**: `pre146bce`, `146bce_697`, `698_1573`, `1574_1880`, `1881_1955`, `1956_present`
- **Cape Town (`cape_town`)**: `pre1652`, `1652_1805`, `1806_1909`, `1910_1947`, `1948_1993`, `1994_present`
- **Zanzibar (`zanzibar`)**: `pre1503`, `1503_1831`, `1832_1889`, `1890_1963`, `1964_present`
- **Mombasa (`mombasa`)**: `pre1498`, `1498_1698`, `1699_1836`, `1837_1894`, `1895_1962`, `1963_present`
- **Rio de Janeiro (`rio_de_janeiro`)**: `pre1565`, `1565_1762`, `1763_1807`, `1808_1888`, `1889_1959`, `1960_present`
- **Philadelphia (`philadelphia`)**: `pre1682`, `1682_1773`, `1774_1800`, `1801_1875`, `1876_1945`, `1946_present`
- **Cusco (`cusco`)**: `pre1438`, `1438_1532`, `1533_1780`, `1781_1949`, `1950_present`
- **Montreal (`montreal`)**: `pre1642`, `1642_1759`, `1760_1849`, `1850_1913`, `1914_1966`, `1967_present`
- **Washington (`washington`)**: `pre1790`, `1790_1860`, `1861_1900`, `1901_1945`, `1946_1999`, `2000_present`
- **Nanjing (`nanjing`)**: `pre229`, `229_588`, `589_1355`, `1356_1420`, `1421_1852`, `1853_1926`, `1927_1948`, `1949_present`
- **Hangzhou (`hangzhou`)**: `pre589`, `589_906`, `907_1126`, `1127_1275`, `1276_1860`, `1861_1948`, `1949_present`
- **Hong Kong (`hong_kong`)**: `pre1841`, `1841_1940`, `1941_1966`, `1967_1996`, `1997_present`
- **Kathmandu (`kathmandu`)**: `pre879`, `879_1481`, `1482_1767`, `1768_1845`, `1846_1950`, `1951_2007`, `2008_present`
- **Yangon (`yangon`)**: `pre1755`, `1755_1851`, `1852_1941`, `1942_1961`, `1962_2005`, `2006_present`
- **Melbourne (`melbourne`)**: `pre1835`, `1835_1850`, `1851_1900`, `1901_1927`, `1928_1955`, `1956_present`

Era breaks, one line each: Florence — the commune (1115), Cosimo's return (1434), the grand duchy (1569),
capital of Italy (1865), liberation (1944). Amsterdam — the toll privilege (1275), the Alteration (1578), the
Batavian Republic (1795), liberation (1945). Prague — the Přemyslids end (1306), Sigismund and the end of the
Hussite wars (1436), White Mountain (1620), 1848, Munich and occupation (1939), the Velvet Revolution (1989).
Lisbon — the reconquest (1147), Ceuta (1415), the Iberian Union (1580), the earthquake (1755), the republic
(1910), the Carnation Revolution (1974). Kyiv — Oleg (882), the Mongol sack (1240), Andrusovo (1667), the
revolution (1917), the German occupation (1941), independence (1991). Edinburgh — David I's burgh (c. 1124),
the capital (1437), the Union of the Crowns (1603), the Union (1707), Reform (1832/33), the Festival (1947).
Kraków — the capital (c. 1038), the Jagiellonian union (1386), the court to Warsaw (1596), the 1846 uprising,
the German occupation (1939), 1989/90. Budapest — the Magyar arrival (896), Ottoman Buda (1541), recapture
(1686), unification (1873), the siege (1944–45, edge), 1989/90. Barcelona — the Frankish conquest (801), the
union with Aragon (1137), the 1714 siege, the 1888 Exposition, Franco (1939/40), the transition (1976).
Alexandria — the founding (331 BCE), Roman Egypt (30 BCE), the Arab conquest (641), Napoleon (1798), the
bombardment (1882), the revolution (1952). Tunis — Carthage destroyed (146 BCE), the Arab destruction (698),
the Ottoman conquest (1574), the protectorate (1881), independence (1956). Cape Town — the VOC fort (1652),
the British (1806), the Union (1910), apartheid (1948), democracy (1994). Zanzibar — the Portuguese (1503),
Said's capital (1832), the British protectorate (1890), the revolution (1964). Mombasa — da Gama (1498), the fall of Fort Jesus to Oman
(1698), the Busaidi take it from the Mazrui (1837), the British protectorate (1895), independence (1963). Rio — the founding (1565), the
viceregal capital (1763), the court arrives (1808), the republic (1889), Brasília (1960). Philadelphia — Penn
(1682), the First Congress (1774), the capital leaves (1800), the Centennial (1876), post-war. Cusco —
Pachacuti (1438), the Spanish (1533), Túpac Amaru II executed in the plaza (1781), the earthquake (1950).
Montreal — Ville-Marie (1642), the capitulation (1760), the parliament burned (1849), the war (1914), Expo 67.
Washington — the Residence Act (1790), the Civil War (1861), the McMillan Plan (1901), post-war, 2000.
Nanjing — the Wu capital (229), the Sui sack (589), Zhu Yuanzhang (1356), the court to Beijing (1421), the
Taiping capital (1853), the Nationalist capital (1927), 1949. Hangzhou — the Sui (589), Wuyue (907), Lin'an
(1127), the Yuan (1276), the Taiping sack (1861), 1949. Hong Kong — the British (1841), the Japanese (1941),
the 1967 riots, the handover (1997). Kathmandu — Nepal Sambat (879), the three kingdoms (1482), the Gorkha
conquest (1768), the Kot massacre (1846), 1951, the republic (2008). Yangon — Alaungpaya (1755), the second
war (1852), the Japanese (1942), the coup (1962), the capital moves (2005/06). Melbourne — Batman's treaty
(1835), the gold rush and separation (1851), the federal capital (1901), Canberra (1927), the Olympics (1956).

### Group D areas (decided 2026-12-03)

The GaWC Alpha tier and the former giants. Several business hubs have a thin city history: few eras.
User choices 2026-12-03: Córdoba in Spain; Brussels with Waterloo; Stockholm with Birka; Patna with Nalanda and
Vaishali; Houston with Galveston; Milan with Monza, Munich with Dachau, Dhaka with Savar and Sonargaon, San
Francisco with Oakland and Berkeley kept; Shenzhen kept with 3 eras.

| City | Area | Region |
|---|---|---|
| Dubai (`dubai`) | Dubai emirate (Deira, Bur Dubai with Al Fahidi, the Creek, Jumeirah, Downtown, Jebel Ali); Hatta and Sharjah OUT | west_asia |
| Milan (`milan`) | the Metropolitan City of Milan + Monza (the Iron Crown, the royal villa, Umberto I's assassination); Pavia and Como OUT | western_europe |
| Toronto (`toronto`) | the City of Toronto (old Toronto, York, North York, Scarborough, Etobicoke, East York, the Islands) + Pearson airport; Mississauga OUT | north_america |
| Frankfurt (`frankfurt`) | the city (Römer, the Paulskirche, Höchst, Sachsenhausen, the airport); Mainz, Wiesbaden and Offenbach OUT | western_europe |
| Warsaw (`warsaw`) | the capital city (Old and New Town, the Royal Castle, Praga, Wilanów, Żoliborz, Wola, Muranów with the ghetto); Modlin OUT | eastern_europe |
| Guangzhou (`guangzhou`) | the prefecture-level city (Huangpu/Whampoa, Shamian, Panyu, Baiyun, the Nanyue king's tomb); Foshan and Macau OUT | east_asia |
| Kuala Lumpur (`kuala_lumpur`) | the Federal Territory + Putrajaya + Batu Caves; Klang and Petaling Jaya OUT | southeast_asia |
| Luxembourg (`luxembourg`) | Luxembourg City (the fortress, the Bock casemates, Grund, Kirchberg with the EU institutions); the rest of the Grand Duchy OUT | western_europe |
| Taipei (`taipei`) | Taipei City + Tamsui (Fort San Domingo) + Banqiao; Keelung OUT | east_asia |
| Shenzhen (`shenzhen`) | the city (Nantou old town, Dapeng fortress, Shekou, Luohu, Futian, Bao'an); Hong Kong OUT | east_asia |
| Brussels (`brussels`) | the Brussels-Capital Region (19 communes incl. Laeken) + Tervuren + Waterloo (the battlefield, the Lion's Mound, Wellington's HQ) | western_europe |
| Zurich (`zurich`) | the city (incl. Oerlikon, Altstetten) + Kloten airport; Winterthur OUT | western_europe |
| San Francisco (`san_francisco`) | the city-county (incl. Alcatraz, the Presidio) + Oakland + Berkeley; Silicon Valley and Marin OUT | north_america |
| Riyadh (`riyadh`) | Riyadh city + Diriyah (at-Turaif); Kharj OUT | west_asia |
| Santiago (`santiago`) | Greater Santiago (the 32 communes of Santiago province + Puente Alto and San Bernardo); Valparaíso OUT | latin_america |
| Düsseldorf (`dusseldorf`) | the city (Altstadt, Kaiserswerth, Benrath palace, the Medienhafen); Neuss and Duisburg OUT | western_europe |
| Stockholm (`stockholm`) | Stockholm municipality + Solna + Ekerö with Drottningholm and Birka (Björkö, Adelsö); Sigtuna and Uppsala OUT | western_europe |
| Munich (`munich`) | the city (Nymphenburg, the Residenz, Schwabing, the Olympic Park) + Dachau (the camp memorial) + Oberschleissheim; Freising OUT | western_europe |
| Dublin (`dublin`) | County Dublin (Dublin city, Dún Laoghaire–Rathdown, Fingal, South Dublin: Howth, Clontarf, Tallaght, Kilmainham); Bray OUT | western_europe |
| Houston (`houston`) | the City of Houston + Harris County (Pasadena, Baytown, the San Jacinto battlefield, the Johnson Space Center at Clear Lake) + Galveston island (the port, the 1900 hurricane, Juneteenth 1865) | north_america |
| Dhaka (`dhaka`) | Dhaka district (Old Dhaka, Lalbagh fort, Ramna, Dhanmondi, Gulshan) + Savar (the national memorial, Rana Plaza) + Sonargaon; Narayanganj city OUT | south_asia |
| Kaifeng (`kaifeng`) | the prefecture-level city (Song Bianjing, the Iron Pagoda, Daxiangguo Temple, the Dragon Pavilion, the Jewish community site); Zhengzhou OUT | east_asia |
| Córdoba (`cordoba`) | the Spanish municipality (the Mezquita, the Alcázar, the Roman bridge, the Juderia, Medina Azahara); Seville and Córdoba, Argentina OUT | western_europe |
| Patna (`patna`) | Patna district (Pataliputra at Kumhrar, Agam Kuan, Patna Sahib, Danapur, Golghar) + Vaishali + Nalanda (the Mahavihara); Rajgir and Bodh Gaya OUT | south_asia |
| New Orleans (`new_orleans`) | Orleans and Jefferson Parishes + the Chalmette battlefield + the river parishes (the German Coast, the river-road plantations, Donaldsonville) + Baton Rouge (East Baton Rouge Parish); the Mississippi mouth, Lafayette and the Gulf Coast OUT | north_america |
| Seattle (`seattle`) | King County + Everett and Mukilteo + Tacoma + Bainbridge and Blake Islands; Olympia, Bremerton and Fort Nisqually's old site at DuPont OUT | north_america |

New Orleans and Seattle were added by the user 2026-12-21; the user approved the eras that day
and widened both areas (New Orleans with the river parishes and Baton Rouge; Seattle with Everett, Tacoma and Bainbridge).

Court OUT rule applies to each seat of government: Warsaw (from 1596), Luxembourg, Taipei (from 1949), Brussels,
Riyadh, Santiago, Stockholm, Munich (Bavaria), Dublin, Dhaka (from 1947/1971), Kaifeng (Northern Song),
Córdoba (the Umayyads), Patna (the Mauryas and Guptas), Guangzhou (Nanyue, Southern Han), Kuala Lumpur, Milan
(the Western Roman court 286–402, the Visconti and Sforza dukes). The EU institutions in Brussels and
Luxembourg: acts for the Union OUT, their buildings and summits held in the city IN.

### Group D eras (proposed by Claude 2026-12-03, approved by the user 2026-12-19)

Budgets as before: first era 25–35 searches, later eras 45. 26 cities, 143 eras.

- **Dubai (`dubai`)**: `pre1833`, `1833_1965`, `1966_1999`, `2000_present`
- **Milan (`milan`)**: `pre1162`, `1162_1534`, `1535_1795`, `1796_1858`, `1859_1944`, `1945_present`
- **Toronto (`toronto`)**: `pre1793`, `1793_1866`, `1867_1953`, `1954_1997`, `1998_present`
- **Frankfurt (`frankfurt`)**: `pre1152`, `1152_1805`, `1806_1866`, `1867_1932`, `1933_1948`, `1949_present`
- **Warsaw (`warsaw`)**: `pre1596`, `1596_1794`, `1795_1914`, `1915_1938`, `1939_1945`, `1946_1989`, `1990_present`
- **Guangzhou (`guangzhou`)**: `pre214bce`, `214bce_970`, `971_1756`, `1757_1910`, `1911_1948`, `1949_present`
- **Kuala Lumpur (`kuala_lumpur`)**: `pre1857`, `1857_1895`, `1896_1956`, `1957_1997`, `1998_present`
- **Luxembourg (`luxembourg`)**: `pre963`, `963_1683`, `1684_1866`, `1867_1944`, `1945_present`
- **Taipei (`taipei`)**: `pre1709`, `1709_1874`, `1875_1944`, `1945_1986`, `1987_present`
- **Shenzhen (`shenzhen`)**: `pre1979`, `1979_1999`, `2000_present`
- **Brussels (`brussels`)**: `pre1229`, `1229_1530`, `1531_1794`, `1795_1829`, `1830_1913`, `1914_1957`, `1958_present`
- **Zurich (`zurich`)**: `pre1218`, `1218_1518`, `1519_1797`, `1798_1892`, `1893_1945`, `1946_present`
- **San Francisco (`san_francisco`)**: `pre1776`, `1776_1847`, `1848_1905`, `1906_1945`, `1946_1979`, `1980_present`
- **Riyadh (`riyadh`)**: `pre1744`, `1744_1901`, `1902_1952`, `1953_present`
- **Santiago (`santiago`)**: `pre1541`, `1541_1809`, `1810_1890`, `1891_1972`, `1973_1989`, `1990_present`
- **Düsseldorf (`dusseldorf`)**: `pre1288`, `1288_1805`, `1806_1918`, `1919_1945`, `1946_present`
- **Stockholm (`stockholm`)**: `pre1252`, `1252_1520`, `1521_1717`, `1718_1849`, `1850_1945`, `1946_present`
- **Munich (`munich`)**: `pre1158`, `1158_1505`, `1506_1805`, `1806_1918`, `1919_1945`, `1946_present`
- **Dublin (`dublin`)**: `pre841`, `841_1169`, `1170_1648`, `1649_1800`, `1801_1912`, `1913_1922`, `1923_present`
- **Houston (`houston`)**: `pre1836`, `1836_1900`, `1901_1945`, `1946_present`
- **Dhaka (`dhaka`)**: `pre1608`, `1608_1764`, `1765_1904`, `1905_1946`, `1947_1970`, `1971_present`
- **Kaifeng (`kaifeng`)**: `pre907`, `907_1126`, `1127_1641`, `1642_1948`, `1949_present`
- **Córdoba (`cordoba`)**: `pre711`, `711_1030`, `1031_1235`, `1236_1807`, `1808_present`
- **Patna (`patna`)**: `pre185bce`, `185bce_1540`, `1541_1764`, `1765_1911`, `1912_1946`, `1947_present`
- **New Orleans (`new_orleans`)** (added 2026-12-21): `pre1718`, `1718_1802`, `1803_1861`, `1862_1916`, `1917_1964`, `1965_present`
- **Seattle (`seattle`)** (added 2026-12-21): `pre1851`, `1851_1888`, `1889_1918`, `1919_1961`, `1962_1998`, `1999_present`

Era breaks: Dubai — the Maktoum settle (1833), oil (1966), 2000. Milan — Barbarossa's destruction (1162), Spain
(1535), Napoleon (1796), Magenta and Italy (1859), Piazzale Loreto (1945). Toronto — York founded (1793),
Confederation (1867), Metro (1954), amalgamation (1998). Frankfurt — the imperial elections (1152), the free
city ends (1806), Prussia (1866/67), the Nazis (1933), the Bonn decision (1949). Warsaw — the court arrives
(1596), the third partition (1795), the German occupation (1915), 1939, 1946, 1989/90. Guangzhou — the Qin
conquest (214 BCE), the Song take the Southern Han (971), the Canton System (1757), Huanghuagang (1911), 1949.
Kuala Lumpur — the tin miners (1857), the FMS capital (1896), Merdeka (1957), the Petronas towers (1998).
Luxembourg — Siegfried's castle (963), the French siege (1684), the Treaty of London (1867), liberation (1944/45).
Taipei — the Han settlement (1709), the prefecture (1875), the ROC (1945), the end of martial law (1987).
Shenzhen — the SEZ (1979/80), 2000. Brussels — the charter (1229), Charles V's court (1531), the French (1795),
the revolution (1830), the German occupation (1914), Expo 58. Zurich — imperial freedom (1218), Zwingli (1519),
the Helvetic Republic (1798), Greater Zurich (1893), post-war. San Francisco — the mission and presidio
(1776), the gold rush (1848), the earthquake (1906), post-war, 1980. Riyadh — the Diriyah pact (1744), Ibn
Saud takes Riyadh (1902), the ministries move (1953). Santiago — Valdivia (1541), the junta (1810), the 1891
civil war, the coup (1973), 1990. Düsseldorf — town rights (1288), the French and Prussians (1806), 1919,
1946 (state capital). Stockholm — Birger Jarl (1252), the Bloodbath (1520), the Great Power era to 1718, 1850,
post-war. Munich — Henry the Lion (1158), the capital (1506), the kingdom (1806), 1919, post-war. Dublin — the
Viking longphort (841), the Normans (1170), Cromwell (1649), the Union (1801), the Lockout (1913), the Free
State (1923). Houston — the founding (1836), Spindletop and the ship channel (1901), post-war. Dhaka — the
Mughal capital (1608/10), the Company diwani (1765), the partition capital (1905), Pakistan (1947),
Bangladesh (1971). Kaifeng — the Later Liang (907), the Jingkang sack (1127), the 1642 flood, 1949. Córdoba —
the Umayyads (711), the caliphate ends (1031), Castile (1236), the French sack (1808). Patna — the Mauryas end
(185 BCE), Sher Shah's refounding (1541), Buxar (1764), the Bihar capital (1912), 1947. New Orleans — the founding (1718), the transfers
(1803), the Union capture (1862), Storyville closes (1917), Betsy (1965). Seattle — Alki (1851), the Great Fire
(1889), the general strike (1919), the world's fair (1962), the WTO protests (1999).

### Group E cities (chosen by the user 2026-12-24; areas and eras approved by the user the same day)

Source of the list: a survey of reference books (Norwich, *The Great Cities in History* and *Cities That Shaped the Ancient World*; Hall, *Cities in
Civilization*: contents read in full; DK *Great Cities*, Bosworth, Dumper and Stanley, Wilson: partial contents only), Wikipedia's list of the largest cities in history, and Claude's own
additions. The user took all of them. Living cities come first; ruins are grouped by region, one timeline per group.

| City | Area | Region | From |
|---|---|---|---|
| Copenhagen (`copenhagen`) | Copenhagen and Frederiksberg municipalities + Amager with Kastrup airport and Dragør + Kongens Lyngby; Roskilde, Helsingør and Malmö OUT | western_europe | Norwich |
| Palermo (`palermo`) | the comune of Palermo + Monreale + Bagheria and Solunto; Cefalù and Agrigento OUT | western_europe | Norwich |
| Lübeck (`lubeck`) | the Hanseatic city with Travemünde and Old Lübeck (Alt Lübeck); Hamburg and Ratzeburg OUT | western_europe | Norwich, Wilson |
| Manchester (`manchester`) | Greater Manchester (Manchester, Salford, Stockport, Bolton, Oldham, Rochdale, Wigan …); Liverpool OUT | western_europe | Hall |
| Glasgow (`glasgow`) | the City of Glasgow + Clydebank, Paisley, Rutherglen and Govan; Greenock OUT | western_europe | Hall |
| Detroit (`detroit`) | Wayne, Oakland and Macomb counties (Dearborn, Highland Park, Hamtramck, Pontiac, Warren); Windsor, Flint and Ann Arbor OUT | north_america | Hall |
| Memphis, Tennessee (`memphis_tennessee`) | Shelby County; Fort Pillow and the Mississippi and Arkansas suburbs OUT | north_america | Hall |
| Agra (`agra`) | Agra district (the fort, the Taj Mahal, Sikandra) + Fatehpur Sikri; Mathura OUT | south_asia | Norwich |
| Mecca (`mecca`) | Mecca city with Mina, Muzdalifah, Arafat and Hudaybiyyah; Jeddah, Ta'if and Medina OUT | west_asia | Norwich |
| Aleppo (`aleppo`) | Aleppo city and its suburbs; Ain Dara and the Dead Cities OUT | west_asia | Dumper and Stanley |
| Fez (`fez`) | the city (Fes el-Bali, Fes el-Jdid, the Mellah, the Ville Nouvelle); Volubilis, Moulay Idriss and Meknes OUT | north_africa | largest cities |
| Luoyang (`luoyang`) | Luoyang prefecture-level city (Erlitou, Yanshi, Mangshan, Longmen, the White Horse Temple); Shaolin (Dengfeng) OUT | east_asia | largest cities |
| Luxor (`luxor`) | Luxor governorate (Karnak, the west bank with the Valley of the Kings, Medinet Habu, Armant, Esna) + Amarna as a named exception; Dendera and Edfu OUT | north_africa | Norwich |
| Trier (`trier`) | the city with Pfalzel, Igel and St Matthias; Luxembourg OUT | western_europe | Norwich |
| Naples (`naples`) | the Metropolitan City of Naples (Vesuvius, Pompeii, Herculaneum, Pozzuoli, Cumae, Baiae, Capri, Ischia); Caserta, Salerno and Paestum OUT | western_europe | Claude; Pompeii: Norwich |
| Hamburg (`hamburg`) | the city-state (Altona, Harburg, Wandsbek, Neuengamme, Finkenwerder); Neuwerk OUT | western_europe | Claude |
| Genoa (`genoa`) | the comune of Genoa (Sampierdarena, Sestri, Nervi, Pegli); Portofino and the colonies OUT | western_europe | Claude |
| Seville (`seville`) | the municipality + Santiponce (Italica) + Camas (the Carambolo treasure); Carmona, Cádiz and Córdoba OUT | western_europe | Claude |
| Granada (`granada`) | the municipality (the Alhambra, the Albaicín, Sacromonte) + Santa Fe + Víznar and Alfacar (the 1936 shootings) | western_europe | Claude |
| Tabriz (`tabriz`) | Tabriz county (the Ark, the Blue Mosque, the bazaar, Rab'-e Rashidi, Shanb-e Ghazan); Maragheh, Soltaniyeh and Ardabil OUT | west_asia | Claude |
| Bukhara (`bukhara`) | the city + Varakhsha, Paykend, Vobkent and Gijduvan (the oasis); Samarkand OUT | central_asia | Claude |
| Karachi (`karachi`) | Karachi Division (with Manora, Bhambore/Banbhore as a named exception, Chaukhandi); Thatta and Hyderabad OUT | south_asia | Claude |
| Ho Chi Minh City (`ho_chi_minh_city`) | the city in its limits before the 2025 merger (Saigon, Chợ Lớn, Gia Định, Củ Chi, Cần Giờ); Biên Hòa and Vũng Tàu OUT | southeast_asia | Claude |
| Salvador (`salvador`) | the municipality (incl. Itaparica as a named exception); the Recôncavo towns OUT | latin_america | Claude |
| Bogotá (`bogota`) | the Capital District + Soacha; Guatavita, Zipaquirá and Chía OUT | latin_america | Claude |
| Nairobi (`nairobi`) | Nairobi County (incl. Karen, Langata, Kibera, the national park) + Kikuyu town; Thika and Limuru OUT | subsaharan_africa | Claude |
| Aden (`aden`) | Aden governorate (Crater, Ma'alla, Tawahi, Little Aden, Sheikh Othman); Lahij OUT | west_asia | Dumper and Stanley |
| Baku (`baku`) | Baku and the Absheron peninsula (Icherisheher, Bibi-Heybat, Ateshgah, Balakhani, Sumgait) + Gobustan rock art | west_asia | Dumper and Stanley |
| Benin City (`benin_city`) | the city with the Iya (walls and moats) and Gwato/Ughoton, its port; Lagos OUT | subsaharan_africa | Norwich |

| Ruins, by region | Sites | Region |
|---|---|---|
| Mesopotamian cities (`mesopotamia`) | Uruk, Ur, Eridu, Nippur, Girsu/Lagash, Babylon, Assur, Nimrud, Nineveh | west_asia |
| Aegean and Anatolian cities (`aegean_anatolia`) | Knossos, Mycenae, Çatalhöyük, Hattusa, Troy, Ephesus, Pergamum | eastern_europe + west_asia |
| Caravan cities and Persian capitals (`petra_palmyra_persepolis`) | Petra, Palmyra, Persepolis, Pasargadae | west_asia |
| Greek and Roman provincial cities (`greek_roman_provinces`) | Akragas (Agrigento), Paestum, Nîmes with the Pont du Gard, Leptis Magna | western_europe + north_africa |
| Nubia and Aksum (`meroe_aksum`) | Kerma, Napata, Meroë, Aksum | north_africa + subsaharan_africa |
| Mesoamerican cities (`mesoamerica`) | La Venta, San Lorenzo, Monte Albán, Tikal, Palenque, Calakmul, Copán, Chichén Itzá | latin_america |
| Caral and the Peruvian coast (`caral`) | Caral-Supe, Chan Chan, Moche | latin_america |
| South Asian ruined cities (`south_asia_ruins`) | Mohenjo-daro, Harappa, Anuradhapura, Polonnaruwa, Hampi (Vijayanagara) | south_asia |
| Angkor and Ayutthaya (`angkor_ayutthaya`) | Angkor with Hariharalaya and Koh Ker, Ayutthaya | southeast_asia |
| Early Chinese capitals (`linzi_anyang`) | Linzi, Anyang (Yinxu) | east_asia |
| Merv (`merv`) | Erk Kala, Gyaur Kala, Sultan Kala, Bayramaly | central_asia |

Rules for the ruins: a card is an event at the site (a building, a siege, a sack, a named king's work at the site, a dated inscription, the discovery and digs, damage and conservation); wars and laws of the
state are OUT. The world grid holds many of these events (Mecca, Babylon, Aleppo, Fez, Tikal, Aksum, Ayutthaya, Saigon most of all): `world_refs`, not cards. A date by one named chronology (middle
chronology for the Bronze Age Near East, the GMT correlation for the Maya); the event text names the site, because the file holds several.

Court OUT rule applies to each seat of government: Copenhagen, Palermo (the Muslim emirs, the Norman kings, the viceroys), Agra (the Lodis and Mughals), Mecca (the Sharifs' acts outside the city, the Saudi state), Aleppo
(Hamdanids, Zengids, Ayyubids), Fez (Idrisids, Marinids, Wattasids, Alaouites), Luoyang (all dynasties), Luxor (the pharaohs), Trier (the Tetrarchs, the electors), Naples (the kingdom), Granada (Zirids, Nasrids), Tabriz
(Ilkhanids, Qara Qoyunlu, Aq Qoyunlu, Safavids), Bukhara (Samanids, the khans and emirs), Karachi (1947–1959), Ho Chi Minh City (Cochinchina, South Vietnam), Salvador (to 1763), Bogotá, Nairobi (from 1905), Aden (South Yemen; the government from
2015), Baku, Benin City (the Obas: works in the city IN). Lübeck, Hamburg and Genoa as city-states: city government IN, wars and colonies elsewhere OUT.

### Group E eras (approved 2026-12-24)

- **Copenhagen (`copenhagen`)**: `pre1167`, `1167_1535`, `1536_1727`, `1728_1848`, `1849_1944`, `1945_present`
- **Palermo (`palermo`)**: `pre831`, `831_1071`, `1072_1281`, `1282_1733`, `1734_1859`, `1860_1945`, `1946_present`
- **Lübeck (`lubeck`)**: `pre1143`, `1143_1225`, `1226_1529`, `1530_1805`, `1806_1936`, `1937_present`
- **Manchester (`manchester`)**: `pre1301`, `1301_1760`, `1761_1837`, `1838_1893`, `1894_1945`, `1946_present`
- **Glasgow (`glasgow`)**: `pre1175`, `1175_1706`, `1707_1811`, `1812_1887`, `1888_1945`, `1946_present`
- **Detroit (`detroit`)**: `pre1701`, `1701_1804`, `1805_1902`, `1903_1945`, `1946_1973`, `1974_present`
- **Memphis, Tennessee (`memphis_tennessee`)**: `pre1819`, `1819_1877`, `1878_1947`, `1948_1977`, `1978_present`
- **Agra (`agra`)**: `pre1504`, `1504_1647`, `1648_1802`, `1803_1946`, `1947_present`
- **Mecca (`mecca`)**: `pre610`, `610_692`, `693_1516`, `1517_1802`, `1803_1923`, `1924_present`
- **Aleppo (`aleppo`)**: `pre333bce`, `333bce_636`, `637_1259`, `1260_1515`, `1516_1919`, `1920_2010`, `2011_present`
- **Fez (`fez`)**: `789_1068`, `1069_1275`, `1276_1548`, `1549_1911`, `1912_present`
- **Luoyang (`luoyang`)**: `pre770bce`, `770bce_24`, `25_493`, `494_617`, `618_906`, `907_1948`, `1949_present`
- **Luxor (`luxor`)**: `pre1550bce`, `1550bce_1070bce`, `1069bce_31bce`, `30bce_1797`, `1798_1921`, `1922_present`
- **Trier (`trier`)**: `pre286`, `286_485`, `486_1306`, `1307_1793`, `1794_present`
- **Naples (`naples`)**: `pre79`, `79_1138`, `1139_1502`, `1503_1733`, `1734_1860`, `1861_1945`, `1946_present`
- **Hamburg (`hamburg`)**: `pre1189`, `1189_1528`, `1529_1805`, `1806_1870`, `1871_1932`, `1933_1945`, `1946_present`
- **Genoa (`genoa`)**: `pre1099`, `1099_1338`, `1339_1527`, `1528_1796`, `1797_1914`, `1915_present`
- **Seville (`seville`)**: `pre712`, `712_1247`, `1248_1502`, `1503_1716`, `1717_1928`, `1929_present`
- **Granada (`granada`)**: `pre1013`, `1013_1237`, `1238_1491`, `1492_1807`, `1808_present`
- **Tabriz (`tabriz`)**: `pre1265`, `1265_1500`, `1501_1779`, `1780_1904`, `1905_present`
- **Bukhara (`bukhara`)**: `pre709`, `709_1219`, `1220_1499`, `1500_1867`, `1868_1919`, `1920_present`
- **Karachi (`karachi`)**: `pre1839`, `1839_1946`, `1947_1978`, `1979_present`
- **Ho Chi Minh City (`ho_chi_minh_city`)**: `pre1859`, `1859_1944`, `1945_1975`, `1976_present`
- **Salvador (`salvador`)**: `pre1549`, `1549_1762`, `1763_1888`, `1889_present`
- **Bogotá (`bogota`)**: `pre1538`, `1538_1809`, `1810_1947`, `1948_present`
- **Nairobi (`nairobi`)**: `pre1899`, `1899_1962`, `1963_present`
- **Aden (`aden`)**: `pre1839`, `1839_1966`, `1967_present`
- **Baku (`baku`)**: `pre1806`, `1806_1919`, `1920_1990`, `1991_present`
- **Benin City (`benin_city`)**: `pre1897`, `1897_present`
- **Mesopotamian cities (`mesopotamia`)**: `pre2334bce`, `2334bce_1595bce`, `1594bce_539bce`, `538bce_present`
- **Aegean and Anatolian cities (`aegean_anatolia`)**: `pre1180bce`, `1180bce_133bce`, `132bce_1869`, `1870_present`
- **Caravan cities and Persian capitals (`petra_palmyra_persepolis`)**: `pre330bce`, `330bce_273`, `274_present`
- **Greek and Roman provincial cities (`greek_roman_provinces`)**: `pre210bce`, `210bce_476`, `477_present`
- **Nubia and Aksum (`meroe_aksum`)**: `pre270bce`, `270bce_350`, `351_present`
- **Mesoamerican cities (`mesoamerica`)**: `pre378`, `378_899`, `900_present`
- **Caral and the Peruvian coast (`caral`)**: `pre1470`, `1470_present`
- **South Asian ruined cities (`south_asia_ruins`)**: `pre993`, `993_1564`, `1565_present`
- **Angkor and Ayutthaya (`angkor_ayutthaya`)**: `pre1351`, `1351_1766`, `1767_present`
- **Early Chinese capitals (`linzi_anyang`)**: `pre221bce`, `221bce_present`
- **Merv (`merv`)**: `pre1221`, `1221_present`

## Cities and eras

### London (2026-11-12)

Area: Greater London, all 32 boroughs and the City.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre43` | before 43 CE (prehistory, Iron Age) | 25 | ~50 |
| `43_409` | Londinium | 25 | ~70 (built: 59) |
| `410_1065` | Saxon Lundenwic to the Conquest | 25 | ~70 |
| `1066_1484` | medieval | 45 | ~150 |
| `1485_1665` | Tudor and Stuart, to the eve of the Great Fire | 45 | ~200 |
| `1666_1836` | Great Fire to Victoria | 45 | ~250 |
| `1837_1913` | Victorian and Edwardian | 45 | ~300 |
| `1914_1944` | the world wars | 45 | ~150 |
| `1945_present` | post-war | 45 | ~250 |

Expected cards are a guide, not a target (capital: many events go to world_refs and out_refs).
The 4 unverified Londinium cards stay (user, 2026-11-19).

### Paris (2026-11-19)

Area: Île-de-France, the whole region (user's choice): Paris, the inner and outer départements,
Saint-Denis, Vincennes, Versailles, Saint-Germain-en-Laye, Fontainebleau. Region: western_europe.

- The OUT rule covers the royal and imperial court wherever it sits in the area: Paris, and
  Versailles while the court lives there (1682–1789). Building a palace, park or basilica is IN;
  royal ceremonies, births, marriages and burials in it (Saint-Denis royal burials) are OUT.
- A BCE era slug uses the `bce` suffix, because a file name cannot start with `-`.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre52bce` | before 52 BCE (prehistory, the Parisii) | 25 | ~40 |
| `52bce_485` | Lutetia (Roman), 52 BCE–485 | 25 | ~60 |
| `486_986` | Merovingian and Carolingian | 25 | ~70 |
| `987_1328` | Capetian | 45 | ~180 |
| `1329_1588` | Valois, Hundred Years' War, Wars of Religion | 45 | ~220 |
| `1589_1788` | Bourbon, to the eve of the Revolution | 45 | ~300 |
| `1789_1851` | Revolution to the Second Republic | 45 | ~280 |
| `1852_1913` | Haussmann, the Commune, Belle Époque | 45 | ~350 |
| `1914_1944` | the world wars | 45 | ~220 |
| `1945_present` | post-war | 45 | ~300 |

Expected cards are a guide, not a target.

### Rome (2026-11-19)

Area: the Metropolitan City of Rome Capital (user's choice): Rome, Ostia and Portus, Tivoli and
Hadrian's Villa, the Castelli Romani and Castel Gandolfo, Veii, Palestrina (Praeneste), Civitavecchia.
Vatican City is inside the area. Region: western_europe.

- Republic (509–27 BCE), user rule: the city is the subject only. Laws of the Senate and assemblies for
  Italy and the provinces, wars, treaties, triumphs for foreign wars and provincial commands are OUT.
  City laws, buildings, roads and aqueducts that start in Rome, fires, floods, riots, street violence
  and murders in the city (the Gracchi, Clodius) are IN.
- Emperors: the OUT rule covers the imperial court (accessions, births, imperial funerals). An emperor's
  building, games, fire relief or city law is IN.
- Holy See and papal acts are OUT unless the city is the subject (papal elections, bulls, councils,
  canonisations OUT; a pope's walls, streets, fountains, aqueducts, a Jubilee's works in Rome IN).
  Building a basilica is IN; a ceremony in it is OUT, as for Paris.
- The traditional dates of the kings and of the founding are legendary (Legendary dates): OUT. Cards for
  the regal period come from archaeology (Latial culture, Forum drainage, the first temples).
- Republican dates known only from an ancient historian (Livy, Dionysius, Plutarch; added 2026-11-21): the
  ancient text, or a standard year-by-year listing of it (attalus.org, Broughton's Magistrates via a
  summary page, a Wikipedia article citing the passage), counts as the source. Use `medium`, keep
  `(traditional date)` in the event for the early Republic (before the Gallic sack), and cite the passage
  (`"Livy 3.44-48 (attalus.org)"`). Such a card is not `unverified`.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre509bce` | prehistory, Latial culture, the regal period | 25 | ~70 |
| `509bce_31bce` | Republic (city-subject only) | 45 | ~220 |
| `30bce_284` | Principate, Augustus to Diocletian | 45 | ~300 |
| `285_800` | late empire, Goths, Byzantines, papal city to Charlemagne | 45 | ~200 |
| `801_1308` | medieval commune, Senate, Saracens, Normans, Jubilee of 1300 | 45 | ~170 |
| `1309_1526` | Avignon, the return, Renaissance popes | 45 | ~220 |
| `1527_1797` | Sack of Rome to the Baroque | 45 | ~300 |
| `1798_1870` | Roman Republics, French rule, Risorgimento | 45 | ~200 |
| `1871_1944` | capital of Italy, Fascism, the war | 45 | ~280 |
| `1945_present` | post-war | 45 | ~300 |

Expected cards are a guide, not a target.

### Istanbul (2026-11-19)

Area: the whole of Istanbul Province, both shores (user's choice): the historic peninsula, Galata and
Pera, the Bosphorus villages, Üsküdar (Chrysopolis), Kadıköy (Chalcedon), the Princes' Islands,
Yarımburgaz, Küçükçekmece, Silivri, Şile. Region: eastern_europe; the grid also files Istanbul events
under west_asia, so Step 0 greps both `eastern_europe_*` and `west_asia_*` cells.

- The OUT rule covers the Roman, Byzantine and Ottoman courts while the city is the capital (330–1922,
  except 1204–1261 for the Byzantine court, when the Latin emperors' court is OUT instead): accessions,
  coronations, imperial births, marriages and funerals, palace coups with no street fighting, laws for
  the empire. An emperor's or sultan's building, water supply, fire relief or city law is IN. Riots,
  sieges, janissary revolts in the streets and massacres are IN (main-stage rule).
- The Ecumenical Patriarchate is treated like the Holy See: councils, synods and patriarchal elections
  are OUT unless the city is the subject. Building a church or mosque is IN; a ceremony in it is OUT.
- After 1923 Ankara is the capital: Istanbul is no longer the seat, so national events that take place
  in the city are IN.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre667bce` | prehistory: Yarımburgaz, Fikirtepe, Yenikapı Neolithic, Bronze Age | 25 | ~50 |
| `667bce_329` | Greek and Roman Byzantion | 25 | ~70 |
| `330_716` | Constantinople to the Arab siege | 45 | ~200 |
| `717_1203` | middle Byzantine | 45 | ~180 |
| `1204_1452` | Latin Empire, the Palaiologan city | 45 | ~150 |
| `1453_1565` | the conquest to Suleiman | 45 | ~220 |
| `1566_1807` | later classical Ottoman, the Tulip Era | 45 | ~250 |
| `1808_1922` | reform, the Tanzimat, the end of the empire | 45 | ~300 |
| `1923_1979` | the Republic, the city after the capital moves | 45 | ~200 |
| `1980_present` | the megacity | 45 | ~250 |

Expected cards are a guide, not a target.

### Cairo (2026-11-19)

Area: Greater Cairo (Cairo and Giza governorates) with Memphis, Saqqara, Dahshur and Abusir (user's
choice): Heliopolis (Iunu), Giza, Old Cairo (Babylon fortress, Fustat), al-Qata'i and al-Askar, Fatimid
al-Qahira, the Citadel, Bulaq, Helwan, Maadi, the Maadi and Omari prehistoric sites, the new cities (6th of
October, New Cairo). Region: north_africa.

- Ancient chronology: use one system for the whole city, the Oxford History of Ancient Egypt (Shaw 2000),
  and write other dates in the source note. A king's date that rests on reign lengths is `approximate`.
  Radiocarbon follows cities.md "Archaeological dates".
- The OUT rule covers the kings' court while Memphis is the capital (Early Dynastic and Old Kingdom,
  about 3000–2181 BCE, and later royal residence periods): accessions, jubilees, royal marriages and
  funerals, decrees for the whole of Egypt, campaigns abroad. Pyramids, temples, tombs, the Apis burials
  at the Serapeum and works for Memphis or Heliopolis are IN. Ptolemaic and Roman Egypt is ruled from
  Alexandria: Memphis and Babylon events are IN; acts of the Alexandrian court are OUT unless the city is
  the subject.
- From 641 the city is the seat of Egypt's government: the Umayyad and Abbasid governors (provincial
  government OUT), the Tulunids, the Ikhshidids, the Fatimid caliphs, the Ayyubids, the Mamluk sultans
  and the Abbasid shadow caliphs (1261–1517), the Ottoman pashas, the khedives, the British agency, the
  kings and the republic. Leave out their accessions, court events, laws for all of Egypt, treaties,
  national elections and national court cases. A ruler's mosque, wall, gate, citadel, canal, hospital,
  market, city law or fire and plague relief is IN.
- Al-Azhar and the Coptic Patriarchate (in the city from the 11th century) are treated like the Holy
  See: fatwas, councils and patriarchal elections are OUT unless the city is the subject. Building a
  mosque, church or monastery is IN; a ceremony in it is OUT.
- Main stage (IN as cards): the Arab siege of Babylon (640–641), the burning of Fustat (1168), plagues
  and famines in the city, the Cairo revolts of 1798 and 1800, the massacre of the Mamluks at the
  Citadel (1811), the 1882 occupation, the 1919 revolution in the streets, the Cairo fire (1952), the
  1977 bread riots, the 1986 conscript riot, attacks in the city, the 2011 Tahrir protests, the 2013
  Rabaa and Nahda sit-ins and their clearing.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre3100bce` | Palaeolithic, Neolithic, Omari, Maadi and Heliopolis cultures | 25 | ~50 |
| `3100bce_2181bce` | Memphis founded, Early Dynastic, Old Kingdom pyramids | 45 | ~150 |
| `2180bce_332bce` | First Intermediate Period to the Late Period | 45 | ~150 |
| `331bce_640` | Ptolemaic, Roman and Byzantine Memphis and Babylon | 45 | ~120 |
| `641_968` | Fustat, al-Askar, al-Qata'i | 45 | ~150 |
| `969_1249` | Fatimid al-Qahira, Ayyubid Cairo | 45 | ~200 |
| `1250_1516` | the Mamluk city | 45 | ~250 |
| `1517_1797` | Ottoman Cairo | 45 | ~180 |
| `1798_1922` | the French, Muhammad Ali, Ismail, the British | 45 | ~250 |
| `1923_present` | the kingdom, the republic, the megacity | 45 | ~250 |

Expected cards are a guide, not a target.

### Beijing (2026-11-20)

Area: Beijing Municipality (user's choice): the old Inner and Outer cities, the Western Hills, the Summer
Palaces, Zhoukoudian (Fangshan), the Ming Tombs (Changping), the Great Wall at Badaling, Mutianyu, Juyongguan
and Simatai, Marco Polo Bridge (Lugou), Tongzhou (the Grand Canal's north end), Miyun, Pinggu, Yanqing.
Region: east_asia.

- Dates: give the CE year of the event itself. A lunar-calendar date late in a Chinese year can fall in
  the next CE year; convert it (policy.md "Date conversion") and write the Chinese date in the source.
- The OUT rule covers each court while the city is its seat: the Liao Southern Capital (938–1122) only
  when the Liao court is there; the Jin court at Zhongdu (1153–1215); the Yuan court at Dadu (1267/1272–
  1368); the Ming court (1421–1644, and the Yongle court at Beiping before 1421 for empire-wide acts);
  the Qing court (1644–1911); the Beiyang government (1912–1928); the People's Republic (from 1949).
  Leave out their accessions, court rituals, imperial examinations, decrees and laws for the whole
  state, Party congresses and plenums, national elections and treaties. A ruler's palace, wall, gate,
  temple, garden, canal, tomb or city plan is IN (the Forbidden City, the Temple of Heaven, the Ming
  Tombs, the Summer Palaces, the 1950s ring roads).
- 1928–1949 the capital is Nanjing (the city is Beiping, then occupied): national events in the city are
  IN, except the occupiers' puppet governments' acts for the whole of north China (OUT).
- Main stage (IN as cards): the Mongol siege and sack of Zhongdu (1214–1215), the Oirat siege after Tumu
  (1449), Altan Khan's raid (1550), Li Zicheng's capture and the Qing entry (1644), the burning of the
  Old Summer Palace (1860), the Boxer siege of the legations and the Allied occupation (1900–1901), the
  May Fourth demonstrations (1919), the Marco Polo Bridge incident and the occupation (1937), the PLA's
  entry (1949), the Red Guard rallies in Tiananmen Square (1966), the Tiananmen incident (1976), the
  1989 protests and the crackdown, attacks in the city, the 2008 and 2022 Olympics.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1045bce` | Peking Man at Zhoukoudian, Upper Cave, Donghulin, Shangzhai, Xiajiadian | 25 | ~50 |
| `1045bce_937` | Ji and Yan, Youzhou under Qin to Tang, An Lushan's base | 45 | ~120 |
| `938_1271` | Liao Nanjing, Jin Zhongdu, the Mongol conquest | 45 | ~150 |
| `1272_1420` | Yuan Dadu, Ming Beiping, Yongle's rebuilding | 45 | ~180 |
| `1421_1643` | the Ming capital | 45 | ~250 |
| `1644_1860` | the Qing capital to the Second Opium War | 45 | ~220 |
| `1861_1927` | self-strengthening, the Boxers, the early Republic | 45 | ~220 |
| `1928_1948` | Beiping, the Japanese occupation, the civil war | 45 | ~150 |
| `1949_1976` | the People's Republic to the death of Mao | 45 | ~200 |
| `1977_present` | reform, 1989, the Olympics, the megacity | 45 | ~250 |

Expected cards are a guide, not a target.

### Tokyo (2026-11-20)

Area: Tokyo Metropolis (user's choice): the 23 special wards, the Tama area (Fuchū, the old Musashi
provincial capital; Hachiōji; Takao; Ōme; Okutama), and the Izu and Ogasawara islands (Ōshima, Miyake,
Hachijō, Chichijima, Iwo Jima). Kamakura, Yokohama, Kawasaki and the rest of Kanagawa and Saitama are OUT
(different prefectures). Region: east_asia.

- Dates: before 1873 Japan used the lunisolar calendar. Give the Gregorian (or Julian, before 1582) year
  of the event; a date late in a Japanese year can fall in the next CE year. Write the Japanese era date
  in the source (policy.md "Date conversion").
- The OUT rule covers each government while the city is its seat: the Tokugawa shogunate (1603–1867) and
  the imperial and national government (from 1868: the court, the Diet, the cabinet, the ministries, the
  Supreme Court). Leave out shogunal successions, edicts and laws for the whole country (the seclusion
  edicts, the sankin-kōtai rule, the Kansei and Tenpō reforms as national acts), imperial accessions and
  rituals, national laws, elections, cabinet changes and treaties signed in the city. The city's own
  acts are IN: the Edo machi-bugyō, town fire brigades, the Tokyo prefecture and Metropolitan government,
  governors. A ruler's castle, palace, temple, shrine, garden, mausoleum or city plan is IN (Edo Castle,
  Kan'ei-ji, Zōjō-ji, Meiji Shrine, the Imperial Palace, Yasukuni).
- Ōta Dōkan's castle (1457) and the Late Hōjō hold (to 1590) are local rulers: IN.
- Main stage (IN as cards): the Great Meireki Fire (1657), the Akō rōnin attack on Kira (1703) and their
  seppuku, the Great Ansei earthquake (1855), the Sakuradamon incident (1860), the surrender of Edo Castle
  and the Battle of Ueno (1868), the emperor's arrival (1868–1869), the Hibiya riots (1905), the 1918 rice
  riots in the city, the Great Kantō earthquake and its massacres (1923), assassinations in the city (Hara
  1921, Hamaguchi 1930, Inukai 1932, Asanuma 1960), the February 26 incident (1936), the Doolittle raid
  (1942), the Battle of Iwo Jima and the firebombing of Tokyo (1945), the Kyūjō incident (1945), the
  surrender in Tokyo Bay (1945), the Occupation and GHQ (1945–1952), the Tokyo Trials (1946–1948), the
  Anpo protests (1960), the 1964 Olympics, the university struggles (Yasuda Auditorium 1969), the return of
  the Ogasawara islands (1968), the sarin attack (1995), the 2011 earthquake in the city, the 2021 Olympics.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1457` | Paleolithic and Jōmon shell mounds (Ōmori), Yayoi, Musashi province, Sensō-ji, Masakado, the Edo clan | 35 | ~80 |
| `1457_1602` | Ōta Dōkan's Edo Castle, the Late Hōjō, Ieyasu's arrival (1590) | 30 | ~70 |
| `1603_1715` | the shogunate's capital to the Shōtoku era | 45 | ~200 |
| `1716_1867` | the Kyōhō reforms to the fall of the shogunate | 45 | ~230 |
| `1868_1922` | Meiji Tokyo to the eve of the earthquake | 45 | ~250 |
| `1923_1945` | the earthquake, rebuilding, militarism, the war | 45 | ~200 |
| `1946_1989` | the Occupation, recovery, the Olympics, the bubble | 45 | ~230 |
| `1990_present` | the bubble's end, the sarin attack, the 2011 earthquake, the 2021 Olympics | 45 | ~200 |

Expected cards are a guide, not a target.

### Delhi (2026-11-20)

Area: the National Capital Region as decided: the NCT of Delhi (the seven historic cities: Lal Kot and
Qila Rai Pithora, Siri, Tughlaqabad, Jahanpanah, Firozabad, Purana Qila/Dinpanah, Shahjahanabad; New
Delhi; Mehrauli; Shahdara) plus Gurugram, Faridabad (Anangpur dam, Surajkund), Noida and Ghaziabad (Loni).
Panipat, Tarain, Meerut, Agra, Mathura and Sonipat are OUT (outside the area). Region: south_asia.

- Dates: Hijri and Vikram Samvat dates go to the CE year of the event; write the original date in the
  source (policy.md "Date conversion"). A Persian chronicle year that straddles two CE years → the CE
  year of the event if known, else medium confidence.
- The Tomar and Chauhan rulers (to 1192) are local: IN.
- The OUT rule covers each court while the city is its seat: the Delhi Sultanate (1206–1526, not while
  it sits at Daulatabad 1327–c.1335 or at Agra under Sikandar and Ibrahim Lodi 1506–1526, when only the
  city's own events are IN); the Mughal court when seated in Delhi (Humayun 1533–1540 and 1555–1556,
  Shah Jahan's Shahjahanabad from 1648 to 1857); the British Raj from 1912 (the capital move announced
  at the 1911 Durbar); the Republic of India from 1947. Leave out their accessions, court rituals,
  decrees and laws for the whole state, embassies received, Parliament acts, national elections,
  cabinet changes and treaties. A ruler's fort, palace, mosque, tomb, garden, canal or city plan is IN
  (the Qutb complex, Tughlaqabad, Humayun's Tomb, the Red Fort, the Jama Masjid, Lutyens' Delhi).
- Main stage (IN as cards): the Mongol raids on the city (1299, 1303), Timur's sack (1398), Babur's and
  Humayun's entries, Nadir Shah's massacre (1739), Ahmad Shah Durrani's sacks (1757, 1760), the Maratha
  and Rohilla seizures (1771, 1788), the Battle of Delhi (1803), the 1857 rising and siege, the Durbars
  (1877, 1903, 1911), the Hardinge bomb (1912), Bhagat Singh's Assembly bomb (1929), New Delhi's
  inauguration (1931), the Partition riots and refugee camps (1947), Gandhi's assassination (1948),
  the Asian Games (1951, 1982), the Emergency demolitions (Turkman Gate 1976), Indira Gandhi's
  assassination and the anti-Sikh riots (1984), the Uphaar fire (1997), the Parliament attack (2001),
  the 2005 and 2008 bombings, the Commonwealth Games (2010), the 2012 gang rape and protests, the 2019
  Jamia/Shaheen Bagh protests, the 2020 riots, the farmers' sit-in at the borders (2020–2021).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1060` | prehistoric quartzite tools, PGW at Purana Qila, the Ashokan edict, the Iron Pillar, Anangpur and Surajkund | 30 | ~60 |
| `1060_1205` | the Tomar Lal Kot, Prithviraj Chauhan's Qila Rai Pithora, the Ghurid conquest, the Qutb begins | 30 | ~60 |
| `1206_1525` | the Delhi Sultanate: Mamluk, Khalji, Tughlaq, Sayyid, Lodi | 45 | ~200 |
| `1526_1707` | Babur to Aurangzeb, Sher Shah, Shahjahanabad | 45 | ~180 |
| `1708_1857` | the later Mughals, the sacks, the Marathas, the British Resident, 1857 | 45 | ~200 |
| `1858_1946` | the Raj, the Durbars, New Delhi, the national movement | 45 | ~220 |
| `1947_1983` | Partition, the refugee city, the Emergency, the Asian Games | 45 | ~200 |
| `1984_present` | 1984, the metro, the NCR boom, attacks, protests | 45 | ~220 |

Expected cards are a guide, not a target.

### New York (2026-11-20)

Area: the metropolitan area as decided: the five boroughs; Long Island (Nassau, Suffolk); Westchester; and
northern New Jersey (Hudson, Bergen, Essex, Passaic, Union, Morris and Middlesex counties: Newark, Jersey
City, Hoboken, Paterson, Elizabeth, Morristown, Menlo Park, New Brunswick). Albany, West Point, Trenton,
Princeton and Monmouth are OUT. Region: north_america.

- Dates: before 1752 the English colonies used the Julian calendar with the year starting on 25 March;
  New Amsterdam used the Gregorian calendar. Give the CE year of the event (New Style year for January–
  March dates) and write the original date in the source.
- The OUT rule covers each government while the city is its seat: the New Netherland government at New
  Amsterdam (1625–1664: acts for the whole colony); the Province of New York (1664–1776: acts of the
  governor, council and assembly for the whole province); the State of New York while it sits in the
  city (1784–1797: state laws for the whole state); the Confederation Congress (1785–1789) and the US
  federal government (1789–1790): national laws, the Bill of Rights, the Judiciary Act, inaugurations,
  treaties. Colonial and state acts about the city itself are IN (the Dongan and Montgomerie charters,
  the 1811 Commissioners' Plan, the 1898 consolidation, city charters).
- The United Nations is treated like the Holy See: General Assembly and Security Council acts are OUT;
  the headquarters, its building and events where the city is the subject are IN.
- National and international finance: a crash or panic on Wall Street is IN (the city is the main stage);
  Federal Reserve policy and national laws about banks are OUT.
- Main stage (IN as cards): the Esopus and Kieft's War massacres in the area (Pavonia 1643), the 1664 and
  1673 surrenders, Leisler's Rebellion and his hanging (1689–1691), the 1712 slave revolt and the 1741
  conspiracy trials, the Stamp Act riots (1765), the Battle of Long Island and the British occupation
  (1776–1783), the Great Fire of 1776, Nathan Hale's hanging, Evacuation Day (1783), the Doctors' Riot
  (1788), the Great Fire of 1835, the Astor Place riot (1849), the Draft Riots (1863), the Orange riots
  (1870–1871), the Triangle fire (1911), the Wall Street bombing (1920), the 1929 crash, the Harlem riots
  (1935, 1943, 1964), the Stonewall uprising (1969), the 1977 blackout, the 1993 and 2001 World Trade
  Center attacks, Occupy Wall Street (2011), Hurricane Sandy (2012), the 2020 COVID wave in the city.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1609` | Paleo-Indian and Archaic sites, the Lenape, Verrazzano (1524) | 30 | ~50 |
| `1609_1782` | Hudson, New Amsterdam, colonial New York, the Revolution and occupation | 45 | ~200 |
| `1783_1860` | Evacuation Day, the federal capital, the canal port, immigration, Central Park | 45 | ~230 |
| `1861_1897` | the Civil War, Tweed, the Brooklyn Bridge, the Gilded Age | 45 | ~230 |
| `1898_1929` | consolidation, the subway, Ellis Island, Harlem, the skyscrapers, the crash | 45 | ~260 |
| `1930_1964` | the Depression, La Guardia, Moses, the UN, the World's Fairs | 45 | ~250 |
| `1965_2000` | the fiscal crisis, the blackout, hip hop, the 1990s revival | 45 | ~250 |
| `2001_present` | 9/11, rebuilding, Bloomberg, Sandy, COVID | 45 | ~220 |

Expected cards are a guide, not a target.

### Mexico City (2026-11-20)

Area: the Valley of Mexico metro as decided: Mexico City (all 16 boroughs: Xochimilco, Tlalpan with Cuicuilco,
Milpa Alta, Coyoacán and the rest) and the State of Mexico municipalities of the valley
(Teotihuacan and San Juan Teotihuacán, Texcoco, Tenayuca/Tlalnepantla, Naucalpan, Ecatepec, Nezahualcóyotl,
Chalco, Tepotzotlán, Tlatilco, Tepexpan, Huexotla, Acolman, Cuautitlán). Tula, Toluca, Puebla, Cholula,
Cuernavaca, Pachuca and Veracruz are OUT. Region: latin_america.

- Dates: before the Gregorian switch in New Spain (1583–1584) give the Julian date with the CE year.
  Convert Mexica xiuhpohualli year-names (e.g. 2 Reed) to CE years with the correlation the source uses;
  where sources differ (e.g. founding 1325 vs 1345, Tlatelolco 1337) use the common one and mark the card
  disputed with the other in the source.
- Archaeological dates: follow cities.md "Archaeological dates" (calibrated BCE/CE; uncalibrated BP only →
  disputed).
- The Mexica rulers of Tenochtitlan, the rulers of Tlatelolco and Texcoco (Nezahualcóyotl) and the Triple
  Alliance are local and IN (accessions of tlatoque are court ritual and OUT as accessions, but wars,
  buildings, floods, dikes, temple stages, the New Fire ceremony on Huixachtlan/Cerro de la Estrella are IN).
  Campaigns far from the valley are OUT.
- The OUT rule covers each government while the city is its seat: the Viceroyalty of New Spain
  (1535–1821: viceroys' acts, laws and decrees for the whole of New Spain; viceroys' arrivals and
  accessions); the Audiencias (1527–1535, acts for all New Spain); the national governments from 1821
  (empire, republic, the Second Empire 1864–1867): national laws, constitutions, presidential
  inaugurations, national elections. Acts about the city itself are IN (the 1521 traza, the drainage of the
  valley (Desagüe, Gran Canal), the city ayuntamiento, Federal District creation 1824 and its changes, the
  1928 abolition of municipalities, the 1997 first elected head of government, the 2016 constitution and
  the CDMX name). The Catholic Church: archbishops' consecrations and church councils for all of New Spain
  are OUT; cathedrals, basilicas, convents, the Inquisition's autos-de-fé in the city are IN.
- Main stage (IN as cards): the siege and fall of Tenochtitlan (1520–1521, La Noche Triste, the Toxcatl
  massacre), the 1629 great flood, the 1624 and 1692 riots, Hidalgo at Monte de las Cruces (1810),
  Iturbide's entry (1821), the Parián riot (1828), the Battles of
  Churubusco, Molino del Rey and Chapultepec and the US occupation (1847–1848), the French entry (1863),
  the Republic's return (1867), the Decena Trágica (1913), the Zapatista/Villista occupation (1914–1915),
  Obregón's assassination at La Bombilla (1928), Trotsky's assassination (1940), the 1957 earthquake,
  the 1968 Tlatelolco massacre and the Olympics, the 1971 Corpus Christi (Halconazo) massacre, the 1985
  earthquake, the 1986 World Cup final, the 2017 earthquake, the 2021 Line 12 collapse.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre100bce` | Tlapacoya, Tepexpan, Tlatilco, Cuicuilco, Copilco, early Teotihuacan | 30 | ~50 |
| `100bce_1324` | Teotihuacan, Xitle, the Toltec-era valley, Tenayuca, Texcoco, Azcapotzalco, Culhuacan | 35 | ~80 |
| `1325_1520` | Tenochtitlan and Tlatelolco, the Triple Alliance, Nezahualcóyotl, the Templo Mayor, Cortés's arrival | 45 | ~150 |
| `1521_1699` | the fall, the Spanish city, the drainage, floods, the 1624 and 1692 riots | 45 | ~180 |
| `1700_1820` | the Bourbon city, the Academy of San Carlos, the independence war | 45 | ~180 |
| `1821_1910` | independence, the US and French occupations, the Reform, the Porfiriato | 45 | ~230 |
| `1911_1967` | the Revolution, the Decena Trágica, growth, the university city, the 1957 quake | 45 | ~230 |
| `1968_present` | Tlatelolco, the Olympics, the 1985 quake, the elected city, the 2017 quake | 45 | ~230 |

Expected cards are a guide, not a target.

### Shanghai (2026-11-22)

Area: Shanghai Municipality as decided: the old walled county town (Nanshi), the International Settlement
and the French Concession, Hongkou, Zhabei, Pudong, Wusong and Baoshan, Minhang, Songjiang (the old
prefecture seat, Guangfulin), Qingpu (Songze, Fuquanshan, Qinglong town), Jiading, Jinshan, Fengxian,
Nanhui, Chongming, Changxing and Hengsha islands. Suzhou, Kunshan, Hangzhou, Ningbo and the Yangshan port
islands of Zhejiang are OUT (the Donghai Bridge and the Lingang end are IN). Region: east_asia.

- Dates: give the CE year of the event itself. A lunar-calendar date late in a Chinese year can fall in
  the next CE year; convert it (policy.md "Date conversion") and write the Chinese date in the source.
- Shanghai was never the national capital, so the OUT rule is narrow: imperial and national laws, edicts,
  examinations and reforms for the whole state stay OUT (Song, Yuan, Ming, Qing courts; the Beiyang,
  Nanjing and wartime governments; the People's Republic). Acts about the county, the prefecture or the
  city are IN (the county's founding in 1292, the city wall in 1553, the customs house, the Treaty
  opening in 1843, the 1927 Special Municipality, the 1958 county transfers from Jiangsu, Pudong New Area
  1990/1992, the Free Trade Zone 2013).
- Foreign bodies seated in the city: the Shanghai Municipal Council, the French Conseil municipal and the
  Mixed Court are local governments and IN. The Korean Provisional Government (1919–1932) and the national
  party headquarters seated in the concessions: their founding, a raid on them or an attack in the city is
  IN; their acts for the whole country are OUT. The First Congress of the Chinese Communist Party (1921,
  in the French Concession) is IN as a city event; later Party congresses and plenums held elsewhere are OUT.
- The Reformed Government and the Wang Jingwei regime (seated in Nanjing): their acts for occupied China
  are OUT; their and the Japanese acts in the city (the Settlement's seizure in 1941, the Hongkew ghetto
  1943) are IN.
- Main stage (IN as cards): the wokou raids (1553–1555), the British capture of Wusong and Shanghai (1842),
  the Small Swords rising (1853–1855), the Taiping attacks and the Ever-Victorious Army (1860–1862), the
  1905 Mixed Court riot, the 1911 revolution in the city, the May Thirtieth Movement (1925), the workers'
  uprisings and the April 12 purge (1927), the January 28 incident (1932), the Battle of Shanghai and
  Bloody Saturday (1937), the Communist capture (1949), the January Storm (1967), the 1989 protests in the
  city, Expo 2010, the 2014 Bund stampede, the 2022 lockdown.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1292` | Songze, Majiabang, Liangzhu at Fuquanshan, Maqiao, Qinglong port, Huating county, the Song market town | 25 | ~50 |
| `1292_1842` | the county under Yuan, Ming and Qing, cotton, the wokou, the city wall, Xu Guangqi, the Yu Garden, the Opium War | 45 | ~150 |
| `1843_1926` | the treaty port, the concessions, the Small Swords and the Taiping, the Bund, 1911, May Thirtieth | 45 | ~250 |
| `1927_1949` | the Special Municipality, 1932 and 1937, the occupation, the refugees, the civil war | 45 | ~200 |
| `1950_1990` | the People's Republic, the Cultural Revolution base, reform, the opening of Pudong | 45 | ~180 |
| `1991_present` | Pudong, the Metro, the towers, Expo 2010, the megacity | 45 | ~200 |

Expected cards are a guide, not a target.

### Seoul (2026-11-22)

Area: the Seoul Capital Area as decided: Seoul (Hanyang/Hanseong/Gyeongseong, Bukhansan, the Han River,
Baekje's Wiryeseong sites at Pungnap and Mongchon, Amsa-dong), Incheon (Jemulpo, Ganghwa, Gyodong, the
western islands), and Gyeonggi Province (Suwon Hwaseong, Namhansanseong, Gwangju, Yongin, Paju, Panmunjom,
Yeoncheon Jeongok-ri, Goyang Haengju). Gaeseong is OUT (North Korea). Region: east_asia.

- Dates: give the CE year of the event itself. A lunar-calendar date late in a Korean year can fall in the
  next CE year; convert it (policy.md "Date conversion") and write the lunar date in the source.
- The OUT rule covers each government while the city (or a place in the area) is its seat: the Baekje court
  at Wiryeseong (to 475); the Goryeo court at Ganghwa (1232–1270); the Joseon court at Hanyang (1394–1910,
  except 1399–1405 at Gaeseong); the Korean Empire (1897–1910); the Japanese Government-General (1910–1945:
  laws and orders for all Korea); the US Army Military Government (1945–1948); the Republic of Korea (from
  1948). Leave out their accessions, court rituals, state examinations, decrees and laws for the whole
  state, national elections, constitutions and treaties. A ruler's palace, wall, gate, shrine, tomb,
  fortress or city plan is IN (Gyeongbokgung, Jongmyo, the Hanyang wall, Hwaseong, the royal tombs,
  Namhansanseong, the Cheonggyecheon works, the subway).
- Main stage (IN as cards): the Goguryeo capture of Wiryeseong (475), the Mongol attacks on Ganghwa, the
  Imjin War in the area (the palaces burned 1592, Haengju 1593), Yi Gwal's capture of the capital (1624),
  the siege of Namhansanseong (1636–1637), the French (1866) and US (1871) expeditions to Ganghwa, the
  Unyo incident (1875), the Imo mutiny (1882), the Gapsin coup (1884), Queen Min's murder at Gyeongbokgung
  (1895), the king's flight to the Russian legation (1896), the 1907 army disbandment fighting, the March
  First Movement (1919), the June Tenth Movement (1926), the fall and recaptures of Seoul and the Incheon
  landing (1950–1951), the Panmunjom armistice (1953), the April Revolution (1960), the coup troops in the
  city (1961, 1979), the Blue House raid (1968), the June Struggle (1987), the 1988 Olympics, the Seongsu
  Bridge and Sampoong collapses (1994, 1995), the 2002 World Cup, the 2008 Sungnyemun fire, the candlelight
  protests (2016–2017), the Itaewon crush (2022), martial law at the National Assembly (2024).
  Treaties signed in the area (Ganghwa 1876, Jemulpo 1882, Eulsa 1905) are OUT as treaties; the event in
  the city around them (troops at the palace in 1905) is IN.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1392` | Jeongok-ri, Amsa-dong, dolmens of Ganghwa, Baekje Wiryeseong, Goguryeo and Silla Hanju, Goryeo Namgyeong, the Ganghwa court | 35 | ~90 |
| `1392_1591` | Joseon founds Hanyang, the palaces and wall, Sejong's city, the purges in the capital | 45 | ~150 |
| `1592_1875` | the Imjin War, the Manchu invasions, Namhansanseong, Hwaseong, the French and US attacks on Ganghwa | 45 | ~180 |
| `1876_1909` | the opening, Jemulpo, the Imo and Gapsin incidents, the Korean Empire, trams and railways | 45 | ~180 |
| `1910_1945` | Gyeongseong under Japanese rule, March First, the Government-General building | 45 | ~180 |
| `1946_1987` | liberation, the Korean War, the April Revolution, growth, the June Struggle | 45 | ~220 |
| `1988_present` | the Olympics, the collapses, Cheonggyecheon, candlelight, Itaewon, 2024 martial law | 45 | ~220 |

Expected cards are a guide, not a target.

### Osaka (2026-11-24)

Area: Osaka Prefecture as decided: Osaka city (Naniwa, Uemachi plateau, Semba, Shimanouchi, Dōjima,
Nakanoshima, Tennōji, Sumiyoshi), Sakai, the Mozu and Furuichi kofun groups (Habikino, Fujiidera), Hirakata,
Takatsuki (Imashirozuka), Ibaraki, Suita (Expo '70 site), Toyonaka, Ikeda, Kishiwada, Izumi, Kaizuka,
Kawachi-Nagano (Kongō-ji, Kanshin-ji), Chihaya-Akasaka, Kansai Airport. Kyoto, Nara, Kobe and the rest of
Hyōgo (Amagasaki, Itami) are OUT. Region: east_asia.

- Dates: give the CE year of the event itself. Before 1873 Japan used a lunisolar calendar: a date late in a
  Japanese year can fall in the next CE year; convert it (policy.md "Date conversion") and write the
  Japanese date (era name, month, day) in the source.
- Early dates: Nihon Shoki dates before about 500 (Nintoku's Takatsu palace, Ōjin's Ōsumi palace) follow
  cities.md "Legendary dates": `(traditional date)` in the event, confidence low or disputed. Kofun dates come
  from archaeology ("Archaeological dates").
- The OUT rule covers each government while the area is its seat: the court at Naniwa (Naniwa-Nagara-Toyosaki
  palace 645–655, Shōmu's capital 744–745): edicts and reforms for the whole state, accessions, court rituals;
  the palace itself and its buildings are IN. Hideyoshi at Osaka Castle (1583–1598) and Hideyori's court
  (to 1615): national acts (the sword hunt, land surveys, the invasions of Korea, edicts for all Japan) are OUT;
  the castle, the city plan, canals, the merchant moves and events in the city are IN. Tokugawa Yoshinobu at
  Osaka Castle (1866–1868): shogunal acts OUT, events in the city IN. The Tokugawa and Meiji-and-later national
  governments sit elsewhere, so only their laws for the whole state are OUT; acts about the city (the Osaka
  castellan and magistrates, the Mint, the city's charter, the 1925 Greater Osaka merger, the 2015 and 2020
  Osaka Metropolis referendums) are IN.
- The Ishiyama Hongan-ji (1496–1580) is treated like the Holy See: the sect's councils and doctrine are OUT;
  the temple's building, its town and the Ishiyama war (1570–1580) are IN.
- Main stage (IN as cards): the fall of the Ishiyama Hongan-ji (1580), the sieges of Osaka (1614–1615), the
  Ōshio Heihachirō rising (1837), Yoshinobu's flight from the castle (1868), the 1903 Industrial Exposition,
  the 1918 rice riots, the Muroto typhoon (1934), the air raids (1945), Expo '70, the 1995 earthquake in the
  prefecture, the Ikeda school attack (2001), the G20 summit (2019), Expo 2025.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre645` | Jōmon and Yayoi sites (Ikegami-Sone), the Mozu-Furuichi kofun, Naniwa port, Shitennō-ji, Sumiyoshi | 30 | ~70 |
| `645_1495` | the Naniwa palaces, Gyōki, Watanabe port, Kusunoki Masashige, Sakai the free city | 45 | ~120 |
| `1496_1614` | the Ishiyama Hongan-ji, Sakai's merchants and tea, Hideyoshi's castle and city | 45 | ~150 |
| `1615_1867` | the sieges' end, the merchant city, Dōjima rice, bunraku and kabuki, Ōshio | 45 | ~200 |
| `1868_1944` | the Mint, industry, "Great Osaka", the 1903 Expo, the Muroto typhoon, the war | 45 | ~230 |
| `1945_present` | the air raids' ruins, Expo '70, Kansai Airport, the 1995 quake, Expo 2025 | 45 | ~230 |

Expected cards are a guide, not a target.

### Mumbai (2026-11-24)

Area: the Mumbai Metropolitan Region as decided: the seven islands and Mumbai city and suburbs (Mahim, Sion,
Worli, Bandra, Juhu, Andheri, Borivali with Sanjay Gandhi Park and Kanheri), Elephanta (Gharapuri), Thane,
Kalyan, Bhiwandi, Vasai (Bassein) and Sopara (Nala Sopara), Navi Mumbai, Uran, Panvel, Karnala, Matheran.
Chaul, Pune, Nashik, Surat, Daman and Raigad fort are OUT. Region: south_asia.

- Dates: give the CE year. Hindu and Islamic calendar dates in inscriptions convert per policy.md; old
  Portuguese and English records before 1752 may give Julian or Old Style dates — use the CE year of the event.
- The OUT rule covers each government while the area is its seat: the Portuguese Província do Norte at Bassein
  (1534–1739: acts for the whole Northern Province, captains' appointments); the Bombay Presidency government
  from 1687 (when the Company's western seat moves from Surat) to 1947: acts for the whole presidency, governors'
  arrivals; Bombay State and Maharashtra from 1947 (state laws, chief ministers, state elections). Acts about the
  city are IN: the Company's takeover (1668), the 1715 wall, the Hornby Vellard, the reclamations, the Municipal
  Corporation (1865/1888), the BEST, the Bombay Improvement Trust, the BMC's acts, the 1960 creation of
  Maharashtra with Bombay as capital as a city event, the 1995 renaming to Mumbai. Treaties ceding the islands
  (1534 Bassein, 1661 marriage treaty) are OUT; the handovers in the city (1534 at Bassein, 1665, 1668) are IN.
- Local rulers IN: the Silhara kings of the north Konkan (Thane/Puri), Bimbadev's Mahikavati (Mahim), the
  Gujarat Sultanate's governors at Mahim and Thane.
- National bodies founded or meeting in the city are IN as city events (the Indian National Congress founded at
  Gokuldas Tejpal College, 1885; Congress sessions held in Bombay; the 1942 Quit India resolution at Gowalia Tank).
- Main stage (IN as cards): the Portuguese capture of Bassein and Thane (1530s), the Maratha siege of Bassein
  (1739), the Sidi raids on Bombay (1689–1690), the 1857 executions on the Esplanade, the 1874 and 1893 riots,
  the 1896 plague, the 1908 Tilak strike, the 1921 Prince of Wales riots, the 1944 Victoria Dock explosion, the
  1946 naval mutiny, the 1955–1956 Flora Fountain firings and riots, the 1982 textile strike, the 1992–1993 riots, the 1993
  bombings, the 2005 floods, the 2006 train bombings, the 2008 attacks, the 2011 bombings.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1534` | Kandivali stone tools, Sopara and Ashoka, Kanheri, Elephanta, Jogeshwari, the Silharas, Mahikavati, the Gujarat Sultanate | 35 | ~90 |
| `1534_1667` | Portuguese Bassein and Bombay, the churches and forts, the cession to England | 45 | ~100 |
| `1668_1856` | the Company's Bombay, the wall and dockyard, the reclamations, the Parsis, the first railway | 45 | ~200 |
| `1857_1946` | the cotton boom, the Municipal Corporation, the Gothic city, plague, Congress, Quit India, the 1946 mutiny | 45 | ~250 |
| `1947_1991` | Bombay State, Samyukta Maharashtra, the mills and the strike, Navi Mumbai, Bollywood | 45 | ~200 |
| `1992_present` | the riots and bombings, the renaming, the 2005 floods, 26/11, the Metro and the sea link | 45 | ~200 |

Expected cards are a guide, not a target.

### Kolkata (2026-11-24)

Area: the Kolkata Metropolitan Area as decided: Kolkata (Sutanuti, Gobindapur, Kalikata, Kalighat, Garden
Reach and Metiabruz, Alipore, Ballygunge, Dum Dum, Salt Lake, New Town), Howrah and Shibpur, Barrackpore and
the Hooghly mill towns on both banks (Titagarh, Barasat, Belur, Dakshineswar, Uttarpara, Konnagar, Baranagar),
Serampore (Danish Frederiksnagore), Chandannagar (French), Chinsurah (Dutch) with Hooghly town and Bandel
(Portuguese Ugolim), Bansberia and Tribeni, Budge Budge, Baruipur. Saptagram/Satgaon counts when a source places
the event there. Murshidabad, Plassey (Palashi), Chandraketugarh, Tamralipta, Kalna and Nabadwip are OUT.
Region: south_asia.

- Dates: give the CE year. Bengali (Bangabda), Hijri and Shaka dates convert per policy.md. English records
  before 1752 may give Old Style dates — use the CE year of the event.
- The OUT rule covers each government while the area is its seat: the Company's Presidency of Fort William
  (from 1700: acts for the whole Bengal Presidency, council appointments); the Governor-General / Viceroy of
  India (1773 Regulating Act to 1911: India-wide laws, the Permanent Settlement, the Sati and Widow Remarriage
  Acts as laws, appointments, arrivals); the Lieutenant-Governor / Governor of Bengal (1854–1947: province-wide
  acts); the state of West Bengal from 1947 (state laws, chief ministers, state elections). Acts about the city
  are IN: the Mayor's Court, the 1772 move of the treasury to Calcutta, the Lottery Committee, the Calcutta
  Corporation (1876/1899/1923), the Improvement Trust, the Port Commissioners, the 1911 transfer of the capital
  to Delhi as a city event (the city stops being capital), the 2001 renaming to Kolkata, the Kolkata Municipal
  Corporation's acts.
- The European settlements are local governments, IN: Portuguese Hooghly, Dutch Chinsurah, Danish Serampore,
  French Chandannagar (France's Indian capital was Pondicherry; Chandannagar's acts are city events), the Ostend
  Company at Bankibazar. The Nawabs' government at Murshidabad is OUT, but its acts in the area (the 1756 capture
  of Calcutta, the renaming to Alinagar) are IN.
- National bodies founded or meeting in the city are IN as city events (the Asiatic Society 1784, the British
  Indian Association, the Indian Association 1876, Congress sessions held in Calcutta, the Muslim League
  sessions held there, the Brahmo Samaj, the Ramakrishna Mission at Belur).
- Courts seated in the city: the Supreme Court of Judicature at Fort William (1774) and the Calcutta High
  Court (1862) are IN as city institutions; their famous trials held in the city are IN (Nandakumar hanged
  1775, the Alipore Bomb Case 1908–1909).
- Main stage (IN as cards): the 1756 siege and the Black Hole, the 1757 recapture, the 1824 Barrackpore mutiny,
  the 1857 Mangal Pandey shooting and hanging at Barrackpore, Wajid Ali Shah's exile at Metiabruz (1856), the
  1905 anti-partition protests and boycott in the city (the partition itself is OUT), the 1926 riots, the 1930
  Writers' Building attack, the 1943 famine in the city, the 1946 Direct Action Day killings, the 1946 INA
  trial protests, Gandhi's 1947 fast at Beliaghata, the 1950 and 1964 riots, the 1959 food movement, the
  Naxalite killings (1970–1971), the 1971 refugees at Salt Lake, the 1993 Bowbazar blast, the 2007 Nandigram
  protests in the city (Nandigram itself is OUT), the 2024 R. G. Kar protests.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1690` | Kalighat and Bengali texts, Saptagram and Tribeni, Portuguese Hooghly and Bandel, the 1632 siege, Dutch Chinsurah, the English factories at Hooghly | 35 | ~90 |
| `1690_1856` | Job Charnock, Fort William, the 1756–1757 wars, the Company's capital, the Bengal Renaissance, Serampore and Chandannagar | 45 | ~250 |
| `1857_1910` | 1857 at Barrackpore, the University, the High Court, the Corporation, the jute mills, Tagore and Vivekananda, Swadeshi | 45 | ~220 |
| `1911_1946` | the capital leaves, the revolutionaries, the Corporation under C. R. Das and Bose, the Howrah Bridge, the famine, the 1946 killings | 45 | ~200 |
| `1947_present` | partition refugees, the Left Front, the Naxalites, the Metro, the renaming, Salt Lake and New Town, Singur and Nandigram | 45 | ~250 |

Expected cards are a guide, not a target.

### Bangkok (2026-11-24)

Area: the Bangkok Metropolitan Region as decided: Bangkok (Rattanakosin Island, Phra Nakhon, Dusit, Sampanthawong
and Yaowarat, Bang Rak, Pathum Wan, Lat Phrao, Don Mueang, Lat Krabang with Suvarnabhumi), Thonburi on the west
bank, Nonthaburi, Pathum Thani (Sam Khok, Rangsit, Thammasat Rangsit), Samut Prakan (Paknam, Phra Samut Chedi,
the Muang Boran park), Samut Sakhon (Tha Chin, Mahachai), Nakhon Pathom (Phra Pathom Chedi, Phra Prathon,
Salaya). Ayutthaya, Bang Pa-in, Ratchaburi, Khu Bua, Suphanburi, Chachoengsao and Pattaya are OUT.
Region: southeast_asia.

- Dates: give the CE year. Buddhist Era (BE) = CE + 543; Chula Sakarat (CS) = CE − 638. Until 1940 the Thai
  official year began on 1 April (before 1889 it followed the lunar calendar, starting in about April), so a
  January–March date in a BE year before 2484 falls in CE = BE − 542. Convert each date, do not subtract blindly.
- The OUT rule covers each government while the area is its seat: the Thonburi Kingdom (1767–1782: Taksin's
  campaigns, appointments, laws for the kingdom); the Rattanakosin Kingdom / Siam / Thailand from 1782 (royal
  accessions, coronations and cremations as ceremonies, national laws, treaties signed in Bangkok such as the
  Burney 1826 and Bowring 1855 treaties, cabinets, constitutions, elections, prime ministers). Acts about the city
  are IN: the founding of Rattanakosin (1782), the city pillar, the walls, canals (khlongs), roads (Charoen Krung
  1864), the trams, the Sanitary Department (1897), the Bangkok municipality (1937), the 1971–1972 merger of
  Phra Nakhon and Thonburi and the Bangkok Metropolitan Administration (1972), governors' elections, the BTS,
  MRT and airports.
- Ayutthaya's acts in the area are IN (the customs post at Bang Kok, the Wichaiprasit fort, the Thonburi
  canal shortcuts, the 1688 siege of the French at Bangkok). The Ayutthaya court itself is OUT of area.
- Main stage (IN as cards): the 1688 siege, the 1767 Thonburi rally, Taksin's execution (1782), the 1874–1875
  Front Palace crisis, the 1893 Paknam incident and blockade, the 1912 palace plot arrests, the 1932 revolution at
  the Royal Plaza, the 1933 Boworadet fighting at Don Mueang and Bang Khen, the Second World War bombing of Bangkok,
  King Ananda's death in the Grand Palace (1946), the 1949 Palace Rebellion, the 1951 Manhattan Rebellion, coups
  with troops in the city (the decrees after are OUT), 14 October 1973, 6 October 1976, Black May 1992, the 2008
  airport and Government House occupations, the 2010 crackdown, the 2013–2014 shutdown, the 2015 Erawan shrine
  bombing, the 2020–2021 protests, the 2025 building collapse in the Myanmar earthquake.
- International games, summits and congresses held in the city are IN as city events (the Asian Games 1966,
  1970, 1978, 1998; APEC 2003 and 2022).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1767` | Dvaravati Nakhon Pathom and Phra Pathom Chedi, the Bang Kok customs post, Thonburi under Ayutthaya, the forts, the 1688 siege | 35 | ~80 |
| `1767_1867` | Taksin's Thonburi, the founding of Rattanakosin, the Grand Palace and wats, the Chinese of Sampeng, the first Western houses | 45 | ~200 |
| `1868_1931` | Chulalongkorn's city: roads, trams, railways, Dusit, Paknam 1893, the first schools and hospitals, Vajiravudh | 45 | ~220 |
| `1932_1972` | the 1932 revolution, the coups, the war and bombing, the Vietnam War boom, the merger into Bangkok Metropolis | 45 | ~200 |
| `1973_present` | 1973 and 1976, the BMA, Black May, the BTS and MRT, Suvarnabhumi, the yellow and red shirts, the 2020 protests | 45 | ~250 |

Expected cards are a guide, not a target.

### Jakarta (2026-11-24)

Area: Jabodetabek as decided: DKI Jakarta (Sunda Kelapa, Kota and old Batavia, Glodok, Pasar Ikan, Weltevreden
and Gambir, Menteng, Meester Cornelis/Jatinegara, Kebayoran Baru, Tanjung Priok, Ancol, the Thousand Islands with
Onrust), Bogor (Buitenzorg, Batutulis, the Ciaruteun and Kebon Kopi inscriptions, Pakuan Pajajaran, Puncak),
Depok, Tangerang (with Serpong), Bekasi (the Buni culture, Batujaya temples if a source places them in Bekasi or
Karawang — Karawang is OUT). Banten Lama and Serang, Rengasdengklok, Karawang, Bandung and Cirebon are OUT.
Region: southeast_asia.

- Dates: give the CE year. Saka dates in inscriptions = CE + 78; Hijri and Javanese (Anno Javanico) dates
  convert per policy.md.
- The OUT rule covers each government while the area is its seat: the Sunda Kingdom at Pakuan Pajajaran
  (Bogor, from about 1482 to 1579: acts for the whole kingdom); the VOC Governor-General and Council of the Indies
  at Batavia (1619–1799: Indies-wide decrees, appointments, campaigns and treaties elsewhere); the Dutch, French
  and British governments of the East Indies at Batavia and Buitenzorg (1800–1942: Daendels's and Raffles's
  Java-wide reforms, the Cultivation System, laws for the colony, governors-general); the Japanese military
  administration of Java (1942–1945: Java-wide decrees); the Republic of Indonesia from 1945 (except 1946–1949
  when the capital was Yogyakarta): national laws, cabinets, presidents, elections. Acts about the city are IN:
  Batavia's walls, canals, town hall and Stadhuis, the move south to Weltevreden, the 1905 Gemeente Batavia, the
  DKI Jakarta province (1961/1964), governors of Jakarta, the 2022–2024 law moving the capital to Nusantara as a
  city event (the city stops being capital).
- Main stage (IN as cards): Fatahillah's capture of Sunda Kelapa (1527), Coen's destruction of Jayakarta (1619),
  the Mataram sieges (1628, 1629), Erberveld's execution (1722), the 1740 Chinese massacre, the British capture
  and the battle of Meester Cornelis (1811), the 1926 PKI rising in Batavia, the Japanese entry (1942), the
  Proclamation at Pegangsaan Timur 56 (1945, read in the city), the Ikada rally (1945), the 1945–1946 fighting in
  Jakarta, the 1965 killings of the generals and Lubang Buaya, the 1966 student demonstrations, the 1974 Malari
  riots, the 1984 Tanjung Priok killings, the 27 July 1996 attack, the 1998 Trisakti shootings and May riots,
  Semanggi, the bombings (2000 Stock Exchange, 2003 Marriott, 2004 Australian embassy, 2009 hotels, 2016 Thamrin),
  the 2016–2017 mass rallies and Ahok's trial, the 2019 riots, the floods (1621 onwards, 2002, 2007, 2020).
- National bodies founded or meeting in the city are IN as city events (Budi Utomo at STOVIA 1908, the 1928 Youth
  Pledge congress, the Volksraad's opening, the PPKI sessions). International games and summits held in the city
  are IN (Asian Games 1962 and 2018, GANEFO 1963, ASEAN's founding 1967 in Bangkok is OUT).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1527` | the Buni culture, Tarumanagara inscriptions (Ciaruteun, Tugu), Batujaya, Pakuan Pajajaran, Sunda Kelapa and the 1522 Portuguese padrão | 35 | ~70 |
| `1527_1799` | Jayakarta, Coen's Batavia, the Mataram sieges, the castle and canals, the Chinese, the 1740 massacre, the VOC's end | 45 | ~200 |
| `1800_1941` | Daendels's Weltevreden, the British, Buitenzorg's garden, Tanjung Priok, the Gemeente, Budi Utomo, the Youth Pledge | 45 | ~220 |
| `1942_1965` | the Japanese occupation, the Proclamation, the revolution in Jakarta, Sukarno's monuments, the Asian Games, 1965 | 45 | ~180 |
| `1966_present` | 1966, Ali Sadikin's city, Malari, Tanjung Priok 1984, 1998, the bombings, the MRT, the floods, the move to Nusantara | 45 | ~250 |

Expected cards are a guide, not a target.

### Tehran (2026-11-24)

Area: Tehran Province as decided: Tehran city (the Arg and Golestan Palace, the bazaar, Shemiran with Tajrish,
Darband, Niavaran and Sa'dabad, Evin, Jaleh/Shohada Square, Azadi), Rey (Ray, ancient Rhages: Cheshmeh Ali,
Tepe Mil, the Tughril tower, the Shah Abdol-Azim shrine, Bibi Shahrbanu), Varamin (the Jameh mosque, Pishva,
Qal'eh Iraj), Damavand (the mountain and town), Firuzkuh, Shahriar, Eslamshahr, Pakdasht, Lavasan, Robat Karim,
Qods, Parand, Imam Khomeini Airport. Karaj and Alborz Province (separated 2010), Qazvin, Qom and Kashan (Fin)
are OUT. Region: west_asia.

- Dates: give the CE year. Lunar Hijri dates convert per policy.md. Solar Hijri (SH) years begin at the March
  equinox: a date from about 21 March to 31 December falls in CE = SH + 621, a date from 1 January to about
  20 March in CE = SH + 622. Convert each date, do not add blindly.
- The OUT rule covers each government while the area is its seat: the Buyid emirate at Rey (Rukn al-Dawla to
  Majd al-Dawla, about 943–1029) and the Seljuk court at Rey under Tughril (about 1043–1063): acts for the whole
  realm; the Qajar state from 1786 (Agha Mohammad Khan makes Tehran capital) to 1925; the Pahlavi state
  (1925–1979); the Islamic Republic from 1979: national laws, accessions and coronations as ceremonies, treaties
  signed in Tehran, cabinets, the Majlis's acts, elections, presidents. Acts about the city are IN: Tahmasp's
  walls (1553), Agha Mohammad Khan's choice of Tehran as capital as a city event, Naser al-Din Shah's new walls
  (1867), the municipality (baladiyeh, 1907/1910), Reza Shah's demolition of the walls and gates, the street
  plans, the Tehran metro, the city council and mayors.
- Main stage (IN as cards): the Mongol sack of Rey (1220), Griboyedov's killing at the Russian legation (1829),
  the 1891–1892 tobacco protest in Tehran, Naser al-Din Shah's assassination at Shah Abdol-Azim (1896), the
  1905–1906 basts at the shrine and the British legation, the 1908 bombardment of the Majlis, the 1909 capture
  of Tehran by the constitutionalists, the 1921 coup (Reza Khan's entry), the 1941 Allied entry, the 1952 30 Tir
  rising, the 1953 coup street fighting, the 15 Khordad 1963 rising, Black Friday at Jaleh Square (1978),
  Khomeini's return and Behesht-e Zahra speech (1979), the US embassy seizure (1979–1981), the Iraqi missile
  strikes on Tehran (1985, 1988), the 1981 Hafte Tir and prime minister's office bombings, the 1988 prison
  executions at Evin, the 1999 student protests, the 2009 Green Movement protests, the 2017 attacks on the Majlis
  and Khomeini's mausoleum, the 2020 shooting down of flight PS752 near Parand, Mahsa Amini's death (2022) and the
  protests in the city, Haniyeh's killing in Tehran (2024), the Israeli and US strikes on Tehran (2025).
- International summits and games held in the city are IN as city events (the 1943 Tehran Conference, the 1974
  Asian Games, the 1997 OIC summit, the 2012 Non-Aligned summit).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1220` | Cheshmeh Ali, Rhages of the Medes and Seleucids, Arsacid and Sasanian Rey, the Islamic conquest, the Buyids and Seljuks at Rey, Tughril's tomb | 35 | ~90 |
| `1220_1785` | the Mongol sack, Varamin under the Ilkhans, Clavijo's Tehran, Tahmasp's walls, Safavid and Zand Tehran | 35 | ~70 |
| `1786_1924` | the Qajar capital, Golestan, Griboyedov, Naser al-Din's city, Dar al-Funun, the tobacco protest, the Constitutional Revolution, 1921 | 45 | ~220 |
| `1925_1978` | Reza Shah's avenues, the 1941 occupation, the Tehran Conference, 1953, the White Revolution, Azadi tower, the 1978 revolution | 45 | ~220 |
| `1979_present` | 1979, the embassy, the war and the missiles, the metro and Milad tower, 1999, 2009, 2017, 2022, the 2025 strikes | 45 | ~250 |

Expected cards are a guide, not a target.

### Berlin (2026-11-25)

Area: Berlin (all 12 boroughs: Mitte with old Berlin, Cölln, Friedrichswerder and Dorotheenstadt; Spandau with
the citadel; Köpenick; Charlottenburg; Tempelhof; Kreuzberg; Prenzlauer Berg; Lichtenberg with Karlshorst and
Hohenschönhausen; Plötzensee; Grunewald; Wannsee and Pfaueninsel; Gatow; Tegel) and Potsdam (Sanssouci, the
New Palace, Cecilienhof and the New Garden, Babelsberg, the Garrison Church, Glienicke Bridge). Named
exceptions (user decision 2026-11-25): the Sachsenhausen camp at Oranienburg and Schönefeld/BER airport are
IN. The rest of Brandenburg is OUT: Brandenburg an der Havel, Lehnin, Seelow Heights, Bernau, Erkner,
Rheinsberg, Halbe. Region: western_europe (Step 0 also greps the eastern_europe cells).

- Dates: Brandenburg and Prussia moved from the Julian to the Gregorian calendar in 1700 (18 February
  Julian was followed by 1 March Gregorian). Convert earlier dates per policy.md.
- The OUT rule covers each government while the area is its seat:
  - the margraves and electors of Brandenburg with their residence at Berlin-Cölln (from Frederick II's
    palace, 1443–1451, to 1701) and at Potsdam: acts for the whole march or for Brandenburg-Prussia, accessions,
    births, marriages and funerals of the house, treaties. The Edict of Potsdam (1685) is OUT; the Huguenot
    colony in Berlin (its church, school, quarter) is IN.
  - the Kingdom of Prussia (1701–1918), with Berlin and Potsdam as residences; the North German Confederation
    (1867–1871); the German Empire (1871–1918); the Free State of Prussia (1918–1947); the Weimar Republic
    (1919–1933); Nazi Germany (1933–1945): national and Prussian laws (the 1808 Städteordnung is OUT; the first
    Berlin city council election under it, 1809, is IN), Reichstag and Landtag acts, cabinets, elections,
    accessions, treaties signed in the city, Nazi decrees for the whole Reich.
  - the Allied Control Council (1945–1948, acts for all Germany) is OUT; the Allied Kommandatura (acts for
    Berlin) is IN. The GDR government seated in East Berlin (1949–1990): Volkskammer acts, SED congresses,
    state funerals and national acts OUT. Federal German acts (Bonn) are OUT unless Berlin is the subject.
  - reunified Germany with Berlin as seat (Bundestag from 1999, federal government): federal laws, elections,
    cabinets, chancellors OUT. The state of Brandenburg seated in Potsdam (from 1990): state-wide acts OUT.
- Berlin as a Land (West Berlin from 1950, all Berlin from 1990) is a city government: its Senate, House of
  Representatives, governing mayors and Land laws are IN (city-state rule). Potsdam city acts are IN.
- Acts about the city are IN even when a higher government makes them: the union of Berlin and Cölln (1307,
  1432, 1709), the Berlin Customs Wall, the Hobrecht Plan (1862), the Greater Berlin Act (1920), Germania
  plans, the sector division (1945), the Wall (1961), the Four Power Agreement on Berlin (1971), the 1991
  capital decision and the move of the Bundestag (1999).
- Main stage (IN as cards): the Berliner Unwille (1448), the Russian and Austrian raids (1757, 1760),
  Napoleon's entry (1806), the March 1848 barricades, the November 1918 revolution in the city (the two
  proclamations), the Spartacist rising (1919), the Kapp Putsch (1920), Rathenau's assassination (1922), the
  Reichstag fire and the book burning (1933), the killings of 30 June 1934 in the city, Kristallnacht in
  Berlin (1938), the deportations from Grunewald and Moabit, the Rosenstrasse protest (1943), 20 July 1944 at
  the Bendlerblock, the air raids, the Battle of Berlin and the surrender at Karlshorst (1945), the blockade
  and airlift (1948–1949), 17 June 1953, the Wall and the escapes, Kennedy (1963) and Reagan (1987), the fall
  of the Wall (1989), the Breitscheidplatz attack (2016). The Day of Potsdam (1933) and the Wannsee Conference
  (1942) are unsure: list them in the report.
- International congresses, summits and games held in the area are IN as city events (the Congress of
  Berlin 1878, the Berlin Conference 1884–1885, the 1936 Olympics, the Potsdam Conference 1945, the 1971
  Four Power talks, the 2006 World Cup final, the 2009 World Athletics Championships).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1237` | prehistoric finds, Bronze Age sites, the Semnones, the Slav Hevelli at Spandau and Sprewanen at Köpenick, Jaxa, Albert the Bear (1157), the Spandau and Köpenick castles | 30 | ~50 |
| `1237_1700` | Cölln (1237) and Berlin (1244), the 1307 union, the Hanse, the Unwille, the palace, the Reformation, the Thirty Years' War, the Great Elector's new towns, the Huguenots, the Academy of Arts | 45 | ~180 |
| `1701_1870` | the royal capital, the 1709 union, Sanssouci, the Brandenburg Gate, the 1757/1760 raids, Napoleon, the university, Schinkel, the first railway (1838), 1848, the Hobrecht Plan, the Red Town Hall | 45 | ~250 |
| `1871_1918` | the imperial capital, the Gründerzeit, the Stadtbahn, the Reichstag building, the U-Bahn (1902), the Captain of Köpenick, the 1918 revolution | 45 | ~250 |
| `1919_1945` | the Spartacists, Greater Berlin (1920), the Kapp Putsch, the Golden Twenties, Tempelhof, 1933, the 1936 Olympics, Kristallnacht, Germania, the bombing, the battle and the surrender | 45 | ~250 |
| `1946_1989` | the sectors, the blockade and airlift, 17 June 1953, the Wall and the escapes, Kennedy, the Four Power Agreement, the 750th anniversary, Reagan, 9 November 1989 | 45 | ~250 |
| `1990_present` | reunification, the capital decision, the Wrapped Reichstag, the Bundestag move, the Hauptbahnhof, the Love Parade, the 2016 attack, BER (2020) | 45 | ~220 |

Expected cards are a guide, not a target. The world grid holds many Berlin events (about 230 lines in the
western_europe cells), so yields may be lower than the expected counts.

### Madrid (2026-11-25)

Area: the Community of Madrid as decided: Madrid city (the Alcázar and Royal Palace, the Plaza Mayor, Puerta del
Sol, the Retiro, the Prado and the Paseo, Atocha, Chamberí, Salamanca, Vallecas, Carabanchel, Barajas, Ciudad
Universitaria, the Casa de Campo, El Pardo), Alcalá de Henares (Complutum, the university, Cervantes), San Lorenzo
de El Escorial (the monastery, Cuelgamuros / Valley of the Fallen), Aranjuez, Chinchón, Getafe (Cerro de los
Ángeles), Leganés, Alcobendas, Móstoles, Torrejón de Ardoz (the air base), Paracuellos de Jarama, Brunete,
Navacerrada, Buitrago del Lozoya, the Lozoya and Canal de Isabel II works, the Jarama valley. Toledo, Segovia,
Guadalajara and Ávila are OUT. Region: western_europe.

- Dates: Spain moved from the Julian to the Gregorian calendar in October 1582 (4 October was followed by
  15 October). Convert earlier dates per policy.md. Muslim Mayrit dates in Hijri convert per policy.md.
- The OUT rule covers each government while the area is its seat:
  - before 1561 the Castilian court travelled: a Cortes or a royal stay in Madrid, Alcalá or Aranjuez
    (the Cortes of Madrid 1329, 1391, 1435; royal births and deaths) is OUT; town charters (fueros), town
    council acts and buildings are IN.
  - the Spanish Habsburg court from 1561 (Philip II makes Madrid the seat; IN as a city event) to 1700, except
    Valladolid 1601–1606 (the move away in 1601 and the return in 1606 are IN as city events); the Bourbons
    (1700–1808, 1814–1868, 1875–1931); Joseph Bonaparte (1808–1813); the First and Second Republics; Franco's
    state (from 1939; the Republic left Madrid for Valencia in November 1936); democratic Spain from 1975:
    national laws, accessions, coronations as ceremonies, royal births, marriages and funerals, Cortes and Congress
    acts, cabinets, national elections, treaties signed in the area (Aranjuez 1752, 1801; Madrid 1526, 1750),
    national court cases. Royal sites as buildings (El Escorial, Aranjuez, El Pardo, the Royal Palace) are IN.
  - the Community of Madrid (from 1983) is the government of the area unit itself: its Assembly, presidents and
    laws are IN, like the city council and mayors.
- Acts about the city are IN even when a higher government makes them: the 1561 court move, Philip III's move
  to Valladolid and back, the Ensanche (Castro plan, 1860), the Canal de Isabel II, the Gran Vía, the metro,
  Franco's planning acts for Madrid, the 1983 statute of the Community.
- Main stage (IN as cards): the Esquilache riots (1766), the Mutiny of Aranjuez (1808), the Dos de Mayo rising
  and the Tres de Mayo shootings (1808), the 1854 Vicalvarada and revolution, the San Gil barracks rising (1866),
  Prim's assassination (1870), the regicide attempt on the royal wedding (1906), Canalejas's assassination at
  Puerta del Sol (1912), Dato's assassination (1921), the Republic proclaimed at Puerta del Sol (1931), the
  burning of the convents (1931), Calvo Sotelo's killing (1936), the Montaña barracks (1936), the siege and
  bombing of Madrid (1936–1939), the Paracuellos killings (1936), Casado's coup (1939), Carrero Blanco's
  assassination (1973), the Atocha lawyers' massacre (1977), the 23-F coup in the Congress (1981), the 11-M
  train bombings (2004), 15-M at Puerta del Sol (2011).
- International congresses, summits and games held in the area are IN as city events (the 1982 World Cup final,
  the 1991 Middle East Peace Conference, the NATO summits of 1997 and 2022, COP25 in 2019). National party
  congresses and the Valley of the Fallen exhumation of Franco (2019) are unsure: list them in the report.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1561` | prehistoric sites of the Manzanares and Jarama, Complutum, Visigothic sites, Muslim Mayrit (Muhammad I's fort), the Christian conquest (1085), the fueros, medieval Madrid and Alcalá, Cisneros's university (1499) | 40 | ~120 |
| `1561_1807` | the court arrives, El Escorial, the Plaza Mayor, the Buen Retiro, the Valladolid interval, the Bourbon palace, Charles III's city (Prado, Puerta de Alcalá, Botanic Garden), the Esquilache riots, Aranjuez | 45 | ~250 |
| `1808_1930` | 1808, the French years, the Prado museum, the Canal de Isabel II, the Ensanche, the 1854 and 1868 revolutions, the first railway and tram, the metro (1919), the Gran Vía, the Telefónica | 45 | ~280 |
| `1931_1975` | the Republic at Sol, the convent burnings, the siege, Franco's Madrid, the Valley of the Fallen, the Castellana, the 1960s growth, the 1973 assassination | 45 | ~250 |
| `1976_present` | the Transition, Atocha 1977, the Movida, 23-F, the 1982 World Cup, the 1991 conference, Barajas T4, 11-M, 15-M, Madrid Río, the 2022 NATO summit | 45 | ~250 |

Expected cards are a guide, not a target. The world grid holds about 90 Madrid lines in the western_europe cells.

### Chicago (2026-11-25)

Area: the metropolitan area as decided: Cook County (Chicago with the Loop, the river and its branches, the
lakefront and Lake Michigan shore, Fort Dearborn site, Hyde Park, Pullman, Bronzeville, Back of the Yards and the
Union Stock Yards, Maxwell Street, O'Hare, Midway, Evanston, Oak Park, Cicero), the collar counties (DuPage, Kane,
Lake, McHenry, Will: Joliet, Aurora, Elgin, Naperville, Waukegan, the Argonne site, Fermilab, Lockport and the
I&M Canal) and northwest Indiana (Lake and Porter counties: Gary, Hammond, East Chicago, Whiting, the Indiana Dunes).
Kenosha (Wisconsin) and Kankakee are OUT. Region: north_america.

- Chicago was never a national or state capital (Illinois: Kaskaskia, Vandalia, Springfield; Indiana:
  Indianapolis). So only acts for the whole state or country are OUT: Illinois and Indiana state laws, federal
  laws, presidential acts, national court cases. Acts about the area are IN (the 1837 city charter, the I&M Canal
  acts, the Sanitary District, the 1889 annexations, the Burnham Plan, Chicago court cases).
- Indigenous history in the area is IN (Potawatomi, Miami, Illinois/Peoria villages; the 1795 Greenville and 1833
  Chicago treaties ceding the site are IN as city events; national Indian policy is OUT).
- National party conventions and congresses held in the area are IN as city events (the 1860 Wigwam convention,
  the 1932 and 1968 conventions; the 1893 World's Columbian Exposition and the Parliament of Religions; the 1933
  Century of Progress; the 1959 Pan American Games; the 1994 World Cup opening; the 2012 NATO summit).
- Main stage (IN as cards): the Fort Dearborn battle (1812), the Great Fire (1871), the 1877 railroad strike in
  the city, Haymarket (1886) and the trial and hangings, the Pullman strike (1894), the Eastland disaster (1915),
  the 1919 race riot, the St. Valentine's Day massacre (1929), the Memorial Day massacre (1937), the 1966 open
  housing marches, the 1968 riots and the convention protests, Fred Hampton's killing (1969), the 1995 heat wave.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1833` | prehistoric and Mississippian sites, the portage, Marquette and Jolliet (1673), La Salle, the French mission, du Sable's post, Fort Dearborn (1803, 1812, 1816), the Potawatomi | 30 | ~60 |
| `1833_1871` | the town and city charters, the 1833 treaty, the I&M Canal (1848), the railroads, the Board of Trade, raising the city, the Wigwam, Camp Douglas, the stock yards, the water tower, the Great Fire | 45 | ~200 |
| `1872_1918` | the rebuilding, the skyscrapers, Haymarket, Hull House, the 1893 fair, the L, Pullman, the river reversal (1900), the Burnham Plan, the Eastland, the Great Migration | 45 | ~280 |
| `1919_1955` | the race riot, the Capone years, 1929, the Century of Progress, the Depression, the Manhattan Project pile (1942), O'Hare, the first Daley election (1955) | 45 | ~250 |
| `1956_present` | the Daley machine, expressways and housing projects, 1966 and 1968, Sears Tower, Harold Washington, the 1992 flood, the Bulls, Millennium Park, Obama, the 2012 NATO summit | 45 | ~250 |

Expected cards are a guide, not a target.

### São Paulo (2026-11-25)

Area: the São Paulo Metropolitan Region (39 municipalities: São Paulo with the Pátio do Colégio, the Triangle,
Luz, Brás, Mooca, Bixiga, Liberdade, Ipiranga, Avenida Paulista, Pinheiros, the Tietê and Pinheiros rivers;
Guarulhos with the airport; the ABC (Santo André with Santo André da Borda do Campo, São Bernardo do Campo, São
Caetano do Sul, Diadema); Osasco; Mogi das Cruzes; Santana de Parnaíba; Embu; the Cantareira and Billings and
Guarapiranga reservoirs) plus Santos and São Vicente on the coast (the port, the 1532 town, the Serra do Mar road
and railway down to them). Campinas, Jundiaí, Sorocaba and Cubatão's industrial zone outside these towns are OUT.
Region: latin_america.

- Dates: Portugal and its colonies moved to the Gregorian calendar in October 1582.
- The OUT rule covers each government while the area is its seat: the Captaincy of São Vicente with its seat at
  São Vicente (1532 to about 1681) and later in São Paulo; the Captaincy of São Paulo (1709–1821); the Province of
  São Paulo (1822–1889); the State of São Paulo (from 1889): acts for the whole captaincy, province or state,
  governors' and presidents' appointments, state elections and state laws. Brazil's national governments never sat
  here: national laws, emperors' and presidents' acts are OUT unless the area is the subject. Acts about the city
  are IN (the 1711 city status, the Faculty of Law (1827), the Santos railway concession, city plans, the metro,
  mayors and the city council).
- Main stage (IN as cards): Pedro I's Cry of Ipiranga (7 September 1822), the 1924 revolt and the bombardment of
  the city, the 1932 Constitutionalist Revolution (the MMDC killings of 23 May, the city's war effort), the 1968
  student fights (Rua Maria Antônia), Vladimir Herzog's death at DOI-CODI (1975) and the ecumenical service, the
  ABC metalworkers' strikes (1978–1980), the Diretas Já rally at Praça da Sé (1984), the Carandiru massacre (1992),
  the 2006 PCC attacks, the June 2013 protests.
- International and national congresses, summits and games held in the area are IN as city events (the 1922 Week of
  Modern Art, the São Paulo Biennial (1951), the 1963 Pan American Games, the 2014 World Cup opening).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1554` | sambaquis and prehistoric sites, the Tupiniquim, João Ramalho, Martim Afonso founds São Vicente (1532), the first sugar mill, Santos (1546), Santo André da Borda do Campo (1553) | 25 | ~50 |
| `1554_1821` | the Jesuit college (1554), the 1560s wars and the move from Santo André, the bandeiras, the 1711 city charter, the captaincy seat, churches and convents, the Calçada do Lorena | 45 | ~150 |
| `1822_1929` | the Cry of Ipiranga, the Faculty of Law, the Santos railway (1867), coffee, immigrants, Brás and the Hospedaria, abolition, Avenida Paulista, the Municipal Theatre, the 1917 general strike, the 1922 Week of Modern Art, the 1924 revolt | 45 | ~250 |
| `1930_1984` | 1932, the University of São Paulo (1934), the Prestes Maia avenues, the Martinelli and Copan, the Biennial, Ibirapuera (1954), the ABC car industry, the metro (1974), the Joelma fire, Herzog, the ABC strikes, Diretas Já | 45 | ~250 |
| `1985_present` | redemocratisation, Erundina, Carandiru, the Rodoanel, the Paulista Museum and MASP, the 2006 attacks, the 2013 protests, the 2014 World Cup, the 2014–2015 water crisis, the Formula 1 race at Interlagos | 45 | ~250 |

Expected cards are a guide, not a target.

### Lagos (2026-11-26)

Area: Lagos State as decided (Lagos Island with Isale Eko, the Iga Idunganran palace, the Marina and Tinubu Square;
Ikoyi; Victoria Island and Lekki; Ebute Metta, Yaba, Surulere, Mushin, Apapa with the port, Ajegunle; Ikeja with the
airport and the cantonment; Agege; Badagry with the slave market, the Agia tree and the first storey building; Epe;
Ikorodu; the Lagos Lagoon, Five Cowrie Creek and the Lekki coast). Ota, Abeokuta, Ijebu-Ode, Porto-Novo and Ouidah are
OUT. Region: subsaharan_africa.

- The Kingdom of Lagos (the Obas of Lagos, the Idejo chiefs, the Eko court) is a city government: its successions,
  wars and acts are IN. Benin overlordship and Benin acts for the whole kingdom are OUT unless Lagos is the subject.
- The Colony of Lagos (1862–1906) is a city government (the colony and the area are about the same): its governors,
  ordinances and works are IN. The OUT rule covers each government while the area is its seat for a larger
  territory: the Colony and Protectorate of Southern Nigeria (1906–1914), the Colony and Protectorate of Nigeria
  (1914–1960) and the Federation and Federal Republic of Nigeria (1960 to 12 December 1991, the move to Abuja):
  amalgamation, constitutions, national elections, cabinets, heads of state, national laws and decrees, coups that
  are not fought in the city. Acts about the city are IN (the 1861 cession, the Lagos Town Council (1917), the
  Lagos Executive Development Board, the Federal Territory (1954), the creation of Lagos State (1967), the capital
  move decree (1976) and the move (1991)).
- Lagos State (from 1967; seat at Ikeja from 1976) covers the whole area: it is a city government (city-state
  rule). Its governors, the House of Assembly and state laws are IN.
- Main stage (IN as cards): the British bombardment of Lagos (1851), the 1908 water-rate protests, the 1929
  women's tax protests in the city, the 1945 general strike, the 1949 Iva Valley reaction protests in the city,
  independence night at the Racecourse (1960) is unsure (list it in the report), the January 1966 coup killings in
  the city, the 1976 assassination of Murtala Mohammed, FESTAC '77, the 1990 Orkar coup attempt at Dodan Barracks,
  the June 12 protests (1993), the Ikeja cantonment explosion (2002), the 2012 Occupy Nigeria protests in the city,
  the #EndSARS protests and the Lekki toll gate shooting (2020).
- International congresses, festivals and games held in the area are IN as city events (FESTAC '77, the 1973 All
  Africa Games, the 1980 African Cup of Nations, OAU summits held in Lagos).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1861` | prehistoric finds, the Awori settlement of Iddo and Ebute Metta, the Benin war camp (Eko), Ashipa and the Obas, the Portuguese name (1472), the slave trade at Lagos and Badagry, Kosoko and Akitoye, the missions at Badagry (1842), the 1851 bombardment, the consulate | 35 | ~100 |
| `1861_1959` | the cession (1861), the colony, the Brazilian returnees, the Saro, the Lagos railway (1896–1901), the Eleko affair, Herbert Macaulay, the Town Council, the Yaba Higher College, Ikoyi, the 1945 strike, the Federal Territory (1954) | 45 | ~200 |
| `1960_1990` | independence, the 1966 coups in the city, the civil war years, Lagos State (1967), the oil boom, the National Theatre and FESTAC, the Third Mainland Bridge, the capital move decree, the 1990 coup attempt | 45 | ~150 |
| `1991_present` | the capital move to Abuja (1991), June 12, the Ikeja explosion, the Lekki free zone, Eko Atlantic, the BRT and the Blue Line rail (2023), Ebola (2014), #EndSARS (2020), the Dangote refinery (2023) | 45 | ~180 |

Expected cards are a guide, not a target.

### Johannesburg (2026-11-26)

Area: Gauteng Province as decided (Johannesburg with the CBD, Ferreirasdorp, Braamfontein, Hillbrow, Sophiatown,
Alexandra, Soweto with Orlando and Kliptown, Melville Koppies; the Witwatersrand mines and towns: Krugersdorp,
Roodepoort, Germiston, Boksburg, Benoni, Springs, Randfontein; Pretoria/Tshwane with Church Square, the Union
Buildings, the Voortrekker Monument, Mamelodi, Atteridgeville; Sharpeville, Vereeniging, Vanderbijlpark and Sebokeng;
Kempton Park with OR Tambo airport; the Cradle of Humankind (Sterkfontein, Swartkrans, Kromdraai, Rising Star) and
Cullinan). Taung, Mapungubwe, Rustenburg, Marikana and Hartbeespoort's dam in North West are OUT. Region:
subsaharan_africa.

- The OUT rule covers each government while the area is its seat: the South African Republic (ZAR, Transvaal) with
  its seat at Pretoria (from 1860); the Transvaal Colony (1902–1910); the Union of South Africa (1910–1961) and the
  Republic (from 1961) with Pretoria as administrative capital; the Transvaal Province (1910–1994, seated in
  Pretoria); Gauteng Province (from 1994, seated in Johannesburg): national and provincial laws (apartheid laws
  such as the Population Registration Act and the Group Areas Act are OUT), parliaments, cabinets, presidents,
  elections, treaties and conventions signed in the area (the Pretoria Convention 1881). Acts about the area are IN
  (the proclamation of the Johannesburg goldfields (1886), Pretoria's founding, the Johannesburg municipality
  (1897), the Natives (Urban Areas) acts applied to Johannesburg townships, the Sophiatown and Alexandra removals,
  Soweto's naming (1963), the Tshwane and City of Johannesburg metros (2000)).
- Main stage (IN as cards): the siege of Pretoria (1880–1881), the Jameson Raid ending at Doornkop (1896), the
  British capture of Johannesburg and Pretoria (1900), the Vereeniging peace talks (1902), the 1913 and 1922 Rand
  strikes and the Rand Rebellion, the 1946 African mine workers' strike, the Congress of the People and the
  Freedom Charter at Kliptown (1955), the Treason Trial (1956–1961), the Women's March to the Union Buildings
  (1956), the Sharpeville massacre (1960), the Rivonia raid (1963) and the Rivonia Trial (1963–1964), the Soweto
  uprising (1976), the Church Street bombing (1983), the Vaal uprising (1984), Boipatong (1992), the assassination
  of Chris Hani (1993), the Shell House shooting (1994). The 1994 presidential inauguration at the Union Buildings
  is unsure: list it in the report.
- International congresses, summits and games held in the area are IN as city events (the 1995 Rugby World Cup
  final at Ellis Park, the 2002 Earth Summit, the 2010 FIFA World Cup final at Soccer City, BRICS summits in
  Johannesburg, the 2025 G20 summit).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1886` | the hominin sites (Sterkfontein, Swartkrans, Kromdraai, Rising Star), Stone Age and Iron Age sites, the Tswana towns (Kweneng, Kaditshwene is OUT), Mzilikazi's Ndebele (1820s–1837), the Voortrekkers, Pretoria (1855), the ZAR capital (1860), the siege of Pretoria (1880–1881) | 35 | ~80 |
| `1886_1947` | the gold discovery and the proclamation (1886), the mining camp and the Rand, the Corner House, the Jameson Raid, the 1900 capture, Gandhi in Johannesburg, the Union Buildings (1913), the 1922 rebellion, Wits University, Sophiatown, Orlando, the 1946 strike | 45 | ~220 |
| `1948_1993` | the townships and removals, Kliptown, the Women's March, Sharpeville, Rivonia, Soweto 1976, the Carlton Centre, the Church Street bomb, the Vaal uprising, the 1980s states of emergency in the townships, Mandela's release rally at Soccer City (1990), Boipatong, Hani | 45 | ~220 |
| `1994_present` | Shell House, the 1995 Rugby World Cup final, Gauteng and the metros, the Constitutional Court at Constitution Hill, Gautrain (2010), the 2010 World Cup, the 2008 xenophobic attacks, the 2021 unrest, Hillbrow and the 2023 Marshalltown fire, the 2025 G20 summit | 45 | ~180 |

Expected cards are a guide, not a target.

### Buenos Aires (2026-11-26)

Area: Greater Buenos Aires as decided: the Autonomous City (CABA: the Plaza de Mayo with the Cabildo, the Casa Rosada
and the cathedral; San Telmo, La Boca and the Riachuelo, Monserrat, Retiro, Recoleta, Palermo, Belgrano, Flores,
Puerto Madero, the Costanera and the Río de la Plata shore) and the 24 partidos of the conurbation (Avellaneda,
Lanús, Lomas de Zamora, Quilmes, La Matanza, Morón, San Isidro, Vicente López, San Fernando, Tigre with the delta
towns, San Martín, Tres de Febrero, Merlo, Moreno, Ezeiza with the airport, Esteban Echeverría and the rest). La
Plata, Luján, Pilar, Escobar, Campana, Zárate and Colonia del Sacramento are OUT. Region: latin_america.

- Dates: Spain and its colonies moved to the Gregorian calendar in October 1582.
- The OUT rule covers each government while the area is its seat for a larger territory: the Governorate of the
  Río de la Plata (from 1617), the Viceroyalty of the Río de la Plata (1776–1810), the Primera Junta, the
  Triumvirates and the Directorate (1810–1820), the Province of Buenos Aires with its governors seated in the city
  (to 1880; Rosas's acts for the Confederation, 1829–1852), the State of Buenos Aires (1852–1861) and the Argentine
  national government (from 1862): viceregal, provincial and national laws, decrees, elections, presidents,
  cabinets, Congress, treaties, coups that are not fought in the streets. Acts about the city are IN (the 1580
  founding, the cabildo's acts, the 1880 federalisation of the city, the 1887 annexation of Flores and Belgrano,
  the city plans, the subway (1913), the 1994 city autonomy).
- The cabildo (to 1821), the municipality and its intendentes, and the Autonomous City (from 1996, with its Head of
  Government and Legislature) are city governments: IN (city-state rule). Province of Buenos Aires acts after 1880
  (seat at La Plata) are OUT unless the area is the subject.
- Main stage (IN as cards): the British invasions (1806, 1807), the open cabildo and the May Revolution (22–25 May
  1810), the 1871 yellow fever epidemic, the 1880 battles in the city, the Revolution of the Park (1890), the
  Tragic Week (1919), the 1930 coup march on the Casa Rosada, 17 October 1945 in the Plaza de Mayo, the bombing of
  the Plaza de Mayo (16 June 1955) and the church burnings, the Mothers of the Plaza de Mayo (1977) and ESMA, the
  1982 Plaza rallies, the Israeli embassy (1992) and AMIA (1994) bombings, the December 2001 riots, Cromañón (2004).
  Presidential inaugurations are OUT.
- International congresses, summits and games held in the area are IN as city events (the 1951 Pan American Games,
  the 1978 World Cup final at the Monumental, the 2018 Youth Olympics, the 2018 G20 summit).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1810` | Querandí sites, Solís (1516), Mendoza's first founding (1536) and its end (1541), Garay's second founding (1580), the cabildo, the port and smuggling, the governorate (1617), the Jesuits, the viceroyalty (1776), the British invasions | 35 | ~120 |
| `1810_1879` | the May Revolution, the 1820 anarchy in the city, Rivadavia's city works, Rosas and the Mazorca, the 1845–1850 blockades, Caseros (1852, OUT unless in the area), the first railway (1857), the 1871 yellow fever, the Teatro Colón (first, 1857) | 45 | ~200 |
| `1880_1945` | federalisation, the port (Puerto Madero), the Avenida de Mayo, immigration and the conventillos, 1890, the centenary (1910), the subway (1913), the Tragic Week, tango, the Obelisk (1936), the Avenida 9 de Julio, 17 October 1945 | 45 | ~250 |
| `1946_1983` | Perón's Buenos Aires, Ezeiza airport (1949), the 1955 bombing, the villas miseria, the Ezeiza massacre (1973), the junta years and ESMA, the Mothers, the 1978 World Cup, the 1982 rallies | 45 | ~220 |
| `1984_present` | democracy, the city autonomy (1996), the embassy and AMIA bombings, 2001, Cromañón, the Metrobus, the 2018 Youth Olympics and G20, the 2022 World Cup celebrations at the Obelisk | 45 | ~220 |

Expected cards are a guide, not a target.

### Los Angeles (2026-11-26)

Area: the metropolitan area as decided: Los Angeles County (Los Angeles with the Plaza and Olvera Street,
Downtown, Hollywood, Watts, Boyle Heights, Venice, the San Fernando Valley, San Pedro and the port; Long Beach;
Pasadena; Santa Monica; Burbank; Glendale; Malibu; Catalina Island; the Los Angeles River), Orange County (Anaheim,
Santa Ana, Irvine, Mission San Juan Capistrano, Huntington Beach, Newport Beach) and the Inland Empire (Riverside
and San Bernardino counties: Riverside, San Bernardino, Ontario, Palm Springs and the Coachella Valley, Joshua Tree,
Big Bear). Ventura County, Santa Barbara and San Diego County are OUT. Region: north_america.

- The OUT rule covers Alta California's government while the area was its seat (the Mexican congress named Los
  Angeles the capital in 1835; Governor Pío Pico governed from Los Angeles in 1845–1847): acts for all Alta
  California in those years. Otherwise Los Angeles was never a state or national capital: only acts for the whole
  of California, Mexico or the United States are OUT (state and federal laws, presidential acts, national court
  cases). Acts about the area are IN (the 1781 founding, the 1850 city and county, the Owens Valley aqueduct, the
  Colorado River Aqueduct, the freeway plans, city charters and mayors, LA court cases).
- Indigenous history is IN (the Tongva, Tataviam, Acjachemen, Serrano and Cahuilla villages; the missions San
  Gabriel (1771), San Juan Capistrano (1776) and San Fernando (1797)).
- Main stage (IN as cards): the Battle of Dominguez Rancho (1846) and the Battles of Río San Gabriel and La Mesa
  (1847), the Treaty of Cahuenga (1847), the Chinese massacre (1871), the Los Angeles Times bombing (1910), the St.
  Francis Dam failure (1928), the Zoot Suit Riots (1943), the Watts riots (1965), Robert F. Kennedy's
  assassination at the Ambassador Hotel (1968), the East LA Chicano Moratorium (1970), the 1992 riots, the
  Northridge earthquake (1994), the January 2025 wildfires, the June 2025 immigration-raid protests and the troop
  deployment in the city.
- International congresses, summits, games and fairs held in the area are IN as city events (the 1932 and 1984
  Olympics, the 1994 World Cup final at the Rose Bowl, the 2026 World Cup matches; Academy Awards ceremonies are
  arts cards).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1781` | the La Brea tar pits finds, Los Angeles Man and early sites, the Tongva villages (Yaanga), Cabrillo (1542), Vizcaíno (1602), Portolà (1769), the San Gabriel mission (1771), Anza (1774), San Juan Capistrano (1776) | 35 | ~70 |
| `1781_1849` | the pueblo's founding (1781), the Plaza church, San Fernando (1797), the ranchos, Mexican independence and secularisation, the capital years, the 1846–1847 battles, Cahuenga, the gold rush years | 45 | ~120 |
| `1850_1919` | the city and county (1850), the 1871 massacre, the railroads (1876, 1885), the boom of the 1880s, oil (1892), the port at San Pedro, Hollywood and the film industry, the Times bombing, the aqueduct (1913), Orange County (1889) and the citrus belt | 45 | ~220 |
| `1920_1964` | the 1920s boom, the City Hall (1928), the St. Francis Dam, the 1932 Olympics, the Hoover Dam power, the aircraft industry, the Zoot Suit Riots, the freeways, Disneyland (1955), the Dodgers and Chavez Ravine | 45 | ~250 |
| `1965_present` | Watts, RFK, the Moratorium, Bradley, the 1984 Olympics, the Metro Rail (1990), 1992, Northridge, the Getty Center, the 2025 fires and protests, the 2028 Olympics preparations | 45 | ~250 |

Expected cards are a guide, not a target.

### Sydney (2026-11-26)

Area: Greater Sydney as decided (Sydney Cove and The Rocks, the CBD, Port Jackson and its harbour islands, Botany
Bay with La Perouse and Kurnell, Parramatta, Windsor and the Hawkesbury towns, Liverpool, Penrith, Campbelltown,
Castle Hill and Rouse Hill, Bondi, Manly, Cronulla) plus the Blue Mountains (Katoomba,
Leura, Blackheath, the 1813 crossing route) and Wollongong (the Illawarra coast, Port
Kembla). The Central Coast, Newcastle, Lithgow, the Jenolan Caves and Canberra are OUT. Region: oceania.

- The OUT rule covers each government while the area is its seat for a larger territory: the Colony of New South
  Wales (1788–1901; its governors and Legislative Council acted for a colony that once included Victoria,
  Queensland, Tasmania and New Zealand) and the State of New South Wales (from 1901): colony-wide and state-wide
  laws and acts, governors' commissions, premiers, cabinets, state elections. The early settlement is the colony's
  whole life: the governors' orders for Sydney, Parramatta and the Hawkesbury, the first buildings, the convict
  works and the town plans are IN. The Commonwealth never sat in Sydney (Melbourne 1901–1927, then Canberra):
  federal acts are OUT unless the area is the subject. Acts about the city are IN (the 1842 incorporation of
  Sydney, the Sydney Harbour Bridge Act, the County of Cumberland plan, the Opera House, the city councils and
  lord mayors, the Greater Sydney Commission).
- Aboriginal history in the area is IN (the Eora, Darug, Dharawal, Guringai and Gundungurra peoples, rock
  engravings, Bennelong and Pemulwuy, the frontier wars of the Hawkesbury and Appin).
- Main stage (IN as cards): the arrival of the First Fleet and the flag at Sydney Cove (26 January 1788), the
  Battle of Parramatta (1797), the Castle Hill convict rising (1804), the Rum Rebellion (1808), the Appin massacre
  (1816), the 1938 Day of Mourning, de Groot at the Harbour Bridge opening (1932), the Japanese midget submarine
  attack (1942), the 1970 Vietnam moratorium, the first Mardi Gras (1978), the Hilton bombing (1978), the 1988
  bicentenary protest, the Cronulla riots (2005), the Lindt Café siege (2014), the Bondi Junction stabbings
  (2024), the Bondi Beach Hanukkah shooting (December 2025).
- International congresses, summits and games held in the area are IN as city events (the 1938 Empire Games, the
  2000 Olympics and Paralympics, the 2003 Rugby World Cup final, the 2007 APEC summit, World Youth Day 2008, the
  2023 Women's World Cup final).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1788` | rock shelters and the oldest dates (Parramatta River, Cranebrook, Shaws Creek), shell middens, engravings, the Eora clans, Cook at Kurnell (1770), Banks's plants | 35 | ~60 |
| `1788_1850` | the First Fleet, the 1789 smallpox, Bennelong, Parramatta and the Hawkesbury, Pemulwuy, the Castle Hill rising, the Rum Rebellion, Macquarie's town, the Blue Mountains crossing (1813), the Bank of NSW (1817), the 1842 city council, the end of transportation (1840) | 45 | ~200 |
| `1851_1913` | the gold years, the university (1850 Act, 1852 opening), the first railway (1855), the GPO, the 1891 strike, the plague of 1900, Federation day in Centennial Park (1901), Bondi, the Illawarra mines, the 1913 naming of the Harbour Bridge plans | 45 | ~220 |
| `1914_1969` | the war years, the 1919 flu, the Harbour Bridge (1932), the 1938 Day of Mourning and Empire Games, the 1942 submarine attack, postwar migration, the Opera House competition (1957) and works, Utzon's exit (1966) | 45 | ~220 |
| `1970_present` | the moratorium, the green bans, the Opera House opening (1973), Granville (1977), Mardi Gras, the bicentenary, the 1994 fires, the 2000 Olympics, Cronulla, APEC, the Lindt siege, the 2019–2020 fires, the metro (2019), Western Sydney Airport | 45 | ~250 |

Expected cards are a guide, not a target.

### Singapore (2026-11-26)

Area: Singapore island and its islands (the Singapore River and the old town, Fort Canning, Kampong Glam, Chinatown,
Little India, Tanjong Pagar, Keppel Harbour, Changi, Jurong, Sentosa (Blakang Mati), Pulau Ubin, Pulau Tekong, the
causeway) plus Johor Bahru (the city, the Istana Besar, the Sultan Abu Bakar Mosque, Iskandar Puteri, Pasir Gudang,
the Johor Strait). Johor Lama, Kota Tinggi, Muar, Batam, Bintan and Riau are OUT. Region: southeast_asia.

- Singapore: the Straits Settlements government seated in Singapore (1832–1946; Penang and Malacca too) and
  the British Malaya commands seated there are OUT for acts for all the Settlements or all Malaya; the Japanese
  military administration of Malaya seated at Syonan (1942–1945) is OUT for Malaya-wide acts. The Crown Colony of
  Singapore (1946–1959) and the State of Singapore (1959–1963) are city governments: IN. Malaysia (1963–1965) sat
  in Kuala Lumpur: federal acts OUT unless Singapore is the subject. The Republic (from 1965) is a city-state: its
  national acts are IN (city-state rule), but foreign treaties and summits abroad are OUT.
- Johor Bahru: the seat of the Johor sultanate from 1866 (Tanjung Puteri; renamed Johor Bahru in 1862 or 1866, sources differ) and of the state of Johor:
  sultans' accessions and state-wide acts OUT; the town's founding, mosque, palace, railway and causeway are IN.
  Malaysian federal acts are OUT unless the area is the subject.
- Acts about Singapore before 1965 are IN even when a higher government makes them (the 1819 treaty with Hussein
  and the Temenggong, the 1824 treaty of cession, the 1826 Straits Settlements, the 1867 Crown colony, the 1946
  separate colony, self-government (1959), merger (1963) and separation (9 August 1965)).
- Main stage (IN as cards): the 1915 Singapore Mutiny, the Japanese invasion and the fall of Singapore (1942), Sook
  Ching, the Japanese surrender at the Municipal Building (1945), the Maria Hertogh riots (1950), the Hock Lee bus
  riots (1955), the 1956 Chinese middle schools riots, the 1964 race riots, the MacDonald House bombing (1965), the
  Laju incident (1974), SQ117 (1991), the Nicoll Highway collapse (2004), the Little India riot (2013).
- International congresses, summits and games held in the area are IN as city events (the 1971 Commonwealth
  meeting, the 1992 ASEAN summit, the 2010 Youth Olympics, the 2018 Trump–Kim summit, the Shangri-La Dialogue,
  the Formula One night race (2008)).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1819` | Pulau Ujong, Temasek and Wang Dayuan (1330s), the Singapura kingdom and Fort Canning finds, Parameswara, the Portuguese burning of the river mouth (1613), the Johor-Riau years, Johor Bahru's prehistory | 30 | ~40 |
| `1819_1941` | Raffles and Farquhar (1819), the 1822 town plan, the cession (1824), the Straits Settlements, the 1854 riots, Johor Bahru (1855–1866) and Abu Bakar, the Raffles Hotel, the 1915 mutiny, the causeway (1923), the naval base (1938) | 45 | ~220 |
| `1942_1964` | the fall of Singapore, Sook Ching, Syonan, the 1945 surrender, the 1950s riots, Lim Yew Hock, the 1959 elections and self-government, HDB (1960), Jurong, merger, the 1964 riots, Konfrontasi bombs | 45 | ~180 |
| `1965_present` | separation, the MacDonald House bombing, the British withdrawal (1971), Changi Airport (1981), the MRT (1987), SQ117, Nicoll Highway, the Esplanade, Marina Bay Sands, the 2010 Youth Olympics, Lee Kuan Yew's death (2015), COVID-19, the 2024 handover to Lawrence Wong | 45 | ~250 |

Expected cards are a guide, not a target.

### Baghdad (2026-11-26)

Area: Baghdad Governorate as decided (the Round City site, Karkh and Rusafa, Kadhimiya, Adhamiya, Mansour, Karrada,
the Green Zone, Sadr City, Abu Ghraib, Tarmiyah, Mahmudiyah, the Tuwaitha nuclear site, Baghdad airport, the Diyala
mouth) plus Ctesiphon and Seleucia on the Tigris (Salman Pak, Tell Umar, Taq Kasra) and the old sites inside the
governorate (Tell Harmal / Shaduppum, Tell Muhammad, Aqar Quf / Dur-Kurigalzu). Samarra, Kish, Babylon, Kufa, Najaf,
Karbala, Fallujah and Baqubah are OUT. Region: west_asia.

- Dates: convert Islamic (Hijri) dates per policy.md; Ottoman Rumi dates likewise.
- The OUT rule covers each court and government while the area is its seat: the Seleucid court at Seleucia
  (about 305–240 BCE), the Parthian and Sasanian courts at Ctesiphon (about 129 BCE – 637 CE), the Abbasid
  caliphs (762–1258, except the Samarra years 836–892), the Jalayirid sultans (about 1340–1410), the Ottoman
  governors of the eyalet and vilayet of Baghdad (1534–1917) and the Mamluk pashas (1704–1831), the Kingdom of Iraq
  (1921–1958) and the Republic (from 1958): accessions, court events, laws and acts for the whole empire, province
  or country, campaigns abroad, treaties, national elections, cabinets, national court cases. A ruler's palace,
  mosque, wall, gate, canal, bridge, hospital, madrasa, observatory, market, city law or flood and plague relief
  is IN; so are the founding of the Round City (762), the House of Wisdom and the city's quarters.
- Religious authorities (the Nestorian Catholicos at Seleucia-Ctesiphon and then Baghdad, the Abbasid-era
  jurists) are treated like the Holy See: councils and elections OUT unless the city is the subject; building a
  church, mosque, shrine or madrasa is IN.
- Main stage (IN as cards): the Roman and Byzantine sieges of Ctesiphon (116, 165, 198, 283, 363, 628), the Arab
  capture of Ctesiphon (637), the siege of Baghdad (812–813), the 865 siege, the Buyid entry (945), the Seljuk entry
  (1055), the Mongol sack (1258), Timur's sacks (1393, 1401), the Safavid captures (1508, 1623), the Ottoman
  captures (1534, 1638), the 1831 plague and flood, the Battle of Ctesiphon (1915), the British capture (1917), the
  Farhud (1941), the 14 July 1958 revolution in the city, the 1963 coup fighting, the 1969 hangings in Liberation
  Square, Osirak (1981), the Amiriyah shelter (1991), the 2003 invasion and the Firdos statue, Saddam's execution
  (2006), the Karrada bombing (2016), the Tishreen protests (2019), the airport strike on Soleimani (2020).
- International congresses, summits and games held in the area are IN as city events (the 1955 Baghdad Pact
  meeting, the 1978 and 2012 Arab League summits, the 2025 Arab League summit).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre762` | Tell Harmal and the Shaduppum law tablets, Dur-Kurigalzu (Aqar Quf), Seleucia (about 305 BCE), Ctesiphon, the sieges, the Sasanian Taq Kasra, the Synod of Seleucia-Ctesiphon (410, unsure: list), the Arab capture (637) | 35 | ~80 |
| `762_1257` | the Round City (762), Rusafa, the Barmakids' quarter, the House of Wisdom, paper mills (794), the 812–813 siege, the Mustansiriya (1233), the floods and riots, the Buyids and Seljuks in the city, the Nizamiyya (1067) | 45 | ~200 |
| `1258_1916` | the Mongol sack, the Ilkhanid city, the Jalayirids, Timur, the Black and White Sheep, the Safavids and Ottomans, Murad IV (1638), the Mamluk pashas, the 1831 plague, Midhat Pasha's reforms (1869), the tramway (1870), the railway (1914), Ctesiphon (1915) | 45 | ~150 |
| `1917_1978` | the British capture, the 1920 rising in the city, Faisal's capital, the 1941 coup and the Farhud, the 1948 Wathba, the 1958 revolution, the 1963 coups, the 1968 Baath coup, the 1969 hangings, the Development Board buildings, the Al-Shaheed and Victory Arch plans | 45 | ~180 |
| `1979_present` | Saddam's Baghdad, the Iran–Iraq war missiles, Osirak, the 1991 bombing and Amiriyah, sanctions, the 2003 invasion, the Green Zone, Abu Ghraib, the 2006–2007 civil war, the 2016 Karrada bombing, the 2019 protests, the 2020 airport strike, the 2025 Arab League summit | 45 | ~200 |

Expected cards are a guide, not a target.

### Kano (2026-12-01)

Area: the eight metropolitan LGAs as decided (Kano Municipal with the walled city (birni), the city walls (Ganuwa)
and gates, Gidan Rumfa (the emir's palace), Kurmi market, the Central Mosque; Dala with Dala Hill and the dye pits
(Kofar Mata); Gwale; Fagge with Sabon Gari and the Fagge quarter; Nassarawa with the Government Residential Area
and Bompai; Tarauni; Ungogo; Kumbotso) and Mallam Aminu Kano International Airport. The rest of Kano State
(Rano, Karaye, Gaya, Bichi), Katsina, Zaria and Sokoto are OUT. Region: subsaharan_africa.

- Dates: the Kano Chronicle's reign years are late and schematic; give a chronicle-only date confidence `low`
  and say "by the Kano Chronicle" in the event. Convert Hijri dates per policy.md; check edge events at 1463 and
  1807.
- The Hausa kingdom of Kano (the Sarkin Kano, the Kano court, the city and its walls) is a city government: its
  rulers' accessions, depositions, walls, palace, markets, mosques and laws are IN; its wars abroad (against
  Katsina, Zazzau, Kwararafa, Bornu) are OUT unless fought at Kano (sieges and sacks of Kano are IN).
- The Kano Emirate under the Sokoto Caliphate (1807–1903) and after: the emirs of Kano are the city's rulers and
  their accessions, depositions, palace and city works are IN. Acts of the Sokoto caliphs for the whole caliphate
  are OUT unless Kano is the subject (the appointment of an emir of Kano is IN). The Kano civil war (1893–1895) is
  IN where it is fought at the city (the capture of Kano by Yusuf's faction).
- Colonial and national governments: the Northern Nigeria Protectorate (seat Zungeru, then Kaduna), the Northern
  Region and the Federation are not seated in the area; their acts are OUT unless Kano is the subject (the 1903
  capture, the railway reaching Kano (1911), the Kano Native Authority, the emirate reforms). Kano State (from
  1967, seat in the city) covers much more than the area: the OUT rule covers its governors, state elections and
  state laws, except acts about the city (the 2019 split of the emirate, the 2020 deposition and the 2024
  reinstatement of Sanusi as emir, the city's markets, roads, light rail).
- Main stage (IN as cards): the Fulani taking of Kano (about 1807), Barth's visit (1851), the British capture (3
  February 1903), the 1953 Kano riot, the Maitatsine uprising (December 1980) and the 1982 and 1984 aftershocks in
  the city, the 1991 Bonnke riots, the 2000 and 2001 riots, the 20 January 2012 Boko Haram bombings, the 2014
  Central Mosque bombing, the 2014 Federal College of Education attacks, the 2020 and 2024 emirship crises at the
  palace, the 2024 #EndBadGovernance protests in the city.
- The Durbar, Kurmi market, the dye pits and the groundnut pyramids are dated where a source gives a year.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1463` | Dala Hill, Bagauda (by the Chronicle, about 999), the first walls, the Kano Chronicle's sarakuna, Islam with the Wangarawa under Yaji (about 1380), Kurmi market's start, Kanajeji | 30 | ~50 |
| `1463_1806` | Muhammad Rumfa (Gidan Rumfa, the Kurmi market, the walls extended, al-Maghili's visit and *The Obligations of Princes*), Kisoki, the Katsina and Kwararafa sieges of Kano, Bornu tribute, Leo Africanus on Kano, the 1671 Kwararafa sack, the 18th-century merchants | 45 | ~80 |
| `1807_1902` | the jihad takes Kano, Sulaimanu and Ibrahim Dabo, the new palace works, Clapperton (1824, 1826) and Barth (1851), the cloth and leather trade, the Kano civil war (1893–1895), Aliyu Babba | 45 | ~90 |
| `1903_1959` | the British capture (1903), Abbas as emir, the railway (1911), the groundnut pyramids, Sabon Gari, the Kano airport (1936, wartime), Abdullahi Bayero, the School for Arabic Studies, the 1953 riot, Ado Bayero's predecessor Sanusi I (1953) | 45 | ~130 |
| `1960_present` | Ado Bayero (1963–2014), Kano State (1967), Abdullahi Bayero College and Bayero University (1975/1977), the 1980 Maitatsine uprising, the 1991 and 2000s riots, Sharia (2000), the 2012 and 2014 bombings, Sanusi II (2014, deposed 2020, back 2024), the emirate split (2019), the light rail, Dangote's Kano links | 45 | ~150 |

Expected cards are a guide, not a target.

### Marrakech (2026-12-01)

Area: Marrakech prefecture as decided (the medina with the Koutoubia, Jemaa el-Fnaa, the souks, the Ben Youssef
mosque and madrasa, the mellah, the Kasbah with the Saadian tombs, El Badi and the royal palace, Bahia Palace; the
Agdal and Menara gardens; Guéliz and Hivernage; the Palmeraie; the Tensift by the city; Marrakech-Menara airport)
plus Aghmat (Aghmat-Ourika ruins, the tomb of al-Mu'tamid). Tinmel, the Ourika valley, Essaouira and Fez are OUT.
Region: north_africa.

- Dates: convert Hijri dates per policy.md; check edge events at 1070, 1269, 1524, 1913 and 1956. The founding is
  given as 1062 by some sources and 1070 by others: use the year the source names, and write the other as
  disputed.
- Aghmat before 1070 (the Maghrawa and Banu Ifran lords, the Almoravid capture (about 1058), Zaynab al-Nafzawiyya)
  is IN.
- The OUT rule covers each court while Marrakech is its seat: the Almoravids (about 1070–1147), the Almohads
  (1147–1269), the Saadians (1524/25–1659) and the Alaouite sultans when the court resides in the city (it moved
  between Fez, Meknes, Rabat and Marrakech): accessions, empire-wide laws and acts, campaigns abroad (al-Andalus,
  Ifriqiya, Songhay), treaties. A ruler's palace, mosque, minaret, madrasa, wall, gate, garden, khettara, hospital,
  mellah, city law or plague and famine relief is IN; so are battles and sieges at the city (the Almohad siege of
  1147, the Merinid capture of 1269, the Saadian capture, the 1912 al-Hiba occupation and the French entry).
- Between 1269 and 1524 the capital is Fez: Marrakech is a provincial city and its governors, revolts and
  buildings are IN; Merinid acts for the whole realm are OUT.
- The pasha of Marrakech (Thami El Glaoui, 1912–1956) is a city ruler: his acts in the city are IN. The French
  Protectorate's acts (seat Rabat) and Moroccan national acts (Rabat) are OUT unless Marrakech is the subject
  (the Prost plan for Guéliz, the 1953 Glaoui petition and the proclamation of Ben Arafa in Marrakech are unsure:
  list them in the report).
- Main stage (IN as cards): the Almohad capture and massacre (1147), the Merinid capture (1269), the Saadian entry,
  the 1912 al-Hiba occupation and the Battle of Sidi Bou Othman, the French entry (September 1912), the 1984
  bread riots in the city, the 2011 Argana café bombing, the 2018 Imlil murders are OUT (outside the area), the
  2023 Al Haouz earthquake damage in the medina.
- International congresses held in the area are IN as city events (the 1994 Marrakesh Agreement and the WTO
  founding meeting, COP7 (2001), COP22 (2016), the 2018 Global Compact for Migration, the 2023 IMF and World Bank
  meetings, Africa Cup of Nations matches in the city).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1070` | prehistoric finds in the Haouz, Aghmat and the Masmuda, the Maghrawa and Banu Ifran lords, the Barghawata wars near Aghmat, the Almoravid capture of Aghmat (about 1058), Abu Bakr ibn Umar, Zaynab, the founding debate (1062/1070) | 30 | ~35 |
| `1070_1268` | Yusuf ibn Tashfin's city, the Almoravid wall (1126), the Qubba Ba'adiyn, al-Mu'tamid at Aghmat (died 1095), the khettara, the Almohad siege (1147), the Koutoubia (both mosques), the Kasbah (1185), the Mansouria, the Agdal and Menara, the Almohad hospital, Ibn Rushd and Ibn Tufayl at the court in the city | 45 | ~110 |
| `1269_1523` | the Merinid capture (1269), the Ben Youssef mosque rebuildings, Merinid governors, the Hintata emirs of Marrakech, the Portuguese raids near the city (1515), the Saadian approach | 35 | ~45 |
| `1524_1912` | the Saadian capital, the mellah (about 1557), the Ben Youssef madrasa (1564–65), the Saadian tombs, El Badi (1578), Ahmad al-Mansur's city, the 1603–1627 civil wars in the city, the Alaouite capture, Moulay Ismail strips El Badi, Mohammed ben Abdallah's works, Dar el-Bacha, Bahia Palace, the 1912 al-Hiba occupation | 45 | ~130 |
| `1913_1955` | Thami El Glaoui as pasha, Guéliz and the Prost plan, La Mamounia (1923), the Majorelle garden (1923/1931), the railway (1928), the airfield, Churchill's visits (1936, 1943 with Roosevelt), the 1953 Ben Arafa events in the city | 45 | ~110 |
| `1956_present` | independence in the city and the fall of El Glaoui, the 1960s tourism, the 1984 riots, the 1985 UNESCO listing of the medina, the Marrakesh Agreement (1994), the Marrakech International Film Festival (2001), COP7 and COP22, the Argana bombing (2011), the 2023 earthquake, the 2023 IMF and World Bank meetings | 45 | ~160 |

Expected cards are a guide, not a target.

### Jerusalem (2026-12-01)

Area: the municipality on both sides of the 1949 line as decided (the Old City with its four quarters, the Temple
Mount / Haram al-Sharif, the Western Wall, the Church of the Holy Sepulchre, the Citadel and the walls and gates;
the City of David and the Gihon spring; Mount Zion; the Mount of Olives; the Kidron valley and Silwan; Sheikh
Jarrah, the American Colony; West Jerusalem with Mea Shearim, Rehavia, Givat Ram (the Knesset, the Israel Museum),
Mount Scopus, Mount Herzl and Yad Vashem, Ein Karem, Ramat Rachel, Deir Yassin / Givat Shaul) plus Bethany
(al-Eizariya) and Bethlehem (the Church of the Nativity, Rachel's Tomb, Beit Sahour). Qumran, Jericho, Hebron,
Ramallah, Emmaus and Herodium are OUT. Region: west_asia.

- Dates: convert Hebrew, Seleucid-era, Hijri and Ottoman Rumi dates per policy.md. Before about 850 BCE the
  dates of the biblical kings are modern reconstructions: David's capture of the city (about 1000 BCE) and
  Solomon's Temple (about 960 BCE) are `disputed` with "(conventional biblical date)" in the event. From the
  9th century BCE a king's date that Assyrian or Babylonian records anchor is normal (Sennacherib's siege 701,
  the 597 capture by the Babylonian Chronicle). A date known only from the Bible or Josephus is `medium` and
  cites the passage, as the Livy rule for Rome.
- Legendary dates are OUT (Melchizedek, the binding of Isaac on Moriah).
- Edge events: the Babylonian destruction (587 or 586 BCE) is the last card of `1000bce_587bce`, dated as the
  source gives it; the `586bce_64bce` agent does not card it. Pompey's capture (63 BCE) opens `63bce_324`. The
  surrender to Umar (637 or 638) opens `638_1098`. The Fatimid recapture (1098) closes `638_1098`. The
  Ottoman takeover (December 1516 or 1517) opens `1517_1916`. Allenby's entry (December 1917) opens
  `1917_1966`.
- The OUT rule covers each court and government while the area is its seat: the kings of Judah (about
  930–587 BCE: accessions, wars abroad, treaties and tribute), the Hasmonean court (about 140–37 BCE), Herod and
  his heirs (37 BCE – 6 CE, Agrippa I 41–44), the Latin kings of Jerusalem (1099–1187, 1229–1244), the British
  Mandate government (1920–1948), the State of Israel (seat in West Jerusalem from 1949; the whole city claimed
  from 1980): Knesset laws for the country, cabinets, national elections, state ceremonies, treaties.
  A king's wall, tunnel, pool, palace, temple works, city law or relief is IN (Hezekiah's tunnel, the Broad
  Wall, Herod's Temple Mount, the Antonia, the Citadel, the Templars on the Temple Mount). Acts about the city
  are IN: the 1967 municipal unification, the 1980 Jerusalem Law, the Mandate town plans, the Jordanian acts for
  East Jerusalem (Amman is the seat, so they are city acts). The 2018 US embassy move is unsure: list it.
- Religious authorities are treated like the Holy See: the high priests, the Sanhedrin, the Greek Orthodox,
  Latin and Armenian Patriarchates, the Custody of the Holy Land, the Chief Rabbinate, the Grand Mufti and the
  Waqf: councils, elections and rulings OUT unless the city is the subject (the Status Quo firman of 1852 on the
  holy places is IN). Building a temple, church, mosque, synagogue, monastery or madrasa is IN.
- Main stage (IN as cards): Sennacherib's siege (701 BCE), the Babylonian sieges (597, 587/586 BCE), Antiochus
  IV's sack and the desecration of the Temple (168/167 BCE) and its rededication (164 BCE), Pompey's capture
  (63 BCE), Herod's capture (37 BCE), the crucifixion of Jesus (about 30/33 CE, disputed), the stoning of
  Stephen, the revolt and the siege by Titus (66–70), the founding of Aelia Capitolina and the Bar Kokhba years
  (about 130–135), the Persian sack (614), Heraclius' return of the True Cross (630), the Arab surrender, al-Hakim's
  destruction of the Holy Sepulchre (1009), the Seljuk capture (1073), the Crusader massacre (1099), Saladin's
  capture (1187), the Khwarazmian sack (1244), the peasants' revolt (1834), the Nebi Musa riots (1920), the 1929
  riots, the King David Hotel bombing (1946), the 1947–1948 fighting and the siege, Deir Yassin (1948), the 1967
  capture, the al-Aqsa fire (1969), the Temple Mount killings (1990), the 2000 Sharon visit and the intifada
  bombings in the city, the 2014 and 2015 attacks, the 2021 Sheikh Jarrah and al-Aqsa clashes.
- World grid: the Temple, the crucifixion, the Dome of the Rock, the Crusades and 1948/1967 are likely held by
  west_asia cells: grep first, and world_ref them.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1000bce` | Chalcolithic and Early Bronze finds, the Gihon spring works and the Middle Bronze towers, the Execration texts (Rushalimum), the Amarna letters of Abdi-Heba, the Jebusite city, the Stepped Stone Structure | 30 | ~35 |
| `1000bce_587bce` | David's capture and Solomon's Temple (conventional dates), the Ophel, Shishak's raid, Hezekiah's tunnel and the Broad Wall, Sennacherib's siege, Josiah's reform in the Temple, the Ketef Hinnom amulets, the 597 capture, the destruction | 35 | ~55 |
| `586bce_64bce` | the return and Second Temple (515), Nehemiah's wall, the Ptolemies and Seleucids, Antiochus IV, the Akra, the Maccabean rededication, the Hasmonean city, the Siloam and the First Wall, Pompey's approach | 35 | ~60 |
| `63bce_324` | Pompey, Herod's Temple Mount, palace and Antonia, the crucifixion, Agrippa's Third Wall, the revolt and Titus' siege (70), Aelia Capitolina, Hadrian's temples, the Legio X camp | 45 | ~80 |
| `325_637` | Constantine's Holy Sepulchre and the Nativity at Bethlehem, Egeria and the pilgrims, Julian's Temple attempt (363), Eudocia's walls, the Nea Church (543), the Madaba map city, the Persian sack (614), Heraclius (630) | 45 | ~70 |
| `638_1098` | the surrender to Umar, the Dome of the Rock (691/692) and al-Aqsa, the earthquakes (749, 1033), the Abbasid and Tulunid and Fatimid governors, Charlemagne's hostel, al-Hakim's destruction (1009), the Holy Sepulchre rebuilt (1048), the Seljuks (1073), the Fatimid recapture (1098) | 45 | ~70 |
| `1099_1516` | the Crusader capture and massacre, the Templars and Hospitallers, St Anne's, the Holy Sepulchre rebuilt (1149), Saladin (1187), the walls razed (1219), Frederick II (1229), the Khwarazmian sack (1244), Nahmanides' synagogue (1267), the Mamluk madrasas and Tankiziyya, the Franciscans on Mount Zion | 45 | ~110 |
| `1517_1916` | the Ottoman takeover, Suleiman's walls (1537–1541) and fountains, the 1834 revolt and earthquake, Ibrahim Pasha, the consulates, the Hurva, Mishkenot Sha'ananim (1860), the Russian Compound, the Status Quo, the railway (1892), Kaiser Wilhelm's visit (1898), the American Colony, the Bezalel school (1906) | 45 | ~140 |
| `1917_1966` | Allenby's entry, the Mandate city, the Nebi Musa riots, the 1927 earthquake, the Hebrew University (1925), the 1929 riots, the King David Hotel, the 1948 siege and division, Jordanian East Jerusalem, the Knesset at Givat Ram, Yad Vashem (1953), the Israel Museum (1965) | 45 | ~180 |
| `1967_present` | the 1967 capture and unification, the Mughrabi quarter, the al-Aqsa fire (1969), the new neighbourhoods, the 1980 Jerusalem Law, the intifadas in the city, the bus bombings, the light rail (2011), the separation barrier, the 2017–2018 embassy moves, the 2021 clashes, the Blue Line | 45 | ~200 |

Expected cards are a guide, not a target.

### Athens (2026-12-01)

Area: Attica as decided (Athens with the Acropolis, the Agora, the Kerameikos, the Pnyx, the Areopagus, the
Olympieion, the Academy and the Lyceum, Plaka, Monastiraki; Piraeus with Munichia and Zea and the Long Walls;
Eleusis; Marathon; Laurion with the silver mines; Sounion; Salamis island; Phyle; Brauron; Rhamnous; Thorikos;
Dekeleia; Mount Pentelikon and Hymettus; Kifissia, Glyfada, Mati). Aegina, Megara, Corinth, Thebes and Oropos are
OUT. Region: eastern_europe.

- Dates: an Athenian archon year runs from about July to June (480/79 BCE): use the year of the event when a
  source names it, else the first year and `medium`. Convert Byzantine (anno mundi), Hijri and Julian dates
  per policy.md; Greece used the Julian calendar to February 1923.
- Edge events: the Thirty take power in 404 BCE (last card of `508bce_404bce`); their fall in 403 opens
  `403bce_322bce`. The Ottoman capture of the town (1456) and of the Acropolis (1458) are both in `1456_1832`.
  The Ottoman garrison leaves the Acropolis in 1833 (`1833_1944`).
- Legendary dates are OUT (Cecrops, Theseus, Codrus, the Ionian migration). Bronze Age cards come from
  archaeology (the Mycenaean Acropolis, the Fountain, Thorikos).
- Ancient Athens is a city-state (polis): its Assembly and Council decrees, laws (Draco, Solon, Cleisthenes),
  archons, ostracisms, trials, buildings, festivals and coinage are IN. Wars and treaties abroad are OUT
  (the Sicilian expedition, the Delian League's campaigns, Chaeronea), except battles and sieges in Attica
  (Marathon, Salamis, the Persian sack, the Spartan invasions, the Long Walls siege, Phyle) and acts whose
  subject is the city (the League treasury moved to Athens 454, the Long Walls). The Delian League's tribute
  lists are IN only where the city spends it on itself.
- The world grid holds much classical Athens (Cleisthenes, Marathon, Salamis, the Parthenon, the plague,
  Socrates' trial): grep eastern_europe cells first, and world_ref them. A thin card count is correct.
- From 322 BCE Athens is under Macedon and then Rome: the kings' and emperors' acts are OUT unless the city
  is the subject (Demetrius of Phalerum's laws, Sulla's sack (86 BCE), Hadrian's library and arch, Herodes
  Atticus' odeon, the Herulian sack (267), Alaric (396), Justinian closing the schools (529)).
- The Byzantine, Frankish and Ottoman governments are not seated in the area; the Dukes of Athens are seated
  in Thebes to 1311 and in Athens under the Acciaioli (1388–1456): ducal acts about the city are IN, acts for
  the whole duchy OUT.
- The OUT rule covers the Kingdom and Republic of Greece while Athens is the capital (from December 1834):
  the king's accession and court, national laws, constitutions, elections, cabinets, treaties, national
  coups with no street fighting. Acts about the city are IN (the city plans, the Royal Palace building,
  the 1896 and 2004 Olympics, the metro, the 1922 refugee settlements). The Church of Greece and the
  Archbishop of Athens are treated like the Holy See.
- Main stage (IN as cards): the Persian sack (480/479 BCE), the Spartan invasions and the plague (430), the
  Thirty and the battle at Munichia (403), Sulla's sack (86 BCE), the Herulian sack (267), Leo Sgouros' siege
  (1204), the Catalan Company's seizure (1311), the Ottoman capture (1456–1458), Morosini's siege and the
  Parthenon explosion (1687), the Acropolis sieges (1821–1822, 1826–1827), the 3 September 1843 revolution in
  Syntagma, the Pacifico riots (1847), the Noemvriana (1916), the German entry (27 April 1941), the 1942
  famine, the Dekemvriana (December 1944), the Polytechnic uprising (1973), the 1999 earthquake, the 2008
  riots, the 2010–2012 austerity protests and the Marfin bank deaths, the Mati fire (2018).
- International congresses and games held in the area are IN as city events (the 1896 and 2004 Olympics, the
  1906 Intercalated Games, the 1933 CIAM congress and the Athens Charter, the 1931 Athens Charter conference).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre508bce` | Neolithic Acropolis and Kitsos cave, the Mycenaean citadel and fountain, the Geometric Kerameikos and Dipylon vases, Thorikos, Draco (621), Solon (594), Peisistratos' tyranny and the Panathenaia, the Olympieion begun, the Hekatompedon, the Peisistratid fall (510) | 30 | ~55 |
| `508bce_404bce` | Cleisthenes, the Council house, Marathon, Laurion's silver strike (483), Salamis and the Persian sack, the Themistoclean wall, Piraeus, the Long Walls, the Periclean building (Parthenon, Propylaia, Erechtheion), the dramatists' premieres, the plague, the Spartan siege and surrender | 45 | ~100 |
| `403bce_322bce` | the fall of the Thirty, the trial of Socrates, Plato's Academy (about 387), Isocrates, the Second League, Lycurgus' theatre and stadium, Aristotle's Lyceum (335), the Lamian War's end in the city | 45 | ~80 |
| `321bce_529` | Demetrius of Phalerum, Epicurus' Garden (306), Zeno's Stoa, the Stoa of Attalos, Sulla's sack, the Tower of the Winds, the Roman Agora, Hadrian's works, Herodes Atticus, the Herulian sack, the post-Herulian wall, Alaric, the schools closed (529) | 45 | ~100 |
| `530_1455` | the Parthenon as a church, the Byzantine churches (Kapnikarea, Daphni), Basil II's visit (1018), Michael Choniates, Sgouros' siege, the de la Roche dukes, the Catalan seizure (1311), the Navarrese (1379), the Acciaioli palace on the Acropolis | 35 | ~55 |
| `1456_1832` | the Ottoman capture, the Parthenon mosque, the Fethiye mosque, Morosini (1687), the 1688 evacuation, Haseki's wall (1778), Elgin's removals (1801–1812), the Philomuse society, the Acropolis sieges, the Ottoman garrison's departure (1833 is next era) | 45 | ~90 |
| `1833_1944` | the Ottoman garrison leaves, the capital move, the Kleanthis–Schaubert plan, the Royal Palace, the University (1837), the 1843 revolution, the railway to Piraeus (1869), the 1896 Olympics, the Noemvriana, the 1922 refugees, the Marathon dam (1929), the occupation, the famine, the Dekemvriana | 45 | ~200 |
| `1945_present` | the post-war antiparochi building boom, the 1967 coup tanks (unsure: list), the Polytechnic uprising (1973), the 1981 earthquake, the 1999 earthquake, the 2004 Olympics, the metro and the airport (2001), the Acropolis Museum (2009), the 2008 riots, the austerity protests, Mati (2018) | 45 | ~200 |

Expected cards are a guide, not a target.

### Kyoto (2026-12-01)

Area: Kyoto city as decided (all 11 wards: the Heian-kyō grid with Suzaku-ōji and Rashōmon, the Imperial Palace
and the Sentō palace, Nijō Castle, the Jurakudai site, Kamigyō and Nishijin, Shimogyō and Kyoto Station, Gion,
Higashiyama with Kiyomizu-dera and Yasaka, Sakyō with Ginkaku-ji, Heian Shrine and Okazaki, Kita with Kinkaku-ji
and Daitoku-ji, Ukyō with Arashiyama, Sagano, Ryōan-ji and Kōryū-ji, Fushimi with Fushimi Inari, Fushimi Castle
and Daigo-ji, Yamashina, Nishikyō with Katsura Villa) plus Uji (Byōdō-in, Ujigami, the Uji bridge), Nagaokakyō
and Mukō (the Nagaoka-kyō palace site) and Mount Hiei with Enryaku-ji. The rest of Ōtsu, Lake Biwa, Nara, Osaka,
Sekigahara and Azuchi are OUT. Region: east_asia.

- Dates: before 1873 Japan used the lunisolar calendar; convert era-name (nengō) dates per policy.md. An event in
  the 11th or 12th lunar month can fall in the next CE year: check it, above all at the era edges (794, 1185,
  1467, 1603, 1868, 1946). The Ōnin War starts in 1467 (first card of `1467_1602`).
- The OUT rule covers the imperial court while Kyoto is its seat (794 to the move to Tokyo, 1869; Nagaoka-kyō
  784–794 in the first era): accessions, enthronements, abdications, court rituals, imperial births, marriages
  and funerals, edicts and law codes for the country, court ranks and appointments. Building or burning a
  palace, a city gate, a temple or a shrine is IN; so are city laws, the Kebiishi police, markets and relief.
- The OUT rule covers the Ashikaga shogunate while it sits in Kyoto (1336–1573): appointments as shōgun,
  shogunal laws for the country, campaigns abroad. Building the Hana no Gosho, Kinkaku-ji, Ginkaku-ji is IN. The
  Kamakura (Rokuhara) and Tokugawa (Kyoto shoshidai, Kyoto machi-bugyō) offices are city or regional offices:
  their city acts are IN, their acts for western Japan OUT. Nobunaga's and Hideyoshi's acts for the country are
  OUT; their works in the city are IN (Nijō, the Jurakudai, the Odoi earthworks (1591), the Great Buddha of
  Hōkō-ji, Fushimi Castle, the land re-division of the streets).
- Temple and shrine authorities (Enryaku-ji, Hongan-ji, Nanzen-ji and the Five Mountains) are treated like the
  Holy See: abbots' successions, doctrine and sect councils OUT; buildings IN; armed descents of the warrior
  monks into the city IN (main stage).
- Main stage (IN as cards): the Kusuko incident in the city (810, unsure: list), the Ōtenmon fire (866), the Hōgen
  (1156) and Heiji (1159) rebellions fought in the streets, the Taira's flight and the Minamoto entry (1183–1184),
  the battles at Uji (1180, 1184), the Jōkyū war's capture of the city (1221), the Kemmu fighting (1336), the
  Kakitsu assassination of Ashikaga Yoshinori (1441), the Ōnin War (1467–1477), the Tenmon Hokke riots (1536),
  Nobunaga's entry (1568), the burning of Enryaku-ji (1571), the Honnō-ji incident (1582), the Ikedaya incident
  (1864), the Kinmon incident and the Dondon-yaki fire (1864), the Battle of Toba–Fushimi (1868), the 1918 rice
  riots in the city, the 2019 Kyoto Animation arson.
- Disasters: the great fires (1788 Tenmei fire, 1708 Hōei fire), the Kamo floods, the 1596 Fushimi earthquake,
  epidemics, the 1662 Kanbun earthquake.
- International congresses held in the area are IN as city events (the 1997 Kyoto Protocol at COP3, the
  International Kyoto Conference Center (1966)).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre794` | Jōmon and Yayoi sites, the Kofun (Ebisuyama), the Hata clan and Kōryū-ji (603), the Kamo shrines, Fushimi Inari (711), Yasaka, Uji bridge (646), Saichō's hut on Mount Hiei (788, Enryaku-ji), Nagaoka-kyō (784–794) and the Fujiwara no Tanetsugu murder | 30 | ~55 |
| `794_1184` | Heian-kyō laid out, Tō-ji and Sai-ji, Enryaku-ji's ordination platform (827), Shingon at Tō-ji (823), Kiyomizu-dera, the Kebiishi, the Ōtenmon fire, the Gion festival (869), the Byōdō-in (1052–1053), the Hōjō-ji, the Rokuhara, the Hōgen and Heiji, the 1177 fire, the Genpei fighting | 45 | ~140 |
| `1185_1466` | the Rokuhara tandai, Sanjūsangen-dō rebuilt (1266), the Zen temples (Kennin-ji 1202, Tōfuku-ji, Nanzen-ji, Tenryū-ji 1339), the Kemmu fighting, the Muromachi palace (1378), Kinkaku-ji (1397), the Nō at Kitano, the Kakitsu incident, the 1460–1461 Kanshō famine | 45 | ~130 |
| `1467_1602` | the Ōnin War, Ginkaku-ji (1482–1490), Ryōan-ji, the machishū and the Gion revival (1500), the Hokke riots, the Jesuits in the city, Nobunaga's Nijō, Enryaku-ji burned, Honnō-ji, Hideyoshi's Jurakudai, the Odoi, the Great Buddha, Fushimi Castle, the 1596 earthquake, Nishi Hongan-ji (1591), Higashi Hongan-ji (1602) | 45 | ~130 |
| `1603_1867` | Nijō Castle (1603), Okuni's kabuki on the Kamo bank (1603), Katsura Villa, the Takase canal (1611), the Shimabara pleasure quarter, Mimizuka, the 1708 and 1788 fires, the Shinsengumi, Ikedaya and Kinmon (1864) | 45 | ~150 |
| `1868_1945` | Toba–Fushimi (1868), the capital moves (1869), the first schools (1869), the Lake Biwa canal (1890), the first electric tram (1895), the Heian Shrine and the 1895 exhibition, Kyoto Imperial University (1897), the Kyoto station, the 1918 rice riots, the Kyoto school, the city spared from the bomb (target list, 1945) | 45 | ~200 |
| `1946_present` | the Kinkaku-ji arson (1950), the Kyoto Tower (1964), the subway (1981), the 1994 UNESCO listing, the new Kyoto Station (1997), COP3 (1997), the landscape ordinance (2007), the Kyoto Animation arson (2019), overtourism measures, the 2023 Agency for Cultural Affairs move | 45 | ~200 |

Expected cards are a guide, not a target.

### Xi'an (2026-12-01)

Area: Xi'an prefecture-level city as decided (the Ming city wall, the Bell and Drum Towers, the Muslim quarter and
the Great Mosque, the Forest of Steles, the Big and Small Wild Goose Pagodas, Daming Palace, Xingqing Palace, the
Tang Chang'an grid, the Han Chang'an city site and Weiyang Palace, Fenghao (Feng and Hao on the Feng river),
Banpo, Lintong with the Mausoleum of the First Emperor, the Terracotta Army and Huaqing Pool, Lantian with
Gongwangling, Hu county with Caotang temple, Chang'an district with Xingjiao and Xiangji temples, Gaoling, Yanliang
with the aircraft works) plus Xianyang prefecture-level city (the Qin capital Xianyang and the Xianyang palaces,
the Western Han imperial tombs on the Xianyang plateau with Maoling and Yangling, Qianling and the Zhaoling of
Liquan, Xingping with Mawei, Binzhou's Great Buddha temple). Baoji, the Famen Temple (Fufeng), Huashan and Yan'an
are OUT. Region: east_asia.

- Dates: Chinese lunisolar and reign-era dates per policy.md; check 11th/12th-month events at era edges. Dates
  before 841 BCE are reconstructions: the Zhou conquest (1046 BCE) follows the Xia–Shang–Zhou Chronology
  Project and is `disputed`; a Western Zhou event dated only by a bronze inscription and a reconstruction is
  `low`. Lantian Man (Gongwangling) and other Palaeolithic finds use `years_ago`.
- Legendary dates are OUT (the Yellow Emperor, Fu Xi).
- Edge events: the Qin surrender to Liu Bang (207 BCE, by the Qin calendar's 10th month) closes
  `1046bce_207bce`; Xiang Yu's burning of Xianyang (206 BCE) opens `206bce_220`. The Tang end (Zhu Wen
  dismantles Chang'an 904, the dynasty ends 907) is in `618_907`.
- The OUT rule covers each court while the area is its seat: the Western Zhou kings at Fenghao (about
  1046–771 BCE); the Qin court at Xianyang (350–207 BCE); the Western Han and Xin courts at Chang'an (202 BCE –
  23 CE), Han Xiandi's court in Chang'an (190–195); the Former Zhao, Former Qin and Later Qin courts (4th–5th
  centuries); the Western Wei and Northern Zhou (535–581); the Sui (581–605 at Daxing) and the Tang (618–904,
  except the Luoyang years under Wu Zetian): accessions, court rituals, imperial funerals, laws for the empire,
  campaigns abroad, embassies received. An emperor's palace, wall, market, canal, temple, pagoda or tomb
  building is IN (the Terracotta Army, the Epang Palace, Weiyang, Daming, Qianling); the funeral in it is OUT.
  Riots, coups fought in the palace streets, sieges and sacks are IN (the Xuanwu Gate incident 626 is unsure:
  list it).
- After 907 Xi'an is the seat of Shaanxi province (Jingzhao, Fengyuan, Xi'an fu): provincial acts are OUT
  unless the city is the subject. The PRC Northwest Bureau (1949–1954) is OUT likewise.
- Buddhist and Daoist authorities are treated like the Holy See: doctrine and lineage OUT; temples, pagodas,
  translation halls and stele carving IN (Xuanzang's translation work at Hongfu and Ci'en, the Nestorian
  Stele (781) at Chang'an).
- Main stage (IN as cards): Xiang Yu's burning of Xianyang (206 BCE), Wang Mang's fall and the sack of Chang'an
  (23), the Red Eyebrows' sack (25–26), Dong Zhuo's capital and Li Jue's fighting (190–195), the sack by the
  Xiongnu (311, 316), the An Lushan capture (756), the Tibetan occupation (763), the Jingyuan mutiny (783), the
  Sweet Dew incident (835), Huang Chao (880–883), Zhu Wen's dismantling (904), the 1556 Jiajing earthquake's
  damage in the city, Li Zicheng's capital (1643–1644), the 1911 revolution and the massacre of the Manchu
  quarter, the 1926 siege of Xi'an, the Xi'an Incident (1936), the Japanese bombing raids (1938–1944), the
  1949 entry of the PLA, the 1989 protests in the city, the 2021–2022 lockdown.
- International congresses and expos held in the area are IN as city events (the 2011 Xi'an International
  Horticultural Expo, the 2023 China–Central Asia summit, the 2021 National Games).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1046bce` | Lantian Man (Gongwangling, Chenjiawo), Banpo and Jiangzhai, Yangshao villages, Longshan sites, Laoniupo Shang site, the Zhou rise near Feng | 30 | ~40 |
| `1046bce_207bce` | Fenghao and the Western Zhou bronzes, the Quanrong sack (771), Qin's move to Xianyang (350), Shang Yang's city works, the Xianyang palaces, the First Emperor's mausoleum and the Terracotta Army, the Epang Palace, the 207 surrender | 35 | ~60 |
| `206bce_220` | Xiang Yu's burning, Changle and Weiyang palaces, the Chang'an walls (194–190), the markets, Maoling, the Kunming Pool, Wang Mang's Mingtang, the 23 sack, the Red Eyebrows, the Eastern Han city, Dong Zhuo (190) | 45 | ~90 |
| `221_617` | the Western Jin fall, the Former Qin capital, Kumarajiva's translation hall (401), the Later Qin, Western Wei and Northern Zhou, Sui Daxing (582), the Grand Xingshan temple, the Guangtong canal (584) | 45 | ~80 |
| `618_907` | the Tang capital, Daming Palace (634/662), Xuanzang's return (645), the Big Wild Goose Pagoda (652), the Small Wild Goose Pagoda (707), Qianling, the Great Mosque, the Nestorian Stele (781), the markets and the Xingqing Palace, An Lushan, the Tibetans, Huang Chao, Zhu Wen, Han Jian's reduced city (904) | 45 | ~140 |
| `908_1911` | the city inside Han Jian's reduced wall (built 904, previous era), the Forest of Steles (1087), the Ming wall (1370–1378), the Bell Tower (1384) and Drum Tower (1380), the Great Mosque rebuilt, the 1556 earthquake, Li Zicheng, the Manchu quarter, the Qing governors, the 1900 court refuge (unsure: list), the 1911 revolution | 45 | ~110 |
| `1912_1948` | the 1926 siege, the Longhai railway reaches Xi'an (1934), the Xijing (western capital) plans, the Xi'an Incident (1936), the Eighth Route Army office, the Japanese air raids, the universities' wartime moves (Northwest Associated University) | 45 | ~110 |
| `1949_present` | the PLA entry, the Soviet-planned industry, Xi'an Jiaotong University (1956), the aircraft works at Yanliang, the Terracotta Army found (1974) and the museum (1979), the city wall restoration, the 1989 protests, the metro (2011), the 2011 Expo, the Xi'an Xianyang airport, the 2021–2022 lockdown, the 2023 summit | 45 | ~180 |

Expected cards are a guide, not a target.

### Venice (2026-12-01)

Area: the comune of Venice as decided (the historic city with its six sestieri, San Marco with the Basilica, the
Doge's Palace, the Campanile and the Procuratie, the Rialto with the bridge and markets, the Grand Canal, the
Arsenale, the Ghetto in Cannaregio, the Giudecca, San Giorgio Maggiore, the Zattere, the Lido, Murano, Burano,
Torcello, Mazzorbo, San Michele, San Lazzaro degli Armeni, the Lazzaretti, Sant'Erasmo, Mestre, Marghera and
Porto Marghera, Tessera with the Marco Polo airport, the Ponte della Libertà) plus the whole lagoon with Chioggia,
Sottomarina, Pellestrina and Malamocco, and the lagoon mouths (Lido, Malamocco, Chioggia). Padua, Treviso,
Altino (Altinum), Aquileia, Grado, Heraclea (Cittanova) and Jesolo are OUT. Region: western_europe.

- Dates: the Venetian year began on 1 March (more veneto) to 1797: a January or February date in m.v. is the
  next CE year. Convert per policy.md and say so in the source.
- Legendary dates are OUT (the founding on 25 March 421, the first doge Paoluccio Anafesto in 697 is
  traditional: `low` with "(traditional date)" if carded at all). Early cards come from archaeology (Torcello,
  San Lorenzo in Castello, the Roman finds in the lagoon) and from the Torcello inscription (639).
- Venice to 1797 is a city-state: the doges' elections, the Great Council's laws, the Serrata (1297),
  the Council of Ten, conspiracies and executions, the city's guilds, the Arsenale, the Mint and the fleets
  built are IN. Wars and treaties abroad are OUT (the Fourth Crusade's capture of Zara and Constantinople,
  Lepanto, the Cretan war, the Peace of Passarowitz), except battles and sieges in the lagoon and acts whose
  subject is the city (the departure of the Fourth Crusade from the Lido (1202) is IN; the 1177 Peace of
  Venice between Pope and Emperor is IN as a congress held in the city).
- The Patriarch of Grado and then of Venice (from 1451) and the Holy See are treated like the Holy See:
  synods and elections OUT; churches, scuole and convents IN.
- 1797–1866: the French and Austrian governments are seated outside the area, except the Kingdom of
  Lombardy–Venetia (1815–1866, with Milan): kingdom-wide acts OUT, acts about the city IN (the railway bridge
  (1846), the free port, the Austrian demolitions). The Republic of San Marco (1848–1849) is a city government:
  its acts are IN. From 1866 Venice is in Italy: national acts OUT unless the city is the subject (the special
  laws for Venice (1973, 1984), the MOSE). The Veneto region (seat in Venice from 1970) is OUT likewise.
- Main stage (IN as cards): Pepin's siege (810) and the move to the Rialto, the 976 rising and fire, the
  Tiepolo–Querini conspiracy (1310), Marino Faliero's execution (1355), the War of Chioggia in the lagoon
  (1378–1381), the 1348 and 1575–1577 and 1630–1631 plagues, the fall of the Republic (12 May 1797), the
  1848–1849 siege and the cholera, the Austrian bombardment by balloon (1849), the 1902 campanile collapse,
  the First World War air raids, the 1966 flood, the 1997 campanile occupation (unsure: list), the 2019
  acqua granda, the 2020 lockdown, the first MOSE closure (2020), the 2023 Mestre bus crash.
- International congresses, exhibitions and summits held in the area are IN as city events (the 1177 Peace of
  Venice, the Biennale (1895), the Venice Film Festival (1932), the 1934 Hitler–Mussolini meeting (unsure:
  list), the Venice Charter (1964), the G7 summits of 1980 and 1987).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre810` | Roman finds in the lagoon, Torcello's cathedral (639 inscription), the bishopric of Olivolo, Heraclea's doges (OUT place) and the move to Malamocco (742), San Pietro di Castello, the Frankish threat | 30 | ~40 |
| `810_1203` | Pepin's siege, the Rialto seat, St Mark's relics (828), the first San Marco, the Doge's Palace, Orseolo, the 976 fire, the Arsenale (1104), the Rialto market, the first Rialto bridge, the 1171 sestieri and the Byzantine arrests, the Peace of Venice (1177), the 1105 and 1106 fires, the Crusade's departure (1202) | 45 | ~110 |
| `1204_1453` | the loot from Constantinople set up in the city (the horses of San Marco), the Frari and Zanipolo, the Serrata (1297), the Tiepolo conspiracy, the Council of Ten (1310), the 1348 plague, Faliero, the War of Chioggia, the Ca' d'Oro, the Doge's Palace façade, the Patriarchate (1451), the printing of the 1450s | 45 | ~140 |
| `1454_1796` | Aldus Manutius, the Ghetto (1516), Sansovino's Library and Zecca, the 1574 and 1577 palace fires, the Redentore (1577), the Rialto bridge (1591), the Bridge of Sighs, the Salute (1631–1687), San Cassiano opera (1637), the Murazzi, La Fenice (1792), Ludovico Manin elected (1789) | 45 | ~160 |
| `1797_1918` | the fall (1797), Napoleon's demolitions and the Giardini, the railway bridge (1846), 1848–1849, the 1866 vote, the Lido bathing resort, the Biennale (1895), the campanile collapse (1902) and rebuilding (1912), Porto Marghera founded (1917), the air raids | 45 | ~200 |
| `1919_present` | Marghera's industry and Mestre's growth, the 1926 Greater Venice merger, the Ponte della Libertà (1933), the Film Festival (1932), the 1945 liberation, the 1966 flood, the special laws, the Fenice fire (1996) and reopening (2003), the MOSE (2003–2020), the 2019 acqua granda, the cruise-ship ban (2021), the 2023 bus crash, the 2024 entry fee | 45 | ~200 |

Expected cards are a guide, not a target.

### Vienna (2026-12-01)

Area: the city of Vienna as decided (all 23 districts: the Innere Stadt with St Stephen's, the Hofburg and the
Ringstrasse; Leopoldstadt with the Prater; Landstrasse with the Belvedere; Wieden, Josefstadt, Alsergrund;
Hietzing with Schönbrunn; Ottakring, Döbling with the Kahlenberg and Leopoldsberg; Floridsdorf; Donaustadt with
Aspern and the Lobau; Simmering with Kaiserebersdorf; the Danube channel and the Danube Island; the Wienerwald
within the city) plus Klosterneuburg (the abbey), Carnuntum (Petronell and Bad Deutsch-Altenburg) and
Deutsch-Wagram (the Wagram battlefield). Mayerling, Laxenburg, Wiener Neustadt, Baden and Bratislava are OUT.
Region: western_europe (Step 0 also greps the eastern_europe cells).

- Dates: Austria moved from the Julian to the Gregorian calendar in October 1583; convert earlier dates per
  policy.md. Check edge events at 1155, 1529, 1684, 1815, 1919 and 1946.
- The OUT rule covers each government while the area is its seat:
  - the Babenberg dukes from 1155 (Henry II Jasomirgott moves the residence to Vienna) to 1246, Ottokar II of
    Bohemia (1251–1276) and the Habsburg dukes and archdukes of Austria: accessions, births, marriages and
    funerals of the house, acts for the whole duchy or the Habsburg lands, campaigns abroad, treaties. A ruler's
    palace, church, wall, university, city charter (1221, 1237, 1296) or fire relief is IN.
  - the Holy Roman Emperors with their court at Vienna (from Ferdinand I in the 16th century, steady from 1612
    to 1806), the Austrian Empire (1804–1867), Austria-Hungary (1867–1918, the Austrian half's Reichsrat and
    the common ministries): imperial acts, accessions, coronations, court weddings and funerals in the Imperial
    Crypt, diets for the whole realm, laws for the whole monarchy, treaties signed in the city.
  - the Republic of Austria (from 1918), the First Republic and the Austrofascist state (1934–1938), the
    Nazi Reich (Vienna as a Reichsgau, 1938–1945: Reich acts OUT, Gau acts about the city IN), the Allied
    Commission (1945–1955, acts for all Austria OUT; the Kommandatura and the four-power sectors IN) and the
    Second Republic: national laws, elections, cabinets, presidents and chancellors, the State Treaty's terms
    for all Austria (its signing at the Belvedere, 15 May 1955, is unsure: list it in the report).
- Vienna as a Land (from 1922, city-state rule): its mayors, city council and Land laws are IN (Red Vienna, the
  Gemeindebauten, the Karl-Marx-Hof).
- The bishops (from 1469) and archbishops (from 1722) of Vienna are a city church: their sees and cathedral
  works are IN. Papal acts are OUT; Pius VI's visit (1782) is IN.
- Acts about the city are IN even when a higher government makes them: the 1857 decree to demolish the walls
  and build the Ringstrasse, the 1850 and 1892 incorporations of the suburbs, the 1904 incorporation of
  Floridsdorf, the 1938 Greater Vienna, the 1954 return of the districts.
- Main stage (IN as cards): the Hungarian siege and occupation under Matthias Corvinus (1485–1490), the first
  Turkish siege (1529), the second siege and the Battle of Kahlenberg (1683), the plagues (1679, 1713), the
  French occupations (1805, 1809), Aspern-Essling and Wagram (1809, inside the area), the Congress of Vienna
  (1814–1815), the March and October revolutions of 1848, the 1873 crash and the World's Fair, the 1918
  proclamation of the Republic in front of Parliament, the July Revolt and the Palace of Justice fire (1927),
  the February 1934 civil war at the Karl-Marx-Hof, the July Putsch and Dollfuss's murder (1934), the Anschluss
  and Hitler on the Heldenplatz (1938), the November pogrom (1938), the deportations, the air raids, the Vienna
  Offensive (April 1945), the 1950 strikes, the 1975 OPEC siege, the 1981 synagogue attack, the 1985 airport
  attack, the 2020 terror attack.
- International congresses, summits and games held in the area are IN as city events (the Congress of Vienna,
  the 1873 World's Fair, the 1961 Kennedy–Khrushchev summit, the 1979 SALT II signing, the UN City and IAEA
  (1979), the 1993 World Conference on Human Rights, the 2015 Iran nuclear deal, Euro 2008 final).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1155` | prehistoric finds (Willendorf is OUT), the Celtic oppidum on the Leopoldsberg, Vindobona and Carnuntum (Marcus Aurelius, the 308 imperial conference), the Marcomannic wars, the late Roman city, the Avars, the Babenberg march, the first mention as Wenia (881), Leopold III and Klosterneuburg (1114), Ruprechtskirche, the Schottenstift founding (1155, edge) | 35 | ~55 |
| `1155_1528` | the ducal residence, St Stephen's (1137 consecration, 1147, Gothic rebuilding), the Richard the Lionheart ransom walls (1194), the 1221 city rights, the Hofburg, Ottokar, Rudolf IV and the University (1365), the Vienna Gesera (1420–1421), the bishopric (1469), Matthias Corvinus (1485–1490), the Vienna Double Wedding (1515, unsure: list) | 45 | ~140 |
| `1529_1683` | the first siege, the new bastions, the Reformation and Counter-Reformation in the city, the Jesuits, the Spanish Riding School, the Kärntnertor theatre, the Leopoldstadt ghetto and the 1670 expulsion, the 1679 plague and the Plague Column, the second siege and the Kahlenberg | 45 | ~120 |
| `1684_1814` | baroque Vienna: Schönbrunn, the Belvedere, the Karlskirche, the 1713 plague, the Linienwall (1704), the Burgtheater (1741), Maria Theresa's and Joseph II's city (the Allgemeines Krankenhaus 1784, the Narrenturm, the Prater opened 1766), Mozart, Haydn and Beethoven premieres, the 1805 and 1809 occupations, Aspern-Essling and Wagram, the Congress opens | 45 | ~200 |
| `1815_1918` | the Congress Final Act, Biedermeier Vienna, the first railway (1837), 1848, the Ringstrasse (1857), the Opera (1869), the 1873 World's Fair and crash, Danube regulation, the Riesenrad (1897), the Secession, Lueger, the Stadtbahn, Freud, the 1910s, the 1918 hunger and the Republic | 45 | ~225 |
| `1919_1945` | Red Vienna and the Gemeindebauten, the 1927 July Revolt, the 1934 civil war and July Putsch, the Anschluss, the pogrom and deportations, the Mauthausen transports, the air raids, the Vienna Offensive | 45 | ~180 |
| `1946_present` | the four-power city, The Third Man, the 1955 State Treaty and withdrawal, the UN City, the OPEC siege, the U-Bahn (1978), the Danube Island, the 1981 and 1985 attacks, the Hundertwasserhaus, the 2008 Euro final, the 2015 refugee arrivals, the 2020 attack, the 2015 Eurovision | 45 | ~200 |

Expected cards are a guide, not a target. The world grid holds many Habsburg and music events in the
western_europe cells, so yields may be lower than the expected counts.

### St Petersburg (2026-12-01)

Area: the federal city of St Petersburg as decided (the Peter and Paul Fortress, Vasilievsky Island with the
Kunstkamera and the Twelve Collegia, the Admiralty, Nevsky Prospect, the Winter Palace and the Hermitage, St
Isaac's, the Smolny Institute, the Alexander Nevsky Lavra, Petrogradskaya, the Vyborg Side, the Narva Gate and
the Putilov (Kirov) works, the Neva and its canals) with Peterhof, Kronstadt, Pushkin (Tsarskoye Selo),
Pavlovsk, Lomonosov (Oranienbaum), Sestroretsk, Zelenogorsk and Kolpino, plus Gatchina and Shlisselburg (the
Oreshek fortress). The rest of Leningrad Oblast (Novgorod, Vyborg, Staraya Ladoga, Tikhvin, the Road of Life
across Lake Ladoga outside Shlisselburg) is OUT. Region: eastern_europe.

- Dates: Russia used the Julian calendar (Old Style) until 1 February 1918 (became 14 February); convert per
  policy.md (Julian + 11 days in the 18th century, + 12 in the 19th, + 13 from 1900). The October Revolution is
  7 November 1917 (New Style); the year is what matters. Check edge events at 1703, 1762, 1856, 1917, 1941
  and 1992.
- The OUT rule covers the Russian imperial court and government while the city is the capital (1712–1728 and
  1730–March 1918): accessions, coronations (held in Moscow anyway), imperial births, weddings and funerals,
  palace coups with no fighting in the streets (1741, 1762 are unsure: list them), ukases and laws for the whole
  empire, the Senate and Holy Synod's acts, the State Duma (1906–1917), treaties signed in the city, wars
  abroad. A ruler's palace, fortress, cathedral, canal, bridge, academy, city law or flood relief is IN (the
  Academy of Sciences 1724, the Smolny Institute 1764, the Bronze Horseman 1782, the Alexander Column 1834).
- The Provisional Government and the Petrograd Soviet (March–November 1917) and the Soviet government (to
  March 1918) are seated in the city: their acts for all Russia are OUT, but the street events of 1917 are IN
  (main stage). After March 1918 Moscow is the capital, so national events that take place in the city are IN
  except Soviet decrees made in Moscow.
- The Leningrad city and Party authorities (the Leningrad Soviet, the Leningrad Party organisation, Kirov,
  Zhdanov) are a city government: their acts are IN. The Leningrad Affair (1949–1950) is IN.
- The federal city (from 1991; city-state rule): its governors, Legislative Assembly and laws are IN. Federal
  events held in the city (the St Petersburg International Economic Forum, the Constitutional Court seated
  there from 2008: its rulings OUT) follow the congress rule.
- The Holy Synod (1721–1917) is treated like the Holy See: synodal acts OUT; building a church or cathedral IN.
- Main stage (IN as cards): the Swedish capture of Nyenschantz (1703), the great floods (1777, 1824, 1924), the
  Decembrist revolt on Senate Square (1825), Bloody Sunday (1905) and the 1905 Petersburg Soviet, the
  assassination of Alexander II (1881), Rasputin's murder (1916), the February Revolution, the July Days, the
  storming of the Winter Palace (1917), the Kronstadt rebellion (1921), Kirov's assassination (1934) and the
  purges in the city, the siege of Leningrad (1941–1944), the 1991 renaming referendum, the 2017 metro bombing.
- International congresses, summits and games held in the area are IN as city events (the 2006 G8 summit at
  Strelna, the 2013 G20 summit, the 2018 World Cup and Euro 2020 matches, the 1994 Goodwill Games, SPIEF).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1703` | prehistoric finds on the Neva and the Karelian isthmus, the Izhorians and Votes, the Battle of the Neva (1240), Oreshek founded by Novgorod (1323) and the Treaty of Oreshek (1323), the Swedish Landskrona (1300), Nöteborg (1612), Nyen and Nyenschantz (1611), Ingria under Sweden, the capture of Nöteborg (1702) | 30 | ~45 |
| `1703_1761` | the founding (16/27 May 1703), the fortress, Kronstadt (1704), the Admiralty, Peterhof, the capital move (1712), the Kunstkamera, the Twelve Collegia, the Academy (1724), Peter's death in the city, the court to Moscow and back (1728, 1730), Anna's Ice Palace (1740), Elizabeth's palaces, Rastrelli's Winter Palace (1754–1762) and Smolny | 45 | ~140 |
| `1762_1855` | Catherine II's city, the Hermitage (1764), the Bronze Horseman (1782), the 1777 flood, Paul's murder in the Mikhailovsky Castle (1801), the Kazan Cathedral, the Stock Exchange, the 1824 flood, the Decembrists (1825), the Alexander Column, Pushkin's duel (1837), the Tsarskoye Selo railway (1837), St Isaac's, the 1848 cholera | 45 | ~200 |
| `1856_1916` | the emancipation's effects in the city, the Neva bridges, the first horse tram, Alexander II's assassination (1881), the Church on the Spilled Blood, the 1896 strikes, Bloody Sunday (1905), the 1905 Soviet, the Duma's Tauride Palace, the Ballets Russes years, the renaming to Petrograd (1914), Rasputin's murder (1916) | 45 | ~225 |
| `1917_1940` | the February Revolution, the July Days, October, the capital move to Moscow (1918), the Red Terror in the city, Kronstadt (1921), the renaming to Leningrad (1924), the 1924 flood, Kirov's murder (1934), the purges, the first metro plans | 45 | ~180 |
| `1941_1991` | the siege (8 September 1941 – 27 January 1944), the Road of Life's city end, the Leningrad Affair, the metro (1955), the Piskaryovskoye cemetery, Brodsky's trial (1964), the Hijacking affair (1970), the rock club, the dam (1979), 1991 and the renaming referendum | 45 | ~200 |
| `1992_present` | the federal city, Sobchak and Yakovlev, the 300th anniversary (2003), the G8 at Strelna, Gazprom's Lakhta Center (2019), the 2013 G20, the 2017 metro bombing, the 2018 World Cup, SPIEF, the 2022 protests in the city | 45 | ~180 |

Expected cards are a guide, not a target.

### Isfahan (2026-12-01)

Area: Isfahan county as decided (the old city with the Jameh Mosque and the Atiq square, Naqsh-e Jahan square
with the Shah (Imam) Mosque, the Sheikh Lotfollah Mosque, Ali Qapu and the Qaysariyya bazaar, Chehel Sotoun,
Hasht Behesht, the Chaharbagh, the Zayandeh Rud and its bridges (Si-o-se-pol, Khaju, Shahrestan, Marnan,
Joui), New Julfa with Vank Cathedral, Jay (Shahrestan), the Atashgah fire temple, Takht-e Foulad cemetery,
the Monar Jonban, the Jewish quarter Yahudiyya, Isfahan airport and the steel and nuclear sites inside the
county) plus Khomeyni Shahr, Najafabad, Shahin Shahr and Falavarjan. Kashan, Natanz, Ardestan and Nain are OUT.
Region: west_asia.

- Dates: convert Hijri (lunar) dates per policy.md, and Solar Hijri dates from 1925 (Solar Hijri year + 621,
  + 622 from 21 March to 31 December). Check edge events at 1051, 1598, 1722, 1926 and 1979.
- The OUT rule covers each court while Isfahan is its seat: the Buyid amirs of Isfahan (about 935–1050, a
  branch court), the Kakuyids (about 1008–1051), the Great Seljuk sultans (1051 to about 1118, intermittently
  after), the Safavid court (1598–1722) and the Afsharid and Zand rulers when resident: accessions, court
  events, acts for the whole realm, campaigns abroad, treaties. A ruler's mosque, madrasa, palace, square,
  garden, bridge, bazaar, observatory, city law or famine relief is IN; so are the Armenian deportation to New
  Julfa (1604–1606) and the founding of New Julfa.
- From 1722 the city is a provincial capital: its governors (the Zill al-Sultan, 1874–1907) and local acts are
  IN; Qajar and Pahlavi acts (Tehran) and acts of the Islamic Republic are OUT unless Isfahan is the subject.
- The Shia ulama of Isfahan (Majlisi, the Friday imams) are a city clergy: their mosques, madrasas and city
  fatwas are IN; empire-wide religious decrees are OUT.
- Main stage (IN as cards): Mahmud of Ghazni's sack (1030, edge of the Kakuyid years), Tughril's siege (1050–
  1051), Timur's massacre (1387), the Afghan siege (1722) and the fall to Mahmud Hotak, the Afghan massacres of
  1723–1726, Nader's capture (1729), the 1906–1909 constitutional fights in the city, the 1978 martial law and
  the revolution's days in the city, the Iran–Iraq war bombings of the city, the 2007–2024 Zayandeh Rud drying
  protests, the 2014 acid attacks on women, the 2022 protests in the city, the 2025 strikes on the Isfahan
  nuclear site.
- International congresses and games held in the area are IN as city events (Isfahan as Islamic Culture
  Capital 2006).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1051` | prehistoric Tal-e Sialk is OUT (Kashan); Gabae and Aspadana, Achaemenid and Sasanian Jay, the Atashgah, the Jewish Yahudiyya, the Arab conquest (about 642), the Abbasid Jameh Mosque (771, 841), the Buyid Jorjir mosque, Ibn Sina in Isfahan (1024–1037), Mahmud of Ghazni (1030), the Kakuyid walls (1037), Tughril's siege | 35 | ~55 |
| `1051_1597` | the Seljuk capital, Nizam al-Mulk's dome (1086) and Taj al-Mulk's dome (1088) at the Jameh Mosque, the Malikshah observatory and Omar Khayyam's calendar (1079), the Ismaili troubles, the Ilkhanid mihrab of Oljeitu (1310), the Muzaffarids, Timur's massacre (1387), the Qara Qoyunlu and Aq Qoyunlu, Harun-e Vilayat (1513) | 45 | ~110 |
| `1598_1721` | Abbas I moves the capital (1598), Naqsh-e Jahan, the Chaharbagh, Allahverdi Khan bridge, the Sheikh Lotfollah (1603–1619) and Shah mosques (1611–1629), Ali Qapu, New Julfa and Vank (1655–1664), Khaju bridge (1650), Chehel Sotoun (1647), Hasht Behesht (1669), Chardin and Tavernier in the city, the Madrasa Chaharbagh (1704–1714), the 1721 Afghan approach | 45 | ~140 |
| `1722_1925` | the Afghan siege and fall (1722), the Afghan years, Nader's recapture (1729), the Zand and Qajar city, the Zill al-Sultan's demolitions, the Constitutional Revolution in Isfahan, the 1909 Bakhtiari capture, the American and British missions, the first textile mills | 45 | ~120 |
| `1926_1978` | the Pahlavi avenues, the Isfahan textile boom (Vatan, Risbaf), Isfahan University (1946), the Zayandeh Rud dam (1970), the Isfahan steel mill (1971), the Fine Arts Festival performances, the 1978 riots and martial law | 45 | ~150 |
| `1979_present` | the revolution in the city, the war years and the bombing of the city, the Isfahan nuclear technology centre and UCF (2004), the metro (2015), Islamic Culture Capital (2006), the Zayandeh Rud protests, the 2014 acid attacks, the 2022 protests, the 2025 strikes | 45 | ~150 |

Expected cards are a guide, not a target.

### Samarkand (2026-12-01)

Area: Samarkand city with Afrasiyab (the old citadel, the Ambassadors' Painting, the Afrasiyab museum), the
Registan (Ulugh Beg, Sher-Dor and Tilya-Kori madrasas), the Bibi-Khanym mosque, the Gur-e-Amir, the Shah-i-
Zinda, Ulugh Beg's observatory, the Siab bazaar, the Russian new town, the Zarafshan by the city, plus
Samarkand, Tayloq and Urgut districts (Urgut bazaar, the Chor-Chinor plane trees, the Ishratkhona and Aksaray
mausoleums in the city, the Khoja Abdu Darun and Abdu Berun, the Chupan-Ata hill, Kafir-Kala) and the Imam
al-Bukhari complex at Khartang. Shahrisabz (Kesh), Panjakent, Bukhara and Jizzakh are OUT. Region: central_asia.

- Dates: convert Hijri dates per policy.md; Russian dates before 1918 are Julian. Check edge events at 329 BCE,
  712, 1220, 1370, 1500, 1868 and 1925.
- The OUT rule covers each court while Samarkand is its seat: the Samanid court before the move to Bukhara
  (819–892), the Qarakhanid khans of the west (about 1040–1212), Timur and the Timurids (1370 to about 1500,
  Ulugh Beg as governor 1409–1449 included), the Shaybanid khans when resident (1500 to about 1560): accessions,
  court events, campaigns abroad, treaties, acts for the whole realm. A ruler's mosque, madrasa, mausoleum,
  observatory, palace, garden, bazaar, wall, city law or famine relief is IN; so are the craftsmen Timur
  brought to the city.
- The Uzbek Soviet Socialist Republic had its capital in Samarkand 1925–1930: the republic's acts are OUT
  unless the city is the subject; the capital move to Tashkent (1930) is IN. Russian, Soviet and Uzbek
  national acts (Tashkent, Moscow) are OUT unless Samarkand is the subject. The Samarkand Oblast government is
  a city government for this area.
- Main stage (IN as cards): Alexander's capture of Marakanda (329 BCE) and Spitamenes' siege, the Arab capture
  by Qutayba (712), the 776 al-Muqanna revolt in the city (unsure: list), the Mongol sack (1220), the Sarbadar
  rising (1365), the Uzbek capture (1500) and Babur's captures (1497, 1500, 1511), the Russian capture (1868)
  and the siege of the citadel (1868), the 1917–1918 fighting, the 1937 purges in the city, the 1941 opening of
  Timur's tomb.
- International congresses, festivals and summits held in the area are IN as city events (the Sharq
  Taronalari festival from 1997, the 2022 SCO summit, the 2023 UNESCO and UNWTO meetings, the 2025 UNESCO
  General Conference).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre329bce` | Palaeolithic sites (Samarkand stand, Zirabulak), the Neolithic, Afrasiyab's founding (8th–7th c. BCE), Sogdiana under the Achaemenids, Marakanda's walls | 25 | ~30 |
| `329bce_711` | Alexander and Spitamenes, the Seleucids, Greco-Bactrian Sogdiana, the Kangju, the Sogdian merchants and the Ancient Letters, the Hephthalites, the Turk khaganate, the Ambassadors' Painting (about 660), Tang protectorate titles, the Arab raids before 712 | 35 | ~45 |
| `712_1219` | Qutayba's capture, the first mosque, al-Muqanna, the paper mills (after 751), the Samanids, the Qarakhanids, Shams al-Mulk, the Qarakhanid palace paintings, the Shah-i-Zinda's first buildings, the Khwarazmshah's capture (1212) | 45 | ~80 |
| `1220_1369` | the Mongol sack (1220), Chinggis's ruined city, the Chagatai years, Ibn Battuta's visit (1333), the Shah-i-Zinda mausoleums of the 14th century, the Sarbadars (1365), Timur's rise | 35 | ~45 |
| `1370_1499` | Timur's capital, the Bibi-Khanym mosque (1399–1404), the Gur-e-Amir (1403), Clavijo's embassy (1404), the Shah-i-Zinda, Ulugh Beg's madrasa (1417–1420), the observatory (1424–1429) and the Zij, Ulugh Beg's murder (1449), Khoja Ahrar, Babur's first capture (1497) | 45 | ~110 |
| `1500_1867` | the Shaybanid capture, Babur's last capture (1511), the Sher-Dor (1619–1636) and Tilya-Kori (1646–1660) madrasas, the Bukhara emirate's provincial city, the 18th-century desertion and the 1770s resettlement, the Manghit governors | 45 | ~80 |
| `1868_1924` | the Russian capture (1868), the citadel siege, the new town, the railway (1888), the 1917–1918 revolution in the city, the Samarkand Oblast, Bolshevik rule, the basmachi raids near the city | 45 | ~120 |
| `1925_present` | the Uzbek SSR capital (1925–1930), the university (1927/1933), Timur's tomb opened (1941), Soviet restorations, the 1966 and 1970s works, independence, the 2001 UNESCO listing, Sharq Taronalari, the 2016 Karimov funeral in the city, the 2022 SCO summit, the 2025 UNESCO General Conference | 45 | ~150 |

Expected cards are a guide, not a target. The world grid holds much of Timurid Samarkand in the central_asia
cells, so yields may be lower than the expected counts.

### Damascus (2026-12-01)

Area: Damascus governorate as decided (the old city inside the walls with the Umayyad Mosque, the Citadel, the
Street Called Straight, Bab Sharqi and the other gates, Bab Touma, the Azm Palace, Khan As'ad Pasha, the Souq
al-Hamidiyya and Midhat Pasha souq, the Jewish quarter; Salihiyya and Mount Qasioun; Midan; Muhajirin; Mezzeh;
the Hejaz station; the Barada and its seven canals) plus Eastern and Western Ghouta (Douma, Harasta, Jobar,
Zamalka, Ain Tarma, Darayya, Moadamiyeh, Sayyidah Zaynab) and Saydnaya (the convent and the prison). Maaloula,
Zabadani, Bludan, Quneitra and Homs are OUT. Region: west_asia.

- Dates: convert Hijri dates per policy.md; Ottoman Rumi dates likewise. Check edge events at 333 BCE, 634,
  1076, 1516, 1918 and 1971.
- The OUT rule covers each court and government while the area is its seat: Aram-Damascus (about 1000–732
  BCE), the Umayyad caliphs (661–750, with residences elsewhere too), the Burid atabegs (1104–1154), Nur
  al-Din's and Saladin's courts (1154–1193), the Ayyubid sultans of Damascus, the Mamluk viceroys of Syria
  (Damascus as provincial seat), the Ottoman governors of the eyalet and vilayet of Syria (1516–1918), the Arab
  Kingdom of Syria (1918–1920), the French Mandate's State of Syria and the Republic (from 1924/1946):
  accessions, court events, acts for the whole caliphate, empire, province or country, campaigns abroad,
  treaties, national elections, cabinets, coups that are not fought in the city. A ruler's mosque, madrasa,
  hospital, citadel, wall, gate, bath, khan, souq, canal, city law or plague and famine relief is IN.
- The Patriarchs of Antioch seated in Damascus (Greek Orthodox and Melkite from 1342/1724; Syriac Orthodox from
  1959) are treated like the Holy See: synods and elections OUT unless the city is the subject; building a
  church or convent IN.
- Main stage (IN as cards): Paul's conversion and escape (by tradition, dated per source), the Arab capture
  (634/635), the Abbasid takeover (750) and the desecration of the Umayyad tombs, the Second Crusade's siege
  (1148), Nur al-Din's takeover (1154), the Mongol occupation (1260), Ghazan's occupation (1300), Timur's sack
  (1400–1401), the Ottoman entry (1516), the 1860 massacre of Christians, the Damascus affair (1840), the
  British-Arab entry (1918), Faisal's coronation (1920, unsure: list), the Battle of Maysalun (1920, OUT: outside
  the area) and the French entry, the 1925 bombardment of the city in the Great Revolt, the 1945 French
  shelling of the parliament, the 1949 Za'im coup fighting, the 1963 and 1966 coups in the city, the 1973 air
  raids, the 2011 protests in Damascus and the Ghouta, the 2012 Damascus battle, the 2013 Ghouta chemical
  attack, the Siege of Eastern Ghouta (2013–2018), Darayya (2012–2016), the fall of Damascus (8 December 2024).
- International congresses, summits and games held in the area are IN as city events (the Damascus
  International Fair from 1954, the 2008 Arab League summit, the 1976 Pan Arab Games, Damascus Arab Capital of
  Culture 2008).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre333bce` | Tell Ramad and Tell Aswad in the Ghouta (Neolithic), the Amarna letters' Dimashqa, Aram-Damascus and Hazael, the Assyrian conquest (732 BCE), the Neo-Babylonian and Persian city | 30 | ~45 |
| `333bce_633` | Parmenion takes Damascus (333/332 BCE), the Seleucid and Nabataean city, Pompey (64 BCE), the Roman temple of Jupiter, Paul, Apollodorus of Damascus, the Byzantine church of John the Baptist, the Persian occupation (613–628), the Arab approach | 35 | ~55 |
| `634_1075` | the Arab capture (634/635), the Umayyad capital, the Umayyad Mosque (705–715), the Abbasid fall (750), the 869 earthquakes, the Tulunids, Ikhshidids and Fatimids, the Qarmatian attacks, the 1069 fire in the Umayyad Mosque, the Seljuk Atsiz (1076, edge) | 45 | ~90 |
| `1076_1515` | the Seljuks and Burids, the 1148 siege, Nur al-Din's hospital (1154) and madrasas, Saladin's tomb (1193), the Ayyubid citadel (1203–1216), the Salihiyya madrasas, the Mongol occupation (1260), the Mamluk city, Ibn Taymiyya's imprisonment in the Citadel, the 1348 plague, Timur's sack (1400–1401) | 45 | ~140 |
| `1516_1917` | the Ottoman entry, the Tekkiye (1554–1559), the Hajj caravan, the Azm Palace (1749), the 1759 earthquake, Ibrahim Pasha (1832–1840), the Damascus affair (1840), the 1860 massacre, Midhat Pasha's souq, the Hamidiyya souq, the Hejaz railway (1908), the telegraph and trams (1907) | 45 | ~140 |
| `1918_1970` | the 1918 entry, the Arab Kingdom, the French entry (1920), the 1925 bombardment, the National Bloc's city, the 1945 shelling, independence day (1946), the 1949 coups, the Damascus University (1923), the Damascus International Fair (1954), the 1958 union celebrations, the 1963 and 1966 coups | 45 | ~150 |
| `1971_present` | Hafez al-Assad's city, the 1973 air raids, the 1980s attacks in the city, the Damascus Spring (2000–2001), the 2008 summit, the 2011 uprising, the 2012 battle and bombings, the 2013 chemical attack, the Ghouta siege, the 2018 recapture, the fall of Damascus (2024), the 2025 church bombing (Mar Elias, Dweila) | 45 | ~180 |

Expected cards are a guide, not a target. The world grid holds much of Umayyad and Ayyubid Damascus in the
west_asia cells, so yields may be lower than the expected counts.

### Addis Ababa (2026-12-02)

Area: the chartered city as decided (the 11 sub-cities: Addis Ketema with the Merkato, Arada with Piazza and St
George's Cathedral, Kirkos, Lideta, Gulele with Entoto, Yeka with the Entoto Maryam and Raguel churches,
Bole with the airport, Kolfe Keranio, Nifas Silk-Lafto, Akaky Kaliti, Lemi-Kura; the Menelik palace (Gebbi),
the Jubilee palace, Holy Trinity Cathedral, Addis Ababa University (Sidist Kilo), Meskel Square, the Africa
Hall and the AU headquarters, the Djibouti railway station (La Gare)) plus Sululta and Burayu. Debre Libanos,
Debre Zeit (Bishoftu), Ankober and Adwa are OUT. Region: subsaharan_africa.

- Dates: the Ethiopian calendar is 7–8 years behind CE and its year starts on 11 September (12 in a year before
  a Gregorian leap year): convert per policy.md, and write the Ethiopian year in the event only when the source
  gives no CE date. Check edge events at 1886 (the founding: some sources give 1886, some 1887 or 1889 for the
  name or the move from Entoto), 1936 (the Italian entry, 5 May) and 1974/1975.
- The OUT rule covers each court and government seated in the city: Menelik II's court (Entoto from about 1881,
  Addis Ababa from 1886/1887), Zewditu and Haile Selassie, the Italian East Africa government (1936–1941), the
  Derg (1974–1987), the PDRE, the transitional and federal governments: accessions, coronations held for the
  whole empire (unsure: list), national laws, cabinets, wars abroad (Adwa is OUT), national elections. A
  ruler's palace, church, school, hospital, road, water supply, bank building or city law is IN.
- The OAU and AU, the UN Economic Commission for Africa and other bodies seated in the city: the founding
  conference of the OAU (May 1963), the building of Africa Hall (1961) and the AU headquarters (2012) are IN;
  each annual summit is OUT unless it is a landmark held in the city (the 2002 AU launch is in Durban: OUT).
- Main stage (IN as cards): the Italian entry (5 May 1936), the Yekatit 12 massacre (19 February 1937), the
  return of Haile Selassie (5 May 1941), the December 1960 coup attempt and the fighting in the city, the 1969
  student protests, the Derg's execution of the 60 officials (November 1974), the Red Terror in the city
  (1977–1978), the EPRDF entry (28 May 1991), the 2005 post-election killings, the 2016 and 2018 protests in the
  city, the 2018 Meskel Square grenade attack, the 2020 Hachalu Hundessa killing and the riots, the 2017 Koshe
  landfill collapse.
- International congresses and games held in the area are IN as city events (the 1963 OAU conference, the 2015
  Financing for Development conference).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1886` | Stone Age finds near the city (Melka Kunture is OUT), the medieval Entoto and Yerer sites, Zara Yaqob's and Lebna Dengel's camps (unsure: list), the Oromo settlement of the Finfinne hot springs, Menelik at Entoto (about 1881), the Entoto churches | 25 | ~25 |
| `1886_1935` | Taytu's founding at Finfinne, the Gebbi, St George's (1896) and the Adwa victory celebrations, the eucalyptus, the Djibouti railway reaching the city (1917), the Bank of Abyssinia (1905), Menelik II School (1908), Zewditu's coronation in the city, Ras Tafari's works, the Tafari Makonnen school (1925), the 1930 coronation, Holy Trinity, the first parliament building (1931), the radio station | 45 | ~110 |
| `1936_1974` | the May 1936 looting and the Italian entry, Yekatit 12, the Italian city plan and Merkato, the 1941 return, Addis Ababa University (1950), Ethiopian Airlines (1945), the Jubilee palace (1955), Africa Hall (1961), the 1960 coup attempt, the OAU founding (1963), the Haile Selassie I stadium, the 1974 revolution in the city | 45 | ~140 |
| `1975_present` | the Derg's land and urban house nationalisation (1975), the kebeles, the Red Terror, the 1984 Derg anniversary, the 1991 EPRDF entry, the Bole airport terminals, the 2005 killings, the ring road, the AU headquarters (2012), the light rail (2015), the 2017 Koshe collapse, the 2018 protests and grenade attack, the 2020 Hachalu riots, the Sheger and Entoto parks, the corridor demolitions (2024) | 45 | ~180 |

Expected cards are a guide, not a target. Much of 1886–1974 national history happened in the city: apply the
OUT rule strictly and list unsure items in the report.

### Timbuktu (2026-12-02)

Area: Timbuktu town as decided (the Djinguereber, Sankore and Sidi Yahya mosques, the Ahmed Baba Institute, the
mausoleums of the 333 saints, the manuscript libraries (Mamma Haidara, Fondo Kati), the Badjindé, Sareikeina and
Bella Farandja quarters, the houses of Laing, Caillié and Barth, the market) plus the Kabara port and the
Timbuktu airport. Djenné, Gao, Goundam, Lake Faguibine, Araouane and Taoudenni are OUT. Region:
subsaharan_africa.

- Dates: the Ta'rikh al-Sudan and Ta'rikh al-Fattash give Hijri dates: convert per policy.md and give a
  chronicle-only date confidence `medium` (`low` where the chronicles disagree). Check edge events at 1468 (Sonni
  Ali's capture, some sources 1469), 1591 (the Moroccan entry, 30 May 1591) and 1893/1894 (Boiteux's flotilla
  reaches Kabara in December 1893; Bonnier enters and is killed in January 1894; Joffre arrives in February
  1894).
- The town is ruled from elsewhere for most of its history (Mali, Songhay, Morocco, the Tuareg, the Fulani of
  Massina, France, Mali): the acts of these states for their whole realm are OUT; their governors of Timbuktu
  (the Timbuktu-koi, the Arma pashas, the French commandants) and the qadis and imams of the town are city
  officials and their acts are IN.
- Main stage (IN as cards): Mansa Musa's Djinguereber (about 1325), the Mossi sack (about 1329/1333, by the
  chronicles), the Tuareg takeover (1433/1434), Sonni Ali's capture and the persecution of the scholars, the
  Moroccan entry (1591), the arrest and exile of Ahmad Baba and the scholars (1593), the Arma revolts in the town,
  the Massina Fulani occupation (1826) and the Tuareg and Kunta years, Laing's stay and death (1826; the death is
  near the town: date as the source), Caillié (1828), Barth (1853–1854), the French entry, the 1990s Tuareg
  rebellion at Timbuktu, the 1996 Flame of Peace, the 2012 occupation by MNLA, Ansar Dine and AQIM, the 2012
  mausoleum and mosque-door destruction, the manuscript burning and the rescue, the January 2013 liberation, the
  2023 blockade and attacks on the town.
- International events held in the town are IN as city events (the 1988 UNESCO listing; the ICC trial of Ahmad
  al-Faqi al-Mahdi (2016) is held in The Hague: unsure, list).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1468` | the Tuareg camp (about 1100, by the chronicles), the well of Buktu, Malian rule, Mansa Musa and al-Sahili's Djinguereber, the Sankore mosque, the Mossi sack, Ibn Battuta's visit (1353), the Tuareg takeover under Akil | 30 | ~30 |
| `1468_1590` | Sonni Ali's capture, Askia Muhammad and the scholars, Leo Africanus's visit (about 1510), the Sankore scholars (Mahmud Aqit, al-Wangari), the Djinguereber rebuilding (1570s), the qadis, Ahmad Baba's early works | 35 | ~50 |
| `1591_1893` | the Moroccan entry and the Kasbah, the 1593 arrests, the Arma pashas, the Ta'rikh al-Sudan (about 1655), the Tuareg sieges (1737 and after), the Kunta family, the Massina occupation, Laing, Caillié, Barth, the Toucouleur attacks, Boiteux's flotilla at Kabara | 45 | ~70 |
| `1894_present` | Bonnier and the Tuareg attack, Joffre, the French fort, the camel corps, the Ahmed Baba Institute (1973), the 1988 UNESCO listing, the 1990 and 1994 rebellions, the 1996 Flame of Peace, the 2006 Mamma Haidara library, the 2012 occupation and destruction, the 2013 liberation, the 2015–2016 mausoleum rebuilding, MINUSMA's base (2013–2023), the 2023 blockade | 45 | ~90 |

Expected cards are a guide, not a target. Timbuktu is thin: do not pad.

### Kinshasa (2026-12-02)

Area: Kinshasa province as decided (the 24 communes: Gombe with the Boulevard du 30 Juin, the Palais de la
Nation and the central station; Kintambo with Stanley's station; Lingwala, Kinshasa, Barumbu, Kasa-Vubu,
Bandalungwa, Ngiri-Ngiri, Matonge in Kalamu, Lemba with the University of Kinshasa, Limete, Ngaliema with Mont
Ngaliema, Masina, N'djili with the airport, N'sele with the N'sele domain, Maluku and the others; the Stade des
Martyrs, the Stade Tata Raphaël, the Pool Malebo and the Kinshasa side of the Congo river). Brazzaville, Matadi
and the Inga dams are OUT. Region: subsaharan_africa.

- Dates: check edge events at 1881 (Stanley founds Léopoldville station, December 1881), 1959/1960 and
  1996/1997 (the AFDL entry, 17 May 1997).
- The OUT rule covers each government seated in the city: the Belgian Congo government (moved from Boma to
  Léopoldville, decided 1923, done 1929), the Republic of the Congo and Zaire, the DRC: national laws, cabinets,
  elections, inaugurations, treaties, wars fought elsewhere. A government's palace, ministry building, stadium,
  university, road, bridge, airport, city law or epidemic relief is IN. The Teke and Humbu chiefs at the pool
  (Ngaliema, Nchuvila) are city rulers: IN.
- Main stage (IN as cards): the 4 January 1959 riots, the 30 June 1960 independence ceremony and Lumumba's
  speech in the Palais de la Nation (unsure: list), Lumumba's arrest in the city (unsure: list), the 1966
  Pentecost hangings, the 1969 student massacre at Lovanium, the 1974 Rumble in the Jungle, the 1991 and 1993
  pillages, the 1997 AFDL entry, the 1998 Battle of Kinshasa, Laurent-Désiré Kabila's assassination at the
  Palais de Marbre (2001, unsure: list), the 2006 fighting between Kabila and Bemba forces, the 2007 Bemba
  fighting, the 2016 and 2018 protests and killings, the 2024 coup attempt at the Palais de la Nation, the
  January 2025 embassy attacks.
- International congresses and games held in the area are IN as city events (the 2012 Francophonie summit, the
  1974 fight, the 2023 Jeux de la Francophonie).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1881` | Stone Age finds on the Pool and Mont Ngaliema, the Teke and Humbu villages (Nshasa, Ntamo), the Pool Malebo trade, the Portuguese reports of the pool, Stanley's 1877 passage | 25 | ~20 |
| `1881_1959` | Stanley founds Léopoldville (1881), the Kinshasa trading post, the Matadi–Léopoldville railway (1898), sleeping sickness, the capital move (1923–1929), the cités indigènes, Sabena and the airfield, the Second World War boom, Lovanium University (1954), the African jazz bands (Kabasele, Franco), the ABAKO meeting and the 4 January 1959 riots | 45 | ~110 |
| `1960_1996` | independence in the city, the 1960–1965 crisis in Léopoldville, the 1966 renaming as Kinshasa, the Pentecost hangings, the N'djili airport, the Stade du 20 Mai, the 1969 massacre, the N'sele domain, the 1974 fight, the Sozacom tower, Papa Wemba and the sapeurs, the 1990 democratisation in the city, the 1991 and 1993 pillages | 45 | ~150 |
| `1997_present` | the AFDL entry, the 1998 battle, Kabila's assassination, the 2006 and 2007 fighting, the Cinquantenaire hospital, the Boulevard du 30 Juin rebuilding (2010), the 2012 Francophonie summit, the 2016–2018 protests, the 2019 floods, the 2023 Pope Francis visit, the 2023 Francophonie Games, the 2024 coup attempt, the 2025 embassy attacks, the April 2025 floods | 45 | ~150 |

Expected cards are a guide, not a target.

### Lima (2026-12-02)

Area: Lima Metropolitan as decided (the historic centre with the Plaza Mayor, the Cathedral, the Government
Palace, San Francisco and its catacombs, Santo Domingo, the Torre Tagle palace; Rímac with the Alameda de los
Descalzos and the Plaza de Acho; Barranco, Miraflores and the Huaca Pucllana; San Isidro with the Huaca
Huallamarca; Pueblo Libre; Chorrillos, Villa El Salvador, Comas and the other districts; the Rímac river) plus
Callao (the port, the Real Felipe fortress, La Punta, San Lorenzo Island) and Pachacamac. Ancón (in Lima
province) is IN; Cusco, Paracas, Huacho and Caral are OUT. Region: latin_america.

- Dates: check edge events at 1535 (the founding, 18 January 1535), 1820/1821 (San Martín lands at Paracas in
  1820, OUT; he enters Lima in July 1821 and proclaims independence on 28 July 1821) and 1979/1980.
- The OUT rule covers each government seated in the city: the viceroys of Peru (1544–1824), the Audiencia, the
  Inquisition's acts for the viceroyalty (an auto-da-fé held in the city is IN), the archbishops' acts for the
  province, the Republic's presidents, congress and governments: accessions, national laws, wars fought
  elsewhere, treaties, national elections. A viceroy's or president's building, wall, bridge, water supply,
  hospital, university, city law or earthquake relief is IN. The cabildo and the mayors of Lima are city
  government: IN.
- Main stage (IN as cards): the 1536 Inca siege of Lima, the 1615 Spilbergen raid and the Dutch blockade of
  Callao (1624), the 1687 and 1746 earthquakes and the Callao tsunami, the 1821 proclamation in the Plaza Mayor,
  the Rodil siege of Callao (1824–1826), the 1866 Battle of Callao (2 May), the Battles of San Juan and
  Miraflores and the Chilean occupation (1881–1883), the 1914 Benavides coup in the palace (unsure: list), the
  1919 general strike, the 1940 earthquake, the 1975 police strike and riots (Limazo), the 1992 Tarata bombing,
  the 1996–1997 Japanese embassy hostage crisis, the 2000 Four Suyos march, the 2020 protests, the 2023 Toma de
  Lima.
- International congresses and games held in the area are IN as city events (the 1847 and 1864 American
  congresses, the 1938 Pan-American Conference, APEC 2008, 2016 and 2024, COP20 (2014), the 2019 Pan American
  Games).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1535` | the Lithic and Archaic sites (Chivateros), El Paraíso, Garagay, the Lima culture and the huacas (Pucllana, Maranga), Pachacamac's temples and oracle, the Ychsma, the Inca conquest of the valley, Hernando Pizarro at Pachacamac (1533) | 30 | ~50 |
| `1535_1820` | the founding, the 1536 siege, the University of San Marcos (1551), the Cathedral, the Inquisition (1570), Santa Rosa and San Martín de Porres, the Callao and Lima walls (1684–1687), the 1687 and 1746 earthquakes, the Real Felipe, the Plaza de Acho (1766), the Alameda, the bullfights and the Amancaes feast | 45 | ~140 |
| `1821_1918` | the 1821 proclamation, the Rodil siege, the guano boom, the railway to Callao (1851), the 1866 battle, the 1868 yellow fever, the Exposition Park, the Chilean occupation, the Crisis of the 1890s in the city, the Paseo Colón, the 1904 electric trams, the University reform | 45 | ~150 |
| `1919_1979` | Leguía's Oncenio works in the city (Plaza San Martín, Avenida Leguía), the 1919 strike, the 1940 earthquake, the barriadas and the 1971 Villa El Salvador invasion, the Estadio Nacional disaster (1964), the 1970 earthquake effects in Lima (unsure: list), the Limazo (1975) | 45 | ~160 |
| `1980_present` | Shining Path in the city (the 1980 dead dogs, Tarata 1992, Guzmán's capture in Surquillo 1992), the 1996 hostage crisis, the 1991 cholera, the 2000 march, the Metropolitano (2010), Lima Metro Line 1 (2011) and Line 2, the 2019 Pan American Games, the 2020 protests, the 2023 protests, APEC 2024, the Chancay port is OUT | 45 | ~200 |

Expected cards are a guide, not a target.

### Havana (2026-12-02)

Area: Havana province as decided (the 15 municipalities: La Habana Vieja with the Plaza de Armas, El Templete,
the Castillo de la Real Fuerza, the Cathedral, the Capitolio, the city walls; Centro Habana with the Malecón;
Plaza de la Revolución with Vedado and the University; Playa with Miramar; Marianao with Camp Columbia (Ciudad
Libertad); Regla; Guanabacoa; La Habana del Este with El Morro, La Cabaña, Casablanca and Cojímar; San Miguel
del Padrón; Boyeros with the José Martí airport; Arroyo Naranjo; Cotorro; Diez de Octubre; Cerro; La Lisa).
Mariel, Matanzas and the Isle of Youth are OUT. Region: latin_america.

- Dates: check edge events at 1514/1519 (the San Cristóbal founding on the south coast and the move to the
  harbour: date per source; the south-coast site is OUT), 1607 (the capital is fixed at Havana by royal decree,
  the captain-general resides there), 1762/1763 and 1898/1899 (the US takes over on 1 January 1899).
- The OUT rule covers each government seated in the city: the captains-general and governors (from 1607), the
  US military governments (1899–1902, 1906–1909), the Republic of Cuba, the revolutionary government (from
  1959): national laws, cabinets, elections, wars fought elsewhere, treaties. A government's fortress, wall,
  palace, aqueduct, road, school, hospital, city law or epidemic relief is IN. The cabildo and the mayors of
  Havana are city government: IN.
- Main stage (IN as cards): the 1538 French raid, Jacques de Sores's sack (1555), the 1762 British siege and
  occupation, the 1871 execution of the eight medical students, the Maine explosion (15 February 1898), the
  1933 Sergeants' Revolt at Camp Columbia, the 1957 Presidential Palace attack, Castro's entry (8 January
  1959), the La Coubre explosion (4 March 1960), the 1961 Bay of Pigs air raids on the city, the 1980 Peruvian
  embassy crisis, the 1994 Maleconazo, the 1998 papal visit, the 2016 Obama visit and the Rolling Stones
  concert, the 11 July 2021 protests in the city, the 2022 Hotel Saratoga explosion, the 2024 blackouts and
  protests.
- International congresses and games held in the area are IN as city events (the 1928 Pan-American Conference,
  the 1946 mafia conference at the Hotel Nacional, the 1966 Tricontinental, the 1979 and 2006 Non-Aligned
  summits, the 1991 Pan American Games, the 2012–2016 Colombian peace talks, the 2016 Francis–Kirill meeting at
  the airport).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1607` | the Taíno sites in the area, the move to the harbour, the 1538 and 1555 raids, the Castillo de la Real Fuerza (1558–1577), the fleet system and Havana as its port, El Morro and La Punta begun (1589), the Zanja Real (1592), the city title (1592) | 30 | ~45 |
| `1607_1761` | the captain-general's seat, the shipyard, the city walls (1674–1740), the Cathedral's Jesuit church, the University (1728), the Tobacco Factory and the 1717 vegueros revolt in the city, El Templete's ceiba, the 1740s Royal Company | 45 | ~90 |
| `1762_1898` | the British siege and occupation (1762–1763), La Cabaña (1763–1774), the Palacio de los Capitanes Generales, the Paseo del Prado, the 1837 railway to Bejucal, the Tacón theatre (1838), the demolition of the walls (from 1863), the 1871 execution, the cigar factories, the 1898 Maine | 45 | ~150 |
| `1899_1958` | the US occupation's city works (the Malecón, from 1901), the 1902 Republic flag at El Morro, the University hill, the Capitolio (1929), the 1928 conference, the 1933 revolts in the city, the Hotel Nacional siege (1933), the casinos and the mafia, the FOCSA building, the 1957 palace attack, the 1958 kidnapping of Fangio | 45 | ~160 |
| `1959_present` | the 1959 entry, the La Coubre explosion, the 1961 raids, the Plaza de la Revolución rallies, the 1966 Tricontinental, the 1980 embassy crisis and Mariel exodus in the city, the 1982 Old Havana UNESCO listing, the 1994 Maleconazo, the 1998 papal visit, the 2016 Obama visit, the 2019 500th anniversary and the Capitolio reopening, the 2021 protests, the 2022 Saratoga explosion, the 2024 blackouts | 45 | ~200 |

Expected cards are a guide, not a target.

### Hanoi (2026-12-02)

Area: Hanoi municipality, post-2008 borders as decided (Hoàn Kiếm with the lake and the Old Quarter, Ba Đình with
the Thăng Long citadel, the Ho Chi Minh mausoleum and the One Pillar Pagoda, Đống Đa with the Temple of
Literature and the Đống Đa mound, Hai Bà Trưng, Tây Hồ with the West Lake, Long Biên with the Long Biên bridge,
Gia Lâm, Cầu Giấy, Hà Đông, Sơn Tây with the old citadel and Đường Lâm, Đông Anh with Cổ Loa, Sóc Sơn with Nội
Bài airport and the Sóc temple, Ba Vì, Mỹ Đức with the Perfume Pagoda, and the rest). Hải Phòng, Bắc Ninh (the
Dâu and Bút Tháp pagodas) and Hoa Lư are OUT. Region: southeast_asia.

- Dates: the chronicles (Đại Việt sử ký toàn thư, Khâm định Việt sử) use the Vietnamese lunar calendar and
  reign years: convert per policy.md and check lunar 11th- and 12th-month dates at era edges (1010, 1427/1428,
  1872/1873, 1954/1955). Legendary dates (the Hùng kings, An Dương Vương's Cổ Loa) are `low` or `disputed`.
- The OUT rule covers each court and government seated in the area: An Dương Vương at Cổ Loa, the Chinese
  protectorate seats (Tống Bình, Đại La; the governors' acts for all of Annam are OUT, works in the city are
  IN), the Lý, Trần, Hồ (in Thăng Long until 1397), Lê and Mạc courts, the Lê–Trịnh courts in Thăng Long, the
  French Indochina government (seat Hanoi from 1902), the DRV and the SRV: accessions, national laws, wars
  fought elsewhere, treaties, national elections, party congresses. A ruler's citadel, wall, pagoda, temple,
  school, dyke, bridge, market, city law or flood relief is IN; so are the court examinations held in the city
  (dated per source).
- Main stage (IN as cards): the founding move of Lý Thái Tổ (1010), the Song attack on the Như Nguyệt line
  (1077, OUT: outside the area), the Mongol occupations of Thăng Long (1258, 1285, 1288), the Ming occupation
  of Đông Quan (1407–1427) and the siege of 1426–1427, Lê Lợi's entry (1428), the Mạc taking of the city
  (1527) and the Lê–Trịnh recapture (1592), the Tây Sơn entry (1786) and the Battle of Ngọc Hồi–Đống Đa (1789),
  Garnier's capture (1873), Rivière's capture and death (1882–1883), the 1908 poisoning plot, the August 1945
  revolution in the city and the 2 September 1945 Ba Đình declaration, the December 1946 battle, the 1954
  takeover (10 October), the US bombing (1966–1972) and the Christmas bombing (1972), Ho Chi Minh's funeral
  (1969).
- International congresses and summits held in the area are IN as city events (the 1997 Francophonie summit,
  the 2006 APEC, the 2010 ASEAN summits, the 2019 Trump–Kim summit, the SEA Games 2003 and 2021/2022).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1010` | the Đông Sơn finds in the area, Cổ Loa (An Dương Vương, the spiral walls), the Trưng sisters' rising (40 CE: Mê Linh, IN if in the area), the Chinese seats Tống Bình and Đại La (Gao Pian's walls, 866), the Phùng Hưng rising (about 791), the Sóc temple | 30 | ~45 |
| `1010_1427` | the Thăng Long move, the One Pillar Pagoda (1049), the Temple of Literature (1070) and the Imperial Academy (1076), the first examinations (1075), the dykes, the Mongol occupations, the Trần city, the Hồ move, the Ming Đông Quan, the 1426–1427 siege | 45 | ~110 |
| `1428_1872` | Lê Lợi's entry and the Lake of the Returned Sword legend, the Lê city, the Mạc and Trịnh wars in the city, the Trịnh palace, the 1786 and 1789 battles, the Nguyễn move to Huế (1802), the new Hanoi citadel (1805), the city named Hà Nội (1831), the Ngọc Sơn temple and The Húc bridge | 45 | ~110 |
| `1873_1954` | Garnier and Rivière, the French concession, the demolition of the citadel walls (1894–1897), the Doumer bridge (1902), the Opera House (1911), the 1902 exhibition, the Indochina University (1906), the 1908 plot, the Japanese occupation and the 1945 famine in the city, the August Revolution, the 1946 battle, the 1954 takeover | 45 | ~150 |
| `1955_present` | the DRV capital's city works, the Ba Đình rallies, the 1966–1972 bombing, the Ho Chi Minh mausoleum (1975), the Đổi Mới city, the Old Quarter, the 2008 merger, Nội Bài terminals, the 2010 Thăng Long millennium, the Hanoi Metro (2021), the 2019 summit, the 2024 Typhoon Yagi floods | 45 | ~180 |

Expected cards are a guide, not a target.

### Manila (2026-12-02)

Area: Metro Manila as decided (the 17 local government units: Manila with Intramuros, Fort Santiago, San
Agustín church, the Manila Cathedral, Binondo, Tondo, Quiapo, Malacañang, Rizal Park (Luneta), Ermita and the
Pasig river; Quezon City with Pugad Lawin, the University of the Philippines and the EDSA shrine; Makati;
Pasay with the airport and the Cultural Center; Taguig with Fort Bonifacio; Caloocan; Pasig; Mandaluyong; San
Juan with the Pinaglabanan shrine; Parañaque; Las Piñas with the Bamboo Organ; Muntinlupa; Marikina;
Valenzuela; Malabon; Navotas; Pateros) and Manila Bay by the city. Cavite (the naval base, Kawit and Imus),
Corregidor and Bataan are OUT. Region: southeast_asia.

- Dates: check edge events at 1570/1571 (Goiti's attack on Maynila, 1570; Legazpi's founding, 24 June 1571),
  1761/1762, 1897/1898 and 1945/1946. Dates in the islands before 31 December 1844 follow the American side
  of the date line: use the date the source gives, and note any one-day shift.
- The OUT rule covers each government seated in the city: the Spanish governors-general and the Audiencia
  (1571–1898), the US Insular Government (1901–1935), the Commonwealth, the Republic: national laws, cabinets,
  elections, inaugurations, wars fought elsewhere, treaties. A government's wall, fort, church, palace,
  bridge, school, hospital, city law or fire and earthquake relief is IN. The archbishops' acts for the
  province are OUT unless the city is the subject.
- Main stage (IN as cards): the 1570 battle and the founding, Limahong's attack (1574), the Chinese uprisings
  and massacres (1603, 1639, 1662, 1686, 1762), the 1645 earthquake, the British occupation (1762–1764), the
  1872 GomBurZa execution at Bagumbayan, the Cry of Pugad Lawin (1896), the Battle of San Juan del Monte (1896),
  Rizal's execution (30 December 1896), the 1898 Battle of Manila, the 1899 outbreak of war at San Juan
  bridge, the Japanese entry (2 January 1942), the Battle of Manila (1945), the First Quarter Storm (1970), the
  Plaza Miranda bombing (1971), the Aquino assassination at the airport (1983), the 1986 EDSA revolution, the
  1989 coup attempt in Makati, EDSA II (2001), the 2007 Manila Peninsula siege, the 2010 hostage crisis, the
  2009 Typhoon Ketsana floods, the papal visits (1970, 1981, 1995 with World Youth Day, 2015).
- International congresses and games held in the area are IN as city events (the 1954 SEATO conference, the
  1966 Manila Summit, the 1976 IMF–World Bank meetings, the 1975 Thrilla in Manila, APEC 1996 (Subic is OUT;
  the Manila meetings IN) and 2015, the 2017 ASEAN summits, the 2019 SEA Games events in the area).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1571` | the Laguna copperplate (900: found at Lumban, OUT; it names Tondo: unsure, list), the kingdoms of Tondo and Maynila, the Brunei link, Rajah Sulayman, the 1570 battle | 25 | ~25 |
| `1571_1761` | the founding, Limahong, Intramuros's walls (from 1590), Fort Santiago, San Agustín (1607), the Manila galleon, the Parián, the Chinese massacres, the University of Santo Tomas (1611), the 1645 earthquake, the Las Piñas, Quiapo and Binondo churches | 45 | ~110 |
| `1762_1897` | the British occupation, the Royal Philippine Company, the 1863 earthquake, the Puente de España, the Suez-route boom, the trams (1888), GomBurZa, the Katipunan founding in Tondo (7 July 1892), the Cry of Pugad Lawin, Rizal's execution | 45 | ~120 |
| `1898_1945` | the 1898 battle, the 1899 outbreak, the Burnham plan (1905), the Manila Hotel (1912), the University of the Philippines (1908), the Metropolitan Theater (1931), Quezon City (1939), the Japanese occupation, the Battle of Manila and the destruction of Intramuros | 45 | ~150 |
| `1946_present` | the 1946 independence day ceremony at Luneta (unsure: list), Quezon City as capital (1948–1976), Metro Manila (1975), the CCP, the 1970–1971 protests, the Aquino assassination, EDSA 1986, the 1989 coup attempt, the LRT (1984) and MRT, EDSA II, the 2010 hostage crisis, the 2013 and 2015 papal events, the 2023 NAIA outage, the 2024 floods | 45 | ~200 |

Expected cards are a guide, not a target.

### Lahore (2026-12-02)

Area: Lahore district as decided (the walled city with its 13 gates, the Lahore Fort with the Sheesh Mahal and
Alamgiri Gate, the Badshahi Mosque, the Wazir Khan Mosque, the Sunehri Mosque, Ranjit Singh's samadhi, the Data
Darbar, Anarkali and the Mall, the Shalimar Gardens, the Lahore Museum, Government College, Minar-e-Pakistan
in the Iqbal Park, Model Town, Gulberg, Cantonment, Defence, the Ravi by the city, the BRB canal) plus Shahdara
(the tombs of Jahangir, Nur Jahan and Asif Khan) and the Wagah border post. Kasur, Sheikhupura, Amritsar and
Harappa are OUT. Region: south_asia.

- Dates: convert Hijri, Vikram Samvat and Nanakshahi dates per policy.md. Check edge events at 1186 (Muhammad
  of Ghor takes Lahore from Khusrau Malik: some sources give 1186, others 1187), 1524 (Babur burns the city),
  1799 (Ranjit Singh takes Lahore, 7 July 1799) and 1946/1947.
- The OUT rule covers each court and government seated in the city: the Ghaznavid court at Lahore (about
  1163–1186), the Mughal court while resident (Akbar 1585–1598, Jahangir and Shah Jahan at times), the Sikh
  Empire's court (1799–1849), the Punjab provincial government (seat Lahore from 1849), and the Punjab
  government of Pakistan: accessions, laws for the whole realm or province, campaigns abroad, treaties,
  provincial and national elections. A ruler's fort, mosque, garden, tomb, gate, school, canal, city law or
  famine relief is IN. The Mughal governors of Lahore and the Sikh misl chiefs who held the city (the three
  "Bhangi" rulers, 1765–1799) are city rulers: IN.
- Main stage (IN as cards): the Ghaznavid capture (about 1021), the Mongol sack (1241), Timur's army at Lahore
  (1398, unsure: list), Babur's sack (1524), Guru Arjan's death in Lahore (1606), Nadir Shah's entry (1739),
  the Durrani invasions and the Sikh captures of the city, the 1846 British entry and the Treaty of Lahore
  (signed in the city: unsure, list), the 1849 annexation durbar, the 1928 Simon Commission protest and Lala
  Lajpat Rai, the Saunders killing (1928), the trial and execution of Bhagat Singh, Rajguru and Sukhdev (1931),
  the 1940 Lahore Resolution, the 1947 Partition riots and fires, the 1953 anti-Ahmadi riots and martial law in
  the city, the 1965 Battle of Lahore at the BRB canal, the 1999 Lahore Declaration and the bus, the 2009 Sri
  Lanka team attack, the 2010 Ahmadi mosque attacks, the 2016 Gulshan-e-Iqbal park bombing, the 9 May 2023
  attack on the Corps Commander's house.
- International congresses and games held in the area are IN as city events (the 1929 Lahore session of the
  Indian National Congress (Purna Swaraj), the 1974 OIC summit, the 1996 Cricket World Cup final, the
  1999 Lahore summit).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1186` | the legends of Lava, the Hindu Shahi city, the Ghaznavid capture, Ayaz's governorship and the walls, Ali Hujwiri (Data Ganj Bakhsh, died about 1072), Masud Sa'd Salman, the Ghaznavid capital | 30 | ~40 |
| `1186_1524` | Muhammad of Ghor, Qutb al-Din Aibak's death at polo in Lahore (1210) and his tomb, the Mongol sack (1241), the Khokhar and Mongol raids, the Tughluq and Sayyid governors, the Lodi governors (Daulat Khan Lodi), Babur's sack | 35 | ~50 |
| `1525_1798` | Kamran's baradari, Akbar's fort and walls, Jahangir's and Shah Jahan's works, Guru Arjan, the Wazir Khan Mosque (1641), the Shalimar Gardens (1641–1642), the Badshahi Mosque (1673), the tombs at Shahdara, the Mughal governors, Nadir Shah, the Durrani wars, the Bhangi rule | 45 | ~110 |
| `1799_1946` | Ranjit Singh's city, the Hazuri Bagh, the samadhi, the 1846 entry, annexation, the Mall and the Lahore Museum (1865), Government College (1864), Mayo School, Punjab University (1882), Kipling's city, the Lahore Railway Station (1860), the 1919 martial law in Lahore, the 1928–1931 events, Iqbal in Lahore, the 1940 resolution | 45 | ~160 |
| `1947_present` | Partition in the city, the refugees and the Walton camp, Minar-e-Pakistan (1968), the 1953 riots, the 1965 battle, the 1974 OIC summit, Gaddafi Stadium, the 1999 summit, the 2009, 2010 and 2016 attacks, the Lahore Metrobus (2013), the Orange Line (2020), the smog crises, the May 2023 attack | 45 | ~200 |

Expected cards are a guide, not a target.

### Varanasi (2026-12-02)

Area: Varanasi city (Kashi, Banaras) as proposed (the ghats from Assi to Raj Ghat with Dashashwamedh and
Manikarnika, the Kashi Vishwanath temple and corridor, the Gyanvapi mosque, Alamgir (Dharhara) Mosque, the
Annapurna, Durga and Sankat Mochan temples, the Kashi Karvat, Man Mandir and its observatory, Raj Ghat
(the Rajghat plateau excavations), Lahartara, Kabir Chaura, Banaras Hindu University, Sampurnanand Sanskrit
University, the Malviya bridge, the Cantonment, the Varuna and Assi rivers) plus Sarnath and Ramnagar (the
fort and the Ramlila grounds). Chunar, Mirzapur, Ghazipur and Kaushambi are OUT. Region: south_asia.

- Dates: the traditional dates of the Buddha's first sermon at Sarnath and of Kabir and Tulsidas are disputed:
  write the source's year and mark the event `disputed`. Convert Vikram Samvat, Hijri and Fasli dates per
  policy.md. Check edge events at 1194 (the Ghurid sack after the Battle of Chandawar), 1737/1738 (Mansa Ram
  gets the zamindari of Banaras), 1856/1857 and 1946/1947.
- The OUT rule covers each court seated in the area: the Kashi mahajanapada court, the Gahadavala kings (who
  held Varanasi and Kannauj as capitals: their land grants and acts for the realm are OUT, their works in the
  city IN). The rajas of Banaras (1738–1949, seat at Ramnagar) are city rulers: their acts in the city are IN,
  their acts for the whole state OUT. The Mughal, Awadh, British and Uttar Pradesh governments are not seated
  in the city: their acts are OUT unless Varanasi is the subject.
- Main stage (IN as cards): the Buddha's first sermon (by tradition), Ashoka's pillar at Sarnath, Xuanzang's
  visit (about 637), the Ghurid sack (1194), the destruction and rebuilding of the Vishwanath temple (1194,
  1585 under Todar Mal and Narayan Bhatt, 1669 under Aurangzeb), the Gyanvapi mosque, Ahilyabai Holkar's
  Vishwanath temple (1780), Chait Singh's revolt against Hastings at Shivala (1781), Wazir Ali's 1799 killing
  of Cherry, the 1809 riots, the 1857 mutiny at Benares (4 June), the BHU founding and Gandhi's speech (1916),
  the 1991 Gyanvapi suit, the 2006 Sankat Mochan and Cantonment bombings, the 2010 Sheetla Ghat bombing, the
  Gyanvapi survey and the 2024 puja order (unsure: list), the Kashi Vishwanath corridor (2021).
- International congresses held in the area are IN as city events (the 2023 G20 development ministers'
  meeting).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1194` | the Rajghat and Aktha excavations, Kashi in the Vedic and Buddhist texts, the Buddha at Sarnath, Ashoka's pillar and the Dhamek stupa, the Mauryan, Kushan and Gupta finds, the Sarnath Buddha (5th century), Xuanzang, Adi Shankara by tradition, the Gahadavala city | 30 | ~45 |
| `1194_1737` | the Ghurid sack, the Delhi Sultanate and Jaunpur governors, Kabir and Ravidas by tradition, Tulsidas and the Ramcharitmanas (begun 1574 by tradition), Raja Man Singh's ghat and temple, the 1585 Vishwanath, Jai Singh's observatory (1737, edge), the 1669 demolition and the Gyanvapi mosque, the Alamgir Mosque | 35 | ~70 |
| `1738_1856` | Mansa Ram and Balwant Singh, the Ramnagar fort (1750), the Benares cession to the Company (1775), the Chait Singh revolt, Ahilyabai's temple, Jonathan Duncan's Sanskrit College (1791), Wazir Ali's attack, the ghats rebuilt by the Marathas, James Prinsep's census and map (1820s), Ranjit Singh's gold for the temple (1835) | 45 | ~90 |
| `1857_1946` | the 1857 mutiny, the Dufferin bridge (1887), the municipality, BHU (1916), the Kashi Vidyapith (1921), the 1931 and 1939 riots in the city, the Sarnath excavations and the Mulagandhakuti Vihara (1931), Premchand and Jaishankar Prasad in the city, the Bharat Mata temple (1936) | 45 | ~110 |
| `1947_present` | Banaras state merged into Uttar Pradesh (1949: unsure, list), the city renamed Varanasi (1956), the Sankat Mochan Music Festival, the 1991 suit, the 2006 and 2010 bombings, the Ganga cleaning, the 2021 corridor, the Gyanvapi court rulings (2022–2024), the 2023 G20 meeting, the Ganga ropeway | 45 | ~150 |

Expected cards are a guide, not a target. Many old dates are traditional: mark them `disputed` and do not pad.

### Boston (2026-12-02)

Area: Boston as decided, with the annexed towns (the North End with the Old North Church and Paul Revere House,
the Old State House, Faneuil Hall, the Common and the Public Garden, Beacon Hill with the State House, the Back
Bay with Copley Square and Trinity Church, the South End, Charlestown with Bunker Hill and the Navy Yard, East
Boston with Logan Airport, South Boston with Dorchester Heights, Roxbury, Dorchester, Jamaica Plain, West
Roxbury, Brighton, Hyde Park, Fenway, Mission Hill) plus Cambridge (Harvard, MIT, the Common), Brookline, the
Boston Harbor Islands, Lexington (the Green), Concord (the North Bridge, Walden Pond, Sleepy Hollow cemetery)
and the Battle Road in Lincoln (Minute Man National Historical Park). Somerville, Quincy, Salem and Plymouth
are OUT. Region: north_america.

- Dates: dates before 1752 are Old Style: use the year the source gives with the year starting 1 January, and
  note double years (1689/90). Check edge events at 1629/1630 (the Winthrop fleet arrives June–September 1630)
  and 1774/1775.
- The OUT rule covers each government seated in the city: the Massachusetts Bay Colony's governors and General
  Court, the Dominion of New England (1686–1689), the royal governors, the Commonwealth of Massachusetts:
  colony-wide or state-wide laws, elections, wars fought elsewhere, treaties. A government's State House,
  fort, wall, harbour work, school, city law or epidemic relief is IN. Boston's selectmen and mayors (from
  1822) and the towns' governments are city government: IN. Harvard's and MIT's acts are IN.
- Main stage (IN as cards): the 1689 revolt against Andros, the Knowles riot (1747), the Stamp Act riots
  (1765), the Boston Massacre (5 March 1770), the Tea Party (16 December 1773), the Port Act closing (1774),
  Paul Revere's ride and the Battles of Lexington and Concord (19 April 1775), the Siege of Boston and Bunker
  Hill (17 June 1775), Washington taking command in Cambridge, Evacuation Day (17 March 1776), the 1837 Broad
  Street riot, the Burns and Sims fugitive slave cases (1851, 1854), the 54th Massachusetts's departure (1863),
  the Great Fire (1872), the Molasses Flood (1919), the police strike (1919), the Sacco and Vanzetti trial
  (Dedham: OUT) and the Boston protests, the Cocoanut Grove fire (1942), the Brink's robbery (1950), the
  busing crisis (1974–1976), the Marathon bombing (2013).
- International congresses and games held in the area are IN as city events (the 2004 Democratic National
  Convention, the Boston Marathon from 1897, the Head of the Charles from 1965, the 1999 Ryder Cup in
  Brookline).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1630` | the Massachusett and the Shawmut peninsula, the Boylston Street fishweir, Champlain's and John Smith's charts, William Blaxton (about 1625), the Wessagusset and Merrymount neighbours are OUT | 25 | ~20 |
| `1630_1774` | the founding (7 September 1630), Boston Latin (1635), Harvard (1636), the Hutchinson trial in Cambridge (1637), the first printing press in Cambridge (1638), Concord (1635) and Lexington (1713), the Old State House (1713), Faneuil Hall (1742), the smallpox inoculation (1721), the fires, the 1765–1774 events | 45 | ~150 |
| `1775_1865` | the 1775 battles, the siege, Evacuation Day, the State House (1798), the Navy Yard (1800), USS Constitution, the 1822 city charter, the Quincy Market (1826), the Bunker Hill Monument, the Transcendentalists at Concord, Walden (1845–1847), the Liberator (1831), the 1846 ether demonstration, the Public Garden, MIT (1861), the 54th | 45 | ~190 |
| `1866_1945` | the Back Bay fill, the annexations (1868–1874), the Great Fire, the Museum of Fine Arts (1876), the Emerald Necklace, the first subway (1897), the Boston Symphony (1881), Fenway Park (1912), the Molasses Flood, the police strike, Curley, the Cocoanut Grove fire | 45 | ~210 |
| `1946_present` | the West End demolition, the Brink's robbery, the Prudential Center (1964), City Hall (1968), the Boston Strangler (1962–1964), the busing crisis, the Big Dig (1991–2007), the Red Sox (2004) and Celtics titles, the 2004 convention, the Marathon bombing, the Seaport, the 2020s Mass and Cass, the Wu mayoralty | 45 | ~225 |

Expected cards are a guide, not a target.

### Quebec City (2026-12-02)

Area: Quebec City as decided (Old Quebec with the Château Frontenac, the Citadel, the fortifications and the
gates, the Place Royale and Notre-Dame-des-Victoires, the Notre-Dame cathedral, the Séminaire and Laval
University's first site, the Ursuline convent, the Hôtel-Dieu, the Parliament Building; the Plains of Abraham
and the Battlefields Park; Saint-Roch and Saint-Sauveur; Sainte-Foy; Sillery; Charlesbourg; Beauport with the
Montmorency Falls; Cap-Rouge; the Jean Lesage airport) plus Wendake, Lévis (Pointe-Lévy, the Lévis forts) and
the Île d'Orléans. Montreal, Trois-Rivières, Tadoussac and Sainte-Anne-de-Beaupré are OUT. Region:
north_america.

- Dates: check edge events at 1608 (Champlain's habitation, 3 July 1608), 1759/1760 (the capitulation is 18
  September 1759; the Battle of Sainte-Foy is 28 April 1760) and 1866/1867.
- The OUT rule covers each government seated in the city: the governors-general and the Sovereign Council of
  New France, the British governors of the Province of Quebec and Lower Canada, the Province of Canada while it
  sits in Quebec (1851–1855, 1859–1865), and the Government and National Assembly of Quebec (from 1867):
  colony-wide or province-wide laws, elections, wars fought elsewhere, treaties. A government's fort, wall,
  church, palace, parliament building, school, hospital, city law or fire relief is IN. The city council and
  mayors (from 1833) and the bishops' works in the city are IN; the bishops' acts for the diocese are OUT.
- Main stage (IN as cards): the Kirke capture (1629) and return (1632), Phips's siege (1690) and Frontenac's
  "mouths of my cannon", the 1759 siege and the Battle of the Plains of Abraham (13 September), the Battle of
  Sainte-Foy (1760), the American assault (31 December 1775), the 1832 cholera, the 1845 Saint-Roch and
  Saint-Jean fires, the 1864 Quebec Conference, the 1889 rock slide, the Quebec Bridge collapses (1907, 1916),
  the 1918 conscription riots (Easter), the 1943 and 1944 Quebec Conferences, the 2001 Summit of the Americas
  and the protests, the 2008 400th anniversary, the 2017 mosque shooting, the 2020 Halloween sword attack.
- International congresses and games held in the area are IN as city events (the 1864 conference, the 1943 and
  1944 conferences, the 1987 Francophonie summit, the 2001 Summit of the Americas, the 2008 Francophonie
  summit, the Winter Carnival from 1955, the Festival d'été from 1968).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1608` | the Iroquoian Stadacona, Cartier's winters (1535–1536, 1541–1542 at Cap-Rouge), Roberval's colony (1542–1543), Donnacona's capture, the Laurentian Iroquoians' disappearance | 25 | ~20 |
| `1608_1759` | the habitation, Louis Hébert's farm, the Kirke capture, the Jesuit college (1635), the Ursulines and the Hôtel-Dieu (1639), the Huron-Wendat at Sillery and Lorette, the Séminaire (1663), Notre-Dame-des-Victoires (1688), Phips's siege, the fortifications, the 1759 siege | 45 | ~120 |
| `1760_1866` | Sainte-Foy, the capitulation, the 1775 assault, the Citadel (1820–1850), Laval University (1852), the 1832 cholera, the 1845 fires, the timber trade and shipyards, the Province of Canada sessions in the city, the 1864 conference, the Lévis forts (1865–1872) | 45 | ~130 |
| `1867_present` | the Parliament Building (1877–1886), Dufferin Terrace (1879), the Château Frontenac (1893), the 1889 rock slide, the Quebec Bridge, the 1908 tercentenary, the 1918 riots, the 1943 and 1944 conferences, the Winter Carnival, the 1985 UNESCO listing, the Nordiques (1972–1995), the 2001 summit, the 2008 400th, the Videotron Centre (2015), the 2017 shooting, the tramway project | 45 | ~210 |

Expected cards are a guide, not a target.

### Florence (2026-12-03)

Area: the comune of Florence as decided (the old city inside the walls: the Duomo with Brunelleschi's dome,
Giotto's campanile and the Baptistery, Piazza della Signoria with the Palazzo Vecchio and the Loggia dei Lanzi,
the Uffizi and the Vasari Corridor, the Bargello, Orsanmichele, the Mercato Vecchio site (Piazza della
Repubblica), Santa Croce, Santa Maria Novella, San Lorenzo with the Medici Chapels and the Laurentian Library,
San Marco, Santissima Annunziata with the Ospedale degli Innocenti, the Palazzo Medici Riccardi, the Palazzo
Strozzi, the Badia Fiorentina, the Ghetto site; the Oltrarno with the Palazzo Pitti, the Boboli Gardens, Santo
Spirito and the Carmine with the Brancacci Chapel; the Ponte Vecchio, Ponte Santa Trinita and Ponte alle
Grazie; San Miniato al Monte, the Piazzale Michelangelo, the Fortezza da Basso and the Forte di Belvedere;
Arcetri with Galileo's villa and the observatory; the Cascine park; the viali on the line of the old walls;
Rifredi, Novoli, Campo di Marte with the Stadio Franchi, Careggi with the hospital, Peretola with the airport;
the Arno and the Mugnone) plus Fiesole (the Etruscan walls, the Roman theatre and baths, the cathedral, the
Badia Fiesolana, San Domenico, the Villa Medici, the European University Institute) and the Medici villas at
Careggi, Castello, La Petraia and Poggio a Caiano. Prato, Pisa, Sesto Fiorentino (the Doccia porcelain
works), Pratolino, the Mugello villas (Cafaggiolo, Trebbio), Vinci, Empoli, Montaperti and Campaldino are
OUT. Region: western_europe.

- Dates: the Florentine year began on 25 March (stile fiorentino, ab incarnatione) to 1750: a date from
  1 January to 24 March in Florentine style is the next CE year (Savonarola's and the Pazzi dates are safe;
  check every January–March date). Tuscany moved from the Julian to the Gregorian calendar in October 1582.
  The founding of Florentia is disputed (59 BCE under Caesar by tradition; about 30–15 BCE by archaeology):
  write the source's year and mark it `disputed`. The Mars statue and the Fiesole founding by Atlas are
  legendary: OUT. The Buondelmonte murder (1216) is the chronicle date: `disputed`. Check edge events at
  1115 (Matilda dies 24 July 1115; the commune appears), 1433/1434 (Cosimo exiled September 1433, returns
  October 1434), 1569 (Pius V's bull of 27 August 1569 makes Cosimo grand duke; the Rome coronation of 1570
  is OUT), 1864/1865 (the September Convention of 1864, the capital moves in 1865) and 1944 (the bridges
  blown 3–4 August, the city liberated 11 August–1 September 1944: both in `1865_1944`).
- Florence to 1532 is a city-state: the commune's consuls, podestà and Capitano del Popolo, the Signoria and
  the priors, the guilds (the Arti), the Ordinances of Justice (1293), the balìe, the Medici's informal rule,
  Savonarola's Great Council and the city's own executions are IN. Wars and treaties abroad are OUT
  (Montaperti, Campaldino, the conquest of Pisa (1406), the war with Milan, Anghiari), except sieges and
  battles in the area and acts whose subject is the city.
- The OUT rule covers each government seated in the city after that: the Medici dukes (from 1532) and grand
  dukes of Tuscany (1569–1737), the Habsburg-Lorraine grand dukes (1737–1859, with the French Kingdom of
  Etruria 1801–1807 and Elisa Baciocchi 1809–1814), the Tuscan provisional government (1859–1860), the
  Kingdom of Italy while Florence is the capital (1865–1871) and the Tuscany region (from 1970): accessions,
  births, marriages and funerals of the house (the 1600 Medici wedding is OUT, the Euridice premiere at its
  feast is IN), acts for the whole state (Pietro Leopoldo's abolition of the death penalty (1786) is OUT),
  wars, treaties, parliament and cabinets of Italy. A ruler's palace, villa, fort, church, gallery, academy,
  hospital, city law or flood relief is IN (the Uffizi, the Forte di Belvedere, Anna Maria Luisa's Family
  Pact (1737) keeping the collections in the city, the 1865 Poggi plan). The archbishops' (from 1419) acts for
  the diocese are OUT, their works in the city IN. The Holy See's acts are OUT.
- Main stage (IN as cards): Radagaisus defeated at Fiesole (406), the Gothic War sieges (541–552), the
  destruction of Fiesole (1125), the Buondelmonte murder (1216, disputed), the Guelf and Ghibelline expulsions
  (1248, 1260, 1267), the White and Black Guelf fighting and Charles of Valois's entry (1301), Dante's exile
  (1302: unsure, list), the 1304 fire, the 1333 flood, the expulsion of the Duke of Athens (26 July 1343), the
  Bardi and Peruzzi failures (1343–1346), the 1348 plague, the Ciompi revolt (1378), the Pazzi conspiracy in the
  Duomo (26 April 1478), Charles VIII's entry and the Medici expulsion (1494), the bonfire of the vanities
  (1497), Savonarola's execution (23 May 1498), the Medici returns (1512, 1530) and the 1527 rising, the siege
  of Florence (1529–1530), Alessandro's murder (1537), the 1557 flood, the 1630–1633 plague, the French entry
  (1799), the peaceful revolution of 27 April 1859, the 1921 fascist violence and Spartaco Lavagnini's murder,
  Hitler's visit (9 May 1938: unsure, list), the deportations of the Jews (1943–1944), Giovanni Gentile's
  killing (15 April 1944), the bridges blown (August 1944), the 1966 flood (4 November), the Monster of
  Florence murders (1968–1985), the Via dei Georgofili bombing (27 May 1993).
- International congresses and exhibitions held in the area are IN as city events (the 1055 synod of Victor
  II, the Council of Florence (1439), the 1861 Italian Exhibition, La Pira's Mediterranean Colloquia (from
  1958), the 1996 European Council, the 2002 European Social Forum; the Pitti fashion shows from 1951 and the
  Maggio Musicale from 1933 are city events).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1115` | the Etruscan Faesulae and its walls, the Roman Fiesole theatre and baths, the founding of Florentia (disputed), the Roman grid, theatre, amphitheatre (Via Torta) and baths, St Minias (about 250), San Lorenzo consecrated by Ambrose (393), Radagaisus (406), the Gothic War, the Lombard and Carolingian city, the bishops, the Badia Fiorentina (978), San Miniato al Monte (1013/1018), the Baptistery consecrated (1059), the 1055 synod, Matilda and the 1078 walls | 30 | ~50 |
| `1115_1433` | the commune and the consuls (1138), Fiesole destroyed (1125), the podestà, the guilds, the Primo Popolo (1250), the florin (1252), the Bargello (1255), the Ordinances of Justice, Santa Croce (1294), Santa Maria Novella, the Duomo begun (1296), the Palazzo Vecchio (1299), Arnolfo's walls (1284–1333), the 1333 flood and the new Ponte Vecchio (1345), Giotto's campanile (1334), the Studio Fiorentino (1321/1349), the Black Death and the Decameron, the Ciompi, Orsanmichele, the Baptistery doors competition (1401), the dome begun (1420), the Innocenti (1419) | 45 | ~130 |
| `1434_1569` | Cosimo's return, the dome consecrated (25 March 1436), the Council of Florence (1439), the Palazzo Medici (1444), the San Marco library, the Platonic Academy at Careggi, the Pitti and Strozzi palaces, the Pazzi conspiracy, Lorenzo's city, Savonarola, Michelangelo's David (1504), the Laurentian Library and the New Sacristy, the siege (1529–1530), the Fortezza da Basso (1534), Alessandro's murder, Cosimo I, Cellini's Perseus (1554), the 1557 flood, the Uffizi (1560), the Vasari Corridor (1565), the Ponte Santa Trinita (1567–1571), the Accademia del Disegno (1563) | 45 | ~140 |
| `1570_1864` | the Studiolo, the Accademia della Crusca (1582), the Forte di Belvedere (1590), the first operas (Dafne 1598, Euridice 1600), the Chapel of the Princes (1604), Galileo at Arcetri (1631–1642), the 1630–1633 plague, the Pergola theatre (1656), the Accademia del Cimento (1657), the Family Pact (1737), the Uffizi opened to the public (1769), La Specola (1775), the French in the city, the Gabinetto Vieusseux (1819), the English Cemetery (1827), the Leopolda railway (1848), 1848–1849, 27 April 1859 | 45 | ~120 |
| `1865_1944` | the capital years, Poggi's viali and the Piazzale Michelangelo (1869–1875), the Mercato Centrale (1874), the David to the Accademia (1873), the Great Synagogue (1882), the Duomo façade (1887), the Risanamento and Piazza della Repubblica (1885–1895), the futurists and La Voce (1908), the University of Florence (1924), the 1921 violence, Fiorentina (1926), the Stadio Berta (1931), Santa Maria Novella station (1935), the Maggio Musicale (1933), the occupation, Villa Triste, the deportations, the bridges and the liberation | 45 | ~160 |
| `1945_present` | the rebuilt Ponte Santa Trinita (1958), the Pitti fashion shows (1951), La Pira, the Autostrada del Sole at Florence (1960), the 1966 flood and the mud angels, the Monster of Florence, the European University Institute in Fiesole (1976), the 1982 UNESCO listing, the Georgofili bombing, the 2002 Forum, the tramway (2010), the Opera di Firenze (2011), the Uffizi enlargements, the new Franchi and Peretola projects | 45 | ~160 |

Expected cards are a guide, not a target. The world grid holds many Renaissance arts, science and banking events
in the western_europe cells (the dome, the David, the Medici bank, Galileo), so the `1115_1433` and
`1434_1569` yields may be lower than the expected counts.

### Amsterdam (2026-12-03)

Area: the municipality of Amsterdam as decided (the medieval centre with the Dam, the Royal Palace (the 1665
city hall), the Nieuwe Kerk, the Oude Kerk and the Wallen, the Nieuwmarkt with the Waag, the Schreierstoren,
the Montelbaanstoren and the Munttoren; the canal ring (Singel, Herengracht, Keizersgracht, Prinsengracht)
with the Westerkerk and the Anne Frank House; the Jordaan; the Jodenbuurt with the Portuguese Synagogue, the
Rembrandt House and the Waterlooplein; the Plantage with Artis, the Hortus and the Hollandsche Schouwburg;
the Eastern Islands with Oostenburg and the 's Lands Zeemagazijn; the Museumplein with the Rijksmuseum, the
Van Gogh Museum, the Stedelijk and the Concertgebouw; the Vondelpark; Centraal Station, the Beurs van Berlage
and the Scheepvaarthuis; the Amstel and the IJ; De Pijp, Oud-Zuid and Plan Zuid, Oost, Watergraafsmeer,
Nieuw-West (Slotermeer, Osdorp, Slotervaart, Sloten), Noord with NDSM, Zuidoost with the Bijlmermeer and the
Johan Cruijff ArenA, IJburg, the Zuidas, the Westpoort harbour, the Amsterdamse Bos, and Weesp (merged 2022))
plus Zaanstad (Zaandam with the Czar Peter House, the Zaanse Schans windmills, Wormerveer, Krommenie) and
Schiphol airport. Haarlem, IJmuiden and Velsen, Amstelveen, Diemen, Muiden, Naarden, Ouderkerk aan de Amstel,
Edam and Marken are OUT. Region: western_europe.

- Dates: Holland moved from the Julian to the Gregorian calendar in December 1582 (14 December followed by 25
  December); English sources may give Old Style dates for 17th-century events: convert per policy.md. The dam
  in the Amstel (about 1270) and the Miracle of Amsterdam (1345) are traditional dates: mark them `disputed`.
  The first record of the city is the toll privilege of Floris V (27 October 1275). Check edge events at
  1275, 1577/1578 (the Satisfactie of 8 February 1578; the Alteration of 26 May 1578), 1795 (the French and
  the Patriots enter 18–19 January 1795) and 1944/1945 (the Hunger Winter; the liberation of 5–8 May 1945 and
  the Dam shooting of 7 May 1945 are in `1945_present`).
- Amsterdam's burgomasters, vroedschap and schepenen, and the city council and mayors from 1824/1851, are city
  government: IN, also the city's acts in the States of Holland when the city is the subject. The government of
  the Republic and of the Netherlands sits in The Hague: its acts are OUT unless Amsterdam is the subject.
- The OUT rule covers each court seated in the area: Louis Napoleon's Kingdom of Holland while the court sits in
  Amsterdam (1808–1810) and the French Empire's governor-general (1810–1813): acts for the whole kingdom OUT;
  the city hall turned into a palace is IN. Amsterdam is the capital by the constitution (1814, 1983): the
  royal inaugurations in the Nieuwe Kerk (1814 onward) and the royal weddings (1966, 2002) are OUT; the riots
  at them are IN. The VOC (1602) and WIC (1621) chambers and the Admiralty of Amsterdam: their buildings,
  yards, warehouses, ships built and the companies' founding and failure are IN; voyages, wars and colonies
  abroad are OUT. The bishops of Utrecht and the Counts of Holland are not seated in the area: OUT unless
  the city is the subject (the toll privilege, the city rights, Maximilian's crown (1489)).
- Main stage (IN as cards): the 1421 and 1452 fires, the Anabaptist rising and the naked runners (1535), the
  iconoclasm (1566), the Alteration (1578), the plagues (1617, 1624, 1636, 1655, 1664), William II's attack
  on the city (1650), the 1672 disaster-year riots (unsure: list), the Undertakers' riot (1696), the
  Pachtersoproer (1748), the Prussian siege and surrender (1787), the 1795 revolution in the city, the
  November 1813 rising, the Eel riot (1886), the 1903 railway strike, the Potato riots (1917), the Jordaan
  riot (1934), the February Strike (25 February 1941), the round-ups and deportations, Anne Frank's arrest
  (4 August 1944), the Hunger Winter, the Dam shooting (7 May 1945), Provo (1965–1967), the 1966 wedding
  riots, the Nieuwmarkt riots (1975), the 1980 coronation riots, the Bijlmer air crash (4 October 1992), Theo
  van Gogh's murder (2 November 2004), the Maccabi riots (November 2024).
- International congresses and games held in the area are IN as city events (the 1883 International Colonial
  Exhibition, the 1904 Socialist International congress, the 1928 Summer Olympics, the 1932 World Congress
  against War, the founding assembly of the World Council of Churches (1948), the 1997 European Council (the
  Treaty of Amsterdam's terms are OUT; its signing in the city (2 October 1997) is unsure: list)).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1275` | the Neolithic and Bronze Age finds in the IJ and the North-South line digs, the Roman-age finds, the peat reclamation of the Amstelland, Sloten and the oldest dikes, the lords of Amstel, the Zuiderzee and IJ floods, the first houses on the Amstel dikes, the dam (about 1270), the Zaan villages | 25 | ~20 |
| `1275_1577` | the toll privilege, the city rights (about 1300/1306), the Oude Kerk (1306), the Miracle and the Heilige Stede, the Nieuwe Kerk (1408), the 1421 and 1452 fires, the walls and towers (1480s), the Waag (Sint Antoniespoort, 1488), the Baltic grain trade, Maximilian's crown (1489), the Begijnhof, the 1535 rising, the 1566 iconoclasm, the city's loyalty to Spain | 35 | ~80 |
| `1578_1794` | the Alteration, the Wisselbank (1609), Hendrick de Keyser's Exchange (1611), the Zuiderkerk (1611) and Westerkerk (1631), the VOC's East India House, the canal ring (1613, 1658), the Athenaeum Illustre (1632), the Hortus (1638), the Night Watch (1642), the city hall (1648–1665), the 's Lands Zeemagazijn (1656), Spinoza's ban (1656), the Portuguese Synagogue (1675), the plagues, the 1650 attack, Peter the Great at Zaandam and Oostenburg (1697), the 1696 and 1748 riots, the 1763 crash, the 1787 siege | 45 | ~140 |
| `1795_1944` | the Batavian revolution, the city hall as palace (1808), the 1813 rising, the North Holland Canal (1824), Artis (1838), the first railway to Haarlem (1839), the Paleis voor Volksvlijt (1864), the North Sea Canal (1876), the University (1877) and the Vrije Universiteit (1880), the Rijksmuseum (1885), the Concertgebouw (1888), Centraal Station (1889), the Stedelijk (1895), the Beurs van Berlage (1903), the Amsterdam School and Plan Zuid, Schiphol (1916), the 1921 annexations, the 1928 Olympics, the Amsterdamse Bos, the occupation, the February Strike, the deportations, the Hunger Winter | 45 | ~210 |
| `1945_present` | the liberation and the Dam shooting, the National Monument (1956), the Western Garden Cities, the IJ tunnel (1968), Provo, the Bijlmermeer, the metro and the Nieuwmarkt riots, the 1980 riots, the Stopera (1986), the Bijlmer crash, the ArenA (1996), the 1997 summit, IJburg, the Van Gogh murder, the Wallen plan, the North-South line (2018), the Weesp merger (2022), the 750th year (2025), the 2024 riots | 45 | ~200 |

Expected cards are a guide, not a target. The world grid holds the VOC, the Wisselbank, the Exchange, Rembrandt,
Spinoza and Anne Frank in the western_europe cells, so the `1578_1794` and `1795_1944` yields may be lower.

### Prague (2026-12-03)

Area: the capital city of Prague as decided (Hradčany with Prague Castle, St Vitus Cathedral, St George's
Basilica, the Golden Lane, the Royal Garden and the Belvedere, Loreto and Strahov; Malá Strana with St Nicholas,
the Wallenstein Palace and Kampa; Charles Bridge and the Vltava with its islands; the Old Town with the Old Town
Square, the Old Town Hall and its astronomical clock, the Týn church, the Clementinum, the Carolinum, the
Bethlehem Chapel, the Estates Theatre and the Powder Tower; Josefov with the Old-New Synagogue and the Old
Jewish Cemetery; the New Town with Wenceslas Square, the National Museum, Charles Square, the New Town Hall,
Emmaus, the National Theatre and the Dancing House; Vyšehrad with its cemetery; Žižkov with Vítkov hill and the
TV tower; Vinohrady, Smíchov, Karlín, Holešovice with the Výstaviště grounds, Letná, Libeň, Nusle; Bílá Hora
with the Star summer palace; Břevnov monastery; Troja palace; Petřín; Šárka; Zbraslav with the abbey;
Ruzyně with the Václav Havel airport). Levý Hradec (Roztoky), Únětice, the Závist oppidum, Karlštejn,
Konopiště, Kutná Hora, Lidice, Terezín and Mělník are OUT. Region: eastern_europe.

- Dates: Bohemia moved from the Julian to the Gregorian calendar in January 1584 (6 January followed by 17
  January). The Libuše prophecy and the Přemysl the Ploughman founding are legendary: OUT. Bořivoj's baptism
  (about 883), the founding of the castle (about 880s), Wenceslas's murder (929 or 935, at Stará Boleslav: OUT
  place) and the bishopric (973 or 976) are disputed: write the source's year and mark it `disputed`. Check
  edge events at 1306 (Wenceslas III is murdered in Olomouc, 4 August 1306: OUT place), 1436 (Sigismund
  enters Prague 23 August 1436, edge), 1619/1620 (Frederick's coronation, November 1619, is OUT; White
  Mountain is 8 November 1620), 1847/1848 (the Slavic Congress and the Whitsun uprising, June 1848), 1938/1939
  (Munich, September 1938; the occupation, 15 March 1939) and 1989 (17 November).
- The OUT rule covers each government seated in the city: the Přemyslid dukes and kings, the Luxembourg kings
  and emperors (Charles IV's imperial acts, the Golden Bull), the Jagiellonian and Habsburg kings of Bohemia,
  Rudolf II's imperial court (1583–1612), the Bohemian estates and diet, the Czechoslovak state (1918–1992),
  the Protectorate of Bohemia and Moravia (1939–1945: Reich and Protectorate acts OUT, acts about the city
  IN), the Czechoslovak Communist state and the Czech Republic (from 1993): accessions, coronations, royal and
  imperial births, marriages and funerals, acts for the realm or the country, national elections, cabinets,
  treaties signed in the city, national court cases (the Slánský and Horáková trials are OUT). A ruler's
  palace, wall, bridge, church, university, city charter or fire relief is IN (Charles IV's New Town (1348),
  university (1348) and bridge (1357); Rudolf II's Kunstkammer and the astronomers at his court). The
  archbishops (from 1344): acts for the diocese OUT, cathedral and city works IN.
- The Old Town, Malá Strana, Hradčany and New Town councils, the 1784 union of the four towns, Greater Prague
  (1922) and the city's mayors are city government: IN.
- Main stage (IN as cards): the 1096 and 1389 pogroms, John of Nepomuk thrown from the bridge (1393), Hus's
  preaching at the Bethlehem Chapel (1402–1412) and the 1412 indulgence riots, the first defenestration (30
  July 1419), the battles of Vítkov (14 July 1420) and Vyšehrad (1 November 1420), Jan Želivský's execution
  (1422), the 1483 rising, the 1541 castle and Malá Strana fire, the Passau invasion (1611), the second
  defenestration (23 May 1618), the Old Town Square executions (21 June 1621), the Swedish attack (1648), the
  1680 and 1713 plagues, the 1689 fire, the 1741 and 1744 occupations, the expulsion of the Jews (1745–1748),
  the Battle of Prague (6 May 1757) and the siege, the Whitsun uprising (1848), the 1890 flood and the Charles
  Bridge collapse, the December 1897 riots, the 28 October 1918 proclamation on Wenceslas Square (unsure:
  list), 17 November 1939 and the students' arrest, Heydrich's assassination (27 May 1942) and the church siege
  (18 June 1942), the air raid (14 February 1945), the Prague uprising (5–9 May 1945), the February 1948 rally
  on the Old Town Square (unsure: list), the Soviet invasion in the streets (21 August 1968), Jan Palach (16
  January 1969), the 1969 hockey riots, Palach Week (January 1989), the East German refugees at the West
  German embassy (1989), 17 November 1989 and the Letná rally, the 2002 flood, the 2019 Letná rally, the
  Charles University shooting (21 December 2023).
- International congresses and games held in the area are IN as city events (the 1848 Slavic Congress, the
  1891 Jubilee Exhibition, the 1908 Jubilee Exhibition, the 2000 IMF and World Bank meeting and its protests,
  the 2002 NATO summit, the 2009 EU–US summit and Obama's speech (unsure: list), the 2010 New START signing
  (treaty: unsure, list), the ice hockey world championships (1933, 1947, 1972, 1985, 2004, 2015, 2024)).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1306` | the Palaeolithic and Neolithic finds in Šárka and Bohnice, the Bronze Age and Celtic finds (Závist OUT), the Slavic settlement, the castle and Bořivoj's church of the Virgin (disputed), St George's (920), the St Vitus rotunda, Ibrahim ibn Yaqub's market (965), the bishopric, Břevnov (993), Vyšehrad under Vratislav II (1070s), Strahov (1140s), the Judith Bridge (about 1170s), the Old Town rights and walls (1230s), St Agnes's convent (1231), Malá Strana (1257), the Old-New Synagogue (about 1270), Zbraslav abbey (1292) | 30 | ~55 |
| `1306_1436` | John of Luxembourg, the Old Town Hall (1338), the archbishopric (1344), the Gothic St Vitus (Matthias of Arras, Peter Parler), the university and the New Town (1348), Emmaus (1347), Charles Bridge (1357), the Hunger Wall (1360–1362), the 1389 pogrom, Nepomuk, the Bethlehem Chapel and Hus, the 1409 exodus of the German masters, the astronomical clock (1410), the 1419 defenestration, Vítkov and Vyšehrad, Želivský, the Hussite city, Sigismund's entry (1436) | 45 | ~120 |
| `1437_1619` | George of Poděbrady's city works, the Týn gables, the Powder Tower (1475), the 1483 rising, the Vladislav Hall (1493–1502), the 1541 fire, the Belvedere (1538–1563), the Jesuits and the Clementinum (1556), Rudolf II's Prague, Tycho Brahe and Kepler (1599–1612), Rabbi Loew (died 1609) and Mordecai Maisel's town, the Passau invasion, the 1618 defenestration | 45 | ~110 |
| `1620_1847` | White Mountain, the 1621 executions, the Wallenstein Palace (1623–1630), Loreto (1626), the Swedish attack, the baroque walls, St Nicholas in Malá Strana (1704–1755), the plagues and the 1689 fire, the 1741 and 1744 occupations, the 1745 expulsion, the Battle of Prague, the four towns united (1784), the Estates Theatre (1783) and Don Giovanni (29 October 1787), the Conservatory (1811), the National Museum (1818), the chain bridge (1841), the Vienna railway (1845) | 45 | ~150 |
| `1848_1938` | 1848, the Smíchov and Karlín factories, the Sokol (1862), the Provisional Theatre (1862), the National Theatre (1868, 1881 fire, 1883), the Rudolfinum (1885), the National Museum building (1891), the 1891 exhibition and the Petřín tower, the electric tram (1891), the 1890 flood, the Josefov clearance (1893–1913), the 1897 riots, the Municipal House (1912), Kafka's Prague, 28 October 1918, Greater Prague (1922), Strahov stadium (1926), the Trade Fair Palace (1928), the Villa Müller (1930), the Barrandov studios (1931) | 45 | ~210 |
| `1939_1989` | the occupation, 17 November 1939, Heydrich and the church siege, the transports to Terezín, the 1945 air raid and uprising, the Soviet entry, the Prague Spring festival (1946), February 1948, the Stalin monument (1955–1962), Laterna Magika (1958), the 1968 invasion, Palach, the 1969 riots, the Nusle bridge (1973), the metro (1974), the Žižkov tower (1985–1992), Palach Week, the embassy refugees, the Velvet Revolution | 45 | ~200 |
| `1990_present` | the 1992 UNESCO listing, the Dancing House (1996), the 2000 IMF protests, the 2002 flood, the 2002 NATO summit, the O2 Arena (2004), the 2009 and 2010 summits (unsure), the Troja bridge (2014), the Blanka tunnel (2015), the 2015 and 2024 hockey championships, the 2019 Letná rally, the Libeň bridge, metro line D (from 2022), the 2023 shooting | 45 | ~170 |

Expected cards are a guide, not a target. The world grid holds Hus, the two defenestrations, White Mountain, the
Prague Spring and the Velvet Revolution in the eastern_europe cells (Step 0 also greps the western_europe cells
for Charles IV and Rudolf II), so yields may be lower than the expected counts.

### Lisbon (2026-12-03)

Area: Lisbon municipality as decided (the Baixa Pombalina with the Praça do Comércio (Terreiro do Paço, the site
of the Ribeira palace), the Rua Augusta arch, the Rossio and the Praça da Figueira; the Chiado and the Bairro
Alto with the Carmo convent and São Roque; the Alfama and the Mouraria with São Jorge Castle, the Sé, São
Vicente de Fora and the National Pantheon (Santa Engrácia); Graça; the Avenida da Liberdade, the Marquês de
Pombal square and the Parque Eduardo VII; Estrela with the basilica and São Bento Palace; Lapa, Alcântara and
the Necessidades palace; the Águas Livres aqueduct over the Alcântara valley; Belém with the Jerónimos
Monastery, the Belém Tower, the Padrão dos Descobrimentos and the Belém palace; Ajuda with the palace and the
botanical garden; Campo de Ourique, Campo Grande, Alvalade, Areeiro, Benfica with the Estádio da Luz, Lumiar
with the Estádio José Alvalade, Monsanto park, Parque das Nações (the Expo 98 site), the Humberto Delgado
airport (Portela); the Tagus estuary, the 25 de Abril bridge and the Vasco da Gama bridge) plus Almada
(Cristo Rei, Cacilhas, the Lisnave yards) and Sintra municipality (the Sintra National Palace, the Pena Palace,
the Moorish Castle, the Quinta da Regaleira, Monserrate, the Queluz palace, Cabo da Roca). Cascais and Estoril,
Oeiras (the São Julião da Barra fort, Caxias prison), Amadora, Loures, Mafra, Seixal, Setúbal and Peniche are
OUT. Region: western_europe.

- Dates: Portuguese documents to 1422 use the Spanish Era (Era of Caesar): subtract 38 years. Portugal moved
  from the Julian to the Gregorian calendar in October 1582. Convert Hijri dates of al-Ushbuna per policy.md.
  The Ulysses founding is legendary: OUT. The Phoenician date (about 8th century BCE from the Sé and Rua dos
  Correeiros finds; older claims are disputed), Decimus Junius Brutus's fortification (138 BCE), the arrival
  of St Vincent's relics (1173) and the capital's move (1255/1256) are traditional or disputed: mark them
  `disputed`. Check edge events at 1147 (the siege, 1 July–25 October 1147), 1414/1415 (the Ceuta fleet
  leaves Lisbon in July 1415: card in `1415_1579`), 1579/1580 (the Battle of Alcântara, 25 August 1580),
  1754/1755 (the Ópera do Tejo opens March 1755: `1580_1754` ends 1754), 1909/1910 (the regicide of 1
  February 1908; the revolution of 3–5 October 1910) and 1973/1974 (25 April 1974).
- The OUT rule covers each government seated in the area: the kings of Portugal (Lisbon the court's main seat
  from the 13th century), Philip II's court in Lisbon (1581–1583) and the Habsburg viceroys and governors
  (1580–1640), the Braganza kings, the regency while the court is in Rio (1808–1821), the Cortes, the
  constitutional monarchy, the First Republic, the Estado Novo and the Third Republic: accessions,
  acclamations, royal births, marriages and funerals, acts for the realm, Cortes and parliament, national
  elections, treaties signed in the city, colonial voyages and wars abroad, national court cases. A ruler's
  palace, fort, church, aqueduct, hospital, school, city law or earthquake rebuilding is IN (Pombal's Baixa,
  the Pena Palace, the 1940 Exhibition). The patriarchs (from 1716): acts for the diocese OUT, works in the
  city IN. The Inquisition's tribunal acts are OUT; its public autos-da-fé in the Rossio and the Terreiro do
  Paço are IN (main stage). The Câmara Municipal and the city's mayors are city government: IN.
- Main stage (IN as cards): the 1147 siege, the Castilian sack (1373), Count Andeiro's murder (6 December 1383)
  and the Castilian siege (1384), the 1348 plague, the forced conversions at the Estaus (1497: unsure, list),
  the Lisbon massacre (19–21 April 1506), the 1531 earthquake, the 1569 plague, the Battle of Alcântara (1580),
  the Drake–Norris attack (1589), the 1 December 1640 coup at the Ribeira palace, the autos-da-fé, the 1755
  earthquake, fire and tsunami, the Távora executions at Belém (13 January 1759), the court's departure and
  Junot's entry (November 1807: unsure, list), the 1817 Campo de Santana hangings, the Abrilada (1824), the
  liberal entry (24 July 1833) and the 1833 cholera, the Septembrist revolution (1836), the 1857 yellow fever,
  the regicide (1 February 1908), the 1910 revolution, the 14 May 1915 revolt, Sidónio Pais's coup (December
  1917) and his murder at Rossio station (14 December 1918), the Bloody Night (19 October 1921), the attempt
  on Salazar (4 July 1937), the November 1967 floods, the Carnation Revolution at the Largo do Carmo (25 April
  1974), the 28 September 1974, 11 March 1975 and 25 November 1975 events (unsure: list), the Turkish embassy
  attack (1983), the Chiado fire (25 August 1988), the 12 March 2011 protest, the Glória funicular crash (3
  September 2025).
- International congresses, exhibitions and games held in the area are IN as city events (the 1940 Portuguese
  World Exhibition, Lisbon '94 European Capital of Culture, Expo 98, the 2000 Lisbon European Council, Euro
  2004 and its final, the 2007 Treaty of Lisbon signing at the Jerónimos (treaty: unsure, list), the 2010 NATO
  summit, the 2014 Champions League final, the Web Summit (from 2016), the 2018 Eurovision, World Youth Day
  2023).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1147` | the Neolithic and Chalcolithic finds (the Sintra hills, Olelas, the Tagus shell middens at Muge are OUT), the Phoenician trading post, Brutus's fortification (disputed), Felicitas Julia Olisipo, the Roman theatre (the 57 CE inscription), the Rua da Prata cryptoporticus, the garum works, the Suebi and Visigoths, the 714 conquest, the Asturian raid (798), the Viking raid (844), the Moorish Castle at Sintra, the 1093 capture by Alfonso VI and the 1111 Almoravid recapture | 30 | ~40 |
| `1147_1414` | the siege and the crusaders, the Sé, São Vicente de Fora, St Vincent's relics, the capital, the Estudo Geral (1290, to Coimbra 1308), the Rua Nova dos Mercadores, the 1321, 1344 and 1356 earthquakes, the Black Death, the Fernandine walls (1373–1375) and the Castilian sack, the 1383–1385 crisis and siege, the Carmo convent (1389), the judiarias and the Mouraria, the Sintra palace works under John I | 35 | ~70 |
| `1415_1579` | the Ceuta fleet, the Casa da Índia and the Ribeira palace, the Todos os Santos hospital (1492), the Misericórdia (1498), the Jerónimos (1501), the Belém Tower (1514–1519), the rhinoceros (1515), the 1497 conversions and the 1506 massacre, the 1531 earthquake, the Inquisition's first auto-da-fé (1540), the Pena monastery at Sintra (1511), the 1569 plague, Sebastian's fleet sails (1578) | 45 | ~110 |
| `1580_1754` | Alcântara, the Spanish governors, the Armada sails (1588, world grid), the 1589 attack, the new São Vicente de Fora, the 1640 coup, Santa Engrácia begun (1682), the patriarchate (1716), the Águas Livres aqueduct (1731–1748), the Necessidades palace, the Queluz palace (1747), the Brazilian gold and the Ribeira palace's last works, the Ópera do Tejo, the autos-da-fé | 45 | ~110 |
| `1755_1909` | the earthquake (world grid), Pombal's Baixa and the Praça do Comércio, the Távora executions, the Estrela basilica (1779–1790), the São Carlos theatre (1793), the Ajuda palace (1796), the French occupation, the 1833 entry and cholera, the Pena Palace (1838–1854), Monserrate (1858), the first railway (1856), the Rua Augusta arch (1873), the Avenida da Liberdade (1879–1886), the City Hall building (1880), the Glória funicular (1885), the Coliseu (1890), the electric trams (1901), the Santa Justa lift (1902), Benfica (1904) and Sporting (1906), the regicide | 45 | ~170 |
| `1910_1973` | the revolution, the 1915–1921 coups and killings, the 1937 attempt, the 1940 Exhibition and the Praça do Império, the wartime refugees and the Pan Am clippers, the Portela airport (1942), the Alvalade plan, the metro (1959), Cristo Rei (1959), the 1966 Salazar bridge, the 1967 floods, the Gulbenkian (1969) | 45 | ~160 |
| `1974_present` | the Carnation Revolution, the 1974–1975 events, the retornados, the 1983 attack, the Chiado fire and Siza's rebuilding, Lisbon '94, the Vasco da Gama bridge and Expo 98, the Euro 2004, the 2007 treaty (unsure), the 2010 summit, the 2011 protests, the MAAT (2016), the Web Summit, the tourism and housing boom, the 2023 World Youth Day, the Glória crash | 45 | ~180 |

Expected cards are a guide, not a target. The world grid holds the 1755 earthquake, the voyages of discovery, the
1640 restoration and the Carnation Revolution, so many famous events become world_refs; do not pad.

### Kyiv (2026-12-03)

Area: the city of Kyiv as decided (the Upper Town with St Sophia's Cathedral, the Golden Gate, St Michael's
Golden-Domed Monastery, the Tithe Church site, Volodymyrska Hill, St Andrew's Church and the Andriivskyi
Descent; Podil with Kontraktova Square, the Kyiv-Mohyla Academy and the Pyrohoshcha church; Pechersk with the
Kyiv Pechersk Lavra, the Saviour at Berestove, the Kyiv Fortress and the Arsenal, the Mariinskyi Palace, the
Motherland Monument and the war museum; Khreshchatyk and the Maidan Nezalezhnosti; Babyn Yar with Syrets;
Bykivnia; the Vydubychi, Kyrylivska and Kytaiv monasteries; Lukianivka; Holosiiv and the Pyrohiv open-air
museum; Obolon, Troieshchyna, Darnytsia and the left bank; the Dnipro with Trukhaniv island and Hydropark,
the Paton and Podilskyi bridges; Zhuliany airport) plus Vyshhorod (the old princely fortress, the cult of
Borys and Hlib, the Kyiv hydroelectric dam) and Bucha, Irpin and Hostomel (the Antonov airport; the 2022
battle of Kyiv). Chernihiv, Pereiaslav, Bila Tserkva, Trypillia, Boryspil airport, Brovary and Chernobyl are
OUT. Region: eastern_europe.

- Dates: Kyiv used the Julian calendar to 1918 (the Ukrainian People's Republic moved on 16 February/1 March
  1918): give New Style dates and convert per policy.md. The Primary Chronicle gives anno mundi years with a
  March or September year start: convert per policy.md. The founding by Kyi, Shchek and Khoryv is legendary:
  OUT; the 482 founding date (set in 1982 for the 1500th year) is `disputed`. Askold and Dir (860s), Oleg's
  capture (882), Olga's baptism (955 or 957) and the founding of St Sophia (1011 or 1037) are chronicle or
  disputed dates: mark them `disputed`. Check edge events at 882, 1239/1240 (the Mongol siege ends 6 December
  1240 by tradition; some sources give 19 November), 1666/1667 (the Truce of Andrusovo, January 1667, is OUT;
  Kyiv's cession by the Eternal Peace (1686) is OUT unless the city is the subject), 1916/1917 (the Central Rada,
  March 1917), 1940/1941 (the German entry, 19 September 1941) and 1990/1991 (the Revolution on Granite,
  October 1990, is in `1941_1990`; independence, 24 August 1991).
- The OUT rule covers each government seated in the city: the grand princes of Kyiv (campaigns abroad, the Rus'
  Justice, treaties, accessions and princely funerals), the metropolitans of Kyiv (church acts for Rus'), the
  Lithuanian and Polish voivodes of Kyiv (acts for the voivodeship), the Russian governors and the Kyiv
  governorate and general-governorate, the Central Rada, the Hetmanate and the Directorate (1917–1920), the
  Ukrainian SSR while Kyiv is the capital (from 1934) and Ukraine from 1991 (the Verkhovna Rada, presidents,
  cabinets, national elections and court cases). A ruler's church, palace, wall, gate, school or city law is IN
  (Volodymyr's Tithe Church, Yaroslav's city and Golden Gate, Mohyla's college). The Magdeburg rights (1494/1499),
  the voit and the magistrate, the city duma (from 1785/1870) and the city council and mayors are city
  government: IN.
- Main stage (IN as cards): the Pecheneg siege (968), the baptism in the Dnipro (988, world grid), the Polish
  capture (1018), the Pecheneg defeat (1036), the 1068 and 1113 uprisings, the murder of Igor Olgovich (1147),
  the sacks of 1169 and 1203, the Mongol sack (1240), the Tatar attacks of 1416 and 1482, Khmelnytsky's entry
  (December 1648/January 1649), the Lithuanian capture (1651), the 1811 Podil fire, the 1881 and 1905 pogroms,
  Stolypin's assassination at the opera (14 September 1911), the Beilis trial (1913), the Universals and the
  Act of Unity on Sofia Square (1917–1919: unsure, list), the Arsenal uprising (January 1918) and Muravyov's
  bombardment (February 1918), the changes of power (1918–1920), the Polish entry (May 1920), the demolition of
  St Michael's (1937), the Khreshchatyk explosions (24 September 1941), Babyn Yar (29–30 September 1941), the
  Lavra cathedral blown up (3 November 1941), the Death Match (9 August 1942), the liberation (6 November 1943),
  the Kurenivka mudslide (13 March 1961), the 1966 Babyn Yar rally, the May Day parade after Chernobyl (1986:
  unsure, list), the Revolution on Granite (1990), Ukraine without Kuchma (2001), the Orange Revolution
  (2004), Euromaidan and the Heavenly Hundred (2013–2014), Pavel Sheremet's murder (2016), the 2022 battle of
  Kyiv (Hostomel, Irpin, Bucha) and the Bucha massacre, the missile and drone strikes on the city (10 October
  2022, the Okhmatdyt hospital 8 July 2024), the 2022–2023 blackouts.
- International congresses and games held in the area are IN as city events (the Kontrakty fair (from 1797),
  the 1913 All-Russian Exhibition, the Rukh founding congress (1989: unsure, list), the 2005 and 2017
  Eurovision, the Euro 2012 final, the 2018 Champions League final, the Crimea Platform summits (from 2021)).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre882` | the Kyrylivska Upper Palaeolithic site, the Trypillia and Bronze Age finds inside the city, the Zarubyntsi and Cherniakhiv finds, the Roman coin hoards, the 6th–8th-century settlements on Starokyivska Hill, the Khazar tribute, Askold and Dir (disputed) | 25 | ~20 |
| `882_1239` | Oleg's capture, the Kievan Letter (about 930), Olga's palace and baptism, the 968 siege, Volodymyr's idols (980), the baptism (988), the Tithe Church (989–996), the 1018 capture, Yaroslav's city, St Sophia and the Golden Gate (1037), Hilarion's Sermon, the Lavra (1051), Vydubychi (1070), the Vyshhorod relics (1072, 1115), St Michael's (1108), the Primary Chronicle (about 1113), the 1068 and 1113 uprisings, the 1124 fire, Kyrylivska church (1140s), the 1169 and 1203 sacks | 45 | ~110 |
| `1240_1666` | the Mongol sack, Plano Carpini (1246), the metropolitan leaves (1299: unsure, list), Lithuanian rule, the 1416 and 1482 Tatar attacks, the Magdeburg rights, the Lavra printing house (1615), the Brotherhood school (1615) and Mohyla's college (1632), Mohyla's restorations, Khmelnytsky's entry, the 1651 capture, the Muscovite garrison (1654), Beauplan's and Paul of Aleppo's descriptions | 45 | ~80 |
| `1667_1916` | Mazepa's churches and the Lavra walls, the Academy, the Arsenal (1764), St Andrew's (1747–1754), the Mariinskyi Palace (1752), the Pechersk fortress, the Kontrakty (1797), the 1811 fire, St Volodymyr University (1834), the Nicholas chain bridge (1853), the railway (1870), St Volodymyr's Cathedral (1862–1896), the electric tram (1892), the Polytechnic (1898), the opera house (1901), the funicular (1905), Sikorsky's flights (1910–1911), Stolypin's murder, the Beilis trial, the 1913 exhibition | 45 | ~150 |
| `1917_1940` | the Central Rada at the Pedagogical Museum, the Arsenal uprising, the 1918 bombardment and changes of power, the Academy of Sciences (1918), the 1920 Polish entry, Kurbas's Berezil (1922), Dynamo Kyiv (1927), the Dovzhenko studio (1928), the famine in the city (unsure: list), the 1934 capital move (unsure: list), the 1930s demolitions, Bykivnia | 45 | ~110 |
| `1941_1990` | the German entry, the Khreshchatyk blasts, Babyn Yar, Syrets, the Lavra cathedral, the Death Match, the liberation, the new Khreshchatyk, the Paton bridge (1953), the metro (1960), Kurenivka, the Kyiv dam at Vyshhorod (1964–1968), the 1966 rally and the 1976 monument, the Motherland Monument (1981), the 1500th year (1982), the Chernobyl parade, the Revolution on Granite | 45 | ~170 |
| `1991_present` | independence on Khreshchatyk, St Michael's (1999) and the Lavra cathedral (2000) rebuilt, Ukraine without Kuchma, the Orange Revolution, the 2005 and 2017 Eurovision, the Euro 2012 final, Euromaidan, the Heavenly Hundred, the 2018 final, the Podilskyi bridge, the 2022 battle and Bucha, the strikes and blackouts, the Motherland shield's new trident (2023) | 45 | ~190 |

Expected cards are a guide, not a target. The world grid holds the 988 baptism, the Mongol sack, Babyn Yar, the
Orange Revolution, Euromaidan and the 2022 battle in the eastern_europe cells, so yields may be lower than the
expected counts. Many early dates come only from the Primary Chronicle: mark them `disputed` and do not pad.

### Edinburgh (2026-12-03)

Area: the City of Edinburgh council area as decided (the Old Town with the Castle Rock and Edinburgh Castle,
St Margaret's Chapel, the Royal Mile, St Giles', the Mercat Cross, Parliament House, the Tron, the Canongate
and its Tolbooth, the Grassmarket, the Cowgate, Greyfriars and its kirkyard, the Flodden and Telfer walls, the
University's Old College; Holyrood with the Abbey, the Palace of Holyroodhouse, the Scottish Parliament
building, Arthur's Seat and Salisbury Crags; Calton Hill; the Nor' Loch and Princes Street Gardens; the New
Town with Princes, George and Queen Streets, Charlotte and St Andrew Squares, the Scott Monument and Waverley
station; Stockbridge, the Water of Leith and Dean Village; Leith with its docks and the Shore; Newhaven;
Granton; Cramond with the Roman fort; Portobello; Morningside, Bruntsfield and the Meadows; Craigmillar
Castle; Corstorphine; Dalkeith Road and Duddingston; the Pentland Hills' city part; South Queensferry with the
Forth Bridge, Forth Road Bridge and Queensferry Crossing; Edinburgh Airport at Turnhouse) plus Rosslyn Chapel
(Roslin) and Musselburgh (Inveresk Roman site, the Pinkie battlefield of 1547, the racecourse). Linlithgow,
Dalkeith Palace, Prestonpans, Carberry Hill, Dunfermline, Gleneagles and Fife are OUT. Region: western_europe.

- Dates: before 1600 the Scottish year starts on 25 March: convert to a 1 January year and note double years
  (1599/1600 changes the rule in Scotland). Old Style to 1752. The Gododdin poem and the date of the
  Catraeth expedition (about 600), the siege of "Etin" in 638 (Annals of Ulster) and Malcolm III's and
  Margaret's works on the Castle Rock are disputed: write the source's year and mark the event `disputed`.
  The burgh's founding charter is undated (about 1124–1127). Check edge events at 1124 (David I's accession and
  the burgh), 1436/1437 (James I killed at Perth: OUT; James II crowned at Holyrood Abbey, 1437, OUT as a
  coronation; the seat moves to Edinburgh by stages), 1602/1603 (James VI leaves for London, 5 April 1603),
  1706/1707 (the Union riots in the city, autumn 1706; the Union takes effect 1 May 1707) and 1832/1833 (the
  Scottish Reform Act 1832; the Burgh Reform Act 1833 elects the town council).
- The OUT rule covers each government seated in the city: the kings and queens of Scots and their court, the
  Parliament of Scotland and the Privy Council (to 1707), the Court of Session and the College of Justice
  (1532), the General Assembly of the Church of Scotland (acts for the Church OUT, its buildings IN), the
  Scottish Office after its move to St Andrew's House (1939), and the Scottish Parliament and Government
  from 1999 (laws for Scotland OUT; the Holyrood building IN). Royal births, marriages, coronations and
  funerals at Holyrood, St Giles' or the Castle are OUT; a king's or parliament's act for the city (the Flodden
  Wall, the 1767 New Town extension act, the Improvement Acts) is IN. The town council, provosts and the
  burgh of Leith (to 1920) are city government: IN. The University's acts are IN.
- Main stage (IN as cards): the siege of 638, Edward I's siege of the Castle (1296), Randolph's capture of the
  Castle (1314), Richard II's burning of the town (1385), the Black Dinner at the Castle (1440, unsure: list),
  the Cleanse the Causeway fight (1520), Hertford's burning of Edinburgh and Leith (1544), the Battle of Pinkie
  at Musselburgh (1547), the siege of Leith (1560), Rizzio's murder at Holyrood (1566), Darnley's murder at Kirk
  o' Field (1567), the Lang Siege of the Castle (1571–1573), the Jenny Geddes riot in St Giles' (1637), the
  National Covenant at Greyfriars (1638, unsure: list), Montrose's execution at the Mercat Cross (1650), the
  Covenanters' prison at Greyfriars (1679), Argyll's execution (1685), the Porteous riots (1736), the Jacobite
  occupation (1745), Deacon Brodie (1788), George IV's visit (1822, unsure: list), Burke and Hare (1828), the
  Disruption at St Andrew's Church (1843, unsure: list), the Zeppelin raid (1916), the Make Poverty History
  march (2005), the Queen's lying in rest at St Giles' (2022: OUT, royal funeral).
- International congresses and games held in the area are IN as city events (the Edinburgh International
  Festival and the Fringe from 1947, the Military Tattoo from 1950, the 1970 and 1986 Commonwealth Games, the
  1992 European Council, the 1997 Commonwealth Heads of Government Meeting).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1124` | the Mesolithic camp at Cramond (about 8500 BCE), the Castle Rock and Arthur's Seat hill forts, the Votadini, the Roman forts at Cramond and Inveresk, the Cramond lioness, Din Eidyn and the Gododdin, the 638 siege, Northumbrian Edinburgh, Indulf's capture (about 960), Malcolm III and St Margaret, St Margaret's death at the Castle (1093) | 30 | ~30 |
| `1124_1436` | David I's burgh, St Margaret's Chapel, Holyrood Abbey (1128), Leith as the port, the Canongate burgh, St Giles' first church, the 1296 siege, Randolph's capture (1314), Robert I's charter of Leith to the burgh (1329), David's Tower, the 1385 burning, St Giles' rebuilt, Craigmillar Castle, the Dominican and Franciscan friaries | 45 | ~90 |
| `1437_1602` | Edinburgh as the seat, Trinity College Kirk (1460), the King's Wall (1450), Rosslyn Chapel (1446), the Netherbow Port, the Flodden Wall (from 1513), Holyroodhouse (1501), the printing press of Chepman and Myllar (1508), the Royal College of Surgeons (1505), the 1544 burning, Pinkie, the 1560 siege of Leith, John Knox at St Giles', the Rizzio and Darnley murders, the Lang Siege, the University (1582), the plagues (1568, 1585) | 45 | ~130 |
| `1603_1706` | George Heriot's Hospital (1628), Parliament House (1639), the Telfer Wall (1620), the Tron Kirk (1637), the 1637 riot, the 1645 plague, Cromwell's occupation (1650), Montrose and Argyll, the Royal College of Physicians (1681), the Advocates Library (1689), the Bank of Scotland (1695), the Company of Scotland (1695), the 1700 Cowgate fire, the Union riots (1706) | 45 | ~130 |
| `1707_1832` | the Royal Infirmary (1729), the Porteous riots, the 1745 occupation, the North Bridge (1763–1772), the Nor' Loch drained, Craig's New Town (1767), Register House, the Royal Society of Edinburgh (1783), Encyclopaedia Britannica (1768), the Edinburgh Review (1802), the Union Canal (1822), the National Monument on Calton Hill, Burke and Hare, the South Bridge (1788), Leith docks (1806), the 1824 Great Fire | 45 | ~200 |
| `1833_1945` | the Edinburgh and Glasgow Railway (1842), Waverley station, the Scott Monument (1846), the Disruption, the Royal Scottish Academy and National Gallery, the Forth Bridge (1890), the cable trams, the North British Hotel (1902), the McEwan Hall (1897), the Usher Hall (1914), Leith merged (1920), Murrayfield (1925), the 1916 raid, St Andrew's House (1939) | 45 | ~210 |
| `1946_present` | the Festival and Fringe (1947), the Tattoo, the trams' end (1956), the Forth Road Bridge (1964), the 1970 and 1986 Games, the St James Centre, the 1992 summit, the 1995 UNESCO listing, the Scottish Parliament building (2004), the 2005 march, the Edinburgh trams (2014, Newhaven 2023), the Queensferry Crossing (2017) | 45 | ~200 |

Expected cards are a guide, not a target. Edinburgh is a capital to 1707 and again from 1999: many royal and
parliamentary events go to `out_refs`, and the Enlightenment's people belong in the grid unless the event is a
building or institution in the city.

### Kraków (2026-12-03)

Area: the city of Kraków as decided (Wawel Hill with the castle, the cathedral and the Dragon's Den; the Old
Town with the Main Market Square, the Cloth Hall, St Mary's Basilica, the Town Hall Tower, St Adalbert's
church, the Barbican, St Florian's Gate and the Planty on the line of the walls; the Collegium Maius; Okół and
Stradom; Kazimierz with the Old Synagogue, the Remuh and Corpus Christi churches and Skałka; Kleparz;
Podgórze with the ghetto and Schindler's factory; Płaszów; Zabłocie; Nowa Huta with the Central Square and the
steelworks; Tyniec Abbey; the Bielany Camaldolese monastery; Zwierzyniec; the Krakus, Wanda, Kościuszko and
Piłsudski mounds; the Błonia; the Vistula with the Rudawa, Prądnik and Wilga; Balice airport) plus the
Wieliczka salt mine. Auschwitz (Oświęcim), Niepołomice, Bochnia, Ojców, Częstochowa and Zakopane are OUT.
Region: eastern_europe.

- Dates: the Krakus and Wanda stories and the Wawel dragon are legendary: leave them out (the mounds as
  earthworks are IN, with archaeological dates). Ibrahim ibn Yaqub's report (965/966) and the Vistulan and
  Great Moravian periods are approximate. Casimir the Restorer's move of the seat to Kraków (about 1038–1040)
  and Sigismund III's move to Warsaw (1596–1611, after the 1595 Wawel fire) are disputed: write the source's
  year and mark the event `disputed`. Gregorian calendar from 1582. Check edge events at 1038, 1385/1386 (the
  Union of Krewo is 1385: OUT; Jogaila's baptism, marriage and coronation in Kraków in 1386: OUT), 1595/1596,
  1845/1846 (the uprising begins 20–22 February 1846; Austria annexes the Free City 16 November 1846) and
  1989/1990.
- The OUT rule covers each government seated in the city: the dukes and kings of Poland and their court to
  1596, the royal council and the Sejms held in Kraków, and the bishops of Kraków for their diocese. Coronations
  and royal funerals at Wawel stay OUT after 1596 (to 1734 and the later royal and national burials:
  Mickiewicz 1890, Piłsudski 1935, Lech Kaczyński 2010). The Free City of Kraków (1815–1846) is a city-state:
  its acts are IN. The General Government (1939–1945) sat at Wawel: Frank's decrees for the occupied land are
  OUT, his acts against the city IN. The town council (Magdeburg law, 1257), the Galician-era city government
  and the Jagiellonian University's acts are IN.
- Main stage (IN as cards): the Mongol sacks (1241, 1259, 1287), Wójt Albert's revolt (1311–1312), the 1407
  pogrom, the Prussian Homage in the Main Square (1525, unsure: list), the Swedish siege and occupation
  (1655–1657), the 1702 Swedish occupation, the Bar Confederates' Wawel fighting (1768–1772), Kościuszko's oath
  in the Main Square (24 March 1794), the 1846 uprising and the 1848 bombardment, the 1923 riot (6 November), the
  German entry (6 September 1939), Sonderaktion Krakau (6 November 1939), the ghetto (1941) and its liquidation
  (1943), Płaszów, the liberation (18 January 1945), the Nowa Huta cross riots (1960), John Paul II's Błonia
  masses (1979, unsure: list), the 1988 steelworks strikes, the 2010 Wawel burial (OUT: national funeral).
- International congresses and games held in the area are IN as city events (the Congress of Kraków of 1364,
  the 2000 European Capital of Culture, World Youth Day 2016, the 2023 European Games).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1038` | Palaeolithic finds on Zwierzyniec and Nowa Huta, Neolithic and Lusatian settlements, Celtic and Przeworsk finds, the Krakus and Wanda mounds as earthworks, the Vistulan gord on Wawel, Ibrahim ibn Yaqub (965/966), the bishopric (1000), the first Wawel rotundas and the pre-Romanesque cathedral, Wieliczka's early salt working | 30 | ~35 |
| `1038_1385` | the seat at Wawel, Tyniec Abbey (about 1044), the Romanesque cathedral, St Andrew's church (fortified), St Stanislaus killed at Skałka (1079), the Mongol sacks, the 1257 location charter and the Main Square, the Cloth Hall's first form, Wójt Albert, the Gothic cathedral (1320–1364), Kazimierz founded (1335), the University (1364), the Wieliczka mine charter (1368), the city walls | 45 | ~110 |
| `1386_1595` | the University refounded (1400), the Collegium Maius, the Jews moved to Kazimierz (1495), the Barbican (1498), Veit Stoss's altar (1477–1489), Renaissance Wawel, the Sigismund Chapel (1519–1533), the Sigismund bell (1520), the Cloth Hall rebuilt (1555), the Remuh synagogue (1553), the printing houses, Copernicus at the University (1491–1495), the 1595 Wawel fire | 45 | ~130 |
| `1596_1845` | the court to Warsaw, St Peter and Paul's church (1597–1619), the Swedish deluge, the 1702 occupation, the plagues, the Kościuszko oath, Austrian (1796) and Duchy of Warsaw (1809) rule, the walls demolished and the Planty (1822–1830), the Free City (1815), the Kościuszko Mound (1820–1823), the Kraków–Upper Silesia railway (1844–1847) | 45 | ~140 |
| `1846_1938` | the 1846 uprising and annexation, the 1848 bombardment, the 1850 Great Fire, Galician autonomy and the city council, the Academy of Learning (1872), the National Museum (1879), the Słowacki Theatre (1893), Young Poland and Jama Michalika, the Juliusz Słowacki and Grunwald monuments (1910), Greater Kraków (1910–1915), the Legions march out (1914), the 1923 riot, the Mining Academy (1919), Piłsudski's mound (1934–1937) | 45 | ~200 |
| `1939_1989` | the occupation, Sonderaktion Krakau, the General Government at Wawel, the ghetto and Płaszów, Schindler, the liberation, the Kraków pogrom (11 August 1945), Nowa Huta (1949) and the Lenin Steelworks, the 1960 cross riots, Piwnica pod Baranami, the 1978 UNESCO listing (Old Town and Wieliczka), the 1979 visit, the 1988 strikes | 45 | ~180 |
| `1990_present` | the first free council (1990), the Schindler's List filming (1993), the 1997 flood, the 2000 Capital of Culture, the 2010 burial (OUT), the tram and fast tram lines, the ICE Kraków congress centre (2014), the Tauron Arena (2014), Schindler's Factory museum (2010), World Youth Day 2016, the 2023 European Games, the smog ban (2019) | 45 | ~160 |

Expected cards are a guide, not a target. Auschwitz is OUT: card only the deportations from the city and the
ghetto events in Podgórze. The 1945 pogrom is August 1945 and goes in `1939_1989`.

### Budapest (2026-12-03)

Area: the capital as decided, all 23 districts (Buda with the Castle Hill, the Royal Palace, the Matthias
Church, the Fishermen's Bastion and the Sándor Palace; the Víziváros and the Tabán; Gellért Hill with the
Citadella and the Gellért and Rudas baths; Rózsadomb with Gül Baba's tomb; Óbuda with Aquincum, the two Roman
amphitheatres and the Hercules villa; Pest's Inner City and Váci utca; Lipótváros with the Parliament, St
Stephen's Basilica and the Academy; Terézváros with Andrássy út and the Opera; Erzsébetváros with the Dohány
Street Synagogue and the ghetto; Józsefváros with the National Museum and the Corvin passage; Ferencváros;
Heroes' Square, the City Park, Vajdahunyad Castle and the Széchenyi bath; Kőbánya; Újpest; Kispest; Csepel
with its works; Rákospalota; the Danube with Margaret Island and Óbuda Island; the Chain, Margaret, Elisabeth,
Liberty and other bridges; the Rákos field and stream; Ferihegy airport) plus the Gödöllő palace. Szentendre,
Visegrád, Esztergom, Vác, Székesfehérvár, Mohács and the Hungaroring at Mogyoród are OUT. Region: eastern_europe.

- Dates: the Magyar arrival is conventional (895/896; 896 set for the Millennium) and Árpád's burial in Óbuda
  is a tradition: mark them `disputed`. Attila's city is legendary: leave it out. Convert Hijri dates of the
  Ottoman period per policy.md; Gregorian calendar in Hungary from 1587. Check edge events at 896, 1540/1541
  (Buda taken 29 August 1541), 1685/1686 (Buda retaken 2 September 1686), 1872/1873 (the unification law of
  1872, Budapest formed 17 November 1873), 1944/1945 (the siege begins with the encirclement, 26 December
  1944: card in `1873_1944`; Pest falls 18 January and Buda 13 February 1945: card in `1945_1989`) and
  1989/1990.
- The OUT rule covers each government seated in the area: the governors of Pannonia Inferior at Aquincum
  (from 106), the Hungarian kings and royal court at Óbuda and Buda (from Béla IV's Buda, about 1247, to 1541,
  with the diets on the Rákos field), the beylerbeyis and pashas of Ottoman Buda (1541–1686, province-wide acts
  OUT), the Lieutenancy Council (in Buda from 1784), the 1848–1849 government, and the Hungarian government,
  Parliament and courts from 1867. Coronations in the Matthias Church (1867, 1916) and royal life at Gödöllő
  are OUT. The town councils of Buda, Pest and Óbuda, the Metropolitan Board of Public Works (1870) and the
  Budapest assembly and mayors are city government: IN. A king's or government's work for the city (the
  Chain Bridge law, the 1872 unification law, the Royal Palace) is IN.
- Main stage (IN as cards): the Mongol sack of Pest (1241), the 1458 election of Matthias on the Danube ice
  (unsure: list), the Ottoman sack of Buda (1526), the capture of Buda (1541), the sieges of Buda (1542, 1598,
  1602–1604, 1684, 1686), the 1838 flood, the revolution of 15 March 1848 at the Pilvax and the National Museum,
  Lamberg's lynching on the bridge (1848), the siege of Buda (May 1849), Batthyány's execution in Pest
  (1849), the 1912 Bloody Thursday, Tisza's assassination and the Aster Revolution (1918), the Soviet Republic
  and the Romanian occupation (1919), the German occupation (19 March 1944), the Arrow Cross coup and the
  Danube shootings (1944), the ghetto, the siege, the 1956 revolution (23 October–10 November, the Stalin
  statue, the Radio, Corvin passage), Imre Nagy's reburial in Heroes' Square (16 June 1989), the proclamation
  of the republic from the Parliament (23 October 1989, unsure: list), the 2006 riots.
- International congresses and games held in the area are IN as city events (the 1896 Millennium Exhibition,
  the 1938 and 2021 International Eucharistic Congresses, the 1994 CSCE summit, the 2017 and 2022 FINA World
  Championships, the 2023 World Athletics Championships, the 2024 Chess Olympiad).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre896` | the Palaeolithic and Neolithic finds, the Békásmegyer and Csepel finds, the Bell Beaker and Vatya cultures, the Celtic Eravisci oppidum on Gellért Hill, the Roman fort (about 89), Aquincum's civil town, Pannonia Inferior (106), Hadrian, the amphitheatres, the water organ (228), Contra-Aquincum, the Valentinian forts, the Huns and Avars, the Avar finds | 30 | ~50 |
| `896_1540` | Árpád by tradition, Óbuda's provostry, the Pest ferry and the Muslim and German merchants, the Mongol sack, Béla IV's Buda castle and walls (1247–1265), the Church of Our Lady (Matthias Church), Margaret Island's Dominican convent and St Margaret, Sigismund's palace, Matthias's palace and the Corvina library, the Buda chronicle printed (1473), the Jewish community of Buda, the 1526 sack | 45 | ~120 |
| `1541_1685` | the Ottoman capture, the pashas' Buda, the Rudas, Király and Rác baths, Gül Baba's tomb, the mosques, the 1598, 1602–1604 and 1684 sieges, Evliya Çelebi's account, the 1578 gunpowder explosion | 45 | ~80 |
| `1686_1872` | the recapture, the free royal cities (1703), the University moves to Buda (1777) and Pest (1784), the Lieutenancy Council, the National Theatre (1837), the Pest flood (1838), the Chain Bridge (1849), the National Museum (1847), the Academy (1865), the 1848 revolution, the 1849 siege, Batthyány, the Pest–Vác railway (1846), the Dohány Street Synagogue (1859), Margaret Bridge (1872–1876) | 45 | ~170 |
| `1873_1944` | unification, Andrássy út and the Opera (1884), the Great Boulevard, the first electric tram (1887), the 1896 Millennium, the M1 underground (1896), the Parliament (1904), St Stephen's Basilica (1905), the Fishermen's Bastion, Vajdahunyad, the Gellért bath (1918), Bloody Thursday, 1918–1919, Greater Budapest plans, the Eucharistic Congress (1938), the 1944 occupation, the ghetto and the siege's start | 45 | ~225 |
| `1945_1989` | the fall of Pest and Buda, the bridges rebuilt, the Liberty Statue (1947), Greater Budapest (1950), the Stalin statue (1951), the 1956 revolution, the M2 metro (1970), the Elisabeth Bridge rebuilt (1964), the 1987 UNESCO listing, the reburial, the republic | 45 | ~190 |
| `1990_present` | the first free assembly and Demszky (1990), the 1994 summit, the House of Terror (2002), the Memento Park (1993), the 2006 riots, the M4 metro (2014), the Shoes on the Danube Bank (2005), the Liget Budapest project and the House of Music (2022), the 2017 and 2023 championships, the 2019 Danube boat collision, the 2021 Eucharistic Congress | 45 | ~170 |

Expected cards are a guide, not a target. The court OUT rule starts with Béla IV's Buda: before that Esztergom
and Székesfehérvár were the seats, so the Árpád-era events in the area are IN unless the grid holds them.

### Barcelona (2026-12-03)

Area: the municipality as decided, all ten districts (Ciutat Vella with the Barri Gòtic, the Roman walls of
Barcino and the Temple of Augustus, the Cathedral, the Plaça del Rei and the Palau Reial Major, the Plaça Sant
Jaume with the city hall and the Palau de la Generalitat, the Call, Santa Maria del Mar, El Born, the Raval with
the Hospital de la Santa Creu and the Liceu, La Rambla, the Drassanes, Barceloneta and the port; the Ciutadella
park; the Eixample with the Sagrada Família, the Passeig de Gràcia, Casa Batlló and La Pedrera; Sants-Montjuïc
with the castle, the 1929 Expo grounds, the Poble Espanyol and the Olympic Ring; Les Corts with the Camp Nou and
Pedralbes; Sarrià-Sant Gervasi with Tibidabo; Gràcia with Park Güell; Horta-Guinardó with the Labyrinth; Nou
Barris; Sant Andreu; Sant Martí with Poblenou, the Olympic Village and the Fòrum; the Llobregat and Besòs mouths)
plus L'Hospitalet de Llobregat, Badalona (Roman Baetulo) and the Colònia Güell with Gaudí's crypt. Montserrat,
Terrassa, Sabadell, Sitges, Tarragona and El Prat airport are OUT. Region: western_europe.

- Dates: the Carthaginian founding by Hamilcar Barca is legendary: leave it out. The Roman colony's founding
  (about 15–10 BCE), the Muslim capture (about 717–718) and the date of the Frankish capture (800–801, the city
  falls in 801) are approximate or disputed: write the source's year and mark the event `disputed`. Convert
  Hijri dates per policy.md; Catalan documents date by Frankish regnal years to 1180: convert. Gregorian
  calendar from 1582. Check edge events at 801, 1136/1137 (the betrothal of Ramon Berenguer IV and Petronilla,
  1137: OUT), 1713/1714 (the siege begins 25 July 1713: card in `1137_1713`; the city falls 11 September 1714:
  card in `1714_1887`), 1887/1888 (the Exposition opens 8 April 1888), 1939/1940 (Franco's troops enter 26
  January 1939: card in `1888_1939`; Companys shot at Montjuïc 15 October 1940: `1940_1975`) and 1975/1976.
- The OUT rule covers each government seated in the city: the counts of Barcelona as rulers of Catalonia, the
  kings of the Crown of Aragon and their court, the Corts Catalanes, the Generalitat (from 1359, abolished 1714,
  restored 1931–1939 and from 1977) and the Parliament of Catalonia, the Captains General (1714–), the
  Diputación, and the Spanish Republican government in Barcelona (October 1937–January 1939): laws, elections,
  wars fought elsewhere and treaties OUT. Their works in the city (the Palau Reial Major, the Drassanes, the
  Ciutadella, Montjuïc castle, a law for the city) are IN. The Consell de Cent (from 1249/1265), the Ajuntament
  and the mayors are city government: IN. The bishops' acts for the diocese are OUT.
- Main stage (IN as cards): Ataulf's murder (415), al-Mansur's sack (985), the 1391 pogrom in the Call, the
  Corpus de Sang (7 June 1640), the sieges of 1651–1652, 1697, 1705 and 1706, the 1713–1714 siege and the fall,
  the 1835 Bullangues (the convents and the Bonaplata factory burned), Espartero's bombardment from Montjuïc
  (1842), the 1893 Liceu bombing, the 1896 Corpus Christi bombing and the Montjuïc trials, the Tragic Week
  (1909), La Canadenca strike (1919), the pistolerisme years (1917–1923), Primo de Rivera's coup declared in the
  city (1923, unsure: list), Macià's Catalan Republic (14 April 1931, unsure: list), Companys' 6 October 1934
  (unsure: list), the July 1936 street fighting, the May Days (1937), the bombings of March 1938, Franco's entry
  (1939), Companys' execution (1940), the 1951 tram strike, the 1987 Hipercor bombing, the 2017 La Rambla attack,
  the 1 October 2017 polling-station charges and the 2019 protests (unsure: list).
- International congresses and games held in the area are IN as city events (the 1888 and 1929 Expositions,
  the 1952 Eucharistic Congress, the 1982 World Cup matches, the 1992 Olympics and Paralympics, the 1995
  Euro-Mediterranean Conference, the 2004 Universal Forum of Cultures, the Mobile World Congress from 2006, the
  2024 America's Cup).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre801` | the Neolithic Caserna de Sant Pau burials, the Iberian Laietani on Montjuïc and in Badalona, Baetulo (about 100 BCE), the Roman colony Barcino, the walls (late 3rd–4th century), the Temple of Augustus, the Roman villas and the Llobregat road, the early Christian basilica and baptistery, Ataulf (415), the Visigothic councils (540, 599), the Muslim capture, Louis the Pious's siege | 30 | ~45 |
| `801_1136` | the Frankish county, the Hispanic March, Wilfred the Hairy (878–897), Sant Pau del Camp, al-Mansur's sack, the Romanesque cathedral (1058), the Usatges of Barcelona (OUT: law for the county, unsure: list), the early market and mint, the Jewish Call, Ramon Berenguer III and the Provence union (1112: OUT) | 45 | ~90 |
| `1137_1713` | the Consell de Cent, the Llotja (1380s), the Drassanes, the Gothic cathedral (1298–1448), Santa Maria del Mar (1329–1383), the Palau Reial Major and the Tinell, the Hospital de la Santa Creu (1401), the Taula de Canvi (1401), the 1348 Black Death, the 1391 pogrom, the printing press (1473), Columbus received (1493, unsure: list), the Palau de la Generalitat, the 1640 Corpus de Sang, the 1651 plague, the sieges, the 1713 siege | 45 | ~140 |
| `1714_1887` | the fall, the Ciutadella (1715–1718), Barceloneta (1753), La Rambla, the Liceu (1847), the Bonaplata factory (1832), the Bullangues, the 1842 bombardment, the Barcelona–Mataró railway (1848), the walls demolished (1854), Cerdà's Eixample (1859), the University building (1863–1893), the Ciutadella park, the Sagrada Família begun (1882), the gas lighting (1842) | 45 | ~180 |
| `1888_1939` | the 1888 Exposition, the Arc de Triomf, the Columbus monument, the 1897 annexations, Modernisme (Palau de la Música 1908, Casa Batlló, La Pedrera, Park Güell, the Hospital de Sant Pau), FC Barcelona (1899), the Liceu and Corpus bombings, the Tragic Week, the metro (1924), the 1929 Exposition, the Barcelona Pavilion, the Republic and the war, the 1938 bombings, the entry of Franco's troops | 45 | ~225 |
| `1940_1975` | the post-war executions at the Camp de la Bota, Companys, the 1951 tram strike, the 1952 Eucharistic Congress, the Camp Nou (1957), the Porciolisme mayoralty, the Caputxinada (1966), the Fundació Miró (1975), the Picasso Museum (1963), the 1970s barraques cleared | 45 | ~160 |
| `1976_present` | the first democratic council (1979), Maragall and the Olympic bid, the Ronda roads, the 1987 Hipercor bombing, the 1992 Olympics, the Olympic port, the MACBA (1995), the Liceu fire (1994) and reopening (1999), the 2004 Forum, the superblocks (from 2016), the 2017 attack, the 2017 and 2019 events, tourism limits, the 2024 America's Cup | 45 | ~200 |

Expected cards are a guide, not a target. Barcelona is a seat of government almost throughout: counts, kings,
the Generalitat and the Parliament put many events into `out_refs`.

### Alexandria (2026-12-03)

Area: Alexandria governorate as decided (the ancient city: the Royal Quarter (Brucheion) with the Palaces, the
Museum and the Library sites, the Caesareum and its obelisks (Cleopatra's Needles), the Soma, the Timonium;
Pharos island, the lighthouse site and the Qaitbay citadel; the Heptastadion; the Eastern (Great) Harbour with
Antirhodos and the submerged palace quarter, the Western Harbour (Eunostos); Rhakotis with the Serapeum and
Pompey's Pillar; the Kom el-Shoqafa and Anfushi tombs; Kom el-Dikka with the theatre and baths; the Canopic
Way (Horreya Avenue); the Gabbari and Shatby necropolises; Lake Mareotis's north shore; the Mahmoudiyah canal;
Ras el-Tin palace, Mansheya Square, the Corniche, Ramleh and Raml Station, the Cecil Hotel, the Greek and
Italian quarters, Moharram Bey, Montaza palace and gardens; Abu Qir with Canopus, Menouthis and the bay with
sunken Thonis-Heracleion; Borg El Arab with Abu Mena and Taposiris Magna; the Bibliotheca Alexandrina).
El Alamein, Rosetta (Rashid), Naukratis and Wadi Natrun are OUT. Region:
north_africa.

- Dates: the founding is traditionally 7 April 331 BCE (some sources 332): mark it `disputed`. St Mark's founding
  of the church and the Septuagint story (Letter of Aristeas) are traditional: card them `disputed`. Convert
  Egyptian civil, Macedonian, Coptic (Era of Martyrs from 284) and Hijri dates per policy.md. Check edge events
  at 332/331 BCE, 31/30 BCE (Actium, 31 BCE: OUT, abroad; Octavian takes the city 1 August 30 BCE and
  Cleopatra's death follow in `30bce_640`), 640/641 (Amr's siege, the surrender treaty of November 641; the
  Byzantine return 645 and final fall 646), 1797/1798 (the French land 1–2 July 1798; the Battle of the Nile in
  Abu Qir Bay, 1 August 1798), 1881/1882 (the riots of 11 June and the bombardment of 11 July 1882) and
  1951/1952 (the revolution, 23 July 1952; Farouk sails from Ras el-Tin, 26 July 1952).
- The OUT rule covers each government seated in the city: the Ptolemaic kings and court (331–30 BCE: dynastic
  marriages, accessions, wars abroad and decrees for Egypt OUT; the Library, the Museum, the Pharos, the
  palaces and the city's festivals IN); the Roman and Byzantine prefects and the Augustal prefect of Egypt
  (province-wide acts OUT); the patriarchs of Alexandria (acts and councils for the church OUT, their churches
  and the city's riots IN); the Egyptian court and government in their summer seat (Ras el-Tin and Montaza,
  about 1870–1952: OUT); the Mixed Courts (1876–1949: national cases OUT). After 641 the capital is Fustat and
  Cairo: the governors of Alexandria and the municipality (1890) are city government: IN.
- Main stage (IN as cards): Caesar's Alexandrian War and the fire (48–47 BCE), Antony and Cleopatra's
  Donations ceremony in the gymnasium (34 BCE, unsure: list), Octavian's entry (30 BCE), the Jewish riots (38
  CE) and the 66 CE massacre, Caracalla's massacre (215), the Decian persecution in the city, Aurelian's
  destruction of the Brucheion (272), Diocletian's siege (297–298), the Serapeum's destruction (391/392),
  Hypatia's murder (415), the expulsion of the Jews (414/415), the 365 tsunami, the Persian capture (619), the
  Arab conquest (641), the 645 Byzantine recapture, the Pisan and Crusader raids, the sack by Peter I of Cyprus
  (1365), Napoleon's capture (1798), the Battle of Abu Qir (1799) and the Battle of Alexandria (1801), Fraser's
  expedition (1807), the 1882 riots and bombardment, the Axis air raids (1940–1942), the Manshiya incident (26
  October 1954), Nasser's Suez nationalisation speech in Mansheya (26 July 1956, unsure: list), the 1977 bread
  riots, Khaled Said's death (2010), the Two Saints church bombing (1 January 2011), the 2011 protests, the St
  Mark's Cathedral bombing (9 April 2017).
- International congresses and games held in the area are IN as city events (the 1944 Alexandria conference
  of the Arab states at the Antoniadis palace (the Protocol OUT as a treaty), the first Mediterranean Games
  (1951), the 2002 Bibliotheca opening).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre331bce` | Pharos in the Odyssey (literary), the pre-Alexandrian harbour works at Pharos, Rhakotis (disputed), Thonis-Heracleion as Egypt's sea gate, the temple of Amun-Gereb, Canopus and its Serapis cult, Nectanebo I's decree stela (380 BCE), the Naukratis trade route, Persian control | 25 | ~20 |
| `331bce_31bce` | the founding and Deinocrates' plan, Alexander's tomb (the Soma), the Museum and the Library (about 295–283), Demetrius of Phalerum, the Pharos (about 280), the Heptastadion, the Serapeum (Ptolemy III), the Septuagint, Euclid, Eratosthenes' measurement, Herophilus, Ctesibius, the Grand Procession of Ptolemy II, the city riots (203 BCE and later), the Jewish quarter, Caesar's war and the fire, Cleopatra's palace on Antirhodos | 45 | ~110 |
| `30bce_640` | Octavian's entry, Nicopolis camp, the Caesareum and its obelisks, Philo and the 38 CE riots, St Mark by tradition, Heron, Ptolemy's Almagest, the Catechetical School (Pantaenus, Clement, Origen), Caracalla, Plotinus's teachers, Aurelian, Diocletian and Pompey's Pillar (297), Arius at Baucalis, Athanasius, the 365 tsunami, the Serapeum's fall, Hypatia, Kom el-Dikka's lecture halls, Abu Mena, the Persian capture | 45 | ~140 |
| `641_1797` | the conquest and the treaty, the 645 recapture and walls, the Library story (legend: list), the Tulunid and Fatimid walls, the 1303 earthquake and the lighthouse's ruin, the Ayyubid fleet and the Crusader trade, the 1365 sack, Qaitbay's citadel (1477), the Ottoman port, the Abu al-Abbas al-Mursi mosque, the Terbana mosque (1685), the European consuls | 45 | ~90 |
| `1798_1881` | Napoleon's landing, the Battle of the Nile, Abu Qir and the 1801 battle, Fraser's expedition, Muhammad Ali's Mahmoudiyah canal (1820), the arsenal (1829), Ras el-Tin palace (1834–1847), Mansheya (Place des Consuls), the cotton exchange, the Alexandria–Cairo railway (1856), the harbour breakwater (1870s), the Cleopatra's Needle removals (1877–1879) | 45 | ~120 |
| `1882_1951` | the riots and bombardment, the rebuilding, the municipality (1890), the Graeco-Roman Museum (1892), the Corniche, the Ramleh tram, the Cecil Hotel (1929), Cavafy, Forster, the Victoria College (1902), Montaza palace (1932), the WWII raids, the 1944 conference, the 1951 Games | 45 | ~170 |
| `1952_present` | Farouk's departure, the Manshiya incident, the Suez speech, the foreigners' exodus (1956–1962), Alexandria University renamed (1952), the 1977 riots, the Qaitbay underwater finds (from 1994), the Bibliotheca Alexandrina (2002), the 2010 death and 2011 protests, the 2011 and 2017 bombings, the Abu Qir and Mahmoudiyah axis roads, the Alexandria metro project | 45 | ~150 |

Expected cards are a guide, not a target. The world grid holds much of Ptolemaic and Roman Alexandria (the
Library, the scholars, Cleopatra, the Christian controversies): grep the north_africa cells first and expect
thin ancient eras. The Library's destruction by Amr is a legend: card it only as a later story, if at all.

### Carthage–Tunis (2026-12-03)

Area: Greater Tunis as decided, the Tunis, Ariana, Ben Arous and Manouba governorates (Carthage with the Byrsa
hill, the Punic ports, the tophet of Salammbô, the Antonine baths, the theatre, the amphitheatre, the circus,
the cisterns of La Malga and Bordj Djedid, the Damous el-Karita basilica and the Saint-Louis cathedral; the
Tunis medina with the Zaytuna mosque, the Kasbah and its mosque, the souks, Dar Hussein, the Tourbet el-Bey,
the Bab Bhar and Bab Souika gates, the Hafsid madrasas; the Ville Nouvelle with the Avenue Habib Bourguiba,
the Saint-Vincent-de-Paul cathedral and the Municipal Theatre; the Lake of Tunis and the Tunis–La Goulette
canal; La Goulette with the Spanish fort (Karraka); Sidi Bou Said; La Marsa; Gammarth; Le Bardo with the palace
and the Bardo Museum; Ksar Saïd in Manouba; Radès; Hammam-Lif; Hammam Chott; Oudhna (Uthina); the Jellaz
cemetery; the Tunis–Carthage airport; the Miliane river and the lower Medjerda floodplain inside the four
governorates). Utica, Kairouan, Bizerte, Zaghouan (the aqueduct source and the water temple) and Thuburbo Majus
are OUT; the Zaghouan aqueduct's course inside the area and its arrival at Carthage are IN. Region: north_africa.

- Dates: the traditional founding of Carthage (814/813 BCE, after Timaeus) and the Dido story are legendary:
  card the Byrsa and tophet radiocarbon dates (about 760 BCE onward) and mark the founding tradition `disputed`
  (or leave it out per "Legendary dates"). Roman dates by consular year → CE; the Vandal kings' regnal years and
  the Byzantine indiction years → CE. Convert Hijri dates (Hafsid, Ottoman and beylical chronicles, Ibn Khaldun,
  Ibn Abi Dinar) per policy.md; Ottoman fiscal (rumi) dates where a source uses them. Check edge events at 146
  BCE (the destruction opens `146bce_697`), 695–698 (Hassan ibn al-Nu'man takes Carthage in 695, the Byzantine
  recapture in 696, the final capture and destruction in 698 opens `698_1573`), 1573/1574 (Don John takes Tunis
  in October 1573; Sinan Pasha takes La Goulette and Tunis in August–September 1574), 1881 (the Treaty of Bardo
  at Ksar Saïd, 12 May 1881) and 1955/1956.
- Punic Carthage is a city-state (like Venice): the suffetes', the Senate's and the Council of 104's acts for the
  city are IN; its wars, colonies and treaties abroad are OUT (the Punic Wars fought in Sicily, Spain and Italy).
  The OUT rule covers each government seated in the area: the Roman proconsuls of Africa (provincial acts OUT),
  the bishops of Carthage and the African church councils (acts for the African church OUT, their churches and
  martyrdoms in the city IN; the councils as congresses: unsure, list), the Vandal kings (439–533), the
  Byzantine prefecture and exarchate of Africa, the Hafsid sultans (1229–1574), the Ottoman pashas, deys and the
  Muradid and Husainid beys (palaces at the Bardo and La Marsa), the French resident-general (1881–1956), the
  Republic of Tunisia (from 1956), and the Arab League (1979–1990) and the PLO (1982–1994) while seated in
  Tunis: realm-wide laws, accessions, treaties, wars fought elsewhere. Their works in the city (the Kasbah, the
  Zaytuna rebuilding, the Bardo palace, the municipality of 1858, the port canal) are IN.
- Main stage (IN as cards): the Mercenary War siege of Carthage (240–238 BCE; unsure: list), Regulus at Tunis
  (256–255 BCE; unsure: list), the siege and destruction of Carthage (149–146 BCE; probable world_ref), the
  Gracchan colony Junonia (122 BCE), the martyrdom of Perpetua and Felicity (203) and of Cyprian (258), the
  411 conference with the Donatists, the Vandal capture (19 October 439), Belisarius at Ad Decimum and his
  entry into Carthage (533), the Arab destruction (698), Louis IX's siege and death at Carthage (1270;
  probable world_ref), the Marinid occupation and the Black Death (1347–1348), Barbarossa's capture (1534),
  Charles V's capture and sack (1535), the Ottoman conquests (1569, 1574), the Algerian sack (1756), the Venetian
  bombardments of La Goulette (1784–1786), the Jellaz incident (1911), the tram boycott (1912), the 9 April 1938
  riots, the Axis occupation and the Allied entry (1942–1943; probable world_ref), Farhat Hached's
  assassination at Radès (1952), Bourguiba's return at La Goulette (1 June 1955), Black Thursday (26 January
  1978), the bread riots (January 1984), the Israeli raid on Hammam Chott (1 October 1985), Abu Jihad's killing
  at Sidi Bou Said (16 April 1988), the 14 January 2011 protest on the Avenue Bourguiba and the Kasbah sit-ins
  (probable world_ref), the Belaïd and Brahmi assassinations (2013), the Bardo Museum attack (18 March 2015),
  the presidential guard bus bombing (24 November 2015), the 25 July 2021 crowds and the parliament closure
  (unsure: list).
- International congresses and games held in the area are IN as city events (the 1930 Eucharistic Congress at
  Carthage, the 1967 and 2001 Mediterranean Games, the 1994 Africa Cup of Nations final, the 2005 World Summit
  on the Information Society, TICAD 8 in 2022, the Carthage Film Festival from 1966 and the Carthage
  International Festival from 1964).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre146bce` | the earliest Byrsa levels and the radiocarbon founding, the tophet of Salammbô, the Punic necropoles, the Magonids, the circular military harbour and the rectangular port, the Byrsa "Hannibal quarter", the Kerkouane-style houses on the Byrsa, the Mercenary War siege, Hannibal's suffeteship reforms (196 BCE), the Third Punic War walls and siege, Punic Tunes and Regulus | 35 | ~55 |
| `146bce_697` | the destruction, Junonia, the Caesarian and Augustan colony (44 and 29 BCE), the Byrsa forum, the Antonine baths, the Zaghouan aqueduct at Carthage, the circus, the amphitheatre and the theatre, Uthina, Tertullian, Perpetua and Cyprian, Augustine's student years, the councils and the 411 conference, the Vandal capture and Huneric's persecution, Belisarius and Justinian's walls and churches, the exarchate, Hassan's capture and the Byzantine recapture | 45 | ~110 |
| `698_1573` | the destruction of Carthage, the founding of the Tunis arsenal and the Zaytuna mosque (rebuilt 864), Fatimid and Zirid Tunis, the Almohad conquest (1159), the Hafsid capital (1229), the Kasbah mosque (1235), the madrasas, the souks and the Christian fondouks, the 1270 crusade, Ibn Khaldun (born 1332), the Marinid occupation and the plague, Barbarossa and Charles V, La Goulette's Spanish fort, the 1569 and 1573 captures | 45 | ~120 |
| `1574_1880` | Sinan Pasha's conquest, the deys (1591), the Andalusi refugees (1609–1610), the Youssef Dey mosque (1616), the Hammouda Pasha mosque (1655), the Husainid beys (1705), the Bardo palace, the Algerian sack (1756), the Venetian bombardments, the plagues of 1784–1785 and 1818–1820, the Sidi Mahrez mosque, the Tunis municipality (1858), the Tunis–La Goulette railway (1872), Sadiki College (1875), Khéreddine's works | 45 | ~140 |
| `1881_1955` | the Bardo treaty and French troops, the Ville Nouvelle and the Avenue Jules Ferry, the Alaoui (Bardo) Museum (1888), the Saint-Louis cathedral at Carthage (1890), the port canal (1893), the Saint-Vincent-de-Paul cathedral (1897), the Municipal Theatre (1902), the Jellaz incident and the tram boycott, the Khaldounia, the 1930 congress, the 9 April 1938 riots, the Axis occupation, the Hached assassination, Bourguiba's return | 45 | ~190 |
| `1956_present` | the University of Tunis (1960), the Carthage festivals, the 1967 Mediterranean Games, the Tunis–Carthage airport, the 1978 and 1984 riots, the Arab League and PLO years, the Hammam Chott raid, Abu Jihad, the light metro (1985), the Lake of Tunis development, the Radès stadium (2001), WSIS 2005, the 2011 revolution in the capital, the 2013 assassinations, the 2015 attacks, the Carthage site UNESCO listing (1979) and the medina listing (1979), TICAD 8 | 45 | ~200 |

Expected cards are a guide, not a target. Many Punic War and Vandal events sit in the world grid: grep the
north_africa and western_europe cells for Carthage, Byrsa, Tunis, La Goulette and the Bardo before the memory
pass. Card Carthage and Tunis as one timeline: Carthage's sites stay IN after 698 (the 1270 crusade, the
French excavations, the Saint-Louis cathedral).

### Cape Town (2026-12-03)

Area: the City of Cape Town metro as decided (the City Bowl with the Company's Garden, the Castle of Good Hope,
the Grand Parade and the City Hall, the Groote Kerk, the Slave Lodge, Greenmarket Square, the Houses of
Parliament and Tuynhuys; Table Mountain, Lion's Head, Signal Hill and Devil's Peak; Bo-Kaap with the Auwal
mosque; District Six; the V&A Waterfront, the docks and the Duncan Dock; Woodstock, Observatory and the Groote
Schuur hospital; Rondebosch with the University of Cape Town and Groote Schuur estate; Newlands, Wynberg,
Constantia (Groot Constantia), Kirstenbosch; the southern suburbs and the False Bay coast with Muizenberg,
Kalk Bay, Fish Hoek (Peers Cave), Simon's Town and the naval base; Cape Point and the Cape of Good Hope; Hout
Bay; Robben Island; Bellville, Durbanville, Milnerton, Blouberg (Blaauwberg) and Atlantis; the Cape Flats with
Langa, Gugulethu, Nyanga, Crossroads, Mitchells Plain, Athlone, Khayelitsha; Somerset West and the Helderberg;
the Liesbeek, Salt and Eerste rivers; the Cape Town International airport). Stellenbosch, Paarl (Victor Verster
prison), Franschhoek, Saldanha Bay and the Swartland are OUT. Region: subsaharan_africa.

- Dates: Peers Cave and other Stone Age dates are radiocarbon or luminescence: calibrated date first, mark a
  BP-only date `disputed` (policy.md). VOC records use the Gregorian calendar; Portuguese records before
  October 1582 are Julian: convert per policy.md. Check edge events at 1652 (van Riebeeck lands 6 April 1652),
  1795 and 1803 (the first British occupation and the Batavian return sit inside `1652_1805`), 1806 (the Battle
  of Blaauwberg, 8 January 1806, and the capitulation at Papendorp, 10 January, open `1806_1909`), 1909/1910
  (the Union, 31 May 1910), 1947/1948 and 1993/1994.
- The OUT rule covers each government seated in the city: the VOC commanders and governors and the Council of
  Policy, the Batavian commissioner-general, the British governors of the Cape Colony and the Cape Parliament
  (from 1854), and the Union and Republic Parliament (the legislative capital from 1910): colony-wide or
  national laws, elections, wars on the frontier, treaties. A government's castle, fort, lodge, garden,
  harbour work, hospital, school, city law or removal of a Cape Town community is IN (the Group Areas
  proclamation of District Six, 1966). The Burgher Senate, the Cape Town municipality (from 1840), the later
  municipalities and the Unicity (2000) are city government: IN. The Cape Province and Western Cape governments
  seated in the city: province-wide acts OUT.
- Main stage (IN as cards): d'Almeida's death at the Salt River (1 March 1510), the Khoekhoe-Dutch war of
  1659–1660 and van Riebeeck's almond hedge, the Battle of Muizenberg (1795), the Battle of Blaauwberg (1806),
  the 1808 slave revolt march on Cape Town (unsure: list), the anti-convict agitation (the Neptune, 1849), the
  1901 bubonic plague and the Ndabeni removal, the Langa shootings (21 March 1960) and Kgosana's march (30 March
  1960), the 1976 uprisings on the Cape Flats, the Crossroads clashes (1986), the Trojan Horse killings
  (Athlone, 1985), the Gugulethu Seven (1986), the Purple Rain protest (2 September 1989), the 13 September 1989
  peace march, Mandela's speech from the City Hall (11 February 1990), the St James Church massacre (1993), the
  Heidelberg Tavern attack (1993), Amy Biehl's killing (1993), the Planet Hollywood bombing (1998) and the PAGAD
  attacks, the Rhodes statue removal at UCT (2015), Day Zero (2018), the Table Mountain fire and the Jagger
  Library (2021), the Parliament fire (2 January 2022). The first heart transplant at Groote Schuur (3 December
  1967) is IN if the world grid does not hold it.
- International congresses and games held in the area are IN as city events (the 1995 Rugby World Cup opening
  match at Newlands, the 2003 Cricket World Cup opening, the 2010 FIFA World Cup at Green Point, the Third
  Lausanne Congress (2010), the Mining Indaba from 1994, the Cape Town Jazz Festival from 2000, the Cape Town
  Cycle Tour from 1978, the Two Oceans Marathon from 1970).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1652` | the Earlier and Middle Stone Age sites, Peers Cave and Fish Hoek Man, the shell middens, the Khoekhoe herders (Goringhaiqua, Gorachouqua, Goringhaicona), Dias at the Cape of Good Hope (1488), da Gama (1497), Saldanha names Table Mountain (1503), d'Almeida (1510), the post-office stones, the 1620 English claim, Autshumao on Robben Island, the Haarlem wreck (1647) | 30 | ~30 |
| `1652_1805` | the mud fort and the Company's Garden, the free burghers on the Liesbeek (1657), the 1659 war, the Castle (1666–1679), the Groote Kerk (1678–1704), the Slave Lodge, Constantia (1685), Simon's Town (1743), the Lutheran church (1780), the Auwal mosque (1794), Robben Island prison, the smallpox epidemics (1713, 1755), the Muizenberg battle and the British occupation, the Batavian years | 45 | ~130 |
| `1806_1909` | Blaauwberg, the slave revolt, the South African Museum (1825) and the South African College (1829), emancipation day in the city (1838), the Cape Town municipality (1840), the convict crisis, the Breakwater and the Alfred Basin (1860–1870), the Cape Town–Wellington railway (1862), the diamond and gold port boom, the City Hall (1905), the Mount Nelson (1899), the 1901 plague and Ndabeni, the Anglo-Boer War camps | 45 | ~180 |
| `1910_1947` | the Union Parliament's first session in the city (OUT: out_refs), the 1918 influenza, Langa township (1927), UCT at Groote Schuur (1928), the Duncan Dock and the foreshore reclamation (1935–1945), Kirstenbosch (1913), Cape Town International's first airport (Wingfield, Youngsfield), the District Six Coloured politics, the Second World War port, the Rhodes Memorial (1912) | 45 | ~150 |
| `1948_1993` | the Group Areas removals (District Six from 1966, the Cape Flats townships), the 1960 Langa marches, Robben Island as political prison (1961–1991), Groote Schuur's heart transplant, Mitchells Plain (1974) and Khayelitsha (1983), Crossroads, the 1976 and 1985 uprisings, the Trojan Horse and Gugulethu killings, the 1989 protests, Mandela's 1990 speech, the Waterfront (1988–1990), the 1993 attacks | 45 | ~200 |
| `1994_present` | Mandela's first speech as president from the City Hall (9 May 1994; unsure: list), Robben Island museum (1997) and UNESCO listing (1999), the 1995 Rugby World Cup, PAGAD and the urban terror (1996–2000), the Unicity (2000), the 2010 World Cup and the Cape Town Stadium, the MyCiTi buses (2010), the Zeitz MOCAA (2017), Rhodes Must Fall, Day Zero, the 2021 fire, the 2022 Parliament fire, the taxi strikes (2023) | 45 | ~200 |

Expected cards are a guide, not a target. The Dias, da Gama and first-transplant dates may sit in the world
grid: grep the subsaharan_africa cells for Cape Town, Table Bay, the Cape of Good Hope, Robben Island, District
Six and Groote Schuur before the memory pass. Parliament's acts for the Union and the Republic (the apartheid
laws) are OUT; their removals inside the city are IN.

### Zanzibar (2026-12-03)

Area: Unguja island as decided (Stone Town with the Old Fort (Ngome Kongwe), the Beit al-Ajaib (House of Wonders),
the Palace Museum (Beit al-Sahel), the Old Dispensary, the Hamamni Persian baths, the Anglican Christ Church
cathedral on the old slave market, St Joseph's cathedral, the Malindi and Ijumaa mosques, the Darajani market,
the Forodhani gardens, the Peace Memorial Museum (Beit el-Amani), the Kiponda and Shangani quarters, the port;
Ng'ambo across the Darajani creek with Michenzani and Mnazi Mmoja; the Mtoni, Maruhubi, Chukwani and
Kibweni palaces; the Kidichi and Kizimbani baths and clove plantations; Mangapwani with the slave chamber;
Dunga palace of the Mwinyi Mkuu; Unguja Ukuu; Kuumbi Cave; Kizimkazi with its mosque; Jozani forest;
Nungwi, Mkokotoni and the east coast; Changu (Prison) Island, Chumbe and the other islets off Stone Town;
the Abeid Amani Karume airport). Pemba is OUT; Tumbatu island (the medieval town, off the north-west coast)
is IN (user decision 2026-12-17). The mainland coast held by the sultans (Bagamoyo, Dar es Salaam,
Kilwa, Mombasa) is OUT. Region: subsaharan_africa.

- Dates: convert Hijri dates (the Kizimkazi mosque's Kufic inscription of 500 AH = 1107 CE, the Omani and
  Swahili chronicles, sultans' decrees) per policy.md; Portuguese dates before October 1582 are Julian. Kuumbi
  Cave and Unguja Ukuu dates are radiocarbon: calibrated date first. Disputed dates: the year Said bin Sultan
  makes Zanzibar his capital (1832 in the approved era break; 1840 in many sources), the building of the Old
  Fort (1698–1701), the Shirazi origin traditions. Check edge events at 1503 (Ruy Lourenço Ravasco's raid),
  1831/1832, 1889/1890 (the British protectorate, 4 November 1890; the Heligoland–Zanzibar treaty, 1 July 1890:
  OUT) and 1963/1964 (independence 10 December 1963 OUT; the revolution 12 January 1964 opens `1964_present`).
- The Mwinyi Mkuu of the Hadimu (Dunga) ruled Unguja: his acts on the island are IN. The OUT rule covers each
  government seated in the area: Said bin Sultan's Omani court (1832–1856; acts for Oman and the coast OUT), the
  Sultanate of Zanzibar (1856–1964; acts for Pemba and the mainland coast, treaties, mainland caravans OUT), the
  British consul-general and the British resident (1890–1963; protectorate-wide acts OUT), the Revolutionary
  Government and House of Representatives of Zanzibar (from 1964; acts for Unguja and Pemba together OUT unless
  Unguja or Stone Town is the subject). A sultan's palace, fort, bath, aqueduct, cathedral site, slave-market
  closure, town plan or epidemic relief in Unguja is IN. The Zanzibar Town municipality and the Zanzibar Urban
  West region are city government: IN. Consulates opening in Stone Town (United States 1837, Britain 1841,
  France 1844, the Hanseatic towns) are IN as city foundings (unsure: list).
- Main stage (IN as cards): Ravasco's raid (1503), James Lancaster's ship at Zanzibar (1591–1592), the Omani
  takeover of the island (about 1698), the Mazrui raid (1753; unsure: list), the clove plantations at Mtoni and
  Kizimbani (from about 1810–1828), the 1858–1859 Barghash plot and siege of Marseilles plantation (unsure:
  list), Livingstone's and Stanley's departures, Salme's flight with Ruete (1866), the 1872 hurricane (15 April),
  the closing of the slave market (5 June 1873), the German squadron's ultimatum (August 1885), the
  Anglo-Zanzibar War (27 August 1896; probable world_ref), the 1928 and 1936 copra riots (unsure: list), the 1951
  Kiembe Samaki cattle riots, the June 1961 election riots, the revolution and the Ng'ambo and Stone Town
  killings (January 1964), Karume's assassination at Kisiwandui (7 April 1972), the 2001 post-election killings
  in Unguja (unsure: list), the MV Spice Islander sinking off Nungwi (10 September 2011), the MV Skagit sinking off
  Chumbe (18 July 2012), the House of Wonders collapse (25 December 2020).
- International congresses and festivals held in the area are IN as city events (the Zanzibar International
  Film Festival from 1998, Sauti za Busara from 2004).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1503` | Kuumbi Cave (about 22,000 years ago), the Neolithic and Early Iron Age coast, Unguja Ukuu (about 500–1000) with its Sasanian, Islamic and Chinese wares, Menouthias in the Periplus (identification disputed), Tumbatu (12th–15th centuries; unsure), the Kizimkazi mosque (1107), Shirazi traditions, the Mwinyi Mkuu dynasty | 25 | ~20 |
| `1503_1831` | Ravasco's raid and the tribute, the Portuguese chapel and trading post, Lancaster (1591–1592), the Omani capture after Fort Jesus and the Old Fort, the Mwinyi Mkuu at Dunga, the Mazrui raid, the slave trade and the French Mascarene demand (1770s), the first Busaidi governors, the clove plantations, Said bin Sultan's first visits (1828) and the Mtoni palace | 45 | ~45 |
| `1832_1889` | Said's capital, the American, British and French consulates, the Customs farm and the Indian merchants, Said's death (1856), the 1859 cholera (unsure), Majid's reign in Stone Town, the Kidichi baths, Livingstone and Stanley, Salme, the 1869–1870 cholera, the 1872 hurricane, the slave market closure and Christ Church (1873–1879), the Beit al-Ajaib (1883), the Maruhubi palace (1882), the Hamamni baths, the 1885 German ultimatum | 45 | ~90 |
| `1890_1963` | the protectorate, the 1896 war and the shelling of the palace, the 1897 abolition decree in Unguja (unsure: OUT), St Joseph's cathedral (1898), the Peace Memorial Museum (1925), the Old Dispensary (1894), the Bububu railway (1905–1928), the copra and cattle riots, the Afro-Shirazi and Zanzibar Nationalist parties' clashes in town, the 1961 riots, Mnazi Mmoja hospital, the Zanzibar Town planning schemes | 45 | ~100 |
| `1964_present` | the revolution, the Ng'ambo Michenzani blocks (East German, from 1968), Karume's death, the Bwawani hotel, the Stone Town Conservation Authority (1985) and the UNESCO listing (2000), ZIFF and Sauti za Busara, the 2001 killings, the Spice Islander and Skagit, the House of Wonders collapse, the new airport terminal (2023), the Fumba and Nyamanzi new towns | 45 | ~100 |

Expected cards are a guide, not a target. Zanzibar is thin before 1830 and many early dates are traditional or
radiocarbon: do not pad. Grep the subsaharan_africa cells for Zanzibar, Unguja, Stone Town and the sultans'
names before the memory pass; the 1896 war and the 1964 revolution may sit in the world grid.

### Mombasa (2026-12-03)

Area: Mombasa county as decided (Mombasa island with the Old Town, Fort Jesus, the Old Port and the Mandhry,
Basheikh and other Old Town mosques, the Leven Steps, Mbaraki and the Mbaraki pillar tomb, Makadara, Ganjoni,
Tudor, Tononoka, the Moi Avenue tusks, the Holy Ghost cathedral and the Anglican Memorial Cathedral, the Coast
General Hospital, the Mombasa Club, the Makupa causeway and the railway station; Kilindini harbour with the
Kipevu oil and container terminals; Kisauni with Freretown, Nyali, Bamburi, Shanzu and Mtwapa creek's south
shore; Likoni and the Likoni ferry; Changamwe, Port Reitz, Miritini and the Moi International Airport; Jomvu;
Tudor creek, Port Reitz creek and the Nyali and Makupa bridges; Mtongwe; Dongo Kundu). Malindi, Gedi, Kilifi,
Takaungu, Rabai (Krapf's mission), Kikambala (the 2002 hotel bombing), Vanga and Gazi are OUT. Region:
subsaharan_africa.

- Dates: convert Hijri dates (the Pate and Mombasa chronicles, the Mazrui and Busaidi documents) per policy.md;
  Portuguese dates before October 1582 are Julian. Founding traditions (Mwana Mkisi, Shehe Mvita, the Thenashara
  Taifa) are legendary: leave them out or mark `disputed`. Check edge events at 1498 (da Gama off Mombasa, 7–13
  April 1498, opens `1498_1698`), 1698 (Fort Jesus falls to Oman on 13 December 1698, after the 33-month siege:
  the LAST event of `1498_1698`), 1836/1837 (the Busaidi take Mombasa from the Mazrui in 1837), 1894/1895 (the
  East Africa Protectorate, 1 July 1895) and 1962/1963 (Kenyan internal self-government and independence on 12
  December 1963 are OUT).
- The early sultans of Mombasa (Mvita) and the Malindi sultans moved to Mombasa (from 1593) are city rulers:
  their acts in the city are IN. The OUT rule covers each government seated in the city: the Portuguese
  Captain of the Coast at Fort Jesus (1593–1698; acts for the whole coast OUT), the Mazrui liwalis (about
  1735–1837; acts for Pemba and the coast south and north OUT, acts in Mombasa IN), the Imperial British East
  Africa Company (1888–1895; acts for its inland territory OUT), the East Africa Protectorate government (seated
  in Mombasa 1895–1905; protectorate-wide acts OUT), the Coast Province administration (provincial acts OUT).
  The Zanzibar sultan's liwali, the Kenya colonial and national governments are not seated in the city: their
  acts are OUT unless Mombasa is the subject (the Coastal Strip's 1963 transfer: unsure, list). The Mombasa
  municipal board (1910), the municipal council (1928) and the county government (from 2013) are city
  government: IN.
- Main stage (IN as cards): da Gama's visit and the attempted attack (April 1498), Almeida's sack (August 1505),
  Nuno da Cunha's sack (1528), Mir Ali Bey's Ottoman stay (1585 and 1588–1589) and the Zimba massacre (1589),
  Fort Jesus (begun 1593), Yusuf bin Hasan's massacre of the Portuguese (15 August 1631) and the Portuguese
  return (1632), the Omani siege (1696–1698), the Portuguese reoccupation (1728–1729), the Mazrui
  independence (1741 or 1746: disputed), Owen's protectorate (1824–1826), Said bin Sultan's sieges (1828–1837),
  the Busaidi capture (1837), Rosine Krapf's death and burial (1844), the Mazrui rebellion's Mombasa phase
  (1895–1896; unsure: list), the Uganda Railway's start at Mombasa (1896), the 1934, 1939 and 1947 dock strikes,
  the WWII Kilindini base and Japanese submarine scare (unsure: list), the MV Mtongwe ferry disaster (29 April
  1994), the Likoni clashes (August 1997), the missile attack at the airport (28 November 2002), the 2012 and 2013
  riots after the Rogo and Ibrahim Omar killings, the 2014 Makaburi killing and the Masjid Musa raid.
- International congresses and festivals held in the area are IN as city events (the Mombasa Carnival from
  1998 (first held 3 October 1998 per Coastweek; the section first said 1997), the Mombasa Cultural Festival; others: unsure, list).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1498` | al-Idrisi's Manfasa (1154), the Old Town's early stone mosques and the Mbaraki pillar (unsure date), Ibn Battuta's visit (1331), the Kilwa and Malindi rivalries, the Mombasa sultanate before the Portuguese | 25 | ~15 |
| `1498_1698` | da Gama, Almeida's and da Cunha's sacks, Mir Ali Bey and the Zimba, Fort Jesus by Cairato (1593), the Malindi sultans at Mombasa, the Portuguese town and the Augustinian convent, Yusuf bin Hasan (1631), the 1632 return, the 1696–1698 siege and the plague in the fort, the fall of Fort Jesus | 45 | ~75 |
| `1699_1836` | the Omani governors, the Portuguese reoccupation and loss (1728–1729), the Mazrui liwalis and their independence, the Mandhry mosque's rebuilding (unsure), the Mazrui seizure of Pemba (OUT), Owen and Reitz, Said's sieges, the 1830s Mazrui quarrels | 45 | ~45 |
| `1837_1894` | the Busaidi capture and the Mazrui leaders' deportation, Krapf (1844), the Freretown freed-slave settlement (1875), the Church Missionary Society and the Holy Ghost Fathers, the IBEA Company's concession (1887–1888), the Old Town customs house, the Mackinnon and Kilindini survey | 45 | ~60 |
| `1895_1962` | the protectorate capital, the Salisbury (Makupa) bridge (1896), the Uganda Railway, the capital moves to Nairobi (1905/1907: OUT), the municipal board, Kilindini deep-water berths (1926–1931), the Nyali bridge (1931), the Holy Ghost cathedral (1923), the dock strikes, the WWII base, the Mombasa Institute of Muslim Education (1951), the tusks (1952), Moi Avenue | 45 | ~120 |
| `1963_present` | the Mombasa Polytechnic, the Moi International Airport (1979), the Likoni ferry, the Mtongwe disaster, the 1997 clashes, the 2002 attack, the Mombasa Republican Council (unsure), Fort Jesus UNESCO listing (2011), the 2013 county government, the Standard Gauge Railway (2017), the Kipevu oil terminal, the Dongo Kundu bypass and special economic zone, the Likoni floating bridge (2020) | 45 | ~120 |

Expected cards are a guide, not a target. Mombasa is thin before 1500 and between 1700 and 1890: do not pad.
Grep the subsaharan_africa cells for Mombasa, Mvita, Fort Jesus and Kilindini before the memory pass; the 1698
fall of Fort Jesus and the Uganda Railway may sit in the world grid. Shared events with Zanzibar (the Omani
conquest, the Busaidi–Mazrui wars): card each only in the city where it happens.

### Rio de Janeiro (2026-12-03)

Area: the municipality of Rio de Janeiro as decided (the Centro with the Praça XV, the Paço Imperial, the
Candelária, São Bento, Santo Antônio and the Largo da Carioca, the Theatro Municipal, the National Library and
the Cinelândia, the Morro do Castelo (razed 1922), the Valongo wharf and the Pequena África, the Porto
Maravilha with the Museu do Amanhã; Lapa with the Carioca Aqueduct; Santa Teresa; Glória; Catete with the
Catete Palace; Flamengo and the Aterro; Botafogo; Urca with Sugarloaf (Pão de Açúcar) and the Cara de Cão site
of the 1565 founding; Copacabana with the fort; Ipanema, Leblon, the Lagoa Rodrigo de Freitas and the Jardim
Botânico; Corcovado with Christ the Redeemer and the Tijuca forest; São Cristóvão with the Quinta da Boa Vista
and the National Museum; Maracanã; the Zona Norte (Tijuca, Madureira, Penha, the Complexo do Alemão, Maré,
Jacarezinho, Vigário Geral); Ilha do Governador with Galeão airport; Ilha Fiscal and Paquetá; the Zona Oeste
(Jacarepaguá, Barra da Tijuca, Cidade de Deus, Realengo, Santa Cruz, Campo Grande); Rocinha; Guanabara Bay's
western shore and its islands) plus Niterói (the São Lourenço dos Índios village, the Santa Cruz da Barra
fortress, Icaraí, the Niterói Contemporary Art Museum, the Morro do Bumba, the Rio–Niterói bridge's Niterói
end). Petrópolis, the Baixada Fluminense (Duque de Caxias, Nova Iguaçu, Magé with Mauá's railway), São Gonçalo,
Angra dos Reis and Paraty are OUT. Region: latin_america.

- Dates: Portuguese and French dates before October 1582 are Julian: convert per policy.md. The 1 January 1502
  naming of the bay (Gaspar de Lemos or André Gonçalves) is traditional: mark it `disputed`. Sambaqui (shell
  mound) dates are radiocarbon: calibrated date first. Check edge events at 1565 (Estácio de Sá's founding, 1
  March 1565, opens `1565_1762`), 1762/1763 (the viceregal seat moves from Salvador in 1763), 1807/1808 (the
  court lands on 7 March 1808; the January 1808 arrival is at Salvador: OUT), 1888/1889 (the Lei Áurea, 13 May
  1888; the Ilha Fiscal ball, 9 November 1889, and the republic, 15 November 1889, open `1889_1959`) and
  1959/1960 (Brasília inaugurated and the State of Guanabara created, 21 April 1960).
- The OUT rule covers each government seated in the city, as decided for 1763–1960 and also before: the
  governors of the captaincy of Rio de Janeiro and the short-lived southern governorate (captaincy-wide acts OUT),
  the viceroys of Brazil (1763–1808), the Portuguese court and the United Kingdom of Portugal, Brazil and the
  Algarves (1808–1821), the Empire of Brazil (1822–1889) and the Republic (1889–1960): national laws,
  coronations, accessions, imperial births and funerals, elections, treaties, wars in the south (Cisplatina,
  Paraguay). A government's palace, aqueduct, fort, garden, library, academy, harbour work, city plan or
  epidemic campaign in the city is IN (Pereira Passos's reforms, Oswaldo Cruz's vaccination campaign). The
  Senado da Câmara, the Município Neutro's council (1834–1889) and the Federal District's prefects (1892–1960)
  are city government: IN. The State of Guanabara (1960–1975) is a city-state: its acts are IN (like Singapore).
  The province and state of Rio de Janeiro, seated in Niterói (1834–1894, 1903–1975) and in Rio from 1975:
  state-wide acts OUT; the 1975 fusion is IN (the city is the subject).
- Main stage (IN as cards): Villegagnon's France Antarctique and Fort Coligny (1555), the Guanabara Confession
  and the executed Calvinists (1558), Mem de Sá's capture of Fort Coligny (1560), the Battle of Uruçumirim and
  Estácio de Sá's death (1567), Duclerc's attack (1710), Duguay-Trouin's capture and ransom (1711), the
  Conjuração Carioca arrests (1794), Tiradentes's execution (21 April 1792), the Dia do Fico (9 January 1822;
  unsure: list), the 7 April 1831 crowds at the Campo de Santana (unsure: list), the Vintém revolt (1880), the
  proclamation of the republic at the Campo de Santana (probable world_ref), the Revolta da Armada (1893–1894),
  the Vaccine Revolt (1904), the Revolt of the Lash (1910), the Copacabana Fort revolt (5 July 1922), the
  Communist uprising at Praia Vermelha (1935), the Integralist putsch at the Guanabara Palace (1938), Vargas's
  suicide at the Catete (1954; unsure: list), the March of the One Hundred Thousand (26 June 1968), the Elbrick
  kidnapping (1969), the Riocentro bombing (1981), the Diretas Já rally at the Candelária (10 April 1984), the
  Candelária and Vigário Geral massacres (1993), the Realengo school shooting (2011), the 2013 protests,
  Marielle Franco's murder (14 March 2018), the National Museum fire (2 September 2018), the Jacarezinho raid
  (2021), the October 2025 police operation in the Alemão and Penha complexes (unsure: check).
- International congresses and games held in the area are IN as city events (the 1922 Independence Centenary
  Exposition, the 1950 World Cup final (the Maracanaço; probable world_ref), the 1992 Earth Summit (probable
  world_ref), Rock in Rio from 1985, the 2007 Pan American Games, World Youth Day 2013, the 2014 World Cup final,
  the 2016 Olympics and Paralympics (probable world_ref), Rio+20 (2012), the 2024 G20 summit, the 2025 BRICS
  summit; the samba school parades from 1932 and the Sambódromo from 1984).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1565` | the sambaquis of Guanabara Bay, the Tupinambá (Tamoio) and Temiminó villages, the 1502 naming, Magellan's stop (December 1519), Martim Afonso de Sousa (1531), the French brazilwood trade, Villegagnon and Fort Coligny, the Calvinists and Jean de Léry, Mem de Sá's attack, the Tamoio Confederation, the Jesuits Nóbrega and Anchieta at Iperoig (OUT), Estácio de Sá's arrival | 35 | ~40 |
| `1565_1762` | the founding at Urca, Uruçumirim, the move to the Morro do Castelo, Niterói founded by Arariboia (1573), the Santa Casa, São Bento (1590), Santo Antônio (1608), the sugar mills and the slave port, the Santa Cruz fortress, the 1660 Cachaça revolt, the gold road and the port boom, the French attacks of 1710 and 1711, the Carioca Aqueduct (1723–1750), the governor's palace (1743), Gomes Freire | 45 | ~120 |
| `1763_1807` | the viceroys' city, Lavradio moves the slave market to the Valongo (1774/1779), the Candelária begun (1775), the Passeio Público (1779–1783) and Mestre Valentim's fountains, the Sociedade Literária (1786) and its 1794 arrests, Tiradentes's execution, the Academia Científica (1772), the smallpox and yellow fever outbreaks | 45 | ~80 |
| `1808_1888` | the court's arrival, the Imprensa Régia, the Botanical Garden and the Royal Library (1808–1810), the Banco do Brasil (1808), the French Artistic Mission (1816) and the Academy of Fine Arts, the Valongo wharf (1811), the Colégio Pedro II (1837), the 1850 yellow fever, gas lighting (1854), the Dom Pedro II railway (1858), the Tijuca reforestation (1861), the trams (1868), the Vintém revolt, the Ilha Fiscal, the abolition celebrations | 45 | ~200 |
| `1889_1959` | the republic in the city, the Revolta da Armada, Pereira Passos and the Avenida Central (1904–1906), the Vaccine Revolt, the Theatro Municipal (1909), the Revolt of the Lash, Copacabana and the 1922 revolt, the Morro do Castelo razed, the Copacabana Palace (1923), Christ the Redeemer (1931), the samba schools, Santos Dumont airport (1936), the 1935 and 1938 risings, the Avenida Presidente Vargas (1944), the Maracanã (1950), Galeão (1952) | 45 | ~225 |
| `1960_present` | the State of Guanabara, Lacerda's removals and the Aterro do Flamengo (1965), the 1966 and 1967 floods, the 1968 march, the Rio–Niterói bridge (1974), the 1975 fusion, the metro (1979), the Sambódromo (1984), Rock in Rio, the Earth Summit, the 1993 massacres, the Niterói museum (1996), the UPPs (2008), the Morro do Bumba (2010), the mega-events, the Porto Maravilha and the Perimetral demolition (2013–2014), the 2018 events, the G20 and BRICS summits | 45 | ~225 |

Expected cards are a guide, not a target. The capital era (1763–1960) loses many events to the OUT rule: a thin
national-politics layer is correct. Grep the latin_america cells for Rio de Janeiro, Guanabara, Niterói,
Copacabana and Maracanã before the memory pass; the court's arrival, the republic and the mega-events may sit in
the world grid.

### Philadelphia (2026-12-03)

Area: Philadelphia city-county as decided (Old City with Independence Hall, the Liberty Bell, Carpenters' Hall,
Congress Hall, Christ Church, Elfreth's Alley and the Delaware waterfront at Penn's Landing; Society Hill and
Mother Bethel; Center City with City Hall, Rittenhouse, Logan and Washington Squares and the Benjamin Franklin
Parkway with the Museum of Art; the Fairmount Water Works and Eastern State Penitentiary; Fairmount Park with
the Wissahickon and the Centennial grounds; Germantown with Cliveden and the Germantown battlefield; Kensington
with Shackamaxon (Penn Treaty Park); South Philadelphia with Gloria Dei (Wicaco), the Navy Yard and League
Island; Fort Mifflin; Bartram's Garden; University City with Penn and Drexel; North Philadelphia; Manayunk,
Chestnut Hill and Frankford; the Delaware and Schuylkill rivers; Philadelphia International Airport). Camden,
Valley Forge, Brandywine, Tinicum Island (Printz's New Gothenburg), Chester (Upland), Fort Nassau (Gloucester)
and the Barnes Foundation's first site at Merion are OUT. Region: north_america.

- Dates: dates before 1752 are Old Style: use the year the source gives with the year starting 1 January, and
  note double years (1682/83). Penn's treaty with the Lenape at Shackamaxon (traditionally 1682 or 1683) has no
  written record: mark it `disputed`. Check edge events at 1682 (Penn arrives late October 1682; Holme's plan
  is 1682–1683), 1773/1774 (the tea ship Polly is turned back 27 December 1773; the First Continental Congress
  meets 5 September 1774), 1800 (Congress last sits in Philadelphia 14 May 1800; the government leaves by
  November), 1875/1876 (the Centennial opens 10 May 1876) and 1945/1946 (ENIAC is announced 14 February 1946).
- The OUT rule covers each government seated in the city: the Penn proprietors, the provincial governor,
  council and Assembly, and the Commonwealth of Pennsylvania until the capital moves to Lancaster (1799):
  colony-wide or state-wide laws, elections, treaties, wars fought elsewhere. The Continental and Confederation
  Congresses (1774–1777, 1778–1783), the Constitutional Convention (1787) and the federal government
  (1790–1800): acts for the nation, the Declaration's adoption, treaties, presidential acts. A government's
  State House, Congress Hall, President's House, bank, mint, prison, fort, wharf, city law or epidemic relief
  is IN. The city corporation (charters of 1691 and 1701), the mayors, the 1854 consolidated city and
  Penn's, the APS's and the Franklin Institute's acts are IN.
- Main stage (IN as cards): the Paxton Boys' march on the city (1764), the Polly turned back (1773), the
  first public reading of the Declaration in the State House Yard (8 July 1776), the British occupation
  (26 September 1777 – 18 June 1778), the Battle of Germantown (4 October 1777), the siege of Fort Mifflin
  (1777), the Mischianza (1778), the Fort Wilson riot (1779), the Pennsylvania Mutiny that drives Congress out
  (June 1783), the 1793 yellow fever, the Flying Horse (1834), Pennsylvania Hall (1838), Lombard Street (1842)
  and Nativist (1844) riots, Lincoln's flag raising at Independence Hall (1861) and his body at Independence
  Hall (1865), the Great Central Fair (1864), the murder of Octavius Catto (1871), the 1918 Liberty Loan
  parade and the influenza, the 1918 race riot, the 1944 transit strike, the Columbia Avenue riot (1964), the
  MOVE standoff (1978) and bombing (1985), the Bicentennial and the Legionnaires' outbreak (1976), the Amtrak
  188 derailment (2015), the 2020 protests. The First and Second Continental Congresses, the Declaration's
  adoption and its 8 July reading, and the Constitutional Convention are IN as assemblies held in the city
  (main-stage rule); the laws and resolutions they passed for the nation are OUT.
- International congresses and games held in the area are IN as city events (the 1876 Centennial
  Exhibition, the 1926 Sesqui-Centennial, the 1948 Republican, Democratic and Progressive conventions, the
  1976 International Eucharistic Congress, the 2000 Republican and 2016 Democratic National Conventions,
  the 2005 Live 8 concert, the 2015 World Meeting of Families and the papal visit, the 2026 World Cup matches
  and the 2026 semiquincentennial events, the Penn Relays from 1895, the Mummers Parade from 1901).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1682` | the Lenape at Shackamaxon, Passyunk and Wicaco, the Dutch Fort Beversreede (1648), New Sweden's farms and Fort Nya Korsholm on the Schuylkill (1647), the Swedish settlers at Wicaco and Kingsessing, the Dutch conquest (1655), the English (1664), the Duke's Laws, Penn's charter (1681, OUT) and Markham's arrival (1681) | 30 | ~30 |
| `1682_1773` | Penn's arrival and the treaty by tradition, Holme's grid, the 1691 and 1701 city charters, Germantown (1683) and its 1688 protest against slavery, the meeting houses, Christ Church (1695, rebuilt 1727–1744), Gloria Dei (1700), Franklin's arrival (1723), Bartram's Garden (1728), the Library Company (1731), the Union Fire Company (1736), the APS (1743), the Academy and College (1749–1755), the Pennsylvania Hospital (1751), the State House (1732–1753) and the bell (1752–1753), the Southwark Theatre (1766), Carpenters' Hall (1770–1774), the yellow fevers, the Paxton Boys, the Polly | 45 | ~130 |
| `1774_1800` | Carpenters' Hall, the 8 July 1776 reading, the occupation and Germantown, Fort Mifflin, the Mischianza, Arnold's command, the Fort Wilson riot, the Bank of North America (1781), the 1783 mutiny, Peale's museum (1786), the Free African Society (1787) and Mother Bethel (1794), Fitch's steamboat on the Delaware (1787), the Walnut Street Jail penitentiary (1790), Congress Hall and the President's House, the Mint (1792, unsure: list), the First Bank building (1795–1797), Ricketts's circus (1793), the Chestnut Street Theatre (1794), the 1793 yellow fever, the Centre Square Water Works (1799–1801) | 45 | ~120 |
| `1801_1875` | the Fairmount Water Works (1815–1822), the Academy of Fine Arts (1805), the Academy of Natural Sciences (1812), the Second Bank (1824), the Franklin Institute (1824), Eastern State Penitentiary (1829), Baldwin Locomotive (1831), Girard College, Laurel Hill (1836), the riots of 1834–1844, the Pennsylvania Railroad (1846), the 1854 consolidation, Fairmount Park, the Academy of Music (1857), the horsecars, the Union League (1862), the Great Central Fair, Lincoln in 1861 and 1865, Catto, City Hall begun (1871), the Zoo (1874) | 45 | ~200 |
| `1876_1945` | the Centennial, Wanamaker's, Broad Street Station (1881), Reading Terminal (1893), City Hall and the Penn statue (completed 1901), the Phillies (1883) and Athletics (1901), the Philadelphia Orchestra (1900), the Market Street line (1907) and Broad Street subway (1928), Hog Island (1917–1921), the 1918 parade, influenza and race riot, the Parkway, the Delaware River (Ben Franklin) Bridge (1926), the Sesqui, the Museum of Art (1928), the Rodin Museum (1929), PSFS (1932), 30th Street Station (1933), the Curtis Institute (1924), the Eagles (1933), the 1944 strike | 45 | ~210 |
| `1946_present` | ENIAC (1946), Independence National Historical Park (1948), the 1951 home-rule charter, Penn Center and Bacon's plan, Society Hill renewal, the 1964 riot, Rizzo, the 1976 Bicentennial and Legionnaires', the MOVE events, One Liberty Place (1987), the Convention Center (1993), the Kimmel Center (2001), the Liberty Bell Center and the Constitution Center (2003), the Comcast Center (2008), the Phillies (2008) and Eagles (2018, 2025) titles, the Barnes on the Parkway (2012), the papal visit and Amtrak 188 (2015), the 2016 convention, the PES refinery explosion (2019), the 2020 protests, the I-95 collapse (2023), Mayor Parker (2024), the 2026 semiquincentennial | 45 | ~225 |

Expected cards are a guide, not a target. 1774–1800 loses much to the OUT rule and to world_refs (the
Declaration, the Constitution): keep the city's own events and do not pad.

### Cusco (2026-12-03)

Area: Cusco province as decided (the historic centre with the Haukaypata (Plaza de Armas) and Kusipata
(Plaza Regocijo), the Qorikancha and Santo Domingo, the cathedral with El Triunfo and the Sagrada Familia,
La Compañía, La Merced, San Francisco, Santa Catalina and Santa Clara, San Blas, the Hatunrumiyoc wall with the
twelve-angled stone, the Acllahuasi and Kusikancha, the Saphy, Tullumayo and Huatanay rivers; Sacsayhuamán,
Qenqo, Puca Pucara and Tambomachay; the districts San Sebastián, San Jerónimo, Santiago, Wanchaq, Poroy and
Saylla; the Velasco Astete airport) plus the Sacred Valley (Pisac, Calca, Yucay and Huayna Capac's
Quispiguanca, Urubamba, Ollantaytambo, Chinchero, Moray and the Maras salt pans) and Machu Picchu with
Huayna Picchu, the Inca Trail inside the sanctuary and Aguas Calientes (Machupicchu Pueblo). Tipón,
Pikillacta, Andahuaylillas, Choquequirao, Vilcabamba and Espíritu Pampa, Jaquijahuana (Anta) and Tinta are
OUT. Region: latin_america.

- Dates: the Inca reign dates (Pachacuti 1438, Topa Inca 1471, Huayna Capac 1493) come from Cabello Valboa's
  chronology; radiocarbon dates put Machu Picchu and other works earlier (from about 1420). Write the source's
  year and mark these `disputed`; give the radiocarbon date as a calibrated date (policy.md). Manco Capac's
  founding is legendary: leave it out. Spanish dates before the Gregorian change (October 1582) are Julian:
  convert per policy.md. Check edge events at 1438 (the Chanka attack and Pachacuti's accession), 1532/1533
  (Quizquiz takes the city in 1532; the Spanish enter 15 November 1533; Pizarro's founding is 23 March 1534),
  1780/1781 (the rebellion starts at Tinta in November 1780; the siege of Cusco is January 1781; Túpac Amaru
  II is executed in the plaza 18 May 1781) and 1949/1950 (the earthquake is 21 May 1950).
- The OUT rule covers each court seated in the area: the Sapa Inca and the Inca state (to 1533): accessions,
  conquests and wars outside the area, decrees for Tawantinsuyu, the roads beyond the province. The Incas'
  works in the area (the rebuilt city, the Qorikancha, Sacsayhuamán, the royal estates at Pisac,
  Ollantaytambo, Machu Picchu, Chinchero and Yucay) and the city's festivals are IN. Neo-Inca acts from
  Vilcabamba are OUT. The bishops of Cusco (from 1537): works in the city IN, acts for the diocese OUT. The
  Audiencia of Cusco (1787): its founding and buildings IN, its judgements for the district OUT. Viceroy La
  Serna's royalist capital (1821–1824): acts for the viceroyalty OUT. The Viceroyalty in Lima, the Republic
  and the Cusco department and region (prefects, regional governments) are OUT unless the city is the subject
  (Toledo's reorganisation of Cusco, the 1993 constitution naming Cusco the historic capital: IN).
- Main stage (IN as cards): the Chanka attack (1438, disputed), Quizquiz's capture and the killing of
  Huáscar's kin (1532), the Spanish entry (1533) and Pizarro's founding (1534), the melting of the
  Qorikancha gold, Manco Inca's siege of Cusco and the fight at Sacsayhuamán (1536–1537), the Battle of
  Ollantaytambo (1537), Almagro's seizure of the city (1537), the Battle of Las Salinas and Almagro's
  execution in the plaza (1538), Túpac Amaru I's execution in the plaza (1572), the 1650 earthquake and the
  Señor de los Temblores, the siege by Túpac Amaru II and his execution with Micaela Bastidas (1781), the
  1814 rebellion of the Angulo brothers and Pumacahua, Bolívar's entry (1825), Bingham at Machu Picchu
  (1911), the 1950 earthquake, the 1986 earthquake, the 2010 floods that cut off Machu Picchu, the 2022–2023
  protests and the 2023–2024 Machu Picchu ticket strikes (unsure: list).
- International congresses held in the area are IN as city events (the 2004 South American summit and its
  Cusco Declaration, the Inti Raymi as a public festival from 1944, the 1983 UNESCO listings, the 2007 New
  Seven Wonders vote for Machu Picchu).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1438` | Marcavalle (about 1000 BCE) and Chanapata, the Wari presence in the valley (Pikillacta OUT), the Killke period (about 1000–1400) and the Killke walls at Sacsayhuamán, early Inca Cusco, the pre-Inca terraces of the Sacred Valley, Moray's origin | 30 | ~30 |
| `1438_1532` | Pachacuti's rebuilt city and its puma plan (by tradition), the Qorikancha, the Haukaypata, Sacsayhuamán, Qenqo and Tambomachay, the royal estates at Pisac, Ollantaytambo, Machu Picchu (about 1450, radiocarbon about 1420), Topa Inca's Chinchero, Huayna Capac's Quispiguanca and Casana, Moray, the Acllahuasi, the Hatunrumiyoc palace, the Inti Raymi and Capac Raymi, Huáscar's Calispuquio, the 1532 capture | 45 | ~70 |
| `1533_1780` | the entry and the founding, the gold melted, the siege, Almagro, Las Salinas, the first cabildo, Santo Domingo on the Qorikancha, the cathedral (1559–1654), El Triunfo (1536 by tradition), Garcilaso de la Vega (born 1539), the 1572 execution, Toledo's reforms in the city, the San Antonio Abad seminary (1598) and university (1692), the Colegio de San Borja for caciques, the 1650 earthquake, La Compañía (1651–1668), Bishop Mollinedo and the Cusco School of painting (Diego Quispe Tito, the Corpus Christi series), the San Blas pulpit, Santa Catalina, the Maras salt works | 45 | ~130 |
| `1781_1949` | the siege and executions of 1781, the Audiencia (1787), the 1814 rebellion, La Serna's capital, Bolívar and the Colegio de Ciencias (1825), the Southern Railway reaching Cusco (1908), the 1909 university reform, Bingham and the Yale excavations (1911–1915), Chambi's studio (1920), Valcárcel and the indigenistas, the railway to Machu Picchu, the Inti Raymi revived (1944), the Hiram Bingham road (1948) | 45 | ~110 |
| `1950_present` | the 1950 earthquake and the Inca walls it laid bare, the UNESCO (Kubler) mission (1951), the rebuilding, the airport, the 1983 UNESCO listings, the Inca Trail permits, the 1986 earthquake, the 1993 historic capital, the 2004 summit, the 2007 New Seven Wonders, the 2010 floods, the Chinchero airport works (from 2019), the visitor caps and ticket protests | 45 | ~160 |

Expected cards are a guide, not a target. Most Inca dates are traditional or radiocarbon: mark them `disputed`
and do not pad `pre1438` and `1438_1532`.

### Montreal (2026-12-03)

Area: the Island of Montreal as decided, with all its municipalities (Old Montreal with Place d'Armes, the
Notre-Dame Basilica, the Old Seminary, the Château Ramezay, Pointe-à-Callière, Place Royale, Place
Jacques-Cartier with Nelson's Column, City Hall, the Bonsecours Market and Notre-Dame-de-Bon-Secours chapel,
the Old Port and the Lachine Canal; Mount Royal with the cross and the park; downtown with Place Ville Marie,
Mary Queen of the World cathedral, Windsor Station, McGill and the Golden Square Mile; the Plateau, Mile End,
the Village, Saint-Henri, Griffintown, Pointe-Saint-Charles, Hochelaga-Maisonneuve with the Olympic Park and
the Botanical Garden, Rosemont, Sault-au-Récollet, Pointe-aux-Trembles, Lachine, Verdun, Westmount,
Outremont, Saint-Laurent, the West Island; Saint Joseph's Oratory; Île Sainte-Hélène and Île Notre-Dame with
the Expo 67 site and the Stewart Museum; the Trudeau (Dorval) airport; the Victoria, Jacques Cartier,
Champlain and Mercier bridges) plus Laval (Île Jésus), Longueuil (Vieux-Longueuil, the Le Moyne fort,
Saint-Hubert airport) and Kahnawake. Oka and Kanesatake, Mirabel, Brossard, Saint-Lambert (the Seaway lock),
Boucherville, Chambly and La Prairie are OUT. Region: north_america.

- Dates: the site of Hochelaga is disputed (the Dawson site, 1860, is one candidate): mark it `disputed`.
  Check edge events at 1642 (Maisonneuve lands 17 May 1642), 1759/1760 (Quebec falls in 1759; Montreal
  capitulates 8 September 1760), 1849 (the parliament burns 25 April 1849), 1913/1914 and 1966/1967 (the
  Métro opens 14 October 1966; Expo 67 opens 27 April 1967).
- The OUT rule covers each government seated in the city: the Province of Canada while its parliament sits
  in Montreal (1844–1849): province-wide laws (the Rebellion Losses Bill), elections, governors' acts.
  The Sulpician seigneurs of the island (1663–1840), the local governors of Montreal, the city council and
  mayors (from 1833) and the Montreal Urban Community are city government: IN. The bishops of Montreal (from
  1836): works in the city IN, acts for the diocese OUT. The governors-general at Quebec, the Quebec
  government and National Assembly and the federal government are not seated in the city: their acts are OUT
  unless Montreal is the subject (the 1918 and 1940 trusteeships, the 2002 mergers and the 2006 demergers:
  IN). ICAO (from 1947) and other international bodies seated in the city: their founding and buildings IN,
  their acts for their members OUT.
- Main stage (IN as cards): Cartier at Hochelaga (2 October 1535), the founding of Ville-Marie (1642), the
  fight at Place d'Armes (1644), the Lachine massacre (1689), the Great Peace (1701), the 1734 fire and the
  trial and execution of Marie-Joseph Angélique, the capitulation (1760), the American occupation and the
  Congress commissioners at the Château Ramezay (1775–1776), the West Ward election shooting (1832), the 1837
  Doric Club and Fils de la Liberté riot, the Patriote hangings at the Pied-du-Courant prison (1838–1839),
  the burning of the parliament (1849), the Gavazzi riot (1853), the Great Fire (1852), the smallpox riot
  (1885), the anti-conscription riots (1917, 1942), Houde's arrest (1940), the Richard Riot (1955), the FLQ
  bombs (from 1963), de Gaulle's speech at City Hall (1967), the Sir George Williams affair (1969), the police
  strike and Murray-Hill riot (1969), the October Crisis kidnappings (1970), the Polytechnique massacre (1989),
  the Mercier Bridge blockade at Kahnawake (1990), the 1998 ice storm, the 1993 Stanley Cup riot, the 2012
  student strike protests. The 1995 unity rally at Place du Canada (unsure: list).
- International congresses and games held in the area are IN as city events (the 1884 British Association
  meeting, the 1910 Eucharistic Congress, Expo 67, the 1976 Olympics, the 1980 Floralies, the Montreal
  Protocol signed at ICAO (1987, unsure: list), the 2005 and 2022 UN conferences (COP11, COP15), the Grand
  Prix from 1978, the Jazz Festival from 1980, Just for Laughs from 1983).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1642` | the St Lawrence Iroquoians and Hochelaga, Cartier's visits (1535, 1541), the Iroquoians' disappearance, Champlain at the Lachine Rapids (1603) and Place Royale (1611), the island as a Mohawk and Algonquin crossing, the Société de Notre-Dame de Montréal (1640, Paris: unsure, list) | 25 | ~20 |
| `1642_1759` | Ville-Marie, the Hôtel-Dieu and Jeanne Mance (1642–1645), the cross on Mount Royal (1643), the 1644 fight, Marguerite Bourgeoys and the Congrégation (1653–1658), the Sulpicians (1657, seigneurs 1663), Bon-Secours chapel (1657–1675), La Salle's Lachine (1667), the Old Seminary (1684–1687), the Lachine massacre, the fur fairs, the Great Peace, the Château Ramezay (1705), the Kahnawake mission's moves (to its site in 1716), the Longueuil fort (1690s), the stone walls (1717–1738), the 1721 and 1734 fires, the Grey Nuns (1737) | 45 | ~110 |
| `1760_1849` | the capitulation, the American occupation, the North West Company (1779) and the Beaver Club (1785), Molson (1786), the walls pulled down (1804–1817), Nelson's Column (1809), the Accommodation (1809), the Bank of Montreal (1817), McGill (1821), the Lachine Canal (1821–1825), the Notre-Dame Basilica (1824–1829), the 1832 incorporation, cholera and shooting, the 1837 riot, the 1839 hangings, the Bonsecours Market (1847), the 1847 typhus sheds at Pointe-Saint-Charles, the parliament seat (1844) and its burning | 45 | ~130 |
| `1850_1913` | the Great Fire (1852), the Gavazzi riot, Redpath sugar (1854), the Victoria Bridge (1859), the Grand Trunk shops, the first indoor hockey game (1875), Mount Royal Park (1876), Mary Queen of the World (1875–1894), the Université Laval à Montréal (1878), the smallpox riot, Windsor Station (1889), the electric trams (1892), the Stanley Cup to the Montreal AAA (1893), the Royal Victoria Hospital (1893), the Oratory chapel (1904), the annexations (from 1883), the Canadiens (1909), the Eucharistic Congress and Le Devoir (1910), the Museum of Fine Arts on Sherbrooke (1912) | 45 | ~170 |
| `1914_1966` | the 1917 riots, the Mount Royal tunnel (1918), the Maisonneuve annexation and the 1918 trusteeship, the Forum (1924), the Jacques Cartier Bridge (1930), the Botanical Garden (1931), the Sun Life Building, Houde's internment and the 1940 trusteeship, the Dorval airport (1941), the Montreal Laboratory (1942), the Université de Montréal pavilion (1943), Jackie Robinson with the Royals (1946), ICAO (1947), the Refus global (1948), Drapeau, the Richard Riot, the Seaway (1959), Place Ville Marie and the Champlain Bridge (1962), Place des Arts (1963), the FLQ bombs, Laval (1965), the Métro (1966) | 45 | ~200 |
| `1967_present` | Expo 67 and de Gaulle, the Lafontaine tunnel (1967), the Expos (1969–2004), the 1969 riots and police strike, the 1970 kidnappings (Laporte's body found at Saint-Hubert), the Montreal Urban Community (1970), the 1976 Olympics and the Stadium, the Polytechnique, the 1990 blockade, the 350th and the Biodôme (1992), the 1993 riot, the Bell Centre (1996), the 1998 ice storm, the 2002 mergers and 2006 demergers, the Quartier des spectacles, the 2012 strike, Plante (2017), the Samuel De Champlain Bridge (2019), COP15 (2022), the REM (2023) | 45 | ~225 |

Expected cards are a guide, not a target. Use the Quebec City and Boston conventions: governments seated
elsewhere are OUT unless Montreal is the subject, and the city's own government is IN.

### Washington (2026-12-03)

Area: the District of Columbia as decided (the National Mall with the Washington Monument, the Lincoln,
Jefferson and war memorials and the Smithsonian museums; the Capitol, the White House with Lafayette Square,
the Supreme Court building, the Library of Congress and the Federal Triangle; Capitol Hill, Georgetown with
the C&O Canal, Foggy Bottom with the Watergate and the Kennedy Center, Dupont Circle, Shaw and U Street,
Adams Morgan, Anacostia with Cedar Hill, the Navy Yard, Southwest and the Wharf, Fort McNair, Fort Stevens,
Union Station, the National Cathedral, Howard, Georgetown and Gallaudet universities, Rock Creek Park and the
National Zoo, the Potomac and Anacostia rivers) plus Arlington County (Arlington House and Arlington National
Cemetery, the Pentagon, the Marine Corps (Iwo Jima) Memorial, Fort Myer, Rosslyn, Crystal City, Reagan
National Airport) and the City of Alexandria (Old Town with Gadsby's Tavern, Carlyle House and Christ Church,
Fort Ward, the Franklin and Armfield slave pen, Del Ray). Arlington and Alexandria were part of the District
from 1801 to the retrocession of 1846. Mount Vernon, Annapolis, Bladensburg, Manassas, Fairfax and Prince
George's counties, Langley (the CIA), Bethesda, Silver Spring, Dulles airport and Camp David are OUT.
Region: north_america.

- Dates: dates before 1752 are Old Style: use the year the source gives with the year starting 1 January, and
  note double years. Check edge events at 1790 (the Residence Act, 16 July 1790; the site is chosen in
  January 1791), 1800 (Congress first meets in the Capitol 17 November 1800), 1860/1861, 1900/1901 (the
  McMillan Commission forms in 1901 and reports in 1902), 1945/1946 and 1999/2000.
- The OUT rule — the federal seat. The federal government sits in the District from 1800. Events that happen
  in the city only because that government sits there are OUT: acts of Congress, presidential acts and
  executive orders, Supreme Court decisions for the nation, cabinet and agency decisions, elections,
  treaties and international agreements signed in the city, summits and state visits, wars and national
  policy. A federal act, order or court case is IN only when the District, Arlington or Alexandria is its
  subject: the Residence Act, the 1801 and 1871 Organic Acts, the 1846 retrocession, the 1850 ban on the
  slave trade in the District, the 1862 District emancipation, the 1874 and 1878 commission government, the
  23rd Amendment (1961), the 1973 Home Rule Act, the 1995 Control Board, Bolling v. Sharpe (1954), District
  statehood votes (unsure: list) and a federal takeover of the District's police or a troop deployment in
  its streets (1968, 2020, 2025). The federal government's buildings, memorials, museums and works in the
  area are IN: the Capitol, the White House, the Pentagon, the Library of Congress building, the Smithsonian
  (founding and buildings), the National Gallery, the Navy Yard, the Washington Aqueduct, the Metro. What
  happens inside them for the nation stays OUT. IN also: mass protests, marches, riots and attacks in the
  city (also when their target is national), each inauguration held as a public event in the city (card only
  when the crowd, the parade or an incident is the subject), state funerals and lying in state, and the
  city's own government (the 1802 charter, the mayors, the council, Georgetown's and Alexandria's councils,
  Arlington County) and buildings. The Virginia and Maryland governments are not seated in the area: their
  acts are OUT unless the area is the subject.
- Main stage (IN as cards): the burning of Washington (24 August 1814), the Snow riot (1835), the Pearl escape
  (1848), the Civil War defences and the Battle of Fort Stevens (1864), Lincoln's inaugurations (1861, 1865),
  his assassination at Ford's Theatre, the conspirators' trial and hanging at the Arsenal (1865), the Grand
  Review (1865), Garfield shot at the Baltimore and Potomac station (1881), Coxey's Army (1894), the 1913
  suffrage procession, the 1919 riot, the Unknown Soldier's burial (1921), the Knickerbocker collapse (1922),
  the 1925 Klan march, the Bonus Army (1932), Marian Anderson at the Lincoln Memorial (1939), the Blair House
  attack (1950), the 1954 Capitol shooting, the March on Washington (1963), Kennedy's funeral and burial
  (1963), the 1968 riots and Resurrection City, the 1971 May Day protests, the Watergate break-in (1972; the
  scandal OUT), the Hanafi siege (1977), Reagan shot at the Hilton (1981), the Air Florida crash (1982), the
  Million Man March (1995), the 1998 Capitol shooting, the 9/11 attack on the Pentagon, the 2001 anthrax
  letters (Hart building, Brentwood), the Holocaust Museum shooting (2009), the Navy Yard shooting (2013),
  the Women's March (2017), the Alexandria baseball shooting (2017), the Lafayette Square clearing (2020),
  the Capitol attack (6 January 2021), the Potomac midair collision (29 January 2025), the Capital Jewish
  Museum shooting (2025), the June 2025 Army parade. The 2002 sniper attacks (spread over the region: unsure,
  list).
- International congresses and games held in the area are IN as city events only when they are not acts of
  the federal government (the 2000 IMF and World Bank protests, the AIDS Memorial Quilt on the Mall (1987),
  the Senators (1901–1971), the Nationals' and Capitals' titles). Talks and summits held in the area are IN
  as cards (main-stage rule: the 1884 Meridian Conference, the 1921–1922 Naval Conference, Dumbarton Oaks
  (1944), the North Atlantic Treaty signing (1949), the 1993 Oslo signing on the South Lawn); what they decided
  for the nations is OUT.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1790` | the Nacotchtank (Anacostans) and the Piscataway, John Smith on the Potomac (1608), Henry Fleet (1632), the first land patents (Rock of Dumbarton, 1703), Alexandria (1749) and Georgetown (1751) founded, Carlyle House (1753) and Braddock's council there (1755, unsure: list), the tobacco ports, Christ Church (1773), the Alexandria Academy (1785), Gadsby's Tavern, Georgetown University (1789) | 30 | ~40 |
| `1790_1860` | the Residence Act, the boundary survey by Ellicott and Banneker (1791–1792), L'Enfant's plan, the Capitol (1793) and the White House (1792–1800), the Navy Yard (1799), the government's arrival, the 1801 Organic Act and the 1802 charter, Arlington House, the Long Bridge (1809), the burning and rebuilding, St John's Church (1816), the Washington Canal, Columbian College (1821), Franklin and Armfield (1828), the C&O Canal (1828), the B&O (1835), the Snow riot, the Treasury and Patent Office, the retrocession, the Smithsonian Castle (1847–1855), the Monument begun (1848), the Pearl, the 1850 ban, the Washington Aqueduct (from 1853), the Capitol extension and dome (from 1855), Gallaudet (1857) | 45 | ~160 |
| `1861_1900` | the defences and forts, the Statue of Freedom (1863) and the dome, the 1862 emancipation, Freedman's Village (1863), Arlington National Cemetery (1864), Fort Stevens, the 1865 events, Howard (1867), the territorial government and Shepherd's works (1871–1874), the commissioners, the Washington Post (1877), Garfield, the Arts and Industries building (1881), the Monument completed (1884), the Pension Building (1887), Catholic University (1887), the electric streetcars (1888), the Zoo (1889) and Rock Creek Park (1890), Coxey's Army, the Library of Congress building (1897) | 45 | ~170 |
| `1901_1945` | the McMillan Plan, Union Station (1907), the Cathedral begun (1907), the cherry trees (1912), the 1913 procession, the 1919 riot, the Phillips Collection (1921), the Unknown Soldier, the Lincoln Memorial (1922), the Knickerbocker, the Senators' 1924 title, the Klan march, the Federal Triangle, the Folger (1932), the Bonus Army, the Archives and the Supreme Court building (1935), Marian Anderson, National Airport and the National Gallery (1941), the Pentagon (1941–1943), the Jefferson Memorial (1943), U Street and Ellington, Roosevelt's funeral procession (1945) | 45 | ~190 |
| `1946_1999` | the Blair House attack, the 1954 shooting, Bolling v. Sharpe and school desegregation, the Southwest renewal, the 23rd Amendment and the first vote (1964), the March on Washington, Kennedy's funeral, the 1968 riots, the Kennedy Center (1971), the May Day protests, Watergate, Home Rule and Walter Washington (1975), the Metro (1976), the Air and Space Museum (1976), the Hanafi siege, the East Building (1978), Barry (1979, 1990), the Vietnam Veterans Memorial (1982), Air Florida, the Quilt, the Holocaust Museum (1993), the Million Man March, the Control Board, the MCI Center (1997), the Rosslyn–Ballston corridor | 45 | ~220 |
| `2000_present` | the 2000 protests, the Pentagon attack and the anthrax letters, the WWII Memorial (2004), the state funerals (Reagan 2004, Ford 2007, Bush 2018, Carter 2025), the Nationals (2005) and their park (2008), the 2009 inauguration crowd, the MLK Memorial (2011), the 2011 earthquake, the Navy Yard shooting, the African American museum (2016), the Wharf (2017), the 2017 marches and shooting, the Capitals (2018) and Nationals (2019) titles, Amazon HQ2 in Arlington, Black Lives Matter Plaza (2020–2025), the Capitol attack, the 2025 collision, shooting, takeover and parade, the 2026 semiquincentennial (unsure: list) | 45 | ~220 |

Expected cards are a guide, not a target. Washington loses more events to the OUT rule than any other city:
a thin era is correct. A national event that only happens in a federal building is OUT; the same building's
construction, fire or attack is IN.

### Nanjing (2026-12-03)

Area: Nanjing prefecture-level city as decided, all eleven districts (Xuanwu, Qinhuai, Jianye, Gulou,
Qixia, Yuhuatai, Jiangning, Pukou, Luhe, Lishui, Gaochun): the Ming city wall with the Zhonghua Gate, the Ming
Palace ruins, the Drum and Bell Towers, Xuanwu Lake, Jiming Temple, the Qinhuai River with the Confucius
Temple (Fuzimiao) and the Jiangnan examination hall, Wuyi Lane, the Presidential Palace (the Liangjiang
viceroy's office and the Taiping Heavenly King's palace), the Zhan Garden, Shitoucheng (Stone City), Mochou
Lake, the Bao'en Temple and Porcelain Tower site, Yuhuatai, Purple Mountain (Zhongshan) with the Ming Xiaoling,
the Sun Yat-sen Mausoleum, Linggu Temple and the Purple Mountain Observatory, Qixia Temple, Niushou Mountain,
the Yangshan quarry, the Six Dynasties tombs and stone beasts, the Southern Tang tombs, the Tangshan caves
(Nanjing Man), Xiaguan and the Yangtze waterfront, the Yangtze River Bridge, Pukou station, the Nanjing
Massacre Memorial at Jiangdongmen, Lukou airport, the Yangtze and Qinhuai rivers. Zhenjiang, Yangzhou,
Jurong (Maoshan), Ma'anshan and Wuhu are OUT. Region: east_asia.

- Dates: convert Chinese lunisolar and regnal dates per policy.md (an event in the last lunar months can fall
  in the next Gregorian year). The founding of Yuecheng by Fan Li (472 BCE) and of the Chu fort Jinling
  (333 BCE) are traditional: mark them `disputed`. The age of the Tangshan skulls is disputed (about
  580,000–620,000 years). Check edge events at 229 (Sun Quan proclaims himself emperor at Wuchang and moves
  to Jianye in autumn 229), 589 (the Sui take Jiankang early in 589 and raze it), 1356 (Zhu Yuanzhang takes
  Jiqing and names it Yingtian), 1420/1421 (Beijing becomes the main capital at the 1421 New Year), 1853 (the
  Taiping take the city 19 March 1853), 1926/1927 (the Nanjing Incident 24 March 1927; the Nationalist
  government is set up 18 April 1927) and 1948/1949 (the PLA takes the city 23 April 1949).
- The OUT rule covers each court seated in the city: Eastern Wu (229–280), Eastern Jin (317–420), the Song,
  Qi, Liang and Chen (420–589), the Southern Tang (937–975), the Ming court (1368–1421), the Ming southern
  capital's ministries (1421–1644), the Southern Ming Hongguang court (1644–1645), the Taiping Heavenly
  Kingdom (1853–1864), the Republic's provisional government (1912), the Nationalist government (1927–1937,
  1946–1949), the Wang Jingwei regime (1940–1945), the Qing Liangjiang viceroys and Jiangsu governments
  seated in the city: accessions, laws and decrees for the realm or province, examinations as a state system,
  court purges, compilations for the court (the Yongle Encyclopedia), wars fought elsewhere, treaties. The
  courts' works in the city are IN: palaces, walls, temples, tombs, the Guozijian, the shipyards, the city's
  own rebuilding. Zheng He's voyages are OUT (world_refs); the Longjiang shipyard and the Tianfei Palace are
  IN. Sun Yat-sen's inauguration (1 January 1912: unsure, list).
- Main stage (IN as cards): the Su Jun rebellion's sack (328), Hou Jing's siege of Taicheng (548–549), the
  Sui conquest and razing (589), the Song siege of Jinling (975), the Yuan taking of Jiankang (1275), Zhu
  Yuanzhang's capture (1356), the fall of the city to Zhu Di and the palace fire (1402) and the purge of Fang
  Xiaoru and the Jianwen officials in the city, the 1616 persecution of the Nanjing Jesuits, the Qing entry
  (1645), Koxinga's siege (1659), the Treaty of Nanking signed off the city (1842, unsure: list), the Taiping
  capture (1853), the Tianjing Incident (1856), the Qing recapture and massacre (1864), the revolutionaries'
  capture (December 1911), Zhang Xun's sack (1913), the Nanjing Incident (1927), Sun Yat-sen's state funeral
  and burial at Purple Mountain (1 June 1929), the 1937 bombing, battle and massacre and the Safety Zone, the
  1946–1947 war crimes trials for the massacre, the PLA capture (1949), the 1976 Nanjing Incident (mourning
  for Zhou Enlai), the 1988–1989 Hohai University protests, the 1989 protests, the 2014 national memorial
  ceremony at the Memorial Hall (unsure: list).
- International congresses and games held in the area are IN as city events (the 1910 Nanyang Industrial
  Exposition, the 2005 National Games, the 2013 Asian Youth Games, the 2014 Summer Youth Olympics, the 2018
  BWF World Championships, the 2025 World Athletics Indoor Championships).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre229` | Nanjing Man at Tangshan, the Beiyinyangying neolithic site (about 4000 BCE), the Hushu culture, Yuecheng (472 BCE) and Jinling (333 BCE) by tradition, Qin's Moling (210 BCE), Han Moling, Sun Quan's move to Moling (211) and Jianye with Shitoucheng (212) | 30 | ~25 |
| `229_588` | Jianye and Jiankang, Taicheng and the palaces, the Jianchu Temple (247/248, Kang Senghui), the Eastern Jin court arrives (317), the Su Jun sack, the Wang and Xie families at Wuyi Lane, Faxian and the translators at the Daochang Temple, Xuanwu Lake, Qixia Temple (489) and its caves, Liang Wudi's Tongtai Temple (527), Hou Jing's siege, the Six Dynasties tombs and stone beasts, the Chen palaces | 45 | ~90 |
| `589_1355` | the Sui razing, Tang Shengzhou and Jiangning, Li Bai's and Liu Yuxi's Jinling poems, the Southern Tang city (937) and its tombs in Jiangning, the 975 siege, Song Jiangning and Jiankang, Wang Anshi's Banshan Garden, Yue Fei at Niushou Mountain (1130), Jiankang as auxiliary capital, the 1275 surrender, Yuan Jiqing | 45 | ~80 |
| `1356_1420` | Yingtian, the Ming Palace (1366–1367), the city wall (1366–1386) and the outer wall, the Drum Tower (1382), the Guozijian (1381), the Yellow Register archive on Xuanwu Lake, the Ming Xiaoling (1381–1405), Linggu Temple moved (1381), Jiming Temple (1387), the Longjiang shipyard, the 1402 fall and purge, the Yangshan stele quarry (1405), the Tianfei Palace (1407), the Porcelain Tower begun (1412) | 45 | ~90 |
| `1421_1852` | the southern capital, the Porcelain Tower completed (about 1431), the Jiangnan examination hall, the Zhan Garden, Matteo Ricci in Nanjing (1599–1600), the 1616 persecution, the Qinhuai pleasure quarter and Li Xiangjun, the Qing entry, Koxinga's siege, the Jiangning Imperial Silk Manufactory and the Cao family, Yuan Mei's Sui Garden, Wu Jingzi in the city, the silk and print trades, the 1842 treaty | 45 | ~110 |
| `1853_1926` | the Taiping capture and Tianjing, the Heavenly King's palace, the Porcelain Tower destroyed (1856), the Tianjing Incident, the 1864 recapture, Zeng Guofan's rebuilding, the Jinling Arsenal (1865), the Jinling Scriptural Press (1866), the University of Nanking (1888), the treaty port at Xiaguan (1899), the Sanjiang Normal School (1902), the Shanghai–Nanjing railway (1908), the Nanyang Exposition (1910), the 1911 capture, Pukou station (1912–1914), Zhang Xun's sack, Ginling College (1915), Southeast University (1921) | 45 | ~150 |
| `1927_1948` | the Nanjing Incident, the Capital Plan (1929) and Zhongshan Road, the Sun Yat-sen Mausoleum and the 1929 funeral, National Central University, the Central Museum (1933), the Purple Mountain Observatory (1934), the 1937 bombing, battle, massacre and Safety Zone (Rabe, Vautrin), the occupation, the 1946 return, the 1946–1947 trials | 45 | ~140 |
| `1949_present` | the 1949 capture, the Yangtze River Bridge (1968), the 1976 Incident, the Memorial Hall (1985), the 1988–1989 protests, Lukou airport (1997), the Metro (2005), the Yangtze tunnels (2008–2010), the Zifeng Tower (2010), Nanjing South station (2011), the 2014 Youth Olympics and memorial ceremony, the rebuilt Bao'en Temple (2015), the 2021 Lukou outbreak, the 2025 indoor championships | 45 | ~190 |

Expected cards are a guide, not a target. Nanjing was a capital in most eras: much is OUT or already in the
world grid (the 1842 treaty, the 1937 massacre, the Taiping, the Ming founding). A thin era is correct; do not
pad.

### Hangzhou (2026-12-03)

Area: Hangzhou prefecture-level city as decided (the old city of Shangcheng and Gongshu with Hefang Street,
Qinghefang and Wushan, the Southern Song imperial city site on Fenghuang Hill, West Lake with the Su and Bai
causeways, Gushan, the Leifeng, Baochu and Liuhe pagodas, Jingci temple, the Yue Fei temple and tomb, Lingyin
temple and Feilai Feng, the Longjing tea hills, Hupao spring, the Xixi wetland, the Grand Canal terminus at
Gongchen Bridge, the Qiantang river with its tidal bore and the Qian Liu seawall, the Qiantang River Bridge,
Binjiang, Xiaoshan with Kuahuqiao and the Xiaoshan airport, Yuhang with the Liangzhu city site and dams,
Linping, Qiantang district, Fuyang (Fuchun river), Lin'an with Qian Liu's tomb, Tonglu, Jiande, Chun'an with
Qiandao Lake and the Xin'an river dam). Shaoxing, Ningbo (Hemudu, Tiantong temple), Jiaxing (Nanhu, Wuzhen),
Huzhou (Moganshan) and the Hangzhou Bay Bridge are OUT. Region: east_asia.

- Dates: Chinese lunisolar and reign-era dates per policy.md; check 11th- and 12th-month events at era edges
  (589, 907, 1126/1127, 1275/1276, 1860/1861, 1948/1949). Wuyue used Central Plains era names and, for some
  years, its own (Tianbao, Baoda): convert per source. The capital date is disputed: Hangzhou becomes Lin'an
  "xingzai" (temporary residence) in 1129 and the formal seat in 1138: write the source's year and mark it
  `disputed` when the source differs. Liangzhu (c. 3300–2300 BCE) and Kuahuqiao (c. 8000–7000 BP) use
  calibrated radiocarbon dates; Marco Polo's stay at Quinsai is `disputed`. Legendary dates are OUT (Yu the
  Great moors his boat, the Xi Shi stories). Edge events: the Sui prefecture (589) and Yang Su's wall (591);
  Qian Liu made King of Wuyue (907); the Jin crossing and the court's flight (1127–1130); Bayan takes Lin'an
  (lunar 1st month 1276, February 1276); the Taiping raid (March 1860, era `1276_1860`) and the capture
  (December 1861); the PLA entry (3 May 1949).
- The OUT rule covers each court and government seated in the area: the Wuyue kings at Xifu (907–978), the
  Southern Song court at Lin'an (1127–1276), the Yuan Jiang-Zhe branch secretariat, the Ming and Qing Zhejiang
  provincial governments, the Zhejiang military governors and the ROC and PRC Zhejiang governments: accessions,
  laws for the realm or province, wars fought elsewhere, treaties (the 1141/1142 Shaoxing peace), provincial
  elections and party congresses. A ruler's palace, wall, seawall, pagoda, temple, school, canal, lake dredging,
  city law or fire relief is IN; so are the Southern Song examinations held in the city and the Imperial
  Academy. The Kangxi and Qianlong southern tours are imperial visits (OUT); their buildings in the city (the
  West Lake travelling palace, the Wenlan Pavilion, 1782) are IN. Mao's 1954 constitution draft at Liuzhuang is
  OUT.
- Main stage (IN as cards): Fang La's capture of Hangzhou (1120), the Jin sack (1130), Yue Fei's death in the
  Dali Temple prison (1142, unsure: list) and his rehabilitation and tomb (1162–1163), the great Lin'an fires
  (1201, 1208, 1237), Bayan's entry and the surrender of the Song court (1276), Zhang Shicheng's walls (1359)
  and Zhu Yuanzhang's capture (1366), the wokou raids (1550s), the Qing capture (1645) and the Manchu garrison
  city (1648), the Taiping raid (1860), siege and capture (1861) and the recapture (1864), the 1911 rising
  (5 November), the 14 August 1937 air battle over Jianqiao, the Qiantang River Bridge demolition (23 December
  1937) and the Japanese entry (24 December 1937), the PLA entry (1949), the Cultural Revolution faction
  fighting in the city (1967–1975, unsure: list), the Nixon visit and the communiqué drafting (1972, unsure:
  list), the Qiandao Lake incident (1994).
- International congresses and games held in the area are IN as city events (the 1929 West Lake Exposition, the
  2016 G20 summit, the 2022 Asian Games held in 2023, the 2018 FINA short-course world championships).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre589` | Kuahuqiao and its canoe, the Liangzhu city walls, dams and jades, the Liangzhu culture's end, the Qin Qiantang county (c. 222 BCE), Qin Shi Huang at Qiantang (210 BCE, imperial visit: OUT), the Han Qiantang and its seawall, the Sun family of Fuchun, Lingyin temple (326/328, by tradition), Ge Hong on Gushan, Six Dynasties Qiantang | 30 | ~40 |
| `589_906` | the Sui prefecture and Yang Su's wall (591), the Jiangnan canal reaches Hangzhou (610), Tang Hangzhou, Li Mi's six wells (781), Bai Juyi as prefect and the Bai dike (822–824), Huang Chao's raid, Qian Liu's rise and the Luocheng wall (890–893) | 45 | ~65 |
| `907_1126` | Wuyue: the seawall (910), the city grown, Jingci (954), Liuhe (970) and Leifeng (975) pagodas, the Wuyue sutras, Yongming Yanshou; the submission to Song (978), the maritime trade office, Shen Kuo of Qiantang, Su Shi's two terms and the Su causeway (1090), Fang La (1120) | 45 | ~95 |
| `1127_1275` | Lin'an: the Jin sack, the temporary and formal capital, the imperial city on Fenghuang Hill, the Imperial Academy, Yue Fei, the fires, the Guan kilns, the Five Mountains Chan temples, the painting academy (Ma Yuan, Xia Gui), the Ten Scenes of West Lake, the bookshops, Daoji (Ji Gong), Wu Zimu's Mengliang lu (1274) | 45 | ~120 |
| `1276_1860` | Bayan's entry, the walls razed, Marco Polo, Odoric and Ibn Battuta's Khansa, Zhang Shicheng's walls, Yu Qian of Qiantang, Yang Mengying's dredging (1508), the wokou raids, the Jesuit church (1661), the Manchu garrison, the southern tours (OUT) and the West Lake palace, the Wenlan Pavilion, Ruan Yuan's Gujing Jingshe (1801), the 1860 Taiping raid (edge) | 45 | ~110 |
| `1861_1948` | the Taiping capture and recapture, Hu Xueyan's Huqingyu Tang (1874), Ding Bing's Wenlan restoration, the Qiushi Academy (1897), the Japanese concession (1896), the Xiling Seal Society (1904), the Shanghai–Hangzhou railway (1909), 1911, the walls and garrison razed (1913), the Leifeng collapse (1924), the 1929 Exposition, Jianqiao and the aviation school (1932), the Qiantang River Bridge (1937), the Japanese occupation, 1945 | 45 | ~170 |
| `1949_present` | the PLA entry, the Xin'an river dam and Qiandao Lake (1959), Hangzhou Steel, the Cultural Revolution, the 1994 incident, Alibaba (1999), the Xiaoshan airport (2000), the new Leifeng pagoda (2002), the Metro (2012), the UNESCO listings of West Lake (2011), the Grand Canal (2014) and Liangzhu (2019), the G20 (2016), the Asian Games (2023), the AI and robot firms (DeepSeek, Unitree) | 45 | ~200 |

Expected cards are a guide, not a target. Lin'an is the Southern Song capital: the world grid holds the move of
the court, the 1276 fall and Marco Polo's Quinsai, and the OUT rule takes the court: a thin `1127_1275` is
correct; do not pad it.

### Hong Kong (2026-12-03)

Area: the Hong Kong SAR as decided (Hong Kong Island with Central and Victoria, Possession Point, Admiralty, Wan
Chai, Causeway Bay, Happy Valley, the Peak, Pok Fu Lam, Aberdeen, Stanley; Kowloon with Tsim Sha Tsui, Yau Ma
Tei, Mong Kok, Sham Shui Po, Shek Kip Mei, the Kowloon Walled City, Kai Tak, Lei Cheng Uk, Sung Wong Toi; the
New Territories with Sha Tin, Tsuen Wan, Tuen Mun, Yuen Long, Kam Tin and its walled villages, Tai Po, Sai Kung,
Lei Yue Mun, Joss House Bay; Lantau with Tung Chung fort, Tai O, Po Lin and the Big Buddha, Chek Lap Kok
airport; Lamma, Cheung Chau, Tung Lung Chau; Victoria Harbour, the Shing Mun and Tolo channels). Macau,
Shenzhen (Nantou, the Xin'an county seat; Shekou), the Humen (Bocca Tigris) forts and Guangzhou are OUT.
Region: east_asia.

- Dates: Chinese lunisolar and reign-era dates per policy.md before 1841; check 11th- and 12th-month events at
  the 1840/1841 edge. Disputed: Sung Wong Toi and the last Song emperors in Kowloon (1277–1278), the site of
  Tamão (Tuen Mun or Lintin) and Jorge Álvares's landing (1513), the founding years of the Tang clan villages:
  write the source's year and mark it `disputed`. Prehistoric sites (Sham Wan, Chung Hom Wan) use calibrated
  dates. Edge events: the Convention of Chuenpi (20 January 1841) and the landing at Possession Point (26
  January 1841); the Japanese attack (8 December 1941) and the surrender (25 December 1941), both in
  `1941_1966`; the 1967 riots (from May 1967); the handover at midnight 30 June/1 July 1997.
- The OUT rule: before 1841 the Xin'an county and Guangdong governments sat outside the area: their acts are OUT
  unless Hong Kong is the subject. The colonial government (1841–1997) is a city government: its laws, governors
  and Legislative Council are IN, except the governor's acts as Superintendent of Trade for all British trade in
  China (1843–1859) and the China Station's acts for the fleet. The cessions and leases (1842, 1860, 1898), the
  Joint Declaration (1984) and the Basic Law (1990) have Hong Kong as subject: IN. The SAR government's acts are
  IN; acts of the central government in Beijing are OUT unless Hong Kong is the subject (the 2020 National
  Security Law is IN).
- Main stage (IN as cards): the Battle of Kowloon (4 September 1839), the landing at Possession Point (1841),
  the 1857 Esing bakery poisoning, the 1894 plague, the 1899 Six-Day War in the New Territories, the 1922
  seamen's strike, the 1925–1926 Canton–Hong Kong strike, the battle of Hong Kong and Black Christmas (1941),
  the 1953 Shek Kip Mei fire, the 1956 Double Ten riots, the 1966 Star Ferry riots, the 1967 riots, the 1972
  landslides (Po Shan, Sau Mau Ping), the 1989 rallies and the Victoria Park vigils, the 1997 handover
  ceremony, SARS (2003) and the 1 July 2003 march, the 2014 Umbrella Movement, the 2019–2020 protests and the
  Polytechnic siege, the 2021 closure of Apple Daily, the 2024 Article 23 law, the Wang Fuk Court fire in Tai
  Po (November 2025).
- International congresses and games held in the area are IN as city events (the 1997 IMF/World Bank meetings,
  the 2005 WTO ministerial, the 2008 Olympic equestrian events at Sha Tin, the 2009 East Asian Games, the
  Hong Kong Sevens from 1976, Art Basel Hong Kong from 2013, the 2025 National Games events in the city).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1841` | Neolithic Sham Wan and Chung Hom Wan, the Bronze Age rock carvings (Big Wave Bay, Tung Lung Chau), the Lei Cheng Uk Han tomb, the Tang Tuen Mun garrison (736), the Song salt fields, the Joss House Bay Tin Hau inscription (1274), Sung Wong Toi, the Tang clan at Kam Tin and Kat Hing Wai, the Portuguese at Tamão (1513) and the battle of Tunmen (1521), the Great Clearance (1662–1669), the Tung Lung and Tung Chung forts, Cheung Po Tsai, the 1839 battle | 30 | ~45 |
| `1841_1940` | Possession Point, the cessions (1842, 1860) and the New Territories lease (1898), Queen's Road, the Central market, the Hongkong and Shanghai Bank (1865), the Tung Wah Hospital (1870), the 1874 typhoon, the Peak Tram (1888), the 1894 plague, the Kowloon–Canton railway (1910), the University (1911), the trams (1904), the 1922 and 1925 strikes, the Kowloon Walled City, the Peninsula Hotel (1928), the 1937 typhoon | 45 | ~210 |
| `1941_1966` | the battle and the occupation, the Stanley camp, the 1945 return, the 1949–1950 refugees, the Shek Kip Mei fire and the resettlement estates, the 1956 riots, the Plover Cove and Shek Pik reservoirs, the 1963 water rationing, City Hall (1962), the Kai Tak runway, the Star Ferry riots | 45 | ~160 |
| `1967_1996` | the 1967 riots, the Cross-Harbour Tunnel (1972), the 1972 landslides, the ICAC (1974), the MTR (1979), the Hong Kong Sevens, the Joint Declaration (1984), the HSBC building (1985) and the Bank of China tower (1990), the Big Buddha (1993), the Basic Law, the 1989 rallies, the Vietnamese boat people camps, the Walled City demolition (1993–1994), the Tsing Ma bridge | 45 | ~190 |
| `1997_present` | the handover, the 1997–1998 bird flu, Chek Lap Kok (1998), SARS and the 2003 march, the 2005 WTO meeting, Disneyland (2005), the 2008 equestrian events, the 2014 and 2019 protests, the Hong Kong–Zhuhai–Macau bridge and the high-speed rail (2018), the 2020 law, the M+ museum (2021), the Kai Tak sports park (2025), the 2025 Tai Po fire | 45 | ~210 |

Expected cards are a guide, not a target. Hong Kong was a city-colony and is a city SAR: most of its government
acts are IN (like Singapore), so the modern eras are dense; acts of London and Beijing stay OUT unless Hong Kong
is the subject.

### Kathmandu (2026-12-03)

Area: the whole Kathmandu Valley as decided: Kathmandu (Hanuman Dhoka and the Durbar Square, Kasthamandap,
the Kumari Ghar, Asan, Indra Chowk, Thamel, Rani Pokhari, Tundikhel, Dharahara and Sundhara, Narayanhiti palace,
Singha Durbar, Thapathali, Teku, Budhanilkantha, Tribhuvan airport, Hadigaon), Patan/Lalitpur (the Durbar Square,
Krishna Mandir, the Golden Temple, Mahabouddha, the four Ashoka stupas, Bungamati), Bhaktapur (the Durbar
Square, the 55-window palace, Nyatapola, Thimi), Kirtipur, Swayambhunath, Boudhanath, Pashupatinath on the
Bagmati, Changu Narayan, Sankhu, Chobhar gorge, Pharping and Dakshinkali; the Bagmati and Vishnumati rivers.
Banepa, Dhulikhel and Panauti (beyond the rim), Nuwakot, Gorkha, Sindhuli, Lumbini and Janakpur are OUT.
Region: south_asia.

- Dates: Licchavi inscriptions use the Saka era and then the Manadeva/Amshuvarman era (from 576): convert per
  source (the Changu Narayan pillar, Samvat 386 = 464 CE). Nepal Sambat starts 20 October 879: NS + 879/880 =
  CE. Vikram Samvat (official from 1901): VS − 57/56 = CE, the year starts mid-April. Chronicle dates (the
  Gopalaraja Vamshavali, the later vamshavalis) for the Kirata and Gopala kings and Manjushri draining the lake
  are legendary: OUT. Traditional or disputed: Ashoka's visit and the Patan stupas, the founding of
  Swayambhu and Boudha, Gunakamadeva founding Kantipur, the age of Kasthamandap (radiocarbon after 2015 gives
  the 7th century): mark `disputed`. Edge events: Yaksha Malla's death and the partition (1480/1482); Kirtipur
  falls (1767) and Kathmandu falls at Indra Jatra (25 September 1768), Patan (6 October 1768) and Bhaktapur
  (November 1769); the Kot massacre (14–15 September 1846); Tribhuvan's flight (6 November 1950) and return
  (18 February 1951); the republic (28 May 2008).
- The OUT rule covers each court and government seated in the area: the Licchavi and Thakuri kings (Managriha,
  Kailashkut), the unified Malla court before 1482, the Shah kings (from 1768), the Rana prime ministers
  (1846–1951) and the governments, parliaments and constituent assemblies of Nepal: laws for the kingdom (the
  1854 Muluki Ain), wars fought elsewhere (1814–1816, the Tibet wars), treaties (Sugauli), coronations,
  national elections and constitutions. A ruler's palace, temple, tank, water spout, school, hospital, road,
  city law or quake relief is IN. The three Malla kingdoms (1482–1769) are valley city-states: their acts
  in the valley are IN (city-state rule), their acts beyond it (the Tibet trade treaties) OUT.
- Main stage (IN as cards): Shamsuddin Ilyas's raid (1349), the sieges of Kirtipur (1757, 1764, 1767), the
  Gorkha capture of the three cities (1768–1769), the murder of Rana Bahadur Shah (1806), the Kot (1846) and
  Bhandarkhal (1846) massacres, Bhimsen Thapa's fall and death in prison (1837–1839, unsure: list), the 1833 and
  1934 earthquakes, the martyrs' executions (1941: Shukraraj Shastri at Teku, Dharmabhakta, Gangalal, Dasharath
  Chand), Tribhuvan's flight to the Indian embassy (1950) and return (1951), the 1960 royal coup (unsure: list),
  the 1988 stadium disaster, the 1990 Jana Andolan and the 6 April shootings, the 2001 royal massacre, the 2006
  Jana Andolan II, the 2015 earthquake and the Dharahara collapse, the 2018 and 2024 airport crashes, the Gen Z
  protests and the burning of Singha Durbar and the parliament (8–9 September 2025).
- International congresses and games held in the area are IN as city events (the 1956 World Fellowship of
  Buddhists conference, the 1984 and 2019 South Asian Games, the SAARC summits of 1987, 2002 and 2014, the
  SAARC secretariat from 1987).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre879` | the lake-bed and early finds, the Licchavi inscriptions (Manadeva's pillar, 464), Changu Narayan, Swayambhu and Boudha by tradition, Pashupatinath, the Budhanilkantha Vishnu, Amshuvarman's Kailashkut (c. 605–621), the water spouts (Manga Hiti, 570), Wang Xuance's mission (647/648), Narendradeva, the Hadigaon palace site, Kasthamandap's dating | 35 | ~55 |
| `879_1481` | Nepal Sambat, the Thakuri kings, Kantipur by tradition, Atisha at Tham Bahil (c. 1041), the Khasa raids (1288 onward), Arniko leaves for Tibet and the Yuan court (1260), the 1255 earthquake, Shamsuddin Ilyas's raid (1349), Jayasthiti Malla's reforms (1382–1395), the Gopalaraja Vamshavali, Yaksha Malla's Bhaktapur and the partition | 45 | ~90 |
| `1482_1767` | the three kingdoms, Ratna Malla in Kathmandu (1484), Siddhinarasimha's Krishna Mandir (1637), Pratap Malla's inscription (1654), Rani Pokhari (1670) and the Hanuman statue (1672), Bhupatindra's palace and Nyatapola (1702), the Capuchins (from 1715), the Kumari Ghar (1757), the Gorkha blockade and the Kirtipur sieges | 45 | ~130 |
| `1768_1845` | the Gorkha conquest, the Capuchins expelled (1769), the Basantapur tower (1770), Kathmandu as Gorkha capital, the Kirkpatrick mission (1793, OUT), the British Residency and Brian Hodgson, Rana Bahadur's murder (1806), Bhimsen Thapa's Dharahara and Sundhara (1832), the 1833 earthquake, Bhimsen's fall | 45 | ~95 |
| `1846_1950` | the Kot and Bhandarkhal massacres, Thapathali Durbar, Durbar High School (1854), Bir Hospital (1889/1890), the Bir Dhara water supply (1891), Singha Durbar (1903/1908), the Pharping hydro plant (1911), Tri-Chandra College (1918), the ropeway (1927), the 1934 earthquake and New Road, the 1941 martyrs, the 1950 flight | 45 | ~150 |
| `1951_2007` | Tribhuvan's return, the Gauchar airport and Tribhuvan airport, the Royal Hotel (1954), Tribhuvan University (1959), the 1960 coup, Freak Street, the trolleybus (1975–2009), the Bhaktapur Development Project (1974), the 1979 UNESCO listing, the 1988 disaster, 1990, the 2001 massacre, the Melamchi project, 2006 | 45 | ~160 |
| `2008_present` | the republic and the Narayanhiti museum (2009), the 2014 SAARC summit, the 2015 earthquake and the rebuilding (the new Dharahara, 2021), the 2018 US-Bangla crash, the 2019 South Asian Games, Melamchi water (2021), Mayor Balen Shah (2022), the 2024 Saurya crash, the 2025 Gen Z protests | 45 | ~150 |

Expected cards are a guide, not a target. Kathmandu has been a capital from the Licchavis to now: the world grid
holds the unification, the Rana years, 1951, 2001 and 2008, and the OUT rule takes the court. Many early dates
are chronicle traditions: mark them `disputed` and do not pad.

### Yangon (2026-12-03)

Area: Yangon city as decided (the Shwedagon on Singuttara Hill, the Sule and Botataung pagodas, the downtown grid
with the Strand, the Secretariat, City Hall, the High Court and Bogyoke (Scott) Market, Maha Bandula Park, the
Kaba Aye pagoda and the Maha Pasana cave, Chauk Htat Gyi, Kandawgyi and Inya lakes, the Martyrs' Mausoleum,
Yangon University, the Hledan and Kamayut quarters, Insein and its prison, Mingaladon and the airport, the
Okkalapa, Thaketa and Dagon new towns, Hlaing Tharyar, Shwepyitha, the Yangon (Hlaing) and Bago (Pazundaung)
rivers) plus Thanlyin (Syriam: de Brito's fort, the Kyaikkhauk pagoda, the refinery, the Thilawa port and
special economic zone) and Dala. Bago (Pegu), Twante, Naypyidaw and the Irrawaddy delta are OUT. Region:
southeast_asia.

- Dates: Burmese era (Kawza Thekkayit) years per policy.md: ME + 638/639 = CE; check events in the Burmese
  months around the 1754/1755 and 1851/1852 edges. Mon and Burmese chronicle dates before 1500 are `low` or
  `disputed`; the Shwedagon founding by Tapussa and Bhallika is legendary: OUT. Disputed: Shin Sawbu's move to
  Dagon and her gold leaf (1450s/1460s). Edge events: Alaungpaya takes Dagon and names it Yangon (May 1755);
  Syriam falls (July 1756, in `1755_1851`); the British capture (April 1852); the Japanese entry (8 March
  1942); the coup (2 March 1962); the move to Naypyidaw (6 November 2005, era `1962_2005`) and its naming
  (27 March 2006, edge).
- The OUT rule covers each government seated in the area: the province of British Burma (from 1862), Burma
  as a province of British India (1886–1937) and as a separate colony (1937–1948), Ba Maw's State of Burma
  (1943–1945), the Union of Burma and its military governments (1948–2005): laws for the country, national
  elections, wars fought elsewhere, treaties, party congresses. A government's secretariat, court, prison,
  port, railway, school, hospital, city law or fire relief is IN. Before 1852 the Hanthawaddy and Konbaung
  courts sat outside the area (Pegu, Ava, Amarapura): their acts are OUT unless the city is the subject;
  their governors' works in the city are IN. Filipe de Brito's Syriam (1599–1613) is a city government: IN.
  The Rangoon municipality (1874), the Corporation (1922) and the YCDC are IN.
- Main stage (IN as cards): Anaukpetlun's siege of Syriam and de Brito's execution (1613), Alaungpaya's capture
  of Dagon (1755) and the siege of Syriam (1756), the British capture of 1824 and the Shwedagon occupation, the
  1852 capture, the 1920 university strike, the 1930 Indian–Burmese riots, the 1936 student strike, the 1938
  march and Bo Aung Kyaw's death, the Japanese bombing (23 December 1941), the 1945 recapture, Aung San's
  assassination at the Secretariat (19 July 1947), the independence ceremony (4 January 1948, unsure: list),
  the battle of Insein (1949), the 1962 coup and the Student Union demolition (7–8 July 1962), the U Thant
  funeral crisis (1974), the Martyrs' Mausoleum bombing (9 October 1983), the 8888 uprising and Aung San Suu
  Kyi's Shwedagon speech (26 August 1988), her house arrest on University Avenue (unsure: list), the 1996
  student protests, the 2005 bombings, the Saffron Revolution (2007), Cyclone Nargis (2008), the 2021 coup
  protests and the Hlaing Tharyar massacre (14 March 2021), the 2022 executions in Insein (unsure: list).
- International congresses and games held in the area are IN as city events (the 1953 Asian Socialist
  Conference, the Sixth Buddhist Council at Kaba Aye (1954–1956), the SEAP Games of 1961 and 1969).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1755` | the Mon Dagon and the Shwedagon, Binnya U and the early raisings, Shin Sawbu, Dhammazedi's great bell and inscriptions (1484–1485), Syriam and the Kyaikkhauk pagoda, the Portuguese and de Brito (1599–1613), the bell lost in the river (1608), the Dutch and English factories at Syriam (1627, 1647), the French yard, the Restored Hanthawaddy | 30 | ~45 |
| `1755_1851` | the founding of Yangon, the siege of Syriam, the 1768 earthquake and Hsinbyushin's hti (1774), Singu's bell (1779), the Konbaung governors, the Armenian and Muslim traders, Judson's mission (1813), the 1824 capture and the Shwedagon fort, Tharrawaddy's new town (1841), the fires | 45 | ~85 |
| `1852_1941` | the 1852 capture, the Fraser grid, the municipality (1874), Rangoon College (1878) and University (1920), the railway (1877), Insein prison (1871), the tramways (1884), the Syriam refinery, the Secretariat (1889–1905), the Strand (1901), the High Court (1911), the General Hospital, Scott Market (1926), City Hall (1936), the strikes and riots, the 1941 bombing | 45 | ~200 |
| `1942_1961` | the Japanese occupation and the Allied raids, the 1945 recapture, Aung San's assassination, independence, Insein (1949), the Asian Socialist Conference, Kaba Aye and the Sixth Council, the caretaker government's satellite towns (1958–1960), the Inya Lake Hotel, the 1961 SEAP Games | 45 | ~150 |
| `1962_2005` | the coup, the Student Union demolition, the U Thant crisis, the Karaweik (1974), the 1983 bombing, 8888, the English name Yangon (1989), the forced moves to the new towns, the 1996 protests, the 2005 bombings, the move to Naypyidaw | 45 | ~160 |
| `2006_present` | the capital gone, the Saffron Revolution, Nargis, Aung San Suu Kyi's release (2010), Thilawa (2015), the Yangon Bus Service (2017), the Circular Railway upgrade, the 2021 protests and Hlaing Tharyar, the 2022 executions, the 2025 earthquake (unsure: list) | 45 | ~140 |

Expected cards are a guide, not a target. Yangon was the capital from 1852 to 2005: the world grid holds 1824,
1852, the 1947 assassination, independence, 8888, Nargis and the 2021 coup, and the OUT rule takes the national
governments; English-language sources are thin after 1962: do not pad.

### Melbourne (2026-12-03)

Area: Greater Melbourne as decided, all 31 LGAs (the Hoddle Grid with Collins, Bourke and Swanston Streets,
Flinders Street station, the Town Hall, the State Library, Parliament House on Spring Street, the Old Melbourne
Gaol, St Paul's and St Patrick's cathedrals; the Yarra and Maribyrnong rivers; Southbank with the Arts Centre,
Docklands, Port Melbourne, Williamstown; the Kings Domain with the Shrine and Government House, the Royal
Botanic Gardens, Carlton with the Royal Exhibition Building and the University, Fitzroy, Collingwood, Richmond,
the MCG and Yarra Park, Melbourne Park, Albert Park, Flemington racecourse, St Kilda with Luna Park, Brighton,
Footscray, Heidelberg, Coburg with Pentridge, Keilor, Sunbury with Rupertswood, Werribee, Tullamarine and
Essendon airports, the Dandenong Ranges with Puffing Billy, the Mornington Peninsula with Point Nepean,
Sorrento and Portsea, Nillumbik with St Andrews and Strathewen, Healesville). Geelong, the Bellarine Peninsula
(Queenscliff), Ballarat (Eureka), Bendigo, Hanging Rock and the Macedon Ranges, Kinglake and Marysville,
Phillip Island and Gippsland are OUT. Region: oceania.

- Dates: Kulin (Wurundjeri, Bunurong, Wathaurong) occupation and the Keilor finds use calibrated dates or
  `years_ago`; the Keilor dates are `disputed`. Port Phillip filling with the sea (c. 8,000–10,000 years ago)
  uses `years_ago`. Disputed: the founding date (Batman's treaty 6 June 1835, Fawkner's party lands 30 August
  1835) and the naming (Bourke, March–April 1837). Edge events: Batman's treaty (1835) and Bourke's
  proclamation voiding it (26 August 1835); separation from New South Wales (1 July 1851) and the gold news
  (July–August 1851); the federal parliament opens in the Royal Exhibition Building (9 May 1901, OUT) and
  leaves for Canberra (9 May 1927, OUT, the era break); the Olympics (22 November – 8 December 1956); Moomba
  (1955, in `1928_1955`).
- The OUT rule covers each government seated in the area: the Port Phillip District superintendent (La Trobe,
  1839–1851), the Colony of Victoria (1851–1900) and the State of Victoria (from 1901), and the Commonwealth
  while seated in Melbourne (1901–1927): district-, colony-, state- and Commonwealth-wide laws (the 1901
  Immigration Restriction Act), elections, premiers, cabinets, governors' and Governors-General's acts, wars
  fought elsewhere. A government's parliament house, government house, gaol, railway, water supply, school,
  hospital, city law or fire relief is IN. The Melbourne City Council (town 1842, city 1847), the other
  councils and the Melbourne and Metropolitan Board of Works (1891) are IN. The Eureka Stockade and the
  Ballarat events are OUT (area); the 1855 Eureka treason trials in Melbourne are unsure: list.
- Main stage (IN as cards): Batman's treaty (1835), the public hanging of Tunnerminnerwait and Maulboyheenner
  (20 January 1842), the eight-hour day march (21 April 1856), Burke and Wills leave Royal Park (20 August
  1860), Ned Kelly hanged at the Old Melbourne Gaol (11 November 1880), the 1890s bank crash (1893), the 1919
  influenza, the police strike and riots (November 1923), MacArthur's headquarters (1942, unsure: list), the
  Leonski "Brownout" murders (1942), the West Gate Bridge collapse (15 October 1970), Ash Wednesday in the
  Dandenongs (1983), the Russell Street bombing (1986), the Hoddle Street and Queen Street massacres (1987),
  the S11 protests (2000), Black Saturday in Nillumbik (2009, unsure: list), the thunderstorm asthma event
  (2016), the Bourke Street attacks (2017, 2018), the COVID-19 lockdowns (2020–2021).
- International congresses and games held in the area are IN as city events (the 1880 and 1888 International
  Exhibitions, the Melbourne Cup from 1861, the first Test match (March 1877), the 1934 MacRobertson Air Race
  finish, the 1956 Olympics, the 2006 Commonwealth Games, the Australian Open (from 1905 in the city; Melbourne
  Park from 1988), the Australian Grand Prix at Albert Park from 1996, the 2000 World Economic Forum meeting,
  the 2006 G20 finance ministers' meeting, the 2009 Parliament of the World's Religions, the AIDS 2014
  conference, the 1992 and 2015 Cricket World Cup finals at the MCG).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1835` | the Keilor finds, the Kulin nations and their country, the flooding of Port Phillip, the stone and eel works, the Lady Nelson's entry (February 1802) and Flinders (April 1802), Collins's Sorrento settlement (1803–1804), William Buckley's escape (1803), the sealers and whalers, Batman's arrival (edge) | 25 | ~25 |
| `1835_1850` | Batman's treaty and its voiding, Fawkner's party, Lonsdale (1836), Bourke's visit and the Hoddle Grid (1837), the first land sales, Fawkner's newspaper (1838), La Trobe (1839), the Aboriginal protectorate and the Merri Creek school, the 1842 hanging, the town (1842) and city (1847), St James's church, the Melbourne Hospital (1848), the first Princes Bridge (1850), the separation news (November 1850) | 45 | ~75 |
| `1851_1900` | the gold rush population, the University (1853) and Public Library (1856), the Melbourne–Sandridge railway (1854), the MCG (1853), the first football match (1858), the eight-hour day, Burke and Wills, the Melbourne Cup, the Kelly hanging, the Royal Exhibition Building and the exhibitions, the cable trams (1885), the land boom and the 1893 crash, the Heidelberg School (9 by 5 exhibition, 1889), the MMBW sewerage (1897), Parliament House, St Paul's (1891) | 45 | ~220 |
| `1901_1927` | the federal capital years (OUT), Flinders Street station (1910), the Royal Park zoo, Luna Park (1912), the first Australasian Championships (1905), the electric trains (1919), the 1919 influenza, the 1923 police strike, the Shrine competition, the Capitol Theatre (1924), the Squizzy Taylor era (1927) | 45 | ~150 |
| `1928_1955` | the Depression, Phar Lap (1930), the Manchester Unity building (1932), the Shrine (1934) and the centenary, the air race, the Housing Commission (1938), the wartime city and the US forces, the Leonski murders, the post-war migrant hostels, the Olympic works, Moomba (1955) | 45 | ~150 |
| `1956_present` | the Olympics, television (1956), the Myer Music Bowl (1959), the West Gate collapse, Tullamarine (1970), the City Loop (1981–1985), the Arts Centre (1984), the 1986 and 1987 attacks, Melbourne Park (1988), Crown (1994), the Grand Prix (1996), Federation Square (2002), the Commonwealth Games, Black Saturday, the 2017 attack, the lockdowns, the Metro Tunnel (2025) | 45 | ~220 |

Expected cards are a guide, not a target. Melbourne was a colonial and state capital and, from 1901 to 1927, the
federal seat: acts of those governments are OUT; Kulin dates before 1835 are thin and often `years_ago`.

### Warsaw (2026-12-19)

Area: the capital city as decided: the Old Town and the Royal Castle, the New Town, Krakowskie Przedmieście and
the Royal Route, Praga on the right bank, Wilanów, Łazienki, Ujazdów, Żoliborz with the Citadel, Wola,
Muranów with the ghetto, Mokotów, Ochota, Śródmieście, Bielany, Okęcie airport, the Vistula bridges. Modlin,
Grodzisk, Pruszków camp (Dulag 121) and Treblinka are OUT (deportations from the city are IN, the camp is OUT).
Region: eastern_europe.

- Dates: early Warsaw is thin; the first mention (c. 1300/1313), the Masovian dukes' castle and town rights
  (before 1300, by tradition) are `disputed` where sources differ. Edge events: Sigismund III's court moves from
  Kraków (1596, the move runs to 1611: card the year the source gives); the third partition (1795) and the
  Prussians take the city (January 1796); the Germans enter (5 August 1915); the siege and surrender (27–28
  September 1939); the liberation (17 January 1945); the round table (February–April 1989) and the first freely
  chosen mayor (1990).
- The OUT rule covers each court and government seated in the city: the Masovian dukes' acts for the duchy, the
  royal court and the Sejm of the Commonwealth (from 1596; elections at Wola are IN as city events), the Duchy of
  Warsaw and Congress Poland governments, the Second Republic, the communist state and the Third Republic: laws
  for the nation (the 3 May Constitution's text, land reform), wars fought elsewhere, national elections. The
  Sejm's buildings, the royal elections held at Wola, the 3 May 1791 vote in the Castle (a scene in the city),
  palaces, churches, bridges, the university, city laws and fires are IN. Partition rulers (Prussia 1796–1806,
  Russia 1815–1915): their acts in the city (the Citadel, the closure of the university) are IN.
- Main stage (IN as cards): the Swedish sieges (1655–1656), the Kościuszko Uprising in the city (April 1794) and
  the Praga massacre (4 November 1794), the November Uprising night (29 November 1830) and the fall (September
  1831), the 1861 shootings and the 1863 uprising in the city, the 1905 revolution and the Grzybów protest, the
  1920 Battle of Warsaw (Radzymin, Ossów), Narutowicz's assassination at the Zachęta (16 December 1922), the May
  Coup (1926), the 1939 siege, the ghetto (1940) and the Great Deportation (1942), the Ghetto Uprising (19 April
  1943), the Warsaw Uprising (1 August 1944) and the Wola massacre, the planned razing, Gomułka's speech at
  Parade Square (24 October 1956), March 1968 at the university, John Paul II's mass at Victory Square (2 June
  1979), the round table (1989), the 2010 mourning at the Presidential Palace, Euro 2012, the 2015–2023 street
  protests (the black protests 2016, the October 2020 strike).
- International congresses and games held in the area are IN as city events (the Warsaw Pact signing (1955),
  the 1955 World Youth Festival, the UN climate conference COP19 (2013), the 2016 NATO summit; Frontex seated in the city from 2005).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1596` | Bródno and Jazdów, the first mention, the Masovian dukes' castle, St John's, the town walls and the New Town (1408), the Masovian line ends and the crown takes Warsaw (1526), Anna Jagiellon, the Sejm at Warsaw from 1569, the Warsaw Confederation (1573) and the royal elections at Wola, the first bridge (1573) | 30 | ~60 |
| `1596_1794` | the court moves, the Sigismund column (1644), the Swedish sieges, Wilanów (1677), the Saxon kings and the Saxon axis, the Załuski library (1747), the Collegium Nobilium (1740), Stanisław August's Łazienki and the Castle, the National Theatre (1765), the 3 May 1791 vote, the 1794 rising and the Praga massacre | 45 | ~140 |
| `1795_1914` | the Prussian city, the Duchy of Warsaw (1807), Congress Poland, the university (1816), the Grand Theatre (1833), the November Uprising, the Citadel (1832–1834), the Warsaw–Vienna railway (1845), the 1861 shootings and 1863, Lindley's waterworks (1880s), the trams (1866/1908), the Poniatowski bridge, the 1905 revolution, Marie Curie's birth (1867) | 45 | ~170 |
| `1915_1938` | the German occupation, the university reopens (1915), Greater Warsaw (1916), 11 November 1918, the 1920 battle, Narutowicz, the May Coup, Okęcie airport (1934), the Prudential building, Starzyński mayor (1934), the Polish Radio, the cross-city line (1933), Piłsudski's funeral | 45 | ~150 |
| `1939_1945` | the siege and surrender, the occupation and the street round-ups, Palmiry, the ghetto and its deportations, the Ghetto Uprising, Pawiak, the Warsaw Uprising and its massacres, the capitulation (2 October 1944), the razing, liberation | 45 | ~140 |
| `1946_1989` | the Bureau for Reconstruction, the MDM and the Old Town rebuilt (1953), the Palace of Culture (1955), the 1955 festival, October 1956, March 1968, the Castle rebuilt (1971–1984), the Łazienkowska route, the 1979 mass, martial law in the city (1981), Popiełuszko's murder (1984), the round table | 45 | ~150 |
| `1990_present` | the Stock Exchange in the old party building (1991), the metro (1995), the Warsaw Uprising Museum (2004), POLIN (2013), the Copernicus Science Centre (2010), the National Stadium and Euro 2012, the 2010 mourning, the 2016 NATO summit, the black protests, the women's strike (2020), Ukrainian refugees (2022), the metro's second line, Varso Tower (2022) | 45 | ~180 |

Expected cards are a guide, not a target. Warsaw is the seat of the Commonwealth's court and of every Polish
state since: the world grid holds the partitions, the uprisings as national events, the war and 1989; the
city cards are the streets, the buildings, the risings and the massacres.

### Santiago (2026-12-19)

Area: Greater Santiago as decided: the 32 communes of Santiago province (Santiago centre with the Plaza de Armas,
La Moneda, Santa Lucía hill, San Cristóbal hill, Providencia, Las Condes, Ñuñoa, Vitacura, Maipú, Pudahuel,
La Florida, Recoleta, Estación Central, Quinta Normal) + Puente Alto and San Bernardo; the Mapocho river, the
airport. Valparaíso, Viña del Mar, Rancagua and the Cajón del Maipo are OUT.
Region: latin_america.

- Dates: before 1541 there is the Inca outpost (the Mapocho valley, Huelén hill, the Cerro El Plomo child
  burial, c. 1500, `disputed`) and Picunche settlement: mark round dates `disputed` or `years_ago`. Edge events:
  Valdivia founds the city (12 February 1541) and Michimalonco's raid (11 September 1541); the junta (18
  September 1810); the civil war and the battles of Concón and Placilla (August 1891, OUT: Valparaíso; Santiago's
  looting after Placilla is IN); the coup and the bombing of La Moneda (11 September 1973); Aylwin's inauguration
  (11 March 1990, Congress sits at Valparaíso: the La Moneda arrival is the city card).
- The OUT rule covers each government seated in the city: the Spanish governors and the Audiencia (from 1609),
  the juntas, the republic's presidents and ministries; Congress at Santiago to 1973 and at Valparaíso from 1990:
  national laws, constitutions, plebiscites as national acts, wars fought elsewhere (the War of the Pacific).
  Votes held in the city are not cards unless the city is the stage (a rally, a riot). Buildings, the
  university, the cathedral, earthquakes, fires, the canals, city works and city laws are IN.
- Main stage (IN as cards): the 1541 raid, the earthquakes (1575, 1647, 1730, 1822, 1906, 1985, 2010), the
  Cabildo abierto (1810), the Battle of Maipú (5 April 1818), the Cerro Santa Lucía works (1872), the Church of
  the Company fire (8 December 1863), the 1891 looting, the 1905 Red Week, the Seguro Obrero massacre (1938),
  the 1957 riots, the La Moneda bombing (1973), the National Stadium as a camp, the 1983–1986 protest days (the 1986 attack on Pinochet is in the Cajón del Maipo: OUT), the 1987 papal visit, the 2011 student protests, the estallido social (18 October 2019) and the Plaza Italia
  protests, the metro station fires (2019).
- International congresses and games held in the area are IN as city events (the 1962 World Cup final at the
  National Stadium, CEPAL/ECLAC seated in Vitacura from 1948/1966, UNCTAD III (1972), the 2004 APEC summit, the
  2014 South American Games, the 2023 Pan American Games, the 2015 Copa América final).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1541` | the Mapocho valley's first peoples, the Picunche, the Inca road and outpost, Huelén hill, Quilicura, the Cerro El Plomo child, Almagro's march (1536, OUT unless in the valley) | 25 | ~20 |
| `1541_1809` | the founding and the grid, Michimalonco's raid, Inés de Suárez, the cathedral (from 1561), the 1575 and 1647 earthquakes, the Audiencia (1609), San Francisco church (1586), the Tajamares of the Mapocho (1792), the Real Universidad de San Felipe (1747), the Casa de Moneda (1805, Toesca), the Cal y Canto bridge (1782) | 45 | ~90 |
| `1810_1890` | the junta, Rancagua and the reconquest (1814, the city occupied), Chacabuco and the entry (1817), Maipú (1818), the University of Chile (1842), the Instituto Nacional (1813), the Municipal Theatre (1857), the Company fire (1863), the railway to Valparaíso (1863), Vicuña Mackenna's Santa Lucía (1872), the Mapocho canalised (1888), the Central Station | 45 | ~140 |
| `1891_1972` | the civil war and the looting, the electric trams (1900), the Red Week (1905), the 1906 quake, the centenary works (1910: the Fine Arts Museum, the Mapocho station), the Seguro Obrero massacre (1938), the National Stadium (1938), the 1957 riots, the 1962 World Cup, the Torre Entel (1974: next era), UNCTAD III and the Gabriela Mistral building (1972), the metro begins (1969) | 45 | ~170 |
| `1973_1989` | the coup and La Moneda, the stadium camps and Villa Grimaldi, the metro line 1 opens (1975), the papal visit (1987), the 1985 earthquake, the protest days (1983–1986), Rodrigo Rojas burned (1986), the 1988 rally for the No | 45 | ~110 |
| `1990_present` | Aylwin at the National Stadium, the Costanera Norte, the Transantiago (2007), the 2010 earthquake, the Gran Torre Costanera (2014), the 2011 student marches, the estallido and Plaza Italia (2019), the 2023 Pan American Games, the new airport terminal (2022), the 2024 fires (Viña: OUT) | 45 | ~160 |

Expected cards are a guide, not a target. Santiago has been the seat of every Chilean government; the world grid
holds independence, Allende, the coup and the transition as national events. The pre-1541 era is thin.

### Kuala Lumpur (2026-12-19)

Area: the Federal Territory of Kuala Lumpur (the confluence of the Klang and Gombak with Masjid Jamek, Merdeka
Square and the Sultan Abdul Samad building, Petaling Street, Chow Kit, Kampung Baru, Brickfields, Bukit Bintang,
Sentul, Bangsar, Setapak, Cheras, the KLCC with the Petronas towers, Lake Gardens, Sungai Besi airport) +
Putrajaya + the Batu Caves. Klang, Petaling Jaya, Shah Alam, KLIA at Sepang and Genting are OUT.
Region: southeast_asia.

- Dates: before 1857 the valley is thin (Orang Asli settlement, Ampang tin before 1857 by some accounts):
  `disputed` where sources differ. Edge events: Raja Abdullah's miners reach Ampang (1857); the FMS capital
  (1 July 1896); Merdeka at the Stadium Merdeka (31 August 1957); the Petronas towers finished (1998, opened
  1999) and the 1998 Reformasi protests; the Commonwealth Games (September 1998).
- The OUT rule covers each government seated in the city: the Selangor state government (from 1880), the FMS
  Resident-General, the Malayan Union and Federation, the Malaysian federal government and Parliament, the
  King's palace (Istana Negara), and Putrajaya's ministries (from 1999): national laws, elections, the
  emergency as a national act, wars fought elsewhere. Buildings, mosques, temples, floods, fires, riots, the
  railway, city works and the federal territory's own acts (1974) are IN.
- Main stage (IN as cards): the Selangor civil war in the valley (1867–1873) and Yap Ah Loy, the 1881 fire and
  flood, the 1926 flood, the Japanese entry (11 January 1942) and the occupation, the Merdeka declaration at the
  Stadium Merdeka (1957), Malaysia Day at the stadium (16 September 1963), the 13 May 1969 riots, the 1971 flood,
  the 1975 Japanese Red Army AIA siege, the 1998 Reformasi protests, the Bersih rallies (2007, 2011, 2012, 2015,
  2016), the 2018 night of the election, the 2020–2021 lockdowns.
- International congresses and games held in the area are IN as city events (the 1998 Commonwealth Games, the
  SEA Games (1965, 1971, 1977, 1989, 2001, 2017), the ASEAN summits of 1977, 1997, 2005, 2015, 2025, the 2003 OIC
  summit at Putrajaya, the 1975 Hockey World Cup, the F1 races at Sepang are OUT).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1857` | the Orang Asli, the Batu Caves' prehistoric finds, the Gombak and Klang valleys, the Bugis and Mandailing traders, early tin at Ampang (by some accounts) | 25 | ~12 |
| `1857_1895` | Ampang tin and the founding, Yap Ah Loy as Kapitan (1868), the civil war battles in the town (1872–1873), the Selangor capital moves from Klang (1880), Swettenham's brick rule after the 1881 fire, the railway to Klang (1886), the Sri Mahamariamman temple (1873), the Sultan Abdul Samad building (1894–1897), the Batu Caves temple (1891), Lake Gardens (1888) | 45 | ~80 |
| `1896_1956` | the FMS capital, Masjid Jamek (1909), the railway station (1910), the Selangor Club, the 1926 flood, the Japanese occupation, the 1945 return, the Emergency in the city (the Briggs new villages at Jinjang), the Merdeka stadium's building | 45 | ~110 |
| `1957_1997` | Merdeka, the Masjid Negara (1965), Parliament House (1963), Malaysia Day, 13 May 1969, the 1971 flood, the Federal Territory (1974), the AIA siege (1975), the Maybank tower (1988), KL Tower begins, the LRT (1996), Putrajaya begins (1995) | 45 | ~110 |
| `1998_present` | the Petronas towers and the Commonwealth Games, Reformasi, KL Sentral (2001), the government moves to Putrajaya (1999), the monorail (2003), the Bersih rallies, the MRT (2016/17), Exchange 106 (2019), Merdeka 118 (2023), the 2025 ASEAN summit, Jalan Masjid India sinkhole (2024) | 45 | ~120 |

Expected cards are a guide, not a target. Kuala Lumpur is a young city (1857); the world grid holds Merdeka,
Malaysia and 1969 as national events; the pre-1857 era is very thin.

### Dubai (2026-12-19)

Area: the Dubai emirate as decided (Deira, Bur Dubai with Al Fahidi and Shindagha, the Creek, Jumeirah, Al Barsha,
Downtown with the Burj Khalifa, Dubai Marina, the Palm Jumeirah, Jebel Ali, Al Maktoum airport, Dubai airport,
the inland sites Saruq al-Hadid and Al Sufouh). Hatta, Sharjah, Abu Dhabi and the other emirates are OUT.
Region: west_asia.

- Dates: archaeology (Saruq al-Hadid iron working, c. 1300 BCE, Al Sufouh Umm an-Nar tomb, Jumeirah's Abbasid
  site): `years_ago` or `disputed` per the policy. The 1095 Al-Bakri mention and Balbi's 1580 "Dibei" are
  traditional first mentions: card with the source's year. Edge events: the Al Bu Falasah settle Bur Dubai
  under Maktoum bin Butti (1833); the first oil export from Fateh (1969) and the oil find (1966); 2000.
- The OUT rule covers the ruler's court and the UAE federal government acts: the 1820 General Maritime Treaty and
  the 1853 and 1892 treaties (signed with the sheikhs, OUT unless signed in Dubai), the UAE formation (2 December
  1971, signed at Union House in Jumeirah: card the signing as a city event), federal laws, the oil
  concessions as legal acts. The ruler's palaces, the Creek dredging, the souks, the airport, the port, hotels,
  free zones, city laws and Dubai-emirate laws for the city are IN (Dubai is a city-emirate: its own acts IN).
- Main stage (IN as cards): the 1841 smallpox exodus to Deira, the 1894 Deira fire, the 1903 free-port move
  (Lingeh traders arrive), the 1929 coup attempt, the 1938 Majlis movement, the 1940 Deira–Bur Dubai fighting,
  the 1961 MV Dara sinking (off Dubai), hijacked airliners that landed at Dubai airport (only with a source's date),
  the 2010 Mabhouh assassination at a hotel, the 2009 debt crisis, the 2024 floods.
- International congresses and games held in the area are IN as city events (Expo 2020 held 2021–2022, COP28
  (2023), the Dubai Airshow, the World Cup horse race (1996), the Dubai Desert Classic, the IMF/World Bank
  meetings (2003), the World Government Summit).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1833` | Saruq al-Hadid, Al Sufouh, Jumeirah's Abbasid town, the first mentions, the pearling village, the Portuguese and Balbi, the Bani Yas dependency of Abu Dhabi, the 1820 treaty (OUT) | 30 | ~25 |
| `1833_1965` | the Maktoum settle, the 1841 move to Deira, the Al Fahidi fort, Lingeh traders (1902–1904), Bastakiya, the pearling collapse (1930s), the Majlis (1938), the first school Al Ahmadiya (1912), the airstrip (1937 flying boats, airport 1960), the Creek dredging (1959), Al Maktoum bridge (1963), electricity (1961), Sheikh Rashid's rule (1958) | 45 | ~100 |
| `1966_1999` | oil found (1966), Port Rashid (1972), the Union House signing (1971), the World Trade Centre (1979), Jebel Ali port and free zone (1979/1985), Emirates airline (1985), the Dubai Shopping Festival (1996), the Dubai World Cup (1996), Burj al-Arab (1999), the Shindagha tunnel (1975) | 45 | ~90 |
| `2000_present` | Internet City (2000), the Palm (2001), freehold property (2002), the Mall of the Emirates, the Dubai Mall, the debt crisis (2009), the Burj Khalifa (2010), the metro (2009), Al Maktoum airport (2010), Mabhouh (2010), the Museum of the Future (2022), Expo 2020, COP28, the 2024 floods, the Blue Line | 45 | ~140 |

Expected cards are a guide, not a target. Dubai is a city-emirate: the ruler's acts for Dubai are city events;
the UAE federal acts are OUT. The early eras are thin; do not pad.

### Riyadh (2026-12-19)

Area: Riyadh city (the old walled town with the Masmak fort and the Hukm palace, Al-Bathaa, Murabba with the
Murabba palace, Olaya, the Diplomatic Quarter, King Khalid airport, Wadi Hanifa) + Diriyah (at-Turaif, al-Bujairi).
Al-Kharj, Durma and the Najd towns beyond are OUT.
Region: west_asia.

- Dates: Hajr al-Yamama (the pre-Islamic and early Islamic town on the site), the Banu Hanifa: `disputed`
  where sources differ. Diriyah's founding by Mani al-Muraydi (1446/1447) is traditional: `disputed`. Hijri
  dates convert per source. Edge events: the Diriyah pact of Muhammad ibn Saud and Muhammad ibn Abd al-Wahhab
  (1744/1745); the fall of Diriyah to Ibrahim Pasha (September 1818); the Rashidi capture (1891); Ibn Saud
  storms the Masmak (15 January 1902); the ministries move from Jeddah and Mecca (from 1953, finished 1980s).
- The OUT rule covers each court and government seated in the area: the First and Second Saudi states' imams
  (Diriyah, then Riyadh from 1824), the Rashidi governors, Ibn Saud's court and the Kingdom (from 1932), its
  ministries and the Shura council: royal decrees for the realm, national wars and treaties, oil policy,
  the Basic Law. Palaces, mosques, the walls, the Masmak, schools, the university, hospitals, city plans and
  city works are IN. The Diriyah state's acts at Diriyah are IN (city-state rule); its wars beyond Najd OUT.
- Main stage (IN as cards): Ibrahim Pasha's siege of Diriyah (1818), Turki ibn Abdullah takes Riyadh (1824),
  the Masmak raid (1902),  the 1995 car bombing at the US
  military mission, the May 2003 compound bombings, the November 2003 Muhaya bombing, the 2004 attacks, the 2017
  Ritz-Carlton detentions (as a city event: unsure, list), the Houthi missiles on Riyadh (2017–2022).
- International congresses and games held in the area are IN as city events (the GCC summits held in Riyadh,
  the 2017 Arab Islamic American summit, the 2020 G20 summit (virtual: OUT), the Future Investment Initiative
  (2017), Riyadh Season (2019), the 2034 World Cup award (OUT until played), Expo 2030 award (OUT), the 2024
  COP16 desertification conference, the 2025 Esports World Cup).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1744` | Hajr al-Yamama, the Banu Hanifa, Musaylima and the Ridda wars (Yamama: check the place), the Ukhaidirids, the town of Riyadh named, Diriyah founded, at-Turaif | 25 | ~20 |
| `1744_1901` | the pact, the Diriyah state at at-Turaif, the Wahhabi mosques, the siege and fall of Diriyah (1818), Riyadh as capital (1824), the Imam Turki mosque, the Masmak (c. 1865), the Rashidi capture (1891) and the Saud exile | 45 | ~60 |
| `1902_1952` | the Masmak raid, the walls rebuilt, the Murabba palace (1937), the first cars and the telephone, the Kingdom proclaimed (1932, OUT), the Riyadh–Dammam railway (1951) | 45 | ~60 |
| `1953_present` | the ministries move, the walls pulled down (1950s), King Saud University (1957), the Doxiadis master plan (1971), the TV tower, the Diplomatic Quarter (1975–), King Khalid airport (1983), the Kingdom Centre (2002), the Faisaliyah (2000), the 1995 and 2003 bombings, at-Turaif on the UNESCO list (2010), KAFD, the women's driving ban lifted (2018, national: OUT), the Riyadh Metro (2024–2025), Riyadh Season, the Mukaab plan | 45 | ~150 |

Expected cards are a guide, not a target. Riyadh and Diriyah have been the seat of every Saudi state: the world
grid holds the states' rise and fall; the city cards are Diriyah, the Masmak, the city's growth and the attacks.

### Dhaka (2026-12-19)

Area: Dhaka district (Old Dhaka with Sadarghat, Lalbagh fort, the Bara Katra and Chhota Katra, Armanitola,
Shankhari Bazar, Ahsan Manzil, Dhakeshwari temple, Ramna and the Suhrawardy Udyan, Shahbag, the university,
Dhanmondi, Tejgaon, Mirpur, Gulshan, Motijheel, Sher-e-Bangla Nagar with the parliament, the Buriganga) + Savar
(the National Martyrs' Memorial, Rana Plaza) + Sonargaon (Panam Nagar, Goaldi mosque). Narayanganj city,
Gazipur's Tongi and Ashulia's factories (unless in Savar upazila) are OUT.
Region: south_asia.

- Dates: early Dhaka is thin (the Sena, Dhakeshwari by tradition, the 1457 Binat Bibi mosque inscription).
  Sonargaon dates (the Bengal sultans' mint town, Ibn Battuta 1346, Isa Khan) are IN as Sonargaon cards.
  Hijri and Bengali-era dates convert per source. Edge events: Islam Khan makes Dhaka the Mughal capital
  (Jahangirnagar, 1608/1610: card the year the source gives, `disputed` if they differ); the capital moves to
  Murshidabad (1704/1717); the diwani (1765); the partition capital of Eastern Bengal and Assam (16 October
  1905) and its annulment (1911/1912); Pakistan (14 August 1947); the 26 March 1971 declaration and the
  surrender at the Racecourse (16 December 1971).
- The OUT rule covers each court and government seated in the city: the Mughal subahdars at Dhaka (1610–1717:
  their acts in the city IN, their wars elsewhere OUT), the Naib Nazims, the 1905–1911 provincial government,
  East Pakistan's government (1947–1971), the Bangladesh state (from 1971): national laws, elections,
  constitutions, wars fought elsewhere. Forts, mosques, katras, the university, the parliament building, floods,
  fires, collapses, riots, city works and city laws are IN.
- Main stage (IN as cards): the Mughal Lalbagh fort, the 1857 Lalbagh mutiny and the hanging at Bahadur Shah
  Park, the 1906 Muslim League founding at Ahsan Manzil, the Language Movement shootings (21 February 1952), the
  1969 uprising, 7 March 1971 speech at the Racecourse, Operation Searchlight (25–26 March 1971), the
  intellectuals' killing (14 December 1971), the surrender (16 December 1971), the 15 August 1975 assassination
  at Dhanmondi 32, the 3 November 1975 jail killings, the 1990 uprising, the 2004 grenade attack, the 2009 BDR
  mutiny at Pilkhana, the 2010 Nimtali fire, the 2013 Shahbag protests and Rana Plaza (24 April 2013), the 2016
  Holey Artisan attack, the 2019 Chawkbazar fire, the July 2024 uprising and Hasina's flight (5 August 2024),
  the 2025 Milestone school plane crash.
- International congresses and games held in the area are IN as city events (the 1985 SAARC founding summit,
  the 2011 Cricket World Cup opening, the South Asian Games 1985, 1993, 2010; the 2014 World T20).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1608` | Wari-Bateshwar (OUT: Narsingdi), the Senas and Dhakeshwari, Sonargaon as the sultans' capital, Ibn Battuta, the Binat Bibi mosque (1457), the Goaldi mosque (1519), Isa Khan and the Baro-Bhuiyans at Sonargaon, Panam | 30 | ~40 |
| `1608_1764` | Islam Khan and Jahangirnagar, the Bara Katra (1644), Shah Shuja, Mir Jumla, Shaista Khan and the Lalbagh fort (1678), Pari Bibi's tomb (1684), the Chhota Katra (1663), the Armenian church (1781: next era), the capital moves to Murshidabad, the Dutch, French and English factories | 45 | ~80 |
| `1765_1904` | the diwani, the muslin trade's collapse, the Armenian church (1781), Ahsan Manzil (1872), the 1857 mutiny, Dhaka College (1841), the municipality (1864), the 1888 tornado, the 1897 earthquake, the Northbrook Hall (1880), the first waterworks (1878), the railway (1885) | 45 | ~90 |
| `1905_1946` | the partition capital, Curzon Hall (1904), the Muslim League (1906), the annulment, the University of Dhaka (1921), the Dhaka radio (1939), the 1926 and 1941 riots, the 1946 riots | 45 | ~80 |
| `1947_1970` | East Pakistan's capital, the Language Movement (1948, 1952), the Shaheed Minar, the 1964 riots, the 1969 uprising, the parliament complex begun (Kahn, 1961), the Agartala case, the 1970 election rallies | 45 | ~90 |
| `1971_present` | the March 1971 events, Operation Searchlight, the surrender, the Savar memorial (1982), the 1975 killings, the 1988 and 1998 floods, the parliament finished (1982), the 2004 grenade, Pilkhana, Nimtali, Rana Plaza, Shahbag, Holey Artisan, Padma Bridge (OUT: Munshiganj), the metro (2022), the elevated expressway (2023), the July 2024 uprising | 45 | ~200 |

Expected cards are a guide, not a target. Dhaka was the Mughal capital of Bengal (1610–1717), a provincial
capital, then the capital of East Pakistan and Bangladesh: the world grid holds partition, the Language
Movement as a national event, 1971 and 2024; the OUT rule takes the governments.

### Patna (2026-12-19)

Area: Patna district (Pataliputra at Kumhrar and Bulandi Bagh, Agam Kuan, Patna Sahib/Patna City, Danapur, the
Golghar, Bankipur, Gandhi Maidan, the Ganges ghats, Phulwari Sharif, Khuda Bakhsh library) + Vaishali (the
Ashoka pillar at Kolhua, the relic stupa, Basarh) + Nalanda (the Mahavihara at Bargaon). Rajgir, Bodh Gaya,
Hajipur town (unless in Vaishali's Basarh site area) and Sonepur are OUT.
Region: south_asia.

- Dates: Pataliputra's founding by Ajatashatru (Pataligrama fort, c. 490 BCE) and Udayin's move of the capital
  (c. 460 BCE), the Buddha at Vaishali, the Second Buddhist Council at Vaishali (c. 383 BCE): `disputed`.
  Megasthenes' visit (c. 302 BCE), the Third Council at Pataliputra (c. 250 BCE) and Nalanda's founding (c. 427
  CE, Kumaragupta) carry source years. Edge events: Pushyamitra kills Brihadratha (185 BCE); Sher Shah's
  refounding fort (1541); the Battle of Buxar (1764, OUT: Buxar) and the diwani (1765); Bihar and Orissa
  province (22 March 1912); independence (1947).
- The OUT rule covers each court seated in the area: the Magadha kings at Pataliputra (the Nandas, the
  Mauryas, the Shungas, the Guptas when there), the Mughal governors of Bihar (Azimabad), the provincial and
  state governments of Bihar (from 1912): imperial edicts as policy, wars fought elsewhere, laws for the realm
  or state. Palaces, stupas, the Mahavihara, gurdwaras, mosques, the Golghar, councils, massacres, floods,
  fires, riots and city works are IN.
- Main stage (IN as cards): the Third Buddhist Council (c. 250 BCE), the Kharavela raid on Magadha (c. 2nd
  century BCE, `disputed`), the Yavana raid, Faxian's stay (c. 405), Xuanzang at Nalanda (637), Nalanda's
  destruction by Bakhtiyar Khalji (c. 1193/1200), Guru Gobind Singh's birth (1666), the 1763 Patna massacre,
  the 1857 hanging of Pir Ali, the 1942 Quit India shootings at the Secretariat (the seven martyrs, 11 August
  1942), the 1974 JP movement and the Gandhi Maidan rally, the 1975 flood, the 2013 Gandhi Maidan bombings,
  the 2014 Dussehra stampede.
- International congresses and games held in the area are IN as city events (Nalanda University reopened
  (2014) and its campus (2024); Bihar's Kabaddi World Cup 2025 at Rajgir is OUT).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre185bce` | Chirand (OUT: Saran), Pataligrama, the Buddha at Vaishali and Pataligrama, Ajatashatru's fort, the Licchavis of Vaishali, the Second Council, the capital moves, the Nandas, Chandragupta, Megasthenes' city, Kumhrar's pillared hall, Ashoka and the Third Council, the Vaishali pillar | 35 | ~45 |
| `185bce_1540` | Pushyamitra, the Yavana raid, the Kushans, the Guptas' Pataliputra, Faxian, Nalanda's founding and growth, Xuanzang and Yijing, the Palas, Nalanda's sack, the Patna region under the Delhi sultans, the Bengal sultans' Bihar | 45 | ~60 |
| `1541_1764` | Sher Shah's fort and the Sher Shah Suri mosque (1545), Akbar's siege of Patna (1574), Azimabad (1704), Harmandir Patna Sahib, Guru Tegh Bahadur, the Dutch and English factories, the Patna massacre (1763), the Maratha raids (1742–1748) | 45 | ~60 |
| `1765_1911` | the diwani, the Golghar (1786), the Patna Collectorate, Patna College (1863), the Khuda Bakhsh library (1891), the 1857 events, the railway (1862), the Patna School of painting, the 1897 plague, the Bankipur growth | 45 | ~80 |
| `1912_1946` | the provincial capital, the High Court (1916), the Patna University (1917), Patna Museum (1917), the 1934 earthquake, the Secretariat (1917), the Quit India martyrs (1942), the 1946 riots | 45 | ~70 |
| `1947_present` | the martyrs' memorial (1956), the Mahatma Gandhi Setu (1982), the 1974 JP movement, the 1975 flood, the Gandhi Maidan bombings (2013), Nalanda on the UNESCO list (2016), the Bihar Museum (2015), the 2014 stampede, Nalanda University's new campus (2024), the Patna Metro (2025) | 45 | ~110 |

Expected cards are a guide, not a target. Pataliputra was the seat of the Magadha empires; the world grid holds
the Mauryas and Guptas: the OUT rule takes their policy, the city keeps its halls, councils and sacks.

### Houston (2026-12-21)

Area: the City of Houston + Harris County (Downtown and Allen's Landing, Buffalo Bayou, the Fourth and Third Wards,
the Heights, Montrose, Hermann Park and the Museum District, Rice, the Texas Medical Center, the Astrodome, the Ship
Channel, Harrisburg, Pasadena, Deer Park, Baytown, the San Jacinto battlefield, the Johnson Space Center at Clear
Lake, both airports) + Galveston island (the city, the Strand, the port, the seawall). Texas City, Bolivar
Peninsula, Spindletop (Beaumont), Sugar Land and The Woodlands are OUT. Region: north_america.

- Dates: Cabeza de Vaca's landing (November 1528) on Galveston or a nearby island is `disputed` for the place. Edge
  events: Harrisburg burned (April 1836), San Jacinto (21 April 1836) and the Allen brothers' town (August 1836) are
  in `1836_1900`; the Galveston hurricane (8 September 1900) is in `1836_1900`, the rebuilding in `1901_1945`.
- The OUT rule covers the Republic of Texas while Houston was its capital (1837–1839) and Galveston its short seat
  (1836): laws, elections and treaties of the Republic. The arrival and departure of the seat and the capitol
  building are IN. Otherwise only acts for all Texas or the United States are OUT. NASA: decisions and flights are
  OUT unless the event happens at the Houston center (its choice, building, opening, Mission Control's first use).
- Main stage (IN as cards): Harrisburg burned (1836), the Battle of Galveston (1 January 1863), the Juneteenth order
  (19 June 1865), the 1867 yellow fever, the 1900 hurricane, the Camp Logan mutiny and its trials (1917), the 1929
  and 1935 floods, the 1943 Galveston hurricane, the 1960 sit-ins, the TSU police raid (1967), the Joe Campos Torres killing (1977) and
  the Moody Park riot (1978), Tropical Storm Allison (2001), Enron's collapse (2001), Ike (2008), Harvey (2017), the
  2021 freeze in the city, the Astroworld crowd crush (2021), the 2024 derecho and Beryl. The Texas City disaster
  (1947) is OUT (area).
- International congresses and games held in the area are IN (the 1928 Democratic and 1992 Republican conventions,
  the 1990 G7 summit, the Super Bowls, the World Series wins, the 2026 World Cup matches).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1836` | Akokisa and Karankawa sites, Cabeza de Vaca (1528), the Spanish survey and naming of Galveston, Aury (1816) and Laffite (1817–1821) on Galveston, Austin's colonists on Buffalo Bayou and the San Jacinto, Harrisburg (1826), Lynch's ferry | 25 | ~20 |
| `1836_1900` | Harrisburg burned, San Jacinto, the Allen brothers, the capital years, Galveston founded, the first steamers, the railroad at Harrisburg (1850s), cotton, slavery, the Civil War at Galveston, Juneteenth, Freedmen's Town, yellow fever, the Galveston wharves, the Strand and the Bishop's Palace, streetcars, the Heights, the 1900 hurricane | 45 | ~170 |
| `1901_1945` | the Galveston commission, seawall and grade raising, oil companies, Rice (1912), the Ship Channel (1914), Camp Logan, Hermann Park, the Museum of Fine Arts, the 1928 convention, the airport, the floods and flood control, the San Jacinto Monument, the refineries and shipyards, the Medical Center, Galveston's gambling years | 45 | ~150 |
| `1946_present` | the Shamrock Hotel, the Gulf Freeway, the sit-ins and school desegregation, the Astrodome, the space center, the Alley, Jones Hall and Wortham theatres, the Rothko and Menil, the medical firsts, the oil bust, the sports teams, light rail, Allison, Enron, Ike, Harvey, Astroworld, mayors | 45 | ~250 |

Expected cards are a guide, not a target.

### Toronto (2026-12-21)

Area: the City of Toronto as amalgamated in 1998 (old Toronto with the harbour, the St Lawrence Market, Fort York,
Queen's Park, the University, Yorkville, Kensington Market, Chinatown, Cabbagetown, the Distillery District and the
Danforth; the Islands; York, East York, North York with Downsview, Scarborough with the Bluffs and the Rouge,
Etobicoke; the Don and Humber rivers) + Pearson (Malton) airport. Mississauga, Markham, Vaughan and Hamilton are
OUT. Region: north_america.

- Dates: Indigenous village dates are often approximate: follow policy.md. The Toronto Purchase is 1787, redone in
  1805: two events. Edge events: Simcoe chooses the site and names it York (summer 1793) is in `1793_1866`;
  Confederation (1867) is OUT, but Toronto becoming Ontario's seat is a card; Metro Toronto (1 January 1954), the subway
  (30 March 1954) and Hurricane Hazel (15 October 1954) are in `1954_1997`; amalgamation (1 January 1998) is in
  `1998_present`.
- The OUT rule covers each government seated in the city: Upper Canada (from the 1790s to 1841), the Province of
  Canada in its Toronto terms (1849–1851, 1855–1859) and Ontario (from 1867): province-wide laws, elections,
  premiers. Seat arrivals, parliament buildings, prisons, city charters, mayors, Metro and amalgamation acts are IN.
- Main stage (IN as cards): the Battle of York and the burning of the Parliament (April 1813), the second raid (July
  1813), the Types Riot (1826), the cholera (1832, 1834), Mackenzie's rising (1837) and the hangings of Lount and
  Matthews (1838), the fires of 1849 and 1904, the Jubilee riots (1875), the anti-Greek riot (1918), the Christie
  Pits riot (1933), the Noronic fire (1949), Hazel, the bathhouse raids (1981), the Yonge Street riot (1992), SARS
  (2003), the G20 protests (2010), the Yonge Street van attack and the Danforth shooting (2018).
- International congresses and games held in the area are IN (the CNE from 1879, the 1934 centennial, the 1976
  Paralympics, the 1988 G7 summit, World Youth Day, the 2010 G20, the 2015 Pan American Games, the Grey Cups and
  title wins by city teams, the 2026 World Cup matches).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1793` | the first camps and the glacial lake shore, Iroquoian villages, Teiaiagon and Ganatsekwyagon, the Carrying Place, Brûlé (`disputed`), the French posts of 1720 and 1750 (Fort Rouillé, burned 1759), the Mississaugas, the Toronto Purchase (1787) | 25 | ~30 |
| `1793_1866` | York, Yonge Street, the seat of Upper Canada, the first market, the War of 1812, the Bank of Upper Canada, King's College, the City of Toronto (1834) and Mayor Mackenzie, the rebellion, gas and the first railway, St Lawrence Hall, St James and St Michael's cathedrals, the 1849 fire, the asylum, the Irish famine arrivals (1847), the Underground Railroad community, the horse streetcars (1861) | 45 | ~190 |
| `1867_1953` | Eaton's and Simpson's, the CNE, the Parliament (1893) and Old City Hall (1899), annexations, the 1904 fire, the ROM, Casa Loma, Toronto General, the TTC (1921), Union Station, Sunnyside, Maple Leaf Gardens, the harbour works, Christie Pits, Malton airport, the wartime factories, the Noronic, Regent Park | 45 | ~240 |
| `1954_1997` | Metro, the subway lines, Hazel, the expressways and the Spadina fight (1971), New City Hall, Yorkville, Caribana, the CN Tower, the Eaton Centre, the Blue Jays, the bathhouse raids, SkyDome, the Science Centre and the Zoo, York University, the 1992 riot | 45 | ~220 |
| `1998_present` | amalgamation, mayors, SARS, the 2003 blackout, the culture buildings (ROM, AGO, the opera house), the propane explosion (2008), the G20, the UP Express, the 2018 attacks, the Raptors' title (2019), COVID-19, the Eglinton and Finch lines, the 2026 World Cup | 45 | ~180 |

Expected cards are a guide, not a target. Toronto science firsts (insulin, stem cells, AlexNet) are world cards.

### San Francisco (2026-12-21)

Area: the City and County of San Francisco (the Presidio, Mission Dolores, Chinatown, North Beach, the Embarcadero,
the Financial District, the Tenderloin, the Castro, Haight-Ashbury, Golden Gate Park, Hunters Point, Alcatraz,
Treasure and Yerba Buena Islands, the Golden Gate and Bay Bridges) + Oakland + Berkeley. San Francisco airport
(city-owned, in San Mateo County) is IN for its own building and opening. Emeryville, Richmond, Marin with Drake's
landing, Port Chicago, Stanford and Silicon Valley are OUT. Region: north_america.

- Dates: shellmound dates are calibrated or `years_ago` (West Berkeley IN, Emeryville OUT). Edge events: Anza's site
  choice (March 1776), the presidio (17 September 1776) and the mission (first Mass 29 June, dedication October 1776)
  are in `1776_1847`; the renaming of Yerba Buena (January 1847) is in `1776_1847`; the gold news (1848) in
  `1848_1905`; the UN conference and the V-J Day riots (1945) in `1906_1945`.
- The city was never a state or national capital: only acts for all Alta California, California, Mexico or the
  United States are OUT. Treaties and conferences held in the city are IN as meetings (1945, 1951); the terms are OUT.
  University of California discoveries: a card only for a building, founding or event on the Berkeley campus.
- Main stage (IN as cards): the American flag at Yerba Buena (9 July 1846), the great fires of 1849–1851, the
  Committees of Vigilance (1851, 1856), the 1868 earthquake, the 1877 sandlot riots, the plague (1900), the 1906
  earthquake and fire, the graft trials and the 1907 streetcar strike, the Preparedness Day bombing (1916), the
  Berkeley fire (1923), the waterfront and general strike (1934), the removal of Japanese Americans (1942), the
  Oakland general strike (1946), the City Hall HUAC protest (1960), the Free Speech Movement (1964), Compton's
  Cafeteria and Hunters Point (1966), the Black Panthers in Oakland (1966), the Human Be-In and Summer of Love (1967),
  the State College strike, People's Park (1969), the Alcatraz occupation (1969–1971), the Hearst kidnapping (1974),
  Moscone and Milk (1978), White Night (1979), Loma Prieta (1989), the Oakland hills firestorm (1991), 101
  California Street (1993), the 2004 marriages, Oscar Grant (2009), Occupy Oakland (2011), the Ghost Ship fire (2016).
- International congresses and games held in the area are IN (the 1894 Midwinter Fair, the 1915 and 1939 fairs, the
  1920, 1964 and 1984 party conventions, the 2023 APEC summit, title wins by San Francisco and Oakland teams).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1776` | the Ohlone (Yelamu, Huchiun) and the shellmounds, the bay's flooding, Ortega and Portolá (1769), Fages (1772), Rivera (1774), Ayala's San Carlos in the bay (1775) | 25 | ~20 |
| `1776_1847` | the presidio and mission, the mission epidemics and escapes, Vancouver (1792), Rezanov (1806), Kotzebue (1816), the Peralta grant (1820), secularisation, Yerba Buena and Richardson (1835), the Hudson's Bay store, the American flag, the ship Brooklyn (1846), the California Star, the first plans | 45 | ~65 |
| `1848_1905` | the gold rush port, the fires, vigilance, Chinatown, the mint, Oakland (1852), Alcatraz, the university, the railroad at Oakland (1869), cable cars, Golden Gate Park, the Palace Hotel, the sandlot riots, the newspapers, Levi Strauss, Wells Fargo, the Ferry Building, the 1894 fair, the plague | 45 | ~260 |
| `1906_1945` | the earthquake and rebuilding, the graft trials, City Hall (1915), the 1915 fair, the Preparedness bombing, Angel Island only for city events, the Opera House, Hetch Hetchy water, the bridges, the Alcatraz prison (1934), the 1934 strike, the 1939 fair, the wartime shipyards and migration, the UN conference | 45 | ~230 |
| `1946_1979` | the Oakland strike, the 1951 peace conference, the Beats, the freeway revolt, the Giants and Candlestick, the protests, the music halls, the Panthers, Alcatraz, BART (1972), the Transamerica Pyramid, the Oakland Coliseum and teams, the Zodiac and Zebra murders, Jonestown's city links, Moscone and Milk | 45 | ~230 |
| `1980_present` | AIDS and Ward 5B, Loma Prieta, the firestorm, 101 California, the Embarcadero, SFMOMA, the dot-com years, the ballpark (2000), the 2004 marriages, the new Bay Bridge span (2013), Ghost Ship, Salesforce Tower, the companies founded in the city, COVID-19, the teams leaving Oakland, the APEC summit, mayors | 45 | ~230 |

Expected cards are a guide, not a target.

### New Orleans (2026-12-21)

Area (widened by the user 2026-12-21): Orleans Parish (the French Quarter, Tremé, the Marigny and Bywater, the CBD, the
Garden District and Uptown, Mid-City, Bayou St John, Gentilly, Lakeview, the Lower Ninth Ward, New Orleans East, Algiers)
+ Jefferson Parish (Metairie, Kenner with the airport, Gretna, Westwego, Avondale, the Causeway's south end, the Huey P. Long Bridge)
+ the Chalmette battlefield + the river parishes: St Charles and St John the Baptist (the German Coast, Destrehan, the
Whitney, the Bonnet Carré Spillway), St James (Oak Alley, Laura) and Ascension (Donaldsonville, Houmas House)
+ East Baton Rouge Parish (Baton Rouge with both capitols, LSU, Southern University, the refinery).
Port Hudson, Lafayette, Thibodaux, Natchez, the Mississippi mouth and the Gulf Coast are OUT. Region: north_america.
New Orleans stays the main subject: an event in the river parishes or Baton Rouge needs its place in the card text.

- Dates: the founding is 1718 (spring); keep the year of the world card. The seat of Louisiana moves from Biloxi in
  1722 or 1723: use the world year. Edge events: the two transfers in the Cabildo (30 November and 20 December 1803) are
  in `1803_1861`; the Union capture (April–May 1862) is in `1862_1916`; Storyville's closing (November 1917) is in
  `1917_1964`; Hurricane Betsy (September 1965) is in `1965_present`.
- The OUT rule covers each government seated in the city: French and Spanish Louisiana (from the 1720s to 1803), the
  Territory of Orleans (1804–1812) and the State of Louisiana in its New Orleans terms (to 1849, and from the Civil
  War to 1882), and the State of Louisiana in Baton Rouge (from 1849/1850, and again from 1882) and Donaldsonville
  (1830–1831): colony- or state-wide laws, elections, governors' acts, wars elsewhere. Seat arrivals and
  departures, transfers held in the city, the Cabildo's city acts, levees, forts, the city charters and mayors are IN.
- Main stage (IN as cards): the Ulloa expulsion (1768) and O'Reilly's executions (1769), the fires of 1788 and
  1794, the battle (1815), the 1849 and 1927 floods, the yellow fever years (1853, 1878, 1905), Mumford's hanging
  (1862), the 1866 massacre, Liberty Place (1874), the Hennessy murder and lynchings (1890–1891), the 1892 general
  strike, Plessy's arrest (1892; the 1896 ruling is OUT), the Robert Charles riots (1900), the 1929 streetcar
  strike, the school crisis (1960), Betsy, the Howard Johnson's sniper and the UpStairs Lounge fire (1973), Pan Am 759
  (1982), Katrina and Danziger Bridge (2005), the monuments removed (2017), the Hard Rock collapse (2019), Ida
  (2021), the Bourbon Street attack (1 January 2025).
- Main stage outside New Orleans (IN as cards): the Battle of Baton Rouge (1779), the West Florida rebels take the fort
  (1810), the German Coast uprising (1811; world card), the Battle of Baton Rouge (5 August 1862), Donaldsonville
  shelled (1862) and attacked (1863), Huey Long shot in the Capitol (September 1935), the Baton Rouge bus boycott (1953),
  the Southern University shootings (1972), the Luling–Destrehan ferry disaster (1976), the Alton Sterling killing,
  the attack on police and the flood in Baton Rouge (July–August 2016). The secession convention at Baton Rouge
  (January 1861) is IN as a meeting; its act is OUT.
- Jazz and carnival are city subjects: krewe foundings, first parades, clubs, first recordings made in the city.
  Records made elsewhere are OUT. International congresses, fairs and games held in the area are IN (the 1884 and
  1984 fairs, the 1988 Republican convention, the Super Bowls, Jazz Fest).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1718` | the delta land forms, the Tchefuncte-culture sites (Big Oak and Little Oak Islands), the Bayou St John portage, La Salle (1682) and Iberville (1699) on the river at the site, the first Bayou St John land grants (1708), the LSU Campus Mounds (`years_ago`, `disputed`), the red stick of Baton Rouge (1699), the Bayagoula and Houma villages if in the area | 30 | ~20 |
| `1718_1802` | the founding, Pauger's plan, the 1722 hurricane, the first enslaved Africans, the Ursulines, Charity Hospital, the levees, the Spanish years, the 1768 revolt, the Cabildo, the fires, St Louis cemetery, Carondelet's canal, the first theatre and newspaper; the German Coast settlers (1720s), the Acadian Coast (1760s), the Baton Rouge fort (British 1763, Spanish 1779), Destrehan and other early plantation houses | 45 | ~125 |
| `1803_1861` | the transfers, the city charter (1805), the faubourgs, the first steamboat, the battle, Congo Square, the theatres and French Opera House, gas, the Pontchartrain Railroad, the St Charles line, the mint, the three municipalities (1836–1852), the slave market, the yellow fever, the St Charles Hotel, Tulane's start, the Custom House, Comus (1857); the 1810 rebellion and 1811 uprising, Donaldsonville's capital term, the plantation houses, Baton Rouge's barracks, capitol and capital status | 45 | ~240 |
| `1862_1916` | the capture and Butler, the 1866 massacre, Reconstruction violence, Rex (1872), Liberty Place, the 1884 fair, the electric streetcars, the strike and Plessy, Storyville (1897), early jazz, the drainage pumps and water board, City and Audubon Parks, the 1905 fever, Zulu, the 1915 hurricane; Baton Rouge and Donaldsonville in the war, LSU and Southern University at Baton Rouge, the capital's return (1882), the Standard Oil refinery (1909) | 45 | ~215 |
| `1917_1964` | Storyville closes, the 1918 influenza, the Industrial Canal, Le Petit Theatre, the 1927 flood, the Long–city fights, the Sugar Bowl, the Vieux Carré Commission, public housing, Higgins boats, the airport, Mayor Morrison, the Causeway, the river bridge, the sit-ins and school crisis, Preservation Hall; the Bonnet Carré Spillway (1931), the new Capitol (1932) and Long's murder, the LSU campus, the 1940 river bridge, the 1953 bus boycott, the river petrochemical plants | 45 | ~210 |
| `1965_present` | Betsy, the Saints, Jazz Fest, the freeway fight, the Superdome, 1973, Mayor Morial, the 1984 fair, the aquarium, the National WWII Museum, Katrina and the levee works, the recovery, the Super Bowl win (2010), the monuments, Hard Rock, COVID-19, Ida, the 2025 attack; the 1972 Southern shootings, the 1976 ferry disaster, the Norco explosion (1988), the Baton Rouge events of 2016, the Whitney museum (2014), the plant fights | 45 | ~260 |

Expected cards are a guide, not a target. The world grid holds many of the famous events: do not pad.

### Seattle (2026-12-21)

Area: King County (Seattle with Pioneer Square, Alki, the waterfront, Pike Place, Belltown and the Denny Regrade,
the Chinatown–International District, Capitol Hill, the Central District, Ballard, Fremont, the University District,
Georgetown, West Seattle, Fort Lawton; Bellevue, Redmond, Kirkland, Renton, Kent, Tukwila, SeaTac with the airport,
Vashon) + Everett and Mukilteo with Paine Field + Tacoma (the city, with Commencement Bay, Point Defiance and the Narrows
bridges) + Bainbridge and Blake Islands (widened by the user 2026-12-21). Olympia, Bremerton, the Suquamish old village, Puyallup,
Fort Nisqually's old site at DuPont and Joint Base Lewis–McChord are OUT. Region: north_america.
Seattle stays the main subject: an event in another town needs its place in the card text.

- Dates: the Seattle Fault earthquake (c. 900–930) uses calibrated or tree-ring dates. Edge events: the Collins
  party on the Duwamish (September 1851) and the Denny party at Alki (13 November 1851) are in `1851_1888`; the Great
  Fire (6 June 1889) and statehood (1889, OUT) are in `1889_1918`; the general strike (February 1919) is in
  `1919_1961`; the world's fair (21 April 1962) is in `1962_1998`; the WTO protests (1999) are in `1999_present`.
- Seattle was never a territorial, state or national capital: only acts for all Washington or the United States are
  OUT. City and county charters, mayors, strikes and court cases about the city are IN. Company events are IN when
  they happen in the area (foundings, plants, first flights from Boeing Field or Renton, headquarters moves); product
  launches elsewhere are OUT.
- Main stage (IN as cards): the Battle of Seattle (26 January 1856), the 1882 lynchings, the anti-Chinese riot
  (1886), the fire (1889), the gold ship Portland (17 July 1897), the Wellington avalanche (1910), the Potlatch riot
  (1913), the 1919 strike, the removal of Japanese Americans (1942), the Boeing bomber crash (1943), the Fort Lawton
  riot (1944), the 1949 and 1965 earthquakes' damage in the city, the Fort Lawton occupation (1970), the Wah Mee
  massacre (1983), the WTO protests (1999), the Mardi Gras riot and Nisqually earthquake (2001), the 2020
  protests and the Capitol Hill zone, the first COVID-19 outbreak at Kirkland (2020).
- Main stage outside Seattle (IN as cards): Vancouver off Bainbridge (1792), the Point Elliott treaty signed at Mukilteo
  (1855; its terms OUT), Leschi's battles only if in the area, the expulsion of the Chinese from Tacoma (1885), the
  Everett massacre (1916), the Tacoma Narrows Bridge collapse (1940), the Bainbridge removal of Japanese Americans
  (30 March 1942), the Puyallup River fishing-rights clash at Tacoma (1970), the 747's first flight at Everett (1969).
- International congresses, fairs and games held in the area are IN (the 1909 and 1962 fairs, the 1990 Goodwill
  Games, the 1993 APEC meeting's Seattle events, the 1999 WTO conference, title wins, the 2026 World Cup matches).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1851` | the glacial and lake history (`years_ago`), the Bear Creek site at Redmond, the West Point and Duwamish No. 1 sites, the Seattle Fault earthquake, the Duwamish villages, Vancouver's survey (1792), the Wilkes survey of Elliott Bay and Commencement Bay (1841), Vancouver at Restoration Point and the Everett shore (1792) | 25 | ~25 |
| `1851_1888` | the landing at Alki, the town and Yesler's mill (1852–1853), King County, the Battle of Seattle, the university (1861), the Mercer party (1864), incorporation (1869), coal and the first railroads, gas, the 1882 lynchings, streetcars, the 1886 riot; the Point Elliott treaty, the Bainbridge mills (Port Blakely, Port Madison), Tacoma's founding, the Northern Pacific terminus (1873), the 1885 expulsion | 45 | ~120 |
| `1889_1918` | the fire and rebuilding, the Great Northern (1893), the gold rush, the regrades, Cedar River water, City Light, annexations, the Olmsted parks, Nordstrom and Boeing, Pike Place, the 1909 fair, the Port (1911), the Smith Tower, the locks and Ship Canal, King Street Station, Wellington; Everett's founding (1890s), the 1916 massacre, Tacoma's smelter, Union Station, Stadium High School, Point Defiance Park | 45 | ~240 |
| `1919_1961` | the general strike, Mayor Landes (1926), the Aurora and floating bridges, Boeing Field, the Art Museum, Hooverville, the Teamsters, the wartime plants, the 1942 removal, Sea-Tac, the Jackson Street jazz scene, Northgate, Seafair, the viaduct, Metro (1958); the Tacoma Narrows bridges (1940, 1950), the Weyerhaeuser kidnapping (1935), Bainbridge 1942, Paine Field | 45 | ~220 |
| `1962_1998` | the fair, the Monorail and Space Needle, the civil rights boycotts, the freeway, the Boeing bust, Pike Place saved, the Kingdome and teams, the bus tunnel, Microsoft's moves, Starbucks, the serial murder cases, the Goodwill Games, grunge venues and labels, Amazon's start, Benaroya Hall; Boeing's Everett plant and the 747, the Tacoma Dome (1983), the Tacoma smelter's end, the Everett naval station (1994) | 45 | ~240 |
| `1999_present` | the WTO, the Kingdome's end and the stadiums, 2001, Boeing's headquarters leaves, the Central Library, light rail (2009), the $15 wage, Amazon's campus, the viaduct's end and tunnel (2019), 2020, the Kraken, the new waterfront, the East Link, title wins, mayors, the 2026 World Cup; the Museum of Glass (2002), the second Narrows bridge (2007), the Bainbridge memorial (2011), the first US COVID-19 patient at Everett (2020), Everett's passenger flights (2019) | 45 | ~225 |

Expected cards are a guide, not a target.

### Shenzhen (2026-12-22)

Area: Shenzhen prefecture-level city (Luohu with Dongmen old market and the Luohu crossing, Futian, Nanshan with Nantou
old town, Shekou, Chiwan and Qianhai, Bao'an with the airport, Longhua, Longgang, Guangming, Pingshan, Yantian with the
port and Sanzhoutian, Dapeng with Dapeng fortress, Xiantouling and Daya Bay nuclear plant). Hong Kong, Dongguan with Humen,
Huizhou with Huiyang, and the Neilingding fleet battles outside the city's waters are OUT. Region: east_asia.

- Dates: convert Chinese lunisolar and regnal dates per policy.md before 1912. Neolithic and Bronze Age sites use calibrated
  dates. Disputed: the tomb of the last Song emperor at Chiwan (1279), the founding year of the Chiwan Tianhou temple, the
  site of the 1521 battle of Tunmen (world card). Edge events: Bao'an county becomes Shenzhen city (January–March 1979) and
  the Shekou industrial zone (1979) are in `1979_1999`; the last mass flights to Hong Kong run to 1980: card each wave
  in the era of its year.
- The OUT rule covers the county, commandery and province: Dongguan commandery (331) and Bao'an, Xin'an county acts for
  the whole county are OUT, but the founding of a seat at Nantou, its walls, and the garrisons at Nantou and Dapeng are
  IN. National reform laws and Guangdong acts are OUT unless Shenzhen is the subject. The special zone's own laws and
  its city government are IN. Deng Xiaoping's visits (1984, 1992) are IN: the city is their stage.
- Hong Kong neighbour: `cities/hong_kong/` holds some border events (the Great Clearance, the reservoir water, the bay
  bridge, the rail link). Card one here only for its Shenzhen side, and say so in the card text.
- Main stage (IN as cards): the Sanzhoutian uprising (October 1900), the Japanese occupation of Nantou and Shenzhen
  town (1938), the rescue of the Hong Kong writers through Baishilong (1942), the East River Column at Tuyang (1943),
  the communist takeover (October 1949), the mass flights to Hong Kong (1957, 1962, 1972, 1979), the 1992 share riot (10
  August), the Qingshuihe explosions (5 August 1993), the Zhili fire (1993; world card), the Wuwang dance hall fire
  (2008), the Foxconn suicides (2010), the 2012 anti-Japanese riot, the Guangming landslide (20 December 2015), the
  Baishizhou evictions (2019), the Evergrande protest (2021), the 2022 lockdown, the killing of a Japanese schoolboy (2024).
- International congresses and games held in the area are IN (the 2011 Universiade, the 2017 botanical congress, the 2025
  National Games events in the city, the 2026 APEC meeting if held: two outlets).
- Company foundings in the city are IN; a product launch or a national case about a company is OUT.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1979` | Xiantouling (about 5000 BCE), the Bronze Age hill sites (Wubeiling), the Nantou Han tombs, Bao'an county and the Dongguan commandery seat (331), the Tang garrison at Nantou, the Song salt fields, the Chiwan temple and tomb, the Dongguan and Dapeng forts (1394), Xin'an county (1573), the Clearance and the Hakka return, Dapeng and Lai Enjue, the 1898 border, Sanzhoutian (1900), the railway (1911), the occupation and the East River Column, 1949, the county seat moves to Shenzhen town (1953), the reservoir (1960), the flights to Hong Kong | 45 | ~70 |
| `1979_1999` | Shenzhen city (1979), Shekou, the zone (1980), the engineer troops, the Guomao tower (1985), Shenzhen University (1983), Huawei, Vanke, Ping An, China Merchants Bank, the 1987 land auction, the stock exchange, the first McDonald's (1990), the airport (1991), Deng's visits, the 1992 riot, 1993, the theme parks, Diwang Tower (1996), Yantian port, Daya Bay plant (1994), Tencent (1998), the Hi-Tech Fair (1999) | 45 | ~160 |
| `2000_present` | the Metro (2004), the zone border opened, the Civic Centre, the OCT art district, the design biennale (2005), the 2008 fire, Foxconn, the Universiade, SUSTech, Qianhai, BGI and the gene bank, the 2015 landslide, Ping An Finance Centre (2017), the electric buses, the Jasic dispute (2018), He Jiankui's laboratory, the SEG tower shaking (2021), COVID-19, the Shenzhen–Zhongshan link (2024), the opera house and new museums, football clubs, mayors and party secretaries tried for corruption | 45 | ~200 |

Expected cards are a guide, not a target.

### Taipei (2026-12-22)

Area: Taipei City, all twelve districts (Wanhua with Bangka and Longshan Temple, Datong with Dadaocheng and Dalongdong,
Zhongzheng with the walled city and the Presidential Office, Zhongshan, Da'an, Xinyi, Songshan with the airport, Shilin with
Zhishanyan and the National Palace Museum, Beitou, Neihu, Nangang, Wenshan with Muzha) + Tamsui (Fort San Domingo, Hobe
fort, Oxford College) + Banqiao (the Lin family garden). Keelung, Bali (Shisanhang, Dabenkeng), Xindian with the
Jingmei military prison, Taoyuan airport and the rest of New Taipei are OUT. Region: east_asia.

- Dates: convert Chinese lunisolar and regnal dates before 1895 per policy.md; Japanese and Minguo dates are Gregorian. Prehistoric
  sites use calibrated dates. Disputed: the Kangxi-era Taipei lake after the 1694 earthquake, temple founding years by
  tradition (Guandu 1661 or 1712). Edge events: the Chen Laizhang licence (1709; world card) is in `1709_1874`; Taipei
  prefecture (1875) is in `1875_1944`; the American air raid of 31 May 1945 and the handover ceremony of 25 October 1945 are
  in `1945_1986`; the end of martial law (July 1987; world card) is in `1987_present`.
- The OUT rule covers each government seated in the city: Taiwan province (from 1885/1894), the Republic of Formosa (May–June
  1895), the Japanese Government-General (1895–1945), the provincial government (to 1956) and the national government of
  the Republic of China (from December 1949): laws for the island, elections, cabinets, cross-strait policy, treaties,
  presidents' deaths. The arrival of a seat of government, its buildings, the city government and its mayors are IN.
- Taipei is the capital of political protest: a march, sit-in, riot or killing in the city's streets is IN; the law or
  election behind it is OUT.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Spanish and Dutch forts at Tamsui (1628,
  1642–1644), the 1636 attack on the Spanish fort, the Ding–Xia Jiao fight in Bangka (1853), the Bangka incident (1868), the
  battle of Tamsui (8 October 1884), the Japanese entry (June 1895), the attack at Zhishanyan (1 January 1896), the
  1935 Taiwan Exposition, the 1945 air raid, the 28 February 1947 shooting, the 6 April 1949 student arrests, the
  Machangding executions, the riot at the American embassy (24 May 1957), the Lin family murders (28 February
  1980), Chen Wen-chen's death (1981), the 20 May 1988 farmers' protest, Cheng Nan-jung's self-immolation (7 April 1989), the
  Wild Lily sit-in (1990), the Dongxing building collapse (21 September 1999), typhoon Nari (2001), the Hoping Hospital
  closure (2003), the 2004 election protests, the Red Shirts (2006), the Sunflower occupation (2014), the Metro stabbing (21 May
  2014), TransAsia 235 (2015), the Bluebird protests (2024), the December 2025 Taipei station attack (two outlets).
- International congresses and games held in the area are IN (the 2009 Deaflympics, the 2010 Flora Expo, the 2017 Universiade,
  the 2025 World Masters Games).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1709` | the Zhishanyan and Yuanshan sites, the Botanical Garden culture, the Ketagalan villages, Fort Santo Domingo (1628), the 1636 attack, the Dutch fort (1644) and village counts, Zheng garrisons, the 1694 earthquake, Yu Yonghe's sulphur journey to Beitou (1697), the 1699 revolt near Beitou | 30 | ~25 |
| `1709_1874` | the Han settlement of the basin, the Guandu temple, Longshan Temple (1738), Bangka's harbour, the Liugong canal, Qingshui and Bao'an temples, the clan fights, Dadaocheng (1850s), the treaty port at Tamsui, the British consulate in the fort (1867), Dodd's tea, Mackay (1872) | 45 | ~65 |
| `1875_1944` | the prefecture and the walls (1884), Oxford College, the battle of Tamsui, Liu Mingchuan's city (electric light, railway), 1895, the walls removed, the Taiwan Shrine (1901), the museum, the Government-General building (1919), Taihoku City (1920), the prince's visit (1923), the university (1928), water and sewers, Beitou hot springs, Dadaocheng's writers, painters and the Cultural Association, the airfield (1936), the 1935 fair | 45 | ~200 |
| `1945_1986` | the air raid, the handover, 1947, 1949 and the refugees, the White Terror in the city, the 1957 riot, the National Palace Museum (1965), the special municipality (1967), the Grand Hotel, the memorial halls (1972, 1980), Zhongshan Freeway city section, the veterans' villages, Zhongxiao East Road and Xinyi, the Cloud Gate dancers (1973), the zoo's move (1986) | 45 | ~180 |
| `1987_present` | the protests, the Metro (1996), the elected mayors (1994), the parks, Eslite (1989), 1999, 2001, 2003, Taipei 101 (2004), the Pride march (2003), the high-speed rail station (2007), 2009, 2010, 2014, 2015, 2017, the first same-sex marriages (2019), COVID-19 in Wanhua (2021), the Performing Arts Center (2022), the Taipei Dome (2023), New Taipei city hall at Banqiao, Tamsui light rail and the Danjiang Bridge | 45 | ~230 |

Expected cards are a guide, not a target.

### Kaifeng (2026-12-22)

Area: Kaifeng prefecture-level city (Gulou, Longting, Shunhe, Yuwangtai and Xiangfu districts; Lankao, Qi, Tongxu and Weishi
counties): Wei Daliang, Tang Bianzhou, Song Bianjing (Dongjing) with the palace, the Imperial Way, the Bian canal,
Jinming Pool and Genyue, the Iron Pagoda, the Po Pagoda, Daxiangguo Temple, Yanqing Temple, the Dragon Pavilion, the
Jewish quarter, Zhuxian town, the Yellow River at Liuyuankou and at Tongwaxiang (Lankao), Jiao Yulu's Lankao. Zhengzhou with
Huayuankou, Zhongmu, Luoyang, Xuchang, Shangqiu and Chanyuan (Puyang) are OUT. Region: east_asia.

- Dates: convert Chinese lunisolar and regnal dates per policy.md; many Song events fall in the 11th or 12th lunar month, so
  check the CE year. Disputed: the move of the Wei capital to Daliang (364, 361 or 340 BCE), the battle of Zhuxianzhen
  (1140), the arrival of the Jews. Edge events: the Later Liang capital (907) is in `907_1126`; the first Jin siege (early 1126)
  is in `907_1126`; the outer wall falls on 9 January 1127 and the emperors are carried off in spring 1127 (world card
  1127), all in `1127_1641`; Li Zicheng's first siege (1641) is in `1127_1641`, the second begins at the turn of 1641/1642
  and the third siege and the flood (1642; world cards) are in `1642_1948`; the two communist captures (June and October
  1948) are in `1642_1948`.
- The OUT rule covers each court and government seated in the city: Wei at Daliang (4th century–225 BCE), Later Liang, Later
  Jin, Later Han and Later Zhou (907–960), the Northern Song (960–1127), Zhang Bangchang's Chu and Liu Yu's Qi (1127–1137),
  the Jin southern capital (1214–1233), Han Lin'er's Song (1358–1359), the Ming prince of Zhou, and Henan province (to 1954):
  accessions, coups inside the palace, laws, New Policies, examinations as a state system, wars elsewhere, treaties, court
  compilations. IN: palaces, walls, canals, temples, observatories and clocks built in the city, markets and their rules, the
  Kaifeng prefecture and its prefects (Bao Zheng, 1057), city fires, floods, riots and executions, painters' and
  printers' works about the city, foundings of schools seated in it. The arrival and the departure of a seat are cards.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Qin flooding of Daliang (225 BCE), the Bianzhou
  mutinies (799 and others), Li Xilie's capture (783/784), the Khitan occupation (947), Chen Dong's student protest (1126),
  the Jin sieges, the Mongol siege, the epidemic and Cui Li's coup (1232–1233), the 1234 Song entry, Liu Futong's capture
  (1358), the Ming capture (1368), the sieges of Li Zicheng, the 1642 and 1841 floods, the 1855 breach at Tongwaxiang, the
  Japanese capture (June 1938), the 1948 battle, Liu Shaoqi's death in the city (12 November 1969), the Lankao
  orphanage fire (2013), the night cyclists from Zhengzhou (November 2024).
- `Dongjing Meng Hua Lu` and `Along the River During the Qingming Festival` describe the city: a dated opening, market rule or
  festival in the first is a card; the date of the painting is `disputed`.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre907` | the Neolithic sites, Qi state, Qifeng (Spring and Autumn), Daliang and the Hong Canal, the 225 BCE flood, Han Chenliu, Cai Yong and Cai Yan of Yu, Bianzhou (578), Jianguo Temple (555) and Daxiangguo Temple (711–712), the Bian canal (605), Li Mian's wall (781), the Xuanwu army and its mutinies, Zhu Wen (883) | 35 | ~50 |
| `907_1126` | the Five Dynasties capital, the outer wall (955), the Song palace, Fan Tower, the Po Pagoda (974), the Kaibao wooden pagoda (989) and its fire (1044), the Iron Pagoda, Jinming Pool, the end of the ward curfews, the Bian canal works, the observatories, Su Song's clock (1088–1094), the academies, the painting academy, city fires and floods, epidemics, Yuqing Zhaoying Palace (1015, burned 1029), Genyue, Fang La's execution, the 1126 siege | 45 | ~120 |
| `1127_1641` | the fall, Zong Ze's defence, the Qi and Jin city, the synagogue (1163), the Jin southern capital, the Mongol siege, Yuan Bianliang, Yanqing Temple, Yellow River floods (1387, 1461 and others), the Ming wall (1368), the Zhou prince's palace, the Jewish steles (1489, 1512), Zhuxian town, the 1641 siege | 45 | ~90 |
| `1642_1948` | the flood and the rebuilt city (1662), the new synagogue (1663) and its steles, the Dragon Pavilion, the examination halls, the 1841 flood, the last synagogue (about 1860), the 1902 and 1903–1904 national examinations held in the city, the railway (1907–1909), Henan University (1912), missions and hospitals, the 1911 rising, Feng Yuxiang's city works (1922, 1927), the provincial museum (1927), the occupation, the 1948 battle | 45 | ~120 |
| `1949_present` | the capital moves to Zhengzhou (1954), the chemical and valve works, Mao's Yellow River visit (1952), Jiao Yulu (1962–1964), Liu Shaoqi's death, the palace and wall excavations (1981), Song Street (1988), Millennium City Park (1998), Xiangfu district (2014), the chrysanthemum fair, the Yellow River bridge (1989), the Zhengzhou–Kaifeng road and railway (2006, 2014), the 2013 fire, the free-trade area (2017), Zhouqiao bridge excavations (2018–2022), the 2021 floods, the 2024 night cyclists, the Iron Pagoda and wall repairs | 45 | ~90 |

Expected cards are a guide, not a target. The Northern Song court is mostly OUT or already in the world grid. A thin era is
correct; do not pad.

### Guangzhou (2026-12-22)

Area: Guangzhou prefecture-level city, all eleven districts (Yuexiu with the old walled city, Beijing Road and Yuexiu Hill, Liwan with
Xiguan, the Thirteen Factories site and Shamian, Haizhu with Honam, Tianhe, Baiyun with Baiyun Mountain and Sanyuanli, Huangpu
with Whampoa, Changzhou Island and the Nanhai God Temple, Panyu, Nansha, Huadu with Hong Xiuquan's village, Conghua,
Zengcheng). Foshan (also when it was in Nanhai county), Macau, Hong Kong, and Humen with the Bogue forts (Dongguan) are
OUT. The Nansha side of the Bogue (Shangxiahengdang, Dajiao forts) is IN. Region: east_asia.

- Dates: convert Chinese lunisolar and regnal dates per policy.md before 1912. Legendary: the Five Rams and the Chu fort (Chuting) are
  left out. Disputed: Ren Xiao's founding of Panyu (214 BCE), the Qin–Han shipyard site, Bodhidharma's landing (526 or
  527), the Huaisheng Mosque (627 by tradition), the date of Huineng's flag debate (676). Edge events: the Qin conquest (214 BCE)
  is in `214bce_970`; the Song capture (971; world card) is in `971_1756`; the one-port order (1757; world card) is in
  `1757_1910`; the New Army uprising (February 1910) is in `1757_1910`; Huanghuagang (April 1911; world card) is in `1911_1948`;
  the PLA entry (14 October 1949) is in `1949_present`.
- The OUT rule covers each court and government seated in the city: Nanyue (204–111 BCE), Southern Han (917–971), the
  Shaowu court (1646–1647), the Tang Lingnan governors, the Qing Liangguang viceroys and Guangdong province (to today), Sun
  Yat-sen's governments (1917–1926), the Nationalist government (1925–1926), its return in 1949: accessions, wars elsewhere, provincial and national
  laws, party decisions. Their palaces, tombs, walls and city works are IN; so is the arrival of a seat of
  government. The Canton trade is a city subject: the hongs, the factories, first ships and trade rules for the port are IN.
- Opium War: events at the factories and in the city are IN; the destruction of the opium at Humen (1839) and the battles
  of the Bogue on the Dongguan side are OUT.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the pirates' raid (758), Huang Chao's sack (879), the
  Song–Yuan fights (1276–1278), Huang Xiaoyang's siege (1449–1450), the Qing captures (1647, 1650), the Lady Hughes affair
  (1784), the factories' fire (1822), Napier (1834), the siege of the factories (March 1839), the battle and ransom of the city and
  Sanyuanli (May 1841), the Red Turban siege and executions (1854–1855), the Arrow (1856), the factories burned (December
  1856), the capture and occupation (1857–1861), the 1895 rising, the 1910 and 1911 risings, the Merchant Corps (1924),
  Chen Jiongming's attack (1922), the Shakee massacre (23 June 1925), Liao Zhongkai's murder (1925), the Zhongshan warship (1926),
  the Canton Uprising (December 1927), the Japanese bombing and capture (1937–1938), the Haizhu Bridge blown up (1949), the
  1967 fighting, the Li Yizhe poster (1974), the 1989 protests, the airport collision (2 October 1990), Sun Zhigang (2003), SARS
  in the city, the 2022 Haizhu lockdown protests.
- International congresses, fairs and games held in the area are IN (the Canton Fair from 1957, the 1987 and 2001 National Games, the
  2010 Asian Games, the 2025 National Games opening).
- Labour congresses and Communist Party congresses held in the city (1922, 1923, 1925) are IN as meetings; their decisions are OUT.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre214bce` | the Neolithic and Bronze Age sites inside the area (Jinlansi, the Huangpu and Zengcheng hill sites), the first settlement of the delta | 25 | ~8 |
| `214bce_970` | Panyu, the Nanyue palace and its water garden, the wooden water gate, Zhao Mo's tomb, the Han conquest and fire (111 BCE), Bu Zhi's rebuilt city (217), Guangzhou named (226), the Guangxiao Temple and its translators, Liurong Temple (537), Bodhidharma, the Nanhai God Temple (594), Huineng (676), the Tang foreign quarter, Yijing, the pirates (758), Huang Chao, Xing Wangfu and the Southern Han iron pagodas (963, 967) and gardens | 45 | ~90 |
| `971_1756` | the trade office, the three Song city walls, the Flower Pagoda (1097), the foreign quarter, Yuan and Ming city, Zhenhai Tower (1380), the walls joined, Huang Xiaoyang, the Portuguese (1517), the Jesuits, the academies, the Qing sieges, Shang Kexi, the banner quarter, the Cohong, the first English, French and other ships, the Whampoa anchorage and pagodas | 45 | ~120 |
| `1757_1910` | the Canton System, the hong merchants, the first ships of each nation, the fires, export art, cowpox, Morrison, the Canton hospital, the Chinese Repository, the Opium Wars in the city, Shamian (1859–1861), the Sacred Heart Cathedral (1863–1888), the Chen clan academy (1894), Guangya Academy, the mint (1889), the plague (1894), the reformers' school (1891), the waterworks, electric light, the Kowloon and Hankow railways, the risings | 45 | ~210 |
| `1911_1948` | the 1911 change, the walls pulled down (1918–1921), the city government (1921), Sun Fo's roads, arcades and parks, Sun Yat-sen University (1924), Whampoa, the strikes, 1925–1927, the Sun Yat-sen Memorial Hall (1931), the Haizhu Bridge (1933), Aiqun Hotel (1937), Lingnan painters and Cantonese opera, the bombing, the occupation, the 1945 surrender, the post-war riots (Shamian 1948) | 45 | ~190 |
| `1949_present` | the PLA entry, the Canton Fair (1957), the Cultural Revolution, the Nanyue tomb discovery (1983), White Swan Hotel (1983), Tianhe, the Metro (1997), the new airport (2004), University Town (2004), the 2003 cases, the Asian Games, Canton Tower, the Opera House (2010), the African traders of Xiaobei, the football club titles, the urban villages (Xian), the 2010 Cantonese-language protest, COVID-19, the 2022 protests, the 2025 National Games | 45 | ~230 |

Expected cards are a guide, not a target.

### Milan (2026-12-24)

Area: the Metropolitan City of Milan (Milan with its nine municipi: the Duomo, the Castello Sforzesco, Brera, the Navigli, Porta
Nuova, San Siro, Bicocca, Lambrate, Chiaravalle; Sesto San Giovanni, Rho with the fair and the Expo site, Legnano, Magenta,
Melegnano/Marignano, Abbiategrasso with Morimondo, Cassano d'Adda, Linate and Segrate) plus the comune of Monza (the cathedral and
the Iron Crown, the royal villa and park, the race track). Pavia, Como, Lodi, Bergamo, Seveso, Saronno and Malpensa airport are OUT.
Region: western_europe.

- Dates: the founding by Bellovesus is legendary: leave it out. Gregorian calendar from October 1582. The medieval Milanese year began
  at Christmas: check events of 25–31 December. The Duomo has many partial dates: card the first stone (1386), consecrations,
  the spire and the facade, not each altar. Edge events: Barbarossa's siege ends and the city is destroyed (March 1162) in
  `1162_1534`; Francesco II Sforza dies (November 1535) in `1535_1795`; the French enter (May 1796) in `1796_1858`; Magenta and the
  allied entry (June 1859) in `1859_1944`; the liberation and Piazzale Loreto (April 1945) in `1945_present`; the shooting of fifteen
  partisans at Piazzale Loreto (August 1944) in `1859_1944`.
- The OUT rule covers each court and government seated in the city: the Western Roman court (286–402), the Visconti and Sforza dukes'
  acts for the duchy, the Spanish and Austrian governors, the Cisalpine and Italian Republics and the Kingdom of Italy (1797–1814),
  the Lombardy–Venetia government (1815–1859), the Lombardy region (from 1970): laws, wars elsewhere, dynastic marriages and
  treaties for the state. Their works in the city are IN. The commune, the Ambrosian Republic (1447–1450) as the city's own
  government, and the mayors are IN. Archbishops: acts for the city and its churches IN, for the province or the Church OUT.
- Battles fought inside the area are IN: Legnano (1176), Marignano (1515), Bicocca (1522), Cassano (1705, 1799), Magenta and Melegnano (1859).
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Edict of Milan (313), Ambrose (374, the basilica
  conflict 385–386), Augustine's baptism (387), Theodosius's penance (390), the Gothic sack (538–539), the Lombard capture (569), the
  Pataria, the siege and destruction (1158–1162), the murder of Galeazzo Maria Sforza (1476), the French entries (1499, 1500, 1515), the plagues of 1576
  and 1630, the coronation of Napoleon (1805), the Prina lynching (1814), the Five Days (March 1848), the February 1853 rising, Bava
  Beccaris (1898), Umberto I's murder at Monza (1900), the founding of the Fasci at Piazza San Sepolcro (1919), the Diana bombing (1921),
  the fair bombing (1928), the air raids (1942–1943), the March 1943 strikes at Sesto (unsure of the plant: list), San Vittore and Platform 21, Piazza
  Fontana (1969), Pinelli and Calabresi, Tangentopoli (1992), via Palestro (1993), the Linate collision (2001), the Pirelli tower
  crash (2002), COVID-19 in the city.
- International congresses, fairs and games held in the area are IN (the 1881 exhibition, the 1906 Expo, the Triennale from 1933, the 1990 World
  Cup matches, Expo 2015, the 2026 Winter Olympics opening, the Monza Grand Prix as firsts and fatal accidents only).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1162` | Mediolanum of the Insubres, the Roman capture (222 BCE), the imperial city with its circus, baths and walls, the four Ambrosian basilicas, the Edict, Ambrose, Augustine, Attila (452), the Gothic sack, the Lombards, Theodelinda's Monza, Sant'Ambrogio, Aribert and the Carroccio, the Pataria, the first foundling home (787), the commune, the great fires (1071, 1075), the sieges of 1158–1162 | 35 | ~100 |
| `1162_1534` | the destruction and rebuilding, Legnano, the Naviglio Grande, the Broletto, the Della Torre and the Visconti, Azzone's clock and mint, the Duomo, the Castello, the Certosa di Garegnano, the Ambrosian Republic, the Ca' Granda (1456), the first printed books, Santa Maria delle Grazie and the Last Supper, Bramante, the lazzaretto, Galeazzo Maria's murder, the French entries, Marignano, Bicocca | 45 | ~190 |
| `1535_1795` | the Spanish walls, Carlo Borromeo's seminaries and churches, the plague of 1576, the Ambrosian Library (1609) and gallery, the 1628 bread riot, the plague and the Infamous Column (1630), the Palazzo di Brera, the Austrians (1706), the Regio Ducal theatre and Mozart, La Scala (1778), the public gardens, the Brera academy, observatory and botanic garden, the Monza royal villa, street names and lamps, Il Caffè | 45 | ~160 |
| `1796_1858` | the French entry, the Cisalpine capital, the Foro Bonaparte, the Arena (1807), the Brera gallery (1809), the coronation, the Duomo facade, the Arch of Peace, the Conservatory, the Prina lynching, the premieres at La Scala, the Caffè and newspapers, the Naviglio Pavese (1819), the Milan–Monza railway (1840), gas light, the Five Days, the 1853 rising, the Venice railway | 45 | ~150 |
| `1859_1944` | Magenta, the Galleria (1865–1877), the Politecnico (1863), the Corriere (1876), Edison's power station (1883), the trams, the master plan, Pirelli, Breda, Falck and Alfa, AC Milan and Inter, Bava Beccaris, Monza 1900, the 1906 Expo, Futurism, the Fasci, the race track (1922), San Siro (1926), the Catholic and State universities, the Central Station (1931), the Triennale, the canals covered, the bombings, the 1944 strikes and shootings | 45 | ~270 |
| `1945_present` | the liberation and Loreto, La Scala reopened (1946), the Piccolo Teatro (1947), the Velasca and Pirelli towers, the first supermarket (1957), the metro (1964), Piazza Fontana and the years of lead, fashion week, Tangentopoli, via Palestro, Linate, the new fair at Rho, Porta Nuova and the Bosco Verticale, CityLife, Expo 2015, the congestion charge, COVID-19, the 2026 Winter Olympics | 45 | ~270 |

Expected cards are a guide, not a target.

### Frankfurt (2026-12-24)

Area: the city as it is today, all its districts (the Altstadt with the Römer and the Cathedral, the Neustadt, Sachsenhausen, the Ostend, Bornheim,
Bockenheim, the Westend, the Gallus, the Riederwald, Römerstadt, Heddernheim with Roman Nida, Höchst, Griesheim, Fechenheim, Bergen-Enkheim, Niederrad with the
Waldstadion, the airport and the city forest). Mainz, Wiesbaden, Offenbach, Hanau, Darmstadt, Bad Homburg and Rüsselsheim are OUT.
Region: western_europe.

- Dates: the Gregorian change of Protestant Frankfurt is 1700 (18 February → 1 March): give the Gregorian year for earlier January dates
  only when the year changes. The medieval new year varies: use the modern year that the source gives. The first mention is the Synod of 794.
  Edge events: Frederick I's election (March 1152) in `1152_1805`; the end of the free imperial city and Dalberg (1806) in `1806_1866`; the Prussian
  entry (July 1866) in `1806_1866`; the cathedral fire (August 1867) in `1867_1932`; the Nazis take the city hall (March 1933) in
  `1933_1948`; the vote for Bonn (1949) in `1949_present`.
- City status: Frankfurt was its own government as an imperial city (to 1806) and Free City (1815–1866): its councils, laws and
  constitutions are IN. The emperor did not reside there, so the royal elections and the coronations (from 1562) held in the city are IN as city events; a
  Reichstag or synod held there is IN as a meeting, its decisions OUT. The OUT rule covers the Carolingian and later royal acts issued at the
  palace, the Grand Duchy of Frankfurt (1810–1813) for the state, the German Confederation's Federal Diet (from 1816), the laws of the National Assembly
  (1848–1849), the Bizone administration (1947–1949) for the zone, the Bundesbank and the ECB for the currency (their founding in the city and buildings are IN).
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Jewish pogroms (1241, 1349), the guild revolts (1355–1366, 1525), the Schmalkaldic
  siege (1552), the Fettmilch rising (1612–1616), the battle of Höchst (1622), the Swedes (1631–1635), the great Jewish-quarter
  fire (1711) and Christian-quarter fire (1719), the French occupation (1759–1763), Custine and the Hessian storm (1792), the bombardment of 1796, the
  Wachensturm (1833), the National Assembly's opening (1848) and the September riots with the murder of Lichnowsky and Auerswald, the Princes' Congress (1863), the Prussian
  occupation (1866), the Peace of Frankfurt (1871), the beer riot (1873), the French occupation (1920), the book burning (1933), November 1938, the deportations from the Grossmarkthalle
  (1941–), the air raids (October 1943, March 1944), the American capture (March 1945), the Auschwitz trial (1963–1965), the 1968 store arson, the housing struggle (1970–1974), the 1972 V Corps
  bombing, the Startbahn West protests and shootings (1981–1987), the 1985 airport bombing, Blockupy (2012–2015).
- International congresses, fairs and games held in the area are IN (the 1891 Electrotechnical Exhibition, the 1909 airship exhibition, the 1925 Workers' Olympiad,
  the book fair from 1949, the IAA from 1951, the World Cup and European Championship matches).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1152` | the Bronze Age and Hallstatt graves in the city forest, the Roman fort and town of Nida at Heddernheim, the Roman post on the cathedral hill, the Merovingian girl's grave, the Synod of 794, the royal palace, Louis the Pious and Louis the German, the Salvator church (852), the Jewish and market first mentions (1074), the Höchst Justinus church | 30 | ~45 |
| `1152_1805` | the elections, the Saalhof, the fair privileges (1240, 1330), the Old Bridge, the pogroms, the Golden Bull's role, the city buys its Schultheiss office (1372), the Römer (1405), the Judengasse (1462), the book fair, the Reformation, the coronations, the stock exchange (1585), the Fettmilch rising, the first newspaper (1615), Höchst porcelain (1746), Senckenberg (1763), Goethe (1749), the Rothschilds, the Hauptwache, the Paulskirche begun, the French wars | 45 | ~220 |
| `1806_1866` | Dalberg, the walls pulled down, the Jewish emancipations, the Free City, the Federal Diet's seat, the Städel (1815), the Senckenberg society (1817), the Paulskirche (1833), the Wachensturm, the Taunus railway (1840), the National Assembly, the September riots, the zoo (1858), Reis's telephone (1861), the Princes' Congress, the Frankfurter Zeitung (1856), the Prussian occupation | 45 | ~120 |
| `1867_1932` | the cathedral fire, the Peace of Frankfurt, the Palmengarten (1871), the Frankfurter Hof, the Opera (1880), the main station (1888), the 1891 exhibition, Höchst's dye works and Ehrlich, the horse and electric trams, the Osthafen, the Festhalle (1909), the university (1914), the French occupation, the Institute for Social Research, Ernst May's New Frankfurt, Höchst joins (1928), the IG Farben building, the Waldstadion, the Schauspiel | 45 | ~210 |
| `1933_1948` | the Nazi takeover, the boycott, the airport (1936), the Hindenburg flights, the Roma camps, November 1938, the synagogues, the deportations, the forced-labour camp Katzbach, the air raids, the American capture and headquarters, the bizonal bodies, the Paulskirche rebuilt (1948), the Bank deutscher Länder (1948), the Frankfurt Documents | 45 | ~100 |
| `1949_present` | the Bonn vote, the book fair and Peace Prize, Hessischer Rundfunk, the airport terminals, the Auschwitz trial, the 1968 movement, the U-Bahn (1968), the S-Bahn (1978), the high-rise towers, the housing struggle, the Römerberg rebuilt, the museum bank, the Alte Oper (1981), the Greens and the first red–green councils, the ECB, the Messeturm, the marathon and Eintracht's titles, the new Old Town (2018), Terminal 3 | 45 | ~270 |

Expected cards are a guide, not a target.

### Luxembourg (2026-12-24)

Area: Luxembourg City, all its quarters (the Ville Haute with the palace, the cathedral and the Place d'Armes, the Bock and its casemates, the Grund,
Clausen, Pfaffenthal, the Kirchberg with the EU buildings, Limpertsberg, Hollerich, Bonnevoie and Gare, Belair, Merl, Cents, Dommeldange, Eich,
Hamm with the American cemetery, Gasperich with the Cloche d'Or). Esch, Echternach, Findel airport's sites outside the city limits, Schengen and the rest of the Grand Duchy are OUT.
Region: western_europe.

- Dates: Siegfried's exchange charter is dated 963 (Palm Sunday, 12 April): it opens `963_1683`. The Melusina story is legend: leave it out. The Trier
  diocese's new year was 25 March: check January–March dates before about 1580. The Spanish Netherlands took the Gregorian calendar in December 1582.
  Edge events: the French bombardment (December 1683) in `963_1683`; the siege and fall (April–June 1684) in `1684_1866`; the Treaty of London and
  the garrison's departure (1867) in `1867_1944`; the liberation (10 September 1944) in `1867_1944`; the V-3 shelling (30 December 1944 to February 1945):
  the first shells in `1867_1944`, any 1945 event in `1945_present`.
- The OUT rule covers the counts and dukes, the Burgundian, Spanish and Austrian provincial council, the Department of Forêts (1795–1814), the Grand Duchy's government and chamber,
  the grand dukes (accessions, abdications, weddings, funerals), and the EU institutions (acts for the Union): OUT. Their buildings, the seating of an institution in the city, city laws,
  and the demolition of the fortress are IN. The fortress garrisons (French, Austrian, Prussian) and their works are city subjects: IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Burgundian night capture (November 1443), the French captures (1542, 1543), the powder explosion (1554), the
  sieges of 1684 and 1794–1795, the 1807 powder explosion, the German entry (2 August 1914), the air raids of the First World War, the January 1919 revolt,
  the German entry (10 May 1940), the synagogue destroyed (1941–1943), the 1942 strike and executions only where the event is in the city, the deportations from the city's stations, the liberation, the V-3 shells, the
  1985–1986 bomb attacks in the city, the 2009 union protests, the EU farm protests.
- International congresses and games held in the city are IN (the European Councils of 1980–2005 as meetings, the Eurovision contests of 1962, 1966, 1973 and 1984, the
  European Capital of Culture years 1995 and 2007, the Small States Games).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre963` | the Roman road crossing and the watchtower on the Fish Market, Gallo-Roman finds in the city, the Merovingian graves, the Weimerskirch church, the first mentions before Siegfried | 25 | ~8 |
| `963_1683` | Siegfried's castle, St Michael's (987), Altmünster (1083), the first and later walls, the charter of freedom (1244), the Grund hospice (1309), the Schueberfouer (1340), the Jewish community, the Burgundian capture, the first ducal palace and town hall, the 1554 explosion, Mansfeld's palace, the Jesuit college (1603) and church (1613–1621), Our Lady the Consoler (1624, 1666), the Spanish bastions and casemates (1644), the 1683 bombardment | 45 | ~90 |
| `1684_1866` | the siege, Vauban's works, Louis XIV's visit (1687), the Austrian forts and casemates, the 1795 surrender, Napoleon's visit (1804), the Prussian garrison, the theatre, the Congregation, the newspapers, gas light, the first railway and station (1859), the Passerelle (1861), the State Museum's origins, Goethe (1792) and Turner | 45 | ~90 |
| `1867_1944` | the fortress pulled down, the parks, the horse and electric trams, the synagogue (1894), the Adolphe Bridge (1903), the Cercle, the station (1912), the 1920 merger of the suburbs, the ARBED house (1922), the Gëlle Fra (1923), Radio Luxembourg (1933), the German occupations, Villa Pauly, the liberation, the American headquarters | 45 | ~140 |
| `1945_present` | the American cemetery and Patton's grave, the ECSC (1952), the Kirchberg plan, the Red Bridge (1966), the Court of Justice, the Grand Theatre (1964), the last old trams (1964), the UNESCO listing (1994), the Philharmonie (2005), MUDAM (2006), the banks, the new tram (2017), free public transport (2020), the Pfaffenthal lift and funicular, the 2020s | 45 | ~160 |

Expected cards are a guide, not a target. This is a thin city: do not fill it with events of the country.

### Brussels (2026-12-24)

Area: the Brussels-Capital Region, all 19 communes (the Pentagon with the Grand-Place, the Coudenberg, the Sablon and the Marolles, Laeken, Haren, Schaerbeek,
Molenbeek, Anderlecht, Forest, Saint-Gilles, Ixelles, Uccle, Etterbeek, Evere, Jette, Koekelberg, the Woluwes, the Heysel) plus Tervuren (the palace, the park, the
Africa Museum) and the Waterloo battlefield (Waterloo with Wellington's headquarters, Mont-Saint-Jean, Hougoumont, La Haye Sainte, the Lion's Mound). Zaventem airport, Vilvoorde, Halle, Leuven,
Mechelen, Ligny and Quatre Bras are OUT; the 2016 attack is one card for the Maelbeek station, which may name the airport.
Region: western_europe.

- Dates: the founding by Charles of Lower Lorraine (979) is traditional: `disputed`. Brabant's year began at Easter to 1575: convert January–April dates. The Gregorian
  calendar came in December 1582. Edge events: Henry I's charter (June 1229) in `1229_1530`; the court's move under Mary of Hungary (1531) in `1531_1794`; the second French
  occupation (July 1794) in `1531_1794`; the annexation (October 1795) in `1795_1829`; the Waterloo campaign in `1795_1829`; the opera riot and the September Days (1830) in
  `1830_1913`; the German entry (August 1914) in `1914_1957`; the Expo (April 1958) in `1958_present`.
- The OUT rule covers each court and government seated in the city: the dukes of Brabant and Burgundy, the Habsburg court and the Governors-General (1531–1794), the United Kingdom of the
  Netherlands when it sat there (1815–1830), Belgium (from 1830), the Flemish and French communities, and the EU and NATO (acts for the members): laws, accessions, wars elsewhere, dynastic events, elections.
  Their palaces, the arrival of a seat, and acts about the city are IN. The city council, the nine nations and the lineages, the communes and the Brussels-Capital Region (from 1989) as the area's own government are IN.
  Congo: decisions for the colony are OUT; the colonial exhibitions, statues and museum in the area are IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the craft risings (1303–1306, 1360, 1421), Everard t'Serclaes (1356, 1388), the 1370 burning of Jews, the
  abdication of Charles V (1555), the nobles' petition (1566), Egmont and Horn (1568), the Calvinist republic (1577–1585), the bombardment (1695), Anneessens (1719), the Coudenberg fire (1731), the siege of 1746, the Brabant Revolution in
  the city (1789–1790), the battle of Waterloo (1815), the September Days (1830), Leopold I's oath (1831, unsure: list), the 1902 suffrage shootings, the German occupations, Edith Cavell (1915), the November 1918 soldiers' council, the 1942 round-ups in the Marolles, the
  liberation (September 1944), the royal question (1950), the language marches (1961–1962), the Innovation fire (1967), the Heysel disaster (1985), the White March (1996), the Jewish Museum shooting (2014), the lockdown
  (2015) and the attacks (2016), the 2023 shooting of Swedish supporters.
- International congresses, fairs and games held in the area are IN (the congresses of 1874 and 1890 as meetings, the Solvay Conferences from 1911, the Expos of 1897, 1910, 1935 and 1958, the 1920 Olympics only for events in the area, EU and NATO summits that have
  a city side).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1229` | the Neolithic camp at Boitsfort, the Roman villas (Jette, Laeken, Anderlecht), the Merovingian graves, the castle on the island, St Géry, the chapter of St Gudula (1047), St Nicholas, the first port and market, the Coudenberg castle, St John's hospital, the first wall, Forest Abbey (about 1105), the Waterloo area's first mentions, La Cambre Abbey (1201) | 30 | ~40 |
| `1229_1530` | the charters, the collegiate church, the beguinage (about 1245), the craft risings, the second wall (1357–1383), the Cloth Hall, the 1370 burnings, the Town Hall (1402–1455), the Coudenberg palace and hall, Rogier van der Weyden, the 1421 constitution, the guild houses, the Ommegang, Notre-Dame du Sablon, the plague, the 1488–1489 revolt, the tapestry trade, the Augustinian martyrs (1523) | 45 | ~110 |
| `1531_1794` | the court, the Willebroek canal (1561), the abdication, Egmont and Horn, the Calvinist republic, Bruegel, the archdukes, the Jesuits, Manneken Pis (1619), Fort Monterey, the bombardment and the new Grand-Place, La Monnaie (1700), Anneessens, the palace fire, the 1746 siege, the Place Royale and the Park, the Theresian Academy, the lace and coach trades, the Brabant Revolution, the French | 45 | ~190 |
| `1795_1829` | the Department capital, the convents closed, the walls and boulevards (1810–), the museum, Napoleon's visits, the Allied entry (1814), the Richmond ball, Waterloo, the wounded in the city, the Lion's Mound (1826), the new Monnaie (1819), the gas light (1819), the Charleroi canal, the Botanical Garden, Jacques-Louis David's exile | 45 | ~100 |
| `1830_1913` | the riot and the September Days, the Free University (1834), the first railway (1835), the Saint-Hubert Galleries (1847), the Leopold Quarter, the Senne covered (1867–1871), the cholera, the Law Courts (1883), the Stock Exchange, the trams, the Cinquantenaire, Horta and Art Nouveau, Marx's Manifesto years, the Verlaine shooting (1873), the 1897 and 1910 Expos, the Africa Museum, the Tour de France stages as firsts, Anderlecht (1908), the People's House | 45 | ~270 |
| `1914_1957` | the occupation, Max, Cavell, the Free Press, the 1921 annexations, the Palace of Fine Arts (1928), the garden suburbs, the Solvay Conferences, the 1935 Expo and Heysel, the INR building, the 1940 entry, the deportations, the Gestapo building attack (1943), the liberation, the royal question, the North–South link (1952), the first Atomium work | 45 | ~200 |
| `1958_present` | Expo 58, the EEC and Berlaymont, NATO at Evere (1967), the Innovation fire, Brusselization and the Marolles battle (1969), the metro (1976), the language law disputes, Heysel (1985), the Region (1989), the Parliament buildings, the Eurostar, the White March, King Baudouin's wake (1993), the Grand-Place listing (1998), the comics walls, the attacks, the pedestrian zone (2015), Good Move, Kanal | 45 | ~270 |

Expected cards are a guide, not a target.

### Zurich (2026-12-24)

Area: the city as it is today, all twelve districts (the Altstadt with the Lindenhof, Grossmünster, Fraumünster, St Peter and the Niederdorf, Enge, Wiedikon, Aussersihl, Industriequartier, Hottingen, Fluntern, Riesbach,
Wipkingen, Altstetten, Oerlikon, Schwamendingen, Witikon, the Uetliberg slope) plus Zurich airport at Kloten. Winterthur, Uster, Kappel, Küsnacht, Rüschlikon, Dübendorf and the lake shore outside the city are OUT.
Region: western_europe.

- Dates: Protestant Zurich took the Gregorian calendar in January 1701: give the year as the sources do, and check late December dates. The martyrdom of Felix and Regula is legend: card the cult's first
  record, not the martyrdom. Pile dwellings have tree-ring dates: use them. Edge events: the Zähringen line ends and the city becomes imperial (1218) in `1218_1518`; Zwingli starts at the
  Grossmünster (1 January 1519) in `1519_1797`; the old order falls (February–March 1798) and the French enter (April 1798) in `1798_1892`; the first incorporation (1 January 1893) in
  `1893_1945`; the American bombing (4 March 1945) in `1893_1945`; Churchill's speech (September 1946) in `1946_present`.
- The OUT rule: Zurich was a city-state to 1798. Its council, guilds, city laws and Reformation mandates are IN; its territorial purchases, wars fought elsewhere (Kappel, Näfels, Villmergen), its rule of the countryside and the
  Confederation's Diets are OUT. The Canton of Zurich (from 1803), the Confederation when Zurich was the presiding canton, and the federal state are OUT for acts that are not about the city.
  Federal institutions seated in the city (ETH, the National Museum, the National Bank's office) are IN as foundings and buildings.
- Main stage (IN as cards; a world_ref when the world grid holds the event): Brun's guild revolution (1336), the pogrom (1349), the Night of Murder (1350), the oath with the Confederates (1351), the sieges of 1351–1354, the battle of St Jakob an der
  Sihl (1443) and the siege of 1444, Hans Waldmann (1489), the sausage affair (1522), the disputations (1523), the images removed (1524), Felix Manz (1527), the two battles of Zurich (1799), the
  bombardment of 1802, the Züriputsch (1839), the Tonhalle riot (1871), the Italian riot (1896), the general strikes (1912, 1918), the November 1917 riot, the 1932 plumbers' strike clash, the 1945 bombing, the Globus riot (1968), the opera
  house riots (1980), the needle park (1987–1992) and Letten (1995), the El Al attack at Kloten (1969), the Crossair and Swissair events at the airport, FIFA arrests (2015), the Credit Suisse takeover (2023, unsure: list).
- International congresses, fairs and games held in the area are IN (the Peace of Zurich (1859), the 1883 and 1939 national exhibitions, the 1893 Socialist congress, the 1897 first mathematicians' congress, the 1954 World Cup
  and 2008 European Championship matches, the 2024 road cycling world championships).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1218` | the lake dwellings (Kleiner Hafner, Alpenquai, Opéra), the Celtic Lindenhof, the Uetliberg grave, Roman Turicum and its customs post, the late Roman fort, the Alemannic graves, the Fraumünster (853), the Pfalz, the Grossmünster (about 1100), the first mention as a town (929), the Zähringen, Arnold of Brescia, the city as a market and mint | 30 | ~50 |
| `1218_1518` | the free city, the friars, the first town hall and wall, the Manesse manuscript, the fires (1280, 1313), Brun, the pogrom, the Night of Murder, the oath, the guild houses, the plague, the Water Church, St Jakob, Waldmann, the 1504 shooting festival, the first printing | 45 | ~90 |
| `1519_1797` | Zwingli, the disputations, the Anabaptists, the Froschauer Bible, the Carolinum, Bullinger, the refugees of Locarno (1555) and the silk trade, the witch trials, the Schanzen works (1642), the Town Hall (1698), the orphanage, the Zunfthaus zur Meisen, the societies, Gessner, Bodmer, Lavater, the NZZ (1780), the botanical garden, the plague (1611), Goethe's visits, Leu's bank (1755) | 45 | ~140 |
| `1798_1892` | the French and the battles, the 1802 bombardment, the walls pulled down (1833), the university (1833), the Züriputsch, Büchner, Escher Wyss, the first steamer (1835), the first railway (1847), ETH (1855), Credit Suisse (1856), Wagner's exile, the main station (1871), the Bahnhofstrasse, the typhoid epidemic (1884), the quays (1887), the first women graduates, the trams (1882), the opera house (1891), the stock exchange, the 1883 exhibition | 45 | ~190 |
| `1893_1945` | the incorporations (1893, 1934), the National Museum (1898), the Tonhalle, the Kunsthaus (1910), Einstein, Lenin, Dada (1916), Joyce, FCZ and Grasshoppers, the strikes, Red Zurich and its housing, the Sechseläuten bonfire, the zoo (1929), the Schauspielhaus exiles, the Hallenstadion (1939), the Landi (1939), the war-time blackouts and bombings | 45 | ~210 |
| `1946_present` | Churchill, Kloten (1948) and its disasters, the tram and the lost U-Bahn votes (1962, 1973), the Globus riot, the 1980 movement, the Rote Fabrik, the S-Bahn (1990), the needle park, the Sihlcity and Zürich West, the Prime Tower (2011), Street Parade (1992), the UBS merger (1998), Swissair's grounding (2001), the crash landings, the Durchmesserlinie (2014), the Kunsthaus extension (2021) and the Bührle dispute, the stadium votes, Credit Suisse | 45 | ~230 |

Expected cards are a guide, not a target.

### Düsseldorf (2026-12-24)

Area: the city as it is today, all its districts (the Altstadt with St Lambertus and the castle tower, the Karlstadt, the Königsallee and Hofgarten, Pempelfort, Golzheim, Oberkassel, Bilk, Flingern, Gerresheim with its
abbey, Benrath with its palace, Kaiserswerth with the imperial palace, Oberbilk, Reisholz, Lohausen with the airport, the Medienhafen). Neuss, Duisburg, Ratingen, Erkrath and the Neanderthal find site, Cologne and Krefeld are OUT.
Region: western_europe.

- Dates: the first mention ("Dusseldorp") is in a document of 1135 to 1159: approximate. Catholic Berg took the Gregorian calendar in November 1583. Edge events: the battle of Worringen (June 1288; outside the area: OUT) and the town
  rights (14 August 1288) in `1288_1805`; Berg passes to France and Murat enters (March 1806) in `1806_1918`; the November 1918 council in `1806_1918`; the Spartacist seizure (January 1919) in `1919_1945`; the American entry (17 April
  1945) in `1919_1945`; the state capital decision (1946) in `1946_present`.
- The OUT rule covers each court and government seated in the city: the counts and dukes of Berg and Jülich-Cleves-Berg, the Palatine electors (Johann Wilhelm's court to 1716), the Grand Duchy of Berg (1806–1813), the Prussian
  Regierungsbezirk and the Rhine province's diet, the state of North Rhine-Westphalia (from 1946): laws, dynastic events, wars elsewhere, state elections. Their palaces, collections, monuments, the arrival of a seat, and acts about the
  city are IN. A court wedding with a public feast in the city (1585) is IN.
- Kaiserswerth before 1929 is IN as a place of the area; its imperial acts for the Empire are OUT, but the abduction of Henry IV (1062) and the sieges are IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the abduction of Henry IV (1062), the sieges of Kaiserswerth (1688–1689, 1702), the bombardment of 1758, the French capture (1795), Napoleon's visit (1811), the 1848–1849 unrest and
  barricades, the Spartacist months (1919), the Kapp days (1920), the French occupation (1921–1925), Schlageter's execution (1923), the separatist Bloody Sunday (1923), Peter Kürten's murders and arrest (1929–1930), Hitler at the Industry
  Club (1932), the book burning (1933), November 1938, the Degenerate Music exhibition (1938), the deportations from Derendorf (1941–), the air raids (1942–1943), Aktion Rheinland (April 1945), the hunger protests (1947), the Majdanek trial (1975–1981), the
  1987 or later RAF events only where they took place in the city (Detlev Rohwedder, 1991, in Oberkassel), the airport fire (1996), the Wehrhahn bombing (2000), the synagogue arson (2000), the Mannesmann trial (2004).
- Fairs, congresses and games held in the city are IN (the exhibitions of 1852, 1880, 1902, GeSoLei 1926, Schaffendes Volk 1937, drupa from 1951, the 2011 Eurovision contest, the 2017 Tour de France start, the 2023 Invictus Games,
  the World Cup 1974 and European Championship matches).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1288` | prehistoric finds inside the city, Germanic Rhine settlements, Suitbert's monastery at Kaiserswerth (about 695), the Gerresheim convent (about 870), the 1062 abduction, Barbarossa's palace (1184), Bilk's first mention, the first mention of the village, the Rhine toll, Gerresheim's basilica (1236) | 30 | ~30 |
| `1288_1805` | the town rights, the collegiate church, the town extensions (1384, 1394), the castle, the Black Mother of God, the Town Hall (1573), the 1585 wedding, the Counter-Reformation orders, the 1634 powder tower explosion, the first post and flying bridge, Jan Wellem's gallery, opera, lamps and statue, the sieges, Benrath palace, the Hofgarten (1769), the Karlstadt, the Art Academy (1773), Goethe at Pempelfort, the French occupation, the walls razed, the Königsallee, Heine's birth (1797) | 45 | ~130 |
| `1806_1918` | the Grand Duchy's capital, Napoleon's visit, the gallery lost to Munich, Prussia, the painting school, Mendelssohn and the music festivals, the carnival, the first railway (1838), Fliedner's deaconesses at Kaiserswerth (1836), Schumann (1850–1854), the Malkasten, the steel tube works, Henkel (1878), the Persil launch (1907), the Rhine bridges (1870, 1898), the main station (1891), the exhibitions, the theatre, the zeppelins, Fortuna (1895), the incorporations of 1908–1909 | 45 | ~190 |
| `1919_1945` | the Spartacists, the French occupation, Schlageter, the separatists, Kürten, the Wilhelm-Marx-Haus (1924), GeSoLei, the planetarium, the airport (1927), the 1929 incorporations, Klee's dismissal, the Nazi takeover, Schaffendes Volk, the 1938 events, the deportations, the raids, the resistance and the capture | 45 | ~130 |
| `1946_present` | the state capital, the denazification and hunger protests, the banks and trade fairs, the Beuys and ZERO years, Kraftwerk and Kling Klang, Beuys's dismissal (1972), the Dreischeibenhaus (1960), the Schauspielhaus (1970), the bridge family, the Japanese community, the U-Bahn (1981, 1988), the Rhine Tower (1982), the new Landtag (1988), the Rhine embankment tunnel (1993), the airport fire, Gehry's buildings, the arena, the Wehrhahn line (2016), Kö-Bogen, COVID-19 | 45 | ~250 |

Expected cards are a guide, not a target.

### Stockholm (2026-12-24)

Area: Stockholm municipality (Gamla stan with the palace and Storkyrkan, Riddarholmen, Norrmalm, Östermalm, Södermalm, Kungsholmen, Djurgården, Vasastan, the southern and western suburbs with Skogskyrkogården, Vällingby and Kista, Bromma airport) plus Solna
(Karolinska, Ulriksdal, Haga, Råsunda, Friends Arena) and Ekerö (Drottningholm, Birka on Björkö, Hovgården on Adelsö). Sigtuna with Arlanda, Uppsala, Södertälje, Nacka with Stäket, Lidingö, Vaxholm, Sundbyberg and Gripsholm are OUT.
Region: western_europe.

- Dates: Sweden used the Julian calendar to 1700, its own calendar in 1700–1712, the Julian calendar again to February 1753, then the Gregorian: convert only when the year changes. The founding story (the floating log, the
  revenge for Sigtuna) is legend: leave it out. Birka's dates (about 750 to 975) are approximate. The Käpplinge murders (1389) are `disputed`. Edge events: the first written mentions (1252) in `1252_1520`; the
  Bloodbath (November 1520) in `1252_1520`; Gustav Vasa's siege (1521–1523) in `1521_1717`; Charles XII's death (1718; outside: OUT) and the 1719 events in `1718_1849`; the 1848 March riots in `1718_1849`; the end of the war (May 1945) in
  `1850_1945`.
- The OUT rule covers the crown, the council, the Estates and the Riksdag, the union kings and regents, and the government: accessions, coronations, national laws, wars elsewhere, royal weddings and births, elections. The palaces, a new seat in the city, city laws
  and royal events with a city stage (the palace fire, an assassination, a riot at a funeral) are IN. The Nobel Prizes each year are OUT; the first ceremony, the foundation and firsts of the event are IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): Ansgar at Birka (829–831, 852), the sieges of the city (1389–1395, 1434–1436, 1471 Brunkeberg, 1501–1502, 1517–1520), the Bloodbath, Gustav Vasa's entry (1523), the iconoclast riot (1524), the Storkyrkan
  debates, the Vasa sinking (1628), the palace fire (1697), the plague (1710), the Dalecarlian march (1743), the executions of 1756, the coup of 1772, the shooting of Gustav III (1792), Ankarström, the coup of 1809, the killing of Axel von Fersen (1810), the
  Crusenstolpe riots (1838), the March riots (1848), the 1909 general strike in the city, the Courtyard crisis (1914), the 1917 hunger riots, the Kreuger crash (1932), the Soviet bombs on Eriksdal (1944), the Easter riots (1948, 1951), the elm battle (1971), the Norrmalmstorg robbery (1973), the embassy siege (1975), Palme's murder (1986), Anna Lindh's murder (2003), the 2010 bombing, the Husby riots (2013), the lorry attack (2017), the school strike
  (2018), the Koran burnings (2023).
- International congresses, fairs and games held in the area are IN (the 1866, 1897, 1909 and 1930 exhibitions, the 1912 Olympics, the 1956 equestrian Olympics, the 1958 final, the 1917 socialist conference, the 1950 peace appeal, the 1967 Russell Tribunal, the 1972 UN
  conference, the 1984–1986 and 2019 security talks, Eurovision 1975, 2000, 2016).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1252` | the island's land rise, the Stone Age sites inside the area, the Bronze Age cairns, the Iron Age hillforts, Helgö in Ekerö, Birka's trade town, garrison and graves, Hovgården and the Adelsö rune stone, Ansgar, Adam of Bremen, the Sigtuna raid (1187; OUT), Bromma and Solna round churches | 30 | ~35 |
| `1252_1520` | Birger Jarl's town, the Klara convent, the Greyfriars on Riddarholmen, Storkyrkan (1279, 1306), the castle Tre Kronor, the Magnus Eriksson town law, the Black Death, the great fires, the Käpplinge murders, the Hanseatic holding, Engelbrekt, Brunkeberg, St George and the Dragon (1489), the first printed book (1483), the end of the German half of the council (1471), the sieges, the Bloodbath | 45 | ~100 |
| `1521_1717` | the siege and entry, the Reformation, the Vädersolstavlan (1535), the executions, the convents closed, the 1625 fire, the Vasa, the city governor (1634), the street plan and the ore suburbs, the capital's status, the House of Nobility, the Bank of Sweden (1668), Drottningholm (1662–), the witch trials (1676), the navy yard, Katarina church (1695) and the 1723 fire (next era), the palace fire, the plague | 45 | ~170 |
| `1718_1849` | the Russian threat (1719), the palace rebuilt (1754), the 1723, 1751 and 1759 fires, the Academy of Sciences (1739), the observatory (1753), the coup, the Royal Opera (1782), Drottningholm's theatre (1766), Bellman, the masquerade, Fersen, the Karolinska Institute (1810), the first steamers, Djurgården, the cholera (1834), Slussen (1850 is next era), the Aftonbladet riots, Jenny Lind, the 1848 riots | 45 | ~190 |
| `1850_1945` | Nils Ericson's Slussen, gas light, the waterworks (1861), the railways and Central Station (1871), the Lindhagen plan (1866), the National Museum, Ericsson, Nobel's Heleneborg explosion (1864), the telephone tower, Skansen (1891), the Katarina lift, Gröna Lund, the 1897 fair, the Nobel Prize, the Olympics, AIK and Djurgården, City Hall (1923), the Concert Hall, the 1930 fair, Skogskyrkogården, the Western Bridge (1935), Bromma airport, the war years | 45 | ~270 |
| `1946_present` | the metro (1950), Vällingby (1954), the Hötorget towers, the Klara clearance, the Vasa raised (1961), right-hand traffic in the city (1967), the elm battle, Sergels torg, the 1970s crimes, ABBA, Palme, the Globe (1989), the Vasa Museum (1990), the UNESCO listings, the Million Programme suburbs, the congestion charge (2006–2007), Citybanan (2017), the new Karolinska, the new Slussen, the attacks, COVID-19, the gang shootings, the 2020s venues | 45 | ~270 |

Expected cards are a guide, not a target.

### Munich (2026-12-24)

Area: the city as it is today, all 25 districts (the Altstadt with the Marienplatz, Frauenkirche and Residenz, the Lehel, Maxvorstadt, Schwabing, the English Garden, Au, Haidhausen, Giesing with Stadelheim, Sendling, the Theresienwiese, Nymphenburg, Pasing with Blutenburg,
Oberföhring, Riem, the Olympic Park, Fröttmaning, Allach) plus the town of Dachau (the palace, the artists' colony, the camp) and Oberschleissheim (the palaces, the airfield). Freising, the present airport, Fürstenfeldbruck, Garching, Starnberg, Pullach, Grünwald and Putzbrunn
are OUT.
Region: western_europe.

- Dates: Catholic Bavaria took the Gregorian calendar in October 1583. Edge events: the Augsburg ruling on the market and bridge (14 June 1158) in `1158_1505`; the primogeniture law (1506; OUT as an act for the duchy) and the reunited capital in `1506_1805`;
  the kingdom proclaimed (1 January 1806) in `1806_1918`; the revolution (7–8 November 1918) in `1806_1918`; Eisner's murder (February 1919) in `1919_1945`; the liberation of Dachau (29 April) and the American entry (30 April 1945) in `1919_1945`;
  the Dachau trials (from November 1945) by year.
- The OUT rule covers each court and government seated in the city: the dukes, electors and kings of Bavaria, the emperor Ludwig IV when he sat there, the Bavarian state (from 1918), the Nazi Party's leadership (acts for the party or Reich): laws, accessions,
  dynastic weddings, wars elsewhere, elections. Their palaces, museums, squares, monuments, city laws, and events with a city stage are IN. The Reinheitsgebot (1516) was issued at Ingolstadt: OUT.
  Dachau camp: its founding, structure, prisoner groups, subcamp events inside the area, executions, epidemics, liberation, trials and memorial are IN; orders for the whole camp system are OUT. Dachau and other atrocity scenes must be sober: no comic scene about victims.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the pogroms (1285, 1349), the burgher risings (1385, 1397–1403), the Swedish occupation (1632), the plague (1634), the Austrian occupations (1705, 1742–1744), the Sendling massacre (25 December 1705), the
  Treaty of Nymphenburg (1741), Mozart's Idomeneo (1781), the French (1800), Lola Montez and the 1848 events, the beer riots (1844, 1888), the 1918 revolution, the Soviet Republic and its fall (1919), the putsch (1923) and trial (1924), Hitler's early
  meetings in the city (1919–1920), the Dachau camp (1933), the Röhm arrests at Stadelheim (1934), the Degenerate Art show (1937), the main synagogue pulled down (June 1938), the Munich Agreement (1938), the November 1938 speech, Elser's bomb (1939), the deportations (1941–),
  the White Rose (1943), the air raids, the Freedom Action (April 1945), the air disaster (1958), the bomber crash (1960), the Schwabing riots (1962), the 1970 arson and airport attack, the Olympic attack (1972; the last act was at Fürstenfeldbruck), the
  Oktoberfest bomb (1980), the refugees' welcome (2015), the 2016 shooting, the NSU trial (2013–2018), the 2024 shooting at the Israeli consulate, the 2025 car attack.
- International congresses, fairs and games held in the area are IN (the 1854 and 1908 exhibitions, the 1960 Eucharistic Congress, the 1972 Olympics, the 1974 final, Euro 1988, 2006, 2020 and 2024 matches, the Security Conference as its founding and city events).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1158` | the Bronze Age hoards and graves, the Celtic and Roman farms inside the city, the Bavarian row graves (Aubing, Sendling, Giesing), the first mentions of Pasing (763), Schwabing and Sendling (782), Oberföhring and its bridge, Dachau (805), Schäftlarn's 'Munichen' monks, Schleissheim (775) | 30 | ~30 |
| `1158_1505` | the bridge and market, the 1180 ruling, the wall, the Wittelsbach seat (1255), the Alter Hof, St Peter, the Isar gate and the second wall, the Heilig-Geist hospital, the pogroms, the fire (1327), the salt monopoly (1332), the risings, the plague, the Old Town Hall (1470–), the Frauenkirche (1468–1494), Erasmus Grasser, the first printing (1482), the brewers' rules (1487), the Passion and Schäffler dances (legend: check) | 45 | ~90 |
| `1506_1805` | the Residenz, the Antiquarium, the Hofbräuhaus (1589), St Michael (1583–1597), the Jesuit college, the 1568 wedding feast, the witch burnings (1600), Gustavus Adolphus, the Marian column (1638), the opera, Theatinerkirche, Nymphenburg and its porcelain, Schleissheim, the Asam church, Dachau palace, the Cuvilliés Theatre (1753), the Academy of Sciences (1759), Rumford and the English Garden (1789), the walls opened (Karlstor 1791), the first Protestant citizen (1801) | 45 | ~190 |
| `1806_1918` | the kingdom's buildings, the Oktoberfest (1810), the National Theatre (1818, fire 1823), the Glyptothek and Alte Pinakothek, the university moves (1826), the Ludwigstrasse, Bavaria (1850), the railway (1839), Lola Montez, the Glaspalast, cholera (1854, 1873) and Pettenkofer's sewers, Wagner premieres, the tram, the New Town Hall, the Jugendstil and Secession, the Blue Rider, the Deutsches Museum, 1860 München and FC Bayern, BMW, Hellabrunn, Lenin and Kandinsky in Schwabing, the revolution | 45 | ~290 |
| `1919_1945` | Eisner, the Soviet Republic, the early Nazi Party, the putsch, the Brown House, the Glaspalast fire (1931), Thomas Mann's exile, Dachau, the House of German Art, the synagogue, the Agreement, Elser, Riem airport (1939), the White Rose, the bombings, the forced labour, the liberation | 45 | ~190 |
| `1946_present` | the rebuilding, Radio Free Europe, the air disaster, the Schwabing riots, the U-Bahn and S-Bahn (1971–1972), the pedestrian zone, the Olympics, the BMW tower, the Oktoberfest attack, the Gasteig, the Pinakothek der Moderne, the new synagogue (2006), the Riem fair, the Allianz Arena, Bayern's titles, the tower vote (2004), the second S-Bahn tunnel, the NS Documentation Centre (2015), the attacks, COVID-19 at Webasto (Stockdorf: OUT), the 2020s | 45 | ~290 |

Expected cards are a guide, not a target. The capital of Bavaria and of the Nazi movement: the world grid holds many of the national events.

### Dublin (2026-12-24)

Area: County Dublin as decided: Dublin city (the Castle, Christ Church, St Patrick's, Trinity, the Liberties, the quays, Phoenix Park, Glasnevin, Kilmainham, Clontarf, Ballymun, Docklands), Dún Laoghaire–Rathdown (Kingstown, Dalkey, Booterstown, Sandyford), Fingal (Swords, Howth,
Lusk, Malahide, Balbriggan, Skerries, the airport, Lambay) and South Dublin (Tallaght, Lucan, Clondalkin, Rathfarnham). Bray, Maynooth, Leixlip, Celbridge, Naas, Tara and Drogheda are OUT.
Region: western_europe.

- Dates: Ireland used the Julian calendar to September 1752 with the year from 25 March: give the modern year. Irish annals before about 1013 are often one or more years early: use the corrected year. Tradition only (St Patrick's visit in 448): leave it out or `disputed`. Edge events:
  the longphort (841) in `841_1169`; the capture by Strongbow and Diarmait (September 1170) in `1170_1648`; the battle of Rathmines and Cromwell's landing (August 1649) in `1649_1800`; the Union in force (1 January 1801) in
  `1801_1912`; the Lockout (August 1913) in `1913_1922`; the Four Courts and O'Connell Street fighting (June–July 1922) in `1913_1922`; the Free State in force (6 December 1922; OUT as a national act, unsure: list).
- The OUT rule covers the Norse kings of Dublin outside the town, the Lordship and Kingdom of Ireland's government in the Castle (lord lieutenants, acts for Ireland), the Irish Parliament (to 1800), the Dublin Castle administration (to 1922), Dáil and government (from 1922), and the
  archbishops' acts for the province: laws, elections, accessions, campaigns elsewhere, treaties. The buildings, the corporation and guilds, acts about the city (the Wide Streets Commission), and events with a city stage are IN. The first Dáil's meeting at the Mansion House (1919) is IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Viking expulsion (902) and return (917), the sacks (944, 980–981, 1000), Clontarf (1014), Strongbow's capture (1170) and the 1171 siege, Henry II's winter (1171–1172), Black Monday (1209, tradition), Bruce's
  approach (1317), Simnel's crowning (1487), Silken Thomas's siege (1534), the martyrs, the powder explosion (1597), the 1641 plot, Rathmines (1649), James II's parliament and William's entry (1689–1690), the Volunteers at College Green (1779), the 1798 arrests and executions, Emmet's rising (1803), George IV's
  visit (1821), the Clontarf meeting ban (1843), the 1848–1849 and 1867 events in the county (Tallaght), the Phoenix Park murders (1882), the Playboy riots (1907), the Lockout, the Church Street collapse (1913), Howth and Bachelor's Walk (1914), the Rising and executions (1916), Ashe's funeral
  (1917), the sinking of the RMS Leinster (1918), Bloody Sunday (1920), the Custom House (1921), the Castle handover (1922), Collins's funeral (1922), O'Higgins's murder (1927), the Eucharistic Congress (1932), the 1941 bombings, the Pillar blown up (1966), the embassy burned (1972), the bombings (1972–1974), the
  papal mass (1979), Stardust (1981), Guerin (1996), the 2006 and 2023 riots.
- International congresses and games held in the area are IN (the 1853, 1865 and 1907 exhibitions, the Tailteann Games (1924), the Eurovision contests held in the city, the 2003 Special Olympics, EU councils held at the Castle, the 1998 Tour de France start).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre841` | the Mesolithic middens (Howth, Dalkey Island, Sutton), the Neolithic tombs of the hills, Bronze Age gold and graves, Drumanagh and the Roman finds, the Liffey fish traps, Ath Cliath and Dubhlinn, Lusk, Swords, Finglas, Tallaght (769–774) and the Céli Dé, Clondalkin, Glasnevin, the first Viking raid on Lambay (795) and Howth (821) | 30 | ~50 |
| `841_1169` | the longphort, Olaf and Ivar, the Kilmainham graves, the expulsion and return, Wood Quay's plots, Sitric's coins (about 997), the sacks, Clontarf, Christ Church (about 1030), the bishops, the wall, St Mary's Abbey (1139), All Hallows (1166), the Thingmote, the slave trade, the Synod seat (1152) | 45 | ~80 |
| `1170_1648` | the charters, St Thomas's, St Patrick's (1191, 1220), the Castle (1204), the mayor (1229), the bridge, the friaries, the water supply (1244), Bruce, the Black Death, the 1320 university, Simnel, Silken Thomas, the dissolution, the relics burned (1538), Archbishop O'Hurley (1584), Trinity (1592), the 1597 explosion, the custom house, the first theatre (1637), the 1641 plot, the siege of 1646–1647 | 45 | ~150 |
| `1649_1800` | Cromwell, the Royal Hospital (1680), Phoenix Park (1662), Smock Alley (1662), the quays and bridges, the Huguenots, Marsh's Library (1707), the Linen Hall, Parliament House (1729), Dr Steevens' and the Rotunda (1745), Swift, the Messiah (1742), Guinness (1759), the Wide Streets Commission (1757), Leinster House, Gandon's Custom House and Four Courts, the canals, the Royal Dublin Society, the frost (1740), the Volunteers, the 1798 arrests, the Union votes (unsure: list) | 45 | ~220 |
| `1801_1912` | Emmet, Nelson's Pillar (1809), the GPO (1818), Kingstown harbour, the Bottle Riot (1822), the zoo (1831), the first railway (1834), Glasnevin cemetery (1832), the cholera, the Catholic University (1854), the National Gallery (1864), the Vartry water (1868), the 1853 and 1865 fairs, the trams, the GAA at Croke Park, the Phoenix Park murders, the National Library and Museum (1890), Bloomsday (1904), the Abbey (1904), the 1907 crown jewels theft, the Marconi and Volta cinema (1909) | 45 | ~270 |
| `1913_1922` | the Lockout, Church Street, the Citizen Army and Volunteers, Howth, the war hospitals, the Rising day by day, the executions, the 1918 flu, the Leinster, the first Dáil, the Squad's killings, Bloody Sunday, Kevin Barry (1920), the Custom House, the truce, the handover, the Four Courts, the executions of November 1922 | 45 | ~130 |
| `1923_present` | the Civil War's last acts in the county, 2RN radio (1926), the Gate (1928), the new suburbs (Marino, Crumlin, Cabra), the Congress, the airport (1940), the bombs, Busáras (1953), the Theatre and Film festivals, Ballymun (1966–2004), the Pillar, Wood Quay (1978), DART (1984), the Millennium (1988), Temple Bar, the IFSC, Croke Park rebuilt, the Spire (2003), Luas (2004), the Port Tunnel, the Beckett Bridge (2009), the 2011 royal visit, the docklands firms, Portrane and Regina Coeli homes, the 2023 riot, the 2020s | 45 | ~290 |

Expected cards are a guide, not a target.

### Córdoba (2026-12-24)

Area: the municipality of Córdoba in Andalusia (the Mosque–Cathedral, the Alcázar, the Roman bridge and the Calahorra, the Judería, the Axerquía, the Roman temple, Cercadilla, Medina Azahara, Medina Alzahira and the caliphal suburbs, the Sierra hermitages, Alcolea with its bridge, Santa María de Trassierra,
El Higuerón, Cerro Muriano's part of the municipality, the airport). Montilla, Lucena, Almodóvar del Río, Adamuz, Cabra, Seville, Granada and Córdoba in Argentina are OUT.
Region: western_europe. Also grep the west_asia and north_africa cells: al-Andalus events may be there. Grep "Córdoba", "Cordoba", "Cordova", "Corduba" and "Qurtuba".

- Dates: Claudius Marcellus's founding (169 or 152 BCE) is `disputed`. Convert Hijri dates per policy.md: a Hijri year that covers two CE years with no month is approximate. Castilian documents use the Spanish Era (minus 38) to 1383: convert. Gregorian calendar from October 1582.
  Edge events: Mughith's capture (autumn 711) in `711_1030`; the caliphate abolished (November 1031) in `1031_1235`; the Castilian capture (June 1236) in `1236_1807`; the French sack (June 1808) in `1808_present`.
- The OUT rule covers each court seated in the city: the Roman governors of Baetica, the governors of al-Andalus (from 716), the Umayyad emirs and caliphs, al-Mansur (campaigns elsewhere are OUT), the Almohad court of 1162, the Catholic Monarchs' stays during the Granada war, and the province (from 1833):
  accessions, campaigns, embassies about other lands, laws. The rulers' works in the city (the mosque's enlargements, Medina Azahara, libraries, pavements, the mint), embassies received at Medina Azahara as city scenes, riots, sieges and the persecution or execution of people in the city are IN. The taifa of the
  Jahwarids is a city government: IN.
- Persons: card a birth or death in the city only for persons whom the city is known for (Seneca, Lucan, Ibn Hazm, Averroes, Maimonides, Góngora, Manolete); a scholar's book is a card only when written in the city with a sourced year.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Roman civil-war siege and Caesar's sack (45 BCE), Agila's defeat (550), Leovigild's capture (572), the capture of 711, the battle of al-Musara (756), the revolt of the Suburb (818), Ziryab (822), the martyrs (850–859), the Viking alarm only if in the city, the
  caliphate proclaimed (929; mosque of Córdoba), Medina Azahara (936), the embassies (949, 956), the bells of Santiago (997), the 1009 revolution and the sack (1010–1013), the taifa, the Sevillan capture (1070), the Almoravids (1091), the 1121 revolt, Alfonso VII's entry (1146), the
  Almohads (1148), Averroes's exile (1195), the capture of 1236, the siege of 1368, the 1391 pogrom, the 1473 massacre, the Inquisition (1482) and Lucero's burnings, the 1506 riot, Columbus's audiences (1486), the 1652 bread riot, the plagues, the sack of 1808, Gómez's Carlist raid (1836), the battle of
  Alcolea (1868), the 1919 strikes, the July 1936 coup in the city and its shootings, the 1937–1939 bombings, the 1979 Communist mayor, the 1996 police murders, the 2025 fire in the Mosque–Cathedral.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre711` | the Bronze Age and Tartessian hill settlement (Colina de los Quemados), Corduba's founding, the winter quarters, the siege and sack, Colonia Patricia, the walls and forum, the bridge, the theatre, the temple, the aqueducts, the amphitheatre, the Senecas and Lucan, Cercadilla (about 293–305), Hosius, the early martyrs, St Vincent's church, the Visigoths and Byzantines, Theodemir's palace | 30 | ~50 |
| `711_1030` | the capture, the capital, the bridge repaired (719), Abd al-Rahman I, the Great Mosque and its enlargements, Rusafa, the Suburb revolt, Ziryab, the mint, the martyrs, the caliphate, Medina Azahara, the embassies, the library, Abulcasis, the astronomers and poets, Medina Alzahira, the bells, the revolution and sack, the last caliphs | 45 | ~130 |
| `1031_1235` | the Jahwarids, Wallada and Ibn Zaydun, Ibn Hazm, the Sevillan capture, the Almoravids, al-Ghafiqi, the burning of al-Ghazali's books (1109), Averroes, Maimonides, the 1121 revolt, the 1146 entry, the Almohad capital plan, the Calahorra, the last Muslim rulers | 45 | ~50 |
| `1236_1807` | the capture and the mosque made cathedral, the parish churches, the fuero, the synagogue (1315), the Alcázar (1328), the 1368 siege, the pogroms, the Inquisition, the cathedral nave (1523–1607), the royal stables, the Puerta del Puente, Góngora, the Corredera (1683), the plagues (1649), the 1652 riot, the Triunfo columns, the leather trade, the Mercy convent, the academies, the earthquake of 1755 | 45 | ~150 |
| `1808_present` | the sack and occupation, the convents closed, the 1836 raid, the railways (1859, 1868), Alcolea, the Gran Capitán, Julio Romero de Torres, Manolete, the excavation of Medina Azahara (1911), the patio contest (1921), the war, the housing estates, the UNESCO listings (1984, 1994, 2012, 2018), the university (1972), Anguita, the AVE (1992), the new bridges, the Archaeological Museum, the 2010 floods, the 2016 culture bid (2011), the 2025 fire | 45 | ~200 |

Expected cards are a guide, not a target. The world grid holds many caliphal events; the city cards are the buildings, the riots, the sieges and the scholars.

### Copenhagen (2026-12-24)

Area: Copenhagen and Frederiksberg municipalities (Slotsholmen, the Old Town, Christianshavn with Christiania, Nyboder, Kastellet, Vesterbro, Nørrebro, Østerbro, Valby, Ørestad), Amager with Kastrup airport and Dragør, and Kongens Lyngby.
Roskilde, Helsingør, Malmö, Hillerød and Køge Bay's battles are OUT. Region: western_europe.

- Dates: Denmark took the Gregorian calendar on 1 March 1700. Absalon's founding (1167) is traditional: `disputed` or approximate as the source says. Edge events: the siege ends (July 1536) in `1536_1727`; the Great Fire (October 1728) in
  `1728_1848`; the constitution (June 1849; OUT as a national act, unsure: list); the Shellhus raid (March 1945) and the liberation (May 1945) in `1945_present`.
- The OUT rule covers the crown, the council, the Rigsdag and Folketing, the government, and rule over Norway, Iceland and the colonies: accessions, national laws, wars elsewhere, royal weddings and births. Palaces, city laws, sieges and court events with a city stage are IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Hanseatic captures (1249, 1368), the siege of 1535–1536, the Swedish siege and storm (1658–1660), the plague (1711), the fires (1728, 1794, 1795), Struensee's execution (1772), the battle of 1801, the
  bombardment (1807), the 1819 anti-Jewish riot, the cholera (1853), the Battle of the Common (1872), the 1918 stock exchange storm, the Easter Crisis (1920), the German entry (1940), the People's Strike (1944), the Shellhus raid, the founding of Christiania (1971), the 1993 Nørrebro shots, the Youth House riots (2007), the
  2015 and 2022 shootings, the Exchange fire (2024).
- Congresses, exhibitions and games held in the area are IN (the 1888 exhibition, the 1910 Socialist congress, the 1995 UN social summit, the 2009 climate conference, Euro 2020 matches, Eurovision 1964, 2001, 2014).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1167` | Stone Age sites on Amager and at Valby, the fishing village Havn, the first mention (1043), the early church and graves | 30 | ~20 |
| `1167_1535` | Absalon's castle, the charters (1254), the Hanseatic raids, the new castle, the royal purchase (1417), the friaries, the university (1479), the guilds, the first printed book, the iconoclasm (1530) | 45 | ~70 |
| `1536_1727` | the siege, the Reformation, Christian IV's buildings (Rosenborg, the Exchange, the Round Tower), Christianshavn, Nyboder, the siege of 1658–1660, Kastellet, Nyhavn, the 1689 opera fire, street lamps, Tycho and Ole Rømer, the plague, the first theatre (1722) | 45 | ~150 |
| `1728_1848` | the fires, Christiansborg, Frederiksstaden, the Royal Theatre, the botanical garden, Struensee, the naval battles, the bombardment, Bertel Thorvaldsen, Andersen, Kierkegaard, the banks, Tivoli (1843), the first railway (1847), Carlsberg (1847) | 45 | ~160 |
| `1849_1944` | the walls opened, the cholera, water and gas, the bridge quarters, the trams, the Glyptotek, City Hall (1905), the Little Mermaid (1913), the airport (1925), Bohr's institute (1921), the strikes, the occupation, the rescue of the Jews | 45 | ~250 |
| `1945_present` | the liberation, the Finger Plan (1947), Louis Poulsen and design, the pedestrian street (1962), Christiania, the squatters, the metro (2002), the Øresund Bridge (2000), the Opera (2005), the harbour baths, the attacks, the climate conference, the Exchange fire | 45 | ~240 |

Expected cards are a guide, not a target.

### Palermo (2026-12-24)

Area: the comune of Palermo (the Kalsa, Albergheria with the Norman Palace, Capo, Vucciria, the Cala, Monte Pellegrino, Mondello, the Favorita, Zen) plus Monreale, Bagheria and Solunto. The airport at Punta Raisi, Capaci, Cefalù, Agrigento, Segesta and Corleone are OUT.
Region: western_europe. Also grep the north_africa cells for the Muslim centuries.

- Dates: convert Hijri dates for 831–1071. Gregorian calendar from October 1582. Edge events: the Muslim capture (831) in `831_1071`; the Norman capture (January 1072) in `1072_1281`; the Vespers (30 March 1282) in `1282_1733`; the Bourbon entry (1734) in `1734_1859`; Garibaldi's
  entry (27 May 1860) in `1860_1945`.
- The OUT rule covers the emirs, the Norman and Hohenstaufen kings, the viceroys, the Sicilian parliament (to 1816 and 1848–1849) and the Sicilian Region (from 1947): laws, wars elsewhere, dynastic events. The royal buildings, the court's works in the city, and city revolts are IN. Mafia events count only when they happen in the area; the
  Capaci bombing (1992) is OUT (list it), the funerals in the city are IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Roman capture (254 BCE), the Gothic and Byzantine captures, the siege of 831, the Norman siege, Roger II's coronation (1130, unsure: list), the 1160–1161 revolts, the Vespers, the Jews' expulsion (1492–1493), the 1516–1517 and 1647 revolts, the autos-da-fé, the plague of 1624
  and Santa Rosalia, the earthquakes (1726, 1823, 1940, 1968), the risings of 1820, January 1848 and April 1860, Garibaldi, the 1866 revolt, Petrosino's murder (1909), the bombings and the American entry (1943), the bread massacre (1944), Ciaculli (1963), the murders of Mattarella, La Torre, Dalla Chiesa and Chinnici, the
  Maxi Trial (1986–1987), via D'Amelio (1992), Puglisi (1993), Provenzano's and Messina Denaro's arrests only where in the area (2023).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre831` | the Addaura cave engravings, Phoenician Ziz, the walls, Solunto, the Punic wars, Roman Panormus, the early bishops, the Vandals, Goths and Byzantines | 30 | ~40 |
| `831_1071` | the siege, the mosque, the Kalsa (937), the revolts, Ibn Hawqal's visit (973), the palaces, the Pisan raid (1063) | 30 | ~30 |
| `1072_1281` | the Norman capture, the Palatine Chapel, the Martorana, San Giovanni degli Eremiti, the Zisa and Cuba, the cathedral (1185), Monreale, al-Idrisi, the silk workshop, the revolts, Frederick II | 45 | ~70 |
| `1282_1733` | the Vespers, the Chiaramonte palace, the Inquisition, the big hospital, the Cala, the Quattro Canti, the Pretoria fountain, the Capuchin catacombs, the plague, the revolts, the Jesuits, Serpotta, Villa Palagonia (1715) | 45 | ~130 |
| `1734_1859` | the academy, the observatory (1790) and Ceres (1801), the botanical garden (1795), the court in exile, Bentinck, the Chinese Palace, the Florio firm, the cholera (1837), the 1820 and 1848 risings | 45 | ~110 |
| `1860_1945` | Garibaldi, the 1866 revolt, the railway, the Teatro Massimo (1897), the Politeama, the 1891 exhibition, the Florios and Liberty villas, the port, the bombings, the 1943 capture | 45 | ~150 |
| `1946_present` | the "Sack of Palermo", the Mafia wars, the Maxi Trial, 1992, the Palermo Spring, the Massimo reopened (1997), the Vucciria, the trams, the UNESCO listing (2015), Manifesta (2018), the Capital of Culture, football | 45 | ~180 |

Expected cards are a guide, not a target.

### Lübeck (2026-12-24)

Area: the Hanseatic City of Lübeck as it is today (the old-town island with St Mary's, the cathedral, the Holsten Gate and the Burgtor, St Lorenz, St Jürgen, Travemünde with Priwall, Old Lübeck (Alt Lübeck) at the Schwartau mouth, Schlutup, Blankensee airport). Hamburg, Ratzeburg, Neustadt
(the Cap Arcona) and Schwartau are OUT. Region: western_europe.

- Dates: Protestant Lübeck took the Gregorian calendar in 1700. Tree-ring dates give the buildings' years: use them. Edge events: Adolf II's founding (1143) in `1143_1225`; Henry the Lion's refounding (1159) there; the imperial freedom (June 1226) in `1226_1529`; the Reformation (1530–1531) in
  `1530_1805`; the French storm (6 November 1806) in `1806_1936`; the loss of statehood (1 April 1937) in `1937_present`.
- City status: Lübeck was a free city (1226–1937): its council, laws, guild revolts and constitutions are IN. The Hanseatic diets held in the city are IN as meetings (their decisions, and the League's wars and offices elsewhere, are OUT). The bishops' and Holstein's acts outside the city are OUT.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the sacks of Old Lübeck (1127, 1138), the fire of 1157, the Danish years (1201–1226), the fires (1251, 1276), the plague (1350, 1367), the Butchers' revolt (1380–1384), the old council's exile (1408–1416), Bernt Notke's Dance of Death (1463), Wullenwever (1533–1535), the Peace of Lübeck (1629), the
  last Hanseatic diet (1669), the 1806 battle and sack, the 1843–1848 unrest, the vaccine disaster (1930), the air raid (28–29 March 1942), the Lübeck martyrs' arrest, the British entry (2 May 1945), the refugees, the synagogue arsons (1994, 1995), the hostel fire (1996).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1143` | Slavic Liubice, its ring wall, church and mint, Henry of the Obotrites, the sacks | 25 | ~12 |
| `1143_1225` | the founding, the fire, Henry the Lion, the bishop's seat (1160), the cathedral, the first charters, Barbarossa (1181, 1188), the Danes | 30 | ~25 |
| `1226_1529` | the freedom, the Lübeck law, St Mary's, the Holy Spirit Hospital (1286), the salt road and the Stecknitz Canal (1398), the diets, the revolts, the Holsten Gate (1478), the Dance of Death, the printers, the merchants' houses | 45 | ~150 |
| `1530_1805` | the Reformation, Bugenhagen, the Katharineum, Wullenwever, the Adler von Lübeck (1566), the Schiffergesellschaft, the bastions, the Peace, Buxtehude and Bach (1705), the last diet, the orphanage, the first newspaper (1751) | 45 | ~110 |
| `1806_1936` | the sack, the French department, the railway (1851), the gate saved (1863), the Elbe–Lübeck Canal (1900), the blast furnace, Mann's Buddenbrooks, Travemünde's seaside and flying, the theatre (1908), the 1926 jubilee, the vaccine disaster | 45 | ~150 |
| `1937_present` | the end of statehood, the raid, the refugees, the fallen bells, the border zone, the ferry port, the music academy, the UNESCO listing (1987), the forged frescoes (1952), the arsons, the Hansemuseum (2015), the Grass and Brandt houses | 45 | ~130 |

Expected cards are a guide, not a target.

### Manchester (2026-12-24)

Area: Greater Manchester, all ten boroughs (Manchester, Salford, Trafford, Stockport, Tameside, Oldham, Rochdale, Bury, Bolton, Wigan) with the airport at Ringway. Liverpool, Warrington, Macclesfield, Quarry Bank at Styal and Saddleworth Moor's crimes outside the area are OUT. Region: western_europe.

- Dates: the year began on 25 March to 1751; Gregorian calendar from September 1752. Edge events: the charter (May 1301) in `1301_1760`; the Bridgewater Canal opens (July 1761) in `1761_1837`; the borough's incorporation (October 1838) in `1838_1893`; the Ship Canal opens (January 1894) in `1894_1945`; the Pan-African Congress (October 1945) in
  `1894_1945`.
- The OUT rule: Manchester was never a seat of a higher government. OUT = national laws and elections, wars elsewhere, strikes and trials outside the area. The court leet, the boroughs, the county council (1974–1986) and the combined authority are IN. Firms and inventions count when the work was done in the area.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the siege (1642), the Bolton massacre (1644), the Jacobites (1745), the cotton riots (1779, 1812, 1826), the Blanketeers (1817), Peterloo (1819), the cholera (1832), the Plug riots (1842), the Anti-Corn Law League, the Cotton Famine, the Manchester Martyrs (1867), the Free Trade Hall protest (1905), the
  Westhoughton pit disaster (1910), the 1940 Blitz, the Burnden Park disaster (1946), the 1957 and 1967 air crashes, the Moss Side riots (1981), the airport fire (1985), Strangeways (1990), the IRA bomb (1996), the Shipman murders, the Arena bombing (2017), the 2025 synagogue attack.
- Exhibitions, congresses and games held in the area are IN (the Art Treasures exhibition (1857), the first Trades Union Congress (1868), the 1887 jubilee exhibition, the 2002 Commonwealth Games).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1301` | the Bronze Age finds, Mamucium (about 79), Wigan's Coccium, the Saxon and Danish years (919), the Domesday entries, the barony, the first fairs (1222), the boroughs of Salford, Stockport and Wigan | 30 | ~40 |
| `1301_1760` | the charter, the collegiate church (1421), the Flemish weavers, the grammar school (1515), Chetham's Library (1653), the siege, John Dee, the first exchange (1729), the Mersey navigation, the infirmary (1752), John Wesley | 45 | ~110 |
| `1761_1837` | the canals, the first mills, Arkwright and Crompton, the Lit and Phil (1781), Dalton, gas light, the police commissioners, the Guardian (1821), Peterloo, the railway (1830), the cholera, the Mechanics' Institute (1824) | 45 | ~190 |
| `1838_1893` | the borough, the Free Trade Hall, Engels, the public library (1852), the Hallé (1858), Owens College (1851), Joule, the Town Hall (1877), the parks, Longdendale's water, the synagogues, Newton Heath and City football, Beyer Peacock | 45 | ~210 |
| `1894_1945` | the Ship Canal, Trafford Park (1896), Rutherford, the suffragettes, Old Trafford (1910), Rylands Library (1900), Hallé, the first airport (Barton, 1930; Ringway, 1938), the garden city Wythenshawe, Alcock and Brown's firm, the Blitz, the 1945 congress | 45 | ~210 |
| `1946_present` | the Baby computer (1948), the smokeless zone, Coronation Street (1960), Granada, the clearances, the Haçienda (1982), Factory Records, the Metrolink (1992), the bomb, graphene (2004), MediaCity, the football titles, the Arena | 45 | ~270 |

Expected cards are a guide, not a target.

### Glasgow (2026-12-24)

Area: the City of Glasgow (the Cathedral and High Street, the Merchant City, the Gorbals, Govan, Partick, Pollok, Easterhouse, Drumchapel) plus Clydebank, Paisley with the airport at Abbotsinch, and Rutherglen. Greenock, Port Glasgow, Dumbarton, Hamilton, Motherwell and Loch Katrine itself (the waterworks' opening is IN) are
OUT. Region: western_europe.

- Dates: Scotland's year began on 25 March to 1599; Gregorian calendar from September 1752. St Mungo (6th century) is mostly legend: card only what a source dates, `disputed`. Edge events: the burgh charter (1175–1178) in `1175_1706`; the Union riots (1706) in `1175_1706`; the Union (1707) is a world matter; the Comet (1812) in `1812_1887`; the
  1888 exhibition and City Chambers (August 1888) in `1888_1945`.
- The OUT rule: Glasgow was never a national seat. OUT = Scottish and British laws, wars elsewhere, the archbishops' acts for the province. The burgh, the city corporation and Strathclyde (1975–1996) acts about the city are IN. The 1638 General Assembly is IN as a meeting. Ships: launches of famous ships in the area are IN, their later life is
  OUT.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the battle of Langside (1568), the 1638 Assembly, the plague (1645–1646), the fires (1652, 1677), the malt tax riots (1725), the Jacobites (1745–1746), the weavers' strike and shootings at Calton (1787), the Radical War (1820), the cholera (1832), the Bread Riot (1848), the City Bank crash
  (1878), the Ibrox disasters (1902, 1971), the rent strikes (1915), George Square (1919), the Iona Community, the Clydebank Blitz (1941), the Cheapside Street fire (1960), the 1968 storm, the Upper Clyde work-in (1971), the bin strike army (1975), the Bible John and Ice Cream murders, the airport attack (2007), the Clutha crash (2013), the bin lorry crash (2014), the
  School of Art fires (2014, 2018), Kenmure Street (2021).
- Exhibitions, congresses and games held in the area are IN (the exhibitions of 1888, 1901, 1911 and 1938, the 1988 Garden Festival, the 1990 City of Culture, the 2014 and 2026 Commonwealth Games, COP26).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1175` | the Antonine Wall forts at the edge (Old Kilpatrick, Castlehill), the Clyde log boats, Govan's stones, the first cathedral (1136), Paisley Abbey (1163), Rutherglen's charter | 30 | ~25 |
| `1175_1706` | the charters and fair, the cathedral, the bridge, the university (1451), the archbishopric (1492), the Provand's Lordship, the Reformation, Langside, the Tolbooth (1626), the Assembly, the witches of Paisley (1697), the fires, the Merchants House, Port Glasgow's purchase, the Union riots | 45 | ~110 |
| `1707_1811` | the tobacco trade, the malt tax riots, the Foulis press and academy, Adam Smith, Watt's idea (1765), Black, the Clyde deepened, the Forth and Clyde Canal, the Trades Hall, the Chamber of Commerce (1783), the Royal Infirmary (1794), the Calton weavers | 45 | ~120 |
| `1812_1887` | the Comet, the Radical War, the Necropolis (1833), the first railways, the shipyards, Lister (1865), Kelvin, Loch Katrine's water (1859), Celtic and Rangers, the City Improvement Trust, the university at Gilmorehill (1870), Singer (1885), the Mitchell Library, the City Bank | 45 | ~210 |
| `1888_1945` | the exhibitions, the City Chambers, the subway (1896), Kelvingrove (1901), Mackintosh, the great liners, the annexations, Red Clydeside, the housing schemes, the Empire Exhibition, the Blitz | 45 | ~240 |
| `1946_present` | the Bruce plan, the last tram (1962), the motorway, the Red Road flats, the Burrell (1983), Celtic's homecoming (1967), the work-in, the subway reopened (1980), the "Miles Better" years, the City of Culture, the Riverside Museum, the attacks and disasters, COP26, the 2026 Games | 45 | ~260 |

Expected cards are a guide, not a target.

### Benin City (2026-12-24)

Area: Benin City in Edo State, Nigeria: the Oredo, Egor and Ikpoba-Okha local government areas (the Oba's palace, Ring Road (King's Square), Igun Street, Ogbe, Uselu, Ugbowo with the university, the airport), the Iya (the city walls and moats, with their outer enclosures round the city), and Ughoton (Gwato), the old river port.
Lagos, Sapele, Warri, Ife, Owo and the rest of Edo State (Auchi, Ekpoma, Okada) are OUT. The modern Republic of Benin (Dahomey) is another country: check each search hit. Region: subsaharan_africa.

- Dates: the king list and its reign years come mostly from Egharevba's *Short History of Benin* (1934) and are schematic before the 18th century. An event dated only from it: `(traditional date)` in the event, confidence `low`. The Ogiso kings, Oranmiyan and other founding legends are OUT. European visits and mission letters
  carry firmer dates; Portuguese dates before October 1582 are Julian. The Iya dates are radiocarbon: calibrated date first. Edge events: all of 1897 is in `1897_present` (the killing of Phillips's party, the capture, the fire, the Oba's surrender, trial and exile); the Gallwey treaty (1892) is in `pre1897`.
- The OUT rule covers the kingdom's court while Benin City is its seat (to 1897): accessions, deaths, court titles, the Oba's laws for the kingdom, and wars elsewhere (Idah, Eko/Lagos, Akure, Ekiti). An Oba's walls, gates, streets, palace, guild quarters, shrines and markets in the city are IN, and so are a rebellion or civil war fought in the city, a foreign visit to the city or Ughoton, and a
  European trade post or church there. From 1914 the Oba rules no state: restorations, coronations and deaths with a city stage are IN. The Mid-West Region, Bendel State and Edo State have their seat here (from 1963): their governors, elections and state laws are OUT unless the city is the subject.
- Bronzes: the looting (1897), the casters' work in the city, museums in the city and objects returned to the city or its palace are IN. Sales, displays and handovers elsewhere (London, Berlin, Abuja) are OUT.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the great wall and moat and the palace rebuilding of Ewuare, the first Portuguese visit (1472 or 1485–1486), the Portuguese church and mission (1515–1516), Windham and Pinteado (1553), Bird and Newton, and Welsh (1588–1591), the Capuchin mission (1651), the civil war and the ruined city seen by van Nyendael (about 1700), Landolphe's land grant at Ughoton (1778; his fort on Borodo island is OUT), Belzoni's death at Gwato (1823), Burton's visit (1862), the Gallwey treaty (1892), the 1897 killing, capture, fire, looting and trial, the restoration (1914), the water-rate protests (1937–1940), the capture by Biafran troops (August 1967), the "Republic of Benin" and the federal recapture (September 1967), the prison break of October 2020, the coronation of 2016, the protest at the new
  museum (MOWAA, November 2025).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1897` | the earthworks, the walls and nine gates, the palace, the guild quarters and Igun Street, the Portuguese and the church, Ughoton's trade posts, the English, Dutch, French and Capuchin visitors, the civil war, the queen mother's palace at Uselu, Burton, the treaty | 40 | ~70 |
| `1897_present` | the expedition, the British station and hospital, the golf course, the mission and Holy Aruosa church, the schools (Edo College, 1937), the restoration, the palace rebuilt, Egharevba and the museum, the water scheme, Goodwin's and Connah's digs, the regional capital (1963), the war, the university (1970), the teaching hospital, the stadium, the airport, the brewery, the moats listed and damaged, Erediauwa and Ewuare II, the returned bronzes, MOWAA | 45 | ~150 |

Expected cards are a guide, not a target.

### Aden (2026-12-24)

Area: Aden governorate, Yemen: Crater (Seera with its fort and island, the Tawila Tanks, the Aidrus mosque), Ma'alla, Tawahi (Steamer Point), Khormaksar with the airport, Sheikh Othman, Dar Saad, Al-Mansoura, Little Aden (Al-Buraiqa) with the refinery, Madinat ash-Sha'b (Al-Ittihad), the harbour and its roads.
Lahij, Abyan (Zinjibar), Perim, Socotra, Mocha, Sana'a and the Radfan mountains are OUT. Region: west_asia. Also grep the south_asia cells for the years under Bombay and India (1839–1937).

- Dates: convert Hijri dates for the Islamic centuries. Portuguese dates before October 1582 are Julian. The legends (Cain's grave, Shaddad's city) are OUT. The age of the Tanks is not known: `disputed`, or approximate as the source says. Edge events: the British capture (19 January 1839) in `1839_1966`; all of 1967 is in `1967_present`.
- The OUT rule covers each government seated in the area: the Zuray'ids (acts outside the city), the Aden Colony and Protectorate (treaties and wars with the inland states), the Federation of South Arabia (seat at Al-Ittihad), South Yemen (1967–1990: national laws, congresses' decisions, wars with the north elsewhere), and the government of Yemen in Aden from 2015 (cabinets, decrees). A ruler's walls, tanks, mosques,
  customs house, port and city laws are IN. The settlement's own government (the Resident's city works, the Township and Municipality, the 1959 legislative election riots) is IN. A coup, battle, strike or attack fought in the city is IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the *Periplus* on Eudaemon Arabia, the Kish blockade (1135), the Ayyubid, Rasulid and Tahirid captures, the Ming fleet's visits, Albuquerque's failed assault (1513), the Mamluk attack (1516), the Ottoman capture (1538) and recapture (1548), the Lahij sultan's rule, the wreck of the *Duria Dawlat* (1837), Haines's capture (1839), the Arab attacks
  (1839–1841), Haines's fall (1854), Rimbaud (1880), the Turkish advance to Sheikh Othman (1915), the 1932 riots, the Italian air raids (1940), the 1947 riots against the Jews, the airlift of the Jews, the strikes (1956–1960), the Queen's visit (1954), the airport grenade (December 1963), the UN mission, the Crater mutiny and reoccupation (June–July 1967), the British departure (November 1967), the
  Lufthansa and other hijacked aircraft at Aden (1972, 1977), the January 1986 fighting, unity proclaimed (May 1990), the hotel bombings (December 1992), the capture of July 1994, the USS *Cole* (October 2000), the battle of Aden (March–July 2015), the attacks of 2015–2019, the fighting of January 2018 and August 2019, the airport attack (30 December 2020), the events of 2025–2026 (each needs two independent outlets).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1839` | Eudaemon Arabia, the incense and India trade, the Persians, the Zuray'ids, the walls and customs house, the Jewish merchants of the Geniza, Ibn Battuta and Marco Polo, the Rasulid port, the Tahirids and al-Aydarus, the Portuguese, the Ottomans, the English and Dutch ships, Lahij's rule, Haines's survey | 40 | ~70 |
| `1839_1966` | the capture, the new town and forts, the free port, the coaling station, the Tanks cleared (1850s), the cables, the churches, synagogues and schools, the Crescent and its hotels, the salt works, the Hunter account (1877), Khormaksar airfield, the crown colony, the newspapers, the riots, the refinery, the trade unions, the flats of Ma'alla, the hospital, the radio and television, the Emergency | 45 | ~170 |
| `1967_present` | the Crater mutiny, the withdrawal, the Suez closure and the empty port, the university (1970s), the museums, the brewery, the 1986 fighting, the oil finds' effect, unity, the free zone and container terminal (1999), the wars, the *Cole*, the Gulf Cup (2010), the southern movement, the battle, the attacks, the floods (2020), the epidemics, the airport | 45 | ~130 |

Expected cards are a guide, not a target.

### Bukhara (2026-12-24)

Area: the city of Bukhara (the Ark, the shahristan, Lab-i Hauz, the trading domes, Po-i Kalyan, the Samanid Mausoleum park, Bolo Hauz, Sitorai Mohi Hosa, the Naqshband shrine at Qasr-i Arifan, Chor-Bakr at Sumitan, Fayzabad) and its oasis: Varakhsha, Paykend, Vobkent, Gijduvan, Romitan, Afshana, Kagan (New Bukhara) with its station and the emir's palace, the airport.
Samarkand, Karshi, Kermine (Navoi), Rabat-i Malik, Karakul, Charjuy and the Gazli gas field are OUT (the Gazli earthquakes' damage in the city is IN). Region: central_asia.

- Dates: convert Hijri dates. Russian Turkestan dates before February 1918 are Julian. Narshakhi's stories of the founding (Afrasiab, Siyavush) are legendary: OUT. Digs at Bukhara and Paykend give archaeological dates. Edge events: Qutayba's capture (709) in `709_1219`; the Mongol capture (February 1220) in `1220_1499`; Shaybani's capture (1500 or 1501, the grid has 1501) in `1500_1867`;
  the treaty of 1868 in `1868_1919`; the Red Army's storm (September 1920) in `1920_present`.
- The OUT rule covers each government seated in the city: the Samanids (892–999), the Shaybanid, Janid and Manghit khans and emirs (to 1920), the Bukharan People's Soviet Republic (1920–1924): accessions, coin reforms, wars and treaties elsewhere are OUT. Walls, gates, the Ark, madrasas, mosques, baths, bazaars, pools and canals are IN; so are sieges, revolts, executions and embassies received in the city.
  The oasis's Bukhar Khudahs count as city rulers.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the sack of Paykend (706), Qutayba's capture and the first mosque, the rising of Sharik (750–751), Muqanna's followers in the oasis, the fires of the 10th century, the Karakhanid entries, the Khwarazmshah's captures, the Mongol sack (1220), Mahmud Tarabi's revolt (1238), the Ilkhanid sack (1273), Jenkinson (1558), the Kazakh siege (1598), Nader Shah (1740), Nasrullah's siege (1826–1827),
  Burnes (1832), Stoddart and Conolly's execution (1842), Vámbéry (1863), the railway (1888), the riots of January 1910, the Jadids' procession (1917), Kolesov's attack (March 1918), the storm and fire of 1920, the capital moved away (1924–1925), the UNESCO listing (1993), the 2,500-year jubilee (1997).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre709` | the oasis's first settlements, the citadel and the shahristan, Paykend, Varakhsha and its paintings, the Bukhar Khudah coins, the Zoroastrian and Buddhist traces, the first Arab raids (674–706) | 30 | ~20 |
| `709_1219` | the mosques, the walls, the Samanid mausoleum, the library, al-Bukhari and Ibn Sina in the city, the fires, the earthquake or collapse of the mosque, the Karakhanid buildings (the Kalyan and Vobkent minarets, Magok-i Attari), the Burhan sadrs, the revolt of Sinjar | 40 | ~60 |
| `1220_1499` | the sack, Mas'ud Beg's madrasa, Tarabi, the second sack, Sayf al-Din Bakharzi's shrine, Buyan Quli Khan's tomb, Ibn Battuta, the Naqshbandis, Ulugh Beg | 30 | ~25 |
| `1500_1867` | the Kalyan mosque (1514), Mir-i Arab, the domes, Kosh-madrasa, Chor-Bakr, Lab-i Hauz, Nadir Divan-begi, Abdulaziz Khan's madrasa, the Jewish quarter, the envoys, the Manghit works, the slaves, the travellers | 45 | ~90 |
| `1868_1919` | the Russian agency, New Bukhara, the railway, the banks, the bacteriologists, the hospital, the Jadid schools, the first newspapers, the riots, Sitorai Mohi Hosa, the revolution, Kolesov | 40 | ~50 |
| `1920_present` | the storm, the republic's schools and museum, the pools drained, the water tower, the theatre, the mosques closed, the digs and restorations, the evacuees, the airport, the pedagogic institute, the earthquakes of 1976 and 1984, independence, the UNESCO listing, the Silk and Spices festival, the fast train, the biennial (2025) | 45 | ~100 |

Expected cards are a guide, not a target.

### Agra (2026-12-24)

Area: Agra district, Uttar Pradesh: Agra city (the fort, the Taj Mahal, Itimad-ud-Daulah, the Ram Bagh, the cantonment, Civil Lines, Dayalbagh, Tajganj), Sikandra, Fatehpur Sikri, Samugarh, Bah and Bateshwar, Kheragarh, the Kheria airfield.
Mathura, Bharatpur, Dholpur, Firozabad and Etawah are OUT. Region: south_asia.

- Dates: convert Hijri dates; English dates before September 1752 are Julian. Edge events: Sikandar Lodi's founding (1504 or 1505) and the earthquake (July 1505) in `1504_1647`; the court's move to Delhi (1648) in `1648_1802`; Lake's capture (October 1803) in `1803_1946`; the Taj's completion years (1643, 1648, 1653) as the sources give them, the grid has 1653.
- The OUT rule covers the Lodi and Mughal courts while Agra or Fatehpur Sikri is the seat (1504–1648 with breaks, and Shah Jahan's court): accessions, laws, land and coin reforms, wars elsewhere, court births and weddings are OUT; forts, palaces, tombs, gardens, mosques, sieges and embassies received in the city are IN. The North-Western Provinces had their seat here (1836–1858, high court to 1869): provincial acts OUT, the arrival of the
  seat and its buildings IN.
- Main stage (IN as cards; a world_ref when the world grid holds the event): the earthquake of 1505, the captures of 1526, 1540, 1555 and 1556, Akbar's fort and Fatehpur Sikri, Hawkins's visit (1609; Roe met the court at Ajmer: OUT), the plagues, the battle of Samugarh (1658), Shah Jahan's captivity, Shivaji's escape (1666), the Jats' raid on Akbar's tomb (1680s), the Jat capture (1761), Najaf Khan's capture (1773–1774), the Maratha years, Lake's siege (1803), the
  famine (1837–1838), the 1857 siege and battle, the scaffolds on the Taj (1942), the Taj verdict (1996), the summit (2001), the Dalit protests and riots, the storms that damaged the Taj (2018).

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre1504` | the painted-pottery finds, Fatehpur Sikri's older sites and Jain images, Bateshwar, the fort of Badalgarh, Salman's poem and the Ghaznavid raid | 25 | ~8 |
| `1504_1647` | the Lodi city, Babur's gardens, Sher Shah and Humayun, Akbar's fort, Fatehpur Sikri, the Jesuits and their church, the English and Dutch houses, Akbar's tomb, Nur Jahan's works, the Jama Masjid (1648; edge), the Taj | 45 | ~65 |
| `1648_1802` | the court's leaving, the Moti Masjid, Aurangzeb's outer wall, Samugarh, the captivity, Shivaji, the travellers (Bernier, Tavernier), the Jats, the Marathas, Hessing's tomb, the poets Mir and Nazir | 40 | ~50 |
| `1803_1946` | the capture, Agra College (1823), St John's College (1850), the medical school, the bank, the presidency, the famine, 1857, the church and cathedral, the Central Jail, the railways and bridges, the Radha Soami faith and Dayalbagh, Curzon's restorations, the university, the shoe trade, the airfield | 45 | ~110 |
| `1947_present` | the refugees, the university institutes, the hotels, the Taj and pollution, the UNESCO listings (1983, 1986), the Kheria air base, Yanni's concert (1997), the expressways (2012, 2016), the metro (2024), the riots, the epidemics, the air crash of 2024 in the district | 45 | ~130 |

Expected cards are a guide, not a target.

### Mecca (2026-12-24)

Area: the city of Mecca with the Grand Mosque and the Kaaba, Ajyad, Jabal al-Nour (Hira), Jabal Thawr, Mina with the Jamarat, Muzdalifah, Arafat with Nimrah and Namirah mosques, Hudaybiyyah, al-Tan'im, Abraj al-Bait, Jabal Omar.
Medina, Jeddah, Ta'if, Badr, Rabigh and Hunayn's battle are OUT. Region: west_asia. Also grep the north_africa cells for the Fatimid, Ayyubid and Mamluk centuries.

- Dates: convert Hijri dates; give the CE year of the month when the source has it. Events of the Prophet's life come from the later tradition: `(traditional date)` in the event and confidence `medium` at most, unless a world cell holds them. The stories of Adam, Abraham and Ishmael at the Kaaba are legendary: OUT. Edge events: the first revelation (610) and the Hijra (622) in `610_692`; al-Hajjaj's capture (692) in `610_692`, Abd al-Malik's
  rebuilt Kaaba (693) in `693_1516`; the Ottoman takeover (1517) in `1517_1802`; the Saudi capture (1803) in `1803_1923`; the Ikhwan entry (October 1924) in `1924_present`.
- The OUT rule covers the sharifs' acts outside the city (accessions, wars in the Hejaz and Najd), the caliphs and sultans elsewhere, the Kingdom of Hejaz (1916–1925: national acts) and the Saudi state (seat in Riyadh: its laws are OUT unless Mecca is the subject). Fights in the city, works on the mosque, water, roads, schools, the pilgrimage's events and disasters in the area are IN. A famous pilgrim's visit counts only when the visit itself is well dated and
  leaves a mark on the city (a building, a riot, a written account).
- Main stage (IN as cards; a world_ref when the world grid holds the event): the Kaaba rebuilt (about 605), Hudaybiyyah (628), the conquest (630), the farewell pilgrimage (632), the sieges (683, 692), al-Mahdi's enlargement (777–783), Zubayda's water, the Alid risings (786, 815), the Qarmatian sack (930), the floods and the fires (1399–1400), the Ottoman works (1570s), the collapse and rebuilding of 1629–1631, the Saudi occupation (1803–1813), the
  cholera years (1831, 1865, 1893), the 1916 fight, the Ikhwan entry, the Grand Mosque seizure (1979), 1987, the Mina fires (1975, 1997), the stampedes (1990, 1994, 1998, 2004, 2006, 2015), the crane collapse (September 2015), the closing of 2020, the heat deaths of 2024.

| era slug | years | searches | expected cards |
|---|---|---|---|
| `pre610` | the settlement and Quraysh, Zamzam dug again, Hashim's trade, the Fijar wars, the Kaaba's covers | 25 | ~6 |
| `610_692` | the early Muslims, the boycott, the conquest, the first enlargements (638, 646), the dams, the sieges, Ibn al-Zubayr | 35 | ~20 |
| `693_1516` | the Umayyad and Abbasid enlargements, the colonnades, Zubayda, the risings, al-Azraqi and al-Fasi's histories, the Qarmatians, the sharifs in the city, the travellers (Nasir-i Khusraw, Ibn Jubayr, Ibn Battuta), the Rasulid and Mamluk madrasas, the fire of 1400, the coffee ban | 45 | ~85 |
| `1517_1802` | Suleiman's minbar, minaret and aqueduct (1570s), Sinan's arcades, Qutb al-Din's history, the flood of 1630, the fights of sharifs in the streets, the fort of Ajyad (1780s) | 40 | ~50 |
| `1803_1923` | the Wahhabi years, the Egyptians, Burckhardt, Burton, the cholera, Snouck Hurgronje and the first photographs, the first recording, the printing press (1880s), the Sawlatiyya school (1875), the hospital, the 1909 constitution, the Arab Revolt | 45 | ~65 |
| `1924_present` | the Saudi entry, the kiswa factory, the newspapers, the floods, the schools and university, the mosque's enlargements (1955, 1988, 2011), the tunnels and tents, the seizure, the disasters, Abraj al-Bait (2012), the metro (2010), the fast train, the closing of 2020 | 45 | ~150 |

Expected cards are a guide, not a target.
