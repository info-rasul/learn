"""Life-like coverage sentences so every lesson word appears in practice."""


def ing_form(verb):
    if verb.endswith("ie"):
        return verb[:-2] + "ying"
    if verb.endswith("e") and not verb.endswith(("ee", "oe")):
        return verb[:-1] + "ing"
    if verb in {"sit", "stop", "drop", "plan", "forget", "cut", "get"}:
        return verb + verb[-1] + "ing"
    return verb + "ing"


# verb: present I, past I, infinitive, object en, object ru acc. Empty object = intransitive.
VERB = {
    "forget": ("забываю", "забыл", "забыть", "the wallet", "кошелёк"),
    "decide": ("решаю", "решил", "решить", "", ""),
    "pay": ("оплачиваю", "оплатил", "оплатить", "the bill", "счёт"),
    "leave": ("ухожу", "ушёл", "уйти", "", ""),
    "visit": ("навещаю", "навестил", "навестить", "the neighbour", "соседа"),
    "spill": ("проливаю", "пролил", "пролить", "the medicine", "лекарство"),
    "invent": ("изобретаю", "изобрёл", "изобрести", "a new medicine", "новое лекарство"),
    "burn": ("сжигаю", "сжёг", "сжечь", "the pan", "сковородку"),
    "find": ("нахожу", "нашёл", "найти", "the glasses", "очки"),
    "study": ("учусь", "учился", "учиться", "", ""),
    "drink": ("пью", "выпил", "выпить", "tea", "чай"),
    "try": ("пробую", "попробовал", "попробовать", "this dish", "это блюдо"),
    "move": ("переезжаю", "переехал", "переехать", "", ""),
    "stop": ("останавливаюсь", "остановился", "остановиться", "", ""),
    "realise": ("осознаю", "осознал", "осознать", "the mistake", "ошибку"),
    "recognise": ("узнаю", "узнал", "узнать", "the guest", "гостя"),
    "fail": ("проваливаю", "провалил", "провалить", "the test", "проверку"),
    "water": ("поливаю", "полил", "полить", "the garden", "сад"),
    "cook": ("готовлю", "приготовил", "приготовить", "breakfast", "завтрак"),
    "watch": ("смотрю", "посмотрел", "посмотреть", "the match", "матч"),
    "smile": ("улыбаюсь", "улыбнулся", "улыбнуться", "", ""),
    "learn": ("учу", "выучил", "выучить", "ten words", "десять слов"),
    "build": ("строю", "построил", "построить", "the fence", "забор"),
    "say": ("говорю", "сказал", "сказать", "the truth", "правду"),
    "make": ("делаю", "сделал", "сделать", "breakfast", "завтрак"),
    "enjoy": ("наслаждаюсь", "получил удовольствие", "получить удовольствие", "the trip", "от поездки"),
    "rise": ("поднимаюсь", "поднялся", "подняться", "", ""),
    "understand": ("понимаю", "понял", "понять", "the rule", "правило"),
    "ski": ("катаюсь на лыжах", "покатался на лыжах", "покататься на лыжах", "", ""),
    "land": ("приземляюсь", "приземлился", "приземлиться", "", ""),
    "worry": ("волнуюсь", "волновался", "волноваться", "", ""),
    "guess": ("угадываю", "угадал", "угадать", "the result", "результат"),
    "check": ("проверяю", "проверил", "проверить", "the email", "почту"),
    "lend": ("одалживаю", "одолжил", "одолжить", "the umbrella", "зонт"),
    "crash": ("врезаюсь", "врезался", "врезаться", "", ""),
    "pass": ("сдаю", "сдал", "сдать", "the test", "проверку"),
    "use": ("пользуюсь", "воспользовался", "воспользоваться", "the laptop", "ноутбуком"),
    "return": ("возвращаюсь", "вернулся", "вернуться", "", ""),
    "expect": ("ожидаю", "ожидал", "ожидать", "the guest", "гостя"),
    "cry": ("плачу", "плакал", "плакать", "", ""),
    "paint": ("крашу", "покрасил", "покрасить", "the fence", "забор"),
    "repair": ("чиню", "починил", "починить", "the piano", "пианино"),
    "fix": ("чиню", "починил", "починить", "the tap", "кран"),
    "boil": ("кипячу", "вскипятил", "вскипятить", "the kettle", "чайник"),
    "melt": ("таю", "растаял", "растаять", "", ""),
    "walk": ("гуляю", "погулял", "погулять", "", ""),
    "call": ("звоню", "позвонил", "позвонить", "the client", "клиенту"),
    "improve": ("улучшаю", "улучшил", "улучшить", "the result", "результат"),
    "argue": ("спорю", "спорил", "спорить", "", ""),
    "arrive": ("прибываю", "прибыл", "прибыть", "", ""),
    "believe": ("верю", "поверил", "поверить", "the story", "истории"),
    "remember": ("помню", "вспомнил", "вспомнить", "the address", "адрес"),
    "prefer": ("предпочитаю", "предпочёл", "предпочесть", "tea", "чай"),
    "hear": ("слышу", "услышал", "услышать", "the news", "новость"),
    "need": ("нуждаюсь", "нуждался", "нуждаться", "a break", "в перерыве"),
    "drop": ("роняю", "уронил", "уронить", "the glasses", "очки"),
    "drive": ("еду", "ехал", "ехать", "", ""),
    "sit": ("сижу", "сидел", "сидеть", "", ""),
    "dance": ("танцую", "танцевал", "танцевать", "", ""),
    "invite": ("приглашаю", "пригласил", "пригласить", "the guest", "гостя"),
    "write": ("пишу", "написал", "написать", "the report", "отчёт"),
    "buy": ("покупаю", "купил", "купить", "the medicine", "лекарство"),
    "cut": ("режу", "порезал", "порезать", "the salad", "салат"),
    "shine": ("свечу", "светил", "светить", "", ""),
    "cost": ("стоит", "стоил", "стоить", "", ""),
    "meet": ("встречаю", "встретил", "встретить", "the client", "клиента"),
    "happen": ("случаюсь", "случился", "случиться", "", ""),
    "wear": ("ношу", "носил", "носить", "the jacket", "куртку"),
    "clean": ("чищу", "почистил", "почистить", "the carpet", "ковёр"),
    "win": ("выигрываю", "выиграл", "выиграть", "the game", "игру"),
    "spend": ("трачу", "потратил", "потратить", "too much", "слишком много"),

    "bark": ("лаю", "лаял", "лаять", "", ""),
    "investigate": ("расследую", "расследовал", "расследовать", "the theft", "кражу"),
    "overlook": ("выхожу", "выходил", "выходить", "the park", "на парк"),
    "lie": ("лежу", "лежал", "лежать", "", ""),
    "begin": ("начинаю", "начал", "начать", "the lecture", "лекцию"),
    "lead": ("веду", "вёл", "вести", "the guest", "гостя"),
    "deliver": ("доставляю", "доставил", "доставить", "the parcel", "посылку"),
    "steal": ("краду", "украл", "украсть", "the wallet", "кошелёк"),
    "injure": ("раню", "ранил", "ранить", "the passenger", "пассажира"),
    "wash": ("мою", "помыл", "помыть", "the dishes", "посуду"),
    "serve": ("обслуживаю", "обслужил", "обслужить", "the guest", "гостя"),
    "include": ("включаю", "включил", "включить", "the address", "адрес"),
    "cause": ("вызываю", "вызвал", "вызвать", "the accident", "аварию"),
    "spell": ("произношу по буквам", "произнёс по буквам", "произнести по буквам", "the surname", "фамилию"),
    "solve": ("решаю", "решил", "решить", "the problem", "задачу"),
    "disturb": ("беспокою", "побеспокоил", "побеспокоить", "the neighbour", "соседа"),
    "praise": ("хвалю", "похвалил", "похвалить", "the child", "ребёнка"),
    "interrupt": ("перебиваю", "перебил", "перебить", "the lecture", "лекцию"),
    "cancel": ("отменяю", "отменил", "отменить", "the concert", "концерт"),
    "sting": ("жалю", "ужалил", "ужалить", "", ""),
    "translate": ("перевожу", "перевёл", "перевести", "the document", "документ"),
    "search": ("обыскиваю", "обыскал", "обыскать", "the van", "фургон"),
    "test": ("проверяю", "проверил", "проверить", "the laptop", "ноутбук"),
    "frame": ("вставляю в рамку", "вставил в рамку", "вставить в рамку", "the picture", "снимок"),
}

STATE = {"believe", "remember", "prefer", "hear", "need", "understand", "realise", "recognise", "cost", "enjoy"}
FUT = {
    "forget": "забуду", "decide": "решу", "pay": "оплачу", "leave": "уйду", "visit": "навещу", "spill": "пролью",
    "invent": "изобрету", "burn": "сожгу", "find": "найду", "study": "поучусь", "drink": "выпью", "try": "попробую",
    "move": "перееду", "stop": "остановлюсь", "realise": "осознаю", "recognise": "узнаю", "fail": "провалю",
    "water": "полью", "cook": "приготовлю", "watch": "посмотрю", "smile": "улыбнусь", "learn": "выучу",
    "build": "построю", "say": "скажу", "make": "сделаю", "enjoy": "получу удовольствие", "rise": "поднимусь",
    "understand": "пойму", "ski": "покатаюсь", "land": "приземлюсь", "worry": "поволнуюсь", "guess": "угадаю",
    "check": "проверю", "lend": "одолжу", "crash": "врежусь", "pass": "сдам", "use": "воспользуюсь",
    "invite": "приглашу", "write": "напишу", "buy": "куплю", "cut": "порежу", "drive": "поеду",
    "dance": "потанцую", "drop": "уроню", "shine": "посвечу", "meet": "встречу", "sit": "посижу",
    "happen": "случится", "paint": "покрашу", "repair": "починю", "walk": "погуляю", "return": "вернусь",
    "expect": "буду ждать", "wear": "надену", "clean": "почищу", "win": "выиграю", "spend": "потрачу",
}
IMPF = {
    "invite": "приглашать", "write": "писать", "buy": "покупать", "pass": "сдавать", "cut": "резать",
    "drive": "ехать", "dance": "танцевать", "drop": "ронять", "shine": "светить", "meet": "встречать",
    "sit": "сидеть", "happen": "случаться", "paint": "красить", "repair": "чинить", "walk": "гулять",
    "wear": "носить", "clean": "чистить", "win": "выигрывать", "spend": "тратить", "expect": "ждать",
    "cost": "стоить", "wash": "мыть", "forget": "забывать", "pay": "оплачивать",
}

RU_PASS = {
    "deliver": "доставляют", "steal": "крадут", "injure": "ранят", "build": "строят", "spell": "произносят по буквам",
    "wash": "моют", "serve": "обслуживают", "solve": "решают", "disturb": "беспокоят", "praise": "хвалят",
    "interrupt": "перебивают", "cancel": "отменяют", "sting": "жалят", "repair": "чинят", "paint": "красят",
    "fix": "чинят", "clean": "чистят", "check": "проверяют", "translate": "переводят", "search": "обыскивают",
    "test": "проверяют", "frame": "вставляют в рамку",
}
RU_DONE = {
    "deliver": "доставили", "steal": "украли", "injure": "ранили", "build": "построили", "spell": "произнесли по буквам",
    "wash": "помыли", "serve": "обслужили", "solve": "решили", "disturb": "побеспокоили", "praise": "похвалили",
    "interrupt": "перебили", "cancel": "отменили", "sting": "ужалили", "repair": "починили", "paint": "покрасили",
    "fix": "починили", "clean": "почистили", "check": "проверили", "translate": "перевели", "search": "обыскали",
    "test": "проверили", "frame": "вставили в рамку",
}

# portable or ordinary nouns: nom, acc, english chunk, plural
NOUN = {
    "wallet": ("кошелёк", "кошелёк", "the wallet", False),
    "glasses": ("очки", "очки", "the glasses", True),
    "breakfast": ("завтрак", "завтрак", "breakfast", False),
    "petrol": ("бензин", "бензин", "petrol", False),
    "bill": ("счёт", "счёт", "the bill", False),
    "neighbour": ("сосед", "соседа", "the neighbour", False),
    "chess": ("шахматы", "шахматы", "chess", True),
    "carpet": ("ковёр", "ковёр", "the carpet", False),
    "pan": ("сковородка", "сковородку", "the pan", False),
    "medicine": ("лекарство", "лекарство", "the medicine", False),
    "scientist": ("учёный", "учёного", "the scientist", False),
    "word": ("слово", "слово", "the word", False),
    "child": ("ребёнок", "ребёнка", "the child", False),
    "station": ("вокзал", "вокзал", "the station", False),
    "trip": ("поездка", "поездку", "the trip", False),
    "garden": ("сад", "сад", "the garden", False),
    "guest": ("гость", "гостя", "the guest", False),
    "sea": ("море", "море", "the sea", False),
    "match": ("матч", "матч", "the match", False),
    "interview": ("собеседование", "собеседование", "the interview", False),
    "birthday": ("день рождения", "день рождения", "the birthday", False),
    "result": ("результат", "результат", "the result", False),
    "email": ("письмо", "письмо", "the email", False),
    "storm": ("гроза", "грозу", "the storm", False),
    "boot": ("ботинок", "ботинок", "the boot", False),
    "fish": ("рыба", "рыбу", "the fish", False),
    "colour": ("цвет", "цвет", "the colour", False),
    "dog": ("собака", "собаку", "the dog", False),
    "bank": ("банк", "банк", "the bank", False),
    "headache": ("головная боль", "головную боль", "a headache", False),
    "university": ("университет", "университет", "the university", False),
    "company": ("компания", "компанию", "the company", False),
    "food": ("еда", "еду", "the food", False),
    "road": ("дорога", "дорогу", "the road", False),
    "report": ("отчёт", "отчёт", "the report", False),
    "client": ("клиент", "клиента", "the client", False),
    "kitchen": ("кухня", "кухню", "the kitchen", False),
    "piano": ("пианино", "пианино", "the piano", False),
    "fence": ("забор", "забор", "the fence", False),
    "hand": ("рука", "руку", "the hand", False),
    "tap": ("кран", "кран", "the tap", False),
    "sweet": ("конфета", "конфету", "the sweet", False),
    "page": ("страница", "страницу", "the page", False),
    "kilometre": ("километр", "километр", "the kilometre", False),
    "farm": ("ферма", "ферму", "the farm", False),
    "hospital": ("больница", "больницу", "the hospital", False),
    "sign": ("вывеска", "вывеску", "the sign", False),
    "gym": ("спортзал", "спортзал", "the gym", False),
    "mistake": ("ошибка", "ошибку", "the mistake", False),
    "degree": ("градус", "градус", "the degree", False),
    "offer": ("предложение", "предложение", "the offer", False),
    "queue": ("очередь", "очередь", "the queue", False),
    "eye": ("глаз", "глаз", "the eye", False),
    "kettle": ("чайник", "чайник", "the kettle", False),
    "ice": ("лёд", "лёд", "the ice", False),
    "rain": ("дождь", "дождь", "the rain", False),
    "bench": ("скамейка", "скамейку", "the bench", False),
    "finger": ("палец", "палец", "the finger", False),
    "toothache": ("зубная боль", "зубную боль", "a toothache", False),
    "balcony": ("балкон", "балкон", "the balcony", False),
    "umbrella": ("зонт", "зонт", "the umbrella", False),
    "photo": ("фотография", "фотографию", "the photo", False),
    "hair": ("волосы", "волосы", "the hair", True),
    "guitar": ("гитара", "гитару", "the guitar", False),
    "game": ("игра", "игру", "the game", False),
    "sofa": ("диван", "диван", "the sofa", False),
    "wedding": ("свадьба", "свадьбу", "the wedding", False),
    "team": ("команда", "команду", "the team", False),
    "room": ("комната", "комнату", "the room", False),
    "armchair": ("кресло", "кресло", "the armchair", False),
    "newspaper": ("газета", "газету", "the newspaper", False),
    "vegetarian": ("вегетарианец", "вегетарианца", "the vegetarian", False),
    "meat": ("мясо", "мясо", "the meat", False),
    "salad": ("салат", "салат", "the salad", False),
    "theft": ("кража", "кражу", "the theft", False),
    "van": ("фургон", "фургон", "the van", False),
    "biscuit": ("печенье", "печенье", "the biscuit", False),
    "sandwich": ("бутерброд", "бутерброд", "the sandwich", False),
    "laptop": ("ноутбук", "ноутбук", "the laptop", False),
    "entrance": ("вход", "вход", "the entrance", False),
    "park": ("парк", "парк", "the park", False),
    "address": ("адрес", "адрес", "the address", False),
    "paper": ("бумага", "бумагу", "the paper", False),
    "wood": ("дерево", "дерево", "the wood", False),
    "fire": ("пожар", "пожар", "the fire", False),
    "cigarette": ("сигарета", "сигарету", "the cigarette", False),
    "surname": ("фамилия", "фамилию", "the surname", False),
    "accident": ("авария", "аварию", "the accident", False),
    "lecture": ("лекция", "лекцию", "the lecture", False),
    "document": ("документ", "документ", "the document", False),
    "wasp": ("оса", "осу", "the wasp", False),
    "dishes": ("посуда", "посуду", "the dishes", True),
    "place": ("место", "место", "the place", False),
    "jacket": ("куртка", "куртку", "the jacket", False),
    "scarf": ("шарф", "шарф", "the scarf", False),
    "coat": ("пальто", "пальто", "the coat", False),
    "box": ("коробка", "коробку", "the box", False),
    "picture": ("снимок", "снимок", "the picture", False),
    "roof": ("крыша", "крышу", "the roof", False),
    "flight": ("рейс", "рейс", "the flight", False),
    "passport": ("паспорт", "паспорт", "the passport", False),
    "beach": ("пляж", "пляж", "the beach", False),
    "boat": ("лодка", "лодку", "the boat", False),
    "flower": ("цветок", "цветок", "the flower", False),
    "horse": ("лошадь", "лошадь", "the horse", False),
    "mountain": ("гора", "гору", "the mountain", False),
    "path": ("тропа", "тропу", "the path", False),
    "bridge": ("мост", "мост", "the bridge", False),
    "parcel": ("посылка", "посылку", "the parcel", False),
    "uniform": ("форма", "форму", "the uniform", False),
    "colleague": ("коллега", "коллегу", "the colleague", False),
    "baby": ("младенец", "младенца", "the baby", False),
    "passenger": ("пассажир", "пассажира", "the passenger", False),
    "visa": ("виза", "визу", "the visa", False),
    "concert": ("концерт", "концерт", "the concert", False),
    "frame": ("рамка", "рамку", "the frame", False),
    "service": ("техосмотр", "техосмотр", "the service", False),
    "heart": ("сердце", "сердце", "the heart", False),
    "fight": ("драка", "драку", "the fight", False),
    "search": ("обыск", "обыск", "the search", False),
}

# adj: ru short, ru instrumental-ish for "was", english
ADJ = {
    "delicious": ("вкусное", "вкусным", "delicious"),
    "terrible": ("ужасный", "ужасным", "terrible"),
    "hot": ("горячий", "горячим", "hot"),
    "great": ("отличный", "отличным", "great"),
    "quiet": ("тихий", "тихим", "quiet"),
    "ready": ("готовый", "готовым", "ready"),
    "surprised": ("удивлённый", "удивлённым", "surprised"),
    "sunny": ("солнечный", "солнечным", "sunny"),
    "warm": ("тёплый", "тёплым", "warm"),
    "blue": ("синий", "синим", "blue"),
    "married": ("женатый", "женатым", "married"),
    "awful": ("ужасный", "ужасным", "awful"),
    "wet": ("мокрый", "мокрым", "wet"),
    "guilty": ("виноватый", "виноватым", "guilty"),
    "dirty": ("грязный", "грязным", "dirty"),
    "red": ("красный", "красным", "red"),
    "busy": ("занятой", "занятым", "busy"),
    "tired": ("уставший", "уставшим", "tired"),
    "patient": ("терпеливый", "терпеливым", "patient"),
    "rude": ("грубый", "грубым", "rude"),
    "cold": ("холодный", "холодным", "cold"),
    "lovely": ("чудесный", "чудесным", "lovely"),
    "expensive": ("дорогой", "дорогим", "expensive"),
    "boring": ("скучный", "скучным", "boring"),
    "fair": ("светлый", "светлым", "fair"),
    "heavy": ("тяжёлый", "тяжёлым", "heavy"),
    "unhappy": ("недовольный", "недовольным", "unhappy"),
    "popular": ("популярный", "популярным", "popular"),
    "bored": ("скучающий", "скучающим", "bored"),
    "interesting": ("интересный", "интересным", "interesting"),
    "tiring": ("утомительный", "утомительным", "tiring"),
    "exciting": ("захватывающий", "захватывающим", "exciting"),
    "disappointed": ("разочарованный", "разочарованным", "disappointed"),
    "embarrassed": ("смущённый", "смущённым", "embarrassed"),
    "confused": ("сбитый с толку", "сбитым с толку", "confused"),
    "annoyed": ("раздражённый", "раздражённым", "annoyed"),
    "exhausted": ("измученный", "измученным", "exhausted"),
    "frightened": ("испуганный", "испуганным", "frightened"),
    "surprising": ("удивительный", "удивительным", "surprising"),
    "disappointing": ("разочаровывающий", "разочаровывающим", "disappointing"),
    "confusing": ("запутанный", "запутанным", "confusing"),
    "annoying": ("раздражающий", "раздражающим", "annoying"),
    "worrying": ("тревожный", "тревожным", "worrying"),
    "safe": ("надёжный", "надёжным", "safe"),
    "dark": ("тёмный", "тёмным", "dark"),
}


def pair(rule_ru, rule_en, contrast_ru, contrast_en):
    return [
        (rule_ru, rule_en, "rule"),
        (contrast_ru, contrast_en, "contrast"),
    ]


def phrase_cover(kind, en):
    table = {
        "have been to": {
            "pp": pair("Я уже побывал в Испании.", "I have been to Spain.", "Я был в Испании в прошлом году.", "I was in Spain last year."),
        },
        "have gone to": {
            "pp": pair("Том уже уехал в Париж.", "Tom has gone to Paris.", "Том уехал в Париж в понедельник.", "Tom went to Paris on Monday."),
        },
        "ice cream": {
            "pp": pair("Я уже попробовал мороженое.", "I have already tried the ice cream.", "Я попробовал мороженое вчера.", "I tried the ice cream yesterday."),
        },
        "pick up": {
            "pp": pair("Я уже поднял газету.", "I have already picked up the newspaper.", "Я поднял газету утром.", "I picked up the newspaper in the morning."),
            "participle": pair("Подняв газету, я вышел.", "Having picked up the newspaper, I left.", "Я поднял газету и вышел.", "I picked up the newspaper and left."),
        },
        "grow up": {
            "pp": pair("Мой брат уже вырос.", "My brother has already grown up.", "Мой брат вырос здесь.", "My brother grew up here."),
        },
        "be back": {
            "pp": pair("Анна уже вернулась.", "Anna is already back.", "Анна вернулась вчера.", "Anna came back yesterday."),
        },
        "so far": {
            "pp": pair("Пока что я выучил десять слов.", "So far I have learnt ten words.", "Вчера я выучил десять слов.", "I learnt ten words yesterday."),
        },
        "the first time": {
            "pp": pair("Я впервые пробую это блюдо.", "This is the first time I have tried this dish.", "В прошлый раз блюдо было другим.", "Last time the dish was different."),
        },
        "this morning": {
            "pp": pair("Сегодня утром я уже выпил чай.", "I have already drunk tea this morning.", "Утром я выпил чай.", "I drank tea in the morning."),
            "pastperf": pair("Когда мы пришли, я уже выпил чай сегодня утром.", "When we arrived, I had already drunk tea this morning.", "Сегодня утром я выпил чай.", "I drank tea this morning."),
        },
        "come back": {
            "pp": pair("Они уже вернулись.", "They have already come back.", "Они вернулись вечером.", "They came back in the evening."),
        },
        "at once": {
            "pastperf": pair("Когда мы пришли, он уже сразу всё понял.", "When we arrived, he had already understood it at once.", "Он сразу всё понял.", "He understood it at once."),
        },
        "before that": {
            "pastperf": pair("До этого он уже закончил поездку.", "Before that he had already finished the trip.", "До этого он закончил поездку.", "Before that he finished the trip."),
        },
        "turn off": {
            "pastperf": pair("Когда мы пришли, он уже выключил свет.", "When we arrived, he had already turned off the light.", "Он выключил свет вечером.", "He turned off the light in the evening."),
        },
        "listen to": {
            "pastperf": pair("Когда мы пришли, она уже послушала радио.", "When we arrived, she had already listened to the radio.", "Она слушала радио вечером.", "She listened to the radio in the evening."),
        },
        "soon after": {
            "pastperf": pair("Вскоре после этого гости уже ушли.", "Soon after that the guests had already left.", "Вскоре после этого гости ушли.", "Soon after that the guests left."),
        },
        "after": {
            "pastperf": pair("После того как гости ушли, я уже помыл посуду.", "After the guests left, I had already washed the dishes.", "После обеда я помыл посуду.", "I washed the dishes after lunch."),
        },
        "by the time": {
            "futperf": pair("К тому времени как ты приедешь, я уже закончу отчёт.", "By the time you arrive, I will have finished the report.", "Когда ты приедешь, я закончу отчёт.", "When you arrive, I will finish the report."),
        },
        "summer holidays": {
            "futperf": pair("К июлю летние каникулы уже начнутся.", "By July the summer holidays will have started.", "Летние каникулы начнутся в июле.", "The summer holidays will start in July."),
        },
        "pay back": {
            "futperf": pair("К пятнице я уже верну долг.", "By Friday I will have paid back the loan.", "В пятницу я верну долг.", "I will pay back the loan on Friday."),
        },
        "make coffee": {
            "futperf": pair("К восьми я уже сварю кофе.", "By eight I will have made coffee.", "В восемь я сварю кофе.", "I will make coffee at eight."),
        },
        "feel sick": {
            "futperf": pair("К вечеру ему уже станет плохо.", "By evening he will have felt sick.", "Вечером ему станет плохо.", "He will feel sick in the evening."),
        },
        "in a year": {
            "futperf": pair("Через год я уже закончу курс.", "In a year I will have finished the course.", "Через год я закончу курс.", "I will finish the course in a year."),
        },
        "be sure": {
            "futperf": pair("К пятнице я уже буду уверен.", "By Friday I will be sure.", "В пятницу я буду уверен.", "I will be sure on Friday."),
        },
        "call back": {
            "futperf": pair("К обеду я уже перезвоню.", "By lunch I will have called back.", "После обеда я перезвоню.", "I will call back after lunch."),
        },
        "make it": {
            "futperf": pair("К началу я уже успею.", "By the start I will have made it.", "Я успею к началу.", "I will make it by the start."),
        },
        "in hospital": {
            "pp": pair("Он уже неделю лежит в больнице.", "He has been in hospital for a week.", "В прошлом году он лежал в больнице.", "He was in hospital last year."),
        },
        "out of breath": {
            "pp": pair("Я запыхался, потому что бежал.", "I am out of breath because I have been running.", "Вчера я запыхался на лестнице.", "I was out of breath on the stairs yesterday."),
            "pastppc": pair("Когда мы пришли, я уже запыхался.", "When we arrived, I was already out of breath.", "Вчера я запыхался.", "I was out of breath yesterday."),
        },
        "feel bad": {
            "pp": pair("Я плохо себя чувствую уже два дня.", "I have felt bad for two days.", "Вчера я плохо себя чувствовал.", "I felt bad yesterday."),
            "pastppc": pair("Когда мы пришли, я уже час плохо себя чувствовал.", "When we arrived, I had been feeling bad for an hour.", "Вчера я плохо себя чувствовал.", "I felt bad yesterday."),
        },
        "break down": {
            "pp": pair("Машина уже сломалась.", "The car has already broken down.", "Машина сломалась вчера.", "The car broke down yesterday."),
            "futppc": pair("К вечеру машина уже час будет стоять сломанной.", "By evening the car will have been broken down for an hour.", "Вечером машина может сломаться.", "The car may break down in the evening."),
        },
        "get dark": {
            "pp": pair("Уже стемнело.", "It has already got dark.", "Вчера стемнело рано.", "It got dark early yesterday."),
        },
        "how long": {
            "ppc": pair("Как долго ты уже ждёшь?", "How long have you been waiting?", "Сколько ты ждал вчера?", "How long did you wait yesterday?"),
        },
        "all day": {
            "ppc": pair("Я работаю весь день.", "I have been working all day.", "Вчера я работал весь день.", "I worked all day yesterday."),
        },
        "walk around": {
            "ppc": pair("Мы гуляем по парку уже час.", "We have been walking around the park for an hour.", "Сейчас мы гуляем по парку.", "We are walking around the park now."),
        },
        "be late": {
            "ppc": pair("Он опаздывает уже десять минут.", "He has been late for ten minutes.", "Вчера он опоздал.", "He was late yesterday."),
        },
        "more than": {
            "ppc": pair("Я жду больше часа.", "I have been waiting for more than an hour.", "Я ждал больше часа вчера.", "I waited for more than an hour yesterday."),
        },
        "mean to": {
            "ppc": pair("Я уже час собираюсь позвонить.", "I have been meaning to call for an hour.", "Сейчас я собираюсь позвонить.", "I am going to call now."),
        },
        "how many": {
            "ppc": pair("Сколько страниц ты уже написал?", "How many pages have you written so far?", "Сколько страниц ты написал вчера?", "How many pages did you write yesterday?"),
        },
        "how much": {
            "ppc": pair("Сколько времени ты уже ждёшь?", "How much time have you been waiting?", "Сколько времени ты ждал вчера?", "How much time did you wait yesterday?"),
        },
        "too many": {
            "ppc": pair("Я уже сделал слишком много ошибок.", "I have already made too many mistakes.", "Вчера я сделал слишком много ошибок.", "I made too many mistakes yesterday."),
        },
        "hurry up": {
            "ppc": pair("Поторопись, мы уже ждём.", "Hurry up, we have been waiting.", "Поторопись, мы ждём сейчас.", "Hurry up, we are waiting now."),
        },
        "smell of": {
            "pastppc": pair("Когда мы пришли, на кухне уже час пахло едой.", "When we arrived, the kitchen had been smelling of food for an hour.", "Сейчас на кухне пахнет едой.", "The kitchen smells of food now."),
        },
        "stay with": {
            "pastppc": pair("Когда мы приехали, они уже неделю гостили у друзей.", "When we arrived, they had been staying with friends for a week.", "Сейчас они гостят у друзей.", "They are staying with friends now."),
        },
        "on holiday": {
            "pastppc": pair("Когда мы позвонили, они уже неделю были в отпуске.", "When we called, they had been on holiday for a week.", "Сейчас они в отпуске.", "They are on holiday now."),
            "ing": pair("Будучи в отпуске, они не отвечали.", "Being on holiday, they did not answer.", "Они были в отпуске и не отвечали.", "They were on holiday and did not answer."),
        },
        "by bike": {
            "pastppc": pair("Когда мы встретились, он уже час ехал на велосипеде.", "When we met, he had been riding by bike for an hour.", "Сейчас он едет на велосипеде.", "He is riding by bike now."),
        },
        "complain about": {
            "pastppc": pair("Когда мы пришли, он уже неделю жаловался на шум.", "When we arrived, he had been complaining about the noise for a week.", "Сейчас он жалуется на шум.", "He is complaining about the noise now."),
        },
        "on time": {
            "pastppc": pair("К тому утру поезд уже месяц прибывал вовремя.", "By that morning the train had been arriving on time for a month.", "Сегодня поезд прибыл вовремя.", "The train arrived on time today."),
        },
        "look at": {
            "pastppc": pair("Когда мы вошли, она уже час смотрела на фото.", "When we came in, she had been looking at the photo for an hour.", "Сейчас она смотрит на фото.", "She is looking at the photo now."),
        },
        "wait for": {
            "pastppc": pair("Когда мы пришли, я уже час ждал автобус.", "When we arrived, I had been waiting for the bus for an hour.", "Сейчас я жду автобус.", "I am waiting for the bus now."),
            "ppc": pair("Я жду автобус уже час.", "I have been waiting for the bus for an hour.", "Сейчас я жду автобус.", "I am waiting for the bus now."),
        },
        "wash the dishes": {
            "futppc": pair("К восьми я уже полчаса буду мыть посуду.", "By eight I will have been washing the dishes for half an hour.", "В восемь я буду мыть посуду.", "At eight I will be washing the dishes."),
            "participle": pair("Помыв посуду, я вышел.", "Having washed the dishes, I left.", "Я помыл посуду и вышел.", "I washed the dishes and left."),
        },
        "have lunch": {
            "futppc": pair("К часу мы уже полчаса будем обедать.", "By one we will have been having lunch for half an hour.", "В час мы будем обедать.", "At one we will be having lunch."),
        },
        "wake up": {
            "futppc": pair("К семи ребёнок уже десять минут будет просыпаться.", "By seven the child will have been waking up for ten minutes.", "В семь ребёнок будет просыпаться.", "At seven the child will be waking up."),
        },
        "turn on": {
            "futppc": pair("К вечеру свет уже час будет включён.", "By evening the light will have been on for an hour.", "Вечером я включу свет.", "I will turn on the light in the evening."),
        },
        "have breakfast": {
            "ppc": pair("Я завтракаю уже двадцать минут.", "I have been having breakfast for twenty minutes.", "Сейчас я завтракаю.", "I am having breakfast now."),
        },
        "have a shower": {
            "ppc": pair("Я принимаю душ уже десять минут.", "I have been having a shower for ten minutes.", "Сейчас я принимаю душ.", "I am having a shower now."),
        },
        "have a break": {
            "ppc": pair("Мы делаем перерыв уже десять минут.", "We have been having a break for ten minutes.", "Сейчас мы делаем перерыв.", "We are having a break now."),
        },
        "have a look": {
            "ppc": pair("Я смотрю на это уже минуту.", "I have been having a look for a minute.", "Сейчас я взгляну.", "I am having a look now."),
        },
        "have a good time": {
            "ppc": pair("Мы хорошо проводим время уже час.", "We have been having a good time for an hour.", "Сейчас мы хорошо проводим время.", "We are having a good time now."),
        },
        "change your mind": {
            "ppc": pair("Он передумывает уже час.", "He has been changing his mind for an hour.", "Сейчас он передумывает.", "He is changing his mind now."),
        },
        "run out of": {
            "ppc": pair("У нас уже заканчивается бензин.", "We have been running out of petrol.", "Сейчас у нас заканчивается бензин.", "We are running out of petrol now."),
        },
        "have trouble": {
            "ppc": pair("У меня проблемы с отчётом уже неделю.", "I have been having trouble with the report for a week.", "Сейчас у меня проблемы с отчётом.", "I am having trouble with the report now."),
        },
        "while": {
            "ppc": pair("Пока ты звонил, я уже час ждал.", "While you were calling, I have been waiting for an hour.", "Пока ты звонил, я ждал.", "While you were calling, I waited."),
            "ing": pair("Пока я готовил завтрак, я слушал радио.", "While cooking breakfast, I listened to the radio.", "Я готовил завтрак и слушал радио.", "I cooked breakfast and listened to the radio."),
            "participle": pair("Пока я ждал, я читал газету.", "While waiting, I read the newspaper.", "Я ждал и читал газету.", "I waited and read the newspaper."),
        },
        "having done": {
            "ing": pair("Сделав работу, я ушёл.", "Having done the work, I left.", "Я сделал работу и ушёл.", "I did the work and left."),
            "participle": pair("Сделав работу, я закрыл дверь.", "Having done the work, I closed the door.", "Я сделал работу и закрыл дверь.", "I did the work and closed the door."),
        },
        "catch a cold": {
            "ing": pair("Простудившись, он остался дома.", "Having caught a cold, he stayed at home.", "Он простудился и остался дома.", "He caught a cold and stayed at home."),
            "participle": pair("Простудившись, он остался дома.", "Having caught a cold, he stayed at home.", "Он простудился вчера.", "He caught a cold yesterday."),
        },
        "set off": {
            "ing": pair("Отправившись в путь, мы закрыли дверь.", "Having set off, we closed the door.", "Мы отправились в путь и закрыли дверь.", "We set off and closed the door."),
            "participle": pair("Отправившись в путь, мы закрыли дверь.", "Having set off, we closed the door.", "Мы отправились в путь утром.", "We set off in the morning."),
        },
        "interested in": {
            "ppart": pair("Сосед, интересующийся музыкой, уже пришёл.", "The neighbour interested in music has already arrived.", "Сосед интересуется музыкой.", "The neighbour is interested in music."),
        },
        "be made from": {
            "ppart": pair("Эта бумага сделана из дерева.", "This paper is made from wood.", "Мы делаем бумагу из дерева.", "We make paper from wood."),
        },
        "be called": {
            "ppart": pair("Эту дорогу называют парковой.", "This road is called Park Road.", "Мы называем эту дорогу парковой.", "We call this road Park Road."),
        },
        "keep waiting": {
            "passive": pair("Меня заставляют ждать каждое утро.", "I am kept waiting every morning.", "Я жду каждое утро.", "I wait every morning."),
        },
        "can't stand": {
            "passive": pair("Такой шум нельзя терпеть.", "I can't stand this noise.", "Вчера этот шум мешал.", "This noise was annoying yesterday."),
        },
        "have something done": {
            "passive": pair("Мне чинят крышу, я поручил это сделать.", "I have something done, the roof is being repaired.", "Я сам чиню крышу.", "I repair the roof myself."),
        },
    }
    rows = table.get(en)
    if not rows:
        return None
    if kind in rows:
        return rows[kind]
    # Review lessons reuse a nearby family.
    fallback = {
        "pp": "pp",
        "pastperf": "pastperf",
        "futperf": "futperf",
        "ppc": "ppc",
        "pastppc": "pastppc",
        "futppc": "futppc",
        "ing": "ing",
        "ppart": "ppart",
        "participle": "participle",
        "passive": "passive",
        "passive_cont": "passive",
        "passive_perf": "passive",
    }[kind]
    if fallback in rows:
        return rows[fallback]
    return next(iter(rows.values()))


def special_cover(kind, en):
    rows = {
        "abroad": pair("Мы ещё не были за границей.", "We haven't been abroad yet.", "В прошлом году мы были за границей.", "We were abroad last year."),
        "nobody": pair("Когда мы пришли, никого уже не было.", "When we arrived, nobody had stayed.", "Вчера никого не было.", "Nobody was there yesterday."),
        "Sunday": pair("Когда мы пришли, воскресенье уже закончилось.", "When we arrived, Sunday had already ended.", "Мы уехали в воскресенье.", "We left on Sunday."),
        "still": pair("Когда мы пришли, он всё ещё ждал.", "When we arrived, he was still waiting.", "Он всё ещё дома.", "He is still at home."),
        "almost": pair("Когда мы пришли, отчёт был почти готов.", "When we arrived, the report was almost ready.", "Отчёт почти готов.", "The report is almost ready."),
        "late": pair("Когда мы пришли, было уже поздно.", "When we arrived, it was already late.", "Вчера мы пришли поздно.", "We arrived late yesterday."),
        "snow": pair("Когда мы вышли, снег уже растаял.", "When we arrived, the snow had already melted.", "Вчера шёл снег.", "It snowed yesterday."),
        "easily": pair("К пятнице я уже легко сдам проверку.", "By Friday I will have passed the test easily.", "Я легко сдам проверку.", "I will pass the test easily."),
        "early": pair("К пятнице я уже закончу рано.", "By Friday I will have finished early.", "Я закончу рано.", "I will finish early."),
        "later": pair("К вечеру я уже вернусь позже.", "By evening I will have come back later.", "Я вернусь позже.", "I will come back later."),
        "noon": pair("К полудню я уже закончу отчёт.", "By noon I will have finished the report.", "Я закончу отчёт в полдень.", "I will finish the report at noon."),
        "June": pair("К июню я уже закончу курс.", "By June I will have finished the course.", "Курс закончится в июне.", "The course will finish in June."),
        "July": pair("К июлю я уже уеду.", "By July I will have left.", "Я уеду в июле.", "I will leave in July."),
        "Tuesday": pair("К вторнику я уже оплачу счёт.", "By Tuesday I will have paid the bill.", "Я оплачу счёт во вторник.", "I will pay the bill on Tuesday."),
        "everyone": pair("К началу все уже придут.", "By the start everyone will have arrived.", "Все придут к началу.", "Everyone will arrive by the start."),
        "together": pair("Мы уже год работаем вместе.", "We have worked together for a year.", "Вчера мы работали вместе.", "We worked together yesterday."),
        "lunchtime": pair("К обеденному времени я уже закончил отчёт.", "By lunchtime I had already finished the report.", "Я закончил отчёт в обед.", "I finished the report at lunchtime."),
        "life": pair("Он уже изменил свою жизнь.", "He has already changed his life.", "Он изменил жизнь в прошлом году.", "He changed his life last year."),
        "hour": pair("Я жду уже час.", "I have been waiting for an hour.", "Я ждал час вчера.", "I waited for an hour yesterday."),
        "minute": pair("Я жду уже минуту.", "I have been waiting for a minute.", "Я подождал минуту.", "I waited for a minute."),
        "Japanese": pair("Я учу японский уже год.", "I have been learning Japanese for a year.", "Вчера я учил японский.", "I studied Japanese yesterday."),
        "well": pair("Он хорошо играет уже год.", "He has been playing well for a year.", "Вчера он играл хорошо.", "He played well yesterday."),
        "as": pair("Он работает здесь как повар уже год.", "He has been working here as a cook for a year.", "Он работает как повар.", "He works as a cook."),
        "west": pair("Мы едем на запад уже час.", "We have been driving west for an hour.", "Сейчас мы едем на запад.", "We are driving west now."),
        "hard": pair("Когда мы пришли, он уже час усердно работал.", "When we arrived, he had been working hard for an hour.", "Вчера он работал усердно.", "He worked hard yesterday."),
        "weather": pair("Когда мы вышли, погода уже час была плохой.", "When we left, the weather had been bad for an hour.", "Вчера погода была плохой.", "The weather was bad yesterday."),
        "taste": pair("Когда мы сели, суп уже остыл и был на вкус странным.", "When we sat down, the soup had gone cold and tasted strange.", "Суп был на вкус странным.", "The soup tasted strange."),
        "eye": pair("Когда мы пришли, у меня уже час болел глаз.", "When we arrived, my eye had been hurting for an hour.", "Вчера у меня болел глаз.", "My eye hurt yesterday."),
        "finger": pair("К вечеру палец уже час будет болеть.", "By evening my finger will have been hurting for an hour.", "Вечером палец будет болеть.", "In the evening my finger will hurt."),
        "toothache": pair("Зубная боль уже идёт час.", "I have had a toothache for an hour.", "Сейчас у меня зубная боль.", "I have a toothache now."),
        "everywhere": pair("Ища очки везде, я устал.", "Looking everywhere, I got tired.", "Я искал очки везде.", "I looked everywhere."),
        "police": pair("Полиция, расследуя кражу, приехала утром.", "The police, investigating the theft, arrived in the morning.", "Полиция приехала утром.", "The police arrived in the morning."),
        "Thursday": pair("В четверг я крашу забор уже весь день.", "On Thursday I have been painting the fence all day.", "В прошлый четверг я красил забор.", "I painted the fence last Thursday."),
        "during": pair("Во время лекции его перебили.", "He was interrupted during the lecture.", "Он говорил во время лекции.", "He spoke during the lecture."),
        "part": pair("Часть документа уже переведена.", "Part of the document has already been translated.", "Он перевёл часть документа.", "He translated part of the document."),
        "parking": pair("Парковка закрыта каждое воскресенье.", "The parking is closed every Sunday.", "Я закрываю парковку.", "I close the parking."),
        "himself": pair("Он сам чинит крышу.", "He repairs the roof himself.", "Крышу чинят без него.", "The roof is repaired without him."),
        "yourself": pair("Ты сам моешь посуду.", "You wash the dishes yourself.", "Посуду моют каждое утро.", "The dishes are washed every morning."),
    }
    if en not in rows:
        return None
    return rows[en]


def adapt_special(kind, en, rows):
    # Keep the hand-written pair when it already matches the lesson family.
    text = " ".join(item[1] for item in rows).lower()
    if kind == "pp" and ("have " in text or "has " in text or "haven't" in text):
        return rows
    if kind == "pastperf" and "had " in text:
        return rows
    if kind == "futperf" and "will have" in text:
        return rows
    if kind in {"ppc", "pastppc", "futppc"} and "been" in text:
        return rows
    if kind in {"ing", "participle"} and ("ing" in text or "having" in text or "while" in text):
        return rows
    if kind.startswith("passive") or kind == "ppart":
        return rows
    # Rebuild a simple pair that still contains the word.
    return noun_or_word_pair(kind, en, en, en)


PLACE = {
    "station", "garden", "sea", "university", "bank", "kitchen", "farm", "hospital", "gym",
    "park", "beach", "mountain", "path", "bridge", "entrance", "balcony", "room", "farm",
}


def noun_cover(kind, en):
    nom, acc, chunk, plural = NOUN[en]
    be = "are" if plural else "is"
    was = "were" if plural else "was"
    EVENT = {
        "trip": ("Я уже закончил поездку.", "I have already finished the trip.", "Я закончил поездку вчера.", "I finished the trip yesterday."),
        "interview": ("Я уже прошёл собеседование.", "I have already had the interview.", "Я прошёл собеседование вчера.", "I had the interview yesterday."),
        "birthday": ("Я уже отметил день рождения.", "I have already celebrated the birthday.", "Я отметил день рождения вчера.", "I celebrated the birthday yesterday."),
        "rain": ("Дождь уже закончился.", "The rain has already stopped.", "Дождь закончился вчера.", "The rain stopped yesterday."),
        "ice": ("Лёд уже растаял.", "The ice has already melted.", "Лёд растаял вчера.", "The ice melted yesterday."),
        "fire": ("Пожар уже потушили.", "The fire has already been stopped.", "Пожар потушили вчера.", "The fire was stopped yesterday."),
        "accident": ("Об аварии уже сообщили.", "The accident has already been reported.", "Об аварии сообщили вчера.", "The accident was reported yesterday."),
        "storm": ("Гроза уже закончилась.", "The storm has already stopped.", "Гроза закончилась вчера.", "The storm stopped yesterday."),
        "queue": ("Очередь уже прошла.", "The queue has already moved.", "Очередь прошла вчера.", "The queue moved yesterday."),
        "headache": ("Головная боль уже прошла.", "The headache has already gone.", "Вчера была головная боль.", "I had a headache yesterday."),
        "toothache": ("Зубная боль уже прошла.", "The toothache has already gone.", "Вчера была зубная боль.", "I had a toothache yesterday."),
        "paper": ("Я уже купил бумагу.", "I have already bought the paper.", "Я купил бумагу вчера.", "I bought the paper yesterday."),
        "wood": ("Стол уже сделан из дерева.", "The table is already made of wood.", "Стол сделали из дерева.", "They made the table of wood."),
        "food": ("Я уже купил еду.", "I have already bought the food.", "Я купил еду вчера.", "I bought the food yesterday."),
        "meat": ("Я уже купил мясо.", "I have already bought the meat.", "Я купил мясо вчера.", "I bought the meat yesterday."),
    }
    if en in EVENT and kind in {"pp", "pastperf", "futperf"}:
        rule_ru, rule_en, con_ru, con_en = EVENT[en]
        if kind == "pp":
            return pair(rule_ru, rule_en, con_ru, con_en)
        if kind == "pastperf":
            past_en = rule_en.replace("I have already ", "I had already ").replace(" has already ", " had already ").replace(" have already ", " had already ")
            mid = past_en if past_en.startswith("I ") else past_en[0].lower() + past_en[1:]
            return pair("Когда мы пришли, " + rule_ru[0].lower() + rule_ru[1:], "When we arrived, " + mid, con_ru, con_en)
        fut = rule_en.replace("I have already ", "I will have ").replace(" has already ", " will have ").replace(" have already ", " will have ")
        fut = fut.replace("The rain has already stopped.", "The rain will have stopped.").replace("The ice has already melted.", "The ice will have melted.").replace("The storm has already stopped.", "The storm will have stopped.").replace("The queue has already moved.", "The queue will have moved.").replace("The headache has already gone.", "The headache will have gone.").replace("The toothache has already gone.", "The toothache will have gone.")
        mid = fut if fut.startswith("I ") else fut[0].lower() + fut[1:]
        return pair("К пятнице " + rule_ru[0].lower() + rule_ru[1:], "By Friday " + mid, con_ru, con_en)
    if en in PLACE:
        where = {
            "station": "на вокзал", "garden": "в сад", "sea": "к морю", "university": "в университет",
            "bank": "в банк", "kitchen": "на кухню", "farm": "на ферму", "hospital": "в больницу",
            "gym": "в спортзал", "park": "в парк", "beach": "на пляж", "mountain": "на гору",
            "path": "на тропу", "bridge": "на мост", "entrance": "ко входу", "balcony": "на балкон",
            "room": "в комнату",
        }[en]
        stayed = where.replace("на вокзал", "на вокзале").replace("в сад", "в саду").replace("к морю", "у моря").replace("в университет", "в университете").replace("в банк", "в банке").replace("на кухню", "на кухне").replace("на ферму", "на ферме").replace("в больницу", "в больнице").replace("в спортзал", "в спортзале").replace("в парк", "в парке").replace("на пляж", "на пляже").replace("на гору", "на горе").replace("на тропу", "на тропе").replace("на мост", "на мосту").replace("ко входу", "у входа").replace("на балкон", "на балконе").replace("в комнату", "в комнате")
        if kind == "pp":
            return pair(f"Я уже был {stayed}.", f"I have already been to {chunk}.", f"Вчера я был {stayed}.", f"I was at {chunk} yesterday.")
        if kind == "pastperf":
            return pair(f"Когда мы пришли, я уже был {stayed}.", f"When we arrived, I had already been to {chunk}.", f"Вчера я был {stayed}.", f"I was at {chunk} yesterday.")
        if kind == "futperf":
            return pair(f"К пятнице я уже побываю {stayed}.", f"By Friday I will have been to {chunk}.", f"В пятницу я буду {stayed}.", f"On Friday I will be at {chunk}.")
        if kind == "ppc":
            return pair(f"Я уже час иду {where}.", f"I have been walking to {chunk} for an hour.", f"Сейчас я иду {where}.", f"I am walking to {chunk} now.")
        if kind == "pastppc":
            return pair(f"Когда мы встретились, я уже час шёл {where}.", f"When we met, I had been walking to {chunk} for an hour.", f"Когда мы встретились, я шёл {where}.", f"When we met, I was walking to {chunk}.")
        if kind == "futppc":
            return pair(f"К вечеру я уже час буду идти {where}.", f"By evening I will have been walking to {chunk} for an hour.", f"Вечером я буду идти {where}.", f"In the evening I will be walking to {chunk}.")
        if kind == "ing":
            return pair(f"Идя {where}, я остановился.", f"Walking to {chunk}, I stopped.", f"Я шёл {where} и остановился.", f"I walked to {chunk} and stopped.")
        if kind == "participle":
            return pair(f"Побывав {where}, я ушёл.", f"Having been to {chunk}, I left.", f"Я был {where} и ушёл.", f"I was at {chunk} and left.")
    if kind == "pp":
        return pair(f"Я уже нашёл {acc}.", f"I have already found {chunk}.", f"Я нашёл {acc} вчера.", f"I found {chunk} yesterday.")
    if kind == "pastperf":
        return pair(f"Когда мы пришли, я уже нашёл {acc}.", f"When we arrived, I had already found {chunk}.", f"Я нашёл {acc} вчера.", f"I found {chunk} yesterday.")
    if kind == "futperf":
        return pair(f"К пятнице я уже найду {acc}.", f"By Friday I will have found {chunk}.", f"В пятницу я найду {acc}.", f"On Friday I will find {chunk}.")
    if kind == "ppc":
        return pair(f"Я ищу {acc} уже час.", f"I have been looking for {chunk} for an hour.", f"Сейчас я ищу {acc}.", f"I am looking for {chunk} now.")
    if kind == "pastppc":
        return pair(f"Когда мы пришли, я уже час искал {acc}.", f"When we arrived, I had been looking for {chunk} for an hour.", f"Когда мы пришли, я искал {acc}.", f"When we arrived, I was looking for {chunk}.")
    if kind == "futppc":
        return pair(f"К вечеру я уже час буду искать {acc}.", f"By evening I will have been looking for {chunk} for an hour.", f"Вечером я буду искать {acc}.", f"In the evening I will be looking for {chunk}.")
    if kind == "ing":
        return pair(f"Ища {acc}, я остановился.", f"Looking for {chunk}, I stopped.", f"Я искал {acc} и остановился.", f"I looked for {chunk} and stopped.")
    if en in {"fire", "accident", "wood", "paper"} and kind == "ppart":
        if en == "fire":
            return pair("Пожар уже потушен.", "The fire is already out.", "Вчера был пожар.", "There was a fire yesterday.")
        if en == "accident":
            return pair("Авария уже описана в отчёте.", "The accident is already described in the report.", "Вчера была авария.", "There was an accident yesterday.")
        if en == "wood":
            return pair("Этот стол сделан из дерева.", "This table is made of wood.", "Стол сделали из дерева.", "They made the table of wood.")
        return pair("Это чистая бумага.", "This is clean paper.", "Вчера я купил бумагу.", "Yesterday I bought the paper.")
    if kind == "ppart":
        fresh = "новая" if nom.endswith(("а", "я")) else "новое" if nom.endswith(("о", "е")) else "новые" if nom.endswith(("ы", "и")) or plural else "новый"
        article = "" if en in {"paper", "wood", "meat", "food", "rain", "ice", "hair", "news"} else "a "
        return pair(f"Это {fresh} {nom}.", f"This is {article}new {en}.", f"Вчера я купил {acc}.", f"Yesterday I bought {chunk}.")
    if kind == "participle":
        return pair(f"Найдя {acc}, я ушёл.", f"Having found {chunk}, I left.", f"Я нашёл {acc} и ушёл.", f"I found {chunk} and left.")
    if kind == "passive_cont":
        return pair(f"Сейчас {acc} проверяют.", f"{chunk[0].upper() + chunk[1:]} {be} being checked now.", f"{acc.capitalize()} проверяют каждое утро.", f"{chunk[0].upper() + chunk[1:]} {be} checked every morning.")
    if kind == "passive_perf":
        return pair(f"{acc.capitalize()} уже проверили.", f"{chunk[0].upper() + chunk[1:]} {'have' if plural else 'has'} already been checked.", f"{acc.capitalize()} проверили вчера.", f"{chunk[0].upper() + chunk[1:]} {was} checked yesterday.")
    return pair(f"{acc.capitalize()} проверяют каждое утро.", f"{chunk[0].upper() + chunk[1:]} {be} checked every morning.", f"Я проверяю {acc} каждое утро.", f"I check {chunk} every morning.")


def adj_cover(kind, en):
    ru, ru_was, eng = ADJ[en]
    subj = {
        "delicious": ("блюдо", "The dish", "вкусным"), "terrible": ("поездка", "The trip", "ужасной"),
        "hot": ("чай", "The tea", "горячим"), "great": ("результат", "The result", "отличным"),
        "quiet": ("улица", "The road", "тихой"), "ready": ("отчёт", "The report", "готовым"),
        "surprised": ("гость", "The guest", "удивлённым"), "sunny": ("день", "The day", "солнечным"),
        "warm": ("вечер", "The evening", "тёплым"), "blue": ("шарф", "The scarf", "синим"),
        "married": ("сосед", "The neighbour", "женатым"), "awful": ("день", "The day", "ужасным"),
        "wet": ("дорога", "The road", "мокрой"), "guilty": ("гость", "The guest", "виноватым"),
        "dirty": ("ковёр", "The carpet", "грязным"), "red": ("глаз", "The eye", "красным"),
        "busy": ("клиент", "The client", "занятым"), "tired": ("ребёнок", "The child", "уставшим"),
        "patient": ("гость", "The guest", "терпеливым"), "rude": ("клиент", "The client", "грубым"),
        "cold": ("чай", "The tea", "холодным"), "lovely": ("вечер", "The evening", "чудесным"),
        "expensive": ("гитара", "The guitar", "дорогой"), "boring": ("лекция", "The lecture", "скучной"),
        "fair": ("волосы", "The hair", "светлыми"), "heavy": ("коробка", "The box", "тяжёлой"),
        "unhappy": ("гость", "The guest", "недовольным"), "popular": ("парк", "The park", "популярным"),
        "bored": ("ребёнок", "The child", "скучающим"), "interesting": ("лекция", "The lecture", "интересной"),
        "tiring": ("поездка", "The trip", "утомительной"), "exciting": ("матч", "The match", "захватывающим"),
        "disappointed": ("клиент", "The client", "разочарованным"), "embarrassed": ("гость", "The guest", "смущённым"),
        "confused": ("гость", "The guest", "сбитым с толку"), "annoyed": ("сосед", "The neighbour", "раздражённым"),
        "exhausted": ("ребёнок", "The child", "измученным"), "frightened": ("ребёнок", "The child", "испуганным"),
        "surprising": ("результат", "The result", "удивительным"), "disappointing": ("результат", "The result", "разочаровывающим"),
        "confusing": ("адрес", "The address", "запутанным"), "annoying": ("шум", "The noise", "раздражающим"),
        "worrying": ("новость", "The news", "тревожной"), "safe": ("место", "The place", "надёжным"),
        "dark": ("небо", "The sky", "тёмным"),
    }[en]
    nom, eng_subj, was = subj
    short = ru
    if kind == "pp":
        return pair(f"{nom.capitalize()} уже {short}.", f"{eng_subj} is already {eng}.", f"Вчера {nom} был {was}.", f"{eng_subj} was {eng} yesterday.")
    if kind == "pastperf":
        return pair(f"Когда мы пришли, {nom} уже был {was}.", f"When we arrived, {eng_subj.lower()} had already been {eng}.", f"Вчера {nom} был {was}.", f"{eng_subj} was {eng} yesterday.")
    if kind == "futperf":
        return pair(f"К пятнице {nom} уже будет {was}.", f"By Friday {eng_subj.lower()} will already be {eng}.", f"В пятницу {nom} будет {was}.", f"{eng_subj} will be {eng} on Friday.")
    if kind in {"ppc", "pastppc", "futppc"}:
        return pair(f"Весь день {nom} остаётся {was}.", f"{eng_subj} has been {eng} all day.", f"Сейчас {nom} {short}.", f"{eng_subj} is {eng} now.")
    if kind == "ing":
        return pair(f"Будучи {ru_was}, он остался дома.", f"Being {eng}, he stayed at home.", f"Он был {ru_was} и остался дома.", f"He was {eng} and stayed at home.")
    if kind == "ppart":
        return pair(f"Это {ru} результат.", f"This is a {eng} result.", f"Результат был {ru_was}.", f"The result was {eng}.")
    if kind == "participle":
        return pair(f"Будучи {ru_was}, он ушёл.", f"Being {eng}, he left.", f"Он был {ru_was} и ушёл.", f"He was {eng} and left.")
    return pair(f"Этот результат считают {ru_was}.", f"This result is considered {eng}.", f"Результат {ru}.", f"The result is {eng}.")


def verb_cover(kind, word):
    en = word["en"]
    pres, past, inf, obj_en, obj_ru = VERB[en]
    pp = word["forms"].split(",")[-1].strip()
    past_en = word["forms"].split(",")[0].strip()
    obj = f" {obj_en}" if obj_en else ""
    ru_obj = f" {obj_ru}" if obj_ru else ""
    ing = ing_form(en)
    if kind == "pp":
        return pair(f"Я уже {past}{ru_obj}.", f"I have already {pp}{obj}.", f"Вчера я {past}{ru_obj}.", f"I {past_en}{obj} yesterday.")
    if kind == "pastperf":
        return pair(f"Когда мы пришли, я уже {past}{ru_obj}.", f"When we arrived, I had already {pp}{obj}.", f"Вчера я {past}{ru_obj}.", f"I {past_en}{obj} yesterday.")
    if kind == "futperf":
        fut = FUT.get(en, past)
        return pair(f"К пятнице я уже {fut}{ru_obj}.", f"By Friday I will have {pp}{obj}.", f"В пятницу я {fut}{ru_obj}.", f"On Friday I will {en}{obj}.")
    if kind in {"ppc", "pastppc", "futppc"}:
        if en in STATE:
            if kind == "ppc":
                return pair(f"Я уже час жду и всё ещё {pres}{ru_obj}.", f"I have been waiting for an hour, and I still {en}{obj}.", f"Сейчас я {pres}{ru_obj}.", f"I {en}{obj} now.")
            if kind == "pastppc":
                return pair(f"Когда мы пришли, я уже час ждал и всё ещё {past}{ru_obj}.", f"When we arrived, I had been waiting for an hour, and I still {past_en}{obj}.", f"Вчера я {past}{ru_obj}.", f"I {past_en}{obj} yesterday.")
            return pair(f"К вечеру я уже час буду ждать и всё ещё буду {IMPF.get(en, inf)}{ru_obj}.", f"By evening I will have been waiting for an hour, and I will still {en}{obj}.", f"Вечером я буду {IMPF.get(en, inf)}{ru_obj}.", f"In the evening I will {en}{obj}.")
        if kind == "ppc":
            return pair(f"Я {pres}{ru_obj} уже час.", f"I have been {ing}{obj} for an hour.", f"Сейчас я {pres}{ru_obj}.", f"I am {ing}{obj} now.")
        if kind == "pastppc":
            return pair(f"Когда мы пришли, я уже час {past}{ru_obj}.", f"When we arrived, I had been {ing}{obj} for an hour.", f"Когда мы пришли, я {past}{ru_obj}.", f"When we arrived, I was {ing}{obj}.")
        imp = IMPF.get(en, inf)
        return pair(f"К вечеру я уже час буду {imp}{ru_obj}.", f"By evening I will have been {ing}{obj} for an hour.", f"Вечером я буду {imp}{ru_obj}.", f"In the evening I will be {ing}{obj}.")
    if kind == "ing":
        return pair(f"{ing_ru(en)}{ru_obj}, я остановился.", f"{ing.capitalize()}{obj}, I stopped.", f"Я {past}{ru_obj} и остановился.", f"I {past_en}{obj} and stopped.")
    if kind == "participle":
        return pair(f"Закончив, я {past}{ru_obj} и ушёл.", f"Having {pp}{obj}, I left.", f"Я {past}{ru_obj} и ушёл.", f"I {past_en}{obj} and left.")
    if kind == "ppart":
        thing = obj_en or "the work"
        label = word["ru"].split(",")[0].split(";")[0].strip()
        return pair(f"Это уже готовый результат, действие: {label}.", f"This is the {pp} result.", f"Вчера я {past}{ru_obj}.", f"Yesterday I {past_en}{obj}.")
    if kind == "passive_cont":
        target = obj_en or "the work"
        ru_target = obj_ru or "работу"
        doing = RU_PASS.get(en, "делают")
        be = "are" if obj_en in {"the dishes", "the glasses"} else "is"
        return pair(f"Сейчас {ru_target} {doing}.", f"{target[0].upper() + target[1:]} {be} being {pp} now.", f"{ru_target.capitalize()} {doing} каждое утро.", f"{target[0].upper() + target[1:]} {be} {pp} every morning.")
    if kind == "passive_perf":
        target = obj_en or "the work"
        ru_target = obj_ru or "работу"
        done = RU_DONE.get(en, "сделали")
        have = "have" if obj_en in {"the dishes", "the glasses"} else "has"
        was = "were" if obj_en in {"the dishes", "the glasses"} else "was"
        return pair(f"{ru_target.capitalize()} уже {done}.", f"{target[0].upper() + target[1:]} {have} already been {pp}.", f"{ru_target.capitalize()} {done} вчера.", f"{target[0].upper() + target[1:]} {was} {pp} yesterday.")
    target = obj_en or "the work"
    ru_target = obj_ru or "работу"
    doing = RU_PASS.get(en, "делают")
    be = "are" if obj_en in {"the dishes", "the glasses"} else "is"
    return pair(f"{ru_target.capitalize()} {doing} каждое утро.", f"{target[0].upper() + target[1:]} {be} {pp} every morning.", f"Я {pres}{ru_obj} каждое утро.", f"I {en}{obj} every morning.")


def ing_ru(en):
    return {
        "arrive": "Прибывая", "bark": "Лая", "lie": "Лёжа", "begin": "Начиная", "lead": "Ведя",
        "investigate": "Расследуя", "overlook": "Выходя", "decide": "Решая", "forget": "Забывая",
        "visit": "Навещая", "pay": "Оплачивая", "leave": "Уходя", "find": "Находя", "study": "Учась",
        "move": "Переезжая", "spill": "Проливая", "burn": "Сжигая", "wash": "Моя", "paint": "Крася",
        "repair": "Чиня", "walk": "Гуляя", "sit": "Сидя", "drive": "Едучи", "write": "Пиша",
        "buy": "Покупая", "cut": "Режа", "meet": "Встречая", "invite": "Приглашая", "shine": "Светя",
        "happen": "Случаясь", "cost": "Стоя", "pass": "Сдавая", "drop": "Роняя", "dance": "Танцуя",
    }.get(en, "Делая это")


def noun_or_word_pair(kind, en, nom, acc):
    if en in NOUN:
        return noun_cover(kind, en)
    return pair(f"Я уже использовал слово {en}.", f"I have already used the word {en}.", f"Вчера я использовал слово {en}.", f"I used the word {en} yesterday.")


def cover_word(kind, word):
    en = word["en"]
    phrase = phrase_cover(kind, en)
    if phrase:
        return phrase
    special = special_cover(kind, en)
    if special:
        return special
    if word.get("forms") and en in VERB:
        return verb_cover(kind, word)
    if en == "frame" and not word.get("forms"):
        return noun_cover(kind, "frame")
    if en == "search" and not word.get("forms"):
        return noun_cover(kind, "search")
    if en in ADJ:
        return adj_cover(kind, en)
    if en in NOUN:
        return noun_cover(kind, en)
    raise SystemExit(f"no coverage for {en} in {kind}")
