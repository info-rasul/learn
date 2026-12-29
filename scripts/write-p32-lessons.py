#!/usr/bin/env python3
"""Write Polyglot 32 lessons from Murphy vocabulary: 40 words, 100 rule phrases, 50 contrast phrases."""
import json
import re
from pathlib import Path

from p32_cover import cover_word as make_cover
from p32_vocab import WORDS

ROOT = Path(__file__).resolve().parents[1] / "public" / "data" / "p32"
OUT = ROOT / "lessons"

PEOPLE = [
    {"en": "I", "ru": "Я", "have": "have", "be": "am", "was": "was", "past": "m", "pres": "1"},
    {"en": "you", "ru": "Ты", "have": "have", "be": "are", "was": "were", "past": "m", "pres": "2"},
    {"en": "we", "ru": "Мы", "have": "have", "be": "are", "was": "were", "past": "pl", "pres": "pl"},
    {"en": "they", "ru": "Они", "have": "have", "be": "are", "was": "were", "past": "pl", "pres": "pl"},
    {"en": "he", "ru": "Он", "have": "has", "be": "is", "was": "was", "past": "m", "pres": "3"},
    {"en": "she", "ru": "Она", "have": "has", "be": "is", "was": "was", "past": "f", "pres": "3"},
    {"en": "Anna", "ru": "Анна", "have": "has", "be": "is", "was": "was", "past": "f", "pres": "3"},
    {"en": "Tom", "ru": "Том", "have": "has", "be": "is", "was": "was", "past": "m", "pres": "3"},
]


def person(i):
    return PEOPLE[i % len(PEOPLE)]


def cap(text):
    return text[:1].upper() + text[1:] if text else text


def ru_now(who):
    return who["ru"] if who["en"] in {"Anna", "Tom"} else who["ru"].lower()


def past_ru(forms, who):
    return forms[who["past"]]


def pres_ru(forms, who):
    if who["en"] == "we":
        return forms["we"]
    if who["en"] == "they":
        return forms["they"]
    return forms[who["pres"]]


def fut_ru(forms, who):
    if who["en"] in forms:
        return forms[who["en"]]
    return forms["3"]


class Bank:
    def __init__(self):
        self.items = []
        self.seen = set()

    def add(self, ru, en, focus):
        if isinstance(en, str):
            en = [en]
        clean = []
        for item in en:
            if not item:
                continue
            item = cap(item.strip())
            if item not in clean:
                clean.append(item)
        ru = " ".join(ru.split())
        if not ru or ru in self.seen or not clean:
            return False
        if any(len(item.replace("?", "").replace(".", "").split()) > 16 for item in clean):
            return False
        if any(re.search(r'["“”«»;:()\[\]/]', item) for item in clean):
            return False
        self.seen.add(ru)
        self.items.append({"ru": ru, "en": clean, "focus": focus})
        return True

    def n(self, focus):
        return sum(1 for item in self.items if item["focus"] == focus)


def finish(bank, lesson_id):
    rule = [item for item in bank.items if item["focus"] == "rule"]
    contrast = [item for item in bank.items if item["focus"] == "contrast"]
    if len(rule) < 100 or len(contrast) < 50:
        raise SystemExit(f"lesson {lesson_id}: rule {len(rule)} contrast {len(contrast)}")
    return rule[:100] + contrast[:50]


def word_used(word, text, extra=None):
    hay = text.lower()
    token = word.lower()
    forms = {token, token + "s", token + "es"}
    if token.endswith("y"):
        forms.add(token[:-1] + "ies")
    if token.endswith("e"):
        forms.update({token + "d", token[:-1] + "ing"})
    forms.update({token + "ed", token + "ing"})
    if extra:
        forms.update(part.strip().lower() for part in extra.split(","))
    if " " in token:
        if token in hay or any(form and form in hay for form in forms):
            return True
        bits = token.split()
        head, rest = bits[0], bits[1:]
        heads = {head, head + "s", head + "ed", head + "ing", head + "d"}
        if head.endswith("e"):
            heads.update({head + "d", head[:-1] + "ing"})
        if head.endswith("y"):
            heads.add(head[:-1] + "ied")
        irregular = {
            "have": {"has", "had", "having"}, "be": {"is", "are", "was", "were", "been", "being"},
            "get": {"got", "gets", "getting"}, "grow": {"grew", "grown", "growing"},
            "come": {"came", "comes", "coming"}, "break": {"broke", "broken", "breaking"},
            "mean": {"meant", "meaning"}, "wake": {"woke", "woken", "waking"},
            "run": {"ran", "running"}, "catch": {"caught", "catching"}, "keep": {"kept", "keeping"},
            "make": {"made", "making"}, "buy": {"bought", "buying"}, "pay": {"paid", "paying"},
            "feel": {"felt", "feeling"}, "lend": {"lent", "lending"},
        }
        heads.update(irregular.get(head, set()))
        skip = {"your", "his", "her", "my", "our", "their", "a", "the"}
        return any(item in hay for item in heads) and all(bit in hay for bit in rest if bit not in skip)
    return any(form in hay for form in forms if form)


def theory(rule, when, not_when, tip):
    return [
        {"type": "p", "text": rule},
        {"type": "h", "text": "Когда правило нужно"},
        {"type": "list", "items": when},
        {"type": "h", "text": "Когда правило не нужно"},
        {"type": "list", "items": not_when},
        {"type": "tip", "text": tip},
    ]


def lesson_obj(id_, section, title, subtitle, theory_blocks, words, bank):
    if len(words) != 40:
        raise SystemExit(f"lesson {id_}: {len(words)} words")
    items = finish(bank, id_)
    text = " ".join(answer for item in items for answer in item["en"])
    missing = [word["en"] for word in words if not word_used(word["en"], text, word.get("forms"))]
    if missing:
        raise SystemExit(f"lesson {id_}: words missing from sentences: {', '.join(missing)}")
    return {
        "id": id_,
        "section": section,
        "title": title,
        "subtitle": subtitle,
        "theory": theory_blocks,
        "words": words,
        "items": items,
    }


# Everyday actions with full English and Russian forms.
ACTIONS = [
    {"en": "forget the wallet", "pp": "forgotten the wallet", "past": "forgot the wallet", "ing": "forgetting the wallet",
     "ru_acc": "кошелёк", "past_ru": {"m": "забыл", "f": "забыла", "pl": "забыли"},
     "pres_ru": {"1": "забываю", "2": "забываешь", "3": "забывает", "we": "забываем", "they": "забывают"},
     "fut_ru": {"I": "забуду", "you": "забудешь", "we": "забудем", "they": "забудут", "3": "забудет"},
     "imp_ru": "забывать", "proc_ru": {"m": "забывал", "f": "забывала", "pl": "забывали"}},
    {"en": "pay the bill", "pp": "paid the bill", "past": "paid the bill", "ing": "paying the bill",
     "ru_acc": "счёт", "past_ru": {"m": "оплатил", "f": "оплатила", "pl": "оплатили"},
     "pres_ru": {"1": "оплачиваю", "2": "оплачиваешь", "3": "оплачивает", "we": "оплачиваем", "they": "оплачивают"},
     "fut_ru": {"I": "оплачу", "you": "оплатишь", "we": "оплатим", "they": "оплатят", "3": "оплатит"},
     "imp_ru": "оплачивать", "proc_ru": {"m": "оплачивал", "f": "оплачивала", "pl": "оплачивали"}},
    {"en": "visit the neighbour", "pp": "visited the neighbour", "past": "visited the neighbour", "ing": "visiting the neighbour",
     "ru_acc": "соседа", "past_ru": {"m": "навестил", "f": "навестила", "pl": "навестили"},
     "pres_ru": {"1": "навещаю", "2": "навещаешь", "3": "навещает", "we": "навещаем", "they": "навещают"},
     "fut_ru": {"I": "навещу", "you": "навестишь", "we": "навестим", "they": "навестят", "3": "навестит"},
     "imp_ru": "навещать", "proc_ru": {"m": "навещал", "f": "навещала", "pl": "навещали"}},
    {"en": "cook breakfast", "pp": "cooked breakfast", "past": "cooked breakfast", "ing": "cooking breakfast",
     "ru_acc": "завтрак", "past_ru": {"m": "приготовил", "f": "приготовила", "pl": "приготовили"},
     "pres_ru": {"1": "готовлю", "2": "готовишь", "3": "готовит", "we": "готовим", "they": "готовят"},
     "fut_ru": {"I": "приготовлю", "you": "приготовишь", "we": "приготовим", "they": "приготовят", "3": "приготовит"},
     "imp_ru": "готовить", "proc_ru": {"m": "готовил", "f": "готовила", "pl": "готовили"}},
    {"en": "find the glasses", "pp": "found the glasses", "past": "found the glasses", "ing": "looking for the glasses",
     "ru_acc": "очки", "past_ru": {"m": "нашёл", "f": "нашла", "pl": "нашли"},
     "pres_ru": {"1": "ищу", "2": "ищешь", "3": "ищет", "we": "ищем", "they": "ищут"},
     "fut_ru": {"I": "найду", "you": "найдёшь", "we": "найдём", "they": "найдут", "3": "найдёт"},
     "imp_ru": "искать", "proc_ru": {"m": "искал", "f": "искала", "pl": "искали"},
     "pres_en": "look for the glasses"},
    {"en": "spill the medicine", "pp": "spilt the medicine", "past": "spilt the medicine", "ing": "spilling the medicine",
     "ru_acc": "лекарство", "past_ru": {"m": "пролил", "f": "пролила", "pl": "пролили"},
     "pres_ru": {"1": "проливаю", "2": "проливаешь", "3": "проливает", "we": "проливаем", "they": "проливают"},
     "fut_ru": {"I": "пролью", "you": "прольёшь", "we": "прольём", "they": "прольют", "3": "прольёт"},
     "imp_ru": "проливать", "proc_ru": {"m": "проливал", "f": "проливала", "pl": "проливали"}},
    {"en": "burn the pan", "pp": "burnt the pan", "past": "burnt the pan", "ing": "burning the pan",
     "ru_acc": "сковородку", "past_ru": {"m": "сжёг", "f": "сожгла", "pl": "сожгли"},
     "pres_ru": {"1": "жгу", "2": "жжёшь", "3": "жжёт", "we": "жжём", "they": "жгут"},
     "fut_ru": {"I": "сожгу", "you": "сожжёшь", "we": "сожжём", "they": "сожгут", "3": "сожжёт"},
     "imp_ru": "жечь", "proc_ru": {"m": "жёг", "f": "жгла", "pl": "жгли"}},
    {"en": "clean the carpet", "pp": "cleaned the carpet", "past": "cleaned the carpet", "ing": "cleaning the carpet",
     "ru_acc": "ковёр", "past_ru": {"m": "почистил", "f": "почистила", "pl": "почистили"},
     "pres_ru": {"1": "чищу", "2": "чистишь", "3": "чистит", "we": "чистим", "they": "чистят"},
     "fut_ru": {"I": "почищу", "you": "почистишь", "we": "почистим", "they": "почистят", "3": "почистит"},
     "imp_ru": "чистить", "proc_ru": {"m": "чистил", "f": "чистила", "pl": "чистили"}},
    {"en": "check the email", "pp": "checked the email", "past": "checked the email", "ing": "checking the email",
     "ru_acc": "почту", "past_ru": {"m": "проверил", "f": "проверила", "pl": "проверили"},
     "pres_ru": {"1": "проверяю", "2": "проверяешь", "3": "проверяет", "we": "проверяем", "they": "проверяют"},
     "fut_ru": {"I": "проверю", "you": "проверишь", "we": "проверим", "they": "проверят", "3": "проверит"},
     "imp_ru": "проверять", "proc_ru": {"m": "проверял", "f": "проверяла", "pl": "проверяли"}},
    {"en": "write the report", "pp": "written the report", "past": "wrote the report", "ing": "writing the report",
     "ru_acc": "отчёт", "past_ru": {"m": "написал", "f": "написала", "pl": "написали"},
     "pres_ru": {"1": "пишу", "2": "пишешь", "3": "пишет", "we": "пишем", "they": "пишут"},
     "fut_ru": {"I": "напишу", "you": "напишешь", "we": "напишем", "they": "напишут", "3": "напишет"},
     "imp_ru": "писать", "proc_ru": {"m": "писал", "f": "писала", "pl": "писали"}},
    {"en": "paint the fence", "pp": "painted the fence", "past": "painted the fence", "ing": "painting the fence",
     "ru_acc": "забор", "past_ru": {"m": "покрасил", "f": "покрасила", "pl": "покрасили"},
     "pres_ru": {"1": "крашу", "2": "красишь", "3": "красит", "we": "красим", "they": "красят"},
     "fut_ru": {"I": "покрашу", "you": "покрасишь", "we": "покрасим", "they": "покрасят", "3": "покрасит"},
     "imp_ru": "красить", "proc_ru": {"m": "красил", "f": "красила", "pl": "красили"}},
    {"en": "repair the piano", "pp": "repaired the piano", "past": "repaired the piano", "ing": "repairing the piano",
     "ru_acc": "пианино", "past_ru": {"m": "починил", "f": "починила", "pl": "починили"},
     "pres_ru": {"1": "чиню", "2": "чинишь", "3": "чинит", "we": "чиним", "they": "чинят"},
     "fut_ru": {"I": "починю", "you": "починишь", "we": "починим", "they": "починят", "3": "починит"},
     "imp_ru": "чинить", "proc_ru": {"m": "чинил", "f": "чинила", "pl": "чинили"}},
    {"en": "wash the dishes", "pp": "washed the dishes", "past": "washed the dishes", "ing": "washing the dishes",
     "ru_acc": "посуду", "past_ru": {"m": "помыл", "f": "помыла", "pl": "помыли"},
     "pres_ru": {"1": "мою", "2": "моешь", "3": "моет", "we": "моем", "they": "моют"},
     "fut_ru": {"I": "помою", "you": "помоешь", "we": "помоем", "they": "помоют", "3": "помоет"},
     "imp_ru": "мыть", "proc_ru": {"m": "мыл", "f": "мыла", "pl": "мыли"}},
    {"en": "deliver the parcel", "pp": "delivered the parcel", "past": "delivered the parcel", "ing": "delivering the parcel",
     "ru_acc": "посылку", "past_ru": {"m": "доставил", "f": "доставила", "pl": "доставили"},
     "pres_ru": {"1": "доставляю", "2": "доставляешь", "3": "доставляет", "we": "доставляем", "they": "доставляют"},
     "fut_ru": {"I": "доставлю", "you": "доставишь", "we": "доставим", "they": "доставят", "3": "доставит"},
     "imp_ru": "доставлять", "proc_ru": {"m": "доставлял", "f": "доставляла", "pl": "доставляли"}},
    {"en": "pack the laptop", "pp": "packed the laptop", "past": "packed the laptop", "ing": "packing the laptop",
     "ru_acc": "ноутбук", "past_ru": {"m": "собрал", "f": "собрала", "pl": "собрали"},
     "pres_ru": {"1": "собираю", "2": "собираешь", "3": "собирает", "we": "собираем", "they": "собирают"},
     "fut_ru": {"I": "соберу", "you": "соберёшь", "we": "соберём", "they": "соберут", "3": "соберёт"},
     "imp_ru": "собирать", "proc_ru": {"m": "собирал", "f": "собирала", "pl": "собирали"}},
    {"en": "read the newspaper", "pp": "read the newspaper", "past": "read the newspaper", "ing": "reading the newspaper",
     "ru_acc": "газету", "past_ru": {"m": "прочитал", "f": "прочитала", "pl": "прочитали"},
     "pres_ru": {"1": "читаю", "2": "читаешь", "3": "читает", "we": "читаем", "they": "читают"},
     "fut_ru": {"I": "прочитаю", "you": "прочитаешь", "we": "прочитаем", "they": "прочитают", "3": "прочитает"},
     "imp_ru": "читать", "proc_ru": {"m": "читал", "f": "читала", "pl": "читали"}},
    {"en": "water the garden", "pp": "watered the garden", "past": "watered the garden", "ing": "watering the garden",
     "ru_acc": "сад", "past_ru": {"m": "полил", "f": "полила", "pl": "полили"},
     "pres_ru": {"1": "поливаю", "2": "поливаешь", "3": "поливает", "we": "поливаем", "they": "поливают"},
     "fut_ru": {"I": "полью", "you": "польёшь", "we": "польём", "they": "польют", "3": "польёт"},
     "imp_ru": "поливать", "proc_ru": {"m": "поливал", "f": "поливала", "pl": "поливали"}},
    {"en": "call the client", "pp": "called the client", "past": "called the client", "ing": "calling the client",
     "ru_acc": "клиенту", "past_ru": {"m": "позвонил", "f": "позвонила", "pl": "позвонили"},
     "pres_ru": {"1": "звоню", "2": "звонишь", "3": "звонит", "we": "звоним", "they": "звонят"},
     "fut_ru": {"I": "позвоню", "you": "позвонишь", "we": "позвоним", "they": "позвонят", "3": "позвонит"},
     "imp_ru": "звонить", "proc_ru": {"m": "звонил", "f": "звонила", "pl": "звонили"}},
    {"en": "fix the tap", "pp": "fixed the tap", "past": "fixed the tap", "ing": "fixing the tap",
     "ru_acc": "кран", "past_ru": {"m": "починил", "f": "починила", "pl": "починили"},
     "pres_ru": {"1": "чиню", "2": "чинишь", "3": "чинит", "we": "чиним", "they": "чинят"},
     "fut_ru": {"I": "починю", "you": "починишь", "we": "починим", "they": "починят", "3": "починит"},
     "imp_ru": "чинить", "proc_ru": {"m": "чинил", "f": "чинила", "pl": "чинили"}},
    {"en": "translate the document", "pp": "translated the document", "past": "translated the document", "ing": "translating the document",
     "ru_acc": "документ", "past_ru": {"m": "перевёл", "f": "перевела", "pl": "перевели"},
     "pres_ru": {"1": "перевожу", "2": "переводишь", "3": "переводит", "we": "переводим", "they": "переводят"},
     "fut_ru": {"I": "переведу", "you": "переведёшь", "we": "переведём", "they": "переведут", "3": "переведёт"},
     "imp_ru": "переводить", "proc_ru": {"m": "переводил", "f": "переводила", "pl": "переводили"}},
]


DETAIL = {
    "forget the wallet": ("забытый кошелёк", "Забыв кошелёк"),
    "pay the bill": ("оплаченный счёт", "Оплатив счёт"),
    "visit the neighbour": ("соседка", "Навестив соседа"),
    "cook breakfast": ("готовый завтрак", "Приготовив завтрак"),
    "find the glasses": ("найденные очки", "Найдя очки"),
    "spill the medicine": ("пролитое лекарство", "Пролив лекарство"),
    "burn the pan": ("сгоревшая сковородка", "Сжёгши сковородку"),
    "clean the carpet": ("почищенный ковёр", "Почистив ковёр"),
    "check the email": ("проверенная почта", "Проверив почту"),
    "write the report": ("написанный отчёт", "Написав отчёт"),
    "paint the fence": ("покрашенный забор", "Покрасив забор"),
    "repair the piano": ("починенное пианино", "Починив пианино"),
    "wash the dishes": ("помытая посуда", "Помыв посуду"),
    "deliver the parcel": ("доставленная посылка", "Доставив посылку"),
    "pack the laptop": ("собранный ноутбук", "Собрав ноутбук"),
    "read the newspaper": ("прочитанная газета", "Прочитав газету"),
    "water the garden": ("политый сад", "Полив сад"),
    "call the client": ("клиент", "Позвонив клиенту"),
    "fix the tap": ("починенный кран", "Починив кран"),
    "translate the document": ("переведённый документ", "Переведя документ"),
}


def action(i):
    return ACTIONS[i % len(ACTIONS)]


def detail(act):
    return DETAIL[act["en"]]


def obj_en(act):
    return act["en"].split(" ", 1)[1]


def is_plural_obj(act):
    return obj_en(act) in {"the glasses", "the dishes"}


def expand(bank, maker):
    i = 0
    while (bank.n("rule") < 100 or bank.n("contrast") < 50) and i < 2000:
        maker(bank, i)
        i += 1
    return bank


def add_rows(bank, rows):
    for ru, en, focus in rows:
        bank.add(ru, en, focus)


# Manual coverage keeps every lesson word inside a natural sentence.
COVER = {}


def C(lesson, rows):
    COVER[lesson] = rows


C(17, [
    ("Я уже побывал в Испании.", ["I have been to Spain.", "I've been to Spain."], "rule"),
    ("Том уже уехал в Париж.", ["Tom has gone to Paris."], "rule"),
    ("Я уже забыл кошелёк.", ["I have already forgotten the wallet.", "I've already forgotten the wallet."], "rule"),
    ("Анна уже нашла очки.", ["Anna has already found the glasses."], "rule"),
    ("Мы уже приготовили завтрак.", ["We have already cooked breakfast."], "rule"),
    ("Они уже купили бензин.", ["They have already bought petrol."], "rule"),
    ("Ты уже оплатил счёт?", ["Have you paid the bill yet?"], "rule"),
    ("Я ещё не решил.", ["I haven't decided yet.", "I have not decided yet."], "rule"),
    ("Сосед уже ушёл.", ["The neighbour has already left."], "rule"),
    ("Я никогда не играл в шахматы.", ["I have never played chess."], "rule"),
    ("Это мороженое очень вкусное, я уже попробовал.", ["This ice cream is delicious, I have already tried it."], "rule"),
    ("Мы ещё не были за границей.", ["We haven't been abroad yet."], "rule"),
    ("Анна уже навестила бабушку.", ["Anna has already visited her grandmother."], "rule"),
    ("Я уже пролил лекарство.", ["I have already spilt the medicine."], "rule"),
    ("Кто-то уже почистил ковёр.", ["Somebody has already cleaned the carpet."], "rule"),
    ("Том уже сжёг сковородку.", ["Tom has already burnt the pan."], "rule"),
    ("Учёный уже изобрёл новое лекарство.", ["The scientist has already invented a new medicine."], "rule"),
    ("Я уже поднял газету.", ["I have already picked up the newspaper."], "rule"),
    ("Мой брат уже вырос.", ["My brother has already grown up."], "rule"),
    ("Анна уже вернулась.", ["Anna is already back.", "Anna has already come back."], "rule"),
    ("Я уже нашёл нужное слово.", ["I have already found the right word."], "rule"),
    ("Они уже переехали.", ["They have already moved."], "rule"),
    ("Пока что я выучил десять слов.", ["So far I have learnt ten words."], "rule"),
    ("Я впервые пробую это блюдо.", ["This is the first time I have tried this dish."], "rule"),
    ("Сегодня утром я уже выпил чай.", ["I have already drunk tea this morning."], "rule"),
    ("Мы уже были у моря.", ["We have already been to the sea."], "rule"),
    ("Ребёнок уже уснул.", ["The child has already fallen asleep."], "rule"),
    ("Дождь уже прекратился.", ["The rain has already stopped."], "rule"),
    ("Я учился весь день.", ["I have studied all day.", "I've studied all day."], "rule"),
    ("Вчера я был в Испании.", ["I was in Spain yesterday."], "contrast"),
    ("Том уехал в Париж в понедельник.", ["Tom went to Paris on Monday."], "contrast"),
    ("Я забыл кошелёк вчера.", ["I forgot the wallet yesterday."], "contrast"),
    ("Анна нашла очки утром.", ["Anna found the glasses in the morning."], "contrast"),
    ("Мы приготовили завтрак в восемь.", ["We cooked breakfast at eight."], "contrast"),
    ("Они купили бензин вчера.", ["They bought petrol yesterday."], "contrast"),
    ("Ты оплатил счёт в пятницу?", ["Did you pay the bill on Friday?"], "contrast"),
    ("Вчера я решил остаться.", ["I decided to stay yesterday."], "contrast"),
    ("Сосед ушёл час назад.", ["The neighbour left an hour ago."], "contrast"),
    ("В детстве я играл в шахматы.", ["I played chess as a child."], "contrast"),
    ("Вчера мороженое было вкусным.", ["The ice cream was delicious yesterday."], "contrast"),
    ("В прошлом году мы были за границей.", ["We were abroad last year."], "contrast"),
    ("Анна навестила бабушку в воскресенье.", ["Anna visited her grandmother on Sunday."], "contrast"),
    ("Я пролил лекарство утром.", ["I spilt the medicine in the morning."], "contrast"),
    ("Ковёр почистили вчера.", ["They cleaned the carpet yesterday."], "contrast"),
    ("Том сжёг сковородку вечером.", ["Tom burnt the pan in the evening."], "contrast"),
    ("Учёный изобрёл это лекарство давно.", ["The scientist invented this medicine long ago."], "contrast"),
    ("Я поднял газету минуту назад.", ["I picked up the newspaper a minute ago."], "contrast"),
    ("Мой брат вырос в этом городе.", ["My brother grew up in this city."], "contrast"),
    ("Анна вернулась вчера вечером.", ["Anna came back yesterday evening."], "contrast"),
    ("Сейчас я ищу нужное слово.", ["I am looking for the right word now."], "contrast"),
    ("Они переехали в прошлом месяце.", ["They moved last month."], "contrast"),
    ("Вчера я выучил десять слов.", ["I learnt ten words yesterday."], "contrast"),
    ("В прошлый раз блюдо было другим.", ["Last time the dish was different."], "contrast"),
    ("Утром я выпил чай.", ["I drank tea in the morning."], "contrast"),
    ("В прошлом году мы были у моря.", ["We were at the sea last year."], "contrast"),
    ("Ребёнок уснул час назад.", ["The child fell asleep an hour ago."], "contrast"),
    ("Дождь прекратился вечером.", ["The rain stopped in the evening."], "contrast"),
    ("Вчера я учился весь день.", ["I studied all day yesterday."], "contrast"),
])


ADJ_RU = ("ый", "ий", "ой", "ая", "ое", "ые", "ный", "кий")


def short_ru(word):
    return word["ru"].split(";")[0].split(",")[0].strip()


def is_adj(word):
    ru = short_ru(word)
    return (not word.get("forms")) and " " not in word["en"] and ru.endswith(ADJ_RU)


def cover_word(lesson_id, word):
    return make_cover(LESSON_KIND[lesson_id], word)


def _old_cover_word(lesson_id, word):
    en, ru = word["en"], short_ru(word)
    kind = LESSON_KIND[lesson_id]
    if word.get("forms"):
        base = en
        pp = word["forms"].split(",")[-1].strip()
        past = word["forms"].split(",")[0].strip()
        if kind == "pp":
            return [
                (f"Я уже успел {ru}.", f"I have already managed to {base}.", "rule"),
                (f"Вчера я решил {ru}.", f"I decided to {base} yesterday.", "contrast"),
            ]
        if kind == "pastperf":
            return [
                (f"Когда мы пришли, я уже успел {ru}.", f"When we arrived, I had already managed to {base}.", "rule"),
                (f"Вчера я успел {ru}.", f"I managed to {base} yesterday.", "contrast"),
            ]
        if kind == "futperf":
            return [
                (f"К пятнице я уже успею {ru}.", f"By Friday I will have managed to {base}.", "rule"),
                (f"В пятницу я успею {ru}.", f"On Friday I will manage to {base}.", "contrast"),
            ]
        if kind == "ppc":
            return [
                (f"Я уже час пытаюсь {ru}.", f"I have been trying to {base} for an hour.", "rule"),
                (f"Сейчас я пытаюсь {ru}.", f"I am trying to {base} now.", "contrast"),
            ]
        if kind == "pastppc":
            return [
                (f"Когда мы пришли, я уже час пытался {ru}.", f"When we arrived, I had been trying to {base} for an hour.", "rule"),
                (f"Когда мы пришли, я пытался {ru}.", f"When we arrived, I was trying to {base}.", "contrast"),
            ]
        if kind == "futppc":
            return [
                (f"К вечеру я уже час буду пытаться {ru}.", f"By evening I will have been trying to {base} for an hour.", "rule"),
                (f"Вечером я буду пытаться {ru}.", f"In the evening I will be trying to {base}.", "contrast"),
            ]
        if kind == "ing":
            return [
                (f"Пока я пытался {ru}, зазвонил телефон.", f"While trying to {base}, I heard a noise.", "rule"),
                (f"Я пытался {ru} и услышал шум.", f"I tried to {base} and heard a noise.", "contrast"),
            ]
        if kind == "participle":
            return [
                (f"Сделав это, я перестал {ru}.", f"Having finished, I stopped trying to {base}.", "rule"),
                (f"Я закончил и перестал {ru}.", f"I finished and stopped trying to {base}.", "contrast"),
            ]
        if kind == "passive":
            return [
                (f"Это нужно {ru} каждое утро.", f"This has to be done, people {base} it every morning.", "rule"),
                (f"Я {ru} это каждое утро.", f"I {base} this every morning.", "contrast"),
            ]
        return [
            (f"Я уже успел {ru}.", f"I have already {pp} it.", "rule"),
            (f"Вчера я {past} это.", f"I {past} it yesterday.", "contrast"),
        ]
    if is_adj(word):
        if kind in {"ppc", "pastppc", "futppc"}:
            return [
                (f"Весь день погода была {ru}.", f"The weather has been {en} all day.", "rule"),
                (f"Вчера погода была {ru}.", f"The weather was {en} yesterday.", "contrast"),
            ]
        if kind in {"ing", "ppart", "participle"}:
            return [
                (f"Это {ru} место.", f"This is a {en} place.", "rule"),
                (f"Место кажется {ru}.", f"The place looks {en}.", "contrast"),
            ]
        return [
            (f"Результат уже {ru}.", f"The result is already {en}.", "rule"),
            (f"Вчера результат был {ru}.", f"The result was {en} yesterday.", "contrast"),
        ]
    # nouns and phrases
    chunk_en = en if " " in en else f"the {en}"
    if kind == "pp":
        return [
            (f"Я уже слышал про {ru}.", f"I have already heard about {chunk_en}.", "rule"),
            (f"Вчера я слышал про {ru}.", f"I heard about {chunk_en} yesterday.", "contrast"),
        ]
    if kind == "pastperf":
        return [
            (f"Когда мы пришли, я уже слышал про {ru}.", f"When we arrived, I had already heard about {chunk_en}.", "rule"),
            (f"Вчера я слышал про {ru}.", f"I heard about {chunk_en} yesterday.", "contrast"),
        ]
    if kind == "futperf":
        return [
            (f"К пятнице я уже узнаю про {ru}.", f"By Friday I will have heard about {chunk_en}.", "rule"),
            (f"В пятницу я узнаю про {ru}.", f"On Friday I will hear about {chunk_en}.", "contrast"),
        ]
    if kind == "ppc":
        return [
            (f"Я думаю про {ru} уже час.", f"I have been thinking about {chunk_en} for an hour.", "rule"),
            (f"Сейчас я думаю про {ru}.", f"I am thinking about {chunk_en} now.", "contrast"),
        ]
    if kind == "pastppc":
        return [
            (f"Когда мы пришли, я уже час думал про {ru}.", f"When we arrived, I had been thinking about {chunk_en} for an hour.", "rule"),
            (f"Когда мы пришли, я думал про {ru}.", f"When we arrived, I was thinking about {chunk_en}.", "contrast"),
        ]
    if kind == "futppc":
        return [
            (f"К вечеру я уже час буду думать про {ru}.", f"By evening I will have been thinking about {chunk_en} for an hour.", "rule"),
            (f"Вечером я буду думать про {ru}.", f"In the evening I will be thinking about {chunk_en}.", "contrast"),
        ]
    if kind == "ing":
        return [
            (f"Думая про {ru}, я остановился.", f"Thinking about {chunk_en}, I stopped.", "rule"),
            (f"Я подумал про {ru} и остановился.", f"I thought about {chunk_en} and stopped.", "contrast"),
        ]
    if kind == "ppart":
        return [
            (f"Это история про {ru}.", f"This is a story about {chunk_en}.", "rule"),
            (f"Вчера я рассказал историю про {ru}.", f"Yesterday I told a story about {chunk_en}.", "contrast"),
        ]
    if kind == "participle":
        return [
            (f"Услышав про {ru}, я остановился.", f"Having heard about {chunk_en}, I stopped.", "rule"),
            (f"Я услышал про {ru} и остановился.", f"I heard about {chunk_en} and stopped.", "contrast"),
        ]
    if kind == "passive_cont":
        return [
            (f"Сейчас про {ru} говорят в новостях.", f"The {en} is being discussed now." if " " not in en else f"{cap(en)} is being discussed now.", "rule"),
            (f"Про {ru} говорят каждое утро.", f"The {en} is discussed every morning." if " " not in en else f"{cap(en)} is discussed every morning.", "contrast"),
        ]
    if kind == "passive_perf":
        return [
            (f"Про {ru} уже рассказали.", f"The {en} has already been discussed." if " " not in en else f"{cap(en)} has already been discussed.", "rule"),
            (f"Про {ru} рассказали вчера.", f"The {en} was discussed yesterday." if " " not in en else f"{cap(en)} was discussed yesterday.", "contrast"),
        ]
    return [
        (f"Про {ru} говорят каждое утро.", f"The {en} is discussed every morning." if " " not in en else f"{cap(en)} is discussed every morning.", "rule"),
        (f"Я говорю про {ru} каждое утро.", f"I talk about {chunk_en} every morning.", "contrast"),
    ]


LESSON_KIND = {
    17: "pp", 18: "pastperf", 19: "futperf", 20: "pp",
    21: "ppc", 22: "pastppc", 23: "futppc", 24: "ppc",
    25: "ing", 26: "ppart", 27: "participle", 28: "participle",
    29: "passive", 30: "passive_cont", 31: "passive_perf", 32: "passive",
}


def add_coverage(bank, lesson_id):
    if lesson_id in COVER:
        add_rows(bank, COVER[lesson_id])
    text = " ".join(answer for item in bank.items for answer in item["en"]).lower()
    for word in WORDS[lesson_id]:
        if word_used(word["en"], text, word.get("forms")):
            continue
        for ru, en, focus in cover_word(lesson_id, word):
            if not bank.add(ru, en, focus):
                bank.add(f"{ru} Ещё раз.", en, focus)
        text = " ".join(answer for item in bank.items for answer in item["en"]).lower()


WHEN = [("утром", "in the morning"), ("вечером", "in the evening"), ("после обеда", "after lunch"), ("дома", "at home")]


def slot(i):
    who = person(i)
    act = action(i // len(PEOPLE))
    when_ru, when_en = WHEN[(i // (len(PEOPLE) * len(ACTIONS))) % len(WHEN)]
    return who, act, when_ru, when_en


def third_form(base):
    if base.endswith(("s", "sh", "ch", "x", "o")):
        return base + "es"
    if base.endswith("y") and base[-2] not in "aeiou":
        return base[:-1] + "ies"
    return base + "s"


def usual_en(who, act):
    phrase = act.get("pres_en") or act["en"]
    verb, rest = phrase.split(" ", 1)
    if who["pres"] == "3":
        verb = third_form(verb)
    return f"{verb} {rest}"


def make_pp(bank, i):
    who, act, when_ru, when_en = slot(i)
    done = past_ru(act["past_ru"], who)
    kind = i % 4
    if kind == 0:
        bank.add(f"{who['ru']} уже {done} {act['ru_acc']}.", f"{who['en']} {who['have']} already {act['pp']}.", "rule")
    elif kind == 1:
        bank.add(f"{who['ru']} только что {done} {act['ru_acc']}.", f"{who['en']} {who['have']} just {act['pp']}.", "rule")
    elif kind == 2:
        neg = "hasn't" if who["have"] == "has" else "haven't"
        bank.add(f"{who['ru']} ещё не {done} {act['ru_acc']}.", f"{who['en']} {neg} {act['pp']} yet.", "rule")
    else:
        aux = "Has" if who["have"] == "has" else "Have"
        bank.add(f"{who['ru']} уже {done} {act['ru_acc']}?", f"{aux} {who['en']} {act['pp']} yet?", "rule")
    bank.add(f"{who['ru']} {done} {act['ru_acc']} вчера.", f"{who['en']} {act['past']} yesterday.", "contrast")
    if i % 2 == 0:
        bank.add(f"Сейчас {ru_now(who)} {pres_ru(act['pres_ru'], who)} {act['ru_acc']}.", f"{who['en']} {who['be']} {act['ing']} now.", "contrast")
    else:
        bank.add(f"{who['ru']} обычно {pres_ru(act['pres_ru'], who)} {act['ru_acc']} {when_ru}.", f"{who['en']} usually {usual_en(who, act)} {when_en}.", "contrast")


def make_pastperf(bank, i):
    who, act, when_ru, when_en = slot(i)
    done = past_ru(act["past_ru"], who)
    bank.add(f"Когда мы пришли, {ru_now(who)} уже {done} {act['ru_acc']}.", f"When we arrived, {who['en']} had already {act['pp']}.", "rule")
    bank.add(f"До обеда {ru_now(who)} уже {done} {act['ru_acc']}.", f"Before lunch {who['en']} had already {act['pp']}.", "rule")
    bank.add(f"{who['ru']} {done} {act['ru_acc']} вчера.", f"{who['en']} {act['past']} yesterday.", "contrast")
    bank.add(f"Сейчас {ru_now(who)} уже {done} {act['ru_acc']}.", f"{who['en']} {who['have']} already {act['pp']}.", "contrast")


def make_futperf(bank, i):
    who, act, when_ru, when_en = slot(i)
    fut = fut_ru(act["fut_ru"], who)
    bank.add(f"К пятнице {ru_now(who)} уже {fut} {act['ru_acc']}.", f"By Friday {who['en']} will have {act['pp']}.", "rule")
    bank.add(f"К тому времени {ru_now(who)} уже {fut} {act['ru_acc']}.", f"By then {who['en']} will have {act['pp']}.", "rule")
    bank.add(f"В пятницу {ru_now(who)} {fut} {act['ru_acc']}.", f"On Friday {who['en']} will {act['en']}.", "contrast")
    bank.add(f"Завтра {ru_now(who)} {fut} {act['ru_acc']}.", f"Tomorrow {who['en']} will {act['en']}.", "contrast")


def make_ppc(bank, i):
    who, act, when_ru, when_en = slot(i)
    bank.add(f"{who['ru']} {pres_ru(act['pres_ru'], who)} {act['ru_acc']} уже час.", f"{who['en']} {who['have']} been {act['ing']} for an hour.", "rule")
    bank.add(f"{who['ru']} {pres_ru(act['pres_ru'], who)} {act['ru_acc']} с утра.", f"{who['en']} {who['have']} been {act['ing']} since morning.", "rule")
    bank.add(f"{who['ru']} уже {past_ru(act['past_ru'], who)} {act['ru_acc']}.", f"{who['en']} {who['have']} already {act['pp']}.", "contrast")
    bank.add(f"Сейчас {ru_now(who)} {pres_ru(act['pres_ru'], who)} {act['ru_acc']}.", f"{who['en']} {who['be']} {act['ing']} now.", "contrast")


def make_pastppc(bank, i):
    who, act, when_ru, when_en = slot(i)
    proc = act["proc_ru"][who["past"]]
    bank.add(f"Когда мы пришли, {ru_now(who)} уже час {proc} {act['ru_acc']}.", f"When we arrived, {who['en']} had been {act['ing']} for an hour.", "rule")
    bank.add(f"К обеду {ru_now(who)} уже час {proc} {act['ru_acc']}.", f"By lunch {who['en']} had been {act['ing']} for an hour.", "rule")
    bank.add(f"Когда мы пришли, {ru_now(who)} {proc} {act['ru_acc']}.", f"When we arrived, {who['en']} {who['was']} {act['ing']}.", "contrast")
    bank.add(f"{who['ru']} {past_ru(act['past_ru'], who)} {act['ru_acc']} вчера.", f"{who['en']} {act['past']} yesterday.", "contrast")


def future_be(who):
    return {"I": "буду", "you": "будешь", "we": "будем", "they": "будут"}.get(who["en"], "будет")


def make_futppc(bank, i):
    who, act, when_ru, when_en = slot(i)
    be = future_be(who)
    bank.add(f"К пятнице {ru_now(who)} уже час {be} {act['imp_ru']} {act['ru_acc']}.", f"By Friday {who['en']} will have been {act['ing']} for an hour.", "rule")
    bank.add(f"К вечеру {ru_now(who)} уже два часа {be} {act['imp_ru']} {act['ru_acc']}.", f"By evening {who['en']} will have been {act['ing']} for two hours.", "rule")
    bank.add(f"В пятницу {ru_now(who)} {be} {act['imp_ru']} {act['ru_acc']}.", f"On Friday {who['en']} will be {act['ing']}.", "contrast")
    bank.add(f"К пятнице {ru_now(who)} уже {fut_ru(act['fut_ru'], who)} {act['ru_acc']}.", f"By Friday {who['en']} will have {act['pp']}.", "contrast")


def make_ing(bank, i):
    who, act, when_ru, when_en = slot(i)
    other = action(i + 3)
    ger = {
        "забывать": "Забывая", "оплачивать": "Оплачивая", "навещать": "Навещая", "готовить": "Готовя",
        "искать": "Ища", "проливать": "Проливая", "жечь": "Сжигая", "чистить": "Чистя",
        "проверять": "Проверяя", "писать": "Записывая", "красить": "Крася", "чинить": "Чиня",
        "мыть": "Промывая", "доставлять": "Доставляя", "собирать": "Собирая", "читать": "Читая",
        "поливать": "Поливая", "звонить": "Звоня", "переводить": "Переводя",
    }[act["imp_ru"]]
    noticed = {"m": "заметил", "f": "заметила", "pl": "заметили"}[who["past"]]
    bank.add(f"{ger} {act['ru_acc']} {when_ru}, {ru_now(who)} {noticed} {other['ru_acc']}.", f"{cap(act['ing'])}, {who['en']} noticed {obj_en(other)} {when_en}.", "rule")
    bank.add(f"Человек, который сейчас {pres_ru(act['pres_ru'], who)} {act['ru_acc']}, наш сосед.", f"The person {act['ing']} is our neighbour.", "rule")
    bank.add(f"{who['ru']} {past_ru(act['past_ru'], who)} {act['ru_acc']} {when_ru} и {noticed} {other['ru_acc']}.", f"{who['en']} {act['past']} {when_en} and noticed {obj_en(other)}.", "contrast")
    bank.add(f"Сейчас {ru_now(who)} {pres_ru(act['pres_ru'], who)} {act['ru_acc']}.", f"{who['en']} {who['be']} {act['ing']} now.", "contrast")


def thing_action(i):
    things = [item for item in ACTIONS if obj_en(item) not in {"the neighbour", "the client", "breakfast"}]
    return things[i % len(things)]


def make_ppart(bank, i):
    who, _, when_ru, when_en = slot(i)
    act = thing_action(i)
    place_ru, place_en = [("на столе", "on the table"), ("у двери", "by the door"), ("на кухне", "in the kitchen"), ("у окна", "by the window")][i % 4]
    pp_ru, _ = detail(act)
    pp = act["pp"].split()[0]
    noun = obj_en(act).replace("the ", "")
    plural = is_plural_obj(act)
    bank.add(f"{cap(pp_ru)} {('лежат' if plural else 'лежит')} {place_ru}.", f"The {pp} {noun} {'are' if plural else 'is'} {place_en}.", "rule")
    took = "взяла" if who["past"] == "f" else "взяли" if who["past"] == "pl" else "взял"
    pp_acc = {
        "забытый кошелёк": "забытый кошелёк", "оплаченный счёт": "оплаченный счёт",
        "найденные очки": "найденные очки", "пролитое лекарство": "пролитое лекарство",
        "сгоревшая сковородка": "сгоревшую сковородку", "почищенный ковёр": "почищенный ковёр",
        "проверенная почта": "проверенную почту", "написанный отчёт": "написанный отчёт",
        "покрашенный забор": "покрашенный забор", "починенное пианино": "починенное пианино",
        "помытая посуда": "помытую посуду", "доставленная посылка": "доставленную посылку",
        "собранный ноутбук": "собранный ноутбук", "прочитанная газета": "прочитанную газету",
        "политый сад": "политый сад", "починенный кран": "починенный кран",
        "переведённый документ": "переведённый документ", "готовый завтрак": "готовый завтрак",
    }.get(pp_ru, pp_ru)
    bank.add(f"{who['ru']} {took} {pp_acc} {place_ru}.", f"{who['en']} took the {pp} {noun} {place_en}.", "rule")
    bank.add(f"{who['ru']} {past_ru(act['past_ru'], who)} {act['ru_acc']} {when_ru}.", f"{who['en']} {act['past']} {when_en}.", "contrast")
    bank.add(f"Сейчас {ru_now(who)} {pres_ru(act['pres_ru'], who)} {act['ru_acc']}.", f"{who['en']} {who['be']} {act['ing']} now.", "contrast")


def make_participle(bank, i):
    who, act, when_ru, when_en = slot(i)
    _, having_ru = detail(act)
    left = {"m": "ушёл", "f": "ушла", "pl": "ушли"}[who["past"]]
    closed = {"m": "закрыл", "f": "закрыла", "pl": "закрыли"}[who["past"]]
    bank.add(f"{having_ru} {when_ru}, {ru_now(who)} {left} домой.", f"Having {act['pp']}, {who['en']} went home {when_en}.", "rule")
    bank.add(f"{having_ru}, {ru_now(who)} {closed} дверь.", f"Having {act['pp']}, {who['en']} closed the door.", "rule")
    bank.add(f"{who['ru']} {past_ru(act['past_ru'], who)} {act['ru_acc']} {when_ru} и {left} домой.", f"{who['en']} {act['past']} {when_en} and went home.", "contrast")
    bank.add(f"Сейчас {ru_now(who)} {pres_ru(act['pres_ru'], who)} {act['ru_acc']}.", f"{who['en']} {who['be']} {act['ing']} now.", "contrast")


PASSIVE_OBJ = [
    ("the bill", "Счёт", False), ("the carpet", "Ковёр", False), ("the fence", "Забор", False),
    ("the report", "Отчёт", False), ("the parcel", "Посылка", False), ("the dishes", "Посуда", True),
    ("the glasses", "Очки", True), ("the document", "Документ", False), ("the piano", "Пианино", False),
    ("the tap", "Кран", False), ("the garden", "Сад", False), ("the laptop", "Ноутбук", False),
]


def make_passive(bank, i):
    who, act, when_ru, when_en = slot(i)
    obj = obj_en(act)
    plural = is_plural_obj(act)
    pp = act["pp"].split()[0]
    habit_ru, habit_en = [("каждое утро", "every morning"), ("по вечерам", "in the evening"), ("по субботам", "on Saturdays")][i % 3]
    bank.add(f"{cap(act['ru_acc'])} {act['pres_ru']['they']} {habit_ru}.", f"{cap(obj)} {'are' if plural else 'is'} {pp} {habit_en}.", "rule")
    past_ru_t, past_en = [("вчера", "yesterday"), ("в понедельник", "on Monday"), ("утром", "in the morning")][i % 3]
    bank.add(f"{cap(act['ru_acc'])} {act['past_ru']['pl']} {past_ru_t}.", f"{cap(obj)} {'were' if plural else 'was'} {pp} {past_en}.", "rule")
    bank.add(f"{who['ru']} {pres_ru(act['pres_ru'], who)} {act['ru_acc']} каждое утро.", f"{who['en']} {usual_en(who, act)} every morning.", "contrast")
    bank.add(f"{who['ru']} {past_ru(act['past_ru'], who)} {act['ru_acc']} вчера.", f"{who['en']} {act['past']} yesterday.", "contrast")


def make_passive_cont(bank, i):
    who, act, when_ru, when_en = slot(i)
    obj = obj_en(act)
    plural = is_plural_obj(act)
    pp = act["pp"].split()[0]
    place_ru, place_en = [("на кухне", "in the kitchen"), ("дома", "at home"), ("у двери", "by the door")][i % 3]
    bank.add(f"Сейчас {act['ru_acc']} {act['pres_ru']['they']} {place_ru}.", f"{cap(obj)} {'are' if plural else 'is'} being {pp} {place_en} now.", "rule")
    hour_ru, hour_en = [("в шесть", "at six"), ("в семь", "at seven"), ("в восемь", "at eight")][i % 3]
    bank.add(f"Вчера {hour_ru} {act['ru_acc']} {act['proc_ru']['pl']}.", f"Yesterday {hour_en} {obj} {'were' if plural else 'was'} being {pp}.", "rule")
    bank.add(f"{cap(act['ru_acc'])} {act['pres_ru']['they']} каждое утро.", f"{cap(obj)} {'are' if plural else 'is'} {pp} every morning.", "contrast")
    bank.add(f"Сейчас {ru_now(who)} {pres_ru(act['pres_ru'], who)} {act['ru_acc']}.", f"{who['en']} {who['be']} {act['ing']} now.", "contrast")


def make_passive_perf(bank, i):
    who, act, when_ru, when_en = slot(i)
    obj = obj_en(act)
    plural = is_plural_obj(act)
    pp = act["pp"].split()[0]
    place_ru, place_en = [("на кухне", "in the kitchen"), ("дома", "at home"), ("у двери", "by the door")][i % 3]
    bank.add(f"{cap(act['ru_acc'])} уже {act['past_ru']['pl']} {place_ru}.", f"{cap(obj)} {'have' if plural else 'has'} already been {pp} {place_en}.", "rule")
    bank.add(f"Когда мы пришли, {act['ru_acc']} уже {act['past_ru']['pl']} {place_ru}.", f"When we arrived, {obj} had already been {pp} {place_en}.", "rule")
    bank.add(f"{who['ru']} уже {past_ru(act['past_ru'], who)} {act['ru_acc']}.", f"{who['en']} {who['have']} already {act['pp']}.", "contrast")
    bank.add(f"{cap(act['ru_acc'])} {act['past_ru']['pl']} вчера.", f"{cap(obj)} {'were' if plural else 'was'} {pp} yesterday.", "contrast")


def make_review_perfect(bank, i):
    (make_pp, make_pastperf, make_futperf)[i % 3](bank, i)


def make_review_cont(bank, i):
    (make_ppc, make_pastppc, make_futppc)[i % 3](bank, i)


def make_review_part(bank, i):
    (make_ing, make_ppart, make_participle)[i % 3](bank, i)


def make_review_passive(bank, i):
    (make_passive, make_passive_cont, make_passive_perf)[i % 3](bank, i)


MAKERS = {
    17: make_pp, 18: make_pastperf, 19: make_futperf, 20: make_review_perfect,
    21: make_ppc, 22: make_pastppc, 23: make_futppc, 24: make_review_cont,
    25: make_ing, 26: make_ppart, 27: make_participle, 28: make_review_part,
    29: make_passive, 30: make_passive_cont, 31: make_passive_perf, 32: make_review_passive,
}

META = {
    17: ("Perfect", "Present Perfect", "Результат к настоящему и граница с простым прошедшим",
         "Present Perfect нужен, когда важен результат сейчас, опыт или период, который ещё не закончился. Форма: <b>have/has + третья форма</b>.",
         ["Результат важен сейчас.", "Период ещё не закрыт: this morning, so far.", "Опыт без точного закрытого времени."],
         ["Названо законченное прошлое: yesterday, last year.", "Обычное действие: usually.", "Действие идёт прямо сейчас."],
         "Сначала решите, есть ли связь с настоящим. Если назван закрытый момент прошлого, нужен Past Simple."),
    18: ("Perfect", "Past Perfect", "Более раннее прошлое и граница с Past Simple",
         "Past Perfect нужен, когда одно прошлое действие уже закончилось раньше другого прошлого момента. Форма: <b>had + третья форма</b>.",
         ["К моменту в прошлом действие уже было сделано.", "Есть второе прошлое: when we arrived, before lunch."],
         ["Есть только одно действие в прошлом.", "Результат важен сейчас: это Present Perfect."],
         "Past Perfect ставит прошлое ещё раньше. Если второго прошлого нет, достаточно Past Simple."),
    19: ("Perfect", "Future Perfect", "Готовность к будущему сроку",
         "Future Perfect нужен, когда действие уже будет закончено к будущему сроку. Форма: <b>will have + третья форма</b>.",
         ["Есть срок готовности: by Friday, by then.", "Важно, что к этому моменту дело уже будет сделано."],
         ["Просто будущее действие без срока готовности: on Friday, tomorrow."],
         "Will без have — просто будущее. Will have — уже готово к сроку."),
    20: ("Perfect", "Perfect Tenses", "Выбор между Present, Past и Future Perfect",
         "Времена Perfect показывают, что действие уже готово к точке отсчёта.",
         ["Результат к настоящему, к прошлому моменту или к будущему сроку."],
         ["Простой факт прошлого, простое будущее и действие сейчас."],
         "Сначала найдите точку отсчёта. Потом решите, нужно ли Perfect."),
    21: ("Perfect Continuous", "Present Perfect Continuous", "Процесс, который длится до сих пор",
         "Present Perfect Continuous нужен, когда процесс начался раньше и длится до сих пор. Форма: <b>have/has been + -ing</b>.",
         ["Есть длительность к настоящему: for an hour, since morning."],
         ["Важен готовый результат.", "Процесс идёт только сейчас, без длительности."],
         "Если важно, сколько уже длится процесс, нужен Perfect Continuous. Если важен готовый результат — Perfect."),
    22: ("Perfect Continuous", "Past Perfect Continuous", "Процесс, который уже шёл до точки в прошлом",
         "Past Perfect Continuous нужен, когда к моменту в прошлом процесс уже длился какое-то время. Форма: <b>had been + -ing</b>.",
         ["К прошлой точке процесс уже шёл какое-то время."],
         ["В тот момент процесс просто шёл, без длительности.", "Один законченный факт прошлого."],
         "Was doing — процесс в тот момент. Had been doing — процесс уже длился до того момента."),
    23: ("Perfect Continuous", "Future Perfect Continuous", "К сроку процесс уже будет длиться",
         "Future Perfect Continuous нужен, когда к будущему сроку процесс уже будет длиться какое-то время. Форма: <b>will have been + -ing</b>.",
         ["Есть будущий срок и длительность процесса."],
         ["Просто процесс в будущем.", "К сроку важен готовый результат."],
         "Will be doing — процесс в тот момент. Will have been doing — к сроку процесс уже длится."),
    24: ("Perfect Continuous", "Perfect Continuous Tenses", "Длительность процесса к точке отсчёта",
         "Perfect Continuous нужен, когда к точке отсчёта важно, сколько уже длится процесс.",
         ["К настоящему, прошлому или будущему сроку важна длительность."],
         ["Важен готовый результат.", "Процесс только в этот момент."],
         "Спросите себя: важен результат или сколько уже длится процесс."),
    25: ("Причастия", "Present Participle Simple", "Одновременность и признак через -ing",
         "Present Participle — форма на <b>-ing</b>. Она показывает действие одновременно с другим или признак.",
         ["Два действия идут одновременно.", "Признак: the person washing the dishes."],
         ["Обычное сказуемое.", "Два действия просто подряд через and."],
         "Если в русской фразе есть одновременность или признак, часто нужен -ing."),
    26: ("Причастия", "Past Participle", "Третья форма как признак, а не как сказуемое",
         "Past Participle — третья форма глагола. Она может быть признаком предмета.",
         ["Нужен признак предмета: какой?"],
         ["Кто-то сам сделал действие.", "Действие идёт сейчас."],
         "Если спрашивают, кто что сделал, нужна личная форма. Если какой предмет — третья форма."),
    27: ("Причастия", "Present Participle Perfect", "Сначала закончил, потом следующее действие",
         "Having done показывает, что одно действие закончилось раньше следующего. Форма: <b>having + третья форма</b>.",
         ["Сначала действие завершено, потом происходит следующее."],
         ["Два действия просто подряд.", "Действие идёт сейчас."],
         "Having done — сначала закончил. And — просто два действия одно за другим."),
    28: ("Причастия", "The Participle", "Выбор между -ing, третьей формой и having done",
         "Нужно выбрать форму: -ing для одновременности, третью форму для признака, having done для порядка действий.",
         ["Одновременность, признак или сначала закончил."],
         ["Обычное сказуемое и два действия через and."],
         "Сначала решите, нужна ли вообще причастная форма."),
    29: ("Passive", "Simple Passive", "Важен объект и факт действия",
         "Simple Passive нужен, когда важен предмет и факт действия. Форма: <b>be + третья форма</b>.",
         ["Исполнитель неизвестен или неважен."],
         ["Назван исполнитель и он важен."],
         "Если подлежащее само делает действие, нужен актив. Если действие делают над предметом, нужен пассив."),
    30: ("Passive", "Continuous Passive", "Процесс над предметом прямо сейчас",
         "Continuous Passive нужен, когда над предметом идёт процесс. Форма: <b>be being + третья форма</b>.",
         ["Процесс над предметом сейчас или в названный момент."],
         ["Обычный факт.", "Исполнитель сам делает действие сейчас."],
         "Is washed — факт. Is being washed — процесс над предметом прямо сейчас."),
    31: ("Passive", "Perfect Passive", "Результат над предметом к моменту",
         "Perfect Passive нужен, когда к моменту важен результат действия над предметом. Форма: <b>have/had been + третья форма</b>.",
         ["Результат уже есть сейчас или уже был к прошлому моменту."],
         ["Исполнитель важен.", "Просто факт в прошлом."],
         "Have been done — результат над предметом. Has done — исполнитель сам сделал."),
    32: ("Passive", "Passive Voice", "Выбор вида пассива или актива",
         "Нужно выбрать актив, Simple Passive, Continuous Passive или Perfect Passive.",
         ["Факт, процесс или результат над предметом."],
         ["Исполнитель сам делает действие."],
         "Сначала решите, кто подлежащее: исполнитель или предмет."),
}


def prefer_coverage(bank, lesson_id):
    text = ""
    missing = []
    for word in WORDS[lesson_id]:
        if not word_used(word["en"], text, word.get("forms")):
            missing.append(word)
    # Keep sentences that introduce lesson words ahead of the repeated drill.
    def covers(item):
        blob = " ".join(item["en"])
        return any(word_used(word["en"], blob, word.get("forms")) for word in WORDS[lesson_id])
    bank.items.sort(key=lambda item: (0 if covers(item) else 1, 0 if item["focus"] == "rule" else 1))


def build_lesson(lesson_id):
    bank = Bank()
    add_coverage(bank, lesson_id)
    expand(bank, MAKERS[lesson_id])
    add_coverage(bank, lesson_id)
    prefer_coverage(bank, lesson_id)
    section, title, subtitle, rule, when, not_when, tip = META[lesson_id]
    return lesson_obj(lesson_id, section, title, subtitle, theory(rule, when, not_when, tip), WORDS[lesson_id], bank)


def write_all():
    OUT.mkdir(parents=True, exist_ok=True)
    for lesson_id in range(17, 33):
        lesson = build_lesson(lesson_id)
        path = OUT / f"{lesson_id:03d}.json"
        path.write_text(json.dumps(lesson, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {path.name}: {len(lesson['words'])} words, {len(lesson['items'])} items")


if __name__ == "__main__":
    write_all()

