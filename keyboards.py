"""
Клавиатуры для игры
"""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def get_start_keyboard() -> InlineKeyboardMarkup:
    """Стартовое меню"""
    keyboard = [
        [InlineKeyboardButton(text="🎮 Начать игру", callback_data="start_game")],
        [InlineKeyboardButton(text="📖 О игре", callback_data="about")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_forest_path_keyboard() -> InlineKeyboardMarkup:
    """Выбор на лесной тропе"""
    keyboard = [
        [InlineKeyboardButton(text="🌲 Идти вглубь леса", callback_data="go_dark_grove")],
        [InlineKeyboardButton(text="🌊 Направиться к реке", callback_data="go_river")],
        [InlineKeyboardButton(text="🏚️ Осмотреть старую хижину", callback_data="go_cabin")],
        [InlineKeyboardButton(text="🌳 Пройти к древнему дубу", callback_data="go_ancient_oak")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_dark_grove_keyboard() -> InlineKeyboardMarkup:
    """Выбор в тёмной роще"""
    keyboard = [
        [InlineKeyboardButton(text="🦊 Подойти к девушке", callback_data="meet_polina")],
        [InlineKeyboardButton(text="🚶 Обойти стороной", callback_data="go_clearing")],
        [InlineKeyboardButton(text="↩️ Вернуться назад", callback_data="go_forest_path")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_polina_dialogue_keyboard() -> InlineKeyboardMarkup:
    """Диалог с Полиной"""
    keyboard = [
        [InlineKeyboardButton(text="💬 Спросить про дорогу", callback_data="polina_ask_road")],
        [InlineKeyboardButton(text="😊 Пофлиртовать", callback_data="polina_flirt")],
        [InlineKeyboardButton(text="🎁 Предложить обмен", callback_data="polina_trade")],
        [InlineKeyboardButton(text="👋 Попрощаться", callback_data="polina_leave")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_river_keyboard() -> InlineKeyboardMarkup:
    """Выбор у реки"""
    keyboard = [
        [InlineKeyboardButton(text="🌉 Перейти по бревну", callback_data="cross_log")],
        [InlineKeyboardButton(text="🏊 Попробовать переплыть", callback_data="swim_river")],
        [InlineKeyboardButton(text="👤 Окликнуть парня у костра", callback_data="meet_pasha")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_pasha_dialogue_keyboard() -> InlineKeyboardMarkup:
    """Диалог с Пашей"""
    keyboard = [
        [InlineKeyboardButton(text="💭 Рассказать свою историю", callback_data="pasha_story")],
        [InlineKeyboardButton(text="🔥 Предложить развести костёр", callback_data="pasha_campfire")],
        [InlineKeyboardButton(text="😊 Пофлиртовать", callback_data="pasha_flirt")],
        [InlineKeyboardButton(text="🗺️ Спросить про дорогу", callback_data="pasha_road")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_campfire_keyboard() -> InlineKeyboardMarkup:
    """Сцена у костра"""
    keyboard = [
        [InlineKeyboardButton(text="🌙 Остаться на ночь", callback_data="stay_night")],
        [InlineKeyboardButton(text="💫 Поговорить о мечтах", callback_data="talk_dreams")],
        [InlineKeyboardButton(text="💕 Подойти ближе", callback_data="get_closer")],
        [InlineKeyboardButton(text="🚶 Продолжить путь", callback_data="leave_campfire")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_cabin_keyboard() -> InlineKeyboardMarkup:
    """Выбор у хижины"""
    keyboard = [
        [InlineKeyboardButton(text="🚪 Постучать в дверь", callback_data="knock_door")],
        [InlineKeyboardButton(text="👀 Заглянуть в окно", callback_data="peek_window")],
        [InlineKeyboardButton(text="↩️ Уйти отсюда", callback_data="leave_cabin")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_hunter_dialogue_keyboard() -> InlineKeyboardMarkup:
    """Диалог с охотником"""
    keyboard = [
        [InlineKeyboardButton(text="🤝 Попросить помощи", callback_data="hunter_help")],
        [InlineKeyboardButton(text="☕ Принять приглашение", callback_data="hunter_invite")],
        [InlineKeyboardButton(text="🎯 Спросить про лес", callback_data="hunter_forest")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_shelter_keyboard() -> InlineKeyboardMarkup:
    """Сцена в укрытии"""
    keyboard = [
        [InlineKeyboardButton(text="💬 Поговорить по душам", callback_data="heart_talk")],
        [InlineKeyboardButton(text="🎶 Послушать истории", callback_data="listen_stories")],
        [InlineKeyboardButton(text="😴 Отдохнуть", callback_data="rest_shelter")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_clearing_keyboard() -> InlineKeyboardMarkup:
    """Выбор на поляне"""
    keyboard = [
        [InlineKeyboardButton(text="⛰️ Подняться в горы", callback_data="go_mountain")],
        [InlineKeyboardButton(text="♨️ Пойти к горячим источникам", callback_data="go_hot_springs")],
        [InlineKeyboardButton(text="🕳️ Найти секретную пещеру", callback_data="go_secret_cave")],
        [InlineKeyboardButton(text="🌲 Вернуться в лес", callback_data="go_forest_path")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_mountain_keyboard() -> InlineKeyboardMarkup:
    """Выбор в горах"""
    keyboard = [
        [InlineKeyboardButton(text="🏡 Идти к огням", callback_data="go_to_lights")],
        [InlineKeyboardButton(text="🧙 Подойти к отшельнику", callback_data="meet_hermit")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_hermit_dialogue_keyboard() -> InlineKeyboardMarkup:
    """Диалог с отшельником"""
    keyboard = [
        [InlineKeyboardButton(text="🔮 Спросить совета", callback_data="hermit_advice")],
        [InlineKeyboardButton(text="🏠 Спросить про Ферму 205", callback_data="hermit_farm")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_final_keyboard() -> InlineKeyboardMarkup:
    """Финальный выбор"""
    keyboard = [
        [InlineKeyboardButton(text="🏡 Вернуться домой", callback_data="go_home")],
        [InlineKeyboardButton(text="🔄 Начать заново", callback_data="restart_game")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)



def get_kolya_dialogue_keyboard() -> InlineKeyboardMarkup:
    """Диалог с Колей"""
    keyboard = [
        [InlineKeyboardButton(text="🤝 Попросить помощи", callback_data="kolya_help")],
        [InlineKeyboardButton(text="☕ Принять приглашение", callback_data="kolya_invite")],
        [InlineKeyboardButton(text="💭 Поговорить о жизни", callback_data="kolya_life")],
        [InlineKeyboardButton(text="😊 Пофлиртовать", callback_data="kolya_flirt")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_ancient_oak_keyboard() -> InlineKeyboardMarkup:
    """Выбор у древнего дуба"""
    keyboard = [
        [InlineKeyboardButton(text="🐢 Подойти к парню с черепахой", callback_data="meet_artem_turtle")],
        [InlineKeyboardButton(text="🌿 Осмотреть поляну", callback_data="explore_oak")],
        [InlineKeyboardButton(text="↩️ Вернуться", callback_data="go_forest_path")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_artem_turtle_keyboard() -> InlineKeyboardMarkup:
    """Диалог с Артёмом и черепахой"""
    keyboard = [
        [InlineKeyboardButton(text="🐢 Спросить про черепаху", callback_data="ask_turtle")],
        [InlineKeyboardButton(text="💭 Поговорить о смысле жизни", callback_data="talk_philosophy")],
        [InlineKeyboardButton(text="😊 Пофлиртовать", callback_data="artem_flirt")],
        [InlineKeyboardButton(text="🗺️ Спросить про дорогу", callback_data="artem_road")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_moonlit_lake_keyboard() -> InlineKeyboardMarkup:
    """Выбор у лунного озера"""
    keyboard = [
        [InlineKeyboardButton(text="🌙 Подойти к воде", callback_data="approach_water")],
        [InlineKeyboardButton(text="👤 Окликнуть силуэт", callback_data="meet_artem_koch")],
        [InlineKeyboardButton(text="↩️ Вернуться", callback_data="go_clearing")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_artem_koch_keyboard() -> InlineKeyboardMarkup:
    """Диалог с Артемием Кохом"""
    keyboard = [
        [InlineKeyboardButton(text="🌿 Спросить про травы", callback_data="koch_herbs")],
        [InlineKeyboardButton(text="💫 Спросить про магию", callback_data="koch_magic")],
        [InlineKeyboardButton(text="😊 Пофлиртовать", callback_data="koch_flirt")],
        [InlineKeyboardButton(text="🗺️ Спросить про дорогу", callback_data="koch_road")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_lev_dialogue_keyboard() -> InlineKeyboardMarkup:
    """Диалог со Львом Астралопитеком"""
    keyboard = [
        [InlineKeyboardButton(text="🔮 Спросить совета", callback_data="lev_advice")],
        [InlineKeyboardButton(text="⭐ Поговорить о звёздах", callback_data="lev_stars")],
        [InlineKeyboardButton(text="💭 Спросить о судьбе", callback_data="lev_destiny")],
        [InlineKeyboardButton(text="🏠 Спросить про Ферму 205", callback_data="lev_farm")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_grandpa_keyboard() -> InlineKeyboardMarkup:
    """Диалог с дедом на велосипеде"""
    keyboard = [
        [InlineKeyboardButton(text="😄 Послушать истории", callback_data="grandpa_stories")],
        [InlineKeyboardButton(text="🚲 Спросить про велосипед", callback_data="grandpa_bike")],
        [InlineKeyboardButton(text="🗺️ Спросить про дорогу", callback_data="grandpa_road")],
        [InlineKeyboardButton(text="🎁 Попросить совет", callback_data="grandpa_advice")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_romantic_keyboard() -> InlineKeyboardMarkup:
    """Романтическая сцена"""
    keyboard = [
        [InlineKeyboardButton(text="💋 Поцеловать", callback_data="kiss_scene")],
        [InlineKeyboardButton(text="🤗 Обнять крепче", callback_data="hug_tighter")],
        [InlineKeyboardButton(text="💬 Признаться в чувствах", callback_data="confess_feelings")],
        [InlineKeyboardButton(text="⏰ Продолжить путь", callback_data="continue_journey")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)



def get_hot_springs_keyboard() -> InlineKeyboardMarkup:
    """Выбор у горячих источников"""
    keyboard = [
        [InlineKeyboardButton(text="🌊 Искупаться", callback_data="swim_springs")],
        [InlineKeyboardButton(text="👀 Осмотреться", callback_data="look_around_springs")],
        [InlineKeyboardButton(text="↩️ Вернуться", callback_data="go_clearing")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_secret_cave_keyboard() -> InlineKeyboardMarkup:
    """Выбор в секретной пещере"""
    keyboard = [
        [InlineKeyboardButton(text="🔦 Исследовать глубже", callback_data="explore_cave")],
        [InlineKeyboardButton(text="💎 Осмотреть кристаллы", callback_data="examine_crystals")],
        [InlineKeyboardButton(text="↩️ Выйти", callback_data="go_clearing")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_intimate_keyboard() -> InlineKeyboardMarkup:
    """Интимная сцена"""
    keyboard = [
        [InlineKeyboardButton(text="💋 Продолжить", callback_data="continue_intimate")],
        [InlineKeyboardButton(text="🔥 Ещё страстнее", callback_data="more_passion")],
        [InlineKeyboardButton(text="💤 Заснуть в объятиях", callback_data="sleep_together")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_morning_keyboard() -> InlineKeyboardMarkup:
    """Утро после"""
    keyboard = [
        [InlineKeyboardButton(text="💕 Остаться ещё", callback_data="stay_longer")],
        [InlineKeyboardButton(text="🏠 Пригласить с собой", callback_data="invite_home")],
        [InlineKeyboardButton(text="👋 Попрощаться", callback_data="say_goodbye")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_ending_choice_keyboard() -> InlineKeyboardMarkup:
    """Выбор концовки"""
    keyboard = [
        [InlineKeyboardButton(text="🏡 Вернуться домой один", callback_data="ending_alone")],
        [InlineKeyboardButton(text="💕 Вернуться к любимому", callback_data="choose_lover")],
        [InlineKeyboardButton(text="🌲 Остаться в лесу", callback_data="stay_forest")],
        [InlineKeyboardButton(text="🔄 Начать заново", callback_data="restart_game")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_lover_choice_keyboard() -> InlineKeyboardMarkup:
    """Выбор возлюбленного"""
    keyboard = [
        [InlineKeyboardButton(text="💕 Полина", callback_data="ending_polina")],
        [InlineKeyboardButton(text="💕 Паша", callback_data="ending_pasha")],
        [InlineKeyboardButton(text="💕 Коля", callback_data="ending_kolya")],
        [InlineKeyboardButton(text="💕 Артём", callback_data="ending_artem")],
        [InlineKeyboardButton(text="💕 Артемий", callback_data="ending_koch")],
        [InlineKeyboardButton(text="😏 Всех сразу", callback_data="ending_polyamory")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_extended_clearing_keyboard() -> InlineKeyboardMarkup:
    """Расширенная поляна с новыми локациями"""
    keyboard = [
        [InlineKeyboardButton(text="⛰️ Подняться в горы", callback_data="go_mountain")],
        [InlineKeyboardButton(text="♨️ Пойти к горячим источникам", callback_data="go_hot_springs")],
        [InlineKeyboardButton(text="🕳️ Найти секретную пещеру", callback_data="go_secret_cave")],
        [InlineKeyboardButton(text="🌲 Вернуться в лес", callback_data="go_forest_path")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
