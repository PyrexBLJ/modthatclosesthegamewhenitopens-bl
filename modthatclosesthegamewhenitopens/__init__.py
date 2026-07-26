import unrealsdk
from mods_base import build_mod, ENGINE, get_pc, Game, Library

def Enable() -> None:
    if Game.get_current() == Game.BL4:
        KSL = unrealsdk.find_class("KismetSystemLibrary").ClassDefaultObject
        KSL.QuitGame(ENGINE, get_pc(), 0, True)
    elif Game.get_current() in (Game.BL3, Game.WL):
        KSL = unrealsdk.find_class("KismetSystemLibrary").ClassDefaultObject
        KSL.QuitGame(ENGINE, get_pc(), 0)
    elif Game.get_current() in (Game.BL2, Game.TPS, Game.AoDK, Game.BL1, Game.BL1E):
        get_pc().ConsoleCommand("quit")

build_mod(cls=Library, on_enable=Enable)
