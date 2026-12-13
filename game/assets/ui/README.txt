BOXY THE GAME - UI kit (Godot 4)
classic/ = normální verze, exe/ = EXE verze. Vše je pixel art 2x zvětšený.
Import v Godotu: Texture filter = Nearest (Project Settings > Rendering > Textures).

buttons/          prázdná tlačítka (normal/hover/pressed/disabled) -> TextureButton
buttons/labeled/  tlačítka s nápisem (PLAY, CONTINUE, OPTIONS, EXIT, RESUME, ...)
panels/panel_9slice.png -> NinePatchRect, okraje (patch margin) 12 px na všech stranách
pause/            pauza: titulek, dim_overlay (roztáhnout přes obrazovku), náhled
main_menu/        titulek, panel s tlačítky, náhled
character_select/ karty postav (selected/idle), zamčená karta, titulek, náhled
                  classic: Boxy, Al, Bob   |   exe: Al, Robo-Boxy, Dr. Maniac (normální podoba)
                  card_*_taken_exe.png = po dohrání se postava stane .exe a karta se zamkne
icons/            pause, play, home, restart, back, sound_on/off, settings,
                  šipky, srdce, kroužek, zámek, kurzor, fajfka
*_preview.png     jen ukázka, jak to poskládat
