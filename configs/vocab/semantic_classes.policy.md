# Semantic classes — classification policy

Gives every word of the six vocab decks one semantic
class, for the quiz word table's class filter. Display only: never part of an item
string or `config_hash`.

## The code

`<WordNet lexicographer class>.<subclass>`, e.g. `noun.body.limbs`, `verb.motion.walk_run`.
For nouns and verbs, the first two parts are WordNet 3.0's 26 noun and 15 verb classes, unchanged and none
merged. The subclass splits each one by what a learner would group together; the
splits were sized against the decks' 13,106 nouns and verbs (2026-12-08 count).

Adjectives (`adj`), adverbs (`adv`) and function words (`func`) have classes of our own
(2026-12-22): WordNet has no topic classes for them. The adjective part follows the approach of
GermaNet, which sorts adjectives by meaning. The subclasses were sized against the decks' 7,710
such words. Their extra rules are under "Rules for adjectives, adverbs and function words".

## Rules

1. **Classify the sense the card teaches**: the first sense of the card's English
   gloss, as for part of speech. `zamek` "castle; lock" → `noun.artifact.building`.
   If the gloss is clearly a bad translation of the word (realisieren "realize" means
   *carry out*; 书记 "secretary" means *party secretary*), classify the word's real
   meaning and write the problem in `note` beginning `gloss:`.
2. **Top class first.** Choose the WordNet class of that sense, then the subclass under
   it. Do not take a subclass from another class because its name fits better.
3. **Exactly one code per word.** `<class>.other` only when no subclass fits; never a
   new code.
4. **Every word gets a code.** A word tagged noun or verb whose gloss is clearly another part of speech
   takes a code from the group its meaning belongs to.
5. **Names**: a person's name → `noun.person.named`; a country, region or city name →
   its `noun.location` subclass; a language → `noun.communication.language`; a
   nationality (a Pole, 德国人) → `noun.person.nationality`.
6. **Verbal nouns follow the noun.** `Reise` "journey" → `noun.act.movement`, not a verb class.
7. **Two subclasses fit — tie-breaks:**
   - An organisation or its building (school, theatre, hospital, bank): the
     building subclass when the gloss names a place one goes to; the group
     subclass when it names the body of people (`Schule` "school" → building).
   - Open public spaces (square, park, playground) → `noun.location.area`.
   - A quarrel or dispute → `noun.act.conflict`; a debate → `noun.communication.speech`.
   - A part of a city (district, quarter) → `noun.location.settlement`; of a country → `noun.location.country_region`.
   - Otherwise, when two classes both fit, use WordNet's class for that sense.
8. Output one JSON row per input word, in input order: `{"word": ..., "sem": <code>, "note": ...}`.

## Rules for adjectives, adverbs and function words

1. **The first sense of the gloss decides**, as for nouns and verbs. *warm* → temperature, unless the gloss says "warm-hearted".
2. **Meaning also picks the group; the deck's tag only settles adjective or adverb.** The six decks tag the same
   word differently (*only* is an adverb in German and a particle in Polish), so:
   - question words (*why, how, where*) → `func.pronoun.question_relative`
   - *yes, no, not* → `func.particle.yes_no_not`; *must, can, will* and *there is* → `func.particle`
   - *therefore, however, moreover, otherwise* → `adv.link`; *and, but, if, because* → `func.conjunction`
   - *only, also, perhaps, already, here* → `adv`, also when the deck says particle
   - *all, each, many, few, much, half, several* → `func.pronoun.amount`; *any, some, certain (a certain)* →
     `func.pronoun.indefinite`; *such* → `func.pronoun.pointing`, also when the deck says adjective
   - *each other* → `func.pronoun.possessive_reflexive`; *as if* → `func.conjunction.that`
   - Words tagged noun or verb that have no class yet can take a code from any group.
3. **A field adjective means "related to X"** (medical, economic) → `adj.field`. A judgement or a property goes
   elsewhere: *economical* → `adj.value`.
4. **Same meaning, same subclass in every language**, whatever the word's form.
5. **Tie-breaks**
   - A person's lasting nature → `adj.character`; a passing state → `adj.feeling`; ability or knowledge → `adj.mind`.
   - *strong*, *weak* → `adj.condition.strong_weak`; *strict*, *cruel* → `adj.character`.
   - *hard* → texture if the gloss says "solid", difficulty if it says "difficult".
   - *real*, *false*, *possible*, *necessary* → `adj.reality`, not `adj.value`.
   - An ordinal (*third*) → `adj.quantity.ordinal`; a counting number (*three*) → `func.number`.
   - *legal* = allowed by law → `adj.society.legal_guilty`; = of courts and lawyers → `adj.field.law_military`.
   - *mostly* → `adv.frequency.how_often`; *mainly* → `adv.focus.especially`.
   - *before*, *inside* and the like: with a noun after it → `func.preposition`; alone → `adv`.
6. Use `<class>.other` only when no subclass fits.

## Noun classes

### noun.Tops — very general words
- `noun.Tops.general` — thing, object, matter, entity, stuff, being

### noun.act — acts and activities
- `noun.act.commerce` — trade, purchase, sale, business deal, export
- `noun.act.work` — work, job, task, duty, effort, undertaking
- `noun.act.management` — management, administration, organisation, control, leadership
- `noun.act.decision` — decision, choice, selection, approval, refusal
- `noun.act.investigation` — research, investigation, search, inspection, test, survey
- `noun.act.change` — change, reform, improvement, repair, development (as an act)
- `noun.act.movement` — journey, trip, travel, departure, arrival, transport, walk
- `noun.act.sport_leisure` — sport, game, exercise, play, hobby, swimming
- `noun.act.conflict` — war, attack, fight, battle, defence, violence, struggle
- `noun.act.crime` — crime, offence, theft, fraud, abuse, sin
- `noun.act.care_help` — care, help, aid, service, treatment, protection, rescue
- `noun.act.making` — production, construction, building, creation, performance
- `noun.act.social` — meeting (act), visit, cooperation, greeting, celebration (act)
- `noun.act.use` — use, application, consumption, operation, exploitation
- `noun.act.learning` — education, study, training, practice, teaching
- `noun.act.law_politics` — election, vote, legislation, reform (political), sanction
- `noun.act.other`

### noun.animal — animals
- `noun.animal.domestic` — dog, cat, horse, cow, pig, sheep, chicken, pet
- `noun.animal.wild_mammal` — lion, bear, wolf, monkey, elephant, mouse
- `noun.animal.bird` — bird, eagle, sparrow, duck, pigeon
- `noun.animal.water_animal` — fish, shark, whale, crab, shellfish
- `noun.animal.reptile_amphibian` — snake, lizard, turtle, frog, dragon
- `noun.animal.insect_small` — insect, fly, bee, ant, spider, worm
- `noun.animal.microbe` — bacterium, virus, germ
- `noun.animal.part` — tail, wing, feather, horn, fur, paw, egg
- `noun.animal.general` — animal, beast, creature, livestock, game

### noun.artifact — things people make
- `noun.artifact.clothing` — clothes, shirt, coat, shoe, hat, uniform
- `noun.artifact.personal_item` — bag, wallet, umbrella, glasses, ring, jewellery, key
- `noun.artifact.building` — house, building, tower, castle, palace, hut
- `noun.artifact.room_part` — room, kitchen, door, window, wall, floor, roof, stairs
- `noun.artifact.business_place` — shop, restaurant, hotel, bank (building), office, factory, market
- `noun.artifact.public_place` — school (building), hospital, church, temple, museum, prison, station, airport
- `noun.artifact.infrastructure` — road, street, bridge, railway, tunnel, canal, port, fence, gate
- `noun.artifact.vehicle` — car, bus, train, ship, aeroplane, bicycle, wheel
- `noun.artifact.furniture` — furniture, bed, table, chair, shelf, cupboard
- `noun.artifact.household` — cup, plate, pot, lamp, towel, box, bottle, container
- `noun.artifact.tool` — knife, hammer, scissors, needle, rope, brush, tool
- `noun.artifact.machine` — machine, engine, motor, mechanism, refrigerator, appliance
- `noun.artifact.electronics` — computer, phone, television, screen, camera, battery, cable
- `noun.artifact.instrument` — clock, watch, thermometer, scales, microscope, gauge
- `noun.artifact.music_instrument` — piano, guitar, drum, violin, bell
- `noun.artifact.weapon` — gun, sword, bomb, missile, armour
- `noun.artifact.medicine` — medicine, drug, pill, vaccine, bandage
- `noun.artifact.goods` — product, goods, package, toy, fabric, cloth, commodity
- `noun.artifact.art_object` — painting, statue, sculpture, photograph, decoration
- `noun.artifact.printed` — book (object), newspaper (object), ticket, envelope, card, poster
- `noun.artifact.other`

### noun.attribute — qualities and properties
- `noun.attribute.size_amount` — size, length, height, weight, width, extent, degree
- `noun.attribute.value_quality` — quality, value, importance, advantage, merit, level
- `noun.attribute.strength_power` — strength, power, force (of a person), energy, influence
- `noun.attribute.appearance` — appearance, beauty, colour, look, form
- `noun.attribute.sense_quality` — sound, taste, smell, temperature, brightness, softness
- `noun.attribute.character` — personality, character, honesty, courage, patience, kindness
- `noun.attribute.manner` — manner, way, style, mode
- `noun.attribute.property` — nature, property, characteristic, feature
- `noun.attribute.time_speed` — age, speed, frequency, duration, tempo
- `noun.attribute.difficulty_safety` — difficulty, ease, complexity, safety, stability, accuracy
- `noun.attribute.other`

### noun.body — the body
- `noun.body.head_face` — head, face, eye, ear, nose, mouth, tooth, tongue, hair, neck
- `noun.body.limbs` — arm, hand, finger, leg, foot, knee, shoulder
- `noun.body.trunk` — back, chest, belly, waist, hip, bottom
- `noun.body.organs` — heart, lung, stomach, brain, liver, nerve
- `noun.body.tissue_fluid` — skin, bone, muscle, blood, sweat, tears
- `noun.body.whole` — body, figure, limb (general), organ (general), cell

### noun.cognition — thought and knowledge
- `noun.cognition.idea_concept` — idea, concept, notion, theory, principle, thought
- `noun.cognition.knowledge` — knowledge, experience, understanding, wisdom, awareness
- `noun.cognition.discipline` — science, mathematics, physics, history (subject), medicine (field), art (field)
- `noun.cognition.belief_opinion` — opinion, view, belief, religion, ideology, attitude
- `noun.cognition.plan_method` — plan, method, strategy, system, technique, procedure
- `noun.cognition.thinking` — thinking, reasoning, analysis, judgement, memory, imagination
- `noun.cognition.perception_interest` — perception, impression, image, sense, interest, attention
- `noun.cognition.ability` — ability, skill, talent, intelligence, mind
- `noun.cognition.category` — type, kind, class, category, model, pattern, example
- `noun.cognition.culture` — culture, tradition, custom, art (creation), style
- `noun.cognition.problem` — problem, question (issue), puzzle, mystery, secret
- `noun.cognition.detail_fact` — detail, aspect, element, point, fact, evidence
- `noun.cognition.other`

### noun.communication — language, texts, media
- `noun.communication.document` — document, certificate, contract, passport, licence, form, file
- `noun.communication.writing` — letter, message, note, article, report, essay, text
- `noun.communication.literature_art` — novel, poem, story, film, play, song, music
- `noun.communication.speech` — conversation, discussion, speech, lecture, interview, debate
- `noun.communication.language` — language, word, sentence, name, grammar, letter (of alphabet), title
- `noun.communication.media` — news, broadcast, newspaper (content), programme, internet, advertisement
- `noun.communication.data` — data, information, database, statistics, record, list, table, code
- `noun.communication.rule_order` — rule, law, order, command, instruction, request, warning
- `noun.communication.statement` — statement, explanation, description, claim, promise, answer, advice, criticism
- `noun.communication.subject` — subject, topic, theme, matter, issue, content
- `noun.communication.sign_symbol` — sign, symbol, signal, mark, grade, label, flag, award
- `noun.communication.other`

### noun.event — things that happen
- `noun.event.occasion` — ceremony, party, wedding, festival, funeral, celebration
- `noun.event.contest` — race, match, championship, victory, defeat
- `noun.event.misfortune` — accident, disaster, crisis, emergency, fire, damage
- `noun.event.change` — change, transformation, origin, beginning, end, development
- `noun.event.happening` — event, case, incident, occurrence, adventure, fate
- `noun.event.affair` — scandal, affair, controversy
- `noun.event.sound` — noise, explosion, bang, ringing, cry
- `noun.event.movement` — fall, collision, crash, flow, wave (event)
- `noun.event.other`

### noun.feeling — emotions
- `noun.feeling.joy_love` — joy, happiness, love, pleasure, pride, hope, satisfaction
- `noun.feeling.sadness_fear` — sadness, sorrow, grief, fear, anxiety, panic, shame
- `noun.feeling.anger_dislike` — anger, hate, temper, disgust, jealousy
- `noun.feeling.desire` — desire, wish, passion, longing, enthusiasm
- `noun.feeling.surprise_calm` — surprise, wonder, calm, relief, boredom, resignation
- `noun.feeling.general` — emotion, feeling, mood, sentiment

### noun.food — food and drink
- `noun.food.meal_dish` — meal, breakfast, lunch, dinner, dish, soup, sandwich
- `noun.food.grain_bread` — bread, rice, noodles, flour, cereal, dumpling
- `noun.food.meat_fish` — meat, fish (food), egg (food), sausage, pork
- `noun.food.fruit_vegetable` — fruit, vegetable, apple, potato, bean
- `noun.food.dairy_sweet` — milk, cheese, butter, sugar, cake, chocolate, dessert
- `noun.food.seasoning` — salt, pepper, spice, oil, sauce, vinegar
- `noun.food.soft_drink` — tea, coffee, juice, cola
- `noun.food.alcohol` — wine, beer, spirits, alcohol
- `noun.food.general` — food, ingredient, nutrition, snack

### noun.group — groups and organisations
- `noun.group.company` — company, firm, enterprise, business, corporation
- `noun.group.institution` — institution, university, school (institution), bank (institution), church (body)
- `noun.group.government` — government, state, political party, parliament, ministry, council
- `noun.group.military_police` — army, troops, force, police, navy, unit
- `noun.group.society` — people, society, population, public, nation, community, generation, ethnic group
- `noun.group.family` — family, household, relatives, dynasty
- `noun.group.gathering` — meeting, conference, assembly, crowd, audience
- `noun.group.association` — club, association, team, union, band, class (pupils)
- `noun.group.series_collection` — series, set, collection, line, row, queue
- `noun.group.staff` — staff, personnel, crew, workforce, cadre
- `noun.group.kind` — species, race, genre, generation (kind)
- `noun.group.system` — economy, market, system, network, industry
- `noun.group.other`

### noun.location — places
- `noun.location.country_region` — country, state, province, region, district, county
- `noun.location.settlement` — city, town, village, capital, suburb, neighbourhood
- `noun.location.area` — area, land, territory, field, zone, ground, site
- `noun.location.position` — position, place, point, middle, centre, top, bottom, side, left
- `noun.location.boundary` — border, edge, limit, end (of a place), corner, surface
- `noun.location.space_world` — space, world, abroad, home (place), environment
- `noun.location.address_scene` — address, scene, location, destination, venue
- `noun.location.other`

### noun.motive — reasons
- `noun.motive.reason` — reason, motive, purpose, cause
- `noun.motive.ethics` — conscience, morals, ethics
- `noun.motive.urge` — urge, impulse, compulsion, temptation

### noun.object — natural objects
- `noun.object.landform` — mountain, hill, valley, island, coast, beach, cave, hole, continent
- `noun.object.water` — river, lake, sea, ocean, bank (of a river), stream, spring
- `noun.object.celestial` — sun, moon, star, planet, earth, sky, universe
- `noun.object.rock` — stone, rock, crystal, pebble
- `noun.object.other`

### noun.person — people
- `noun.person.family` — mother, father, son, sister, grandparent, spouse, relative, ancestor
- `noun.person.age_gender` — child, baby, girl, boy, man, woman, adult, youth
- `noun.person.social` — friend, neighbour, partner, enemy, guest, stranger, colleague, member
- `noun.person.worker` — worker, employee, waiter, driver, farmer, cook, servant
- `noun.person.health` — doctor, nurse, patient, dentist, surgeon
- `noun.person.education` — teacher, student, pupil, professor, scholar, scientist
- `noun.person.arts_media` — artist, writer, singer, actor, journalist, musician
- `noun.person.business` — boss, manager, director, owner, customer, merchant, employer
- `noun.person.politics` — politician, president, minister, king, leader, representative
- `noun.person.law_security` — police officer, judge, lawyer, criminal, thief, prisoner, guard
- `noun.person.military` — soldier, officer, general, veteran
- `noun.person.religion` — priest, monk, believer, saint, God, god
- `noun.person.sport` — athlete, player, coach, champion, winner
- `noun.person.nationality` — native, foreigner, citizen, resident, immigrant, a Pole, 德国人
- `noun.person.character` — genius, fool, hero, liar, coward, expert, beginner
- `noun.person.supernatural` — ghost, giant, vampire, fairy, demon, angel
- `noun.person.named` — a named individual (John, Lenin)
- `noun.person.general` — person, human, individual, somebody, people (persons)
- `noun.person.other`

### noun.phenomenon — natural phenomena and results
- `noun.phenomenon.weather` — weather, rain, snow, wind, storm, cloud, fog, lightning
- `noun.phenomenon.energy_physics` — energy, electricity, light, heat, pressure, radiation, gravity
- `noun.phenomenon.result` — consequence, result, effect, outcome, luck
- `noun.phenomenon.other`

### noun.plant — plants
- `noun.plant.tree_shrub` — tree, bush, shrub, oak, pine
- `noun.plant.flower_herb` — flower, rose, grass, herb, weed
- `noun.plant.crop` — crop, cotton, bamboo, tea plant, wheat (plant)
- `noun.plant.part` — leaf, root, branch, seed, stem, fruit (botany)
- `noun.plant.general` — plant, fungus, mushroom, moss

### noun.possession — money and property
- `noun.possession.money` — money, cash, currency, coin, fund, capital, budget
- `noun.possession.price_payment` — price, cost, fee, wage, salary, payment, tax, rent, fine
- `noun.possession.property` — property, wealth, estate, possessions, assets
- `noun.possession.gain_loss` — profit, income, loss, debt, loan, credit, interest, share, investment
- `noun.possession.rights` — right, copyright, entitlement, privilege, patent
- `noun.possession.resource` — resource, reserves, stock, supply (held)
- `noun.possession.gift_reward` — gift, present, prize, reward, bonus, inheritance
- `noun.possession.other`

### noun.process — natural and chemical processes
- `noun.process.natural` — growth, decline, development (natural), metamorphosis, heredity
- `noun.process.chemical` — reaction, burning, digestion, heating, nutrition
- `noun.process.general` — process, mechanism (feedback given by a person → `noun.communication.statement`)

### noun.quantity — numbers and units
- `noun.quantity.number` — number, digit, dozen, half, pair, million
- `noun.quantity.unit` — metre, kilogram, litre, degree, unit
- `noun.quantity.money_unit` — dollar, euro, cent, złoty, yuan, pound
- `noun.quantity.amount` — amount, quantity, total, volume, maximum, minimum

### noun.relation — relations
- `noun.relation.part_whole` — part, piece, component, portion, fraction, remainder
- `noun.relation.connection` — relationship, connection, contact, dependence (a hyperlink → `noun.communication.data`)
- `noun.relation.comparison` — ratio, scale, proportion, difference, similarity, norm, function
- `noun.relation.direction` — north, south, east, west
- `noun.relation.basis` — basis, foundation, footing, context
- `noun.relation.other`

### noun.shape — shapes
- `noun.shape.geometric` — circle, square, triangle, line, angle, point, curve
- `noun.shape.form` — shape, form, outline, bend, fold, drop

### noun.state — states and conditions
- `noun.state.health` — illness, disease, injury, pain, fever, cancer, health
- `noun.state.situation` — situation, condition, circumstance, status, environment
- `noun.state.life` — life, death, existence, freedom, independence
- `noun.state.fortune_danger` — success, failure, luck, danger, risk, safety, opportunity, trouble
- `noun.state.social_status` — honour, fame, reputation, rank, poverty, peace, war (state)
- `noun.state.order_lack` — order, disorder, chaos, lack, need, absence, shortage
- `noun.state.mental` — sleep, consciousness, stress, tiredness, concentration
- `noun.state.relation` — alliance, friendship, marriage, membership
- `noun.state.other`

### noun.substance — materials and substances
- `noun.substance.material` — wood, metal, iron, steel, gold, plastic, glass, paper
- `noun.substance.chemical` — chemical, compound, oxygen, carbon, acid, gas
- `noun.substance.fuel` — coal, oil (fuel), petrol, fuel
- `noun.substance.earth_water` — water, air, soil, sand, mud, dust, ice
- `noun.substance.waste` — rubbish, waste, dirt, pollution, smoke
- `noun.substance.biological` — protein, fat, vitamin, DNA, hormone
- `noun.substance.colour_paint` — paint, ink, dye, pigment
- `noun.substance.other`

### noun.time — time
- `noun.time.calendar` — month names, days of the week, seasons, date, calendar
- `noun.time.day_part` — morning, evening, night, noon, today (noun)
- `noun.time.unit` — second, minute, hour, day, week, month, year, decade, century
- `noun.time.period` — period, era, age, epoch, phase, stage, term
- `noun.time.life_stage` — childhood, youth, old age, lifetime
- `noun.time.holiday_leisure` — holiday, vacation, weekend, leisure, Christmas, New Year
- `noun.time.moment` — moment, instant, time (occasion), while, deadline
- `noun.time.other`

## Verb classes

### verb.body — bodily functions and care
- `verb.body.dress_groom` — dress, wear, wash (oneself), shave, comb
- `verb.body.sleep_rest` — sleep, wake up, rest, tire, exhaust
- `verb.body.reaction` — breathe, sweat, cough, laugh, cry, smile, blush
- `verb.body.health` — fall ill, hurt, heal, recover, faint
- `verb.body.life_cycle` — give birth, be born, grow up
- `verb.body.exercise_diet` — exercise, train (the body), lose weight, diet
- `verb.body.other`

### verb.change — change of state
- `verb.change.increase_decrease` — grow, increase, rise, reduce, expand, shrink
- `verb.change.begin_end` — start, begin, finish, end, cease
- `verb.change.appear_disappear` — appear, disappear, vanish, emerge, happen, occur
- `verb.change.become` — become, turn into, improve, worsen, develop, age
- `verb.change.damage` — break, destroy, damage, burn, ruin, spoil, tear
- `verb.change.repair_preserve` — repair, fix, restore, preserve
- `verb.change.physical` — heat, cool, freeze, melt, boil, dry, fill, empty, dissolve
- `verb.change.adjust` — adjust, adapt, modify, convert, replace, remove, insert
- `verb.change.die_kill` — die, kill, perish
- `verb.change.other`

### verb.cognition — thinking
- `verb.cognition.think` — think, consider, believe, suppose, assume, guess, imagine
- `verb.cognition.decide_plan` — decide, choose, plan, intend, determine
- `verb.cognition.know_understand` — know, understand, realise, recognise
- `verb.cognition.learn` — learn, study, train, practise, memorise
- `verb.cognition.remember_forget` — remember, forget, recall
- `verb.cognition.analyse_judge` — analyse, evaluate, compare, calculate, judge, check, prove
- `verb.cognition.attend_expect` — notice (mentally), ignore, doubt, wonder, expect, surprise
- `verb.cognition.other`

### verb.communication — speaking and writing
- `verb.communication.speak` — speak, say, talk, tell, chat, phone, shout, whisper
- `verb.communication.ask_answer` — ask, answer, reply, request, beg, invite
- `verb.communication.inform` — inform, explain, describe, report, announce, mention, teach, warn
- `verb.communication.write_read` — write, read, record, sign, spell, translate, publish
- `verb.communication.agree_argue` — agree, argue, discuss, negotiate, promise, refuse, deny, admit
- `verb.communication.praise_blame` — praise, thank, congratulate, criticise, blame, complain, apologise
- `verb.communication.persuade_deceive` — persuade, convince, lie, exaggerate, flatter, deceive
- `verb.communication.claim_comment` — claim, state, assert, comment, quote, testify
- `verb.communication.order_advise` — order, forbid, allow, demand, advise, suggest, recommend
- `verb.communication.name_express` — name, call (designate), express, mean, indicate
- `verb.communication.other`

### verb.competition — fighting and games
- `verb.competition.fight` — fight, attack, defend, shoot, conquer
- `verb.competition.compete_win` — compete, win, lose, beat, overtake, surrender
- `verb.competition.play_hunt` — play (a game), hunt, fish, aim

### verb.consumption — eating and using
- `verb.consumption.eat_drink` — eat, drink, swallow, bite, feed (oneself)
- `verb.consumption.use` — use, consume, spend (resources), apply, employ
- `verb.consumption.provide` — provide, supply, feed (others), serve

### verb.contact — touching and handling
- `verb.contact.put_place` — put, place, lay, set, hang, lean, lie (be placed)
- `verb.contact.hold_carry` — hold, take, grab, catch, carry, lift, pick up
- `verb.contact.push_pull` — push, pull, throw, drag, press
- `verb.contact.hit` — hit, beat, knock, kick, strike, punch
- `verb.contact.cut_shape` — cut, chop, dig, carve, sew, cover, wrap, fold, paint (a surface)
- `verb.contact.connect` — connect, join, attach, tie, fasten, stick, mix
- `verb.contact.separate_open` — separate, divide, open, close, lock, split
- `verb.contact.touch_clean` — touch, rub, wipe, wash (things), clean, scratch, kiss
- `verb.contact.search_gather` — search, look for, collect, gather, pick
- `verb.contact.operate` — switch on, switch off, press (a button), operate, plug in
- `verb.contact.other`

### verb.creation — making
- `verb.creation.make_build` — make, build, construct, assemble, manufacture, produce
- `verb.creation.cook` — cook, bake, fry, boil (food), brew
- `verb.creation.art_perform` — draw, paint (a picture), sing, dance, perform, compose, decorate
- `verb.creation.write_design` — write (compose), design, invent, create, program
- `verb.creation.cultivate` — grow (plants), plant, cultivate, breed
- `verb.creation.unmake` — demolish, dismantle, erase
- `verb.creation.other`

### verb.emotion — feeling
- `verb.emotion.love_like` — love, like, enjoy, admire, appreciate, prefer
- `verb.emotion.dislike_hate` — hate, dislike, despise, envy
- `verb.emotion.fear_worry` — fear, worry, be afraid, panic
- `verb.emotion.anger_annoy` — anger, annoy, irritate, offend, upset
- `verb.emotion.please_comfort` — please, satisfy, comfort, cheer up, amuse, calm
- `verb.emotion.desire_hope` — want, wish, desire, hope, long for, miss (someone)
- `verb.emotion.feel_move` — feel, move (emotionally), excite, impress, inspire, suffer
- `verb.emotion.endure` — tolerate, endure, bear, put up with
- `verb.emotion.other`

### verb.motion — movement
- `verb.motion.walk_run` — walk, run, jump, climb, crawl, step, hurry
- `verb.motion.go_travel` — go, come, travel, return, wander
- `verb.motion.arrive_leave` — arrive, leave, depart, enter, exit, reach, escape, approach, pass
- `verb.motion.vehicle` — drive, ride, fly (a plane, in a plane), sail, steer
- `verb.motion.water_air` — swim, float, sink, flow, fly (bird), dive, pour, spill
- `verb.motion.posture` — sit, stand, lie down, kneel, bend, turn, rise, fall
- `verb.motion.shake_turn` — move, shake, rotate, spin, swing, wave, roll, slide
- `verb.motion.lead_follow` — lead, guide, follow, accompany, chase
- `verb.motion.bring_send` — bring, send, fetch, deliver, transport
- `verb.motion.stop_start` — stop, halt, pause, park, set off
- `verb.motion.other`

### verb.perception — senses
- `verb.perception.see_look` — see, look, watch, observe, notice, stare
- `verb.perception.hear_listen` — hear, listen, sound
- `verb.perception.taste_smell_touch` — taste, smell, feel (by touch), sniff
- `verb.perception.show_hide` — show, display, reveal, hide, expose, shine, reflect
- `verb.perception.examine` — examine, inspect, explore, monitor
- `verb.perception.experience` — undergo, experience, suffer (pain), miss (fail to see)
- `verb.perception.other`

### verb.possession — having and transfer
- `verb.possession.give_lend` — give, hand, lend, donate, offer, grant
- `verb.possession.get_receive` — get, receive, obtain, earn, borrow, find, inherit
- `verb.possession.have_own` — have, own, possess, belong (to), keep
- `verb.possession.buy_sell` — buy, sell, pay, trade, rent, charge, cost, afford
- `verb.possession.lose_discard` — lose, give up, abandon, throw away, waste
- `verb.possession.take_steal` — take (away from someone), steal, rob, seize
- `verb.possession.share_exchange` — share, exchange, distribute, transfer, return (something)
- `verb.possession.other`

### verb.social — social life, work and power
- `verb.social.work_employ` — work, serve, employ, hire, dismiss
- `verb.social.help_protect` — help, support, assist, save, protect, care for
- `verb.social.rule_control` — rule, govern, control, command, organise, regulate
- `verb.social.force_prevent` — force, compel, prevent, restrict, oppress
- `verb.social.meet_celebrate` — meet, visit, invite, welcome, marry, divorce, celebrate
- `verb.social.appoint_elect` — appoint, elect, vote, nominate, promote, resign
- `verb.social.behave` — act, behave, do, try, attempt, cheat
- `verb.social.succeed_fail` — succeed, fail, manage (to), achieve, accomplish
- `verb.social.cooperate_betray` — cooperate, unite, ally, betray, join (a group)
- `verb.social.found_open` — found, establish, open (a business), close (a business)
- `verb.social.law_crime` — sue, judge, punish, arrest, commit (a crime)
- `verb.social.other`

### verb.stative — being and relations
- `verb.stative.be_exist` — be, exist, live (reside), remain, stay, be located
- `verb.stative.have_include` — include, contain, consist of, lack
- `verb.stative.equal_resemble` — equal, resemble, match, differ, suit, fit
- `verb.stative.depend_need` — depend, need, require, deserve, matter
- `verb.stative.continue_wait` — continue, last, wait, persist
- `verb.stative.refer_belong` — refer, relate, concern, apply (to)
- `verb.stative.spend_take_time` — spend (time), take (time), end (in time)
- `verb.stative.other`

### verb.weather — weather
- `verb.weather.precipitate` — rain, snow, hail
- `verb.weather.other` — shine (sun), blow (wind), thunder

## Adjective classes

### adj.size — size and shape
- `adj.size.big_small` — big, small, huge, tiny, large, giant, vast, enormous, gigantic, immense, massive, mini, colossal
- `adj.size.long_tall` — long, short, tall, high, low, shorter, higher, elongated
- `adj.size.wide_thick` — wide, narrow, thick, thin, deep, shallow, slim, spacious, wider
- `adj.size.weight_density` — heavy, light, dense, sparse, concentrated
- `adj.size.shape` — round, square, flat, straight, crooked, sharp, pointed, horizontal, vertical, parallel, circular, spherical, steep, diagonal, hollow
- `adj.size.other`

### adj.colour — colour and light
- `adj.colour.colour` — black, white, red, green, blue, yellow, brown, pink, grey, gray, purple, orange, golden, colorful, colored, blond, violet
- `adj.colour.light_dark` — dark, bright, transparent, shiny, pale, clear, sunny, blurry
- `adj.colour.other`

### adj.sense — what the senses meet
- `adj.sense.taste_smell` — sweet, delicious, sour, bitter, salty, spicy, tasty, fragrant, smelly, juicy
- `adj.sense.sound` — quiet, loud, silent, noisy, hoarse, vocal, nice-sounding
- `adj.sense.temperature_weather` — hot, cold, warm, cool, icy, frozen, humid, overcast, cloudy, snowy, rainy, lukewarm
- `adj.sense.touch` — soft, hard, solid, smooth, coarse, sticky, slippery, crispy, tender, rigid, firm, elastic
- `adj.sense.wet_dry` — wet, dry, damp, moist, oily, fatty, fluid
- `adj.sense.visible_hidden` — hidden, visible, invisible, secret, noticeable, covered, exposed, conspicuous, exposed to
- `adj.sense.other`

### adj.condition — state of a thing
- `adj.condition.clean_tidy` — clean, dirty, tidy, neat, messy, hygienic
- `adj.condition.new_old` — new, old, fresh, brand new, used, second-hand, worn-out, rotten, stale, ripe, raw, cooked, outdated
- `adj.condition.whole_broken` — broken, damaged, destroyed, ruined, faulty, shattered, burnt, cut, out of order
- `adj.condition.full_empty` — full, empty, open, closed, vacant, occupied, crowded, blocked, loaded, bare
- `adj.condition.strong_weak` — strong, weak, powerful, durable, fragile, robust, sturdy, mighty, delicate, stronger
- `adj.condition.stable_moving` — stable, fixed, mobile, portable, moving, movable, still, loose, tight, stuck, steady, flexible, motionless
- `adj.condition.active_working` — active, passive, automatic, manual, available, ready, operational, dynamic, spontaneous, remote-controlled
- `adj.condition.changed_made` — artificial, natural, organized, mixed, built, printed, painted, decorated, improved, hybrid, handmade
- `adj.condition.other`

### adj.material — what it is made of
- `adj.material.material` — wooden, iron, metallic, plastic, paper, stone, silver, steel, ceramic, bronzen, metal, made of
- `adj.material.chemical_physical` — chemical, organic, electric, magnetic, nuclear, atomic, radioactive, toxic, thermal, flammable, optical, solar, poisonous
- `adj.material.other`

### adj.time — time and age
- `adj.time.age` — young, elderly, adult, senior, younger, mature, aged, of age, junior
- `adj.time.past_present_future` — current, former, past, future, present, coming, contemporary, recent, latest, previous, existing, upcoming
- `adj.time.era_history` — ancient, modern, historical, medieval, historic, classical, primitive, traditional, ottoman, soviet, primeval
- `adj.time.duration` — permanent, temporary, eternal, long-term, brief, short-term, chronic, provisional, lasting, endless, momentary, long-standing, immortal
- `adj.time.frequency` — daily, annual, weekly, monthly, constant, continuous, frequent, periodic, regular, hourly, nightly, repeated, occasional
- `adj.time.order_timing` — first, last, next, final, early, late, sudden, initial, immediate, premature, simultaneous, subsequent, punctual, successive, following, timely
- `adj.time.speed` — fast, slow, quick, rapid, urgent, gradual, faster
- `adj.time.season_day` — summer, winter, spring, morning, night, yesterday's, today's, sunday
- `adj.time.other`

### adj.place — place and origin
- `adj.place.position` — left, right, upper, lower, middle, central, front, rear, side, top, inner, internal, external, underground, aerial, lateral
- `adj.place.direction` — northern, southern, eastern, western, north, south, east, west, opposite, reverse, directional
- `adj.place.distance` — near, far, close, distant, remote, adjacent, neighboring, nearby, farther, neighbouring, accessible, isolated
- `adj.place.extent` — local, national, international, global, regional, worldwide, nationwide, foreign, native, domestic, universal, provincial
- `adj.place.setting` — urban, rural, coastal, mountain, forest, desert, municipal, residential, outdoor, indoor, online, maritime, marine, sea, street
- `adj.place.nationality_people` — american, chinese, russian, french, german, english, british, european, japanese, greek, turkish, italian, dutch, spanish, polish, syrian, israeli, korean, indian, roman, arab, jewish, african, asian, kurdish, ethnic
- `adj.place.city_region` — of warsaw, cracovian, silesian, moscow, saxon, of jerusalem, meccan, levantine, gulf
- `adj.place.other`

### adj.quantity — number, amount and degree
- `adj.quantity.many_few` — numerous, countless, various, multiple, scarce, abundant, diverse, rare, plenty
- `adj.quantity.all_part` — whole, entire, complete, total, partial, comprehensive, full of, incomplete, rest of, the rest, overall
- `adj.quantity.enough_excess` — enough, sufficient, excessive, additional, extra, lacking, missing, limited, remaining, unlimited, maximal, minimal, excess, insufficient, superfluous
- `adj.quantity.single_multiple` — single, double, triple, only, unique, individual, sole, joint, collective, united, mutual, quadruple
- `adj.quantity.ordinal` — second, third, fourth, fifth, sixth, seventh, eighth, ninth, tenth
- `adj.quantity.degree` — extreme, absolute, intense, severe, moderate, slight, considerable, average, intensive, mere, more, most, less
- `adj.quantity.exact` — exact, precise, specific, approximate, detailed, general, accurate, definite, vague
- `adj.quantity.other`

### adj.value — judgement and quality
- `adj.value.good` — good, excellent, wonderful, great, perfect, fantastic, amazing, outstanding, awesome, brilliant, better, best, nice, splendid, ideal, magnificent
- `adj.value.bad` — bad, terrible, awful, worse, shitty, disgusting, lousy, vile, evil, inferior, hideous, damned
- `adj.value.beauty` — beautiful, ugly, handsome, pretty, cute, elegant, charming, attractive, gorgeous, sexy, graceful, chic, good-looking
- `adj.value.important` — important, main, essential, vital, basic, crucial, significant, primary, fundamental, major, key, secondary, minor, trivial, unimportant, critical, decisive, leading
- `adj.value.useful` — useful, effective, practical, suitable, helpful, efficient, convenient, useless, beneficial, valuable, appropriate, harmful, reliable, comfortable, worthwhile, successful
- `adj.value.easy_difficult` — easy, difficult, simple, complicated, complex, tough, easier, arduous, demanding, harder
- `adj.value.safe_dangerous` — safe, dangerous, deadly, risky, harmless, lethal, fatal, violent, destructive, protective
- `adj.value.interesting` — interesting, boring, funny, exciting, amusing, entertaining, impressive, dramatic, romantic, annoying, ridiculous, enjoyable, pleasant, frightening, terrifying, scary, painful
- `adj.value.usual` — normal, ordinary, typical, common, usual, standard, conventional, plain, formal, everyday, routine
- `adj.value.unusual_special` — strange, special, unusual, extraordinary, exceptional, abnormal, mysterious, peculiar, magical, magic, exotic, enchanting, alternative
- `adj.value.famous` — famous, popular, known, prominent, unknown, prestigious, well-known, legendary, familiar, anonymous, renowned, distinguished
- `adj.value.other`

### adj.character — lasting nature of a person
- `adj.character.kind_cruel` — kind, friendly, cruel, gentle, generous, brutal, polite, rude, ruthless, tolerant, merciful, kind-hearted, aggressive, fierce, hostile
- `adj.character.honest_moral` — honest, sincere, loyal, innocent, moral, noble, corrupt, faithful, hypocritical, upright, decent, immoral, selfish, frank, truthful
- `adj.character.brave_bold` — brave, bold, cowardly, heroic, courageous, shy, confident, determined, daring, adventurous
- `adj.character.diligent_careful` — careful, lazy, diligent, strict, responsible, meticulous, stern, obedient, patient, attentive, sensitive, modest, humble, hard-working, disciplined, vigilant
- `adj.character.lively_calm` — lively, calm, peaceful, serious, energetic, sociable, wild, passionate, taciturn, cheerful, enthusiastic, stubborn, restless, optimistic
- `adj.character.other`

### adj.feeling — passing emotions and moods
- `adj.feeling.happy` — happy, glad, proud, satisfied, pleased, excited, joyful, grateful, relaxed, hopeful, relieved
- `adj.feeling.sad_hurt` — sad, lonely, miserable, disappointed, unhappy, desperate, melancholy, tragic, sorry, ashamed, embarrassed
- `adj.feeling.angry_afraid` — angry, nervous, afraid, furious, anxious, worried, jealous, annoyed, uneasy, tense, frightened
- `adj.feeling.love_interest` — beloved, dear, in love, interested, curious, fond, indifferent, loving, keen, bored, favorite
- `adj.feeling.surprised_confused` — surprised, confused, astonished, perplexed, suspicious, uncertain, at a loss
- `adj.feeling.other`

### adj.mind — mind, knowledge and ability
- `adj.mind.clever_stupid` — clever, smart, intelligent, wise, stupid, silly, foolish, crazy, insane, idiotic, mad, witty, childish, naive, genius
- `adj.mind.skilled` — talented, experienced, capable, skilled, professional, able, creative, qualified, competent, unable, incompetent, skillful, amateur
- `adj.mind.knowing` — aware, conscious, educated, ignorant, informed, convinced, unaware, sure, cultured
- `adj.mind.reasoning` — logical, reasonable, objective, abstract, rational, realistic, subjective, theoretical, absurd, clear-headed, critical-minded, analytical
- `adj.mind.mental` — mental, psychological, emotional, intellectual, cognitive, symbolic
- `adj.mind.wanting` — willing, ambitious, reluctant, intentional, voluntary, eager, unwilling, prepared, deliberate, arbitrary
- `adj.mind.other`

### adj.body — body and life
- `adj.body.health` — healthy, sick, ill, disabled, blind, deaf, injured, wounded, sober, drunk, paralyzed, lame, mute, dumb, sterile, contagious
- `adj.body.alive_dead` — alive, dead, living, deceased, pregnant, born, extinct
- `adj.body.need_state` — hungry, thirsty, tired, asleep, awake, sleepy, busy, exhausted, weary, dizzy
- `adj.body.build_look` — fat, naked, muscular, bald, hairy, dark-skinned, athletic, bearded, fit
- `adj.body.sex_gender` — male, female, sexual, feminine, homosexual, gay, masculine, lesbian, bisexual, virgin, erotic
- `adj.body.bodily` — physical, oral, bodily, genetic, cardiac, cellular, human, bloody, skin
- `adj.body.other`

### adj.society — status, ownership and rules
- `adj.society.wealth_price` — rich, poor, expensive, cheap, free of charge, luxurious, paid, needy, wealthy, luxury, exorbitant, homeless, prosperous
- `adj.society.public_private` — public, private, personal, official, confidential, state-owned, exclusive, social, communal
- `adj.society.free_controlled` — free, independent, dependent, sovereign, autonomous, subject to, oppressed, helpless, besieged
- `adj.society.legal_guilty` — legal, illegal, legitimate, guilty, valid, lawful, criminal, invalid, accused, unjust, fair, arrested, forbidden, permitted, allowed
- `adj.society.rank` — royal, honorary, senior in rank, deputy, imperial, elite, superior, presidential, chief, supreme, noble by birth, honorable
- `adj.society.family_work` — married, unmarried, divorced, family, orphan, unemployed, retired, single (unmarried), working, familial
- `adj.society.ideology` — democratic, conservative, liberal, communist, socialist, racist, nazi, radical, feminist, nationalist, republican, zionist, revolutionary, right-wing, leftist, left-wing, extremist
- `adj.society.other`

### adj.field — related to a field
- `adj.field.politics_state` — political, governmental, diplomatic, parliamentary, federal, constitutional, administrative, state, legislative, electoral
- `adj.field.law_military` — judicial, military, armed, penal, civil, security, combat, war, defensive, civilian, terrorist, strategic
- `adj.field.economy_work` — economic, financial, commercial, industrial, agricultural, monetary, business, banking, credit, tax, budget, production, labour
- `adj.field.religion` — religious, holy, christian, islamic, catholic, spiritual, muslim, divine, blessed, sunni, protestant, secular, church, biblical, kosher, sacred
- `adj.field.science` — scientific, biological, mathematical, statistical, ecological, environmental, experimental, research, geographic, philosophical, climatic, astronomical
- `adj.field.technology` — technical, electronic, digital, mechanical, virtual, technological, computer, engineering, telephone, wireless, internet, railway, car
- `adj.field.medicine` — medical, clinical, surgical, psychiatric, health-related, health, sanitary, nutritional
- `adj.field.education` — academic, educational, school, pedagogical, student, university
- `adj.field.arts_media` — cultural, musical, artistic, literary, theatrical, film, cinematic, documentary, media, television, visual, audio, journalistic, architectural, poetic, radio
- `adj.field.language` — linguistic, written, verbal, textual, literal, arabic, hebrew, latin
- `adj.field.sport_leisure` — sports, olympic, tourist, football, touristic, recreational, festive
- `adj.field.nature_food` — animal, vegetarian, vegan, water, aquatic, herbal, food, edible, with chocolate
- `adj.field.other`

### adj.relation — relation between things
- `adj.relation.same_different` — same, different, similar, equal, identical, opposite in meaning, contrary, other, equivalent, comparable, analogous, distinct, uniform, unrelated to
- `adj.relation.connected_separate` — connected, separate, related, relevant, linked, attached, divided, integrated, alone, direct, indirect, unrelated, belonging, accompanied, included
- `adj.relation.fitting` — compatible, corresponding, proper, consistent, relative, matching, conflicting, balanced, harmonious, based on
- `adj.relation.pointing` — given, of that time, aforementioned, own (possessive), so-called, someone else's, mentioned, respective
- `adj.relation.other`

### adj.reality — truth, possibility and need
- `adj.reality.true_false` — real, true, false, fake, wrong, correct, authentic, imaginary, actual, genuine, factual, fictional, pure, original, mistaken
- `adj.reality.possible_likely` — possible, impossible, probable, potential, likely, inevitable, unlikely, feasible, expected, random, unexpected, conditional, lucky, accidental
- `adj.reality.necessary` — necessary, unnecessary, mandatory, obliged, needed, compulsory, required, must, optional, ought to
- `adj.reality.clear_unclear` — obvious, clear-cut, explicit, evident, apparent, controversial, convincing, concrete, understandable, problematic, questionable, proven
- `adj.reality.positive_negative` — positive, negative, neutral, favorable, unfavorable, constructive, advantageous
- `adj.reality.other`

## Adverb classes

### adv.time — when
- `adv.time.now_today` — now, today, currently, nowadays, at the moment, for now, tonight, at present, this time
- `adv.time.past` — yesterday, recently, already, formerly, just now, long ago, in the past, at that time, originally, last night, lately, previously, ago
- `adv.time.future` — tomorrow, soon, shortly, later, from now on, in the future, sooner or later
- `adv.time.sequence` — then, first, finally, before, afterwards, after, first of all, at last, in the end, in advance, meanwhile, at first, earlier, simultaneously, at the same time
- `adv.time.duration` — still, forever, for a long time, always, until now, so far, permanently, not yet, for a while, ever, yet, since then
- `adv.time.sudden_immediate` — immediately, suddenly, at once, directly, right away, all of a sudden, in time, early, late
- `adv.time.other`

### adv.frequency — how often
- `adv.frequency.how_often` — often, never, sometimes, usually, frequently, rarely, constantly, occasionally, repeatedly, mostly, regularly, at any time
- `adv.frequency.again_times` — again, once, twice, once more, three times, many times, thrice, several times, for the first time, anew
- `adv.frequency.each_period` — every day, daily, every year, every week, each month, per day, per month, in the morning, at night
- `adv.frequency.other`

### adv.place — where
- `adv.place.here_there` — here, there, everywhere, somewhere, nowhere, elsewhere, over there, wherever, on-site
- `adv.place.position` — inside, outside, up, down, above, below, behind, in front, near, far, back, nearby, on the left, on the right, in the middle
- `adv.place.direction` — forward, away, straight, backward, home, to here, upward, from here, across, out, forth, aside, onward
- `adv.place.other`

### adv.manner — how
- `adv.manner.speed_effort` — slowly, quickly, rapidly, hurriedly, gradually, hard, easily, tightly, lightly, strongly, energetically
- `adv.manner.good_bad` — well, badly, nicely, correctly, beautifully, wonderfully, perfectly, properly, worse, stupidly
- `adv.manner.mood_attitude` — gladly, calmly, quietly, seriously, sincerely, patiently, kindly, boldly, desperately, blindly, loudly, coldly
- `adv.manner.intention` — deliberately, intentionally, by chance, unintentionally, on purpose, in vain, automatically, by mistake, voluntarily
- `adv.manner.open_secret` — secretly, openly, officially, publicly, privately, stealthily, in private, formally
- `adv.manner.together_alone` — together, alone, jointly, separately, personally, independently, by oneself, individually, mutually, collectively, in person
- `adv.manner.way` — so, like this, differently, somehow, likewise, simply, for free, in this way, as usual, like that, this way, online, one by one
- `adv.manner.other`

### adv.degree — how much
- `adv.degree.very` — very, extremely, too, completely, totally, absolutely, quite, highly, so much, greatly, deeply, excessively, entirely
- `adv.degree.a_little` — a little, somewhat, slightly, barely, a bit, partly, hardly, a little bit, not very, partially
- `adv.degree.more_most` — more, most, less, even more, rather, relatively, more and more, increasingly, comparatively, much, considerably, further
- `adv.degree.about_enough` — almost, approximately, exactly, enough, at least, roughly, at most, sufficiently, precisely, just right, in total, circa
- `adv.degree.other`

### adv.focus — what the sentence points at
- `adv.focus.only_even` — only, even, just, merely, also, nothing but, exclusively, not only, too (also)
- `adv.focus.especially` — especially, mainly, generally, for example, in particular, specially, basically, specifically, largely, namely, on the whole, predominantly, overall
- `adv.focus.other`

### adv.attitude — how sure, and what the speaker thinks
- `adv.attitude.certain` — of course, surely, really, definitely, indeed, certainly, actually, in fact, undoubtedly, truly, clearly, naturally, necessarily, inevitably, obviously
- `adv.attitude.maybe` — perhaps, probably, possibly, maybe, apparently, presumably, supposedly, allegedly, seemingly, it seems
- `adv.attitude.feeling` — unfortunately, fortunately, hopefully, unexpectedly, admittedly, frankly, strangely, no wonder, sorry
- `adv.attitude.other`

### adv.link — linking sentences
- `adv.link.cause_result` — therefore, thus, that's why, for this reason, thereby, accordingly, consequently, hereby, whereby, thereupon, hence, for this, that is why
- `adv.link.contrast` — however, nevertheless, on the contrary, otherwise, anyway, instead, after all, in any case, on the other hand, conversely, but
- `adv.link.adding` — furthermore, besides, in addition, moreover, on the one hand, additionally, by the way, firstly, secondly, so to speak
- `adv.link.pointing_to_it` — on it, with it, from it, in it, for that, to that, about it, next to it, after it, against it, around it, on what, with which
- `adv.link.other`

## Function-word classes

### func.preposition — prepositions and postpositions
- `func.preposition.place` — in, on, at, under, behind, between, above, in front of, near, inside, outside, opposite, next to, among, over, below, around
- `func.preposition.direction` — to, from, into, towards, through, toward, out of, along, across, up to, via
- `func.preposition.time` — before, after, during, since, until, within, throughout, right after, amid
- `func.preposition.cause_purpose` — because of, for, due to, in order to, thanks to, for the sake of, as a result of, in honor of
- `func.preposition.means_company` — with, without, by, by means of, together with, with the help of, including, based on
- `func.preposition.topic_comparison` — about, like, as, according to, regarding, against, despite, except, than, instead of, as for, apart from, of, per, compared to
- `func.preposition.other`

### func.pronoun — pronouns and determiners
- `func.pronoun.personal` — i, you, he, she, it, we, they, him, them, to me, us, to him
- `func.pronoun.possessive_reflexive` — my, your, his, our, her, oneself, their, itself, self, each other, whose
- `func.pronoun.pointing` — this, that, these, those, the, such, the same, the former, the latter, this kind of, a
- `func.pronoun.question_relative` — who, what, which, where, when, why, how, what kind of, how much, how many, where to, from where, what for, about what
- `func.pronoun.indefinite` — someone, something, everyone, nobody, nothing, everything, any, anything, some, everybody, other people, another person
- `func.pronoun.amount` — all, each, every, many, several, a few, both, much, a little, either, few, quite a few, half
- `func.pronoun.other`

### func.conjunction — joining words
- `func.conjunction.and_or` — and, or, as well as, not only, neither, nor, and then, and so on
- `func.conjunction.but` — but, although, even if, whereas, but rather, though, rather than, and yet
- `func.conjunction.if` — if, whether, unless, as long as, provided that, if only, if not for, in case, no matter
- `func.conjunction.because_so` — because, so that, in order that, so
- `func.conjunction.when` — while, as soon as, whenever, once, by the time, just as
- `func.conjunction.that` — that (conjunction), that is, as if, namely, in other words
- `func.conjunction.other`

### func.number — numbers and measures
- `func.number.one_to_ten` — one, two, three, four, five, six, seven, eight, nine, ten, zero
- `func.number.eleven_up` — twenty, hundred, thousand, million, thirty, billion, fifty, twelve, forty, sixty, eighty, fifteen, ninety
- `func.number.measure_word` — general classifier, classifier for flat objects, classifier for long thin things, item, layer, piece, slice, batch, string
- `func.number.unit` — kilogram, square kilometer, minute, yuan, ton, millimeter, centimeter, hectare, o'clock, years old, pound
- `func.number.other`

### func.particle — grammar words
- `func.particle.yes_no_not` — yes, no, not, will not, did not, yeah, nope, is not, don't, not at all, in no way, not necessarily, do not
- `func.particle.question` — question particle, (yes/no question particle), isn't it?, right?, is it not, really?
- `func.particle.tense_aspect` — will, about to, completed-action marker, ongoing-action marker, would
- `func.particle.can_must` — must, cannot, should, need not, may not, it is possible, it is necessary, can only, let, have no choice but to
- `func.particle.there_is` — there is, there is not, here is, there is no, having, this is
- `func.particle.emphasis_softener` — sentence-final particle, modal particle, suggestion marker, well then, well
- `func.particle.prefix_marker` — ordinal prefix, plural marker, object marker, 's, semi-, -er, self-, -fold
- `func.particle.other`

### func.interjection — things people say
- `func.interjection.greeting` — hello, hi, goodbye, good night, welcome, bye, good morning, farewell, hello?
- `func.interjection.polite` — please, sorry, thanks, thank you, excuse me, you're welcome, cheers!, congratulations, here you are
- `func.interjection.emotion` — oh, wow, ouch, alas, aha, hmm, wow!, ah!, ha, bravo, yay, ugh, oh!
- `func.interjection.call_command` — hey, come on, come on!, hey!, stop!, give me!, hush!, look, let's go
- `func.interjection.curse_prayer` — fuck!, damn!, amen, damn it!, god forbid, thank god, god willing, i swear
- `func.interjection.set_phrase` — that's all, it doesn't matter, that's right, what are you doing?, it's nothing, okay, long live!
- `func.interjection.other`
