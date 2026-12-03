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
