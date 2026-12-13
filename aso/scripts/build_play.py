"""Build Google Play store listings from the App Store metadata.

    python3 aso/scripts/build_play.py

Writes aso/google-play/metadata/android/<play-locale>/{title,short_description,full_description}.txt
(fastlane supply layout). Play has no keyword field: it ranks on title, short description
and full description, so the short descriptions below carry each market's hero terms.
"""
import sys
from pathlib import Path

from metadata import META

ROOT = Path(__file__).resolve().parent.parent
IOS = ROOT / "app-store" / "metadata"
OUT = ROOT / "google-play" / "metadata" / "android"

# App Store locale -> Play Console locale
PLAY_LOCALE = {
    "en-US": "en-US", "en-GB": "en-GB", "de-DE": "de-DE", "fr-FR": "fr-FR", "es-ES": "es-ES",
    "es-MX": "es-419", "it": "it-IT", "pt-BR": "pt-BR", "ja": "ja-JP", "ko": "ko-KR", "ru": "ru-RU",
    "tr": "tr-TR", "nl-NL": "nl-NL", "sv": "sv-SE", "pl": "pl-PL", "uk": "uk", "ar-SA": "ar",
    "hi": "hi-IN", "id": "id", "th": "th", "zh-Hant": "zh-TW", "zh-Hans": "zh-CN",
}

# Play titles need not be unique, so use the first-choice names where the App Store forced a variant.
TITLE_OVERRIDE = {
    "es-ES": "Charadas: Adivina la Palabra",
    "es-MX": "Charadas: Adivina la Palabra",
    "pt-BR": "Quem Sou Eu? Charadas e Mímica",
}

SHORT = {
    "en-US": "Heads up charades party game + 20 Questions word puzzle. Who am I? Guess it!",
    "en-GB": "Dumb charades & heads up party game, plus a daily 20 Questions word puzzle.",
    "de-DE": "Stirnraten & Wer bin ich? Scharade-Partyspiel plus 20 Fragen Worträtsel.",
    "fr-FR": "Charades, mime et devine le mot : le jeu de soirée entre amis + 20 questions.",
    "es-ES": "Charadas y mímica con amigos: adivina la palabra, ¿quién soy? y 20 preguntas.",
    "es-MX": "Charadas y caras y gestos: adivina la palabra con amigos. ¿Quién soy?",
    "it": "Mimo, chi sono e indovina la parola: giochi di gruppo per feste + 20 domande.",
    "pt-BR": "Quem sou eu? Charadas, mímica e adivinhe a palavra com amigos + 20 perguntas.",
    "ja": "ジェスチャーゲーム・連想クイズ・20の質問。友達と盛り上がるパーティーゲーム！",
    "ko": "스무고개, 몸으로 말해요, 단어 맞추기! 친구와 함께하는 헤즈업 파티 게임",
    "ru": "Крокодил, Кто я и Шляпа: угадай слово с друзьями! Игра для компании.",
    "tr": "Ben kimim? Sessiz sinema ve kelime tahmin: arkadaşlarla parti oyunu + 20 soru.",
    "nl-NL": "Wie ben ik? Hints, charades en raad het woord: partyspel met vrienden.",
    "sv": "Charader, vem är jag och gissa ordet: sällskapsspel med vänner + 20 frågor.",
    "pl": "Czółko, kalambury i kim jestem? Gry imprezowe ze znajomymi + 20 pytań.",
    "uk": "Крокодил, Хто я і Капелюх: вгадай слово з друзями! Гра для компанії.",
    "ar-SA": "ولا كلمة ومن أنا؟ خمن الكلمة مع الأصدقاء: لعبة جماعية + 20 سؤال",
    "hi": "Dumb Charades और Heads Up पार्टी गेम: दोस्तों के साथ शब्द पहेली + 20 सवाल",
    "id": "Tebak kata, charades & heads up: game seru tebak-tebakan bareng teman.",
    "th": "เกมทายคำ ใบ้คำ เล่นกับเพื่อน! เกมปาร์ตี้ 20 คำถาม ฉันคือใคร",
    "zh-Hant": "比手畫腳、猜詞派對遊戲與20個問題，朋友聚會必玩的你比我猜！",
    "zh-Hans": "你比划我猜、猜词派对游戏和20个问题，朋友聚会必玩！",
}


# Play locales with no App Store counterpart: copy the closest listing.
PLAY_COPIES = {"es-US": "es-419", "fr-CA": "fr-FR", "pt-PT": "pt-BR"}


def play_description(ios_text):
    """Drop the Apple EULA line; keep everything else, including the privacy policy link."""
    lines = [l for l in ios_text.strip().splitlines() if "apple.com/legal" not in l]
    return "\n".join(lines).strip() + "\n"


def main():
    errors = []
    for loc, play_loc in PLAY_LOCALE.items():
        title = TITLE_OVERRIDE.get(loc, META[loc]["name"])
        short = SHORT[loc]
        full = play_description((IOS / loc / "description.txt").read_text(encoding="utf-8"))
        for field, value, limit in (("title", title, 30), ("short", short, 80), ("full", full, 4000)):
            if len(value.strip()) > limit:
                errors.append(f"{play_loc}: {field} {len(value.strip())}/{limit}")
        print(f"{play_loc:7} title {len(title):>2}/30  short {len(short):>2}/80  full {len(full.strip()):>4}/4000")
        d = OUT / play_loc
        d.mkdir(parents=True, exist_ok=True)
        (d / "title.txt").write_text(title + "\n", encoding="utf-8")
        (d / "short_description.txt").write_text(short + "\n", encoding="utf-8")
        (d / "full_description.txt").write_text(full, encoding="utf-8")
    for dst, src in PLAY_COPIES.items():
        (OUT / dst).mkdir(parents=True, exist_ok=True)
        for f in ("title.txt", "short_description.txt", "full_description.txt"):
            (OUT / dst / f).write_text((OUT / src / f).read_text(encoding="utf-8"), encoding="utf-8")
        print(f"{dst:7} copy of {src}")
    if errors:
        print("\nERRORS:\n" + "\n".join(errors))
        sys.exit(1)
    print(f"\nWrote {len(PLAY_LOCALE) + len(PLAY_COPIES)} Play locales to {OUT}")


if __name__ == "__main__":
    main()
