label speedfight11_stats:
    default akane_shp = 30
    default akane_shp_now = akane_shp
    default akane_karty = 0
    default akane_mana = 0
    default akane_zrodelko = 1
    default akane_tarcza = 0

    default akane_skala = 0
    default akane_steeeeal = 0
    default akane_drill = 0
    default akane_rece = 0
    default akane_stopy = 0
    default akane_kolano = 0
    default akane_brzuch = 0
    default akane_potylice = 0
    

label speedfight11:
    label wybor_speedfight11:
        play music "audio/music/fight.mp3"
        scene bg korytarz
        show akane fight zorder 10 at wrog3
        show screen akane_speedstats
        show screen luszcz3_speedstats

        $ luszcz_hp_now = luszcz_hp
        $ luszcz_mana = 0
        $ luszcz_zrodelko = 1
        $ luszcz_tarcza = 0
        $ luszcz_karty = 0

        $ luszcz_skala = 0
        $ luszcz_steeeeal = 0
        $ luszcz_drill = 0
        $ luszcz_rece = 0
        $ luszcz_stopy = 0
        $ luszcz_kolano = 0
        $ luszcz_brzuch = 0
        $ luszcz_potylice = 0

        $ akane_shp_now = akane_shp
        $ akane_mana = 0
        $ akane_zrodelko = 1
        $ akane_karty = 0
        $ akane_tarcza = 0

        $ akane_skala = 0
        $ akane_steeeeal = 0
        $ akane_drill = 0
        $ akane_rece = 0
        $ akane_stopy = 0
        $ akane_kolano = 0
        $ akane_brzuch = 0
        $ akane_potylice = 0

        if przebranie == 1:
            show luszcz fight1 zorder 10 at sojusznik3
        else:
            if przebranie == 2:
                show luszcz fight2 zorder 10 at sojusznik3
            else:
                show luszcz fight3 zorder 10 at sojusznik3

        burmistrz "Zaczynajmny!"

        label los_luszcz_speedfight11:
            if luszcz_karty == 4:
                jump los_akane_speedfight11
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and luszcz_skala == 0:
                    $ luszcz_skala = 1
                    $ luszcz_karty += 1
                    jump los_luszcz_speedfight11
                else:
                    if kostka == 2 and luszcz_steeeeal == 0:
                        $ luszcz_steeeeal = 1
                        $ luszcz_karty += 1
                        jump los_luszcz_speedfight11
                    else:
                        if kostka == 3 and luszcz_drill == 0:
                            $ luszcz_drill = 1
                            $ luszcz_karty += 1
                            jump los_luszcz_speedfight11
                        else:
                            if kostka == 4 and luszcz_rece == 0:
                                $ luszcz_rece = 1
                                $ luszcz_karty += 1
                                jump los_luszcz_speedfight11
                            else:
                                if kostka == 5 and luszcz_stopy == 0:
                                    $ luszcz_stopy = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz_speedfight11
                                else:
                                    if kostka == 6 and luszcz_kolano == 0:
                                        $ luszcz_kolano = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz_speedfight11
                                    else:
                                        if kostka == 7 and luszcz_brzuch == 0:
                                            $ luszcz_brzuch = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz_speedfight11
                                        else:
                                            if kostka == 8 and luszcz_potylice == 0:
                                                $ luszcz_potylice = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz_speedfight11
                                            else:
                                                jump los_luszcz_speedfight11

        label los_akane_speedfight11:
            if akane_karty == 4:
                jump start_speedfight11
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and akane_skala == 0:
                    $ akane_skala = 1
                    $ akane_karty += 1
                    jump los_akane_speedfight11
                else:
                    if kostka == 2 and akane_steeeeal == 0:
                        $ akane_steeeeal = 1
                        $ akane_karty += 1
                        jump los_akane_speedfight11
                    else:
                        if kostka == 3 and akane_drill == 0:
                            $ akane_drill = 1
                            $ akane_karty += 1
                            jump los_akane_speedfight11
                        else:
                            if kostka == 4 and akane_rece == 0:
                                $ akane_rece = 1
                                $ akane_karty += 1
                                jump los_akane_speedfight11
                            else:
                                if kostka == 5 and akane_stopy == 0:
                                    $ akane_stopy = 1
                                    $ akane_karty += 1
                                    jump los_akane_speedfight11
                                else:
                                    if kostka == 6 and akane_kolano == 0:
                                        $ akane_kolano = 1
                                        $ akane_karty += 1
                                        jump los_akane_speedfight11
                                    else:
                                        if kostka == 7 and akane_brzuch == 0:
                                            $ akane_brzuch = 1
                                            $ akane_karty += 1
                                            jump los_akane_speedfight11
                                        else:
                                            if kostka == 8 and akane_potylice == 0:
                                                $ akane_potylice = 1
                                                $ akane_karty += 1
                                                jump los_akane_speedfight11
                                            else:
                                                jump los_akane_speedfight11


        
    label start_speedfight11:
        show screen luszcz_karty_screen

        if luszcz_hp_now <= 0:
            hide screen akane_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight11
        
        if akane_shp_now <= 0:
            hide screen akane_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight11
        
        if luszcz_mana + luszcz_zrodelko > 10:
            $ luszcz_mana = 10
        else:
            $ luszcz_mana += luszcz_zrodelko

        if akane_mana + akane_zrodelko > 10:
            $ akane_mana = 10
        else:
            $ akane_mana += akane_zrodelko

        if luszcz_tarcza > 0:
            $ luszcz_tarcza -= 1

        label ruch1_speedfight11:
            menu:
                "{b}Twardy jak Skała (4){/b}" if luszcz_skala == 1:
                    if luszcz_mana < 4:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz1_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz1_speedfight11
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz1_speedfight11
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz1_speedfight11
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz1_speedfight11
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz1_speedfight11
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz1_speedfight11
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz1_speedfight11
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz1_speedfight11
                                                            else:
                                                                jump los_luszcz1_speedfight11
                        
                        $ luszcz_tarcza = 3
                        $ luszcz_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show l_skala
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Twardy jak Skała”{/i}"
                        hide l_skala
                        jump end_speedfight11

                "{b}Ręce, które leczą (8){/b}" if luszcz_rece == 1:
                    if luszcz_mana < 8:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz2_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz2_speedfight11
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz2_speedfight11
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz2_speedfight11
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz2_speedfight11
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz2_speedfight11
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz2_speedfight11
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz2_speedfight11
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz2_speedfight11
                                                            else:
                                                                jump los_luszcz2_speedfight11

                        if luszcz_hp_now + 4 > luszcz_hp:
                            $ luszcz_hp_now = luszcz_hp
                        else:
                            $ luszcz_hp_now += 4
                        $ luszcz_mana -= 8
                        play sound "audio/sfx/heal.mp3"
                        show l_rece
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Ręce, które leczą”{/i}"
                        hide l_rece
                        jump end_speedfight11

                "{b}Steeeeal (3){/b}" if luszcz_steeeeal == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz3_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz3_speedfight11
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz3_speedfight11
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz3_speedfight11
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz3_speedfight11
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz3_speedfight11
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz3_speedfight11
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz3_speedfight11
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz3_speedfight11
                                                            else:
                                                                jump los_luszcz3_speedfight11

                        if luszcz_mana + akane_mana // 2 <= 10:
                            $ luszcz_mana = luszcz_mana + akane_mana // 2
                        else:
                            $ luszcz_mana = 10
                        
                        $ akane_mana = akane_mana // 2
                        $ luszcz_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show l_steeeeal
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Steeeeal”{/i}"
                        hide l_steeeeal
                        jump end_speedfight11

                "{b}Drill, baby, drill (10){/b}" if luszcz_drill == 1:
                    if luszcz_mana < 10:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz4_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_drill = 2
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz4_speedfight11
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz4_speedfight11
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz4_speedfight11
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz4_speedfight11
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz4_speedfight11
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz4_speedfight11
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz4_speedfight11
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz4_speedfight11
                                                            else:
                                                                jump los_luszcz4_speedfight11

                        $ luszcz_zrodelko += 1
                        $ luszcz_mana -= 10
                        play sound "audio/sfx/drill.mp3"
                        show l_drill
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Drill, baby, drill”{/i}"
                        hide l_drill
                        jump end_speedfight11

                "{b}Atak wymierzony w stopy (1){/b}" if luszcz_stopy == 1:
                    if luszcz_mana < 1:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz5_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz5_speedfight11
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz5_speedfight11
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz5_speedfight11
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz5_speedfight11
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz5_speedfight11
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz5_speedfight11
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz5_speedfight11
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz5_speedfight11
                                                            else:
                                                                jump los_luszcz5_speedfight11

                        if akane_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_stopy
                            $ luszcz_mana -= 1
                            "{i}*Łuszcz próbował wykonać atak wymierzony w stopy*{/i}"
                            hide l_stopy
                            jump end_speedfight11

                        if akane_kolano == 1 and akane_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ luszcz_hp_now -= 4

                                $ akane_karty -= 1
                                label los_akane10_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane10_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane10_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane10_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane10_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane10_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane10_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane10_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane10_speedfight11
                                                                    else:
                                                                        jump los_akane10_speedfight11

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ akane_mana -= 3
                                "{i}*Akane kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_stopy
                                hide p_kolano
                                jump end_speedfight11

                        if akane_stopy == 1 and akane_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ akane_karty -= 1
                                label los_akane11_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane11_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane11_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane11_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane11_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane11_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane11_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane11_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane11_speedfight11
                                                                    else:
                                                                        jump los_akane11_speedfight11

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ akane_mana -= 1
                                "{i}*Akane kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_stopy
                                hide p_stopy
                                jump end_speedfight11
                        
                        if akane_brzuch == 1 and akane_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ akane_shp_now -= 1
                                $ akane_karty -= 1
                                label los_akane12_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane12_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane12_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane12_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane12_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane12_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane12_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane12_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane12_speedfight11
                                                                    else:
                                                                        jump los_akane12_speedfight11

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ akane_mana -= 5
                                "{i}*Akane kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_stopy
                                hide p_brzuch
                                jump end_speedfight11
                        
                        if akane_potylice == 1 and akane_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ akane_shp_now -= 11
                                $ akane_karty -= 1
                                label los_akane13_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane13_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane13_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane13_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane13_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane13_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane13_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane13_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane13_speedfight11
                                                                    else:
                                                                        jump los_akane13_speedfight11

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ akane_mana -= 7
                                "{i}*Akane kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_stopy
                                hide p_potylice
                                jump end_speedfight11
                        
                        play sound "audio/sfx/stopy.mp3"
                        hide screen luszcz_karty_screen
                        show l_stopy
                        $ luszcz_mana -= 1
                        $ akane_shp_now -= 1
                        "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"
                        hide l_stopy
                        jump end_speedfight11

                "{b}Atak wymierzony w kolano (3){/b}" if luszcz_kolano == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz6_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz6_speedfight11
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz6_speedfight11
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz6_speedfight11
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz6_speedfight11
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz6_speedfight11
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz6_speedfight11
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz6_speedfight11
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz6_speedfight11
                                                            else:
                                                                jump los_luszcz6_speedfight11

                        if akane_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_kolano
                            $ luszcz_mana -= 3
                            "{i}*Łuszcz próbował wykonać atak wymierzony w kolano*{/i}"
                            hide l_kolano
                            jump end_speedfight11

                        if akane_brzuch == 1 and akane_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ luszcz_hp_now -= 7
                                $ akane_karty -= 1
                                label los_akane14_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane14_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane14_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane14_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane14_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane14_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane14_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane14_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane14_speedfight11
                                                                    else:
                                                                        jump los_akane14_speedfight11

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ akane_mana -= 5
                                "{i}*Akane kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_kolano
                                hide p_brzuch
                                jump end_speedfight11
                        
                        if akane_kolano == 1 and akane_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ akane_karty -= 1
                                label los_akane15_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane15_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane15_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane15_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane15_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane15_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane15_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane15_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane15_speedfight11
                                                                    else:
                                                                        jump los_akane15_speedfight11

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ akane_mana -= 3
                                "{i}*Akane kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_kolano
                                hide p_kolano
                                jump end_speedfight11
                        
                        if akane_potylice == 1 and akane_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ akane_shp_now -= 4
                                $ akane_karty -= 1
                                label los_akane16_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane16_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane16_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane16_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane16_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane16_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane16_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane16_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane16_speedfight11
                                                                    else:
                                                                        jump los_akane16_speedfight11

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ akane_mana -= 7
                                "{i}*Akane kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_kolano
                                hide p_potylice
                                jump end_speedfight11
                        
                        if akane_stopy == 1 and akane_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ akane_shp_now -= 5
                                $ akane_karty -= 1
                                label los_akane17_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane17_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane17_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane17_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane17_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane17_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane17_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane17_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane17_speedfight11
                                                                    else:
                                                                        jump los_akane17_speedfight11

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ akane_mana -= 1
                                "{i}*Akane kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_kolano
                                hide p_stopy
                                jump end_speedfight11
                        
                        play sound "audio/sfx/kolano.mp3"
                        hide screen luszcz_karty_screen
                        show l_kolano
                        $ luszcz_mana -= 3
                        $ akane_shp_now -= 4
                        "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"
                        hide l_kolano
                        jump end_speedfight11

                "{b}Atak wymierzony w brzuch (5){/b}" if luszcz_brzuch == 1:
                    if luszcz_mana < 5:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz7_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz7_speedfight11
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz7_speedfight11
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz7_speedfight11
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz7_speedfight11
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz7_speedfight11
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz7_speedfight11
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz7_speedfight11
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz7_speedfight11
                                                            else:
                                                                jump los_luszcz7_speedfight11

                        if akane_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_brzuch
                            $ luszcz_mana -= 5
                            "{i}*Łuszcz próbował wykonać atak wymierzony w brzuch*{/i}"
                            hide l_brzuch
                            jump end_speedfight11

                        if akane_potylice == 1 and akane_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ luszcz_hp_now -= 10
                                $ akane_karty -= 1
                                label los_akane18_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane18_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane18_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane18_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane18_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane18_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane18_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane18_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane18_speedfight11
                                                                    else:
                                                                        jump los_akane18_speedfight11

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ akane_mana -= 7
                                "{i}*Akane kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_brzuch
                                hide p_potylice
                                jump end_speedfight11

                        if akane_brzuch == 1 and akane_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ akane_karty -= 1
                                label los_akane19_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane19_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane19_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane19_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane19_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane19_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane19_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane19_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane19_speedfight11
                                                                    else:
                                                                        jump los_akane19_speedfight11

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ akane_mana -= 5
                                "{i}*Akane kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_brzuch
                                hide p_brzuch
                                jump end_speedfight11
                        
                        if akane_stopy == 1 and akane_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ akane_shp_now -= 7
                                $ akane_karty -= 1
                                label los_akane20_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane20_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane20_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane20_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane20_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane20_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane20_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane20_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane20_speedfight11
                                                                    else:
                                                                        jump los_akane20_speedfight11

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ akane_mana -= 1
                                "{i}*Akane kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_brzuch
                                hide p_stopy
                                jump end_speedfight11
                        
                        if akane_kolano == 1 and akane_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ akane_shp_now -= 11
                                $ akane_karty -= 1
                                label los_akane21_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane21_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane21_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane21_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane21_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane21_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane21_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane21_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane21_speedfight11
                                                                    else:
                                                                        jump los_akane21_speedfight11

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ akane_mana -= 3
                                "{i}*Akane kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_brzuch
                                hide p_kolano
                                jump end_speedfight11
                        
                        play sound "audio/sfx/brzuch.mp3"
                        hide screen luszcz_karty_screen
                        show l_brzuch
                        $ luszcz_mana -= 5
                        $ akane_shp_now -= 7
                        "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"
                        hide l_brzuch
                        jump end_speedfight11

                "{b}Atak wymierzony w potylicę (7){/b}" if luszcz_potylice == 1:
                    if luszcz_mana < 7:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz8_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz8_speedfight11
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz8_speedfight11
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz8_speedfight11
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz8_speedfight11
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz8_speedfight11
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz8_speedfight11
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz8_speedfight11
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz8_speedfight11
                                                            else:
                                                                jump los_luszcz8_speedfight11
                        
                        if akane_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_potylice
                            $ luszcz_mana -= 7
                            "{i}*Łuszcz próbował wykonać atak wymierzony w potylicę*{/i}"
                            hide l_potylice
                            jump end_speedfight11

                        if akane_stopy == 1 and akane_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ luszcz_hp_now -= 1
                                $ akane_karty -= 1
                                label los_akane22_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane22_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane22_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane22_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane22_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane22_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane22_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane22_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane22_speedfight11
                                                                    else:
                                                                        jump los_akane22_speedfight11

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ akane_mana -= 1
                                "{i}*Akane kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_potylice
                                hide p_stopy
                                jump end_speedfight11
                        
                        if akane_potylice == 1 and akane_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ akane_karty -= 1
                                label los_akane23_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane23_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane23_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane23_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane23_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane23_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane23_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane23_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane23_speedfight11
                                                                    else:
                                                                        jump los_akane23_speedfight11

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ akane_mana -= 1
                                "{i}*Akane kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_potylice
                                hide p_potylice
                                jump end_speedfight11
                        
                        if akane_kolano == 1 and akane_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ akane_shp_now -= 10
                                $ akane_karty -= 1
                                label los_akane24_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane24_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane24_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane24_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane24_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane24_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane24_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane24_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane24_speedfight11
                                                                    else:
                                                                        jump los_akane24_speedfight11

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ akane_mana -= 3
                                "{i}*Akane kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_potylice
                                hide p_kolano
                                jump end_speedfight11
                        
                        if akane_brzuch == 1 and akane_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ akane_shp_now -= 17
                                $ akane_karty -= 1
                                label los_akane25_speedfight11:
                                    if akane_karty == 4:
                                        $ akane_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and akane_skala == 0:
                                            $ akane_skala = 1
                                            $ akane_karty += 1
                                            jump los_akane25_speedfight11
                                        else:
                                            if kostka == 2 and akane_steeeeal == 0:
                                                $ akane_steeeeal = 1
                                                $ akane_karty += 1
                                                jump los_akane25_speedfight11
                                            else:
                                                if kostka == 3 and akane_drill == 0:
                                                    $ akane_drill = 1
                                                    $ akane_karty += 1
                                                    jump los_akane25_speedfight11
                                                else:
                                                    if kostka == 4 and akane_rece == 0:
                                                        $ akane_rece = 1
                                                        $ akane_karty += 1
                                                        jump los_akane25_speedfight11
                                                    else:
                                                        if kostka == 5 and akane_stopy == 0:
                                                            $ akane_stopy = 1
                                                            $ akane_karty += 1
                                                            jump los_akane25_speedfight11
                                                        else:
                                                            if kostka == 6 and akane_kolano == 0:
                                                                $ akane_kolano = 1
                                                                $ akane_karty += 1
                                                                jump los_akane25_speedfight11
                                                            else:
                                                                if kostka == 7 and akane_brzuch == 0:
                                                                    $ akane_brzuch = 1
                                                                    $ akane_karty += 1
                                                                    jump los_akane25_speedfight11
                                                                else:
                                                                    if kostka == 8 and akane_potylice == 0:
                                                                        $ akane_potylice = 1
                                                                        $ akane_karty += 1
                                                                        jump los_akane25_speedfight11
                                                                    else:
                                                                        jump los_akane25_speedfight11

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ akane_mana -= 5
                                "{i}*Akane kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_potylice
                                hide p_brzuch
                                jump end_speedfight11
                        
                        play sound "audio/sfx/potylice.mp3"
                        hide screen luszcz_karty_screen
                        show l_potylice
                        $ luszcz_mana -= 7
                        $ akane_shp_now -= 10
                        "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"
                        hide l_potylice
                        jump end_speedfight11

                "{b}Czekaj{/b}":
                    hide screen luszcz_karty_screen
                    jump end_speedfight11

    label end_speedfight11:
        if luszcz_hp_now <= 0:
            hide screen akane_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight11
        
        if akane_shp_now <= 0:
            hide screen akane_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight11
        
        if akane_tarcza > 0:
            $ akane_tarcza -= 1
        
        label ruch2_speedfight11:
            if akane_drill == 1 and akane_mana == 10:
                $ akane_karty -= 1
                label los_akane1_speedfight11:
                    if akane_karty == 4:
                        $ akane_drill = 2
                    else:
                        $ kostka = renpy.random.randint(1, 8)
                        if kostka == 1 and akane_skala == 0:
                            $ akane_skala = 1
                            $ akane_karty += 1
                            jump los_akane1_speedfight11
                        else:
                            if kostka == 2 and akane_steeeeal == 0:
                                $ akane_steeeeal = 1
                                $ akane_karty += 1
                                jump los_akane1_speedfight11
                            else:
                                if kostka == 3 and akane_drill == 0:
                                    $ akane_drill = 1
                                    $ akane_karty += 1
                                    jump los_akane1_speedfight11
                                else:
                                    if kostka == 4 and akane_rece == 0:
                                        $ akane_rece = 1
                                        $ akane_karty += 1
                                        jump los_akane1_speedfight11
                                    else:
                                        if kostka == 5 and akane_stopy == 0:
                                            $ akane_stopy = 1
                                            $ akane_karty += 1
                                            jump los_akane1_speedfight11
                                        else:
                                            if kostka == 6 and akane_kolano == 0:
                                                $ akane_kolano = 1
                                                $ akane_karty += 1
                                                jump los_akane1_speedfight11
                                            else:
                                                if kostka == 7 and akane_brzuch == 0:
                                                    $ akane_brzuch = 1
                                                    $ akane_karty += 1
                                                    jump los_akane1_speedfight11
                                                else:
                                                    if kostka == 8 and akane_potylice == 0:
                                                        $ akane_potylice = 1
                                                        $ akane_karty += 1
                                                        jump los_akane1_speedfight11
                                                    else:
                                                        jump los_akane1_speedfight11
                $ akane_zrodelko += 1
                $ akane_mana -= 10
                play sound "audio/sfx/drill.mp3"
                show p_drill
                "{i}*Akane użył umięjetności ”Drill, baby, drill”*{/i}"
                hide p_drill
                jump start_speedfight11

            if akane_potylice == 1 and akane_mana >= 7:
                if akane_mana == 10:
                    $ akane_karty -= 1
                    label los_akane67_speedfight11:
                        if akane_karty == 4:
                            $ akane_potylice = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and akane_skala == 0:
                                $ akane_skala = 1
                                $ akane_karty += 1
                                jump los_akane67_speedfight11
                            else:
                                if kostka == 2 and akane_steeeeal == 0:
                                    $ akane_steeeeal = 1
                                    $ akane_karty += 1
                                    jump los_akane67_speedfight11
                                else:
                                    if kostka == 3 and akane_drill == 0:
                                        $ akane_drill = 1
                                        $ akane_karty += 1
                                        jump los_akane67_speedfight11
                                    else:
                                        if kostka == 4 and akane_rece == 0:
                                            $ akane_rece = 1
                                            $ akane_karty += 1
                                            jump los_akane67_speedfight11
                                        else:
                                            if kostka == 5 and akane_stopy == 0:
                                                $ akane_stopy = 1
                                                $ akane_karty += 1
                                                jump los_akane67_speedfight11
                                            else:
                                                if kostka == 6 and akane_kolano == 0:
                                                    $ akane_kolano = 1
                                                    $ akane_karty += 1
                                                    jump los_akane67_speedfight11
                                                else:
                                                    if kostka == 7 and akane_brzuch == 0:
                                                        $ akane_brzuch = 1
                                                        $ akane_karty += 1
                                                        jump los_akane67_speedfight11
                                                    else:
                                                        if kostka == 8 and akane_potylice == 0:
                                                            $ akane_potylice = 1
                                                            $ akane_karty += 1
                                                            jump los_akane67_speedfight11
                                                        else:
                                                            jump los_akane67_speedfight11

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_potylice
                        $ akane_mana -= 7
                        "{i}*Akane próbował wykonać atak wymierzony w potylicę*{/i}"
                        hide p_potylice
                        jump start_speedfight11

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ akane_mana -= 7
                        $ luszcz_hp_now -= 10
                        "{i}*Akane wykonuje atak wymierzony w potylicę*{/i}"
                        hide p_potylice

                        jump start_speedfight11
                    else:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ akane_mana -= 7
                        "{i}*Akane wykonuje atak wymierzony w potylicę*{/i}"
                        show screen luszcz_karty_screen
                        label potylice1_speedfight11:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz85_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz85_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz85_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz85_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz85_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz85_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz85_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz85_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz85_speedfight11
                                                                            else:
                                                                                jump los_luszcz85_speedfight11

                                        $ akane_shp_now -= 1

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_potylice
                                        jump start_speedfight11
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz86_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz86_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz86_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz86_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz86_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz86_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz86_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz86_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz86_speedfight11
                                                                            else:
                                                                                jump los_luszcz86_speedfight11

                                        $ luszcz_hp_now -= 10

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_potylice
                                        jump start_speedfight11

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz87_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz87_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz87_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz87_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz87_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz87_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz87_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz87_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz87_speedfight11
                                                                            else:
                                                                                jump los_luszcz87_speedfight11

                                        $ luszcz_hp_now -= 17
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_potylice
                                        jump start_speedfight11
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz88_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz88_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz88_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz88_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz88_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz88_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz88_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz88_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz88_speedfight11
                                                                            else:
                                                                                jump los_luszcz88_speedfight11
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_potylice
                                        jump start_speedfight11

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/potylice.mp3"
                                    $ luszcz_hp_now -= 10
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_potylice

                                    jump start_speedfight11
                
                else:
                    if akane_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if akane_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ akane_karty -= 1
                        label los_akane68_speedfight11:
                            if akane_karty == 4:
                                $ akane_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and akane_skala == 0:
                                    $ akane_skala = 1
                                    $ akane_karty += 1
                                    jump los_akane68_speedfight11
                                else:
                                    if kostka == 2 and akane_steeeeal == 0:
                                        $ akane_steeeeal = 1
                                        $ akane_karty += 1
                                        jump los_akane68_speedfight11
                                    else:
                                        if kostka == 3 and akane_drill == 0:
                                            $ akane_drill = 1
                                            $ akane_karty += 1
                                            jump los_akane68_speedfight11
                                        else:
                                            if kostka == 4 and akane_rece == 0:
                                                $ akane_rece = 1
                                                $ akane_karty += 1
                                                jump los_akane68_speedfight11
                                            else:
                                                if kostka == 5 and akane_stopy == 0:
                                                    $ akane_stopy = 1
                                                    $ akane_karty += 1
                                                    jump los_akane68_speedfight11
                                                else:
                                                    if kostka == 6 and akane_kolano == 0:
                                                        $ akane_kolano = 1
                                                        $ akane_karty += 1
                                                        jump los_akane68_speedfight11
                                                    else:
                                                        if kostka == 7 and akane_brzuch == 0:
                                                            $ akane_brzuch = 1
                                                            $ akane_karty += 1
                                                            jump los_akane68_speedfight11
                                                        else:
                                                            if kostka == 8 and akane_potylice == 0:
                                                                $ akane_potylice = 1
                                                                $ akane_karty += 1
                                                                jump los_akane68_speedfight11
                                                            else:
                                                                jump los_akane68_speedfight11

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_potylice
                            $ akane_mana -= 7
                            "{i}*Akane próbował wykonać atak wymierzony w potylicę*{/i}"
                            hide p_potylice
                            jump start_speedfight11

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ akane_mana -= 7
                            $ luszcz_hp_now -= 10
                            "{i}*Akane wykonuje atak wymierzony w potylicę*{/i}"
                            hide p_potylice

                            jump start_speedfight11
                        else:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ akane_mana -= 7
                            "{i}*Akane wykonuje atak wymierzony w potylicę*{/i}"
                            show screen luszcz_karty_screen
                            label potylice2_speedfight11:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz95_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz95_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz95_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz95_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz95_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz95_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz95_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz95_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz95_speedfight11
                                                                                else:
                                                                                    jump los_luszcz95_speedfight11

                                            $ akane_shp_now -= 1

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_potylice
                                            jump start_speedfight11
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz96_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz96_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz96_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz96_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz96_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz96_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz96_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz96_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz96_speedfight11
                                                                                else:
                                                                                    jump los_luszcz96_speedfight11

                                            $ luszcz_hp_now -= 10

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_potylice
                                            jump start_speedfight11

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz97_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz97_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz97_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz97_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz97_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz97_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz97_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz97_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz97_speedfight11
                                                                                else:
                                                                                    jump los_luszcz97_speedfight11

                                            $ luszcz_hp_now -= 17
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_potylice
                                            jump start_speedfight11
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz98_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz98_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz98_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz98_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz98_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz98_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz98_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz98_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz98_speedfight11
                                                                                else:
                                                                                    jump los_luszcz98_speedfight11
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_potylice
                                            jump start_speedfight11

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/potylice.mp3"
                                        $ luszcz_hp_now -= 10
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_potylice

                                        jump start_speedfight11

            if akane_brzuch == 1 and akane_mana >= 5:
                if akane_mana == 10:
                    $ akane_karty -= 1
                    label los_akane31_speedfight11:
                        if akane_karty == 4:
                            $ akane_brzuch = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and akane_skala == 0:
                                $ akane_skala = 1
                                $ akane_karty += 1
                                jump los_akane31_speedfight11
                            else:
                                if kostka == 2 and akane_steeeeal == 0:
                                    $ akane_steeeeal = 1
                                    $ akane_karty += 1
                                    jump los_akane31_speedfight11
                                else:
                                    if kostka == 3 and akane_drill == 0:
                                        $ akane_drill = 1
                                        $ akane_karty += 1
                                        jump los_akane31_speedfight11
                                    else:
                                        if kostka == 4 and akane_rece == 0:
                                            $ akane_rece = 1
                                            $ akane_karty += 1
                                            jump los_akane31_speedfight11
                                        else:
                                            if kostka == 5 and akane_stopy == 0:
                                                $ akane_stopy = 1
                                                $ akane_karty += 1
                                                jump los_akane31_speedfight11
                                            else:
                                                if kostka == 6 and akane_kolano == 0:
                                                    $ akane_kolano = 1
                                                    $ akane_karty += 1
                                                    jump los_akane31_speedfight11
                                                else:
                                                    if kostka == 7 and akane_brzuch == 0:
                                                        $ akane_brzuch = 1
                                                        $ akane_karty += 1
                                                        jump los_akane31_speedfight11
                                                    else:
                                                        if kostka == 8 and akane_potylice == 0:
                                                            $ akane_potylice = 1
                                                            $ akane_karty += 1
                                                            jump los_akane31_speedfight11
                                                        else:
                                                            jump los_akane31_speedfight11

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_brzuch
                        $ akane_mana -= 5
                        "{i}*Akane próbował wykonać atak wymierzony w brzuch*{/i}"
                        hide p_brzuch
                        jump start_speedfight11

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ akane_mana -= 5
                        $ luszcz_hp_now -= 7
                        "{i}*Akane wykonuje atak wymierzony w brzuch*{/i}"
                        hide p_brzuch

                        jump start_speedfight11
                    else:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ akane_mana -= 5
                        "{i}*Akane wykonuje atak wymierzony w brzuch*{/i}"
                        show screen luszcz_karty_screen
                        label brzuch1_speedfight11:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz41_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz41_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz41_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz41_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz41_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz41_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz41_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz41_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz41_speedfight11
                                                                            else:
                                                                                jump los_luszcz41_speedfight11

                                        $ luszcz_hp_now -= 7

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_brzuch
                                        jump start_speedfight11
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz42_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz42_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz42_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz42_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz42_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz42_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz42_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz42_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz42_speedfight11
                                                                            else:
                                                                                jump los_luszcz42_speedfight11

                                        $ luszcz_hp_now -= 11

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_brzuch
                                        jump start_speedfight11

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz43_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz43_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz43_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz43_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz43_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz43_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz43_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz43_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz43_speedfight11
                                                                            else:
                                                                                jump los_luszcz43_speedfight11
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_brzuch
                                        jump start_speedfight11
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz44_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz44_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz44_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz44_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz44_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz44_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz44_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz44_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz44_speedfight11
                                                                            else:
                                                                                jump los_luszcz44_speedfight11

                                        $ akane_shp_now -= 10
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_brzuch
                                        jump start_speedfight11

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/brzuch.mp3"
                                    $ luszcz_hp_now -= 7
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_brzuch

                                    jump start_speedfight11
                
                else:
                    if akane_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if akane_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ akane_karty -= 1
                        label los_akane32_speedfight11:
                            if akane_karty == 4:
                                $ akane_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and akane_skala == 0:
                                    $ akane_skala = 1
                                    $ akane_karty += 1
                                    jump los_akane32_speedfight11
                                else:
                                    if kostka == 2 and akane_steeeeal == 0:
                                        $ akane_steeeeal = 1
                                        $ akane_karty += 1
                                        jump los_akane32_speedfight11
                                    else:
                                        if kostka == 3 and akane_drill == 0:
                                            $ akane_drill = 1
                                            $ akane_karty += 1
                                            jump los_akane32_speedfight11
                                        else:
                                            if kostka == 4 and akane_rece == 0:
                                                $ akane_rece = 1
                                                $ akane_karty += 1
                                                jump los_akane32_speedfight11
                                            else:
                                                if kostka == 5 and akane_stopy == 0:
                                                    $ akane_stopy = 1
                                                    $ akane_karty += 1
                                                    jump los_akane32_speedfight11
                                                else:
                                                    if kostka == 6 and akane_kolano == 0:
                                                        $ akane_kolano = 1
                                                        $ akane_karty += 1
                                                        jump los_akane32_speedfight11
                                                    else:
                                                        if kostka == 7 and akane_brzuch == 0:
                                                            $ akane_brzuch = 1
                                                            $ akane_karty += 1
                                                            jump los_akane32_speedfight11
                                                        else:
                                                            if kostka == 8 and akane_potylice == 0:
                                                                $ akane_potylice = 1
                                                                $ akane_karty += 1
                                                                jump los_akane32_speedfight11
                                                            else:
                                                                jump los_akane32_speedfight11

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_brzuch
                            $ akane_mana -= 5
                            "{i}*Akane próbował wykonać atak wymierzony w brzuch*{/i}"
                            hide p_brzuch
                            jump start_speedfight11

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ akane_mana -= 5
                            $ luszcz_hp_now -= 7
                            "{i}*Akane wykonuje atak wymierzony w brzuch*{/i}"
                            hide p_brzuch

                            jump start_speedfight11
                        else:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ akane_mana -= 5
                            "{i}*Akane wykonuje atak wymierzony w brzuch*{/i}"
                            show screen luszcz_karty_screen
                            label brzuch2_speedfight11:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz51_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz51_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz51_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz51_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz51_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz51_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz51_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz51_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz51_speedfight11
                                                                                else:
                                                                                    jump los_luszcz51_speedfight11

                                            $ luszcz_hp_now -= 7

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_brzuch
                                            jump start_speedfight11
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz52_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz52_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz52_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz52_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz52_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz52_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz52_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz52_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz52_speedfight11
                                                                                else:
                                                                                    jump los_luszcz52_speedfight11

                                            $ luszcz_hp_now -= 11

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_brzuch
                                            jump start_speedfight11

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz53_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz53_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz53_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz53_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz53_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz53_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz53_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz53_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz53_speedfight11
                                                                                else:
                                                                                    jump los_luszcz53_speedfight11
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_brzuch
                                            jump start_speedfight11
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz54_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz54_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz54_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz54_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz54_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz54_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz54_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz54_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz54_speedfight11
                                                                                else:
                                                                                    jump los_luszcz54_speedfight11

                                            $ akane_shp_now -= 10
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_brzuch
                                            jump start_speedfight11

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/brzuch.mp3"
                                        $ luszcz_hp_now -= 7
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_brzuch

                                        jump start_speedfight11

            if akane_rece == 1 and akane_mana >= 8 and akane_shp_now + 6 <= akane_shp:
                if akane_mana == 10:
                    $ akane_karty -= 1
                    label los_akane6_speedfight11:
                        if akane_karty == 4:
                            $ akane_rece = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and akane_skala == 0:
                                $ akane_skala = 1
                                $ akane_karty += 1
                                jump los_akane6_speedfight11
                            else:
                                if kostka == 2 and akane_steeeeal == 0:
                                    $ akane_steeeeal = 1
                                    $ akane_karty += 1
                                    jump los_akane6_speedfight11
                                else:
                                    if kostka == 3 and akane_drill == 0:
                                        $ akane_drill = 1
                                        $ akane_karty += 1
                                        jump los_akane6_speedfight11
                                    else:
                                        if kostka == 4 and akane_rece == 0:
                                            $ akane_rece = 1
                                            $ akane_karty += 1
                                            jump los_akane6_speedfight11
                                        else:
                                            if kostka == 5 and akane_stopy == 0:
                                                $ akane_stopy = 1
                                                $ akane_karty += 1
                                                jump los_akane6_speedfight11
                                            else:
                                                if kostka == 6 and akane_kolano == 0:
                                                    $ akane_kolano = 1
                                                    $ akane_karty += 1
                                                    jump los_akane6_speedfight11
                                                else:
                                                    if kostka == 7 and akane_brzuch == 0:
                                                        $ akane_brzuch = 1
                                                        $ akane_karty += 1
                                                        jump los_akane6_speedfight11
                                                    else:
                                                        if kostka == 8 and akane_potylice == 0:
                                                            $ akane_potylice = 1
                                                            $ akane_karty += 1
                                                            jump los_akane6_speedfight11
                                                        else:
                                                            jump los_akane6_speedfight11

                    if akane_shp_now + 4 > akane_shp:
                        $ akane_shp_now = akane_shp
                    else:
                        $ akane_shp_now += 4
                    $ akane_mana -= 8
                    play sound "audio/sfx/heal.mp3"
                    show p_rece
                    "{i}*Akane użył umięjetności ”Ręce, które leczą”*{/i}"
                    hide p_rece
                    jump start_speedfight11
                
                else:
                    if akane_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if akane_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ akane_karty -= 1
                        label los_akane7_speedfight11:
                            if akane_karty == 4:
                                $ akane_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and akane_skala == 0:
                                    $ akane_skala = 1
                                    $ akane_karty += 1
                                    jump los_akane7_speedfight11
                                else:
                                    if kostka == 2 and akane_steeeeal == 0:
                                        $ akane_steeeeal = 1
                                        $ akane_karty += 1
                                        jump los_akane7_speedfight11
                                    else:
                                        if kostka == 3 and akane_drill == 0:
                                            $ akane_drill = 1
                                            $ akane_karty += 1
                                            jump los_akane7_speedfight11
                                        else:
                                            if kostka == 4 and akane_rece == 0:
                                                $ akane_rece = 1
                                                $ akane_karty += 1
                                                jump los_akane7_speedfight11
                                            else:
                                                if kostka == 5 and akane_stopy == 0:
                                                    $ akane_stopy = 1
                                                    $ akane_karty += 1
                                                    jump los_akane7_speedfight11
                                                else:
                                                    if kostka == 6 and akane_kolano == 0:
                                                        $ akane_kolano = 1
                                                        $ akane_karty += 1
                                                        jump los_akane7_speedfight11
                                                    else:
                                                        if kostka == 7 and akane_brzuch == 0:
                                                            $ akane_brzuch = 1
                                                            $ akane_karty += 1
                                                            jump los_akane7_speedfight11
                                                        else:
                                                            if kostka == 8 and akane_potylice == 0:
                                                                $ akane_potylice = 1
                                                                $ akane_karty += 1
                                                                jump los_akane7_speedfight11
                                                            else:
                                                                jump los_akane7_speedfight11
                        if akane_shp_now + 4 > akane_shp:
                            $ akane_shp_now = akane_shp
                        else:
                            $ akane_shp_now += 4
                        $ akane_mana -= 8
                        play sound "audio/sfx/heal.mp3"
                        show p_rece
                        "{i}*Akane użył umięjetności ”Ręce, które leczą”*{/i}"
                        hide p_rece
                        jump start_speedfight11

            if akane_kolano == 1 and akane_mana >= 3:
                if akane_mana == 10:
                    $ akane_karty -= 1
                    label los_akane26_speedfight11:
                        if akane_karty == 4:
                            $ akane_kolano = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and akane_skala == 0:
                                $ akane_skala = 1
                                $ akane_karty += 1
                                jump los_akane26_speedfight11
                            else:
                                if kostka == 2 and akane_steeeeal == 0:
                                    $ akane_steeeeal = 1
                                    $ akane_karty += 1
                                    jump los_akane26_speedfight11
                                else:
                                    if kostka == 3 and akane_drill == 0:
                                        $ akane_drill = 1
                                        $ akane_karty += 1
                                        jump los_akane26_speedfight11
                                    else:
                                        if kostka == 4 and akane_rece == 0:
                                            $ akane_rece = 1
                                            $ akane_karty += 1
                                            jump los_akane26_speedfight11
                                        else:
                                            if kostka == 5 and akane_stopy == 0:
                                                $ akane_stopy = 1
                                                $ akane_karty += 1
                                                jump los_akane26_speedfight11
                                            else:
                                                if kostka == 6 and akane_kolano == 0:
                                                    $ akane_kolano = 1
                                                    $ akane_karty += 1
                                                    jump los_akane26_speedfight11
                                                else:
                                                    if kostka == 7 and akane_brzuch == 0:
                                                        $ akane_brzuch = 1
                                                        $ akane_karty += 1
                                                        jump los_akane26_speedfight11
                                                    else:
                                                        if kostka == 8 and akane_potylice == 0:
                                                            $ akane_potylice = 1
                                                            $ akane_karty += 1
                                                            jump los_akane26_speedfight11
                                                        else:
                                                            jump los_akane26_speedfight11

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_kolano
                        $ akane_mana -= 3
                        "{i}*Akane próbował wykonać atak wymierzony w kolano*{/i}"
                        hide p_kolano
                        jump start_speedfight11

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ akane_mana -= 3
                        $ luszcz_hp_now -= 4
                        "{i}*Akane wykonuje atak wymierzony w kolano*{/i}"
                        hide p_kolano

                        jump start_speedfight11
                    else:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ akane_mana -= 3
                        "{i}*Akane wykonuje atak wymierzony w kolano*{/i}"
                        show screen luszcz_karty_screen
                        label kolano1_speedfight11:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz103_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz103_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz103_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz103_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz103_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz103_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz103_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz103_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz103_speedfight11
                                                                            else:
                                                                                jump los_luszcz103_speedfight11

                                        $ luszcz_hp_now -= 5

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_kolano
                                        jump start_speedfight11
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz104_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz104_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz104_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz104_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz104_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz104_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz104_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz104_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz104_speedfight11
                                                                            else:
                                                                                jump los_luszcz104_speedfight11

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_kolano
                                        jump start_speedfight11

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz105_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz105_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz105_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz105_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz105_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz105_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz105_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz105_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz105_speedfight11
                                                                            else:
                                                                                jump los_luszcz105_speedfight11

                                        $ akane_shp_now -= 7
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_kolano
                                        jump start_speedfight11
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz106_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz106_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz106_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz106_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz106_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz106_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz106_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz106_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz106_speedfight11
                                                                            else:
                                                                                jump los_luszcz106_speedfight11

                                        $ luszcz_hp_now -= 4
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_kolano
                                        jump start_speedfight11

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/kolano.mp3"
                                    $ luszcz_hp_now -= 4
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_kolano

                                    jump start_speedfight11
                
                else:
                    if akane_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if akane_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ akane_karty -= 1
                        label los_akane27_speedfight11:
                            if akane_karty == 4:
                                $ akane_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and akane_skala == 0:
                                    $ akane_skala = 1
                                    $ akane_karty += 1
                                    jump los_akane27_speedfight11
                                else:
                                    if kostka == 2 and akane_steeeeal == 0:
                                        $ akane_steeeeal = 1
                                        $ akane_karty += 1
                                        jump los_akane27_speedfight11
                                    else:
                                        if kostka == 3 and akane_drill == 0:
                                            $ akane_drill = 1
                                            $ akane_karty += 1
                                            jump los_akane27_speedfight11
                                        else:
                                            if kostka == 4 and akane_rece == 0:
                                                $ akane_rece = 1
                                                $ akane_karty += 1
                                                jump los_akane27_speedfight11
                                            else:
                                                if kostka == 5 and akane_stopy == 0:
                                                    $ akane_stopy = 1
                                                    $ akane_karty += 1
                                                    jump los_akane27_speedfight11
                                                else:
                                                    if kostka == 6 and akane_kolano == 0:
                                                        $ akane_kolano = 1
                                                        $ akane_karty += 1
                                                        jump los_akane27_speedfight11
                                                    else:
                                                        if kostka == 7 and akane_brzuch == 0:
                                                            $ akane_brzuch = 1
                                                            $ akane_karty += 1
                                                            jump los_akane27_speedfight11
                                                        else:
                                                            if kostka == 8 and akane_potylice == 0:
                                                                $ akane_potylice = 1
                                                                $ akane_karty += 1
                                                                jump los_akane27_speedfight11
                                                            else:
                                                                jump los_akane27_speedfight11

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_kolano
                            $ akane_mana -= 3
                            "{i}*Akane próbował wykonać atak wymierzony w kolano*{/i}"
                            hide p_kolano
                            jump start_speedfight11

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ akane_mana -= 3
                            $ luszcz_hp_now -= 4
                            "{i}*Akane wykonuje atak wymierzony w kolano*{/i}"
                            hide p_kolano

                            jump start_speedfight11
                        else:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ akane_mana -= 3
                            "{i}*Akane wykonuje atak wymierzony w kolano*{/i}"
                            show screen luszcz_karty_screen
                            label kolano2_speedfight11:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz30_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz30_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz30_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz30_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz30_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz30_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz30_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz30_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz30_speedfight11
                                                                                else:
                                                                                    jump los_luszcz30_speedfight11

                                            $ luszcz_hp_now -= 5

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_kolano
                                            jump start_speedfight11
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz31_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz31_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz31_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz31_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz31_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz31_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz31_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz31_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz31_speedfight11
                                                                                else:
                                                                                    jump los_luszcz31_speedfight11

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_kolano
                                            jump start_speedfight11

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz32_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz32_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz32_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz32_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz32_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz32_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz32_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz32_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz32_speedfight11
                                                                                else:
                                                                                    jump los_luszcz32_speedfight11

                                            $ akane_shp_now -= 7
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_kolano
                                            jump start_speedfight11
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz33_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz33_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz33_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz33_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz33_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz33_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz33_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz33_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz33_speedfight11
                                                                                else:
                                                                                    jump los_luszcz33_speedfight11

                                            $ luszcz_hp_now -= 4
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_kolano
                                            jump start_speedfight11

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/kolano.mp3"
                                        $ luszcz_hp_now -= 4
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_kolano

                                        jump start_speedfight11

            if akane_steeeeal == 1 and akane_mana >= 3 and luszcz_mana >= 2:
                if akane_mana == 10:
                    $ akane_karty -= 1
                    label los_akane4_speedfight11:
                        if akane_karty == 4:
                            $ akane_steeeeal = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and akane_skala == 0:
                                $ akane_skala = 1
                                $ akane_karty += 1
                                jump los_akane4_speedfight11
                            else:
                                if kostka == 2 and akane_steeeeal == 0:
                                    $ akane_steeeeal = 1
                                    $ akane_karty += 1
                                    jump los_akane4_speedfight11
                                else:
                                    if kostka == 3 and akane_drill == 0:
                                        $ akane_drill = 1
                                        $ akane_karty += 1
                                        jump los_akane4_speedfight11
                                    else:
                                        if kostka == 4 and akane_rece == 0:
                                            $ akane_rece = 1
                                            $ akane_karty += 1
                                            jump los_akane4_speedfight11
                                        else:
                                            if kostka == 5 and akane_stopy == 0:
                                                $ akane_stopy = 1
                                                $ akane_karty += 1
                                                jump los_akane4_speedfight11
                                            else:
                                                if kostka == 6 and akane_kolano == 0:
                                                    $ akane_kolano = 1
                                                    $ akane_karty += 1
                                                    jump los_akane4_speedfight11
                                                else:
                                                    if kostka == 7 and akane_brzuch == 0:
                                                        $ akane_brzuch = 1
                                                        $ akane_karty += 1
                                                        jump los_akane4_speedfight11
                                                    else:
                                                        if kostka == 8 and akane_potylice == 0:
                                                            $ akane_potylice = 1
                                                            $ akane_karty += 1
                                                            jump los_akane4_speedfight11
                                                        else:
                                                            jump los_akane4_speedfight11

                    if akane_mana + luszcz_mana // 2 <= 10:
                        $ akane_mana = akane_mana + luszcz_mana // 2
                    else:
                        $ akane_mana = 10
                    
                    $ luszcz_mana = luszcz_mana // 2
                    $ akane_mana -= 3
                    play sound "audio/sfx/steal.mp3"
                    show p_steeeeal
                    "{i}*Akane użył umięjetności ”Steeeeal”*{/i}"
                    hide p_steeeeal
                    jump start_speedfight11
                
                else:
                    if akane_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if akane_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ akane_karty -= 1
                        label los_akane5_speedfight11:
                            if akane_karty == 4:
                                $ akane_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and akane_skala == 0:
                                    $ akane_skala = 1
                                    $ akane_karty += 1
                                    jump los_akane5_speedfight11
                                else:
                                    if kostka == 2 and akane_steeeeal == 0:
                                        $ akane_steeeeal = 1
                                        $ akane_karty += 1
                                        jump los_akane5_speedfight11
                                    else:
                                        if kostka == 3 and akane_drill == 0:
                                            $ akane_drill = 1
                                            $ akane_karty += 1
                                            jump los_akane5_speedfight11
                                        else:
                                            if kostka == 4 and akane_rece == 0:
                                                $ akane_rece = 1
                                                $ akane_karty += 1
                                                jump los_akane5_speedfight11
                                            else:
                                                if kostka == 5 and akane_stopy == 0:
                                                    $ akane_stopy = 1
                                                    $ akane_karty += 1
                                                    jump los_akane5_speedfight11
                                                else:
                                                    if kostka == 6 and akane_kolano == 0:
                                                        $ akane_kolano = 1
                                                        $ akane_karty += 1
                                                        jump los_akane5_speedfight11
                                                    else:
                                                        if kostka == 7 and akane_brzuch == 0:
                                                            $ akane_brzuch = 1
                                                            $ akane_karty += 1
                                                            jump los_akane5_speedfight11
                                                        else:
                                                            if kostka == 8 and akane_potylice == 0:
                                                                $ akane_potylice = 1
                                                                $ akane_karty += 1
                                                                jump los_akane5_speedfight11
                                                            else:
                                                                jump los_akane5_speedfight11
                        if akane_mana + luszcz_mana // 2 <= 10:
                            $ akane_mana = akane_mana + luszcz_mana // 2
                        else:
                            $ akane_mana = 10
                        
                        $ luszcz_mana = luszcz_mana // 2
                        $ akane_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show p_steeeeal
                        "{i}*Akane użył umięjetności ”Steeeeal”*{/i}"
                        hide p_steeeeal
                        jump start_speedfight11
            
            if akane_stopy == 1 and akane_mana >= 1:
                if akane_mana == 10:
                    $ akane_karty -= 1
                    label los_akane8_speedfight11:
                        if akane_karty == 4:
                            $ akane_stopy = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and akane_skala == 0:
                                $ akane_skala = 1
                                $ akane_karty += 1
                                jump los_akane8_speedfight11
                            else:
                                if kostka == 2 and akane_steeeeal == 0:
                                    $ akane_steeeeal = 1
                                    $ akane_karty += 1
                                    jump los_akane8_speedfight11
                                else:
                                    if kostka == 3 and akane_drill == 0:
                                        $ akane_drill = 1
                                        $ akane_karty += 1
                                        jump los_akane8_speedfight11
                                    else:
                                        if kostka == 4 and akane_rece == 0:
                                            $ akane_rece = 1
                                            $ akane_karty += 1
                                            jump los_akane8_speedfight11
                                        else:
                                            if kostka == 5 and akane_stopy == 0:
                                                $ akane_stopy = 1
                                                $ akane_karty += 1
                                                jump los_akane8_speedfight11
                                            else:
                                                if kostka == 6 and akane_kolano == 0:
                                                    $ akane_kolano = 1
                                                    $ akane_karty += 1
                                                    jump los_akane8_speedfight11
                                                else:
                                                    if kostka == 7 and akane_brzuch == 0:
                                                        $ akane_brzuch = 1
                                                        $ akane_karty += 1
                                                        jump los_akane8_speedfight11
                                                    else:
                                                        if kostka == 8 and akane_potylice == 0:
                                                            $ akane_potylice = 1
                                                            $ akane_karty += 1
                                                            jump los_akane8_speedfight11
                                                        else:
                                                            jump los_akane8_speedfight11

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_stopy
                        $ akane_mana -= 1
                        "{i}*Akane próbował wykonać atak wymierzony w stopy*{/i}"
                        hide p_stopy
                        jump start_speedfight11

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ akane_mana -= 1
                        $ luszcz_hp_now -= 1
                        "{i}*Akane wykonuje atak wymierzony w stopy*{/i}"
                        hide p_stopy

                        jump start_speedfight11
                    else:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ akane_mana -= 1
                        "{i}*Akane wykonuje atak wymierzony w stopy*{/i}"
                        show screen luszcz_karty_screen
                        label stopy1_speedfight11:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz9_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz9_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz9_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz9_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz9_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz9_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz9_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz9_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz9_speedfight11
                                                                            else:
                                                                                jump los_luszcz9_speedfight11

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_stopy
                                        jump start_speedfight11
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz10_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz10_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz10_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz10_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz10_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz10_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz10_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz10_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz10_speedfight11
                                                                            else:
                                                                                jump los_luszcz10_speedfight11

                                        $ akane_shp_now -= 4

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_stopy
                                        jump start_speedfight11

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz11_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz11_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz11_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz11_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz11_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz11_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz11_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz11_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz11_speedfight11
                                                                            else:
                                                                                jump los_luszcz11_speedfight11

                                        $ luszcz_hp_now -= 1
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_stopy
                                        jump start_speedfight11
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight11
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz12_speedfight11:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz12_speedfight11
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz12_speedfight11
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz12_speedfight11
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz12_speedfight11
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz12_speedfight11
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz12_speedfight11
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz12_speedfight11
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz12_speedfight11
                                                                            else:
                                                                                jump los_luszcz12_speedfight11

                                        $ luszcz_hp_now -= 11
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_stopy
                                        jump start_speedfight11

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/stopy.mp3"
                                    $ luszcz_hp_now -= 1
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_stopy

                                    jump start_speedfight11
                
                else:
                    if akane_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if akane_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ akane_karty -= 1
                        label los_akane9_speedfight11:
                            if akane_karty == 4:
                                $ akane_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and akane_skala == 0:
                                    $ akane_skala = 1
                                    $ akane_karty += 1
                                    jump los_akane9_speedfight11
                                else:
                                    if kostka == 2 and akane_steeeeal == 0:
                                        $ akane_steeeeal = 1
                                        $ akane_karty += 1
                                        jump los_akane9_speedfight11
                                    else:
                                        if kostka == 3 and akane_drill == 0:
                                            $ akane_drill = 1
                                            $ akane_karty += 1
                                            jump los_akane9_speedfight11
                                        else:
                                            if kostka == 4 and akane_rece == 0:
                                                $ akane_rece = 1
                                                $ akane_karty += 1
                                                jump los_akane9_speedfight11
                                            else:
                                                if kostka == 5 and akane_stopy == 0:
                                                    $ akane_stopy = 1
                                                    $ akane_karty += 1
                                                    jump los_akane9_speedfight11
                                                else:
                                                    if kostka == 6 and akane_kolano == 0:
                                                        $ akane_kolano = 1
                                                        $ akane_karty += 1
                                                        jump los_akane9_speedfight11
                                                    else:
                                                        if kostka == 7 and akane_brzuch == 0:
                                                            $ akane_brzuch = 1
                                                            $ akane_karty += 1
                                                            jump los_akane9_speedfight11
                                                        else:
                                                            if kostka == 8 and akane_potylice == 0:
                                                                $ akane_potylice = 1
                                                                $ akane_karty += 1
                                                                jump los_akane9_speedfight11
                                                            else:
                                                                jump los_akane9_speedfight11

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_stopy
                            $ akane_mana -= 1
                            "{i}*Akane próbował wykonać atak wymierzony w stopy*{/i}"
                            hide p_stopy
                            jump start_speedfight11

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ akane_mana -= 1
                            $ luszcz_hp_now -= 1
                            "{i}*Akane wykonuje atak wymierzony w stopy*{/i}"
                            hide p_stopy

                            jump start_speedfight11
                        else:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ akane_mana -= 1
                            "{i}*Akane wykonuje atak wymierzony w stopy*{/i}"
                            show screen luszcz_karty_screen
                            label stopy2_speedfight11:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz13_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz13_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz13_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz13_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz13_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz13_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz13_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz13_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz13_speedfight11
                                                                                else:
                                                                                    jump los_luszcz13_speedfight11

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_stopy
                                            jump start_speedfight11
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz14_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz14_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz14_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz14_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz14_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz14_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz14_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz14_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz14_speedfight11
                                                                                else:
                                                                                    jump los_luszcz14_speedfight11

                                            $ akane_shp_now -= 4

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_stopy
                                            jump start_speedfight11

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz15_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz15_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz15_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz15_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz15_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz15_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz15_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz15_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz15_speedfight11
                                                                                else:
                                                                                    jump los_luszcz15_speedfight11

                                            $ luszcz_hp_now -= 1
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_stopy
                                            jump start_speedfight11
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight11
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz16_speedfight11:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz16_speedfight11
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz16_speedfight11
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz16_speedfight11
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz16_speedfight11
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz16_speedfight11
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz16_speedfight11
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz16_speedfight11
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz16_speedfight11
                                                                                else:
                                                                                    jump los_luszcz16_speedfight11

                                            $ luszcz_hp_now -= 11
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_stopy
                                            jump start_speedfight11

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/stopy.mp3"
                                        $ luszcz_hp_now -= 1
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_stopy

                                        jump start_speedfight11

            if akane_skala == 1 and akane_mana >= 4:
                if akane_mana == 10:
                    $ akane_karty -= 1
                    label los_akane2_speedfight11:
                        if akane_karty == 4:
                            $ akane_skala = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and akane_skala == 0:
                                $ akane_skala = 1
                                $ akane_karty += 1
                                jump los_akane2_speedfight11
                            else:
                                if kostka == 2 and akane_steeeeal == 0:
                                    $ akane_steeeeal = 1
                                    $ akane_karty += 1
                                    jump los_akane2_speedfight11
                                else:
                                    if kostka == 3 and akane_drill == 0:
                                        $ akane_drill = 1
                                        $ akane_karty += 1
                                        jump los_akane2_speedfight11
                                    else:
                                        if kostka == 4 and akane_rece == 0:
                                            $ akane_rece = 1
                                            $ akane_karty += 1
                                            jump los_akane2_speedfight11
                                        else:
                                            if kostka == 5 and akane_stopy == 0:
                                                $ akane_stopy = 1
                                                $ akane_karty += 1
                                                jump los_akane2_speedfight11
                                            else:
                                                if kostka == 6 and akane_kolano == 0:
                                                    $ akane_kolano = 1
                                                    $ akane_karty += 1
                                                    jump los_akane2_speedfight11
                                                else:
                                                    if kostka == 7 and akane_brzuch == 0:
                                                        $ akane_brzuch = 1
                                                        $ akane_karty += 1
                                                        jump los_akane2_speedfight11
                                                    else:
                                                        if kostka == 8 and akane_potylice == 0:
                                                            $ akane_potylice = 1
                                                            $ akane_karty += 1
                                                            jump los_akane2_speedfight11
                                                        else:
                                                            jump los_akane2_speedfight11
                    $ akane_tarcza = 3
                    $ akane_mana -= 4
                    play sound "audio/sfx/shield.mp3"
                    show p_skala
                    "{i}*Akane użył umięjetności ”Twardy jak Skała”*{/i}"
                    hide p_skala
                    jump start_speedfight11
                
                else:
                    if akane_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if akane_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ akane_karty -= 1
                        label los_akane3_speedfight11:
                            if akane_karty == 4:
                                $ akane_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and akane_skala == 0:
                                    $ akane_skala = 1
                                    $ akane_karty += 1
                                    jump los_akane3_speedfight11
                                else:
                                    if kostka == 2 and akane_steeeeal == 0:
                                        $ akane_steeeeal = 1
                                        $ akane_karty += 1
                                        jump los_akane3_speedfight11
                                    else:
                                        if kostka == 3 and akane_drill == 0:
                                            $ akane_drill = 1
                                            $ akane_karty += 1
                                            jump los_akane3_speedfight11
                                        else:
                                            if kostka == 4 and akane_rece == 0:
                                                $ akane_rece = 1
                                                $ akane_karty += 1
                                                jump los_akane3_speedfight11
                                            else:
                                                if kostka == 5 and akane_stopy == 0:
                                                    $ akane_stopy = 1
                                                    $ akane_karty += 1
                                                    jump los_akane3_speedfight11
                                                else:
                                                    if kostka == 6 and akane_kolano == 0:
                                                        $ akane_kolano = 1
                                                        $ akane_karty += 1
                                                        jump los_akane3_speedfight11
                                                    else:
                                                        if kostka == 7 and akane_brzuch == 0:
                                                            $ akane_brzuch = 1
                                                            $ akane_karty += 1
                                                            jump los_akane3_speedfight11
                                                        else:
                                                            if kostka == 8 and akane_potylice == 0:
                                                                $ akane_potylice = 1
                                                                $ akane_karty += 1
                                                                jump los_akane3_speedfight11
                                                            else:
                                                                jump los_akane3_speedfight11
                        $ akane_tarcza = 3
                        $ akane_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show p_skala
                        "{i}*Akane użył umięjetności ”Twardy jak Skała”*{/i}"
                        hide p_skala
                        jump start_speedfight11

            jump start_speedfight11