# Semantic classes for nouns and verbs — classification policy

Gives every noun and verb of the vocab decks (Polish, German, Chinese) one semantic
class, for the quiz word table's class filter. Display only: never part of an item
string or `config_hash`.

## The code

`<WordNet lexicographer class>.<subclass>`, e.g. `noun.body.limbs`, `verb.motion.walk_run`.
The first two parts are WordNet 3.0's 26 noun and 15 verb classes, unchanged and none
merged. The subclass splits each one by what a learner would group together; the
splits were sized against the decks' 13,106 nouns and verbs (2026-12-08 count).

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
4. **Only nouns and verbs.** Adjectives, adverbs, measure words and other words get null.
   A word tagged noun/verb whose gloss is clearly another part of speech also gets null.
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
8. Output one JSON row per input word, in input order: `{"word": ..., "sem": <code or null>, "note": ...}`.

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
