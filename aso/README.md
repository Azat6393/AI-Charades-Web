# App Store ASO: audit and new metadata

App: **20 Questions: Guess the Word** (id 6787686479), v1.9.2, Games › Word / Family / Education.
Audit date: 2026-12-13. Data source: Astro (iPhone, keyword popularity/difficulty 5–100) and the live App Store pages.

New metadata for 22 localizations is in [`app-store/metadata/`](app-store/metadata/) in fastlane `deliver` layout
(`name.txt`, `subtitle.txt`, `keywords.txt`, `promotional_text.txt`, `description.txt`).
The source of truth for name/subtitle/keywords/promo is [`scripts/metadata.py`](scripts/metadata.py);
`python3 aso/scripts/build.py` checks every limit and that no keyword repeats a name/subtitle word, then rewrites the files.

---

## 1. Audit of the live listing

| Storefront | Live name | Live subtitle |
|---|---|---|
| US / GB | 20 Questions: Guess the Word | Charades, Party & Daily Puzzle |
| DE | 20 Fragen: Wörter raten | Wer bin ich? Partyspiel |
| FR | 20 Questions : Devine le Mot | Qui suis-je ? Jeu de soirée |
| ES / MX | 20 Preguntas: Adivina Palabras | ¿Quién soy? Juego con amigos |
| IT | 20 Domande: Indovina la Parola | Chi sono? Gioco con amici |
| BR | 20 Perguntas: Adivinhação | Quem Sou Eu? Jogo de palavras |
| JP | 20の質問：連想ゲーム | 言葉当て・パーティーゲーム |
| KR | 스무고개: 몸으로 말해요 | 단어 맞추기 파티 게임 |
| RU | 20 вопросов: Крокодил | Угадай слово, игра для друзей |
| NL | 20 Vragen: Raad het Woord | Wie ben ik? Partyspel |
| SE | 20 Frågor: Gissa Ordet | Vem är jag? Sällskapsspel |
| TR | 20 Soru: Sessiz Sinema | Kelime Tahmin, Parti Oyunu |
| PL | 20 Pytań: Kalambury | Zgadnij słowo, gra imprezowa |
| UA | 20 запитань: Крокодил | Вгадай слово, гра для друзів |
| SA (ar-SA) | 20 سؤال: بدون كلام | خمن الكلمة، لعبة مع الأصدقاء |
| IN (hi) | 20 सवाल: Dumb Charades | शब्द पहेली पार्टी गेम |
| ID | 20 Pertanyaan: Tebak Kata | Game Tebak-tebakan Seru |
| TH | 20 คำถาม: ใบ้คำ | เกมทายคำ เล่นกับเพื่อน |
| zh-Hans | 20个问题：你说我猜 | 猜词派对游戏，每日挑战 |

App Store Connect has 21 localizations (the table above plus pt-PT, a copy of pt-BR). en-GB and zh-Hant are missing,
so the UK, India, Australia, Taiwan and Hong Kong fall back to en-US or zh-Hans.

### Findings

1. **The listing ranks for almost nothing that people search.** In the US the app is out of the top 250 for
   `heads up` (pop 71), `charades` (66), `guess the word` (52 — even though it is *in the name*), `party games` (51),
   `who am i` (36) and `heads up charades` (30). Its best US ranks are `twenty questions` #16 (pop 5) and
   `20 questions game` #35.
2. **The one head term is collapsing.** `20 questions` went from **#23 to #239** at the last check.
3. **Every name leads with "20 Questions", and outside the US/UK nobody searches for it.** Popularity of the
   local "20 questions" term is 5 (the floor) in DE, FR, ES, MX, IT, BR, JP, RU, NL, SE, PL, TR, UA, SA, ID, TH, TW.
   The app is already #1–3 for most of them, and that brings in almost no traffic. The demand is for the local
   name of **heads-up charades**: Stirnraten 61, Wer bin ich 58, czółko 65, крокодил 56–63, Quem Sou Eu 64,
   charadas 48–56, charader 55, ben kimim 56, 比手畫腳 58, ทายคำ 59.
4. **The localized names repeat the same mistake.** Every locale opens with "20 Questions" and puts the high-volume
   local term second or leaves it out: TR has no `ben kimim` (56), PL no `czółko` (65), UA puts `крокодил` (63) second,
   TH has no `เกมเล่นกับเพื่อน` (68).
5. **No en-GB or zh-Hant localization.** The UK and India (which use en-GB) see the US copy, so `dumb charades` (IN 38/13)
   and British `christmas games` demand go untargeted. Taiwan and Hong Kong get Simplified Chinese, which misses `比手畫腳`
   (58/13) and `派對遊戲` (54/19).
6. **0 ratings in every storefront.** That is the biggest ranking and conversion handicap after metadata (see §4).
7. **Wasted subtitle.** "Daily Puzzle" has popularity 6 in the US; "Charades, Party" works, but the subtitle is the
   second-strongest field and it carries the lowest-value words.
8. **Missed seasonal demand right now:** `christmas games` US 60 / GB 60, `weihnachtsspiele` DE 49 (difficulty 9),
   `новогодние игры` RU 52 (difficulty 9), `giochi di natale` IT 46, `kerst spelletjes` NL 40 (difficulty 7). None are targeted.

---

## 2. Strategy

* **Lead with the party mode in the name, keep "20 Questions" as the second hook.** Heads-up charades has 2–5× the search
  volume of 20 Questions in every market and lower difficulty in most. The solo mode still owns the
  "20 questions" queries where they have volume (US, GB).
* **One local hero term per market in the name, its synonym and "who am I" in the subtitle, the long tail in keywords.**
  The keyword fields never repeat a name/subtitle word (Apple indexes the three fields together), and they use singular
  stems and commas with no spaces.
* **Exploit low-difficulty, high-popularity gaps** (difficulty ≤ 25, popularity ≥ 35): US `who am i` 36/19, `icebreaker` 40/7,
  `secret word` 42/19, `mind reader` 29/13; ES `charadas` 48/15, `heads up` 51/19; IT `mimo` 48/21, `heads up` 49/17;
  BR `charadas` 47/23; SE `charader` 55/17, `sällskapsspel` 55/15; PL `kalambury` 57/23, `gry imprezowe` 47/21;
  UA `крокодил` 63/19, `хто я` 50/9; TW `比手畫腳` 58/13, `派對遊戲` 54/19; TR `ben kimim` 56/21, `sessiz sinema` 27/11;
  KR `몸으로 말해요` 38/9; JP `ジェスチャーゲーム` 47/23.
* **Seasonal keywords and promotional text for Christmas and New Year now**, to be swapped out in January (see §5).

---

## 3. New metadata (name / subtitle)

| Locale | Name (≤30) | Subtitle (≤30) | Hero terms (popularity/difficulty) |
|---|---|---|---|
| en-US | Heads Up Charades・20 Questions | Who Am I? Guess the Word Party | heads up 71/61, charades 66/67, guess the word 52/68, party games 51/69, 20 questions 39/40, who am i 36/19, heads up charades 30/19 |
| en-GB | Heads Up Charades・20 Questions | Who Am I? Guess the Word Party | heads up 68/49, charades 64/47, christmas games 60/19, guess the word 47/63, 20 questions 25/17 (also used by IN: dumb charades 38/13) |
| de-DE | Stirnraten: Wer bin ich? Party | Scharade, Pantomime, 20 Fragen | stirnraten 61/47, wer bin ich 58/52, scharade 46/50, pantomime 28/40 |
| fr-FR | Charades & Mime: Devine le Mot | Jeux de soirée entre amis | jeux entre amis 48/68, charades 45/19, devine le mot 44/66, mime 41/21, jeux de soirée 23/62 |
| es-ES | Charadas・Adivina la Palabra | Juegos de fiesta con amigos | adivina la palabra 53/50, charadas 48/15, juegos con amigos 39/65, juegos de fiesta 35/44 |
| es-MX | Charadas: ¡Adivina la Palabra! | Caras y Gestos con Amigos | adivina la palabra 59/56, charadas 56/42, caras y gestos 38/21 |
| it | Indovina la Parola: Mimo Party | Chi Sono? Giochi di Gruppo | indovina la parola 55/56, giochi di gruppo 51/48, mimo 48/21, chi sono 33/19 |
| pt-BR | Quem Sou Eu? Charadas, Mímica | Adivinhe a Palavra com Amigos | quem sou eu 64/48, charadas 47/23, adivinhe a palavra 46/52, mímica 27/39 |
| ja | ジェスチャーゲーム＆連想クイズ：20の質問 | パーティーゲーム・推理・言葉当て | パーティーゲーム 54/63, 推理ゲーム 50/47, ジェスチャーゲーム 47/23, 連想ゲーム 35/43 |
| ko | 스무고개 & 몸으로 말해요: 단어 맞추기 | 헤즈업 파티 게임 · 단체게임 | 헤즈업 55/38, 단어 맞추기 39/38, 단체게임 39/23, 몸으로 말해요 38/9, 스무고개 28/15 |
| ru | Крокодил: Угадай слово, Кто я | Шляпа и игры для компании | крокодил 56/50, угадай слово 54/63, игры для компании 53/47, кто я 46/23, шляпа 45/19 |
| uk | Крокодил: Вгадай слово, Хто я | Ігри для компанії, Капелюх | крокодил 63/19, хто я 50/9, ігри для компанії 42/21, вгадай слово 24/39, капелюх 24/7 |
| tr | Ben Kimim? Sessiz Sinema Oyunu | Kelime Tahmin & Parti Oyunları | kelime oyunu 71/62, ben kimim 56/21, parti oyunu 38/39, tahmin oyunu 28/19, sessiz sinema 27/11 |
| pl | Czółko i Kalambury: Kim Jestem | Gry imprezowe ze znajomymi | czółko 65/35, kalambury 57/23, gry imprezowe 47/21, gry ze znajomymi 30/11 |
| nl-NL | Wie Ben Ik? Charades & Hints | Raad het Woord: Partyspel | wie ben ik 58/40, charades 51/21, raad het woord 41/49, hints 38/15 |
| sv | Charader & Gissa Ordet | Vem är jag? Sällskapsspel | charader 55/17, sällskapsspel 55/15, gissa ordet 38/41, vem är jag 24/37 |
| ar-SA | ولا كلمة: خمن الكلمة، من أنا؟ | ألعاب جماعية مع الأصدقاء | ولا كلمة 25/21, خمن الكلمة 24/13, ألعاب جماعية 25/52 (+ بدون كلام 38/17, heads up 40/15 in keywords) |
| hi | Dumb Charades: शब्द पहेली खेल | Heads Up पार्टी गेम, 20 सवाल | dumb charades 38/13, heads up 56/23 (IN) |
| id | Tebak Kata: Charades Heads Up | Game Seru, Tebak-tebakan, Kuis | game seru 65/53, tebak kata 57/47, tebak tebakan 43/46, charades 41/13, heads up 38/13 |
| th | เกมทายคำ ใบ้คำ เล่นกับเพื่อน | เกมปาร์ตี้ 20 คำถาม ฉันคือใคร | เกมเล่นกับเพื่อน 68/36, ทายคำ 59/40, เกมทายคำ 58/34, ใบ้คำ 57/35 |
| zh-Hant | 比手畫腳・猜詞派對遊戲：20個問題 | 你比我猜・我是誰・聚會團康 | 比手畫腳 58/13, 派對遊戲 54/19, 猜字 30/13, 猜詞遊戲 30/11 |
| zh-Hans | 你比划我猜・猜词派对游戏：20个问题 | 比手画脚・我是谁・聚会游戏 | mirrors zh-Hant (no China storefront; read by SG/MY users) |

The es-ES, es-MX, it, pt-BR and nl-NL names were each a second choice: App Store names must be unique, and other
developers' apps already use the first choice in those languages.

Keywords, promotional text and descriptions are in each locale's folder. Every description was rewritten so
its first two lines (all that shows before "more") carry the local hero terms and lead with the party mode.

---

## 4. Beyond metadata (in order of impact)

1. **Get ratings.** Call `SKStoreReviewController.requestReview` / `AppStore.requestReview` after a *won* round
   or the 3rd completed Daily Word, never on the first launch. With 0 ratings the app loses on both rank and conversion
   against competitors with 4.6★ and thousands of reviews.
2. **Screenshots: reorder to match the new name.** Screenshot 1 should show heads-up party mode (phone on a forehead,
   friends laughing, "Heads Up Charades" caption in the local language); screenshot 2 the 20 Questions solo mode;
   screenshot 3 Daily Word. Localize the caption text for the top 8 markets at least (US, GB, DE, FR, ES/MX, BR, JP, KR).
3. **In-App Events** (indexed in search, shown in Today/Games tabs): "Christmas Party Pack" now, "New Year's Eve
   Charades" for 26–31 Dec, then a weekly Daily Word challenge.
4. **Custom Product Pages** for ads/social: one "party game" page and one "20 Questions solo puzzle" page.
5. **Copy en-GB to en-AU and en-CA**, es-MX to es-US if offered, fr-FR to fr-CA, and refresh pt-PT (still the old pt-BR copy, not in this upload): those storefronts
   fall back to the primary language otherwise.
6. **Website alignment**: ai-charades.net brands the app "AI Charades"; the store calls it "20 Questions". Pick one
   brand for the site hero and store badges so people who search for what they saw on the site find the app.

## 5. Maintenance

* **Mid-January**: replace seasonal keywords (`christmas`, `weihnachtsspiele`, `noël`, `navidad`, `natale`, `natal`,
  `новогодние`, `новорічні`, `kerst`, `julspel`, `świąteczne`, `クリスマス`, `크리스마스`, `연말`) with evergreen ones such as
  `game night`/`road trip` (US), `familienspiele` (DE), `jeu en famille` (FR), and rewrite the promotional texts
  (promotional text can change without a new app version; name/subtitle/keywords need one).
* All new keywords are tracked in Astro for each storefront (about 540 keywords). Check them in Astro 7 and
  14 days after the release and keep whatever reaches the top 50.

## 6. Risks to know before submitting

* **"Heads Up" is a trademark** of Warner Bros. (the Ellen app). Dozens of live charades apps use it in their names,
  but App Review can reject a name under guideline 5.2 or after a complaint. Fallback names that keep most of the value:
  en `Charades & 20 Questions Game`, id `Tebak Kata: Charades Seru`, hi `Dumb Charades: शब्द पहेली`.
* Brand names of other games (Taboo/Tabu, Alias, Activity, Pictionary, Akinator, 30 Seconds, Articulate, Imagem e Ação)
  were **left out** of every field on purpose, despite high popularity (TR `tabu` 73, RU `элиас` 61), because guideline 2.3.7
  forbids them.
* Drinking-game terms appear **only in hidden keyword fields** (DE `trinkspiele`, NL `drankspel`, SE `drickspel`,
  KO `술게임`, TH `เกมวงเหล้า`, zh `喝酒遊戲`) because people search for them when looking for a party game; drop them
  if you'd rather keep a strictly family positioning.
* `ai`/`ki`/`ia`/`ии` are in some keyword fields. The live description doesn't mention AI, so remove those if the
  solo mode isn't actually AI-driven any more.

## How to apply

* **fastlane**: `fastlane deliver --skip_binary_upload --skip_screenshots --metadata_path aso/app-store/metadata`
  (submit with the next app version: name, subtitle and keywords only change with a new version).
* **Manually**: in App Store Connect › the new version › each localization, paste the files from the matching folder.
  Add the 2 missing localizations (English (UK) and Chinese Traditional) with "+" next to the language menu.

---

## Status (2026-12-13)

* **App Store:** version 1.9.3 was created in App Store Connect and all 22 locales were uploaded (name, subtitle,
  keywords, description, promotional text), then verified against these files. Before submitting it still needs a
  1.9.3 build and "What's New" text in each language. pt-PT still has the old copy.

## Google Play

Listings for 25 Play locales (22 plus es-US, fr-CA and pt-PT copies) are in [`google-play/metadata/android/`](google-play/metadata/android/)
(fastlane `supply` layout: `title.txt`, `short_description.txt`, `full_description.txt`), generated by
`python3 aso/scripts/build_play.py` from the App Store files.

* Play has **no keyword field**. It ranks on the title (30), the short description (80) and the full description
  (4000), so each short description packs that market's hero terms.
* Titles match the App Store names, except es-ES, es-419 and pt-BR, which use the first-choice names because Play
  doesn't require unique names.
* The full descriptions are the App Store descriptions minus Apple's EULA line.
* Play locale codes differ: es-MX → es-419, ar-SA → ar, zh-Hant → zh-TW, zh-Hans → zh-CN, and so on.
* Google Play changes go live within hours of review and need no new app build.
* **Published 2026-12-13** with `python3 aso/scripts/play_upload.py commit` (gcloud ADC, quota project
  `play-console-cli-z4bg`). A read-back matched all 25 listings. `read` lists the live copy; `validate` is a dry run.
