"""
FSM состояния для игры
"""
from aiogram.fsm.state import State, StatesGroup


class GameStates(StatesGroup):
    """Состояния игрока в игре"""
    # Начальные состояния
    menu = State()
    
    # Локации леса
    forest_path = State()
    dark_grove = State()
    river_crossing = State()
    old_cabin = State()
    mysterious_clearing = State()
    mountain_trail = State()
    hidden_glade = State()
    ancient_oak = State()
    moonlit_lake = State()
    secret_cave = State()
    hot_springs = State()
    
    # Встречи с персонажами
    meeting_polina = State()
    meeting_pasha = State()
    meeting_kolya = State()
    meeting_artem_turtle = State()
    meeting_artem_koch = State()
    meeting_lev = State()
    meeting_grandpa = State()
    
    # Специальные сцены
    campfire_scene = State()
    shelter_scene = State()
    romantic_scene = State()
    lake_scene = State()
    intimate_scene = State()
    morning_after = State()
    
    # Концовки
    final_scene = State()
    ending_alone = State()
    ending_with_polina = State()
    ending_with_pasha = State()
    ending_with_kolya = State()
    ending_with_artem = State()
    ending_with_koch = State()
    ending_polyamory = State()
